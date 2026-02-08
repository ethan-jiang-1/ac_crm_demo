"""Product API routes.

GOAL/TRACE: GOAL-PROD-001 | VS-PROD-001
primary_us: US-PROD-001
sc_ref: SC-PROD-001
ac_ref: AC-PROD-001, AC-PROD-002, AC-PROD-003, AC-PROD-004
slice_id: VS-PROD-001
"""
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status, Query
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import AsyncSessionLocal
from app.auth.dependencies import get_current_user, require_role_strict
from app.auth.models import UserRole
from app.services.product_service import ProductService
from app.models.product.models import ProductStatus, PricingModel

router = APIRouter(prefix="/api/v1/products", tags=["Products"])


# === Pydantic Schemas ===

class ProductCreate(BaseModel):
    """Product creation schema."""
    name: str = Field(..., min_length=1, max_length=200)
    code: Optional[str] = Field(None, max_length=50)
    description: Optional[str] = None
    short_description: Optional[str] = Field(None, max_length=500)
    category_id: Optional[str] = None
    product_type: Optional[str] = Field(None, description="software/hardware/service/custom")
    pricing_model: Optional[str] = Field(PricingModel.ONE_TIME.value)
    base_price: Optional[float] = Field(0.0, ge=0)
    currency: Optional[str] = Field("CNY", max_length=3)
    attributes: Optional[dict] = None
    is_featured: Optional[bool] = False
    display_order: Optional[int] = 0
    image_url: Optional[str] = None
    documentation_url: Optional[str] = None
    status: Optional[str] = Field(ProductStatus.DRAFT.value)


class ProductUpdate(BaseModel):
    """Product update schema."""
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    code: Optional[str] = None
    description: Optional[str] = None
    short_description: Optional[str] = None
    category_id: Optional[str] = None
    product_type: Optional[str] = None
    pricing_model: Optional[str] = None
    base_price: Optional[float] = Field(None, ge=0)
    currency: Optional[str] = None
    attributes: Optional[dict] = None
    is_featured: Optional[bool] = None
    display_order: Optional[int] = None
    image_url: Optional[str] = None
    documentation_url: Optional[str] = None
    status: Optional[str] = None


class CategoryCreate(BaseModel):
    """Category creation schema."""
    name: str = Field(..., min_length=1, max_length=100)
    code: Optional[str] = Field(None, max_length=50)
    parent_id: Optional[str] = None
    sort_order: Optional[int] = 0
    icon: Optional[str] = None
    description: Optional[str] = None


class CategoryUpdate(BaseModel):
    """Category update schema."""
    name: Optional[str] = None
    code: Optional[str] = None
    sort_order: Optional[int] = None
    icon: Optional[str] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None


class ProductListResponse(BaseModel):
    """Product list response."""
    items: list
    total: int
    limit: int
    offset: int


# === Database Dependency ===

async def get_db():
    """Get database session."""
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()


# === Product Routes ===

@router.post(
    "",
    response_model=dict,
    status_code=status.HTTP_201_CREATED,
    summary="创建产品",
    description="创建新产品（管理员权限）"
)
async def create_product(
    data: ProductCreate,
    user: dict = Depends(require_role_strict([UserRole.ADMIN])),
    db: AsyncSession = Depends(get_db)
):
    """Create new product (admin only)."""
    service = ProductService(db)
    
    product = await service.create_product(
        data=data.model_dump(exclude_unset=True),
        created_by=user.get("sub")
    )
    
    return {
        "status": "success",
        "message": "产品创建成功",
        "data": product.to_dict()
    }


@router.get(
    "",
    response_model=ProductListResponse,
    summary="产品列表",
    description="获取产品列表（销售视角：仅上架产品）"
)
async def list_products(
    category_id: Optional[str] = Query(None, description="分类筛选"),
    product_type: Optional[str] = Query(None, description="产品类型"),
    pricing_model: Optional[str] = Query(None, description="计费模式"),
    keyword: Optional[str] = Query(None, description="关键词搜索"),
    min_price: Optional[float] = Query(None, ge=0, description="最低价格"),
    max_price: Optional[float] = Query(None, ge=0, description="最高价格"),
    include_inactive: bool = Query(False, description="包含下架产品（管理员）"),
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """List products."""
    service = ProductService(db)
    
    # Only admin can see inactive products
    is_admin = user.get("role") == UserRole.ADMIN.value
    show_inactive = include_inactive and is_admin
    
    filters = {}
    if category_id:
        filters["category_id"] = category_id
    if product_type:
        filters["product_type"] = product_type
    if pricing_model:
        filters["pricing_model"] = pricing_model
    if keyword:
        filters["keyword"] = keyword
    if min_price is not None:
        filters["min_price"] = min_price
    if max_price is not None:
        filters["max_price"] = max_price
    
    products, total = await service.list_products(
        filters=filters if filters else None,
        include_inactive=show_inactive,
        limit=limit,
        offset=offset
    )
    
    return ProductListResponse(
        items=[p.to_dict() for p in products],
        total=total,
        limit=limit,
        offset=offset
    )


@router.get(
    "/{product_id}",
    response_model=dict,
    summary="产品详情",
    description="获取产品详情"
)
async def get_product(
    product_id: str,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get product detail."""
    service = ProductService(db)
    
    product = await service.get_product(product_id)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="产品不存在"
        )
    
    # Check if product is active (non-admin can only see active products)
    is_admin = user.get("role") == UserRole.ADMIN.value
    if product.status != ProductStatus.ACTIVE.value and not is_admin:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="产品不存在"
        )
    
    return {
        "status": "success",
        "data": product.to_dict()
    }


@router.put(
    "/{product_id}",
    response_model=dict,
    summary="更新产品",
    description="更新产品信息（管理员权限）"
)
async def update_product(
    product_id: str,
    data: ProductUpdate,
    user: dict = Depends(require_role_strict([UserRole.ADMIN])),
    db: AsyncSession = Depends(get_db)
):
    """Update product (admin only)."""
    service = ProductService(db)
    
    product = await service.update_product(
        product_id=product_id,
        data=data.model_dump(exclude_unset=True),
        updated_by=user.get("sub")
    )
    
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="产品不存在"
        )
    
    return {
        "status": "success",
        "message": "产品更新成功",
        "data": product.to_dict()
    }


@router.delete(
    "/{product_id}",
    response_model=dict,
    summary="删除产品",
    description="删除产品（管理员权限）"
)
async def delete_product(
    product_id: str,
    user: dict = Depends(require_role_strict([UserRole.ADMIN])),
    db: AsyncSession = Depends(get_db)
):
    """Delete product (admin only)."""
    service = ProductService(db)
    
    success = await service.delete_product(product_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="产品不存在"
        )
    
    return {
        "status": "success",
        "message": "产品删除成功"
    }


@router.patch(
    "/{product_id}/status",
    response_model=dict,
    summary="更新产品状态",
    description="切换产品上下架状态（管理员权限）"
)
async def update_product_status(
    product_id: str,
    status_value: str = Query(..., alias="status"),
    user: dict = Depends(require_role_strict([UserRole.ADMIN])),
    db: AsyncSession = Depends(get_db)
):
    """Update product status (admin only)."""
    service = ProductService(db)
    
    product = await service.update_product_status(
        product_id=product_id,
        status=status_value,
        updated_by=user.get("sub")
    )
    
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="产品不存在"
        )
    
    status_text = "上架" if status_value == ProductStatus.ACTIVE.value else "下架"
    
    return {
        "status": "success",
        "message": f"产品{status_text}成功",
        "data": product.to_dict()
    }


# === Category Routes ===

@router.get(
    "/categories/tree",
    response_model=dict,
    summary="分类树",
    description="获取产品分类树"
)
async def get_category_tree(
    parent_id: Optional[str] = Query(None, description="父分类ID"),
    max_level: int = Query(3, ge=1, le=5),
    db: AsyncSession = Depends(get_db)
):
    """Get category tree."""
    service = ProductService(db)
    
    categories = await service.get_category_tree(
        parent_id=parent_id,
        max_level=max_level
    )
    
    return {
        "status": "success",
        "data": [c.to_dict() for c in categories]
    }


@router.get(
    "/categories/list",
    response_model=dict,
    summary="分类列表",
    description="获取所有分类列表"
)
async def list_categories(
    include_inactive: bool = Query(False, description="包含禁用分类"),
    db: AsyncSession = Depends(get_db)
):
    """List all categories."""
    service = ProductService(db)
    
    categories = await service.list_categories(include_inactive=include_inactive)
    
    return {
        "status": "success",
        "data": [c.to_dict() for c in categories]
    }


@router.post(
    "/categories",
    response_model=dict,
    status_code=status.HTTP_201_CREATED,
    summary="创建分类",
    description="创建产品分类（管理员权限）"
)
async def create_category(
    data: CategoryCreate,
    user: dict = Depends(require_role_strict([UserRole.ADMIN])),
    db: AsyncSession = Depends(get_db)
):
    """Create category (admin only)."""
    service = ProductService(db)
    
    category = await service.create_category(data=data.model_dump(exclude_unset=True))
    
    return {
        "status": "success",
        "message": "分类创建成功",
        "data": category.to_dict()
    }


@router.put(
    "/categories/{category_id}",
    response_model=dict,
    summary="更新分类",
    description="更新分类信息（管理员权限）"
)
async def update_category(
    category_id: str,
    data: CategoryUpdate,
    user: dict = Depends(require_role_strict([UserRole.ADMIN])),
    db: AsyncSession = Depends(get_db)
):
    """Update category (admin only)."""
    service = ProductService(db)
    
    category = await service.update_category(
        category_id=category_id,
        data=data.model_dump(exclude_unset=True)
    )
    
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="分类不存在"
        )
    
    return {
        "status": "success",
        "message": "分类更新成功",
        "data": category.to_dict()
    }


@router.delete(
    "/categories/{category_id}",
    response_model=dict,
    summary="删除分类",
    description="删除分类（管理员权限，仅空分类可删除）"
)
async def delete_category(
    category_id: str,
    user: dict = Depends(require_role_strict([UserRole.ADMIN])),
    db: AsyncSession = Depends(get_db)
):
    """Delete category (admin only)."""
    service = ProductService(db)
    
    try:
        success = await service.delete_category(category_id)
        
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="分类不存在"
            )
        
        return {
            "status": "success",
            "message": "分类删除成功"
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
