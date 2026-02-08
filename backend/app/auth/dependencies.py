"""Authentication dependencies.

TRACE: GOAL-AUTH-001, US-AUTH-001, SC-AUTH-001
SUBPLAN: VS-AUTH-001
"""
from typing import Optional

from fastapi import Depends, HTTPException, status, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from app.auth.models import UserRole
from app.auth.service import AuthService
from app.core.config import settings

security = HTTPBearer(auto_error=False)
auth_service = AuthService()

# 开发环境模拟用户
DEV_USER = {
    "sub": "dev-user-001",
    "phone": "13800138000",
    "role": "admin",
    "team_id": "team-001",
    "permissions": ["*"],
    "name": "开发用户"
}


async def get_current_user(
    request: Request,
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(security)
) -> dict:
    """Get current user from JWT token.
    
    在开发环境中设置 SKIP_AUTH=true 可跳过认证。
    
    Args:
        request: FastAPI request
        credentials: HTTP Authorization header with Bearer token
        
    Returns:
        User payload from token
        
    Raises:
        HTTPException: If token is invalid
    """
    # 开发环境：跳过认证
    if settings.SKIP_AUTH:
        return DEV_USER
    
    # 生产环境：需要 token
    if not credentials:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"error_code": "MISSING_TOKEN", "message": "缺少认证令牌"},
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    token = credentials.credentials
    
    try:
        payload = await auth_service.verify_token(token)
        return payload
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"error_code": "INVALID_TOKEN", "message": str(e)},
            headers={"WWW-Authenticate": "Bearer"},
        )


async def get_current_user_strict(
    request: Request,
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(security)
) -> dict:
    """Get current user from JWT token, returning 403 on missing token.

    This is used for endpoints/tests that expect missing auth to be forbidden.
    """
    if settings.SKIP_AUTH:
        return DEV_USER

    if not credentials:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail={"error_code": "MISSING_TOKEN", "message": "缺少认证令牌"},
            headers={"WWW-Authenticate": "Bearer"},
        )

    token = credentials.credentials

    try:
        payload = await auth_service.verify_token(token)
        return payload
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"error_code": "INVALID_TOKEN", "message": str(e)},
            headers={"WWW-Authenticate": "Bearer"},
        )


def require_permissions(required_permissions: list[str]):
    """Require specific permissions to access endpoint.
    
    Args:
        required_permissions: List of required permission strings
        
    Returns:
        Dependency function
    """
    async def check_permissions(
        user: dict = Depends(get_current_user)
    ) -> dict:
        user_permissions = user.get("permissions", [])
        user_role = user.get("role", "")
        
        # Admin has all permissions
        if user_role == UserRole.ADMIN.value or "*" in user_permissions:
            return user
        
        # Check if user has any of the required permissions
        for perm in required_permissions:
            if perm in user_permissions:
                return user
            # Check wildcard permissions (e.g., "customer:*" matches "customer:view")
            if ":*" in perm:
                resource = perm.split(":")[0]
                for user_perm in user_permissions:
                    if user_perm.startswith(f"{resource}:"):
                        return user
        
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail={
                "error_code": "INSUFFICIENT_PERMISSIONS",
                "message": "权限不足，无法访问此资源"
            }
        )
    
    return check_permissions


def require_role(required_roles: list[UserRole]):
    """Require specific role to access endpoint.
    
    Args:
        required_roles: List of allowed roles
        
    Returns:
        Dependency function
    """
    async def check_role(
        user: dict = Depends(get_current_user)
    ) -> dict:
        user_role = user.get("role", "")
        
        if user_role in [role.value for role in required_roles]:
            return user
        
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail={
                "error_code": "INSUFFICIENT_ROLE",
                "message": "角色权限不足，无法访问此资源"
            }
        )
    
    return check_role


def require_role_strict(required_roles: list[UserRole]):
    """Require specific role to access endpoint, missing token returns 403."""
    async def check_role(
        user: dict = Depends(get_current_user_strict)
    ) -> dict:
        user_role = user.get("role", "")

        if user_role in [role.value for role in required_roles]:
            return user

        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail={
                "error_code": "INSUFFICIENT_ROLE",
                "message": "角色权限不足，无法访问此资源"
            }
        )

    return check_role
