"""Customer management tests.

GOAL/TRACE: GOAL-CUST-001 | VS-CUST-001
primary_us: US-CUST-001
source_us: US-CUST-001, US-CUST-002
sc_ref: SC-CUST-001
ac_ref: AC-CUST-001, AC-CUST-002, AC-CUST-003, AC-CUST-004
slice_id: VS-CUST-001
"""
import pytest
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


class TestCustomerCRUD:
    """Test customer CRUD operations."""
    
    def _get_auth_headers(self, phone="13800138000"):
        """Helper to get auth headers."""
        # Send SMS code
        client.post(
            "/api/v1/auth/login/sms/send",
            json={"phone": phone}
        )
        # Login
        login_response = client.post(
            "/api/v1/auth/login/sms/verify",
            json={"phone": phone, "code": "123456"}
        )
        tokens = login_response.json()
        return {"Authorization": f"Bearer {tokens['access_token']}"}
    
    def test_create_customer_success(self):
        """Test creating a new customer.
        
        SC-CUST-001: 客户创建与查询
        """
        headers = self._get_auth_headers("13800138100")
        
        response = client.post(
            "/api/v1/customers",
            json={
                "name": "测试科技有限公司",
                "contact_name": "张三",
                "phone": "13800138101",
                "email": "zhangsan@test.com",
                "industry": "互联网",
                "scale": "100-500人",
                "region": "北京",
                "source": "官网注册"
            },
            headers=headers
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["status"] == "success"
        assert data["data"]["name"] == "测试科技有限公司"
        assert data["data"]["tier"] == "C"  # Default tier
        assert data["data"]["status"] == "potential"  # Default status
        
        # Save customer_id for later tests
        return data["data"]["id"]
    
    def test_create_customer_unauthorized(self):
        """Test creating customer without auth."""
        response = client.post(
            "/api/v1/customers",
            json={"name": "未授权客户"}
        )
        
        assert response.status_code == 401  # HTTPBearer returns 401 when missing
    
    def test_list_customers(self):
        """Test listing customers.
        
        SC-CUST-001: 客户列表查询
        """
        headers = self._get_auth_headers("13800138102")
        
        # First create a customer
        client.post(
            "/api/v1/customers",
            json={
                "name": "列表测试客户",
                "industry": "制造业"
            },
            headers=headers
        )
        
        # List customers
        response = client.get(
            "/api/v1/customers",
            headers=headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "items" in data
        assert "total" in data
        assert len(data["items"]) >= 1
    
    def test_get_customer_detail(self):
        """Test getting customer detail with 360° view.
        
        AC-CUST-001: 客户360°视图
        """
        headers = self._get_auth_headers("13800138103")
        
        # Create customer
        create_response = client.post(
            "/api/v1/customers",
            json={
                "name": "详情测试客户",
                "contact_name": "李四",
                "phone": "13800138104",
                "industry": "金融"
            },
            headers=headers
        )
        customer_id = create_response.json()["data"]["id"]
        
        # Get detail
        response = client.get(
            f"/api/v1/customers/{customer_id}",
            headers=headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "success"
        assert data["data"]["name"] == "详情测试客户"
        assert "follow_ups" in data["data"]  # 360°视图包含跟进记录
    
    def test_update_customer(self):
        """Test updating customer."""
        headers = self._get_auth_headers("13800138105")
        
        # Create customer
        create_response = client.post(
            "/api/v1/customers",
            json={
                "name": "更新前名称",
                "industry": "教育"
            },
            headers=headers
        )
        customer_id = create_response.json()["data"]["id"]
        
        # Update
        response = client.put(
            f"/api/v1/customers/{customer_id}",
            json={
                "name": "更新后名称",
                "status": "following"
            },
            headers=headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["data"]["name"] == "更新后名称"
        assert data["data"]["status"] == "following"
    
    def test_delete_customer(self):
        """Test deleting customer."""
        headers = self._get_auth_headers("13800138106")
        
        # Create customer
        create_response = client.post(
            "/api/v1/customers",
            json={
                "name": "待删除客户",
                "industry": "医疗"
            },
            headers=headers
        )
        customer_id = create_response.json()["data"]["id"]
        
        # Delete
        response = client.delete(
            f"/api/v1/customers/{customer_id}",
            headers=headers
        )
        
        assert response.status_code == 200
        assert response.json()["status"] == "success"
        
        # Verify deleted
        get_response = client.get(
            f"/api/v1/customers/{customer_id}",
            headers=headers
        )
        assert get_response.status_code == 404


class TestCustomerFollowUp:
    """Test follow-up functionality."""
    
    def _get_auth_headers(self, phone="13800138200"):
        """Helper to get auth headers."""
        client.post(
            "/api/v1/auth/login/sms/send",
            json={"phone": phone}
        )
        login_response = client.post(
            "/api/v1/auth/login/sms/verify",
            json={"phone": phone, "code": "123456"}
        )
        tokens = login_response.json()
        return {"Authorization": f"Bearer {tokens['access_token']}"}
    
    def test_add_follow_up(self):
        """Test adding follow-up record.
        
        AC-CUST-002: 跟进历史时间轴
        """
        headers = self._get_auth_headers("13800138201")
        
        # Create customer
        create_response = client.post(
            "/api/v1/customers",
            json={
                "name": "跟进测试客户",
                "contact_name": "王五"
            },
            headers=headers
        )
        customer_id = create_response.json()["data"]["id"]
        
        # Add follow-up
        response = client.post(
            f"/api/v1/customers/{customer_id}/follow-ups",
            json={
                "follow_up_type": "phone",
                "content": "电话沟通，客户对产品有浓厚兴趣，下周安排演示",
                "next_follow_up_type": "visit"
            },
            headers=headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "success"
        assert data["data"]["follow_up_type"] == "phone"
        assert "演示" in data["data"]["content"]
    
    def test_get_follow_up_timeline(self):
        """Test getting follow-up timeline.
        
        SC-CUST-001: 跟进历史时间轴展示
        """
        headers = self._get_auth_headers("13800138202")
        
        # Create customer
        create_response = client.post(
            "/api/v1/customers",
            json={
                "name": "时间轴测试客户",
                "contact_name": "赵六"
            },
            headers=headers
        )
        customer_id = create_response.json()["data"]["id"]
        
        # Add multiple follow-ups
        for i in range(3):
            client.post(
                f"/api/v1/customers/{customer_id}/follow-ups",
                json={
                    "follow_up_type": "phone",
                    "content": f"第{i+1}次跟进记录"
                },
                headers=headers
            )
        
        # Get timeline
        response = client.get(
            f"/api/v1/customers/{customer_id}/follow-ups",
            headers=headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert len(data["data"]) >= 3
        # Should be ordered by created_at desc


class TestCustomerPermissions:
    """Test customer data permissions."""
    
    def test_customer_not_found(self):
        """Test accessing non-existent customer."""
        headers = self._get_auth_headers("13800138300")
        
        response = client.get(
            "/api/v1/customers/non-existent-id",
            headers=headers
        )
        
        assert response.status_code == 404
    
    def _get_auth_headers(self, phone):
        """Helper to get auth headers."""
        client.post(
            "/api/v1/auth/login/sms/send",
            json={"phone": phone}
        )
        login_response = client.post(
            "/api/v1/auth/login/sms/verify",
            json={"phone": phone, "code": "123456"}
        )
        tokens = login_response.json()
        return {"Authorization": f"Bearer {tokens['access_token']}"}
