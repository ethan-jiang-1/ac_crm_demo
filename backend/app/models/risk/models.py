"""Risk management data models.

GOAL/TRACE: GOAL-RISK-001 | VS-RISK-001
primary_us: US-RISK-001, US-RISK-002
ac_ref: AC-RISK-001, AC-RISK-002, AC-RISK-003, AC-RISK-004
slice_id: VS-RISK-001
"""
from datetime import datetime
from enum import Enum

from sqlalchemy import Column, String, DateTime, Text, Float, Integer, ForeignKey, Index, Boolean, JSON
from sqlalchemy.orm import relationship

from app.core.database import Base


class HealthLevel(str, Enum):
    """Customer health level categories."""
    HEALTHY = "healthy"       # 健康 (80-100)
    ATTENTION = "attention"   # 关注 (60-79)
    RISK = "risk"             # 风险 (40-59)
    HIGH_RISK = "high_risk"   # 高危 (0-39)


class AlertLevel(str, Enum):
    """Risk alert levels."""
    LOW = "low"           # 低风险 - 系统消息
    MEDIUM = "medium"     # 中风险 - +邮件
    HIGH = "high"         # 高风险 - +企业微信+短信


class AlertStatus(str, Enum):
    """Alert status."""
    ACTIVE = "active"
    ACKNOWLEDGED = "acknowledged"
    RESOLVED = "resolved"
    IGNORED = "ignored"


class RiskSignal(str, Enum):
    """Types of risk signals."""
    OVERDUE_PAYMENT = "overdue_payment"     # 付款逾期
    NO_INTERACTION = "no_interaction"       # 长时间未互动
    COMPLAINT = "complaint"                 # 投诉记录
    ORDER_DECLINE = "order_decline"         # 订单下降
    CREDIT_EXCEEDED = "credit_exceeded"     # 信用额度超限


class CustomerHealthScore(Base):
    """Customer health score tracking."""
    
    __tablename__ = "customer_health_scores"
    
    id = Column(String(36), primary_key=True, index=True)
    
    # Reference
    customer_id = Column(String(36), ForeignKey("customers.id"), nullable=False, index=True)
    
    # Score (0-100)
    overall_score = Column(Integer, default=100, comment="综合健康度评分")
    
    # Component scores
    payment_score = Column(Integer, default=100, comment="付款健康度")
    interaction_score = Column(Integer, default=100, comment="互动健康度")
    growth_score = Column(Integer, default=100, comment="增长健康度")
    satisfaction_score = Column(Integer, default=100, comment="满意度健康度")
    
    # Level
    health_level = Column(String(20), default=HealthLevel.HEALTHY.value, comment="健康等级")
    
    # Factors affecting score
    risk_factors = Column(JSON, default=list, comment="风险因素列表")
    positive_factors = Column(JSON, default=list, comment="积极因素列表")
    
    # History
    previous_score = Column(Integer, comment="上次评分")
    score_change = Column(Integer, default=0, comment="分数变化")
    
    # Calculation timestamp
    calculated_at = Column(DateTime, default=datetime.utcnow, comment="计算时间")
    next_calculation = Column(DateTime, comment="下次计算时间")
    
    # Relationships
    customer = relationship("Customer")
    
    # Indexes
    __table_args__ = (
        Index('idx_health_customer', 'customer_id'),
        Index('idx_health_level', 'health_level'),
        Index('idx_health_score', 'overall_score'),
        Index('idx_health_calculated', 'calculated_at'),
    )
    
    def to_dict(self, include_customer: bool = False) -> dict:
        """Convert to dictionary."""
        data = {
            "id": self.id,
            "customer_id": self.customer_id,
            "overall_score": self.overall_score,
            "payment_score": self.payment_score,
            "interaction_score": self.interaction_score,
            "growth_score": self.growth_score,
            "satisfaction_score": self.satisfaction_score,
            "health_level": self.health_level,
            "risk_factors": self.risk_factors or [],
            "positive_factors": self.positive_factors or [],
            "previous_score": self.previous_score,
            "score_change": self.score_change,
            "calculated_at": self.calculated_at.isoformat() if self.calculated_at else None,
        }
        
        if include_customer and self.customer:
            data["customer_name"] = self.customer.name
            data["customer_tier"] = self.customer.tier
        
        return data


class RiskAlert(Base):
    """Risk alert record."""
    
    __tablename__ = "risk_alerts"
    
    id = Column(String(36), primary_key=True, index=True)
    
    # Reference
    customer_id = Column(String(36), ForeignKey("customers.id"), nullable=False, index=True)
    
    # Alert details
    alert_type = Column(String(50), comment="预警类型")
    alert_level = Column(String(20), default=AlertLevel.LOW.value, comment="预警等级")
    signal_type = Column(String(50), comment="风险信号类型")
    
    # Content
    title = Column(String(200), comment="预警标题")
    description = Column(Text, comment="预警描述")
    suggested_action = Column(Text, comment="建议操作")
    
    # Status
    status = Column(String(20), default=AlertStatus.ACTIVE.value, comment="状态")
    
    # Assignment (using string ID since User is Pydantic model)
    assigned_to = Column(String(36), comment="处理人")
    acknowledged_at = Column(DateTime, comment="确认时间")
    resolved_at = Column(DateTime, comment="解决时间")
    
    # Related data
    related_order_id = Column(String(36), comment="关联订单ID")
    related_payment_id = Column(String(36), comment="关联付款ID")
    
    # Audit
    created_at = Column(DateTime, default=datetime.utcnow)
    created_by = Column(String(36), comment="创建人/系统")
    
    # Relationships
    customer = relationship("Customer")
    
    # Indexes
    __table_args__ = (
        Index('idx_alert_customer', 'customer_id'),
        Index('idx_alert_level', 'alert_level'),
        Index('idx_alert_status', 'status'),
        Index('idx_alert_assigned', 'assigned_to'),
        Index('idx_alert_created', 'created_at'),
    )
    
    def to_dict(self, include_customer: bool = False) -> dict:
        """Convert to dictionary."""
        data = {
            "id": self.id,
            "customer_id": self.customer_id,
            "alert_type": self.alert_type,
            "alert_level": self.alert_level,
            "signal_type": self.signal_type,
            "title": self.title,
            "description": self.description,
            "suggested_action": self.suggested_action,
            "status": self.status,
            "assigned_to": self.assigned_to,
            "acknowledged_at": self.acknowledged_at.isoformat() if self.acknowledged_at else None,
            "resolved_at": self.resolved_at.isoformat() if self.resolved_at else None,
            "related_order_id": self.related_order_id,
            "related_payment_id": self.related_payment_id,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }
        
        if include_customer and self.customer:
            data["customer_name"] = self.customer.name
        
        return data


class RiskRule(Base):
    """Risk detection rule configuration."""
    
    __tablename__ = "risk_rules"
    
    id = Column(String(36), primary_key=True, index=True)
    
    # Rule definition
    name = Column(String(100), nullable=False, comment="规则名称")
    description = Column(Text, comment="规则描述")
    rule_type = Column(String(50), comment="规则类型")
    
    # Conditions (JSON)
    conditions = Column(JSON, comment="触发条件")
    
    # Alert configuration
    alert_level = Column(String(20), default=AlertLevel.LOW.value, comment="预警等级")
    alert_template = Column(Text, comment="预警模板")
    
    # Action
    auto_assign_to = Column(String(36), comment="自动分配给")
    auto_action = Column(String(50), comment="自动执行动作")
    
    # Status
    is_active = Column(Boolean, default=True, comment="是否启用")
    priority = Column(Integer, default=0, comment="优先级")
    
    # Audit
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = Column(String(36), comment="创建人")
    
    # Indexes
    __table_args__ = (
        Index('idx_rule_type', 'rule_type'),
        Index('idx_rule_active', 'is_active'),
    )
    
    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "rule_type": self.rule_type,
            "conditions": self.conditions,
            "alert_level": self.alert_level,
            "auto_assign_to": self.auto_assign_to,
            "auto_action": self.auto_action,
            "is_active": self.is_active,
            "priority": self.priority,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }
