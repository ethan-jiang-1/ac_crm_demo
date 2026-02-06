"""Product analytics.

GOAL/TRACE: GOAL-ANALYTICS-001 | VS-ANALYTICS-001
"""
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_, desc

from app.models.product.models import Product, ProductCategory, ProductStatus
from app.models.order.models import OrderItem, Order, OrderStatus


class ProductAnalytics:
    """Product analytics service."""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def get_product_performance(
        self,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None,
        limit: int = 20
    ) -> Dict[str, Any]:
        """Get top performing products."""
        if not end_date:
            end_date = datetime.utcnow()
        if not start_date:
            start_date = end_date - timedelta(days=30)
        
        # Top selling products by quantity
        result = await self.db.execute(
            select(
                Product.id,
                Product.name,
                Product.code,
                func.sum(OrderItem.quantity).label("total_quantity"),
                func.sum(OrderItem.total).label("total_revenue"),
                func.count(OrderItem.id).label("order_count")
            )
            .join(OrderItem, OrderItem.product_id == Product.id)
            .join(Order, Order.id == OrderItem.order_id)
            .where(and_(
                Order.created_at >= start_date,
                Order.created_at <= end_date,
                Order.status.in_([
                    OrderStatus.CONFIRMED.value,
                    OrderStatus.PROCESSING.value,
                    OrderStatus.SHIPPED.value,
                    OrderStatus.DELIVERED.value,
                    OrderStatus.COMPLETED.value
                ])
            ))
            .group_by(Product.id, Product.name, Product.code)
            .order_by(desc(func.sum(OrderItem.total)))
            .limit(limit)
        )
        
        top_products = []
        for row in result.all():
            product_id, name, code, quantity, revenue, orders = row
            top_products.append({
                "product_id": product_id,
                "name": name,
                "code": code,
                "quantity_sold": float(quantity or 0),
                "revenue": round(revenue or 0, 2),
                "order_count": orders,
            })
        
        # Category performance
        category_result = await self.db.execute(
            select(
                ProductCategory.name,
                func.sum(OrderItem.total).label("revenue"),
                func.sum(OrderItem.quantity).label("quantity")
            )
            .join(Product, Product.category_id == ProductCategory.id)
            .join(OrderItem, OrderItem.product_id == Product.id)
            .join(Order, Order.id == OrderItem.order_id)
            .where(and_(
                Order.created_at >= start_date,
                Order.created_at <= end_date,
                Order.status.in_([
                    OrderStatus.CONFIRMED.value,
                    OrderStatus.PROCESSING.value,
                    OrderStatus.SHIPPED.value,
                    OrderStatus.DELIVERED.value,
                    OrderStatus.COMPLETED.value
                ])
            ))
            .group_by(ProductCategory.name)
            .order_by(desc(func.sum(OrderItem.total)))
        )
        
        category_performance = [
            {
                "category": name,
                "revenue": round(revenue or 0, 2),
                "quantity": float(quantity or 0),
            }
            for name, revenue, quantity in category_result.all()
        ]
        
        return {
            "period": {
                "start_date": start_date.isoformat(),
                "end_date": end_date.isoformat(),
            },
            "top_products": top_products,
            "by_category": category_performance,
        }
    
    async def get_product_trends(
        self,
        product_id: Optional[str] = None,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None
    ) -> Dict[str, Any]:
        """Get product sales trends over time."""
        if not end_date:
            end_date = datetime.utcnow()
        if not start_date:
            start_date = end_date - timedelta(days=90)
        
        # Build query
        query = select(
            func.date_trunc('week', Order.created_at).label("week"),
            func.sum(OrderItem.quantity).label("quantity"),
            func.sum(OrderItem.total).label("revenue")
        ).join(Order, Order.id == OrderItem.order_id)
        
        if product_id:
            query = query.where(OrderItem.product_id == product_id)
        
        query = query.where(and_(
            Order.created_at >= start_date,
            Order.created_at <= end_date,
            Order.status.in_([
                OrderStatus.CONFIRMED.value,
                OrderStatus.PROCESSING.value,
                OrderStatus.SHIPPED.value,
                OrderStatus.DELIVERED.value,
                OrderStatus.COMPLETED.value
            ])
        )).group_by(func.date_trunc('week', Order.created_at)
        ).order_by(func.date_trunc('week', Order.created_at))
        
        result = await self.db.execute(query)
        
        trends = [
            {
                "period": row.week.isoformat() if row.week else None,
                "quantity": float(row.quantity or 0),
                "revenue": round(row.revenue or 0, 2),
            }
            for row in result.all()
        ]
        
        return {
            "product_id": product_id,
            "period": {
                "start_date": start_date.isoformat(),
                "end_date": end_date.isoformat(),
            },
            "trends": trends,
        }
    
    async def get_inventory_status(
        self
    ) -> Dict[str, Any]:
        """Get product inventory/status overview."""
        # Product status distribution
        status_result = await self.db.execute(
            select(Product.status, func.count(Product.id))
            .group_by(Product.status)
        )
        
        status_distribution = [
            {"status": status, "count": count}
            for status, count in status_result.all()
        ]
        
        # Category distribution
        category_result = await self.db.execute(
            select(ProductCategory.name, func.count(Product.id))
            .join(Product, Product.category_id == ProductCategory.id)
            .group_by(ProductCategory.name)
        )
        
        category_distribution = [
            {"category": name, "count": count}
            for name, count in category_result.all()
        ]
        
        # Featured products
        featured_result = await self.db.execute(
            select(Product.id, Product.name, Product.base_price)
            .where(Product.is_featured == True)
            .limit(10)
        )
        
        featured_products = [
            {
                "id": pid,
                "name": name,
                "price": price
            }
            for pid, name, price in featured_result.all()
        ]
        
        return {
            "status_distribution": status_distribution,
            "category_distribution": category_distribution,
            "featured_products": featured_products,
        }
