"""Product service layer.

GOAL/TRACE: GOAL-PROD-001 | VS-PROD-001
primary_us: US-PROD-001
sc_ref: SC-PROD-001
ac_ref: AC-PROD-001, AC-PROD-002, AC-PROD-003, AC-PROD-004
slice_id: VS-PROD-001
"""
import uuid
import json
from datetime import datetime
from typing import Optional, List, Tuple

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, or_, desc, asc
from sqlalchemy.orm import selectinload

from app.models.product.models import Product, ProductCategory, ProductStatus, PricingModel, ProductVersion


class ProductService:
    """Product service."""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    # === Product CRUD ===
    
    async def create_product(self, data: dict, created_by: str) -> Product:
        """Create a new product.
        
        US-PROD-001: 管理员创建新产品
        """
        product = Product(
            id=str(uuid.uuid4()),
            name=data["name"],
            code=data.get("code"),
            description=data.get("description"),
            short_description=data.get("short_description"),
            category_id=data.get("category_id"),
            product_type=data.get("product_type", "software"),
            pricing_model=data.get("pricing_model", PricingModel.ONE_TIME.value),
            base_price=data.get("base_price", 0.0),
            currency=data.get("currency", "CNY"),
            attributes=json.dumps(data.get("attributes", {})) if data.get("attributes") else None,
            version="1.0.0",
            status=data.get("status", ProductStatus.DRAFT.value),
            is_featured=data.get("is_featured", False),
            display_order=data.get("display_order", 0),
            image_url=data.get("image_url"),
            documentation_url=data.get("documentation_url"),
            created_by=created_by,
            updated_by=created_by,
        )
        
        self.db.add(product)
        await self.db.commit()
        await self.db.refresh(product)
        
        # Create initial version record
        await self._create_version(product, created_by, "Initial version")
        
        return product
    
    async def get_product(self, product_id: str) -> Optional[Product]:
        """Get product by ID."""
        result = await self.db.execute(
            select(Product).where(Product.id == product_id)
        )
        return result.scalar_one_or_none()
    
    async def list_products(
        self,
        filters: Optional[dict] = None,
        include_inactive: bool = False,
        limit: int = 20,
        offset: int = 0
    ) -> Tuple[List[Product], int]:
        """List products with filtering.
        
        SC-PROD-001: 销售查询产品目录
        AC-PROD-003: 上下架控制
        """
        query = select(Product).options(selectinload(Product.category))
        count_query = select(Product)
        
        # Default: only show active products
        if not include_inactive:
            query = query.where(Product.status == ProductStatus.ACTIVE.value)
            count_query = count_query.where(Product.status == ProductStatus.ACTIVE.value)
        
        # Apply filters
        if filters:
            if filters.get("category_id"):
                query = query.where(Product.category_id == filters["category_id"])
                count_query = count_query.where(Product.category_id == filters["category_id"])
            
            if filters.get("product_type"):
                query = query.where(Product.product_type == filters["product_type"])
                count_query = count_query.where(Product.product_type == filters["product_type"])
            
            if filters.get("pricing_model"):
                query = query.where(Product.pricing_model == filters["pricing_model"])
                count_query = count_query.where(Product.pricing_model == filters["pricing_model"])
            
            if filters.get("keyword"):
                keyword = f"%{filters['keyword']}%"
                query = query.where(
                    or_(
                        Product.name.ilike(keyword),
                        Product.code.ilike(keyword),
                        Product.description.ilike(keyword)
                    )
                )
                count_query = count_query.where(
                    or_(
                        Product.name.ilike(keyword),
                        Product.code.ilike(keyword),
                        Product.description.ilike(keyword)
                    )
                )
            
            if filters.get("min_price") is not None:
                query = query.where(Product.base_price >= filters["min_price"])
                count_query = count_query.where(Product.base_price >= filters["min_price"])
            
            if filters.get("max_price") is not None:
                query = query.where(Product.base_price <= filters["max_price"])
                count_query = count_query.where(Product.base_price <= filters["max_price"])
        
        # Order by display_order and created_at
        query = query.order_by(asc(Product.display_order), desc(Product.created_at))
        query = query.limit(limit).offset(offset)
        
        # Execute
        result = await self.db.execute(query)
        products = result.scalars().all()
        
        # Get total count
        count_result = await self.db.execute(count_query)
        total = len(count_result.scalars().all())
        
        return list(products), total
    
    async def update_product(self, product_id: str, data: dict, updated_by: str) -> Optional[Product]:
        """Update product."""
        product = await self.get_product(product_id)
        if not product:
            return None
        
        # Track changes for version history
        changes = []
        
        # Update fields
        for key, value in data.items():
            if hasattr(product, key) and value is not None:
                old_value = getattr(product, key)
                if old_value != value:
                    changes.append(f"{key}: {old_value} -> {value}")
                    setattr(product, key, value)
        
        # Handle attributes separately (JSON)
        if "attributes" in data and data["attributes"] is not None:
            product.attributes = json.dumps(data["attributes"])
            changes.append("attributes updated")
        
        product.updated_by = updated_by
        product.updated_at = datetime.utcnow()
        
        await self.db.commit()
        await self.db.refresh(product)
        
        # Create version record if significant changes
        if changes:
            await self._create_version(product, updated_by, "; ".join(changes))
        
        return product
    
    async def delete_product(self, product_id: str) -> bool:
        """Delete product."""
        product = await self.get_product(product_id)
        if not product:
            return False
        
        await self.db.delete(product)
        await self.db.commit()
        
        return True
    
    async def update_product_status(self, product_id: str, status: str, updated_by: str) -> Optional[Product]:
        """Update product status (active/inactive)."""
        return await self.update_product(product_id, {"status": status}, updated_by)
    
    async def _create_version(self, product: Product, created_by: str, change_log: str):
        """Create product version record."""
        # Mark all previous versions as not current
        await self.db.execute(
            select(ProductVersion).where(
                and_(
                    ProductVersion.product_id == product.id,
                    ProductVersion.is_current == True
                )
            )
        )
        
        # Create new version
        version = ProductVersion(
            id=str(uuid.uuid4()),
            product_id=product.id,
            version=product.version,
            change_log=change_log,
            snapshot=json.dumps(product.to_dict()),
            is_current=True,
            created_by=created_by,
        )
        
        self.db.add(version)
        await self.db.commit()
    
    # === Category Management ===
    
    async def create_category(self, data: dict) -> ProductCategory:
        """Create product category.
        
        AC-PROD-002: 多级分类支持
        """
        # Calculate path
        parent_id = data.get("parent_id")
        path = "/"
        level = 0
        
        if parent_id:
            parent = await self.get_category(parent_id)
            if parent:
                path = parent.get_full_path()
                level = parent.level + 1
        
        category = ProductCategory(
            id=str(uuid.uuid4()),
            name=data["name"],
            code=data.get("code"),
            path=path,
            level=level,
            parent_id=parent_id,
            sort_order=data.get("sort_order", 0),
            icon=data.get("icon"),
            description=data.get("description"),
            is_active=data.get("is_active", True),
        )
        
        self.db.add(category)
        await self.db.commit()
        await self.db.refresh(category)
        
        return category
    
    async def get_category(self, category_id: str) -> Optional[ProductCategory]:
        """Get category by ID."""
        result = await self.db.execute(
            select(ProductCategory).where(ProductCategory.id == category_id)
        )
        return result.scalar_one_or_none()
    
    async def get_category_tree(self, parent_id: Optional[str] = None, max_level: int = 3) -> List[ProductCategory]:
        """Get category tree.
        
        Performance requirement: < 500ms
        """
        query = select(ProductCategory).where(
            and_(
                ProductCategory.is_active == True,
                ProductCategory.level < max_level
            )
        )
        
        if parent_id:
            parent = await self.get_category(parent_id)
            if parent:
                query = query.where(
                    ProductCategory.path.like(f"{parent.get_full_path()}%")
                )
        else:
            # Get root categories
            query = query.where(ProductCategory.level == 0)
        
        query = query.order_by(asc(ProductCategory.sort_order), asc(ProductCategory.name))
        
        result = await self.db.execute(query)
        return list(result.scalars().all())
    
    async def list_categories(self, include_inactive: bool = False) -> List[ProductCategory]:
        """List all categories."""
        query = select(ProductCategory)
        
        if not include_inactive:
            query = query.where(ProductCategory.is_active == True)
        
        query = query.order_by(asc(ProductCategory.path), asc(ProductCategory.sort_order))
        
        result = await self.db.execute(query)
        return list(result.scalars().all())
    
    async def update_category(self, category_id: str, data: dict) -> Optional[ProductCategory]:
        """Update category."""
        category = await self.get_category(category_id)
        if not category:
            return None
        
        for key, value in data.items():
            if hasattr(category, key) and value is not None:
                setattr(category, key, value)
        
        category.updated_at = datetime.utcnow()
        
        await self.db.commit()
        await self.db.refresh(category)
        
        return category
    
    async def delete_category(self, category_id: str) -> bool:
        """Delete category (only if no products and no children)."""
        category = await self.get_category(category_id)
        if not category:
            return False
        
        # Check for children
        children_result = await self.db.execute(
            select(ProductCategory).where(ProductCategory.parent_id == category_id)
        )
        if children_result.scalar_one_or_none():
            raise ValueError("Cannot delete category with children")
        
        # Check for products
        products_result = await self.db.execute(
            select(Product).where(Product.category_id == category_id)
        )
        if products_result.scalar_one_or_none():
            raise ValueError("Cannot delete category with products")
        
        await self.db.delete(category)
        await self.db.commit()
        
        return True
