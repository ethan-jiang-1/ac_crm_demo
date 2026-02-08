"""Opportunity and funnel data models.

GOAL/TRACE: GOAL-SALE-001 | VS-SALE-001 | US-SALE-001,US-SALE-002,US-SALE-003 | SC-SALE-001
Primary: US-SALE-001
Slice: VS-SALE-001
"""
from datetime import datetime
from enum import Enum

from sqlalchemy import Column, String, DateTime, Text, Float, Integer, ForeignKey, Index
from sqlalchemy.orm import relationship

from app.core.database import Base


class OpportunityStatus(str, Enum):
    """Opportunity lifecycle status."""
    OPEN = "open"
    WON = "won"
    LOST = "lost"


class OpportunityStage(str, Enum):
    """Default opportunity stages."""
    LEAD = "lead"
    NEEDS = "needs_confirmation"
    PROPOSAL = "proposal"
    QUOTE = "quote"
    NEGOTIATION = "negotiation"
    WON = "won"
    LOST = "lost"


class Opportunity(Base):
    """Opportunity model."""

    __tablename__ = "opportunities"

    id = Column(String(36), primary_key=True, index=True)
    opportunity_number = Column(String(50), unique=True, nullable=False, index=True, comment="商机编号")

    customer_id = Column(String(36), ForeignKey("customers.id"), nullable=False, index=True, comment="客户ID")
    customer_name = Column(String(100), comment="客户名称(快照)")
    customer_contact = Column(String(50), comment="联系人(快照)")
    customer_phone = Column(String(20), comment="联系电话(快照)")

    owner_id = Column(String(36), index=True, comment="负责销售ID")
    owner_name = Column(String(50), comment="负责销售姓名(快照)")
    team_id = Column(String(36), index=True, comment="所属团队ID")

    title = Column(String(200), nullable=False, comment="商机标题")
    description = Column(Text, comment="商机描述")
    requirements = Column(Text, comment="需求描述")
    source = Column(String(50), comment="商机来源")

    stage = Column(String(30), default=OpportunityStage.LEAD.value, comment="当前阶段")
    status = Column(String(20), default=OpportunityStatus.OPEN.value, comment="商机状态")
    stage_entered_at = Column(DateTime, default=datetime.utcnow, comment="进入当前阶段时间")

    expected_amount = Column(Float, default=0.0, comment="预计金额")
    probability = Column(Float, default=0.0, comment="成交概率(0-100)")
    expected_close_date = Column(DateTime, comment="预计成交日期")
    actual_amount = Column(Float, default=0.0, comment="实际成交金额")

    last_follow_up_at = Column(DateTime, comment="最后跟进时间")
    next_follow_up_at = Column(DateTime, comment="下次跟进时间")
    last_activity_at = Column(DateTime, comment="最后活动时间")

    lost_reason = Column(String(50), comment="丢单原因")
    competitor_name = Column(String(100), comment="竞品名称")
    improvement_suggestion = Column(Text, comment="改进建议")
    closed_at = Column(DateTime, comment="关闭时间")

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = Column(String(36), comment="创建人ID")
    updated_by = Column(String(36), comment="更新人ID")

    customer = relationship("Customer", backref="opportunities")
    stage_history = relationship(
        "OpportunityStageHistory",
        back_populates="opportunity",
        cascade="all, delete-orphan"
    )

    __table_args__ = (
        Index("idx_opportunity_stage", "stage"),
        Index("idx_opportunity_status", "status"),
        Index("idx_opportunity_owner", "owner_id"),
        Index("idx_opportunity_team", "team_id"),
        Index("idx_opportunity_created", "created_at"),
    )

    def to_dict(self, include_history: bool = False) -> dict:
        """Convert to dictionary."""
        data = {
            "id": self.id,
            "opportunity_number": self.opportunity_number,
            "customer_id": self.customer_id,
            "customer_name": self.customer_name,
            "customer_contact": self.customer_contact,
            "customer_phone": self.customer_phone,
            "owner_id": self.owner_id,
            "owner_name": self.owner_name,
            "team_id": self.team_id,
            "title": self.title,
            "description": self.description,
            "requirements": self.requirements,
            "source": self.source,
            "stage": self.stage,
            "status": self.status,
            "stage_entered_at": self.stage_entered_at.isoformat() if self.stage_entered_at else None,
            "expected_amount": self.expected_amount,
            "probability": self.probability,
            "expected_close_date": self.expected_close_date.isoformat() if self.expected_close_date else None,
            "actual_amount": self.actual_amount,
            "last_follow_up_at": self.last_follow_up_at.isoformat() if self.last_follow_up_at else None,
            "next_follow_up_at": self.next_follow_up_at.isoformat() if self.next_follow_up_at else None,
            "last_activity_at": self.last_activity_at.isoformat() if self.last_activity_at else None,
            "lost_reason": self.lost_reason,
            "competitor_name": self.competitor_name,
            "improvement_suggestion": self.improvement_suggestion,
            "closed_at": self.closed_at.isoformat() if self.closed_at else None,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "created_by": self.created_by,
            "updated_by": self.updated_by,
        }

        if include_history and self.stage_history:
            data["stage_history"] = [h.to_dict() for h in self.stage_history]

        return data


class OpportunityStageHistory(Base):
    """Stage transition history."""

    __tablename__ = "opportunity_stage_history"

    id = Column(String(36), primary_key=True, index=True)
    opportunity_id = Column(
        String(36),
        ForeignKey("opportunities.id"),
        nullable=False,
        index=True,
        comment="商机ID"
    )
    from_stage = Column(String(30), comment="原阶段")
    to_stage = Column(String(30), comment="目标阶段")
    changed_by = Column(String(36), comment="操作人ID")
    changed_at = Column(DateTime, default=datetime.utcnow, comment="变更时间")
    notes = Column(Text, comment="备注")

    opportunity = relationship("Opportunity", back_populates="stage_history")

    __table_args__ = (
        Index("idx_stage_history_opportunity", "opportunity_id"),
        Index("idx_stage_history_changed_at", "changed_at"),
    )

    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            "id": self.id,
            "opportunity_id": self.opportunity_id,
            "from_stage": self.from_stage,
            "to_stage": self.to_stage,
            "changed_by": self.changed_by,
            "changed_at": self.changed_at.isoformat() if self.changed_at else None,
            "notes": self.notes,
        }


class FunnelStats(Base):
    """Funnel statistics snapshot."""

    __tablename__ = "funnel_stats"

    id = Column(String(36), primary_key=True, index=True)
    team_id = Column(String(36), index=True, comment="团队ID")
    period_start = Column(DateTime, comment="统计周期开始")
    period_end = Column(DateTime, comment="统计周期结束")
    stage = Column(String(30), comment="阶段")
    opportunity_count = Column(Integer, default=0, comment="商机数量")
    total_amount = Column(Float, default=0.0, comment="商机总金额")
    conversion_rate = Column(Float, default=0.0, comment="阶段转化率")
    avg_days_in_stage = Column(Float, default=0.0, comment="平均停留天数")
    generated_at = Column(DateTime, default=datetime.utcnow, comment="生成时间")

    __table_args__ = (
        Index("idx_funnel_stats_team", "team_id"),
        Index("idx_funnel_stats_period", "period_start", "period_end"),
    )

    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            "id": self.id,
            "team_id": self.team_id,
            "period_start": self.period_start.isoformat() if self.period_start else None,
            "period_end": self.period_end.isoformat() if self.period_end else None,
            "stage": self.stage,
            "opportunity_count": self.opportunity_count,
            "total_amount": self.total_amount,
            "conversion_rate": self.conversion_rate,
            "avg_days_in_stage": self.avg_days_in_stage,
            "generated_at": self.generated_at.isoformat() if self.generated_at else None,
        }
