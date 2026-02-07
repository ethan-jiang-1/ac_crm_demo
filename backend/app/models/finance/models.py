"""Finance management data models.

GOAL/TRACE: GOAL-FIN-001 | VS-FIN-001
primary_us: US-FIN-001, US-FIN-002
ac_ref: AC-FIN-001, AC-FIN-002, AC-FIN-003, AC-FIN-004
slice_id: VS-FIN-001
"""
from datetime import datetime
from enum import Enum

from sqlalchemy import Column, String, DateTime, Text, Float, Integer, ForeignKey, Index, Boolean
from sqlalchemy.orm import relationship

from app.core.database import Base


class AgingBucket(str, Enum):
    """Aging bucket categories."""
    CURRENT = "current"           # 当前（未到期）
    DAYS_1_30 = "1_30"            # 1-30天
    DAYS_31_60 = "31_60"          # 31-60天
    DAYS_61_90 = "61_90"          # 61-90天
    DAYS_91_180 = "91_180"        # 91-180天
    DAYS_OVER_180 = "over_180"    # 超过180天


class CollectionStatus(str, Enum):
    """Collection task status."""
    PENDING = "pending"           # 待催收
    IN_PROGRESS = "in_progress"   # 催收中
    PROMISED = "promised"         # 客户承诺付款
    DISPUTED = "disputed"         # 有争议
    REFUSED = "refused"           # 客户拒绝付款
    COMPLETED = "completed"       # 已完成
    ESCALATED = "escalated"       # 已升级


class CollectionPriority(str, Enum):
    """Collection task priority."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class ReceivableAging(Base):
    """Accounts receivable aging analysis cache."""
    
    __tablename__ = "receivable_aging"
    
    id = Column(String(36), primary_key=True, index=True)
    
    # Reference
    order_id = Column(String(36), ForeignKey("orders.id"), nullable=False, index=True)
    customer_id = Column(String(36), ForeignKey("customers.id"), nullable=False, index=True)
    
    # Aging buckets
    current_amount = Column(Float, default=0.0, comment="当前金额")
    days_1_30 = Column(Float, default=0.0, comment="1-30天")
    days_31_60 = Column(Float, default=0.0, comment="31-60天")
    days_61_90 = Column(Float, default=0.0, comment="61-90天")
    days_91_180 = Column(Float, default=0.0, comment="91-180天")
    days_over_180 = Column(Float, default=0.0, comment="超过180天")
    
    # Summary
    total_outstanding = Column(Float, default=0.0, comment="总欠款")
    
    # Due date tracking
    due_date = Column(DateTime, comment="到期日期")
    days_overdue = Column(Integer, default=0, comment="逾期天数")
    
    # Risk assessment
    risk_level = Column(String(20), default="low", comment="风险等级")
    
    # Calculation timestamp
    calculated_at = Column(DateTime, default=datetime.utcnow, comment="计算时间")
    
    # Relationships
    order = relationship("Order")
    customer = relationship("Customer")
    
    # Indexes
    __table_args__ = (
        Index('idx_aging_customer', 'customer_id'),
        Index('idx_aging_due_date', 'due_date'),
        Index('idx_aging_risk', 'risk_level'),
        Index('idx_aging_calculated', 'calculated_at'),
    )
    
    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            "id": self.id,
            "order_id": self.order_id,
            "customer_id": self.customer_id,
            "current_amount": self.current_amount,
            "days_1_30": self.days_1_30,
            "days_31_60": self.days_31_60,
            "days_61_90": self.days_61_90,
            "days_91_180": self.days_91_180,
            "days_over_180": self.days_over_180,
            "total_outstanding": self.total_outstanding,
            "due_date": self.due_date.isoformat() if self.due_date else None,
            "days_overdue": self.days_overdue,
            "risk_level": self.risk_level,
            "calculated_at": self.calculated_at.isoformat() if self.calculated_at else None,
        }


class CollectionTask(Base):
    """Collection task for overdue receivables."""
    
    __tablename__ = "collection_tasks"
    
    id = Column(String(36), primary_key=True, index=True)
    
    # Reference
    order_id = Column(String(36), ForeignKey("orders.id"), nullable=False, index=True)
    customer_id = Column(String(36), ForeignKey("customers.id"), nullable=False, index=True)
    
    # Assignment (using string ID since User is Pydantic model)
    assigned_to = Column(String(36), nullable=False, comment="负责销售ID")
    escalated_to = Column(String(36), nullable=True, comment="升级给主管ID")
    
    # Amount info
    amount_due = Column(Float, default=0.0, comment="应收金额")
    amount_collected = Column(Float, default=0.0, comment="已收金额")
    
    # Status
    status = Column(String(20), default=CollectionStatus.PENDING.value, comment="催收状态")
    priority = Column(String(20), default=CollectionPriority.MEDIUM.value, comment="优先级")
    
    # Dates
    due_date = Column(DateTime, comment="到期日期")
    promised_date = Column(DateTime, comment="承诺付款日期")
    completed_at = Column(DateTime, comment="完成时间")
    
    # Follow up
    next_follow_up_date = Column(DateTime, comment="下次跟进日期")
    follow_up_count = Column(Integer, default=0, comment="跟进次数")
    
    # Notes
    notes = Column(Text, comment="备注")
    refusal_reason = Column(Text, comment="拒绝原因")
    
    # Audit
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = Column(String(36), comment="创建人ID")
    
    # Relationships
    order = relationship("Order")
    customer = relationship("Customer")
    
    # Indexes
    __table_args__ = (
        Index('idx_collection_assigned', 'assigned_to'),
        Index('idx_collection_status', 'status'),
        Index('idx_collection_due', 'due_date'),
        Index('idx_collection_next_follow', 'next_follow_up_date'),
        Index('idx_collection_priority', 'priority'),
    )
    
    def to_dict(self, include_customer: bool = False) -> dict:
        """Convert to dictionary."""
        data = {
            "id": self.id,
            "order_id": self.order_id,
            "customer_id": self.customer_id,
            "assigned_to": self.assigned_to,
            "escalated_to": self.escalated_to,
            "amount_due": self.amount_due,
            "amount_collected": self.amount_collected,
            "status": self.status,
            "priority": self.priority,
            "due_date": self.due_date.isoformat() if self.due_date else None,
            "promised_date": self.promised_date.isoformat() if self.promised_date else None,
            "completed_at": self.completed_at.isoformat() if self.completed_at else None,
            "next_follow_up_date": self.next_follow_up_date.isoformat() if self.next_follow_up_date else None,
            "follow_up_count": self.follow_up_count,
            "notes": self.notes,
            "refusal_reason": self.refusal_reason,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }
        
        if include_customer and self.customer:
            data["customer_name"] = self.customer.name
            data["customer_contact"] = self.customer.contact_name
        
        return data


class CollectionReminder(Base):
    """Collection reminder record."""
    
    __tablename__ = "collection_reminders"
    
    id = Column(String(36), primary_key=True, index=True)
    
    # Reference
    task_id = Column(String(36), ForeignKey("collection_tasks.id"), nullable=False, index=True)
    
    # Recipient (using string ID since User is Pydantic model)
    user_id = Column(String(36), nullable=False, comment="接收人ID")
    
    # Reminder content
    reminder_type = Column(String(20), comment="提醒类型: due_soon, overdue, escalation")
    days_until_due = Column(Integer, comment="距离到期天数")
    message = Column(Text, comment="提醒内容")
    
    # Status
    is_read = Column(Boolean, default=False, comment="是否已读")
    read_at = Column(DateTime, comment="阅读时间")
    
    # Audit
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    task = relationship("CollectionTask")
    
    # Indexes
    __table_args__ = (
        Index('idx_reminder_user', 'user_id'),
        Index('idx_reminder_task', 'task_id'),
        Index('idx_reminder_unread', 'user_id', 'is_read'),
    )
    
    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            "id": self.id,
            "task_id": self.task_id,
            "user_id": self.user_id,
            "reminder_type": self.reminder_type,
            "days_until_due": self.days_until_due,
            "message": self.message,
            "is_read": self.is_read,
            "read_at": self.read_at.isoformat() if self.read_at else None,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }
