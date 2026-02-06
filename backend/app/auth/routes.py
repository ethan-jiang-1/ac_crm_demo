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
    result = await auth_service.send_sms_code(request)
    
    if result["status"] == "error":
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail=result
        )
    
    return result


@router.post(
    "/login/sms/verify",
    response_model=TokenResponse,
    status_code=status.HTTP_200_OK,
    summary="验证短信验证码并登录",
    description="验证短信验证码，成功后返回 Token"
)
async def verify_sms_code(data: SMSCodeVerify):
    """Verify SMS code and login."""
    try:
        tokens = await auth_service.verify_sms_code(data)
        return tokens
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "error_code": "INVALID_SMS_CODE",
                "message": str(e)
            }
        )


@router.post(
    "/refresh",
    response_model=TokenResponse,
    status_code=status.HTTP_200_OK,
    summary="刷新访问令牌",
    description="使用刷新令牌获取新的访问令牌"
)
async def refresh_token_endpoint(request: dict):
    """Refresh access token."""
    refresh_token = request.get("refresh_token")
    if not refresh_token:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail={"message": "refresh_token is required"}
        )
    
    try:
        tokens = await auth_service.refresh_token(refresh_token)
        return tokens
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "error_code": "INVALID_REFRESH_TOKEN",
                "message": str(e)
            }
        )


@router.post(
    "/logout",
    status_code=status.HTTP_200_OK,
    summary="用户登出",
    description="使当前 Token 失效"
)
async def logout():
    """Logout user."""
    # TODO: Implement token blacklisting in Round 3
    return {"status": "success", "message": "已登出"}


# WeChat OAuth routes (Round 3)
@router.get(
    "/login/wechat/qr",
    status_code=status.HTTP_200_OK,
    summary="获取微信登录二维码",
    description="生成微信 OAuth 登录二维码"
)
async def wechat_qr():
    """Get WeChat login QR code."""
    result = await auth_service.get_wechat_qr_url()
    return result


@router.post(
    "/login/wechat/callback",
    status_code=status.HTTP_200_OK,
    summary="微信登录回调",
    description="处理微信 OAuth 回调"
)
async def wechat_callback(request: dict):
    """Handle WeChat OAuth callback."""
    code = request.get("code")
    state = request.get("state")
    
    if not code or not state:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail={"message": "code and state are required"}
        )
    
    try:
        tokens = await auth_service.wechat_callback(code, state)
        return tokens
    except ValueError as e:
        if str(e) == "WECHAT_NOT_BOUND":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail={
                    "error_code": "WECHAT_NOT_BOUND",
                    "message": "账号未绑定，请联系管理员"
                }
            )
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"message": str(e)}
        )
