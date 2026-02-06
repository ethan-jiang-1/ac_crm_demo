"""Protected API routes for testing RBAC.

TRACE: GOAL-AUTH-001, US-AUTH-001, SC-AUTH-001
SUBPLAN: VS-AUTH-001
"""
from fastapi import APIRouter, Depends

from app.auth.dependencies import get_current_user, require_permissions, require_role
from app.auth.models import UserRole

router = APIRouter(prefix="/api/v1", tags=["Protected"])


@router.get("/me")
async def get_me(user: dict = Depends(get_current_user)):
    """Get current user info."""
    return {
        "user_id": user.get("sub"),
        "role": user.get("role"),
        "permissions": user.get("permissions")
    }


@router.get(
    "/admin/dashboard",
    dependencies=[Depends(require_role([UserRole.ADMIN]))]
)
async def admin_dashboard():
    """Admin only endpoint."""
    return {"message": "Admin dashboard data"}


@router.get(
    "/finance/reports",
    dependencies=[Depends(require_permissions(["finance:*"]))]
)
async def finance_reports():
    """Finance reports endpoint."""
    return {"message": "Finance reports data"}


@router.get(
    "/customers",
    dependencies=[Depends(require_permissions(["customer:view"]))]
)
async def list_customers():
    """List customers - available to sales."""
    return {"message": "Customer list"}
