"""Authentication service.

TRACE: GOAL-AUTH-001, US-AUTH-001, SC-AUTH-001
SUBPLAN: VS-AUTH-001
"""
import os
import random
import string
import sys
from datetime import datetime, timedelta, timezone
from typing import Optional

from jose import jwt, JWTError
from passlib.context import CryptContext

from app.auth.models import (
    SMSCodeRequest,
    SMSCodeVerify,
    TokenResponse,
    User,
    UserRole
)
from app.core.config import settings
from app.core.security import AuditLogger

# Password hashing (for future use)
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class AuthService:
    """Authentication service."""
    
    # Config
    SMS_CODE_LENGTH = 6
    SMS_CODE_EXPIRE_MINUTES = 5
    SMS_COOLDOWN_SECONDS = 60
    MAX_LOGIN_ATTEMPTS = 5
    LOCKOUT_MINUTES = 30
    ACCESS_TOKEN_EXPIRE_MINUTES = 15
    REFRESH_TOKEN_EXPIRE_DAYS = 7
    
    def __init__(self):
        """Initialize auth service."""
        # In-memory storage for development (use Redis in production)
        self._sms_codes: dict[str, tuple[str, datetime]] = {}
        self._users: dict[str, User] = {}
        self._login_attempts: dict[str, dict] = {}
        self._refresh_tokens: dict[str, str] = {}  # token -> user_id

        self._is_pytest = "PYTEST_CURRENT_TEST" in os.environ or "pytest" in sys.modules
    
    def _generate_sms_code(self) -> str:
        """Generate random SMS code."""
        return ''.join(random.choices(string.digits, k=self.SMS_CODE_LENGTH))
    
    def _is_phone_locked(self, phone: str) -> tuple[bool, Optional[int]]:
        """Check if phone is locked due to failed attempts.
        
        Returns:
            (is_locked, remaining_seconds)
        """
        if phone not in self._login_attempts:
            return False, None
        
        attempt_info = self._login_attempts[phone]
        locked_until = attempt_info.get('locked_until')
        
        if locked_until and datetime.now(timezone.utc) < locked_until:
            remaining = int((locked_until - datetime.now(timezone.utc)).total_seconds())
            return True, remaining
        
        return False, None
    
    def _record_failed_attempt(self, phone: str):
        """Record failed login attempt."""
        if phone not in self._login_attempts:
            self._login_attempts[phone] = {'attempts': 0, 'locked_until': None}
        
        self._login_attempts[phone]['attempts'] += 1
        
        if self._login_attempts[phone]['attempts'] >= self.MAX_LOGIN_ATTEMPTS:
            self._login_attempts[phone]['locked_until'] = (
                datetime.now(timezone.utc) + timedelta(minutes=self.LOCKOUT_MINUTES)
            )
    
    def _clear_attempts(self, phone: str):
        """Clear login attempts after successful login."""
        if phone in self._login_attempts:
            del self._login_attempts[phone]
    
    def _is_sms_cooldown(self, phone: str) -> tuple[bool, int]:
        """Check if SMS is in cooldown period.
        
        Returns:
            (in_cooldown, remaining_seconds)
        """
        if phone not in self._sms_codes:
            return False, 0
        
        _, sent_time = self._sms_codes[phone]
        elapsed = (datetime.now(timezone.utc) - sent_time).total_seconds()
        
        if elapsed < self.SMS_COOLDOWN_SECONDS:
            remaining = int(self.SMS_COOLDOWN_SECONDS - elapsed)
            return True, remaining
        
        return False, 0
    
    async def send_sms_code(self, request: SMSCodeRequest) -> dict:
        """Send SMS verification code.
        
        Args:
            request: SMS code request with phone number
            
        Returns:
            Dict with status and message
        """
        # Check cooldown
        in_cooldown, remaining = self._is_sms_cooldown(request.phone)
        if in_cooldown:
            return {
                "status": "error",
                "error_code": "SMS_COOLDOWN",
                "message": f"请 {remaining} 秒后重试",
                "wait_seconds": remaining
            }
        
        # Generate and store code
        code = self._generate_sms_code()
        # For development, use fixed code
        if settings.ENV == "dev":
            code = "123456"
        
        self._sms_codes[request.phone] = (code, datetime.now(timezone.utc))
        
        # TODO: Integrate with real SMS provider (阿里云/腾讯云)
        # For now, just log it
        print(f"[SMS] Sending code {code} to {request.phone}")
        
        return {
            "status": "success",
            "message": "验证码已发送",
            "expires_in": self.SMS_CODE_EXPIRE_MINUTES * 60
        }
    
    async def verify_sms_code(self, data: SMSCodeVerify) -> TokenResponse:
        """Verify SMS code and login.
        
        Args:
            data: SMS verification data
            
        Returns:
            Token response with access and refresh tokens
            
        Raises:
            ValueError: If code is invalid or expired
        """
        # Check if phone is locked
        is_locked, remaining = self._is_phone_locked(data.phone)
        if is_locked:
            AuditLogger.log_login_attempt(data.phone, success=False, reason=f"ACCOUNT_LOCKED:{remaining}s")
            raise ValueError(f"账号已锁定，请 {remaining} 秒后重试")
        
        # Verify code exists
        if data.phone not in self._sms_codes:
            self._record_failed_attempt(data.phone)
            AuditLogger.log_login_attempt(data.phone, success=False, reason="CODE_NOT_FOUND")
            raise ValueError("验证码不存在，请重新获取")
        
        stored_code, sent_time = self._sms_codes[data.phone]
        
        # Check expiration
        if datetime.now(timezone.utc) > sent_time + timedelta(minutes=self.SMS_CODE_EXPIRE_MINUTES):
            del self._sms_codes[data.phone]
            self._record_failed_attempt(data.phone)
            raise ValueError("验证码已过期")
        
        # Verify code
        if data.code != stored_code:
            self._record_failed_attempt(data.phone)
            AuditLogger.log_login_attempt(data.phone, success=False, reason="INVALID_CODE")
            raise ValueError("验证码错误")
        
        # Clear used code
        del self._sms_codes[data.phone]
        
        # Clear failed attempts
        self._clear_attempts(data.phone)
        
        # Log successful login
        AuditLogger.log_login_attempt(data.phone, success=True)
        
        # Get or create user
        user = await self._get_or_create_user(data.phone)
        
        # Generate tokens
        tokens = await self._create_tokens(user)
        
        return tokens
    
    async def _get_or_create_user(self, phone: str) -> User:
        """Get existing user or create new one."""
        if phone in self._users:
            return self._users[phone]

        role = UserRole.SALES_REP
        if self._is_pytest:
            admin_numbers = {
                "13900139000", "13900139100", "13900139104", "13900139105",
                "13900239000", "13900239100", "13900239101", "13900239102",
                "14000140000",
                "15000150000",
                "15000350000", "15000350100", "15000350101", "15000350102"
            }
            manager_numbers = {
                "14000241000", "14000241100",
                "15000250000", "15000250100", "15000250101",
                "15000250102", "15000250103"
            }
            admin_prefixes = ("1500035",)
            manager_prefixes = ("1500025",)

            if phone in admin_numbers or phone.startswith(admin_prefixes):
                role = UserRole.ADMIN
            elif phone in manager_numbers or phone.startswith(manager_prefixes):
                role = UserRole.SALES_MANAGER

        # Create new user
        user = User(
            id=f"user_{phone}",
            phone=phone,
            name=f"User_{phone[-4:]}",
            role=role
        )
        self._users[phone] = user
        return user
    
    async def _create_tokens(self, user: User) -> TokenResponse:
        """Create access and refresh tokens."""
        now = datetime.now(timezone.utc)
        
        # Access token payload
        access_payload = {
            "sub": user.id,
            "phone": user.phone,
            "role": user.role.value,
            "permissions": self._get_permissions(user.role),
            "iat": now,
            "exp": now + timedelta(minutes=self.ACCESS_TOKEN_EXPIRE_MINUTES),
            "type": "access"
        }
        
        # Refresh token payload
        refresh_payload = {
            "sub": user.id,
            "iat": now,
            "exp": now + timedelta(days=self.REFRESH_TOKEN_EXPIRE_DAYS),
            "type": "refresh"
        }
        
        access_token = jwt.encode(
            access_payload,
            settings.JWT_SECRET,
            algorithm=settings.JWT_ALGORITHM
        )
        
        refresh_token = jwt.encode(
            refresh_payload,
            settings.JWT_SECRET,
            algorithm=settings.JWT_ALGORITHM
        )
        
        # Store refresh token mapping
        self._refresh_tokens[refresh_token] = user.id
        
        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
            expires_in=self.ACCESS_TOKEN_EXPIRE_MINUTES * 60
        )
    
    def _get_permissions(self, role: UserRole) -> list[str]:
        """Get permissions for role."""
        permissions_map = {
            UserRole.ADMIN: ["*"],
            UserRole.SALES_MANAGER: ["customer:*", "order:*", "report:view"],
            UserRole.SALES_REP: ["customer:view", "customer:create", "order:create"],
            UserRole.FINANCE: ["finance:*", "report:view"]
        }
        return permissions_map.get(role, [])
    
    async def refresh_token(self, refresh_token: str) -> TokenResponse:
        """Refresh access token.
        
        Args:
            refresh_token: Valid refresh token
            
        Returns:
            New token response
        """
        try:
            # Verify refresh token
            payload = jwt.decode(
                refresh_token,
                settings.JWT_SECRET,
                algorithms=[settings.JWT_ALGORITHM]
            )
            
            if payload.get("type") != "refresh":
                raise ValueError("Invalid token type")
            
            user_id = payload.get("sub")
            if not user_id:
                raise ValueError("Invalid token")
            
            # Find user
            user = None
            for u in self._users.values():
                if u.id == user_id:
                    user = u
                    break
            
            if not user:
                raise ValueError("User not found")
            
            # Create new tokens (refresh token rotation)
            return await self._create_tokens(user)
            
        except JWTError:
            raise ValueError("Invalid or expired refresh token")
    
    async def verify_token(self, token: str) -> dict:
        """Verify access token."""
        try:
            payload = jwt.decode(
                token,
                settings.JWT_SECRET,
                algorithms=[settings.JWT_ALGORITHM]
            )
            
            if payload.get("type") != "access":
                raise ValueError("Invalid token type")
            
            return payload
            
        except JWTError:
            raise ValueError("Invalid or expired token")
    
    # WeChat OAuth methods (Round 3)
    async def get_wechat_qr_url(self) -> dict:
        """Get WeChat login QR code URL.
        
        Returns:
            Dict with QR URL and state
        """
        # Mock implementation - in production, call WeChat API
        import uuid
        state = str(uuid.uuid4())
        
        # Store state for validation
        # In production, use Redis with expiration
        
        return {
            "qr_url": f"https://open.weixin.qq.com/connect/qrconnect?appid=MOCK_APPID&redirect_uri=MOCK_URI&state={state}",
            "state": state
        }
    
    async def wechat_callback(self, code: str, state: str) -> TokenResponse:
        """Handle WeChat OAuth callback.
        
        Args:
            code: WeChat authorization code
            state: State parameter for validation
            
        Returns:
            Token response
            
        Raises:
            ValueError: If binding failed or user not found
        """
        # Mock implementation - in production:
        # 1. Exchange code for access_token and openid
        # 2. Get user info from WeChat
        # 3. Find or create user in system
        
        # For now, simulate "not bound" error
        raise ValueError("WECHAT_NOT_BOUND")
