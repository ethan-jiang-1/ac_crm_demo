"""Order management data models.

GOAL/TRACE: GOAL-ORDER-001 | VS-ORDER-001
primary_us: US-ORDER-001
source_us: US-ORDER-001, US-ORDER-002, US-ORDER-003
sc_ref: SC-ORDER-001
ac_ref: AC-ORDER-001, AC-ORDER-002, AC-ORDER-003
slice_id: VS-ORDER-001
"""
from datetime import datetime
from enum import Enum
from typing import Optional

from sqlalchemy import Column, String, DateTime, Text, Float, Integer, ForeignKey, Index, Boolean
from sqlalchemy.orm import relationship

from app.core.database import Base


class OrderStatus(str, Enum):
    """Order status workflow."""
    DRAFT = "draft"              # 草稿
    PENDING = "pending"          # 待确认
    CONFIRMED = "confirmed"      # 已确认
    PROCESSING = "processing"    # 处理中
    SHIPPED = "shipped"          # 已发货/已交付
    DELIVERED = "delivered"      # 已送达
    COMPLETED = "completed"      # 已完成
    CANCELLED = "cancelled"      # 已取消
    REFUNDED = "refunded"        # 已退款


class PaymentStatus(str, Enum):
    """Payment status."""
    PENDING = "pending"          # 待支付
    PARTIAL = "partial"          # 部分支付
    PAID = "paid"                # 已付清
    OVERDUE = "overdue"          # 已逾期
    REFUNDED = "refunded"        # 已退款


class PaymentMethod(str, Enum):
    """Payment method types."""
    BANK_TRANSFER = "bank_transfer"  # 银行转账
    ALIPAY = "alipay"                # 支付宝
    WECHAT_PAY = "wechat_pay"        # 微信支付
    CASH = "cash"                    # 现金
    CHECK = "check"                  # 支票
    CREDIT = "credit"                # 赊账


class Order(Base):
    """Sales order model."""
    
    __tablename__ = "orders"
    
    id = Column(String(36), primary_key=True, index=True)
    
    # Order identification
    order_number = Column(String(50), unique=True, nullable=False, index=True, comment="订单编号")
    
    # Customer info (snapshot at order creation)
    customer_id = Column(String(36), ForeignKey("customers.id"), nullable=False, index=True, comment="客户ID")
    customer_name = Column(String(100), comment="客户名称(快照)")
    customer_contact = Column(String(50), comment="联系人(快照)")
    customer_phone = Column(String(20), comment="联系电话(快照)")
    customer_email = Column(String(100), comment="联系邮箱(快照)")
    
    # Sales info
    sales_id = Column(String(36), index=True, comment="负责销售ID")
    sales_name = Column(String(50), comment="销售姓名(快照)")
    
    # Quote reference
    quote_id = Column(String(36), ForeignKey("quotes.id"), nullable=True, comment="来源报价单ID")
    
    # Order details
    title = Column(String(200), comment="订单标题")
    description = Column(Text, comment="订单说明")
    terms = Column(Text, comment="交付条款")
    delivery_address = Column(Text, comment="交付地址")
    expected_delivery_date = Column(DateTime, comment="预计交付日期")
    
    # Financial summary
    subtotal = Column(Float, default=0.0, comment="小计金额")
    discount_amount = Column(Float, default=0.0, comment="折扣金额")
    tax_rate = Column(Float, default=0.0, comment="税率(%)")
    tax_amount = Column(Float, default=0.0, comment="税费金额")
    shipping_amount = Column(Float, default=0.0, comment="运费金额")
    total_amount = Column(Float, default=0.0, comment="总计金额")
    currency = Column(String(3), default="CNY", comment="货币")
    
    # Payment info
    payment_status = Column(String(20), default=PaymentStatus.PENDING.value, comment="支付状态")
    paid_amount = Column(Float, default=0.0, comment="已付金额")
    remaining_amount = Column(Float, default=0.0, comment="待付金额")
    
    # Status workflow
    status = Column(String(20), default=OrderStatus.DRAFT.value, comment="订单状态")
    
    # Contract info
    contract_number = Column(String(50), comment="合同编号")
    contract_signed_at = Column(DateTime, comment="合同签订时间")
    contract_file_url = Column(String(500), comment="合同文件URL")
    
    # Delivery info
    shipped_at = Column(DateTime, comment="发货时间")
    delivered_at = Column(DateTime, comment="交付时间")
    tracking_number = Column(String(100), comment="物流单号")
    
    # Audit
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = Column(String(36), comment="创建人ID")
    updated_by = Column(String(36), comment="更新人ID")
    
    # Relationships
    customer = relationship("Customer", backref="orders")
    quote = relationship("Quote", backref="orders")
    items = relationship("OrderItem", back_populates="order", cascade="all, delete-orphan")
    payments = relationship("Payment", back_populates="order", cascade="all, delete-orphan")
    
    # Indexes
    __table_args__ = (
        Index('idx_order_status', 'status'),
        Index('idx_order_sales', 'sales_id'),
        Index('idx_order_customer', 'customer_id'),
        Index('idx_order_payment_status', 'payment_status'),
        Index('idx_order_created', 'created_at'),
    )
    
    def to_dict(self, include_items: bool = False) -> dict:
        """Convert to dictionary."""
        data = {
            "id": self.id,
            "order_number": self.order_number,
            "customer_id": self.customer_id,
            "customer_name": self.customer_name,
            "customer_contact": self.customer_contact,
            "customer_phone": self.customer_phone,
            "customer_email": self.customer_email,
            "sales_id": self.sales_id,
            "sales_name": self.sales_name,
            "quote_id": self.quote_id,
            "title": self.title,
            "description": self.description,
            "terms": self.terms,
            "delivery_address": self.delivery_address,
            "expected_delivery_date": self.expected_delivery_date.isoformat() if self.expected_delivery_date else None,
            "subtotal": self.subtotal,
            "discount_amount": self.discount_amount,
            "tax_rate": self.tax_rate,
            "tax_amount": self.tax_amount,
            "shipping_amount": self.shipping_amount,
            "total_amount": self.total_amount,
            "currency": self.currency,
            "payment_status": self.payment_status,
            "paid_amount": self.paid_amount,
            "remaining_amount": self.remaining_amount,
            "status": self.status,
            "contract_number": self.contract_number,
            "contract_signed_at": self.contract_signed_at.isoformat() if self.contract_signed_at else None,
            "contract_file_url": self.contract_file_url,
            "shipped_at": self.shipped_at.isoformat() if self.shipped_at else None,
            "delivered_at": self.delivered_at.isoformat() if self.delivered_at else None,
            "tracking_number": self.tracking_number,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "created_by": self.created_by,
        }
        
        if include_items and self.items:
            data["items"] = [item.to_dict() for item in self.items]
        
        if include_items and self.payments:
            data["payments"] = [payment.to_dict() for payment in self.payments]
        
        return data


class OrderItem(Base):
    """Order line item."""
    
    __tablename__ = "order_items"
    
    id = Column(String(36), primary_key=True, index=True)
    
    # Foreign key
    order_id = Column(String(36), ForeignKey("orders.id"), nullable=False, index=True)
    
    # Product reference (optional)
    product_id = Column(String(36), ForeignKey("products.id"), nullable=True, comment="关联产品ID")
    
    # Item details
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
    
    # Delivery
    delivered_quantity = Column(Float, default=0.0, comment="已交付数量")
    
    # Display
    sort_order = Column(Integer, default=0, comment="排序")
    
    # Product snapshot
    product_snapshot = Column(Text, comment="产品数据快照(JSON)")
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    order = relationship("Order", back_populates="items")
    product = relationship("Product")
    
    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            "id": self.id,
            "order_id": self.order_id,
            "product_id": self.product_id,
            "name": self.name,
            "description": self.description,
            "quantity": self.quantity,
            "unit": self.unit,
            "unit_price": self.unit_price,
            "discount_percent": self.discount_percent,
            "discount_amount": self.discount_amount,
            "subtotal": self.subtotal,
            "total": self.total,
            "delivered_quantity": self.delivered_quantity,
            "sort_order": self.sort_order,
            "product_snapshot": self.product_snapshot,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }


class Payment(Base):
    """Payment record for orders."""
    
    __tablename__ = "payments"
    
    id = Column(String(36), primary_key=True, index=True)
    
    # Foreign key
    order_id = Column(String(36), ForeignKey("orders.id"), nullable=False, index=True)
    
    # Payment identification
    payment_number = Column(String(50), unique=True, comment="支付单号")
    
    # Payment details
    amount = Column(Float, default=0.0, comment="支付金额")
    method = Column(String(20), comment="支付方式")
    status = Column(String(20), default=PaymentStatus.PENDING.value, comment="支付状态")
    
    # Payment schedule
    is_deposit = Column(Boolean, default=False, comment="是否为定金")
    is_final = Column(Boolean, default=False, comment="是否为尾款")
    scheduled_date = Column(DateTime, comment="计划支付日期")
    paid_at = Column(DateTime, comment="实际支付时间")
    
    # Transaction info
    transaction_id = Column(String(100), comment="第三方支付流水号")
    bank_account = Column(String(100), comment="银行账户")
    bank_name = Column(String(100), comment="银行名称")
    payer_name = Column(String(100), comment="付款人名称")
    
    # Notes
    notes = Column(Text, comment="备注")
    
    # Audit
    created_at = Column(DateTime, default=datetime.utcnow)
    created_by = Column(String(36), comment="记录人ID")
    
    # Relationships
    order = relationship("Order", back_populates="payments")
    
    # Indexes
    __table_args__ = (
        Index('idx_payment_status', 'status'),
        Index('idx_payment_order', 'order_id'),
        Index('idx_payment_scheduled', 'scheduled_date'),
    )
    
    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            "id": self.id,
            "order_id": self.order_id,
            "payment_number": self.payment_number,
            "amount": self.amount,
            "method": self.method,
            "status": self.status,
            "is_deposit": self.is_deposit,
            "is_final": self.is_final,
            "scheduled_date": self.scheduled_date.isoformat() if self.scheduled_date else None,
            "paid_at": self.paid_at.isoformat() if self.paid_at else None,
            "transaction_id": self.transaction_id,
            "bank_account": self.bank_account,
            "bank_name": self.bank_name,
            "payer_name": self.payer_name,
            "notes": self.notes,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "created_by": self.created_by,
        }
