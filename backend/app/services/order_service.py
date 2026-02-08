"""Order service layer.

GOAL/TRACE: GOAL-ORDER-001 | VS-ORDER-001
"""
import json
import uuid
from datetime import datetime, timedelta
from typing import Optional, List, Dict, Any, Tuple

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, or_, desc, func
from sqlalchemy.orm import selectinload

from app.models.order.models import (
    Order, OrderItem, Payment,
    OrderStatus, PaymentStatus, PaymentMethod
)
from app.models.customer.models import Customer
from app.models.product.models import Product
from app.models.quoting.models import Quote


class OrderService:
    """Order business logic service."""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    # ============ Order CRUD ============
    
    async def create_order(
        self,
        customer_id: str,
        sales_id: str,
        items: List[Dict[str, Any]],
        title: Optional[str] = None,
        description: Optional[str] = None,
        terms: Optional[str] = None,
        delivery_address: Optional[str] = None,
        expected_delivery_date: Optional[datetime] = None,
        quote_id: Optional[str] = None,
        created_by: Optional[str] = None
    ) -> Order:
        """Create a new order."""
        # Get customer info
        customer = await self.db.get(Customer, customer_id)
        if not customer:
            raise ValueError(f"Customer not found: {customer_id}")
        
        # Generate order number
        order_number = await self._generate_order_number()
        
        # Create order
        order = Order(
            id=str(uuid.uuid4()),
            order_number=order_number,
            customer_id=customer_id,
            customer_name=customer.name,
            customer_contact=customer.contact_name,
            customer_phone=customer.phone,
            customer_email=customer.email,
            sales_id=sales_id,
            quote_id=quote_id,
            title=title or f"订单 - {customer.name}",
            description=description,
            terms=terms,
            delivery_address=delivery_address,
            expected_delivery_date=expected_delivery_date,
            status=OrderStatus.DRAFT.value,
            created_by=created_by,
        )
        
        self.db.add(order)
        await self.db.flush()
        
        # Add items
        await self._add_order_items(order.id, items)
        
        # Recalculate totals
        await self._recalculate_order_totals(order.id)
        await self.db.commit()
        await self.db.refresh(order)
        return await self.get_order(order.id)
    
    async def get_order(self, order_id: str, include_items: bool = True) -> Optional[Order]:
        """Get order by ID."""
        query = select(Order).where(Order.id == order_id)
        
        if include_items:
            query = query.options(selectinload(Order.items), selectinload(Order.payments))
        
        result = await self.db.execute(query)
        return result.scalar_one_or_none()
    
    async def get_order_by_number(self, order_number: str) -> Optional[Order]:
        """Get order by order number."""
        result = await self.db.execute(
            select(Order)
            .where(Order.order_number == order_number)
            .options(selectinload(Order.items), selectinload(Order.payments))
        )
        return result.scalar_one_or_none()
    
    async def list_orders(
        self,
        filters: Optional[Dict[str, Any]] = None,
        limit: int = 20,
        offset: int = 0
    ) -> Tuple[List[Order], int]:
        """List orders with filters."""
        query = select(Order)
        count_query = select(func.count(Order.id))
        
        # Apply filters
        if filters:
            conditions = []
            
            if "customer_id" in filters:
                conditions.append(Order.customer_id == filters["customer_id"])
            
            if "sales_id" in filters:
                conditions.append(Order.sales_id == filters["sales_id"])
            
            if "status" in filters:
                conditions.append(Order.status == filters["status"])
            
            if "status_in" in filters:
                conditions.append(Order.status.in_(filters["status_in"]))
            
            if "payment_status" in filters:
                conditions.append(Order.payment_status == filters["payment_status"])
            
            if "keyword" in filters:
                keyword = f"%{filters['keyword']}%"
                conditions.append(
                    or_(
                        Order.order_number.ilike(keyword),
                        Order.title.ilike(keyword),
                        Order.customer_name.ilike(keyword)
                    )
                )
            
            if conditions:
                query = query.where(and_(*conditions))
                count_query = count_query.where(and_(*conditions))
        
        # Get total count
        count_result = await self.db.execute(count_query)
        total = count_result.scalar()
        
        # Apply pagination and ordering
        query = (
            query
            .order_by(desc(Order.created_at))
            .offset(offset)
            .limit(limit)
        )
        
        result = await self.db.execute(query)
        return list(result.scalars().all()), total
    
    async def update_order(
        self,
        order_id: str,
        data: Dict[str, Any],
        updated_by: Optional[str] = None
    ) -> Optional[Order]:
        """Update order (only if status is DRAFT or PENDING)."""
        order = await self.get_order(order_id)
        if not order:
            return None
        
        # Only certain statuses can be edited
        if order.status not in [OrderStatus.DRAFT.value, OrderStatus.PENDING.value]:
            raise ValueError(f"Cannot update order in status: {order.status}")
        
        # Update allowed fields
        allowed_fields = [
            "title", "description", "terms", "delivery_address",
            "expected_delivery_date", "contract_number", "contract_file_url"
        ]
        for field in allowed_fields:
            if field in data:
                setattr(order, field, data[field])
        
        # Update items if provided
        if "items" in data:
            # Delete existing items
            await self.db.execute(
                OrderItem.__table__.delete().where(OrderItem.order_id == order_id)
            )
            # Add new items
            await self._add_order_items(order_id, data["items"])
            # Recalculate totals
            await self._recalculate_order_totals(order_id)
        
        order.updated_by = updated_by
        await self.db.flush()
        await self.db.commit()
        await self.db.refresh(order)
        return await self.get_order(order.id)
    
    async def delete_order(self, order_id: str) -> bool:
        """Delete order (only if status is DRAFT)."""
        order = await self.get_order(order_id, include_items=False)
        if not order:
            return False
        
        if order.status != OrderStatus.DRAFT.value:
            raise ValueError(f"Cannot delete order in status: {order.status}")
        
        await self.db.delete(order)
        await self.db.flush()
        await self.db.commit()
        
        return True
    
    # ============ Order Workflow ============
    
    async def confirm_order(self, order_id: str) -> Order:
        """Confirm order (move from DRAFT to PENDING)."""
        order = await self.get_order(order_id)
        if not order:
            raise ValueError(f"Order not found: {order_id}")
        
        if order.status != OrderStatus.DRAFT.value:
            raise ValueError(f"Cannot confirm order in status: {order.status}")
        
        order.status = OrderStatus.PENDING.value
        
        await self.db.flush()
        await self.db.commit()
        await self.db.refresh(order)
        return await self.get_order(order.id)
    
    async def approve_order(self, order_id: str) -> Order:
        """Approve order (move from PENDING to CONFIRMED)."""
        order = await self.get_order(order_id)
        if not order:
            raise ValueError(f"Order not found: {order_id}")
        
        if order.status != OrderStatus.PENDING.value:
            raise ValueError(f"Cannot approve order in status: {order.status}")
        
        order.status = OrderStatus.CONFIRMED.value
        
        await self.db.flush()
        await self.db.commit()
        await self.db.refresh(order)
        return await self.get_order(order.id)
    
    async def start_processing(self, order_id: str) -> Order:
        """Start order processing."""
        order = await self.get_order(order_id)
        if not order:
            raise ValueError(f"Order not found: {order_id}")
        
        if order.status != OrderStatus.CONFIRMED.value:
            raise ValueError(f"Cannot process order in status: {order.status}")
        
        order.status = OrderStatus.PROCESSING.value
        
        await self.db.flush()
        await self.db.commit()
        await self.db.refresh(order)
        return await self.get_order(order.id)
    
    async def ship_order(
        self,
        order_id: str,
        tracking_number: Optional[str] = None
    ) -> Order:
        """Mark order as shipped."""
        order = await self.get_order(order_id)
        if not order:
            raise ValueError(f"Order not found: {order_id}")
        
        if order.status not in [OrderStatus.PROCESSING.value, OrderStatus.CONFIRMED.value]:
            raise ValueError(f"Cannot ship order in status: {order.status}")
        
        order.status = OrderStatus.SHIPPED.value
        order.shipped_at = datetime.utcnow()
        order.tracking_number = tracking_number
        
        await self.db.flush()
        await self.db.commit()
        await self.db.refresh(order)
        return await self.get_order(order.id)
    
    async def deliver_order(self, order_id: str) -> Order:
        """Mark order as delivered."""
        order = await self.get_order(order_id)
        if not order:
            raise ValueError(f"Order not found: {order_id}")
        
        if order.status != OrderStatus.SHIPPED.value:
            raise ValueError(f"Cannot deliver order in status: {order.status}")
        
        order.status = OrderStatus.DELIVERED.value
        order.delivered_at = datetime.utcnow()
        
        await self.db.flush()
        await self.db.commit()
        await self.db.refresh(order)
        return await self.get_order(order.id)
    
    async def complete_order(self, order_id: str) -> Order:
        """Complete order."""
        order = await self.get_order(order_id)
        if not order:
            raise ValueError(f"Order not found: {order_id}")
        
        if order.status not in [OrderStatus.DELIVERED.value, OrderStatus.SHIPPED.value]:
            raise ValueError(f"Cannot complete order in status: {order.status}")
        
        order.status = OrderStatus.COMPLETED.value
        
        await self.db.flush()
        await self.db.commit()
        await self.db.refresh(order)
        return await self.get_order(order.id)
    
    async def cancel_order(self, order_id: str, reason: Optional[str] = None) -> Order:
        """Cancel order."""
        order = await self.get_order(order_id)
        if not order:
            raise ValueError(f"Order not found: {order_id}")
        
        # Cannot cancel completed or already cancelled orders
        if order.status in [OrderStatus.COMPLETED.value, OrderStatus.CANCELLED.value, OrderStatus.REFUNDED.value]:
            raise ValueError(f"Cannot cancel order in status: {order.status}")
        
        order.status = OrderStatus.CANCELLED.value
        
        await self.db.flush()
        await self.db.commit()
        await self.db.refresh(order)
        return await self.get_order(order.id)
    
    # ============ Payment Management ============
    
    async def add_payment(
        self,
        order_id: str,
        amount: float,
        method: str,
        is_deposit: bool = False,
        is_final: bool = False,
        scheduled_date: Optional[datetime] = None,
        notes: Optional[str] = None,
        created_by: Optional[str] = None
    ) -> Payment:
        """Add a payment record to order."""
        order = await self.get_order(order_id)
        if not order:
            raise ValueError(f"Order not found: {order_id}")
        
        # Generate payment number
        payment_number = await self._generate_payment_number()
        
        payment = Payment(
            id=str(uuid.uuid4()),
            order_id=order_id,
            payment_number=payment_number,
            amount=amount,
            method=method,
            status=PaymentStatus.PENDING.value,
            is_deposit=is_deposit,
            is_final=is_final,
            scheduled_date=scheduled_date,
            notes=notes,
            created_by=created_by,
        )
        
        self.db.add(payment)
        await self.db.flush()
        
        # Update order payment status
        await self._update_order_payment_status(order_id)
        await self.db.commit()
        await self.db.refresh(payment)
        return payment
    
    async def record_payment(
        self,
        payment_id: str,
        transaction_id: Optional[str] = None,
        paid_at: Optional[datetime] = None
    ) -> Payment:
        """Record actual payment received."""
        payment = await self.db.get(Payment, payment_id)
        if not payment:
            raise ValueError(f"Payment not found: {payment_id}")
        
        payment.status = PaymentStatus.PAID.value
        payment.transaction_id = transaction_id
        payment.paid_at = paid_at or datetime.utcnow()
        
        await self.db.flush()
        
        # Update order payment status
        await self._update_order_payment_status(payment.order_id)
        await self.db.commit()
        await self.db.refresh(payment)
        return payment
    
    async def create_order_from_quote(
        self,
        quote_id: str,
        sales_id: str,
        expected_delivery_date: Optional[datetime] = None,
        created_by: Optional[str] = None
    ) -> Order:
        """Create order from accepted quote."""
        result = await self.db.execute(
            select(Quote).options(selectinload(Quote.items)).where(Quote.id == quote_id)
        )
        quote = result.scalar_one_or_none()
        if not quote:
            raise ValueError(f"Quote not found: {quote_id}")
        
        if quote.status != "accepted":
            raise ValueError(f"Quote must be accepted to create order, current status: {quote.status}")
        
        # Prepare items from quote
        items = []
        for quote_item in quote.items:
            items.append({
                "product_id": quote_item.product_id,
                "name": quote_item.name,
                "description": quote_item.description,
                "quantity": quote_item.quantity,
                "unit": quote_item.unit,
                "unit_price": quote_item.unit_price,
                "discount_percent": quote_item.discount_percent,
            })
        
        # Create order
        order = await self.create_order(
            customer_id=quote.customer_id,
            sales_id=sales_id,
            items=items,
            title=f"订单 - {quote.title}",
            description=quote.description,
            terms=quote.terms,
            expected_delivery_date=expected_delivery_date,
            quote_id=quote_id,
            created_by=created_by,
        )
        
        # Copy financial info from quote
        order.subtotal = quote.subtotal
        order.discount_amount = quote.discount_amount
        order.tax_rate = quote.tax_rate
        order.tax_amount = quote.tax_amount
        order.total_amount = quote.total_amount
        
        await self.db.flush()
        await self.db.refresh(order)
        return await self.get_order(order.id)
    
    # ============ Helper Methods ============
    
    async def _generate_order_number(self) -> str:
        """Generate unique order number."""
        # Format: O-YYYYMMDD-XXXX
        date_str = datetime.utcnow().strftime("%Y%m%d")
        
        # Get count of orders today
        result = await self.db.execute(
            select(func.count(Order.id))
            .where(Order.order_number.like(f"O-{date_str}-%"))
        )
        count = result.scalar() or 0
        
        return f"O-{date_str}-{count + 1:04d}"
    
    async def _generate_payment_number(self) -> str:
        """Generate unique payment number."""
        # Format: P-YYYYMMDD-XXXX
        date_str = datetime.utcnow().strftime("%Y%m%d")
        
        result = await self.db.execute(
            select(func.count(Payment.id))
            .where(Payment.payment_number.like(f"P-{date_str}-%"))
        )
        count = result.scalar() or 0
        
        return f"P-{date_str}-{count + 1:04d}"
    
    async def _add_order_items(self, order_id: str, items: List[Dict[str, Any]]):
        """Add items to order."""
        for idx, item_data in enumerate(items):
            # Get product info if product_id is provided
            product_snapshot = None
            product_id = item_data.get("product_id")
            
            if product_id:
                product = await self.db.get(Product, product_id)
                if product:
                    product_snapshot = json.dumps(
                        {
                            "id": product.id,
                            "name": product.name,
                            "code": product.code,
                            "base_price": product.base_price,
                        },
                        ensure_ascii=True,
                    )
            
            quantity = float(item_data.get("quantity", 1))
            unit_price = float(item_data.get("unit_price", 0))
            discount_percent = float(item_data.get("discount_percent", 0))
            
            subtotal = quantity * unit_price
            discount_amount = subtotal * (discount_percent / 100)
            total = subtotal - discount_amount
            
            item = OrderItem(
                id=str(uuid.uuid4()),
                order_id=order_id,
                product_id=product_id,
                name=item_data.get("name", "Unknown Item"),
                description=item_data.get("description"),
                quantity=quantity,
                unit=item_data.get("unit", "个"),
                unit_price=unit_price,
                discount_percent=discount_percent,
                discount_amount=discount_amount,
                subtotal=subtotal,
                total=total,
                sort_order=idx,
                product_snapshot=product_snapshot,
            )
            
            self.db.add(item)
        
        await self.db.flush()
    
    async def _recalculate_order_totals(self, order_id: str):
        """Recalculate order totals based on items."""
        result = await self.db.execute(
            select(
                func.sum(OrderItem.subtotal),
                func.sum(OrderItem.discount_amount),
                func.sum(OrderItem.total)
            )
            .where(OrderItem.order_id == order_id)
        )
        row = result.one()
        
        subtotal = float(row[0] or 0)
        discount_amount = float(row[1] or 0)
        total_before_tax = float(row[2] or 0)
        
        # Get order for tax rate
        order = await self.db.get(Order, order_id)
        if order:
            tax_rate = order.tax_rate or 0
            tax_amount = total_before_tax * (tax_rate / 100)
            shipping_amount = order.shipping_amount or 0
            total_amount = total_before_tax + tax_amount + shipping_amount
            
            order.subtotal = subtotal
            order.discount_amount = discount_amount
            order.tax_amount = tax_amount
            order.total_amount = total_amount
            order.remaining_amount = total_amount - (order.paid_amount or 0)
            
            await self.db.flush()
    
    async def _update_order_payment_status(self, order_id: str):
        """Update order payment status based on payments."""
        result = await self.db.execute(
            select(
                func.sum(Payment.amount).filter(Payment.status == PaymentStatus.PAID.value),
                func.count(Payment.id).filter(Payment.status == PaymentStatus.PENDING.value)
            )
            .where(Payment.order_id == order_id)
        )
        row = result.one()
        
        paid_amount = float(row[0] or 0)
        pending_count = row[1] or 0
        
        order = await self.db.get(Order, order_id)
        if order:
            order.paid_amount = paid_amount
            order.remaining_amount = order.total_amount - paid_amount
            
            # Determine payment status
            if paid_amount >= order.total_amount:
                order.payment_status = PaymentStatus.PAID.value
            elif paid_amount > 0:
                order.payment_status = PaymentStatus.PARTIAL.value
            elif pending_count > 0:
                order.payment_status = PaymentStatus.PENDING.value
            else:
                order.payment_status = PaymentStatus.PENDING.value
            
            await self.db.flush()
