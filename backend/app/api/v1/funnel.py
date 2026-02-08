"""Funnel analytics API routes.

GOAL/TRACE: GOAL-SALE-001 | VS-SALE-001 | US-SALE-001,US-SALE-002,US-SALE-003 | SC-SALE-001
Primary: US-SALE-002
Slice: VS-SALE-001
"""
from datetime import datetime
from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.dependencies import get_current_user
from app.auth.models import UserRole
from app.core.database import get_db
from app.services.funnel_service import FunnelService
from app.services.ai_prediction_service import AIPredictionService
from app.services.reminder_service import ReminderService

router = APIRouter(prefix="/api/v1/funnel", tags=["销售漏斗"])


@router.get(
    "/overview",
    summary="漏斗视图",
    description="获取销售漏斗概览数据"
)
async def get_funnel_overview(
    start_date: Optional[str] = Query(None, description="开始日期"),
    end_date: Optional[str] = Query(None, description="结束日期"),
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get funnel overview."""
    service = FunnelService(db)

    start = datetime.fromisoformat(start_date.replace("Z", "+00:00")) if start_date else None
    end = datetime.fromisoformat(end_date.replace("Z", "+00:00")) if end_date else None

    role = user.get("role")
    owner_id = user.get("sub") if role == UserRole.SALES_REP.value else None
    team_id = user.get("team_id") if role != UserRole.SALES_REP.value else None

    data = await service.get_funnel_overview(
        start_date=start,
        end_date=end,
        team_id=team_id,
        owner_id=owner_id
    )

    return {"status": "success", "data": data}


@router.get(
    "/predictions",
    summary="业绩预测",
    description="获取AI业绩预测"
)
async def get_predictions(
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get AI predictions."""
    service = AIPredictionService(db)
    role = user.get("role")
    team_id = user.get("team_id") if role != UserRole.SALES_REP.value else None
    owner_id = user.get("sub") if role == UserRole.SALES_REP.value else None

    data = await service.predict_sales(
        team_id=team_id,
        owner_id=owner_id
    )
    return {"status": "success", "data": data}


@router.get(
    "/reminders",
    summary="跟进提醒",
    description="获取今日跟进提醒"
)
async def get_reminders(
    user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get daily reminders."""
    service = ReminderService(db)
    data = await service.get_daily_reminders(owner_id=user.get("sub"))
    return {"status": "success", "data": data}
