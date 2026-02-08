"""Quote service layer.

GOAL/TRACE: GOAL-QUOT-001 | VS-QUOT-001
primary_us: US-QUOT-001
source_us: US-QUOT-001, US-QUOT-002
sc_ref: SC-QUOT-001
ac_ref: AC-QUOT-001~006
slice_id: VS-QUOT-001
"""
import uuid
from datetime import datetime, timedelta
from typing import Optional, List, Dict, Any, Tuple

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, or_, desc, func
from sqlalchemy.orm import selectinload

from app.core.logging import logger
from app.models.quoting.models import (
    Quote, QuoteItem, QuoteTemplate, QuoteApproval,
    QuoteStatus, QuoteItemType, ApprovalStatus
)
from app.models.customer.models import Customer
from app.models.product.models import Product


class QuoteService:
    """Quote business logic service."""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    # ============ Quote CRUD ============
    
    async def create_quote(
        self,
        customer_id: str,
        sales_id: str,
        items: List[Dict[str, Any]],
        title: Optional[str] = None,
        description: Optional[str] = None,
        terms: Optional[str] = None,
        valid_days: int = 30,
        template_id: Optional[str] = None,
        created_by: Optional[str] = None
    ) -> Quote:
        """Create a new quote."""
        # Get customer info
        customer = await self.db.get(Customer, customer_id)
        if not customer:
            raise ValueError(f"Customer not found: {customer_id}")
        
        # Generate quote number
        quote_number = await self._generate_quote_number()
        
        # Create quote
        quote = Quote(
            id=str(uuid.uuid4()),
            quote_number=quote_number,
            version=1,
            customer_id=customer_id,
            customer_name=customer.name,
            customer_contact=customer.contact_name,
            customer_phone=customer.phone,
            customer_email=customer.email,
            sales_id=sales_id,
            template_id=template_id,
            title=title or f"报价单 - {customer.name}",
            description=description,
            terms=terms,
            valid_until=datetime.utcnow() + timedelta(days=valid_days),
            status=QuoteStatus.DRAFT.value,
            created_by=created_by,
        )
        
        self.db.add(quote)
        await self.db.flush()
        
        # Add items
        await self._add_quote_items(quote.id, items)
        
        # Recalculate totals
        await self._recalculate_quote_totals(quote.id)
        await self.db.commit()
        await self.db.refresh(quote)
        return await self.get_quote(quote.id)
    
    async def get_quote(self, quote_id: str, include_items: bool = True) -> Optional[Quote]:
        """Get quote by ID."""
        query = select(Quote).where(Quote.id == quote_id)
        
        if include_items:
            query = query.options(selectinload(Quote.items))
        
        result = await self.db.execute(query)
        return result.scalar_one_or_none()
    
    async def get_quote_by_number(self, quote_number: str) -> Optional[Quote]:
        """Get quote by quote number."""
        result = await self.db.execute(
            select(Quote)
            .where(Quote.quote_number == quote_number)
            .options(selectinload(Quote.items))
        )
        return result.scalar_one_or_none()
    
    async def list_quotes(
        self,
        filters: Optional[Dict[str, Any]] = None,
        limit: int = 20,
        offset: int = 0
    ) -> Tuple[List[Quote], int]:
        """List quotes with filters."""
        query = select(Quote)
        count_query = select(func.count(Quote.id))
        
        # Apply filters
        if filters:
            conditions = []
            
            if "customer_id" in filters:
                conditions.append(Quote.customer_id == filters["customer_id"])
            
            if "sales_id" in filters:
                conditions.append(Quote.sales_id == filters["sales_id"])
            
            if "status" in filters:
                conditions.append(Quote.status == filters["status"])
            
            if "status_in" in filters:
                conditions.append(Quote.status.in_(filters["status_in"]))
            
            if "min_amount" in filters:
                conditions.append(Quote.total_amount >= filters["min_amount"])
            
            if "max_amount" in filters:
                conditions.append(Quote.total_amount <= filters["max_amount"])
            
            if "keyword" in filters:
                keyword = f"%{filters['keyword']}%"
                conditions.append(
                    or_(
                        Quote.quote_number.ilike(keyword),
                        Quote.title.ilike(keyword),
                        Quote.customer_name.ilike(keyword)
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
            .order_by(desc(Quote.created_at))
            .offset(offset)
            .limit(limit)
        )
        
        result = await self.db.execute(query)
        return list(result.scalars().all()), total
    
    async def update_quote(
        self,
        quote_id: str,
        data: Dict[str, Any],
        updated_by: Optional[str] = None
    ) -> Optional[Quote]:
        """Update quote (only if status is DRAFT)."""
        quote = await self.get_quote(quote_id)
        if not quote:
            return None
        
        # Only draft quotes can be edited
        if quote.status != QuoteStatus.DRAFT.value:
            raise ValueError(f"Cannot update quote in status: {quote.status}")
        
        # Update allowed fields
        allowed_fields = ["title", "description", "terms", "valid_until"]
        for field in allowed_fields:
            if field in data:
                setattr(quote, field, data[field])
        
        # Update items if provided
        if "items" in data:
            # Delete existing items
            await self.db.execute(
                QuoteItem.__table__.delete().where(QuoteItem.quote_id == quote_id)
            )
            # Add new items
            await self._add_quote_items(quote_id, data["items"])
            # Recalculate totals
            await self._recalculate_quote_totals(quote_id)
        
        quote.updated_by = updated_by
        await self.db.flush()
        await self.db.commit()
        await self.db.refresh(quote)
        
        return quote
    
    async def delete_quote(self, quote_id: str) -> bool:
        """Delete quote (only if status is DRAFT)."""
        quote = await self.get_quote(quote_id, include_items=False)
        if not quote:
            return False
        
        if quote.status != QuoteStatus.DRAFT.value:
            raise ValueError(f"Cannot delete quote in status: {quote.status}")
        
        await self.db.delete(quote)
        await self.db.flush()
        await self.db.commit()
        
        return True
    
    # ============ Quote Workflow ============
    
    async def submit_for_approval(self, quote_id: str) -> Quote:
        """Submit quote for approval."""
        quote = await self.get_quote(quote_id)
        if not quote:
            raise ValueError(f"Quote not found: {quote_id}")
        
        if quote.status != QuoteStatus.DRAFT.value:
            raise ValueError(f"Cannot submit quote in status: {quote.status}")
        
        # Check if approval is required (amount threshold)
        if quote.total_amount > 50000:  # 5万需要审批
            quote.requires_approval = True
            quote.status = QuoteStatus.PENDING.value
            
            # Create approval records
            await self._create_approval_records(quote)
        else:
            # Auto-approve for small amounts
            quote.status = QuoteStatus.APPROVED.value
            quote.approved_at = datetime.utcnow()
        
        await self.db.flush()
        await self.db.commit()
        await self.db.refresh(quote)
        return quote
    
    async def approve_quote(
        self,
        quote_id: str,
        approver_id: str,
        approver_name: str,
        comments: Optional[str] = None
    ) -> Quote:
        """Approve a quote."""
        quote = await self.get_quote(quote_id)
        if not quote:
            raise ValueError(f"Quote not found: {quote_id}")
        
        if quote.status != QuoteStatus.PENDING.value:
            raise ValueError(f"Cannot approve quote in status: {quote.status}")
        
        # Update approval record
        result = await self.db.execute(
            select(QuoteApproval)
            .where(
                and_(
                    QuoteApproval.quote_id == quote_id,
                    QuoteApproval.approver_id == approver_id,
                    QuoteApproval.status == ApprovalStatus.PENDING.value
                )
            )
        )
        approval = result.scalar_one_or_none()
        
        if approval:
            approval.status = ApprovalStatus.APPROVED.value
            approval.comments = comments
            approval.responded_at = datetime.utcnow()
        
        # Update quote
        quote.status = QuoteStatus.APPROVED.value
        quote.approved_by = approver_id
        quote.approved_at = datetime.utcnow()
        quote.approval_notes = comments
        
        await self.db.flush()
        await self.db.commit()
        await self.db.refresh(quote)
        return quote
    
    async def reject_quote(
        self,
        quote_id: str,
        approver_id: str,
        reason: str
    ) -> Quote:
        """Reject a quote."""
        quote = await self.get_quote(quote_id)
        if not quote:
            raise ValueError(f"Quote not found: {quote_id}")
        
        if quote.status != QuoteStatus.PENDING.value:
            raise ValueError(f"Cannot reject quote in status: {quote.status}")
        
        # Update approval record
        result = await self.db.execute(
            select(QuoteApproval)
            .where(
                and_(
                    QuoteApproval.quote_id == quote_id,
                    QuoteApproval.approver_id == approver_id,
                    QuoteApproval.status == ApprovalStatus.PENDING.value
                )
            )
        )
        approval = result.scalar_one_or_none()
        
        if approval:
            approval.status = ApprovalStatus.REJECTED.value
            approval.comments = reason
            approval.responded_at = datetime.utcnow()
        
        # Update quote
        quote.status = QuoteStatus.REJECTED.value
        quote.approval_notes = reason
        
        await self.db.flush()
        await self.db.commit()
        await self.db.refresh(quote)
        return quote
    
    async def send_to_customer(self, quote_id: str) -> Quote:
        """Send quote to customer."""
        quote = await self.get_quote(quote_id)
        if not quote:
            raise ValueError(f"Quote not found: {quote_id}")
        
        if quote.status not in [QuoteStatus.DRAFT.value, QuoteStatus.APPROVED.value]:
            raise ValueError(f"Cannot send quote in status: {quote.status}")
        
        quote.status = QuoteStatus.SENT.value
        
        await self.db.flush()
        await self.db.commit()
        await self.db.refresh(quote)
        return quote
    
    async def customer_accept(self, quote_id: str, notes: Optional[str] = None) -> Quote:
        """Mark quote as accepted by customer."""
        quote = await self.get_quote(quote_id)
        if not quote:
            raise ValueError(f"Quote not found: {quote_id}")
        
        if quote.status != QuoteStatus.SENT.value:
            raise ValueError(f"Quote not sent to customer: {quote.status}")
        
        quote.status = QuoteStatus.ACCEPTED.value
        quote.customer_response_at = datetime.utcnow()
        quote.customer_notes = notes
        
        await self.db.flush()
        await self.db.commit()
        await self.db.refresh(quote)
        return quote
    
    async def customer_decline(self, quote_id: str, reason: Optional[str] = None) -> Quote:
        """Mark quote as declined by customer."""
        quote = await self.get_quote(quote_id)
        if not quote:
            raise ValueError(f"Quote not found: {quote_id}")
        
        if quote.status != QuoteStatus.SENT.value:
            raise ValueError(f"Quote not sent to customer: {quote.status}")
        
        quote.status = QuoteStatus.DECLINED.value
        quote.customer_response_at = datetime.utcnow()
        quote.customer_notes = reason
        
        await self.db.flush()
        await self.db.commit()
        await self.db.refresh(quote)
        return quote
    
    async def convert_to_order(self, quote_id: str) -> Quote:
        """Convert quote to order (mark as converted)."""
        quote = await self.get_quote(quote_id)
        if not quote:
            raise ValueError(f"Quote not found: {quote_id}")
        
        if quote.status != QuoteStatus.ACCEPTED.value:
            raise ValueError(f"Quote not accepted: {quote.status}")
        
        quote.status = QuoteStatus.CONVERTED.value
        quote.converted_at = datetime.utcnow()
        # Note: order_id would be set when actually creating the order
        
        await self.db.flush()
        await self.db.commit()
        await self.db.refresh(quote)
        return quote
    
    # ============ Quote Template ============
    
    async def create_template(
        self,
        name: str,
        code: str,
        data: Dict[str, Any],
        created_by: Optional[str] = None
    ) -> QuoteTemplate:
        """Create a quote template."""
        template = QuoteTemplate(
            id=str(uuid.uuid4()),
            name=name,
            code=code,
            description=data.get("description"),
            title_template=data.get("title_template"),
            description_template=data.get("description_template"),
            terms_template=data.get("terms_template"),
            default_valid_days=data.get("default_valid_days", 30),
            default_tax_rate=data.get("default_tax_rate", 6.0),
            items_template=data.get("items_template"),
            category=data.get("category"),
            is_active=True,
            created_by=created_by,
        )
        
        self.db.add(template)
        await self.db.flush()
        await self.db.commit()
        await self.db.refresh(template)
        
        return template
    
    async def get_template(self, template_id: str) -> Optional[QuoteTemplate]:
        """Get template by ID."""
        return await self.db.get(QuoteTemplate, template_id)
    
    async def get_template_by_code(self, code: str) -> Optional[QuoteTemplate]:
        """Get template by code."""
        result = await self.db.execute(
            select(QuoteTemplate).where(QuoteTemplate.code == code)
        )
        return result.scalar_one_or_none()
    
    async def list_templates(
        self,
        category: Optional[str] = None,
        active_only: bool = True,
        limit: int = 20,
        offset: int = 0
    ) -> Tuple[List[QuoteTemplate], int]:
        """List quote templates."""
        query = select(QuoteTemplate)
        count_query = select(func.count(QuoteTemplate.id))
        
        conditions = []
        
        if category:
            conditions.append(QuoteTemplate.category == category)
        
        if active_only:
            conditions.append(QuoteTemplate.is_active == True)
        
        if conditions:
            query = query.where(and_(*conditions))
            count_query = count_query.where(and_(*conditions))
        
        # Get total count
        count_result = await self.db.execute(count_query)
        total = count_result.scalar()
        
        # Apply pagination
        query = (
            query
            .order_by(QuoteTemplate.name)
            .offset(offset)
            .limit(limit)
        )
        
        result = await self.db.execute(query)
        return list(result.scalars().all()), total
    
    async def create_quote_from_template(
        self,
        template_id: str,
        customer_id: str,
        sales_id: str,
        overrides: Optional[Dict[str, Any]] = None
    ) -> Quote:
        """Create a quote from template."""
        template = await self.get_template(template_id)
        if not template:
            raise ValueError(f"Template not found: {template_id}")
        
        overrides = overrides or {}
        
        # Prepare data from template
        title = overrides.get("title", template.title_template)
        description = overrides.get("description", template.description_template)
        terms = overrides.get("terms", template.terms_template)
        valid_days = overrides.get("valid_days", template.default_valid_days)
        
        # Process template items
        items = []
        if template.items_template:
            for item_template in template.items_template:
                item = {
                    "product_id": item_template.get("product_id"),
                    "name": item_template.get("name"),
                    "description": item_template.get("description"),
                    "quantity": item_template.get("quantity", 1),
                    "unit": item_template.get("unit", "个"),
                    "unit_price": item_template.get("unit_price", 0),
                    "discount_percent": item_template.get("discount_percent", 0),
                    "item_type": item_template.get("item_type", QuoteItemType.PRODUCT.value),
                }
                items.append(item)
        
        # Allow override items
        if "items" in overrides:
            items = overrides["items"]
        
        return await self.create_quote(
            customer_id=customer_id,
            sales_id=sales_id,
            items=items,
            title=title,
            description=description,
            terms=terms,
            valid_days=valid_days,
            template_id=template_id,
        )
    
    # ============ Helper Methods ============
    
    async def _generate_quote_number(self) -> str:
        """Generate unique quote number."""
        # Format: Q-YYYYMMDD-XXXX
        date_str = datetime.utcnow().strftime("%Y%m%d")
        
        # Get count of quotes today
        result = await self.db.execute(
            select(func.count(Quote.id))
            .where(
                and_(
                    Quote.quote_number.like(f"Q-{date_str}-%"),
                    ~Quote.quote_number.like("%-V%")
                )
            )
        )
        count = result.scalar() or 0
        
        return f"Q-{date_str}-{count + 1:04d}"
    
    async def _add_quote_items(self, quote_id: str, items: List[Dict[str, Any]]):
        """Add items to quote."""
        for idx, item_data in enumerate(items):
            # Get product info if product_id is provided
            product_snapshot = None
            product_id = item_data.get("product_id")
            
            if product_id:
                product = await self.db.get(Product, product_id)
                if product:
                    product_snapshot = {
                        "id": product.id,
                        "name": product.name,
                        "code": product.code,
                        "base_price": product.base_price,
                    }
            
            quantity = float(item_data.get("quantity", 1))
            unit_price = float(item_data.get("unit_price", 0))
            discount_percent = float(item_data.get("discount_percent", 0))
            
            subtotal = quantity * unit_price
            discount_amount = subtotal * (discount_percent / 100)
            total = subtotal - discount_amount
            
            item = QuoteItem(
                id=str(uuid.uuid4()),
                quote_id=quote_id,
                product_id=product_id,
                item_type=item_data.get("item_type", QuoteItemType.PRODUCT.value),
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
    
    async def _recalculate_quote_totals(self, quote_id: str):
        """Recalculate quote totals based on items."""
        result = await self.db.execute(
            select(
                func.sum(QuoteItem.subtotal),
                func.sum(QuoteItem.discount_amount),
                func.sum(QuoteItem.total)
            )
            .where(QuoteItem.quote_id == quote_id)
        )
        row = result.one()
        
        subtotal = float(row[0] or 0)
        discount_amount = float(row[1] or 0)
        total_before_tax = float(row[2] or 0)
        
        # Get quote for tax rate
        quote = await self.db.get(Quote, quote_id)
        if quote:
            tax_rate = quote.tax_rate or 0
            tax_amount = total_before_tax * (tax_rate / 100)
            total_amount = total_before_tax + tax_amount
            
            quote.subtotal = subtotal
            quote.discount_amount = discount_amount
            quote.tax_amount = tax_amount
            quote.total_amount = total_amount
            
            await self.db.flush()
    
    async def _create_approval_records(self, quote: Quote):
        """Create approval records for quote."""
        # Simple single-level approval for now
        # In real scenario, this would be based on amount thresholds and role hierarchy
        
        approval = QuoteApproval(
            id=str(uuid.uuid4()),
            quote_id=quote.id,
            approver_id="manager-001",  # Default manager
            approver_name="销售经理",
            approver_role="sales_manager",
            status=ApprovalStatus.PENDING.value,
            sequence=0,
        )
        
        self.db.add(approval)
        await self.db.flush()

    # ============ AC-QUOT-005: Share Link ============

    async def generate_share_token(self, quote_id: str) -> str:
        """Generate an encrypted share token for a quote.

        AC-QUOT-005: 生成加密分享链接，客户可直接查看，无需登录
        """
        import hashlib, time
        quote = await self.get_quote(quote_id)
        if not quote:
            raise ValueError(f"Quote not found: {quote_id}")
        raw = f"{quote_id}:{quote.quote_number}:{time.time()}"
        token = hashlib.sha256(raw.encode()).hexdigest()[:24]
        quote.share_token = token
        await self.db.flush()
        await self.db.commit()
        return token

    async def get_quote_by_share_token(self, token: str) -> Optional[Quote]:
        """Retrieve a quote via its share token (public, no auth).

        AC-QUOT-005: 过期报价显示提示
        """
        result = await self.db.execute(
            select(Quote)
            .options(selectinload(Quote.items))
            .where(Quote.share_token == token)
        )
        quote = result.scalar_one_or_none()
        return quote

    async def record_expired_share_access(self, quote: Quote, token: str) -> None:
        """Record expired share access and notify sales rep.

        AC-QUOT-006: 过期报价访问需提示并通知销售代表
        """
        logger.warning(
            "QUOTE_SHARE_EXPIRED: quote_id=%s, quote_number=%s, sales_id=%s, token=%s",
            quote.id,
            quote.quote_number,
            quote.sales_id,
            token,
        )

        if quote.status in {
            QuoteStatus.DRAFT.value,
            QuoteStatus.PENDING.value,
            QuoteStatus.APPROVED.value,
            QuoteStatus.SENT.value,
        }:
            if quote.status != QuoteStatus.EXPIRED.value:
                quote.status = QuoteStatus.EXPIRED.value
                await self.db.commit()

    # ============ AC-QUOT-006: Version History ============

    async def get_version_history(self, quote_id: str) -> List[dict]:
        """Get all versions of a quote (by quote_number prefix).

        AC-QUOT-006: 展示完整版本列表，支持对比查看差异
        """
        quote = await self.get_quote(quote_id)
        if not quote:
            raise ValueError(f"Quote not found: {quote_id}")

        root = await self._resolve_version_root(quote)
        base_number = self._strip_version_suffix(root.quote_number) or root.quote_number
        version_filter = self._build_version_filter(root.id, base_number)
        result = await self.db.execute(
            select(Quote)
            .where(version_filter)
            .order_by(Quote.version)
        )
        versions = result.scalars().all()
        return [
            {
                "id": v.id,
                "version": v.version,
                "status": v.status,
                "total_amount": v.total_amount,
                "created_at": v.created_at.isoformat() if v.created_at else None,
                "updated_at": v.updated_at.isoformat() if v.updated_at else None,
            }
            for v in versions
        ]

    async def create_new_version(self, quote_id: str, created_by: str = None) -> Quote:
        """Create a new version of an existing quote (copy as draft).

        AC-QUOT-006: 版本管理 — 修改报价时自动创建新版本
        """
        original = await self.get_quote(quote_id)
        if not original:
            raise ValueError(f"Quote not found: {quote_id}")

        root = await self._resolve_version_root(original)
        base_number = self._strip_version_suffix(root.quote_number) or root.quote_number
        version_filter = self._build_version_filter(root.id, base_number)
        result = await self.db.execute(
            select(func.max(Quote.version)).where(version_filter)
        )
        max_version = result.scalar() or (root.version or 1)
        next_version = max_version + 1
        next_quote_number = (
            base_number if next_version == 1 else f"{base_number}-V{next_version}"
        )

        new_quote = Quote(
            id=str(uuid.uuid4()),
            quote_number=next_quote_number,
            version=next_version,
            customer_id=original.customer_id,
            customer_name=original.customer_name,
            customer_contact=original.customer_contact,
            customer_phone=original.customer_phone,
            customer_email=original.customer_email,
            sales_id=original.sales_id,
            template_id=original.template_id,
            title=original.title,
            description=original.description,
            terms=original.terms,
            valid_until=original.valid_until,
            subtotal=original.subtotal,
            discount_amount=original.discount_amount,
            tax_rate=original.tax_rate,
            tax_amount=original.tax_amount,
            total_amount=original.total_amount,
            currency=original.currency,
            status=QuoteStatus.DRAFT.value,
            created_by=created_by,
            parent_quote_id=root.id,
        )
        self.db.add(new_quote)
        await self.db.flush()

        # Copy items
        if original.items:
            for item in original.items:
                new_item = QuoteItem(
                    id=str(uuid.uuid4()),
                    quote_id=new_quote.id,
                    product_id=item.product_id,
                    name=item.name,
                    description=item.description,
                    item_type=item.item_type,
                    quantity=item.quantity,
                    unit=item.unit,
                    unit_price=item.unit_price,
                    discount_percent=item.discount_percent,
                    subtotal=item.subtotal,
                    discount_amount=item.discount_amount,
                    total=item.total,
                    sort_order=item.sort_order,
                )
                self.db.add(new_item)
            await self.db.flush()

        await self.db.commit()
        await self.db.refresh(new_quote)
        return await self.get_quote(new_quote.id)

    def _strip_version_suffix(self, quote_number: Optional[str]) -> Optional[str]:
        """Strip version suffix from a quote number."""
        if not quote_number:
            return quote_number
        if "-V" not in quote_number:
            return quote_number
        return quote_number.rsplit("-V", 1)[0]

    async def _resolve_version_root(self, quote: Quote) -> Quote:
        """Resolve root quote for version chain."""
        current = quote
        seen = set()
        while current.parent_quote_id and current.parent_quote_id not in seen:
            seen.add(current.parent_quote_id)
            parent = await self.db.get(Quote, current.parent_quote_id)
            if not parent:
                break
            current = parent
        return current

    def _build_version_filter(self, root_id: str, base_number: Optional[str]):
        """Build SQL filter for version group."""
        conditions = [Quote.id == root_id, Quote.parent_quote_id == root_id]
        if base_number:
            conditions.append(Quote.quote_number == base_number)
            conditions.append(Quote.quote_number.like(f"{base_number}-V%"))
        return or_(*conditions)
