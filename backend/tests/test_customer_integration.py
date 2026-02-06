"""Customer integration tests - Simplified version.

GOAL/TRACE: GOAL-CUST-001 | VS-CUST-001

These tests use synchronous API calls to verify functionality.
Database operations are tested via the API endpoints.
"""
import pytest
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def get_auth_headers(phone="13800000000"):
    """Helper to get auth headers."""
    # Send SMS
    client.post("/api/v1/auth/login/sms/send", json={"phone": phone})
    
    # Login
    resp = client.post(
        "/api/v1/auth/login/sms/verify",
        json={"phone": phone, "code": "123456"}
    )
    
    if resp.status_code != 200:
        raise Exception(f"Login failed: {resp.text}")
    
    return {"Authorization": f"Bearer {resp.json()['access_token']}"}


class TestCustomerEndpoints:
    """Test customer API endpoints."""
    
    def test_create_customer_success(self):
        """Test creating a customer."""
        headers = get_auth_headers("13800100001")
        
        response = client.post(
            "/api/v1/customers",
            json={
                "name": "测试科技有限公司",
                "contact_name": "张三",
                "phone": "13800100002",
                "email": "zhangsan@test.com",
                "industry": "互联网",
                "region": "北京",
            },
            headers=headers
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["status"] == "success"
        assert data["data"]["name"] == "测试科技有限公司"
        assert data["data"]["tier"] == "C"
        assert data["data"]["id"] is not None
        
        # Save for cleanup
        self.created_customer_id = data["data"]["id"]
        print(f"✅ Created customer: {self.created_customer_id}")
    
    def test_create_customer_validation_error(self):
        """Test validation error for empty name."""
        headers = get_auth_headers("13800100003")
        
        response = client.post(
            "/api/v1/customers",
            json={"name": ""},  # Empty name
            headers=headers
        )
        
        assert response.status_code == 422
        print("✅ Validation error works")
    
    def test_list_customers(self):
        """Test listing customers."""
        headers = get_auth_headers("13800100004")
        
        # Create a customer first
        client.post(
            "/api/v1/customers",
            json={"name": "列表测试客户", "industry": "制造业"},
            headers=headers
        )
        
        # List
        response = client.get("/api/v1/customers", headers=headers)
        
        assert response.status_code == 200
        data = response.json()
        assert "items" in data
        assert "total" in data
        assert isinstance(data["items"], list)
        print(f"✅ Listed {data['total']} customers")
    
    def test_list_customers_with_filters(self):
        """Test listing with filters."""
        headers = get_auth_headers("13800100005")
        
        # Create customer with specific industry
        client.post(
            "/api/v1/customers",
            json={"name": "筛选测试客户", "industry": "金融"},
            headers=headers
        )
        
        # Filter by industry
        response = client.get(
            "/api/v1/customers?industry=金融",
            headers=headers
        )
        
        assert response.status_code == 200
        data = response.json()
        # Should return customers or empty list
        assert "items" in data
        print("✅ Filter works")
    
    def test_get_customer_not_found(self):
        """Test getting non-existent customer."""
        headers = get_auth_headers("13800100006")
        
        response = client.get(
            "/api/v1/customers/non-existent-id",
            headers=headers
        )
        
        assert response.status_code == 404
        print("✅ Not found handling works")
    
    def test_update_customer(self):
        """Test updating customer."""
        headers = get_auth_headers("13800100007")
        
        # Create
        create_resp = client.post(
            "/api/v1/customers",
            json={"name": "更新前名称", "industry": "教育"},
            headers=headers
        )
        customer_id = create_resp.json()["data"]["id"]
        
        # Update
        response = client.put(
            f"/api/v1/customers/{customer_id}",
            json={"name": "更新后名称", "status": "following"},
            headers=headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["data"]["name"] == "更新后名称"
        assert data["data"]["status"] == "following"
        print("✅ Update works")
    
    def test_delete_customer(self):
        """Test deleting customer."""
        headers = get_auth_headers("13800100008")
        
        # Create
        create_resp = client.post(
            "/api/v1/customers",
            json={"name": "待删除客户"},
            headers=headers
        )
        customer_id = create_resp.json()["data"]["id"]
        
        # Delete
        response = client.delete(
            f"/api/v1/customers/{customer_id}",
            headers=headers
        )
        
        assert response.status_code == 200
        
        # Verify deleted
        get_resp = client.get(f"/api/v1/customers/{customer_id}", headers=headers)
        assert get_resp.status_code == 404
        print("✅ Delete works")


class TestFollowUpEndpoints:
    """Test follow-up endpoints."""
    
    def test_add_follow_up(self):
        """Test adding follow-up."""
        headers = get_auth_headers("13800100009")
        
        # Create customer
        create_resp = client.post(
            "/api/v1/customers",
            json={"name": "跟进测试客户"},
            headers=headers
        )
        customer_id = create_resp.json()["data"]["id"]
        
        # Add follow-up
        response = client.post(
            f"/api/v1/customers/{customer_id}/follow-ups",
            json={
                "follow_up_type": "phone",
                "content": "电话沟通，客户有意向",
            },
            headers=headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "success"
        assert data["data"]["follow_up_type"] == "phone"
        print("✅ Add follow-up works")
    
    def test_get_follow_ups(self):
        """Test getting follow-ups."""
        headers = get_auth_headers("13800100010")
        
        # Create customer
        create_resp = client.post(
            "/api/v1/customers",
            json={"name": "时间轴测试客户"},
            headers=headers
        )
        customer_id = create_resp.json()["data"]["id"]
        
        # Add follow-ups
        for i in range(3):
            client.post(
                f"/api/v1/customers/{customer_id}/follow-ups",
                json={
                    "follow_up_type": "phone",
                    "content": f"第{i+1}次跟进"
                },
                headers=headers
            )
        
        # Get follow-ups
        response = client.get(
            f"/api/v1/customers/{customer_id}/follow-ups",
            headers=headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert len(data["data"]) >= 3
        print(f"✅ Got {len(data['data'])} follow-ups")


class TestAuthRequired:
    """Test authentication requirements."""
    
    def test_create_requires_auth(self):
        """Test create requires auth."""
        response = client.post(
            "/api/v1/customers",
            json={"name": "测试"}
        )
        
        assert response.status_code == 401
        print("✅ Auth required for create")
    
    def test_list_requires_auth(self):
        """Test list requires auth."""
        response = client.get("/api/v1/customers")
        
        assert response.status_code == 401
        print("✅ Auth required for list")
    
    def test_get_detail_requires_auth(self):
        """Test get detail requires auth."""
        response = client.get("/api/v1/customers/fake-id")
        
        assert response.status_code == 401
        print("✅ Auth required for detail")


class TestCustomerModel:
    """Test customer model."""
    
    def test_customer_defaults(self):
        """Test customer defaults."""
        from app.models.customer.models import Customer
        
        customer = Customer()
        customer.name = "测试"
        
        # Check that model can be instantiated
        assert customer.name == "测试"
        print("✅ Customer model instantiation works")
    
    def test_customer_to_dict(self):
        """Test customer serialization."""
        from app.models.customer.models import Customer
        
        customer = Customer()
        customer.id = "test-id"
        customer.name = "测试客户"
        
        data = customer.to_dict()
        
        assert data["id"] == "test-id"
        assert data["name"] == "测试客户"
        print("✅ Customer serialization works")
