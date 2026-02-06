"""Customer data models.

GOAL/TRACE: GOAL-CUST-001 | VS-CUST-001
primary_us: US-CUST-001
source_us: US-CUST-001, US-CUST-002
sc_ref: SC-CUST-001
ac_ref: AC-CUST-001, AC-CUST-002, AC-CUST-003, AC-CUST-004
slice_id: VS-CUST-001
"""
from datetime import datetime
from enum import Enum
from typing import Optional

from sqlalchemy import Column, String, DateTime, Text, Float, Integer, ForeignKey, Index
from sqlalchemy.orm import relationship

from app.core.database import Base


class CustomerStatus(str, Enum):
    """Customer status."""
    POTENTIAL = "potential"      # 潜在客户
    FOLLOWING = "following"      # 跟进中
    QUOTED = "quoted"           # 已报价
    NEGOTIATING = "negotiating"  # 谈判中
    SIGNED = "signed"           # 已签约
    LOST = "lost"               # 已流失


class CustomerTier(str, Enum):
    """Customer tier based on AI scoring."""
    S = "S"  # 战略客户 (>=90分)
    A = "A"  # 重点客户 (70-89分)
    B = "B"  # 普通客户 (50-69分)
    C = "C"  # 低价值客户 (<50分)


class Customer(Base):
    """Customer model."""
    
    __tablename__ = "customers"
    
    # Primary key
    id = Column(String(36), primary_key=True, index=True)
    
    # Basic info
    name = Column(String(100), nullable=False, comment="客户名称")
    contact_name = Column(String(50), comment="联系人姓名")
    phone = Column(String(20), index=True, comment="联系电话")
    email = Column(String(100), comment="邮箱")
    
    # Company info
    industry = Column(String(50), comment="行业")
    scale = Column(String(20), comment="规模(员工数)")
    annual_revenue = Column(String(20), comment="年营收")
    region = Column(String(50), comment="地区")
    address = Column(Text, comment="详细地址")
    
    # Business info
    status = Column(String(20), default=CustomerStatus.POTENTIAL.value, comment="客户状态")
    source = Column(String(50), comment="客户来源")
    
    # AI Scoring
    score = Column(Float, default=0.0, comment="综合评分(0-100)")
    tier = Column(String(5), default=CustomerTier.C.value, comment="客户分级 S/A/B/C")
    
    # RFM scoring components
    rfm_recency = Column(Float, default=0.0, comment="最近交易得分")
    rfm_frequency = Column(Float, default=0.0, comment="交易频率得分")
    rfm_monetary = Column(Float, default=0.0, comment="交易金额得分")
    
    # Tags (JSON string for simplicity, can be normalized)
    tags = Column(Text, comment="标签(JSON)")
    
    # Data permission
    owner_id = Column(String(36), index=True, comment="负责销售ID")
    team_id = Column(String(36), index=True, comment="所属团队ID")
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_contact_at = Column(DateTime, comment="最后联系时间")
    
    # Relationships
    follow_ups = relationship("FollowUpRecord", back_populates="customer", cascade="all, delete-orphan")
    
    # Indexes
    __table_args__ = (
        Index('idx_customer_tier', 'tier'),
        Index('idx_customer_status', 'status'),
        Index('idx_customer_owner', 'owner_id'),
    )
    
    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "contact_name": self.contact_name,
            "phone": self.phone,
            "email": self.email,
            "industry": self.industry,
            "scale": self.scale,
            "annual_revenue": self.annual_revenue,
            "region": self.region,
            "address": self.address,
            "status": self.status,
            "source": self.source,
            "score": self.score,
            "tier": self.tier,
            "rfm_recency": self.rfm_recency,
            "rfm_frequency": self.rfm_frequency,
            "rfm_monetary": self.rfm_monetary,
            "tags": self.tags,
            "owner_id": self.owner_id,
            "team_id": self.team_id,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "last_contact_at": self.last_contact_at.isoformat() if self.last_contact_at else None,
        }


class FollowUpRecord(Base):
    """Customer follow-up record."""
    
    __tablename__ = "follow_up_records"
    
    id = Column(String(36), primary_key=True, index=True)
    
    # Foreign key
    customer_id = Column(String(36), ForeignKey("customers.id"), nullable=False, index=True)
    
    # Follow-up info
    follow_up_type = Column(String(20), comment="跟进方式: phone/visit/email/wechat")
    content = Column(Text, comment="跟进内容")
    
    # Next follow-up reminder
    next_follow_up_at = Column(DateTime, comment="下次跟进提醒时间")
    next_follow_up_type = Column(String(20), comment="下次跟进方式")
    
    # Sales info
    sales_id = Column(String(36), comment="跟进销售ID")
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    customer = relationship("Customer", back_populates="follow_ups")
    
    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            "id": self.id,
            "customer_id": self.customer_id,
            "follow_up_type": self.follow_up_type,
            "content": self.content,
            "next_follow_up_at": self.next_follow_up_at.isoformat() if self.next_follow_up_at else None,
            "next_follow_up_type": self.next_follow_up_type,
            "sales_id": self.sales_id,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }
