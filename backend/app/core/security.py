"""Security utilities.

TRACE: GOAL-AUTH-001, US-AUTH-001, SC-AUTH-001
SUBPLAN: WS01_AUTH
"""
import re
from typing import Tuple

from app.core.logging import auth_logger


class SecurityValidator:
    """Security validation utilities."""
    
    @staticmethod
    def validate_phone(phone: str) -> Tuple[bool, str]:
        """Validate phone number format.
        
        Args:
            phone: Phone number string
            
        Returns:
            (is_valid, error_message)
        """
        if not phone:
            return False, "手机号不能为空"
        
        # Chinese mobile phone pattern
        pattern = r'^1[3-9]\d{9}$'
        if not re.match(pattern, phone):
            return False, "手机号格式不正确"
        
        return True, ""
    
    @staticmethod
    def validate_password(password: str) -> Tuple[bool, str]:
        """Validate password strength.
        
        Args:
            password: Password string
            
        Returns:
            (is_valid, error_message)
        """
        if not password:
            return False, "密码不能为空"
        
        if len(password) < 8:
            return False, "密码长度至少8位"
        
        if not re.search(r'[A-Z]', password):
            return False, "密码必须包含大写字母"
        
        if not re.search(r'[a-z]', password):
            return False, "密码必须包含小写字母"
        
        if not re.search(r'\d', password):
            return False, "密码必须包含数字"
        
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            return False, "密码必须包含特殊字符"
        
        return True, ""
    
    @staticmethod
    def sanitize_input(text: str) -> str:
        """Sanitize user input to prevent injection attacks.
        
        Args:
            text: Input text
            
        Returns:
            Sanitized text
        """
        if not text:
            return text
        
        # Remove potential XSS patterns
        # This is a basic implementation - consider using bleach library for production
        dangerous = ['<script>', '</script>', 'javascript:', 'onerror=', 'onload=']
        result = text
        for pattern in dangerous:
            result = result.lower().replace(pattern, '')
        
        return result


class AuditLogger:
    """Security audit logger."""
    
    @staticmethod
    def log_login_attempt(phone: str, success: bool, ip: str = None, reason: str = None):
        """Log login attempt.
        
        Args:
            phone: Phone number
            success: Whether login succeeded
            ip: Client IP address
            reason: Failure reason
        """
        status = "SUCCESS" if success else "FAILED"
        message = f"LOGIN_ATTEMPT: phone={phone}, status={status}"
        if ip:
            message += f", ip={ip}"
        if reason:
            message += f", reason={reason}"
        
        if success:
            auth_logger.info(message)
        else:
            auth_logger.warning(message)
    
    @staticmethod
    def log_token_refresh(user_id: str, success: bool, ip: str = None):
        """Log token refresh.
        
        Args:
            user_id: User ID
            success: Whether refresh succeeded
            ip: Client IP address
        """
        status = "SUCCESS" if success else "FAILED"
        message = f"TOKEN_REFRESH: user_id={user_id}, status={status}"
        if ip:
            message += f", ip={ip}"
        
        auth_logger.info(message)
    
    @staticmethod
    def log_permission_denied(user_id: str, resource: str, required_perm: str, ip: str = None):
        """Log permission denied.
        
        Args:
            user_id: User ID
            resource: Requested resource
            required_perm: Required permission
            ip: Client IP address
        """
        message = f"PERMISSION_DENIED: user_id={user_id}, resource={resource}, required={required_perm}"
        if ip:
            message += f", ip={ip}"
        
        auth_logger.warning(message)
