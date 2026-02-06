"""Product data models.

GOAL/TRACE: GOAL-PROD-001 | VS-PROD-001
primary_us: US-PROD-001
sc_ref: SC-PROD-001
ac_ref: AC-PROD-001, AC-PROD-002, AC-PROD-003, AC-PROD-004
slice_id: VS-PROD-001
"""
from datetime import datetime
from enum import Enum
from typing import Optional, List

from sqlalchemy import Column, String, DateTime, Text, Float, Integer, ForeignKey, Index, Boolean
from sqlalchemy.orm import relationship

from app.core.database import Base


class ProductStatus(str, Enum):
    """Product status."""
    ACTIVE = "active"       # 上架
    INACTIVE = "inactive"   # 下架
    DRAFT = "draft"         # 草稿


class PricingModel(str, Enum):
    """Pricing model types."""
    ONE_TIME = "one_time"       # 一次性购买
    SUBSCRIPTION = "subscription"  # 订阅制
    USAGE_BASED = "usage_based"    # 按量计费


class ProductCategory(Base):
    """Product category with tree structure (Materialized Path)."""
    
    __tablename__ = "product_categories"
    
    id = Column(String(36), primary_key=True, index=True)
    name = Column(String(100), nullable=False, comment="分类名称")
    code = Column(String(50), unique=True, nullable=False, comment="分类编码")
    
    # Tree structure using materialized path (e.g., "/1/2/5/")
    path = Column(String(500), nullable=False, index=True, comment="物化路径")
    level = Column(Integer, default=0, comment="层级深度")
    
    parent_id = Column(String(36), ForeignKey("product_categories.id"), nullable=True, comment="父分类ID")
    
    # Display
    sort_order = Column(Integer, default=0, comment="排序")
    icon = Column(String(200), comment="图标URL")
    description = Column(Text, comment="分类描述")
    
    # Status
    is_active = Column(Boolean, default=True, comment="是否启用")
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    children = relationship("ProductCategory", backref="parent", remote_side=[id])
    products = relationship("Product", back_populates="category")
    
    # Indexes
    __table_args__ = (
        Index('idx_category_path', 'path'),
        Index('idx_category_level', 'level'),
    )
    
    def get_full_path(self) -> str:
        """Get full path including self."""
        return f"{self.path}{self.id}/"
    
    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "code": self.code,
            "path": self.path,
            "level": self.level,
            "parent_id": self.parent_id,
            "sort_order": self.sort_order,
            "icon": self.icon,
            "description": self.description,
            "is_active": self.is_active,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }


class Product(Base):
    """Product model."""
    
    __tablename__ = "products"
    
    id = Column(String(36), primary_key=True, index=True)
    
    # Basic info
    name = Column(String(200), nullable=False, comment="产品名称")
    code = Column(String(50), unique=True, comment="产品编码")
    description = Column(Text, comment="产品描述")
    short_description = Column(String(500), comment="简短描述")
    
    # Category
    category_id = Column(String(36), ForeignKey("product_categories.id"), nullable=True, comment="分类ID")
    
    # Product type
    product_type = Column(String(50), comment="产品类型: software/hardware/service/custom")
    
    # Pricing
    pricing_model = Column(String(20), default=PricingModel.ONE_TIME.value, comment="计费模式")
    base_price = Column(Float, default=0.0, comment="基础价格")
    currency = Column(String(3), default="CNY", comment="货币")
    
    # Extended attributes (JSON string for flexibility)
    attributes = Column(Text, comment="产品属性(JSON)")
    
    # Version management
    version = Column(String(20), default="1.0.0", comment="当前版本")
    
    # Status
    status = Column(String(20), default=ProductStatus.DRAFT.value, comment="产品状态")
    
    # Visibility
    is_featured = Column(Boolean, default=False, comment="是否推荐")
    display_order = Column(Integer, default=0, comment="显示排序")
    
    # Media
    image_url = Column(String(500), comment="产品图片URL")
    documentation_url = Column(String(500), comment="文档链接")
    
    # Audit
    created_by = Column(String(36), comment="创建人ID")
    updated_by = Column(String(36), comment="更新人ID")
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    category = relationship("ProductCategory", back_populates="products")
    versions = relationship("ProductVersion", back_populates="product", cascade="all, delete-orphan")
    
    # Indexes
    __table_args__ = (
        Index('idx_product_status', 'status'),
        Index('idx_product_category', 'category_id'),
        Index('idx_product_type', 'product_type'),
    )
    
    def to_dict(self, include_inactive: bool = False) -> dict:
        """Convert to dictionary."""
        data = {
            "id": self.id,
            "name": self.name,
            "code": self.code,
            "description": self.description,
            "short_description": self.short_description,
            "category_id": self.category_id,
            "product_type": self.product_type,
            "pricing_model": self.pricing_model,
            "base_price": self.base_price,
            "currency": self.currency,
            "attributes": self.attributes,
            "version": self.version,
            "status": self.status,
            "is_featured": self.is_featured,
            "display_order": self.display_order,
            "image_url": self.image_url,
            "documentation_url": self.documentation_url,
            "created_by": self.created_by,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }
        
        # Include category info if available
        if self.category:
            data["category"] = {
                "id": self.category.id,
                "name": self.category.name,
                "path": self.category.path
            }
        
        return data


class ProductVersion(Base):
    """Product version history."""
    
    __tablename__ = "product_versions"
    
    id = Column(String(36), primary_key=True, index=True)
    
    # Foreign key
    product_id = Column(String(36), ForeignKey("products.id"), nullable=False, comment="产品ID")
    
    # Version info
    version = Column(String(20), nullable=False, comment="版本号")
    change_log = Column(Text, comment="变更说明")
    
    # Snapshot of product data at this version
    snapshot = Column(Text, comment="产品数据快照(JSON)")
    
    # Status
    is_current = Column(Boolean, default=False, comment="是否为当前版本")
    
    # Audit
    created_by = Column(String(36), comment="创建人ID")
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    product = relationship("Product", back_populates="versions")
    
    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            "id": self.id,
            "product_id": self.product_id,
            "version": self.version,
            "change_log": self.change_log,
            "is_current": self.is_current,
            "created_by": self.created_by,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }
