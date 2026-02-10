"""Receivable management service.

GOAL/TRACE: GOAL-FIN-001 | VS-FIN-001
AC-FIN-001, AC-FIN-002
"""
import uuid
from datetime import datetime, timedelta
from typing import Optional, List, Dict, Any

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_, or_

from app.core.time import utcnow
from app.models.order.models import Order, PaymentStatus
from app.models.finance.models import ReceivableAging, AgingBucket


class ReceivableService:
    """Service for accounts receivable management."""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def calculate_aging_analysis(
        self,
        customer_id: Optional[str] = None,
        sales_id: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Calculate accounts receivable aging analysis.
        
        AC-FIN-001: 应收账款多维视图
        """
        # Base query for unpaid orders
        query = select(Order).where(
            Order.payment_status.in_([
                PaymentStatus.PENDING.value,
                PaymentStatus.PARTIAL.value,
                PaymentStatus.OVERDUE.value,
            ])
        )
        
        if customer_id:
            query = query.where(Order.customer_id == customer_id)
        if sales_id:
            query = query.where(Order.sales_id == sales_id)
        
        result = await self.db.execute(query)
        orders = result.scalars().all()
        
        # Initialize aging buckets
        aging = {
            "current": 0.0,
            "days_1_30": 0.0,
            "days_31_60": 0.0,
            "days_61_90": 0.0,
            "days_91_180": 0.0,
            "days_over_180": 0.0,
        }
        bucket_counts = {k: 0 for k in aging.keys()}
        
        total_outstanding = 0.0
        total_orders = 0
        
        now = utcnow()
        
        for order in orders:
            remaining = order.remaining_amount or (order.total_amount - order.paid_amount)
            if remaining <= 0:
                continue
            
            total_orders += 1
            total_outstanding += remaining
            
            # Calculate days overdue
            if order.payment_status == PaymentStatus.OVERDUE.value:
                # Assume 30 days payment terms if not specified
                days_overdue = 30  # Simplified
            else:
                days_overdue = 0
            
            # Categorize into buckets
            if days_overdue <= 0:
                bucket_key = "current"
            elif days_overdue <= 30:
                bucket_key = "days_1_30"
            elif days_overdue <= 60:
                bucket_key = "days_31_60"
            elif days_overdue <= 90:
                bucket_key = "days_61_90"
            elif days_overdue <= 180:
                bucket_key = "days_91_180"
            else:
                bucket_key = "days_over_180"

            aging[bucket_key] += remaining
            bucket_counts[bucket_key] += 1

        overdue_amount = max(0.0, total_outstanding - aging["current"])
        bucket_labels = [
            ("current", "当前"),
            ("days_1_30", "1-30天"),
            ("days_31_60", "31-60天"),
            ("days_61_90", "61-90天"),
            ("days_91_180", "91-180天"),
            ("days_over_180", "180天以上"),
        ]
        buckets = [
            {
                "bucket": key,
                "label": label,
                "amount": round(aging[key], 2),
                "count": bucket_counts[key],
                "range": label,
            }
            for key, label in bucket_labels
        ]
        
        return {
            "summary": {
                "total_outstanding": round(total_outstanding, 2),
                "total_orders": total_orders,
                "total_overdue": round(overdue_amount, 2),
                "as_of": now.isoformat(),
            },
            "total_receivable": round(total_outstanding, 2),
            "overdue_amount": round(overdue_amount, 2),
            "aging_buckets": {
                k: round(v, 2) for k, v in aging.items()
            },
            "aging_percentages": {
                k: round(v / total_outstanding * 100, 2) if total_outstanding > 0 else 0
                for k, v in aging.items()
            },
            "buckets": buckets,
        }
    
    async def get_receivable_by_customer(self) -> List[Dict[str, Any]]:
        """Get receivables grouped by customer."""
        query = select(
            Order.customer_id,
            Order.customer_name,
            func.count(Order.id).label("order_count"),
            func.sum(Order.remaining_amount).label("total_due"),
            func.sum(Order.paid_amount).label("total_paid"),
            func.sum(Order.total_amount).label("total_amount"),
        ).where(
            Order.payment_status.in_([
                PaymentStatus.PENDING.value,
                PaymentStatus.PARTIAL.value,
                PaymentStatus.OVERDUE.value,
            ])
        ).group_by(Order.customer_id, Order.customer_name)
        
        result = await self.db.execute(query)
        rows = result.all()
        
        return [
            {
                "customer_id": row.customer_id,
                "customer_name": row.customer_name,
                "order_count": row.order_count,
                "total_due": round(row.total_due or 0, 2),
                "total_paid": round(row.total_paid or 0, 2),
                "total_amount": round(row.total_amount or 0, 2),
                "collection_rate": round(
                    (row.total_paid or 0) / (row.total_amount or 1) * 100, 2
                ),
            }
            for row in rows
        ]
    
    async def get_receivable_by_sales(self) -> List[Dict[str, Any]]:
        """Get receivables grouped by sales representative."""
        query = select(
            Order.sales_id,
            Order.sales_name,
            func.count(Order.id).label("order_count"),
            func.sum(Order.remaining_amount).label("total_due"),
            func.sum(Order.paid_amount).label("total_paid"),
        ).where(
            Order.payment_status.in_([
                PaymentStatus.PENDING.value,
                PaymentStatus.PARTIAL.value,
                PaymentStatus.OVERDUE.value,
            ])
        ).group_by(Order.sales_id, Order.sales_name)
        
        result = await self.db.execute(query)
        rows = result.all()
        
        return [
            {
                "sales_id": row.sales_id,
                "sales_name": row.sales_name,
                "order_count": row.order_count,
                "total_due": round(row.total_due or 0, 2),
                "total_paid": round(row.total_paid or 0, 2),
            }
            for row in rows
        ]
    
    async def get_payment_plan_vs_actual(
        self,
        start_date: datetime,
        end_date: datetime,
    ) -> Dict[str, Any]:
        """Compare payment plan vs actual payments.
        
        AC-FIN-002: 回款计划与实际对比
        """
        from app.models.order.models import Payment
        
        # Get planned payments within date range
        planned_query = select(
            func.count(Payment.id).label("count"),
            func.sum(Payment.amount).label("amount"),
        ).where(
            and_(
                Payment.scheduled_date >= start_date,
                Payment.scheduled_date <= end_date,
            )
        )
        
        planned_result = await self.db.execute(planned_query)
        planned = planned_result.one()
        
        # Get actual payments within date range
        actual_query = select(
            func.count(Payment.id).label("count"),
            func.sum(Payment.amount).label("amount"),
        ).where(
            and_(
                Payment.paid_at >= start_date,
                Payment.paid_at <= end_date,
                Payment.status == "completed",
            )
        )
        
        actual_result = await self.db.execute(actual_query)
        actual = actual_result.one()
        
        planned_amount = planned.amount or 0
        actual_amount = actual.amount or 0
        
        completion_rate = (
            (actual_amount / planned_amount * 100)
            if planned_amount > 0 else 0
        )
        
        return {
            "period": {
                "start": start_date.isoformat(),
                "end": end_date.isoformat(),
            },
            "planned": {
                "count": planned.count,
                "amount": round(planned_amount, 2),
            },
            "actual": {
                "count": actual.count,
                "amount": round(actual_amount, 2),
            },
            "variance": {
                "amount": round(actual_amount - planned_amount, 2),
                "percentage": round(completion_rate, 2),
            },
            "status": "on_track" if completion_rate >= 90 else "at_risk" if completion_rate >= 70 else "behind",
        }
    
    async def get_monthly_collection_forecast(self, months: int = 3) -> List[Dict[str, Any]]:
        """Get monthly collection forecast."""
        now = utcnow()
        forecasts = []
        
        for i in range(months):
            month_start = now.replace(day=1) + timedelta(days=32 * i)
            month_start = month_start.replace(day=1)
            month_end = (month_start + timedelta(days=32)).replace(day=1) - timedelta(days=1)
            
            forecast = await self.get_payment_plan_vs_actual(month_start, month_end)
            forecasts.append({
                "month": month_start.strftime("%Y-%m"),
                "forecast": forecast,
            })
        
        return forecasts
