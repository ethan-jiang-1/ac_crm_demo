"""Integration Phase1 routes.

TRACE: GOAL-AUTH-001, GOAL-CUST-001, GOAL-PROD-001
SUBPLAN: WS10_INTEGRATION_PHASE1
"""
from fastapi import APIRouter, Depends

from app.auth.dependencies import get_current_user

router = APIRouter(prefix="/api/v1/integration", tags=["Integration"])


@router.get(
    "/phase1/health",
    summary="Integration Phase1 health check",
    description="Verify AUTH/CUST/PROD integration points"
)
async def phase1_health(user: dict = Depends(get_current_user)) -> dict:
    """Integration Phase1 health check.

    TRACE: GOAL-AUTH-001, GOAL-CUST-001, GOAL-PROD-001
    """
    return {
        "status": "ok",
        "phase": "integration_phase1",
        "user": {
            "sub": user.get("sub"),
            "role": user.get("role"),
        },
        "integration_points": ["auth->cust", "cust->prod"],
    }
