"""Customer analytics.

GOAL/TRACE: GOAL-ANALYTICS-001 | VS-ANALYTICS-001
"""
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_, desc

from app.models.customer.models import Customer, CustomerTier, CustomerStatus
from app.models.order.models import Order, OrderStatus


class CustomerAnalytics:
    """Customer analytics service."""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def get_customer_distribution(
        self,
        by_tier: bool = True,
        by_status: bool = True,
        by_industry: bool = True
    ) -> Dict[str, Any]:
        """Get customer distribution analysis."""
        result = {}
        
        if by_tier:
            # Distribution by tier
            tier_result = await self.db.execute(
                select(Customer.tier, func.count(Customer.id))
                .group_by(Customer.tier)
            )
            tier_distribution = [
                {"tier": tier, "count": count, "label": self._get_tier_label(tier)}
                for tier, count in tier_result.all()
            ]
            result["by_tier"] = tier_distribution
        
        if by_status:
            # Distribution by status
            status_result = await self.db.execute(
                select(Customer.status, func.count(Customer.id))
                .group_by(Customer.status)
            )
            status_distribution = [
                {"status": status, "count": count, "label": self._get_status_label(status)}
                for status, count in status_result.all()
            ]
            result["by_status"] = status_distribution
        
        if by_industry:
            # Distribution by industry (top 10)
            industry_result = await self.db.execute(
                select(Customer.industry, func.count(Customer.id))
                .group_by(Customer.industry)
                .order_by(desc(func.count(Customer.id)))
                .limit(10)
            )
            industry_distribution = [
                {"industry": industry or "未分类", "count": count}
                for industry, count in industry_result.all()
            ]
            result["by_industry"] = industry_distribution
        
        return result
    
    async def get_customer_value_analysis(
        self,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None
    ) -> Dict[str, Any]:
        """Analyze customer lifetime value."""
        if not end_date:
            end_date = datetime.utcnow()
        if not start_date:
            start_date = end_date - timedelta(days=365)
        
        # Get customers with their order totals
        result = await self.db.execute(
            select(
                Customer.id,
                Customer.name,
                Customer.tier,
                func.count(Order.id).label("order_count"),
                func.sum(Order.total_amount).label("total_value"),
                func.avg(Order.total_amount).label("avg_order_value")
            )
            .join(Order, Order.customer_id == Customer.id)
            .where(and_(
                Order.created_at >= start_date,
                Order.created_at <= end_date,
                Order.status == OrderStatus.COMPLETED.value
            ))
            .group_by(Customer.id, Customer.name, Customer.tier)
            .order_by(desc(func.sum(Order.total_amount)))
            .limit(20)
        )
        
        top_customers = []
        for row in result.all():
            customer_id, name, tier, order_count, total_value, avg_order = row
            top_customers.append({
                "customer_id": customer_id,
                "name": name,
                "tier": tier,
                "order_count": order_count,
                "total_value": round(total_value or 0, 2),
                "average_order_value": round(avg_order or 0, 2),
            })
        
        # Calculate value distribution
        value_ranges = [
            (0, 10000, "0-1万"),
            (10000, 50000, "1-5万"),
            (50000, 100000, "5-10万"),
            (100000, 500000, "10-50万"),
            (500000, float('inf'), "50万+"),
        ]
        
        value_distribution = []
        for min_val, max_val, label in value_ranges:
            count_result = await self.db.execute(
                select(func.count(Customer.id))
                .join(Order, Order.customer_id == Customer.id)
                .where(and_(
                    Order.created_at >= start_date,
                    Order.created_at <= end_date,
                    Order.status == OrderStatus.COMPLETED.value
                ))
                .group_by(Customer.id)
                .having(and_(
                    func.sum(Order.total_amount) >= min_val,
                    func.sum(Order.total_amount) < max_val if max_val != float('inf') else True
                ))
            )
            count = len(count_result.all())
            value_distribution.append({
                "range": label,
                "count": count,
            })
        
        return {
            "period": {
                "start_date": start_date.isoformat(),
                "end_date": end_date.isoformat(),
            },
            "top_customers": top_customers,
            "value_distribution": value_distribution,
        }
    
    async def get_customer_acquisition(
        self,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None
    ) -> Dict[str, Any]:
        """Analyze customer acquisition over time."""
        if not end_date:
            end_date = datetime.utcnow()
        if not start_date:
            start_date = end_date - timedelta(days=90)
        
        # New customers by month
        result = await self.db.execute(
            select(
                func.date_trunc('month', Customer.created_at).label("month"),
                func.count(Customer.id).label("count")
            )
            .where(and_(
                Customer.created_at >= start_date,
                Customer.created_at <= end_date
            ))
            .group_by(func.date_trunc('month', Customer.created_at))
            .order_by(func.date_trunc('month', Customer.created_at))
        )
        
        acquisition_data = [
            {
                "month": row.month.isoformat() if row.month else None,
                "new_customers": row.count
            }
            for row in result.all()
        ]
        
        # Customer sources
        source_result = await self.db.execute(
            select(Customer.source, func.count(Customer.id))
            .where(and_(
                Customer.created_at >= start_date,
                Customer.created_at <= end_date
            ))
            .group_by(Customer.source)
        )
        
        sources = [
            {"source": source or "未知", "count": count}
            for source, count in source_result.all()
        ]
        
        return {
            "period": {
                "start_date": start_date.isoformat(),
                "end_date": end_date.isoformat(),
            },
            "acquisition_by_month": acquisition_data,
            "by_source": sources,
        }
    
    async def get_customer_rfm_analysis(
        self,
        limit: int = 100
    ) -> Dict[str, Any]:
        """RFM (Recency, Frequency, Monetary) analysis."""
        # This requires the RFM fields to be populated
        # For now, return a basic structure
        
        result = await self.db.execute(
            select(Customer)
            .where(and_(
                Customer.rfm_recency > 0,
                Customer.rfm_frequency > 0,
                Customer.rfm_monetary > 0
            ))
            .order_by(desc(Customer.score))
            .limit(limit)
        )
        
        customers = result.scalars().all()
        
        rfm_data = []
        for customer in customers:
            rfm_data.append({
                "customer_id": customer.id,
                "name": customer.name,
                "tier": customer.tier,
                "recency_score": customer.rfm_recency,
                "frequency_score": customer.rfm_frequency,
                "monetary_score": customer.rfm_monetary,
                "total_score": customer.score,
            })
        
        # Segment customers by score
        segments = {
            "champions": [],      # High RFM
            "loyal": [],          # High FM, moderate R
            "potential": [],      # Moderate RFM
            "new": [],            # High R, low FM
            "at_risk": [],        # Low R, high FM
            "lost": [],           # Low RFM
        }
        
        for customer in rfm_data:
            r, f, m = customer["recency_score"], customer["frequency_score"], customer["monetary_score"]
            
            if r >= 80 and f >= 80 and m >= 80:
                segments["champions"].append(customer)
            elif f >= 70 and m >= 70:
                segments["loyal"].append(customer)
            elif r >= 70 and f <= 40 and m <= 40:
                segments["new"].append(customer)
            elif r <= 40 and f >= 60 and m >= 60:
                segments["at_risk"].append(customer)
            elif r <= 40 and f <= 40 and m <= 40:
                segments["lost"].append(customer)
            else:
                segments["potential"].append(customer)
        
        return {
            "rfm_data": rfm_data[:20],  # Top 20
            "segments": {
                key: {
                    "count": len(value),
                    "customers": value[:5]  # Sample
                }
                for key, value in segments.items()
            }
        }
    
    def _get_tier_label(self, tier: str) -> str:
        """Get tier label."""
        labels = {
            "S": "战略客户",
            "A": "重点客户",
            "B": "普通客户",
            "C": "低价值客户",
        }
        return labels.get(tier, tier)
    
    def _get_status_label(self, status: str) -> str:
        """Get status label."""
        labels = {
            "potential": "潜在客户",
            "following": "跟进中",
            "quoted": "已报价",
            "negotiating": "谈判中",
            "signed": "已签约",
            "lost": "已流失",
        }
        return labels.get(status, status)
