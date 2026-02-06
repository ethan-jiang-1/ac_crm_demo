"""Authentication routes.

TRACE: GOAL-AUTH-001, US-AUTH-001, SC-AUTH-001
SUBPLAN: VS-AUTH-001
"""
from fastapi import APIRouter, HTTPException, status

from app.auth.models import SMSCodeRequest, SMSCodeVerify, TokenResponse
from app.auth.service import AuthService

router = APIRouter(prefix="/api/v1/auth", tags=["Authentication"])
auth_service = AuthService()


@router.post(
    "/login/sms/send",
    response_model=dict,
    status_code=status.HTTP_200_OK,
    summary="发送短信验证码",
    description="向指定手机号发送登录验证码"
)
async def send_sms_code(request: SMSCodeRequest):
    """Send SMS verification code."""
    # TODO: Implement in Round 2
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Not implemented yet"
    )


@router.post(
    "/login/sms/verify",
    response_model=TokenResponse,
    status_code=status.HTTP_200_OK,
    summary="验证短信验证码并登录",
    description="验证短信验证码，成功后返回 Token"
)
async def verify_sms_code(data: SMSCodeVerify):
    """Verify SMS code and login."""
    # TODO: Implement in Round 2
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Not implemented yet"
    )


@router.post(
    "/refresh",
    response_model=TokenResponse,
    status_code=status.HTTP_200_OK,
    summary="刷新访问令牌",
    description="使用刷新令牌获取新的访问令牌"
)
async def refresh_token(refresh_token: str):
    """Refresh access token."""
    # TODO: Implement in Round 2
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Not implemented yet"
    )


@router.post(
    "/logout",
    status_code=status.HTTP_200_OK,
    summary="用户登出",
    description="使当前 Token 失效"
)
async def logout():
    """Logout user."""
    # TODO: Implement in Round 2
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Not implemented yet"
    )
