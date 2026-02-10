"""Risk management API endpoints.

GOAL/TRACE: GOAL-RISK-001 | VS-RISK-001
AC-RISK-001, AC-RISK-002, AC-RISK-003, AC-RISK-004
"""
from datetime import datetime
from typing import Optional, List

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field, ConfigDict

from app.auth.dependencies import get_current_user, require_permissions
from app.core.database import get_db
from app.services.risk.health_score_service import HealthScoreService
from app.services.risk.alert_service import AlertService

router = APIRouter(prefix="/api/v1/risk", tags=["风控预警"])


# Schemas
class HealthScoreResponse(BaseModel):
    id: str
    customer_id: str
    overall_score: int
    payment_score: int
    interaction_score: int
    growth_score: int
    satisfaction_score: int
    health_level: str
    risk_factors: list
    positive_factors: list
    score_change: int
    calculated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class HealthScoreSummary(BaseModel):
    distribution: dict
    average_score: float
    total_scored: int
    as_of: str


class AlertResponse(BaseModel):
    id: str
    customer_id: str
    alert_type: str
    alert_level: str
    signal_type: str
    title: str
    description: str
    suggested_action: Optional[str]
    status: str
    assigned_to: Optional[str]
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class AlertCreate(BaseModel):
    customer_id: str
    alert_type: str
    alert_level: str = "low"
    signal_type: str
    title: str
    description: str
    suggested_action: Optional[str] = None
    assigned_to: Optional[str] = None


class AlertUpdate(BaseModel):
    status: Optional[str] = None
    assigned_to: Optional[str] = None
    resolution_notes: Optional[str] = None


class AlertDashboard(BaseModel):
    by_status: dict
    by_level: dict
    recent_24h: int
    as_of: str


# Health Score Endpoints
@router.get("/health-scores/at-risk", response_model=List[HealthScoreResponse])
async def get_at_risk_customers(
    level: Optional[str] = None,
    limit: int = Query(50, ge=1, le=100),
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Get customers at risk."""
    service = HealthScoreService(db)
    customers = await service.get_at_risk_customers(level=level, limit=limit)
    return customers


@router.get("/health-scores/{customer_id}", response_model=HealthScoreResponse)
async def get_customer_health_score(
    customer_id: str,
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Get health score for a specific customer.
    
    AC-RISK-001: 客户健康度评分模型
    """
    service = HealthScoreService(db)
    try:
        score = await service.get_health_score(customer_id)
        
        if not score:
            # Calculate if not exists
            score = await service.calculate_health_score(customer_id)
        
        return score
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/health-scores/{customer_id}/recalculate", response_model=HealthScoreResponse)
async def recalculate_health_score(
    customer_id: str,
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Recalculate health score for a customer."""
    service = HealthScoreService(db)
    try:
        score = await service.calculate_health_score(customer_id)
        return score
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.get("/health-scores", response_model=HealthScoreSummary)
async def get_health_score_summary(
    db=Depends(get_db),
    current_user: dict = Depends(require_permissions(["risk_view", "admin"])),
):
    """Get health score summary across all customers."""
    service = HealthScoreService(db)
    return await service.get_health_score_summary()


# Alert Endpoints
@router.post("/alerts", response_model=AlertResponse)
async def create_alert(
    data: AlertCreate,
    db=Depends(get_db),
    current_user: dict = Depends(require_permissions(["risk_manage", "admin"])),
):
    """Create a new risk alert."""
    service = AlertService(db)
    alert = await service.create_alert(
        customer_id=data.customer_id,
        alert_type=data.alert_type,
        alert_level=data.alert_level,
        signal_type=data.signal_type,
        title=data.title,
        description=data.description,
        suggested_action=data.suggested_action,
        assigned_to=data.assigned_to,
    )
    return alert


@router.get("/alerts", response_model=List[AlertResponse])
async def get_alerts(
    status: Optional[str] = None,
    level: Optional[str] = None,
    assigned_to: Optional[str] = None,
    customer_id: Optional[str] = None,
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Get risk alerts with filters.
    
    AC-RISK-002: 风险信号识别与预警
    """
    # Regular users can only see their assigned alerts
    user_permissions = current_user.get("permissions", [])
    user_role = current_user.get("role", "")
    if "risk_view" not in user_permissions and "*" not in user_permissions and user_role != "admin":
        assigned_to = current_user.get("sub")
    
    service = AlertService(db)
    alerts = await service.get_alerts(
        status=status,
        level=level,
        assigned_to=assigned_to,
        customer_id=customer_id,
        limit=limit,
        offset=offset,
    )
    return alerts


@router.get("/alerts/dashboard", response_model=AlertDashboard)
async def get_alert_dashboard(
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Get alert dashboard summary."""
    service = AlertService(db)
    return await service.get_alert_dashboard()


@router.get("/alerts/{alert_id}", response_model=AlertResponse)
async def get_alert(
    alert_id: str,
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Get a specific alert."""
    service = AlertService(db)
    alert = await service.get_alert(alert_id)
    
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    
    return alert


@router.post("/alerts/{alert_id}/acknowledge", response_model=AlertResponse)
async def acknowledge_alert(
    alert_id: str,
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Acknowledge an alert."""
    service = AlertService(db)
    alert = await service.acknowledge_alert(alert_id, current_user.get("sub"))
    return alert


@router.post("/alerts/{alert_id}/resolve", response_model=AlertResponse)
async def resolve_alert(
    alert_id: str,
    data: AlertUpdate,
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Resolve an alert."""
    service = AlertService(db)
    alert = await service.resolve_alert(alert_id, data.resolution_notes)
    return alert


@router.post("/alerts/run-detection")
async def run_risk_detection(
    db=Depends(get_db),
    current_user: dict = Depends(require_permissions(["risk_manage", "admin"])),
):
    """Run risk detection to generate alerts."""
    service = AlertService(db)
    results = await service.run_risk_detection()
    return results

# Legacy endpoint for receivable aging (redirects to finance module)
@router.get("/receivables/aging")
async def get_receivable_aging_legacy(
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Get receivable aging (redirects to finance module)."""
    from app.services.finance.receivable_service import ReceivableService
    service = ReceivableService(db)
    return await service.calculate_aging_analysis()
