"""Customer health score service.

GOAL/TRACE: GOAL-RISK-001 | VS-RISK-001
AC-RISK-001
"""
import uuid
from datetime import datetime, timedelta
from typing import Optional, List, Dict, Any

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_

from app.models.customer.models import Customer, FollowUpRecord
from app.models.order.models import Order, PaymentStatus
from app.models.risk.models import CustomerHealthScore, HealthLevel


class HealthScoreService:
    """Service for calculating and managing customer health scores."""
    
    # Score thresholds
    HEALTHY_THRESHOLD = 80
    ATTENTION_THRESHOLD = 60
    RISK_THRESHOLD = 40
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    def _calculate_level(self, score: int) -> str:
        """Calculate health level from score."""
        if score >= self.HEALTHY_THRESHOLD:
            return HealthLevel.HEALTHY.value
        elif score >= self.ATTENTION_THRESHOLD:
            return HealthLevel.ATTENTION.value
        elif score >= self.RISK_THRESHOLD:
            return HealthLevel.RISK.value
        else:
            return HealthLevel.HIGH_RISK.value
    
    async def calculate_health_score(self, customer_id: str) -> CustomerHealthScore:
        """Calculate health score for a customer.
        
        AC-RISK-001: 客户健康度评分模型
        """
        # Get customer data
        result = await self.db.execute(
            select(Customer).where(Customer.id == customer_id)
        )
        customer = result.scalar_one_or_none()
        
        if not customer:
            raise ValueError(f"Customer {customer_id} not found")
        
        # Calculate component scores
        payment_score = await self._calculate_payment_score(customer_id)
        interaction_score = await self._calculate_interaction_score(customer_id)
        growth_score = await self._calculate_growth_score(customer_id)
        satisfaction_score = await self._calculate_satisfaction_score(customer_id)
        
        # Calculate overall score (weighted average)
        overall_score = int(
            payment_score * 0.35 +
            interaction_score * 0.25 +
            growth_score * 0.25 +
            satisfaction_score * 0.15
        )
        
        # Determine health level
        health_level = self._calculate_level(overall_score)
        
        # Identify risk factors
        risk_factors = []
        positive_factors = []
        
        if payment_score < 60:
            risk_factors.append("付款记录不佳，存在逾期")
        elif payment_score > 80:
            positive_factors.append("付款及时，信用良好")
        
        if interaction_score < 60:
            risk_factors.append("长时间无互动，可能流失")
        elif interaction_score > 80:
            positive_factors.append("互动频繁，关系良好")
        
        # Check for existing score
        result = await self.db.execute(
            select(CustomerHealthScore).where(
                CustomerHealthScore.customer_id == customer_id
            )
        )
        existing = result.scalar_one_or_none()
        
        if existing:
            # Update existing
            existing.previous_score = existing.overall_score
            existing.overall_score = overall_score
            existing.payment_score = payment_score
            existing.interaction_score = interaction_score
            existing.growth_score = growth_score
            existing.satisfaction_score = satisfaction_score
            existing.health_level = health_level
            existing.risk_factors = risk_factors
            existing.positive_factors = positive_factors
            existing.score_change = overall_score - (existing.previous_score or overall_score)
            existing.calculated_at = datetime.utcnow()
            existing.next_calculation = datetime.utcnow() + timedelta(days=1)
            
            await self.db.commit()
            await self.db.refresh(existing)
            return existing
        else:
            # Create new
            score_record = CustomerHealthScore(
                id=str(uuid.uuid4()),
                customer_id=customer_id,
                overall_score=overall_score,
                payment_score=payment_score,
                interaction_score=interaction_score,
                growth_score=growth_score,
                satisfaction_score=satisfaction_score,
                health_level=health_level,
                risk_factors=risk_factors,
                positive_factors=positive_factors,
                calculated_at=datetime.utcnow(),
                next_calculation=datetime.utcnow() + timedelta(days=1),
            )
            
            self.db.add(score_record)
            await self.db.commit()
            await self.db.refresh(score_record)
            return score_record
    
    async def _calculate_payment_score(self, customer_id: str) -> int:
        """Calculate payment health score (0-100)."""
        # Get orders with payment status
        result = await self.db.execute(
            select(Order).where(
                and_(
                    Order.customer_id == customer_id,
                    Order.status.notin_(["draft", "cancelled"])
                )
            )
        )
        orders = result.scalars().all()
        
        if not orders:
            return 100  # No orders = perfect score
        
        total_orders = len(orders)
        overdue_orders = sum(1 for o in orders if o.payment_status == PaymentStatus.OVERDUE.value)
        pending_orders = sum(1 for o in orders if o.payment_status == PaymentStatus.PENDING.value)
        paid_orders = sum(1 for o in orders if o.payment_status == PaymentStatus.PAID.value)
        
        # Calculate score
        score = 100
        score -= overdue_orders * 20  # -20 per overdue
        score -= pending_orders * 5   # -5 per pending
        score += paid_orders * 2      # +2 per paid
        
        return max(0, min(100, score))
    
    async def _calculate_interaction_score(self, customer_id: str) -> int:
        """Calculate interaction health score (0-100)."""
        # Get recent follow-ups
        thirty_days_ago = datetime.utcnow() - timedelta(days=30)
        
        result = await self.db.execute(
            select(FollowUpRecord).where(
                and_(
                    FollowUpRecord.customer_id == customer_id,
                    FollowUpRecord.created_at >= thirty_days_ago
                )
            )
        )
        recent_followups = result.scalars().all()
        
        # Get last interaction
        result = await self.db.execute(
            select(FollowUpRecord).where(
                FollowUpRecord.customer_id == customer_id
            ).order_by(FollowUpRecord.created_at.desc()).limit(1)
        )
        last_followup = result.scalar_one_or_none()
        
        if not last_followup:
            return 40  # No interaction = low score
        
        days_since_last = (datetime.utcnow() - last_followup.created_at).days
        
        # Score based on recency
        if days_since_last <= 7:
            return 100
        elif days_since_last <= 14:
            return 85
        elif days_since_last <= 30:
            return 70
        elif days_since_last <= 45:
            return 55
        elif days_since_last <= 60:
            return 40
        else:
            return max(0, 100 - days_since_last)
    
    async def _calculate_growth_score(self, customer_id: str) -> int:
        """Calculate growth health score (0-100)."""
        # Compare order volume this quarter vs last quarter
        now = datetime.utcnow()
        this_quarter_start = now.replace(month=((now.month - 1) // 3) * 3 + 1, day=1)
        last_quarter_start = (this_quarter_start - timedelta(days=1)).replace(day=1)
        last_quarter_start = last_quarter_start.replace(month=((last_quarter_start.month - 1) // 3) * 3 + 1)
        
        # This quarter orders
        result = await self.db.execute(
            select(func.sum(Order.total_amount)).where(
                and_(
                    Order.customer_id == customer_id,
                    Order.created_at >= this_quarter_start,
                    Order.status.notin_(["draft", "cancelled"])
                )
            )
        )
        this_quarter_amount = result.scalar() or 0
        
        # Last quarter orders
        result = await self.db.execute(
            select(func.sum(Order.total_amount)).where(
                and_(
                    Order.customer_id == customer_id,
                    Order.created_at >= last_quarter_start,
                    Order.created_at < this_quarter_start,
                    Order.status.notin_(["draft", "cancelled"])
                )
            )
        )
        last_quarter_amount = result.scalar() or 0
        
        if last_quarter_amount == 0:
            return 80 if this_quarter_amount > 0 else 50
        
        growth_rate = (this_quarter_amount - last_quarter_amount) / last_quarter_amount
        
        if growth_rate > 0.2:
            return 100
        elif growth_rate > 0:
            return 85
        elif growth_rate > -0.1:
            return 70
        elif growth_rate > -0.3:
            return 50
        else:
            return max(0, int(100 + growth_rate * 100))
    
    async def _calculate_satisfaction_score(self, customer_id: str) -> int:
        """Calculate satisfaction score (placeholder for future implementation)."""
        # This would integrate with satisfaction surveys, NPS scores, etc.
        # For now, return a neutral score
        return 75
    
    async def get_health_score(self, customer_id: str) -> Optional[CustomerHealthScore]:
        """Get current health score for a customer."""
        result = await self.db.execute(
            select(CustomerHealthScore).where(
                CustomerHealthScore.customer_id == customer_id
            )
        )
        return result.scalar_one_or_none()
    
    async def get_health_score_summary(self) -> Dict[str, Any]:
        """Get summary of health scores across all customers."""
        # Count by level
        summary = {}
        for level in HealthLevel:
            result = await self.db.execute(
                select(func.count(CustomerHealthScore.id)).where(
                    CustomerHealthScore.health_level == level.value
                )
            )
            summary[level.value] = result.scalar()
        
        # Average score
        result = await self.db.execute(
            select(func.avg(CustomerHealthScore.overall_score))
        )
        avg_score = result.scalar() or 0
        
        # Total customers scored
        result = await self.db.execute(
            select(func.count(CustomerHealthScore.id))
        )
        total_scored = result.scalar()
        
        return {
            "distribution": summary,
            "average_score": round(float(avg_score), 2),
            "total_scored": total_scored,
            "as_of": datetime.utcnow().isoformat(),
        }
    
    async def get_at_risk_customers(
        self,
        level: Optional[str] = None,
        limit: int = 50,
    ) -> List[CustomerHealthScore]:
        """Get customers at risk."""
        query = select(CustomerHealthScore).where(
            CustomerHealthScore.health_level.in_([
                HealthLevel.RISK.value,
                HealthLevel.HIGH_RISK.value,
            ])
        )
        
        if level:
            query = query.where(CustomerHealthScore.health_level == level)
        
        query = query.order_by(CustomerHealthScore.overall_score).limit(limit)
        
        result = await self.db.execute(query)
        return result.scalars().all()
