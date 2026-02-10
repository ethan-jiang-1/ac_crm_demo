"""Authentication models.

TRACE: GOAL-AUTH-001, US-AUTH-001, SC-AUTH-001
SUBPLAN: VS-AUTH-001
"""
from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field

from app.core.time import utcnow

class UserRole(str, Enum):
    """User roles for RBAC."""
    ADMIN = "admin"
    SALES_MANAGER = "sales_manager"
    SALES_REP = "sales_rep"
    FINANCE = "finance"


class User(BaseModel):
    """User model."""
    id: str = Field(..., description="User ID")
    phone: str = Field(..., description="Phone number")
    name: str = Field(..., description="User name")
    role: UserRole = Field(default=UserRole.SALES_REP)
    avatar_url: Optional[str] = None
    wechat_openid: Optional[str] = None
    is_active: bool = True
    created_at: datetime = Field(default_factory=utcnow)
    updated_at: datetime = Field(default_factory=utcnow)


class TokenPayload(BaseModel):
    """JWT token payload."""
    sub: str = Field(..., description="User ID")
    role: UserRole
    permissions: list[str] = Field(default_factory=list)
    exp: Optional[datetime] = None
    iat: datetime = Field(default_factory=utcnow)


class TokenResponse(BaseModel):
    """Token response."""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int = 900  # 15 minutes


class SMSCodeRequest(BaseModel):
    """SMS code request."""
    phone: str = Field(..., pattern=r"^1[3-9]\d{9}$")


class SMSCodeVerify(BaseModel):
    """SMS code verification."""
    phone: str = Field(..., pattern=r"^1[3-9]\d{9}$")
    code: str = Field(..., min_length=4, max_length=6)


class LoginAttempt(BaseModel):
    """Login attempt tracking."""
    phone: str
    attempts: int = 0
    last_attempt: Optional[datetime] = None
    locked_until: Optional[datetime] = None
