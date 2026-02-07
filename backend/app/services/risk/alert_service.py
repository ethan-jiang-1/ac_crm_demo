"""Risk alert service.

GOAL/TRACE: GOAL-RISK-001 | VS-RISK-001
AC-RISK-002
"""
import uuid
from datetime import datetime, timedelta
from typing import Optional, List, Dict, Any

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_

from app.models.customer.models import Customer
from app.models.order.models import Order, PaymentStatus
from app.models.risk.models import (
    RiskAlert, AlertLevel, AlertStatus, RiskSignal, RiskRule
)


class AlertService:
    """Service for risk alert management."""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def create_alert(
        self,
        customer_id: str,
        alert_type: str,
        alert_level: str,
        signal_type: str,
        title: str,
        description: str,
        suggested_action: Optional[str] = None,
        assigned_to: Optional[str] = None,
        related_order_id: Optional[str] = None,
        related_payment_id: Optional[str] = None,
    ) -> RiskAlert:
        """Create a new risk alert."""
        alert = RiskAlert(
            id=str(uuid.uuid4()),
            customer_id=customer_id,
            alert_type=alert_type,
            alert_level=alert_level,
            signal_type=signal_type,
            title=title,
            description=description,
            suggested_action=suggested_action,
            assigned_to=assigned_to,
            related_order_id=related_order_id,
            related_payment_id=related_payment_id,
            status=AlertStatus.ACTIVE.value,
            created_at=datetime.utcnow(),
        )
        
        self.db.add(alert)
        await self.db.commit()
        await self.db.refresh(alert)
        
        return alert
    
    async def detect_overdue_alerts(self) -> List[RiskAlert]:
        """Detect overdue payment alerts.
        
        AC-RISK-002: 风险信号识别与预警 - 付款逾期
        """
        alerts_created = []
        
        # Find orders with overdue payments
        result = await self.db.execute(
            select(Order, Customer).join(Customer).where(
                and_(
                    Order.payment_status == PaymentStatus.OVERDUE.value,
                    Order.status.notin_(["draft", "cancelled", "refunded"])
                )
            )
        )
        overdue_orders = result.all()
        
        for order, customer in overdue_orders:
            # Calculate days overdue
            days_overdue = 15  # Simplified - would calculate from due date
            
            # Determine alert level based on overdue days
            if days_overdue >= 30:
                level = AlertLevel.HIGH.value
            elif days_overdue >= 15:
                level = AlertLevel.MEDIUM.value
            else:
                level = AlertLevel.LOW.value
            
            # Check if alert already exists
            existing = await self.db.execute(
                select(RiskAlert).where(
                    and_(
                        RiskAlert.customer_id == customer.id,
                        RiskAlert.signal_type == RiskSignal.OVERDUE_PAYMENT.value,
                        RiskAlert.related_order_id == order.id,
                        RiskAlert.status == AlertStatus.ACTIVE.value,
                    )
                )
            )
            
            if existing.scalar_one_or_none():
                continue  # Alert already exists
            
            # Create alert
            alert = await self.create_alert(
                customer_id=customer.id,
                alert_type="payment_overdue",
                alert_level=level,
                signal_type=RiskSignal.OVERDUE_PAYMENT.value,
                title=f"客户 {customer.name} 账款逾期 {days_overdue} 天",
                description=f"订单 {order.order_number} 已逾期 {days_overdue} 天，金额 {order.remaining_amount} 元",
                suggested_action="启动催收流程，联系客户确认付款计划",
                assigned_to=order.sales_id,
                related_order_id=order.id,
            )
            alerts_created.append(alert)
        
        return alerts_created
    
    async def detect_inactivity_alerts(self) -> List[RiskAlert]:
        """Detect customer inactivity alerts.
        
        AC-RISK-002: 风险信号识别与预警 - 长时间未互动
        """
        from app.models.customer.models import FollowUpRecord
        
        alerts_created = []
        
        # Get important customers (tier A and above)
        result = await self.db.execute(
            select(Customer).where(
                Customer.tier.in_(["S", "A"])
            )
        )
        important_customers = result.scalars().all()
        
        forty_five_days_ago = datetime.utcnow() - timedelta(days=45)
        
        for customer in important_customers:
            # Check last interaction
            result = await self.db.execute(
                select(FollowUpRecord).where(
                    FollowUpRecord.customer_id == customer.id
                ).order_by(FollowUpRecord.created_at.desc()).limit(1)
            )
            last_interaction = result.scalar_one_or_none()
            
            if last_interaction and last_interaction.created_at > forty_five_days_ago:
                continue  # Recently interacted
            
            # Check if alert already exists
            existing = await self.db.execute(
                select(RiskAlert).where(
                    and_(
                        RiskAlert.customer_id == customer.id,
                        RiskAlert.signal_type == RiskSignal.NO_INTERACTION.value,
                        RiskAlert.status == AlertStatus.ACTIVE.value,
                    )
                )
            )
            
            if existing.scalar_one_or_none():
                continue
            
            days_inactive = 45 if not last_interaction else (
                datetime.utcnow() - last_interaction.created_at
            ).days
            
            # Create alert
            alert = await self.create_alert(
                customer_id=customer.id,
                alert_type="customer_inactivity",
                alert_level=AlertLevel.LOW.value,
                signal_type=RiskSignal.NO_INTERACTION.value,
                title=f"重要客户 {customer.name} {days_inactive} 天无互动",
                description=f"A级客户 {customer.name} 已连续 {days_inactive} 天无任何互动记录",
                suggested_action="建议联系客户，了解近况，防止流失",
            )
            alerts_created.append(alert)
        
        return alerts_created
    
    async def run_risk_detection(self) -> Dict[str, Any]:
        """Run all risk detection rules."""
        results = {
            "overdue_alerts": 0,
            "inactivity_alerts": 0,
            "total_created": 0,
            "run_at": datetime.utcnow().isoformat(),
        }
        
        # Detect overdue alerts
        overdue = await self.detect_overdue_alerts()
        results["overdue_alerts"] = len(overdue)
        
        # Detect inactivity alerts
        inactive = await self.detect_inactivity_alerts()
        results["inactivity_alerts"] = len(inactive)
        
        results["total_created"] = len(overdue) + len(inactive)
        
        return results
    
    async def get_alerts(
        self,
        status: Optional[str] = None,
        level: Optional[str] = None,
        assigned_to: Optional[str] = None,
        customer_id: Optional[str] = None,
        limit: int = 50,
        offset: int = 0,
    ) -> List[RiskAlert]:
        """Get alerts with filters."""
        query = select(RiskAlert)
        
        if status:
            query = query.where(RiskAlert.status == status)
        if level:
            query = query.where(RiskAlert.alert_level == level)
        if assigned_to:
            query = query.where(RiskAlert.assigned_to == assigned_to)
        if customer_id:
            query = query.where(RiskAlert.customer_id == customer_id)
        
        query = query.order_by(RiskAlert.created_at.desc())
        query = query.offset(offset).limit(limit)
        
        result = await self.db.execute(query)
        return result.scalars().all()
    
    async def acknowledge_alert(
        self,
        alert_id: str,
        user_id: str,
    ) -> RiskAlert:
        """Acknowledge an alert."""
        result = await self.db.execute(
            select(RiskAlert).where(RiskAlert.id == alert_id)
        )
        alert = result.scalar_one_or_none()
        
        if not alert:
            raise ValueError(f"Alert {alert_id} not found")
        
        alert.status = AlertStatus.ACKNOWLEDGED.value
        alert.assigned_to = user_id
        alert.acknowledged_at = datetime.utcnow()
        
        await self.db.commit()
        await self.db.refresh(alert)
        
        return alert
    
    async def resolve_alert(
        self,
        alert_id: str,
        resolution_notes: Optional[str] = None,
    ) -> RiskAlert:
        """Resolve an alert."""
        result = await self.db.execute(
            select(RiskAlert).where(RiskAlert.id == alert_id)
        )
        alert = result.scalar_one_or_none()
        
        if not alert:
            raise ValueError(f"Alert {alert_id} not found")
        
        alert.status = AlertStatus.RESOLVED.value
        alert.resolved_at = datetime.utcnow()
        
        if resolution_notes:
            alert.description += f"\n\n[解决备注] {resolution_notes}"
        
        await self.db.commit()
        await self.db.refresh(alert)
        
        return alert
    
    async def get_alert_dashboard(self) -> Dict[str, Any]:
        """Get alert dashboard summary."""
        now = datetime.utcnow()
        
        # Count by status
        status_counts = {}
        for status in AlertStatus:
            result = await self.db.execute(
                select(func.count(RiskAlert.id)).where(
                    RiskAlert.status == status.value
                )
            )
            status_counts[status.value] = result.scalar()
        
        # Count by level
        level_counts = {}
        for level in AlertLevel:
            result = await self.db.execute(
                select(func.count(RiskAlert.id)).where(
                    RiskAlert.alert_level == level.value
                )
            )
            level_counts[level.value] = result.scalar()
        
        # Recent alerts (last 24 hours)
        yesterday = now - timedelta(days=1)
        result = await self.db.execute(
            select(func.count(RiskAlert.id)).where(
                RiskAlert.created_at >= yesterday
            )
        )
        recent_count = result.scalar()
        
        return {
            "by_status": status_counts,
            "by_level": level_counts,
            "recent_24h": recent_count,
            "as_of": now.isoformat(),
        }
    
    async def get_alert(self, alert_id: str) -> Optional[RiskAlert]:
        """Get a specific alert."""
        result = await self.db.execute(
            select(RiskAlert).where(RiskAlert.id == alert_id)
        )
        return result.scalar_one_or_none()
