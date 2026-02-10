"""Sales funnel analytics.

GOAL/TRACE: GOAL-ANALYTICS-001 | VS-ANALYTICS-001
"""
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_, or_
from sqlalchemy.orm import aliased

from app.core.time import utcnow
from app.models.customer.models import Customer, CustomerStatus
from app.models.quoting.models import Quote, QuoteStatus
from app.models.order.models import Order, OrderStatus


class SalesFunnelAnalytics:
    """Sales funnel analytics service."""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def get_funnel_overview(
        self,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None,
        sales_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """Get sales funnel overview data."""
        if not end_date:
            end_date = utcnow()
        if not start_date:
            start_date = end_date - timedelta(days=30)
        
        # Build base filters
        base_filters = [
            Customer.created_at >= start_date,
            Customer.created_at <= end_date
        ]
        if sales_id:
            base_filters.append(Customer.owner_id == sales_id)
        
        # Stage 1: Leads (Potential customers)
        leads_result = await self.db.execute(
            select(func.count(Customer.id))
            .where(and_(*base_filters))
        )
        leads_count = leads_result.scalar() or 0
        
        # Stage 2: Followed up customers
        followed_result = await self.db.execute(
            select(func.count(Customer.id))
            .where(and_(
                *base_filters,
                Customer.status.in_([
                    CustomerStatus.FOLLOWING.value,
                    CustomerStatus.QUOTED.value,
                    CustomerStatus.NEGOTIATING.value
                ])
            ))
        )
        followed_count = followed_result.scalar() or 0
        
        # Stage 3: Quoted
        quote_filters = [
            Quote.created_at >= start_date,
            Quote.created_at <= end_date
        ]
        if sales_id:
            quote_filters.append(Quote.sales_id == sales_id)
        
        quoted_result = await self.db.execute(
            select(func.count(Quote.id))
            .where(and_(*quote_filters))
        )
        quoted_count = quoted_result.scalar() or 0
        
        # Stage 4: Accepted quotes
        accepted_quotes_result = await self.db.execute(
            select(func.count(Quote.id))
            .where(and_(
                *quote_filters,
                Quote.status == QuoteStatus.ACCEPTED.value
            ))
        )
        accepted_quotes_count = accepted_quotes_result.scalar() or 0
        
        # Stage 5: Orders
        order_filters = [
            Order.created_at >= start_date,
            Order.created_at <= end_date
        ]
        if sales_id:
            order_filters.append(Order.sales_id == sales_id)
        
        orders_result = await self.db.execute(
            select(func.count(Order.id))
            .where(and_(*order_filters))
        )
        orders_count = orders_result.scalar() or 0
        
        # Stage 6: Completed orders
        completed_result = await self.db.execute(
            select(func.count(Order.id))
            .where(and_(
                *order_filters,
                Order.status == OrderStatus.COMPLETED.value
            ))
        )
        completed_count = completed_result.scalar() or 0
        
        # Calculate conversion rates
        funnel = [
            {
                "stage": "leads",
                "name": "潜在客户",
                "count": leads_count,
                "conversion_rate": 100.0,  # Base
            },
            {
                "stage": "followed",
                "name": "跟进中",
                "count": followed_count,
                "conversion_rate": (followed_count / leads_count * 100) if leads_count > 0 else 0,
            },
            {
                "stage": "quoted",
                "name": "已报价",
                "count": quoted_count,
                "conversion_rate": (quoted_count / followed_count * 100) if followed_count > 0 else 0,
            },
            {
                "stage": "accepted",
                "name": "报价接受",
                "count": accepted_quotes_count,
                "conversion_rate": (accepted_quotes_count / quoted_count * 100) if quoted_count > 0 else 0,
            },
            {
                "stage": "ordered",
                "name": "已下单",
                "count": orders_count,
                "conversion_rate": (orders_count / accepted_quotes_count * 100) if accepted_quotes_count > 0 else 0,
            },
            {
                "stage": "completed",
                "name": "已完成",
                "count": completed_count,
                "conversion_rate": (completed_count / orders_count * 100) if orders_count > 0 else 0,
            },
        ]
        
        # Calculate overall conversion rate
        overall_conversion = (completed_count / leads_count * 100) if leads_count > 0 else 0
        
        # Calculate average deal size
        avg_deal_result = await self.db.execute(
            select(func.avg(Order.total_amount))
            .where(and_(*order_filters))
        )
        avg_deal_size = avg_deal_result.scalar() or 0
        
        # Calculate total revenue
        revenue_result = await self.db.execute(
            select(func.sum(Order.total_amount))
            .where(and_(
                *order_filters,
                Order.status == OrderStatus.COMPLETED.value
            ))
        )
        total_revenue = revenue_result.scalar() or 0
        
        return {
            "period": {
                "start_date": start_date.isoformat(),
                "end_date": end_date.isoformat(),
            },
            "funnel": funnel,
            "summary": {
                "total_leads": leads_count,
                "total_orders": orders_count,
                "completed_orders": completed_count,
                "overall_conversion_rate": round(overall_conversion, 2),
                "average_deal_size": round(avg_deal_size, 2),
                "total_revenue": round(total_revenue, 2),
            }
        }
    
    async def get_sales_pipeline(
        self,
        sales_id: Optional[str] = None,
        group_by: str = "status"
    ) -> Dict[str, Any]:
        """Get current sales pipeline by status."""
        # Active quotes breakdown
        quote_filters = [Quote.status.in_([
            QuoteStatus.DRAFT.value,
            QuoteStatus.PENDING.value,
            QuoteStatus.APPROVED.value,
            QuoteStatus.SENT.value,
            QuoteStatus.ACCEPTED.value
        ])]
        if sales_id:
            quote_filters.append(Quote.sales_id == sales_id)
        
        # Group by status
        result = await self.db.execute(
            select(Quote.status, func.count(Quote.id), func.sum(Quote.total_amount))
            .where(and_(*quote_filters))
            .group_by(Quote.status)
        )
        
        quote_pipeline = []
        total_quote_value = 0
        for row in result.all():
            status, count, value = row
            value = value or 0
            total_quote_value += value
            quote_pipeline.append({
                "status": status,
                "count": count,
                "value": round(value, 2),
            })
        
        # Active orders breakdown
        order_filters = [Order.status.in_([
            OrderStatus.PENDING.value,
            OrderStatus.CONFIRMED.value,
            OrderStatus.PROCESSING.value,
            OrderStatus.SHIPPED.value,
            OrderStatus.DELIVERED.value
        ])]
        if sales_id:
            order_filters.append(Order.sales_id == sales_id)
        
        result = await self.db.execute(
            select(Order.status, func.count(Order.id), func.sum(Order.total_amount))
            .where(and_(*order_filters))
            .group_by(Order.status)
        )
        
        order_pipeline = []
        total_order_value = 0
        for row in result.all():
            status, count, value = row
            value = value or 0
            total_order_value += value
            order_pipeline.append({
                "status": status,
                "count": count,
                "value": round(value, 2),
            })
        
        return {
            "quotes": {
                "by_status": quote_pipeline,
                "total_value": round(total_quote_value, 2),
            },
            "orders": {
                "by_status": order_pipeline,
                "total_value": round(total_order_value, 2),
            },
            "total_pipeline_value": round(total_quote_value + total_order_value, 2),
        }
    
    async def get_sales_performance(
        self,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None,
        group_by: str = "day"  # day, week, month
    ) -> Dict[str, Any]:
        """Get sales performance over time."""
        if not end_date:
            end_date = utcnow()
        if not start_date:
            start_date = end_date - timedelta(days=30)
        
        # This is a simplified version - in production, use proper date truncation
        result = await self.db.execute(
            select(
                func.date(Order.created_at).label("date"),
                func.count(Order.id).label("order_count"),
                func.sum(Order.total_amount).label("revenue")
            )
            .where(and_(
                Order.created_at >= start_date,
                Order.created_at <= end_date,
                Order.status != OrderStatus.CANCELLED.value
            ))
            .group_by(func.date(Order.created_at))
            .order_by(func.date(Order.created_at))
        )
        
        performance_data = []
        total_revenue = 0
        total_orders = 0
        
        for row in result.all():
            date, order_count, revenue = row
            revenue = revenue or 0
            total_revenue += revenue
            total_orders += order_count
            performance_data.append({
                "date": date.isoformat() if date else None,
                "orders": order_count,
                "revenue": round(revenue, 2),
            })
        
        # Calculate metrics
        days_count = (end_date - start_date).days or 1
        avg_daily_revenue = total_revenue / days_count
        avg_order_value = total_revenue / total_orders if total_orders > 0 else 0
        
        return {
            "period": {
                "start_date": start_date.isoformat(),
                "end_date": end_date.isoformat(),
            },
            "data": performance_data,
            "summary": {
                "total_revenue": round(total_revenue, 2),
                "total_orders": total_orders,
                "average_daily_revenue": round(avg_daily_revenue, 2),
                "average_order_value": round(avg_order_value, 2),
            }
        }
