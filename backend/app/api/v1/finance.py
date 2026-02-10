"""Finance API endpoints.

GOAL/TRACE: GOAL-FIN-001 | VS-FIN-001
AC-FIN-001, AC-FIN-002, AC-FIN-003, AC-FIN-004
"""
from datetime import datetime, timedelta
from typing import Optional, List

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field, ConfigDict

from app.core.time import utcnow
from app.auth.dependencies import get_current_user, require_permissions
from app.core.database import get_db
from app.services.finance.receivable_service import ReceivableService
from app.services.finance.collection_service import CollectionService
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from app.models.finance.models import CollectionTask as TaskModel

SALES_NAME_MAP = {
    "sales-001": "张三",
    "sales-002": "李四",
    "sales-003": "王五",
    "dev-user-001": "开发用户",
}


def _task_payload(task) -> dict:
    """Normalize collection task payload for API responses."""
    data = task.to_dict(include_customer=True) if hasattr(task, "to_dict") else {
        "id": task.id,
        "order_id": task.order_id,
        "customer_id": task.customer_id,
        "assigned_to": task.assigned_to,
        "amount_due": task.amount_due,
        "amount_collected": task.amount_collected,
        "status": task.status,
        "priority": task.priority,
        "due_date": task.due_date,
        "promised_date": task.promised_date,
        "next_follow_up_date": task.next_follow_up_date,
        "follow_up_count": task.follow_up_count,
        "notes": task.notes,
        "created_at": task.created_at,
    }
    data["customer_name"] = data.get("customer_name")
    data["assigned_to_name"] = SALES_NAME_MAP.get(task.assigned_to, task.assigned_to)
    data["amount"] = task.amount_due
    return data


async def _fetch_task(db, task_id: str):
    """Load collection task with related customer."""
    result = await db.execute(
        select(TaskModel).options(selectinload(TaskModel.customer)).where(TaskModel.id == task_id)
    )
    return result.scalar_one_or_none()

router = APIRouter(prefix="/api/v1/finance", tags=["财务应收"])


# Schemas
class ReceivableAgingResponse(BaseModel):
    summary: dict
    aging_buckets: dict
    aging_percentages: dict
    total_receivable: Optional[float] = None
    overdue_amount: Optional[float] = None
    buckets: Optional[list] = None


class ReceivableByCustomer(BaseModel):
    customer_id: str
    customer_name: str
    order_count: int
    total_due: float
    total_paid: float
    total_amount: float
    collection_rate: float


class PaymentPlanComparison(BaseModel):
    period: dict
    planned: dict
    actual: dict
    variance: dict
    status: str


class CollectionTaskCreate(BaseModel):
    order_id: str
    assigned_to: str
    priority: str = "medium"
    notes: Optional[str] = None


class CollectionTaskUpdate(BaseModel):
    status: Optional[str] = None
    promised_date: Optional[datetime] = None
    next_follow_up: Optional[datetime] = None
    notes: Optional[str] = None
    refusal_reason: Optional[str] = None
    amount_collected: Optional[float] = None


class CollectionTaskResponse(BaseModel):
    id: str
    order_id: str
    customer_id: str
    assigned_to: str
    amount_due: float
    amount_collected: float
    status: str
    priority: str
    due_date: Optional[datetime]
    promised_date: Optional[datetime]
    next_follow_up_date: Optional[datetime]
    follow_up_count: int
    notes: Optional[str]
    created_at: datetime
    customer_name: Optional[str] = None
    assigned_to_name: Optional[str] = None
    amount: Optional[float] = None
    
    model_config = ConfigDict(from_attributes=True)


# Receivable Endpoints
@router.get("/receivables/aging", response_model=ReceivableAgingResponse)
async def get_receivable_aging(
    customer_id: Optional[str] = None,
    sales_id: Optional[str] = None,
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Get accounts receivable aging analysis.

    AC-FIN-001: 应收账款多维视图
    """
    service = ReceivableService(db)
    aging = await service.calculate_aging_analysis(customer_id, sales_id)
    return aging


@router.get("/receivables/by-customer", response_model=List[ReceivableByCustomer])
async def get_receivables_by_customer(
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Get receivables grouped by customer."""
    service = ReceivableService(db)
    return await service.get_receivable_by_customer()


@router.get("/receivables/by-sales", response_model=List[dict])
async def get_receivables_by_sales(
    db=Depends(get_db),
    current_user: dict = Depends(require_permissions(["finance_view", "admin"])),
):
    """Get receivables grouped by sales representative."""
    service = ReceivableService(db)
    return await service.get_receivable_by_sales()


@router.get("/receivables/plan-vs-actual", response_model=PaymentPlanComparison)
async def get_payment_plan_vs_actual(
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None,
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Compare payment plan vs actual payments.
    
    AC-FIN-002: 回款计划与实际对比
    """
    if not start_date:
        start_date = utcnow().replace(day=1)
    if not end_date:
        end_date = utcnow()
    
    service = ReceivableService(db)
    return await service.get_payment_plan_vs_actual(start_date, end_date)


@router.get("/receivables/forecast")
async def get_collection_forecast(
    months: int = Query(3, ge=1, le=12),
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Get monthly collection forecast."""
    service = ReceivableService(db)
    return await service.get_monthly_collection_forecast(months)


# Collection Task Endpoints
@router.post("/collection-tasks", response_model=CollectionTaskResponse)
async def create_collection_task(
    data: CollectionTaskCreate,
    db=Depends(get_db),
    current_user: dict = Depends(require_permissions(["finance_manage", "admin"])),
):
    """Create a new collection task."""
    service = CollectionService(db)
    task = await service.create_collection_task(
        order_id=data.order_id,
        assigned_to=data.assigned_to,
        priority=data.priority,
        notes=data.notes,
    )
    loaded = await _fetch_task(db, task.id)
    return _task_payload(loaded or task)


@router.get("/collection-tasks", response_model=List[CollectionTaskResponse])
async def get_collection_tasks(
    assigned_to: Optional[str] = None,
    status: Optional[str] = None,
    priority: Optional[str] = None,
    overdue_only: bool = False,
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Get collection tasks with filters."""
    # Regular users can only see their own tasks
    user_permissions = current_user.get("permissions", [])
    user_role = current_user.get("role", "")
    if "finance_view" not in user_permissions and "*" not in user_permissions and user_role != "admin":
        assigned_to = current_user.get("sub")
    
    service = CollectionService(db)
    tasks = await service.get_collection_tasks(
        assigned_to=assigned_to,
        status=status,
        priority=priority,
        overdue_only=overdue_only,
        limit=limit,
        offset=offset,
    )
    return [_task_payload(task) for task in tasks]


@router.post("/collection-tasks/process-reminders")
async def process_collection_reminders(
    db=Depends(get_db),
    current_user: dict = Depends(require_permissions(["finance_manage", "admin"])),
):
    """Process daily collection reminders and escalations.
    
    AC-FIN-003: 智能回款催收提醒
    """
    service = CollectionService(db)
    result = await service.process_daily_reminders()
    return result


@router.get("/collection-tasks/dashboard")
async def get_collection_dashboard(
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Get collection dashboard summary."""
    service = CollectionService(db)
    return await service.get_collection_dashboard()


@router.get("/collection-tasks/{task_id}", response_model=CollectionTaskResponse)
async def get_collection_task(
    task_id: str,
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Get a specific collection task."""
    task = await _fetch_task(db, task_id)
    
    if not task:
        raise HTTPException(status_code=404, detail="Collection task not found")
    
    # Check permission
    user_permissions = current_user.get("permissions", [])
    user_role = current_user.get("role", "")
    user_id = current_user.get("sub")
    if (task.assigned_to != user_id and
        task.escalated_to != user_id and
        "finance_view" not in user_permissions and "*" not in user_permissions and
        user_role != "admin"):
        raise HTTPException(status_code=403, detail="Permission denied")
    
    return _task_payload(task)


@router.patch("/collection-tasks/{task_id}", response_model=CollectionTaskResponse)
async def update_collection_task(
    task_id: str,
    data: CollectionTaskUpdate,
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Update collection task with follow-up information.
    
    AC-FIN-004: 催收任务跟踪
    """
    service = CollectionService(db)
    
    # Verify ownership
    task = await _fetch_task(db, task_id)
    
    if not task:
        raise HTTPException(status_code=404, detail="Collection task not found")
    
    if (task.assigned_to != current_user.get("sub") and
        "finance_manage" not in current_user.get("permissions", []) and "*" not in current_user.get("permissions", []) and
        current_user.get("role") != "admin"):
        raise HTTPException(status_code=403, detail="Permission denied")
    
    updated = await service.update_collection_task(
        task_id=task_id,
        status=data.status,
        promised_date=data.promised_date,
        next_follow_up=data.next_follow_up,
        notes=data.notes,
        refusal_reason=data.refusal_reason,
        amount_collected=data.amount_collected,
    )
    loaded = await _fetch_task(db, updated.id)
    return _task_payload(loaded or updated)


# Reminder Endpoints
@router.get("/reminders")
async def get_my_reminders(
    unread_only: bool = False,
    limit: int = Query(20, ge=1, le=50),
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Get current user's collection reminders."""
    service = CollectionService(db)
    reminders = await service.get_user_reminders(
        user_id=current_user.get("sub"),
        unread_only=unread_only,
        limit=limit,
    )
    return reminders


@router.post("/reminders/{reminder_id}/read")
async def mark_reminder_read(
    reminder_id: str,
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Mark a reminder as read."""
    service = CollectionService(db)
    reminder = await service.mark_reminder_read(reminder_id)
    return reminder
