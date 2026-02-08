"""Opportunity API routes.

GOAL/TRACE: GOAL-SALE-001 | VS-SALE-001 | US-SALE-001,US-SALE-002,US-SALE-003 | SC-SALE-001
Primary: US-SALE-001
Slice: VS-SALE-001
"""
from datetime import datetime
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status, Query
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.dependencies import get_current_user
from app.auth.models import UserRole
from app.core.database import get_db
from app.services.opportunity_service import OpportunityService

router = APIRouter(prefix="/api/v1/opportunities", tags=["销售商机"])


def _ensure_opportunity_access(opportunity, user: dict) -> None:
    """Ensure user can access opportunity."""
    role = user.get("role")
    if role == UserRole.ADMIN.value:
        return
    if role == UserRole.SALES_MANAGER.value:
        team_id = user.get("team_id")
        if team_id and opportunity.team_id and opportunity.team_id != team_id:
            raise HTTPException(status_code=403, detail="无权访问此商机")
        return
    if opportunity.owner_id != user.get("sub"):
        raise HTTPException(status_code=403, detail="无权访问此商机")


class OpportunityCreate(BaseModel):
    """Opportunity creation schema."""
    customer_id: str = Field(..., description="客户ID")
    title: Optional[str] = Field(None, description="商机标题")
    description: Optional[str] = Field(None, description="商机描述")
    requirements: Optional[str] = Field(None, description="需求描述")
    source: Optional[str] = Field(None, description="商机来源")
    expected_amount: float = Field(0.0, ge=0, description="预计金额")
    probability: float = Field(0.0, ge=0, le=100, description="成交概率")
    expected_close_date: Optional[str] = Field(None, description="预计成交日期")
    next_follow_up_at: Optional[str] = Field(None, description="下次跟进时间")


class OpportunityUpdate(BaseModel):
    """Opportunity update schema."""
    title: Optional[str] = None
    description: Optional[str] = None
    requirements: Optional[str] = None
    expected_amount: Optional[float] = Field(None, ge=0)
    probability: Optional[float] = Field(None, ge=0, le=100)
    expected_close_date: Optional[str] = None
    next_follow_up_at: Optional[str] = None
    last_follow_up_at: Optional[str] = None


class OpportunityLostRequest(BaseModel):
    """Opportunity lost schema."""
    lost_reason: str = Field(..., description="丢单原因")
    competitor_name: Optional[str] = Field(None, description="竞品名称")
    improvement_suggestion: Optional[str] = Field(None, description="改进建议")


class OpportunityListResponse(BaseModel):
    """Opportunity list response."""
    items: list
    total: int
    limit: int
    offset: int


@router.post(
    "",
    response_model=dict,
    status_code=status.HTTP_201_CREATED,
    summary="创建商机",
    description="创建新商机"
)
async def create_opportunity(
    data: OpportunityCreate,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Create new opportunity."""
    service = OpportunityService(db)

    payload = data.model_dump(exclude_unset=True)
    if data.expected_close_date:
        payload["expected_close_date"] = datetime.fromisoformat(
            data.expected_close_date.replace("Z", "+00:00")
        )
    if data.next_follow_up_at:
        payload["next_follow_up_at"] = datetime.fromisoformat(
            data.next_follow_up_at.replace("Z", "+00:00")
        )
    payload["team_id"] = user.get("team_id")

    try:
        opportunity = await service.create_opportunity(
            payload,
            owner_id=user.get("sub"),
            created_by=user.get("sub")
        )
        return {
            "status": "success",
            "message": "商机创建成功",
            "data": opportunity.to_dict()
        }
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.get(
    "",
    response_model=OpportunityListResponse,
    summary="商机列表",
    description="获取商机列表"
)
async def list_opportunities(
    stage: Optional[str] = Query(None, description="阶段筛选"),
    status: Optional[str] = Query(None, description="状态筛选"),
    customer_id: Optional[str] = Query(None, description="客户筛选"),
    owner_id: Optional[str] = Query(None, description="负责人筛选"),
    keyword: Optional[str] = Query(None, description="关键词搜索"),
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """List opportunities."""
    service = OpportunityService(db)

    filters = {}
    if user.get("role") == UserRole.SALES_REP.value:
        filters["owner_id"] = user.get("sub")
    else:
        if user.get("team_id"):
            filters["team_id"] = user.get("team_id")
        if owner_id:
            filters["owner_id"] = owner_id

    if stage:
        filters["stage"] = stage
    if status:
        filters["status"] = status
    if customer_id:
        filters["customer_id"] = customer_id
    if keyword:
        filters["keyword"] = keyword

    items, total = await service.list_opportunities(filters=filters, limit=limit, offset=offset)
    return OpportunityListResponse(
        items=[item.to_dict() for item in items],
        total=total,
        limit=limit,
        offset=offset
    )


@router.get(
    "/{opportunity_id}",
    response_model=dict,
    summary="商机详情",
    description="获取商机详情"
)
async def get_opportunity(
    opportunity_id: str,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get opportunity detail."""
    service = OpportunityService(db)
    opportunity = await service.get_opportunity(opportunity_id, include_history=True)
    if not opportunity:
        raise HTTPException(status_code=404, detail="商机不存在")
    _ensure_opportunity_access(opportunity, user)
    return {
        "status": "success",
        "data": opportunity.to_dict(include_history=True)
    }


@router.put(
    "/{opportunity_id}",
    response_model=dict,
    summary="更新商机",
    description="更新商机信息"
)
async def update_opportunity(
    opportunity_id: str,
    data: OpportunityUpdate,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Update opportunity."""
    service = OpportunityService(db)
    payload = data.model_dump(exclude_unset=True)

    if data.expected_close_date:
        payload["expected_close_date"] = datetime.fromisoformat(
            data.expected_close_date.replace("Z", "+00:00")
        )
    if data.next_follow_up_at:
        payload["next_follow_up_at"] = datetime.fromisoformat(
            data.next_follow_up_at.replace("Z", "+00:00")
        )
    if data.last_follow_up_at:
        payload["last_follow_up_at"] = datetime.fromisoformat(
            data.last_follow_up_at.replace("Z", "+00:00")
        )

    opportunity = await service.get_opportunity(opportunity_id, include_history=False)
    if not opportunity:
        raise HTTPException(status_code=404, detail="商机不存在")
    _ensure_opportunity_access(opportunity, user)

    try:
        opportunity = await service.update_opportunity(
            opportunity_id=opportunity_id,
            data=payload,
            updated_by=user.get("sub")
        )
        return {
            "status": "success",
            "message": "商机更新成功",
            "data": opportunity.to_dict()
        }
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@router.delete(
    "/{opportunity_id}",
    response_model=dict,
    summary="删除商机",
    description="删除商机"
)
async def delete_opportunity(
    opportunity_id: str,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Delete opportunity."""
    service = OpportunityService(db)
    opportunity = await service.get_opportunity(opportunity_id, include_history=False)
    if not opportunity:
        raise HTTPException(status_code=404, detail="商机不存在")
    _ensure_opportunity_access(opportunity, user)

    success = await service.delete_opportunity(opportunity_id)
    if not success:
        raise HTTPException(status_code=404, detail="商机不存在")
    return {"status": "success", "message": "商机删除成功"}


@router.post(
    "/{opportunity_id}/advance",
    response_model=dict,
    summary="推进商机阶段",
    description="推进商机到下一阶段"
)
async def advance_opportunity(
    opportunity_id: str,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Advance opportunity stage."""
    service = OpportunityService(db)
    opportunity = await service.get_opportunity(opportunity_id, include_history=False)
    if not opportunity:
        raise HTTPException(status_code=404, detail="商机不存在")
    _ensure_opportunity_access(opportunity, user)

    try:
        opportunity = await service.advance_stage(
            opportunity_id=opportunity_id,
            changed_by=user.get("sub")
        )
        return {
            "status": "success",
            "message": "阶段推进成功",
            "data": opportunity.to_dict()
        }
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.post(
    "/{opportunity_id}/lost",
    response_model=dict,
    summary="标记丢单",
    description="标记商机为丢单并记录原因"
)
async def mark_opportunity_lost(
    opportunity_id: str,
    data: OpportunityLostRequest,
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Mark opportunity as lost."""
    service = OpportunityService(db)
    opportunity = await service.get_opportunity(opportunity_id, include_history=False)
    if not opportunity:
        raise HTTPException(status_code=404, detail="商机不存在")
    _ensure_opportunity_access(opportunity, user)

    try:
        opportunity = await service.mark_lost(
            opportunity_id=opportunity_id,
            lost_reason=data.lost_reason,
            competitor_name=data.competitor_name,
            improvement_suggestion=data.improvement_suggestion,
            changed_by=user.get("sub")
        )
        return {
            "status": "success",
            "message": "丢单已记录",
            "data": opportunity.to_dict()
        }
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
