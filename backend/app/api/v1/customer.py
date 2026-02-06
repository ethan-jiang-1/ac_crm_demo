"""Customer API routes.

GOAL/TRACE: GOAL-CUST-001 | VS-CUST-001
primary_us: US-CUST-001
source_us: US-CUST-001, US-CUST-002
sc_ref: SC-CUST-001
ac_ref: AC-CUST-001, AC-CUST-002, AC-CUST-003, AC-CUST-004
slice_id: VS-CUST-001
"""
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status, Query
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import AsyncSessionLocal
from app.auth.dependencies import get_current_user
from app.services.customer_service import CustomerService
from app.models.customer.models import CustomerStatus, CustomerTier

router = APIRouter(prefix="/api/v1/customers", tags=["Customers"])


# === Pydantic Schemas ===

class CustomerCreate(BaseModel):
    """Customer creation schema."""
    name: str = Field(..., min_length=1, max_length=100, description="客户名称")
    contact_name: Optional[str] = Field(None, max_length=50, description="联系人姓名")
    phone: Optional[str] = Field(None, max_length=20, description="联系电话")
    email: Optional[str] = Field(None, max_length=100, description="邮箱")
    industry: Optional[str] = Field(None, max_length=50, description="行业")
    scale: Optional[str] = Field(None, max_length=20, description="规模")
    annual_revenue: Optional[str] = Field(None, max_length=20, description="年营收")
    region: Optional[str] = Field(None, max_length=50, description="地区")
    address: Optional[str] = Field(None, description="详细地址")
    source: Optional[str] = Field(None, max_length=50, description="客户来源")
    team_id: Optional[str] = Field(None, description="所属团队ID")
    tags: Optional[str] = Field(None, description="标签(JSON)")


class CustomerUpdate(BaseModel):
    """Customer update schema."""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    contact_name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    industry: Optional[str] = None
    scale: Optional[str] = None
    annual_revenue: Optional[str] = None
    region: Optional[str] = None
    address: Optional[str] = None
    status: Optional[str] = None
    source: Optional[str] = None
    tags: Optional[str] = None


class FollowUpCreate(BaseModel):
    """Follow-up creation schema."""
    follow_up_type: str = Field(..., description="跟进方式: phone/visit/email/wechat")
    content: str = Field(..., min_length=1, description="跟进内容")
    next_follow_up_at: Optional[str] = Field(None, description="下次跟进时间(ISO格式)")
    next_follow_up_type: Optional[str] = Field(None, description="下次跟进方式")


class CustomerListResponse(BaseModel):
    """Customer list response."""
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


# === API Routes ===

@router.post(
    "",
    response_model=dict,
    status_code=status.HTTP_201_CREATED,
    summary="创建客户",
    description="创建新客户记录"
)
async def create_customer(
    data: CustomerCreate,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Create new customer."""
    service = CustomerService(db)
    
    customer = await service.create_customer(
        data=data.model_dump(exclude_unset=True),
        owner_id=user.get("sub")
    )
    
    return {
        "status": "success",
        "message": "客户创建成功",
        "data": customer.to_dict()
    }


@router.get(
    "",
    response_model=CustomerListResponse,
    summary="客户列表",
    description="获取客户列表(带权限过滤)"
)
async def list_customers(
    tier: Optional[str] = Query(None, description="客户分级筛选"),
    status: Optional[str] = Query(None, description="客户状态筛选"),
    industry: Optional[str] = Query(None, description="行业筛选"),
    keyword: Optional[str] = Query(None, description="关键词搜索"),
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """List customers with filtering."""
    service = CustomerService(db)
    
    filters = {}
    if tier:
        filters["tier"] = tier
    if status:
        filters["status"] = status
    if industry:
        filters["industry"] = industry
    if keyword:
        filters["keyword"] = keyword
    
    customers, total = await service.list_customers(
        user_id=user.get("sub"),
        user_role=user.get("role"),
        team_id=user.get("team_id"),
        filters=filters if filters else None,
        limit=limit,
        offset=offset
    )
    
    return CustomerListResponse(
        items=[c.to_dict() for c in customers],
        total=total,
        limit=limit,
        offset=offset
    )


@router.get(
    "/{customer_id}",
    response_model=dict,
    summary="客户详情",
    description="获取客户详情(360°视图)"
)
async def get_customer(
    customer_id: str,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get customer detail."""
    service = CustomerService(db)
    
    customer = await service.get_customer_with_follow_ups(customer_id)
    if not customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="客户不存在"
        )
    
    # TODO: Check permission in Round 5
    
    # Get follow-ups
    follow_ups = await service.get_follow_ups(customer_id)
    
    data = customer.to_dict()
    data["follow_ups"] = [f.to_dict() for f in follow_ups]
    
    return {
        "status": "success",
        "data": data
    }


@router.put(
    "/{customer_id}",
    response_model=dict,
    summary="更新客户",
    description="更新客户信息"
)
async def update_customer(
    customer_id: str,
    data: CustomerUpdate,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Update customer."""
    service = CustomerService(db)
    
    customer = await service.update_customer(
        customer_id=customer_id,
        data=data.model_dump(exclude_unset=True)
    )
    
    if not customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="客户不存在"
        )
    
    return {
        "status": "success",
        "message": "客户更新成功",
        "data": customer.to_dict()
    }


@router.delete(
    "/{customer_id}",
    response_model=dict,
    summary="删除客户",
    description="删除客户(软删除建议由status字段控制)"
)
async def delete_customer(
    customer_id: str,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Delete customer."""
    service = CustomerService(db)
    
    success = await service.delete_customer(customer_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="客户不存在"
        )
    
    return {
        "status": "success",
        "message": "客户删除成功"
    }


@router.post(
    "/{customer_id}/follow-ups",
    response_model=dict,
    summary="添加跟进记录",
    description="为客户添加跟进记录"
)
async def add_follow_up(
    customer_id: str,
    data: FollowUpCreate,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Add follow-up record."""
    service = CustomerService(db)
    
    # Check customer exists
    customer = await service.get_customer(customer_id)
    if not customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="客户不存在"
        )
    
    from datetime import datetime
    follow_up_data = data.model_dump(exclude_unset=True)
    
    # Parse next_follow_up_at if provided
    if follow_up_data.get("next_follow_up_at"):
        follow_up_data["next_follow_up_at"] = datetime.fromisoformat(
            follow_up_data["next_follow_up_at"].replace("Z", "+00:00")
        )
    
    follow_up = await service.add_follow_up(
        customer_id=customer_id,
        data=follow_up_data,
        sales_id=user.get("sub")
    )
    
    return {
        "status": "success",
        "message": "跟进记录添加成功",
        "data": follow_up.to_dict()
    }


@router.get(
    "/{customer_id}/follow-ups",
    response_model=dict,
    summary="跟进历史",
    description="获取客户跟进历史时间轴"
)
async def get_follow_ups(
    customer_id: str,
    limit: int = Query(50, ge=1, le=100),
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get follow-up history."""
    service = CustomerService(db)
    
    # Check customer exists
    customer = await service.get_customer(customer_id)
    if not customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="客户不存在"
        )
    
    follow_ups = await service.get_follow_ups(customer_id, limit=limit)
    
    return {
        "status": "success",
        "data": [f.to_dict() for f in follow_ups]
    }
