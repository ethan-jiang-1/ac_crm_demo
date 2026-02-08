"""Quoting data models.

GOAL/TRACE: GOAL-QUOTE-001 | VS-QUOTE-001
primary_us: US-QUOTE-001
source_us: US-QUOTE-001, US-QUOTE-002, US-QUOTE-003
sc_ref: SC-QUOTE-001
ac_ref: AC-QUOTE-001, AC-QUOTE-002, AC-QUOTE-003
slice_id: VS-QUOTE-001
"""
from datetime import datetime
from enum import Enum
from typing import Optional, List

from sqlalchemy import Column, String, DateTime, Text, Float, Integer, ForeignKey, Index, Boolean, JSON
from sqlalchemy.orm import relationship

from app.core.database import Base


class QuoteStatus(str, Enum):
    """Quote status workflow."""
    DRAFT = "draft"              # 草稿
    PENDING = "pending"          # 待审批
    APPROVED = "approved"        # 已批准
    REJECTED = "rejected"        # 已拒绝
    SENT = "sent"                # 已发送给客户
    ACCEPTED = "accepted"        # 客户已接受
    DECLINED = "declined"        # 客户已拒绝
    EXPIRED = "expired"          # 已过期
    CONVERTED = "converted"      # 已转订单


class QuoteItemType(str, Enum):
    """Quote line item type."""
    PRODUCT = "product"          # 标准产品
    SERVICE = "service"          # 服务
    CUSTOM = "custom"            # 定制项目
    DISCOUNT = "discount"        # 折扣
    TAX = "tax"                  # 税费


class ApprovalStatus(str, Enum):
    """Approval record status."""
    PENDING = "pending"          # 待审批
    APPROVED = "approved"        # 已批准
    REJECTED = "rejected"        # 已拒绝


class Quote(Base):
    """Quote/Proposal model."""
    
    __tablename__ = "quotes"
    
    id = Column(String(36), primary_key=True, index=True)
    
    # Quote identification
    quote_number = Column(String(50), unique=True, nullable=False, index=True, comment="报价单编号")
    version = Column(Integer, default=1, comment="版本号")
    
    # Customer info (snapshot at creation time)
    customer_id = Column(String(36), ForeignKey("customers.id"), nullable=False, index=True, comment="客户ID")
    customer_name = Column(String(100), comment="客户名称(快照)")
    customer_contact = Column(String(50), comment="联系人(快照)")
    customer_phone = Column(String(20), comment="联系电话(快照)")
    customer_email = Column(String(100), comment="联系邮箱(快照)")
    
    # Sales info
    sales_id = Column(String(36), index=True, comment="负责销售ID")
    sales_name = Column(String(50), comment="销售姓名(快照)")
    
    # Template reference
    template_id = Column(String(36), ForeignKey("quote_templates.id"), nullable=True, comment="使用的模板ID")
    
    # Quote details
    title = Column(String(200), comment="报价标题")
    description = Column(Text, comment="报价说明")
    terms = Column(Text, comment="商务条款")
    valid_until = Column(DateTime, comment="有效期至")
    
    # Pricing summary
    subtotal = Column(Float, default=0.0, comment="小计金额")
    discount_amount = Column(Float, default=0.0, comment="折扣金额")
    tax_rate = Column(Float, default=0.0, comment="税率(%)")
    tax_amount = Column(Float, default=0.0, comment="税费金额")
    total_amount = Column(Float, default=0.0, comment="总计金额")
    currency = Column(String(3), default="CNY", comment="货币")
    
    # Status workflow
    status = Column(String(20), default=QuoteStatus.DRAFT.value, comment="报价状态")
    
    # Approval workflow
    requires_approval = Column(Boolean, default=False, comment="是否需要审批")
    approved_by = Column(String(36), comment="审批人ID")
    approved_at = Column(DateTime, comment="审批时间")
    approval_notes = Column(Text, comment="审批备注")
    
    # Customer response
    customer_response_at = Column(DateTime, comment="客户响应时间")
    customer_notes = Column(Text, comment="客户备注")
    
    # Conversion
    order_id = Column(String(36), comment="转订单后的订单ID")
    converted_at = Column(DateTime, comment="转订单时间")

    # Share link (AC-QUOT-005)
    share_token = Column(String(64), unique=True, nullable=True, index=True, comment="分享链接token")

    # Version management (AC-QUOT-006)
    parent_quote_id = Column(String(36), ForeignKey("quotes.id"), nullable=True, comment="父版本报价ID")
    
    # Audit
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = Column(String(36), comment="创建人ID")
    updated_by = Column(String(36), comment="更新人ID")
    
    # Relationships
    customer = relationship("Customer", backref="quotes")
    items = relationship("QuoteItem", back_populates="quote", cascade="all, delete-orphan")
    template = relationship("QuoteTemplate", backref="quotes")
    approvals = relationship("QuoteApproval", back_populates="quote", cascade="all, delete-orphan")
    
    # Indexes
    __table_args__ = (
        Index('idx_quote_status', 'status'),
        Index('idx_quote_sales', 'sales_id'),
        Index('idx_quote_customer', 'customer_id'),
        Index('idx_quote_valid', 'valid_until'),
    )
    
    def to_dict(self, include_items: bool = False) -> dict:
        """Convert to dictionary."""
        data = {
            "id": self.id,
            "quote_number": self.quote_number,
            "version": self.version,
            "customer_id": self.customer_id,
            "customer_name": self.customer_name,
            "customer_contact": self.customer_contact,
            "customer_phone": self.customer_phone,
            "customer_email": self.customer_email,
            "sales_id": self.sales_id,
            "sales_name": self.sales_name,
            "template_id": self.template_id,
            "title": self.title,
            "description": self.description,
            "terms": self.terms,
            "valid_until": self.valid_until.isoformat() if self.valid_until else None,
            "subtotal": self.subtotal,
            "discount_amount": self.discount_amount,
            "tax_rate": self.tax_rate,
            "tax_amount": self.tax_amount,
            "total_amount": self.total_amount,
            "currency": self.currency,
            "status": self.status,
            "requires_approval": self.requires_approval,
            "approved_by": self.approved_by,
            "approved_at": self.approved_at.isoformat() if self.approved_at else None,
            "approval_notes": self.approval_notes,
            "customer_response_at": self.customer_response_at.isoformat() if self.customer_response_at else None,
            "customer_notes": self.customer_notes,
            "order_id": self.order_id,
            "converted_at": self.converted_at.isoformat() if self.converted_at else None,
            "share_token": self.share_token,
            "parent_quote_id": self.parent_quote_id,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "created_by": self.created_by,
        }
        
        if include_items and self.items:
            data["items"] = [item.to_dict() for item in self.items]
        
        return data


class QuoteItem(Base):
    """Quote line item."""
    
    __tablename__ = "quote_items"
    
    id = Column(String(36), primary_key=True, index=True)
    
    # Foreign key
    quote_id = Column(String(36), ForeignKey("quotes.id"), nullable=False, index=True)
    
    # Item reference (optional link to product)
    product_id = Column(String(36), ForeignKey("products.id"), nullable=True, comment="关联产品ID")
    
    # Item details
    item_type = Column(String(20), default=QuoteItemType.PRODUCT.value, comment="项目类型")
    name = Column(String(200), nullable=False, comment="项目名称")
    description = Column(Text, comment="项目描述")
    
    # Pricing
    quantity = Column(Float, default=1.0, comment="数量")
    unit = Column(String(20), default="个", comment="单位")
    unit_price = Column(Float, default=0.0, comment="单价")
    discount_percent = Column(Float, default=0.0, comment="折扣率(%)")
    discount_amount = Column(Float, default=0.0, comment="折扣金额")
    
    # Calculated
    subtotal = Column(Float, default=0.0, comment="小计")
    total = Column(Float, default=0.0, comment="总计")
    
    # Display
    sort_order = Column(Integer, default=0, comment="排序")
    
    # Product snapshot
    product_snapshot = Column(JSON, comment="产品数据快照(JSON)")
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    quote = relationship("Quote", back_populates="items")
    product = relationship("Product")
    
    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            "id": self.id,
            "quote_id": self.quote_id,
            "product_id": self.product_id,
            "item_type": self.item_type,
            "name": self.name,
            "description": self.description,
            "quantity": self.quantity,
            "unit": self.unit,
            "unit_price": self.unit_price,
            "discount_percent": self.discount_percent,
            "discount_amount": self.discount_amount,
            "subtotal": self.subtotal,
            "total": self.total,
            "sort_order": self.sort_order,
            "product_snapshot": self.product_snapshot,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }


class QuoteTemplate(Base):
    """Quote template for quick quote creation."""
    
    __tablename__ = "quote_templates"
    
    id = Column(String(36), primary_key=True, index=True)
    
    # Template info
    name = Column(String(100), nullable=False, comment="模板名称")
    code = Column(String(50), unique=True, comment="模板编码")
    description = Column(Text, comment="模板描述")
    
    # Template content
    title_template = Column(String(200), comment="标题模板")
    description_template = Column(Text, comment="描述模板")
    terms_template = Column(Text, comment="商务条款模板")
    
    # Default values
    default_valid_days = Column(Integer, default=30, comment="默认有效期(天)")
    default_tax_rate = Column(Float, default=6.0, comment="默认税率(%)")
    
    # Template items (JSON array)
    items_template = Column(JSON, comment="模板项目(JSON)")
    
    # Status
    is_active = Column(Boolean, default=True, comment="是否启用")
    category = Column(String(50), comment="模板分类")
    
    # Audit
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = Column(String(36), comment="创建人ID")
    
    # Indexes
    __table_args__ = (
        Index('idx_template_category', 'category'),
        Index('idx_template_active', 'is_active'),
    )
    
    def to_dict(self, include_items: bool = False) -> dict:
        """Convert to dictionary."""
        data = {
            "id": self.id,
            "name": self.name,
            "code": self.code,
            "description": self.description,
            "title_template": self.title_template,
            "description_template": self.description_template,
            "terms_template": self.terms_template,
            "default_valid_days": self.default_valid_days,
            "default_tax_rate": self.default_tax_rate,
            "is_active": self.is_active,
            "category": self.category,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }
        
        if include_items:
            data["items_template"] = self.items_template
        
        return data


class QuoteApproval(Base):
    """Quote approval record."""
    
    __tablename__ = "quote_approvals"
    
    id = Column(String(36), primary_key=True, index=True)
    
    # Foreign keys
    quote_id = Column(String(36), ForeignKey("quotes.id"), nullable=False, index=True)
    
    # Approval flow
    approver_id = Column(String(36), nullable=False, comment="审批人ID")
    approver_name = Column(String(50), comment="审批人姓名")
    approver_role = Column(String(50), comment="审批人角色")
    
    # Approval details
    status = Column(String(20), default=ApprovalStatus.PENDING.value, comment="审批状态")
    comments = Column(Text, comment="审批意见")
    
    # Timestamps
    requested_at = Column(DateTime, default=datetime.utcnow, comment="申请时间")
    responded_at = Column(DateTime, comment="响应时间")
    
    # Sequence in multi-level approval
    sequence = Column(Integer, default=0, comment="审批顺序")
    
    # Relationships
    quote = relationship("Quote", back_populates="approvals")
    
    # Indexes
    __table_args__ = (
        Index('idx_approval_status', 'status'),
        Index('idx_approval_approver', 'approver_id'),
    )
    
    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            "id": self.id,
            "quote_id": self.quote_id,
            "approver_id": self.approver_id,
            "approver_name": self.approver_name,
            "approver_role": self.approver_role,
            "status": self.status,
            "comments": self.comments,
            "requested_at": self.requested_at.isoformat() if self.requested_at else None,
            "responded_at": self.responded_at.isoformat() if self.responded_at else None,
            "sequence": self.sequence,
        }
