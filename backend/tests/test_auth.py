"""Authentication tests.

TRACE: GOAL-AUTH-001, US-AUTH-001, SC-AUTH-001
SUBPLAN: VS-AUTH-001
"""
import pytest
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


class TestSMSLogin:
    """Test SMS code login flow."""
    
    def test_send_sms_code_success(self):
        """Test sending SMS code to valid phone number.
        
        SCENARIO: 手机号验证码登录成功 - Step 1
        """
        response = client.post(
            "/api/v1/auth/login/sms/send",
            json={"phone": "13800138000"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "success"
        assert "message" in data
    
    def test_send_sms_code_invalid_phone(self):
        """Test sending SMS code to invalid phone number."""
        response = client.post(
            "/api/v1/auth/login/sms/send",
            json={"phone": "12345678901"}  # Invalid phone format
        )
        
        assert response.status_code == 422  # Validation error
    
    def test_send_sms_code_frequency_limit(self):
        """Test SMS code frequency limit (60 seconds cooldown).
        
        SCENARIO: 验证码发送频率限制
        """
        # First request
        response1 = client.post(
            "/api/v1/auth/login/sms/send",
            json={"phone": "13800138001"}
        )
        assert response1.status_code == 200
        
        # Second request immediately (should be rate limited)
        response2 = client.post(
            "/api/v1/auth/login/sms/send",
            json={"phone": "13800138001"}
        )
        
        assert response2.status_code == 429
        data = response2.json()
        assert "wait_seconds" in data or "detail" in data
    
    def test_verify_sms_code_success(self):
        """Test verifying SMS code and getting tokens.
        
        SCENARIO: 手机号验证码登录成功 - Step 2
        AC-AUTH-001: 手机号验证码登录
        """
        # First send code
        client.post(
            "/api/v1/auth/login/sms/send",
            json={"phone": "13800138002"}
        )
        
        # Then verify with code "123456" (mock code for testing)
        response = client.post(
            "/api/v1/auth/login/sms/verify",
            json={"phone": "13800138002", "code": "123456"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert "refresh_token" in data
        assert data["token_type"] == "bearer"
        assert "expires_in" in data
    
    def test_verify_sms_code_invalid(self):
        """Test verifying with wrong SMS code.
        
        SCENARIO: 手机号验证码登录失败
        AC-AUTH-001: 异常场景 - 验证码错误
        """
        # Send code
        client.post(
            "/api/v1/auth/login/sms/send",
            json={"phone": "13800138003"}
        )
        
        # Verify with wrong code
        response = client.post(
            "/api/v1/auth/login/sms/verify",
            json={"phone": "13800138003", "code": "000000"}
        )
        
        assert response.status_code == 401
        data = response.json()
        # FastAPI wraps error in detail
        error_detail = data.get("detail", data)
        assert error_detail.get("error_code") == "INVALID_SMS_CODE"
    
    def test_verify_sms_code_expired(self):
        """Test verifying with expired SMS code.
        
        AC-AUTH-001: 边界条件 - 验证码过期
        """
        # This test will be implemented with time mocking in Round 2
        pass  # Placeholder


class TestTokenRefresh:
    """Test token refresh flow."""
    
    def test_refresh_token_success(self):
        """Test refreshing access token with valid refresh token.
        
        SCENARIO: Token自动刷新
        AC-AUTH-004: 登录状态保持与自动续期
        """
        # Login first
        client.post(
            "/api/v1/auth/login/sms/send",
            json={"phone": "13800138004"}
        )
        login_response = client.post(
            "/api/v1/auth/login/sms/verify",
            json={"phone": "13800138004", "code": "123456"}
        )
        
        assert login_response.status_code == 200
        tokens = login_response.json()
        refresh_token = tokens["refresh_token"]
        
        # Refresh token
        response = client.post(
            "/api/v1/auth/refresh",
            json={"refresh_token": refresh_token}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert data["refresh_token"] == refresh_token  # Should remain same
    
    def test_refresh_token_invalid(self):
        """Test refreshing with invalid/expired refresh token.
        
        SCENARIO: Token同时失效
        """
        response = client.post(
            "/api/v1/auth/refresh",
            json={"refresh_token": "invalid_token"}
        )
        
        assert response.status_code == 401


class TestRBAC:
    """Test RBAC permission control."""
    
    def test_access_protected_resource_without_auth(self):
        """Test accessing protected resource without authentication.
        
        SCENARIO: 权限不足访问 (未登录)
        """
        response = client.get("/api/v1/me")
        
        assert response.status_code == 401  # FastAPI HTTPBearer returns 401 when missing
    
    def test_access_protected_resource_with_auth(self):
        """Test accessing protected resource with valid token.
        
        SCENARIO: 正常访问受保护资源
        """
        # Login first
        client.post(
            "/api/v1/auth/login/sms/send",
            json={"phone": "13800138005"}
        )
        login_response = client.post(
            "/api/v1/auth/login/sms/verify",
            json={"phone": "13800138005", "code": "123456"}
        )
        
        tokens = login_response.json()
        access_token = tokens["access_token"]
        
        # Access protected endpoint
        response = client.get(
            "/api/v1/me",
            headers={"Authorization": f"Bearer {access_token}"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "user_id" in data
        assert "role" in data
    
    def test_access_admin_resource_as_sales_rep(self):
        """Test sales rep cannot access admin resources.
        
        SCENARIO: 权限不足访问
        """
        # Login as sales rep (default role)
        client.post(
            "/api/v1/auth/login/sms/send",
            json={"phone": "13800138006"}
        )
        login_response = client.post(
            "/api/v1/auth/login/sms/verify",
            json={"phone": "13800138006", "code": "123456"}
        )
        
        tokens = login_response.json()
        access_token = tokens["access_token"]
        
        # Try to access admin endpoint
        response = client.get(
            "/api/v1/admin/dashboard",
            headers={"Authorization": f"Bearer {access_token}"}
        )
        
        assert response.status_code == 403
        data = response.json()
        assert data["detail"]["error_code"] == "INSUFFICIENT_ROLE"


class TestWeChatLogin:
    """Test WeChat OAuth login."""
    
    def test_wechat_qr_login(self):
        """Test WeChat QR code login flow.
        
        SCENARIO: 微信扫码登录
        AC-AUTH-002: 微信扫码登录
        """
        # Get QR code
        response = client.get("/api/v1/auth/login/wechat/qr")
        
        assert response.status_code == 200
        data = response.json()
        assert "qr_url" in data or "qr_code" in data
    
    def test_wechat_callback(self):
        """Test WeChat OAuth callback.
        
        SCENARIO: 微信扫码登录回调
        """
        response = client.post(
            "/api/v1/auth/login/wechat/callback",
            json={"code": "wechat_auth_code", "state": "random_state"}
        )
        
        # Should either succeed or handle unbound user
        assert response.status_code in [200, 403]
