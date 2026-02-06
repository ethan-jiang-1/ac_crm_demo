"""Customer async tests with proper database handling.

GOAL/TRACE: GOAL-CUST-001 | VS-CUST-001
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy.ext.asyncio import AsyncSession

from app.main import app
from app.core.database import AsyncSessionLocal
from app.services.customer_service import CustomerService
from app.models.customer.models import Customer, CustomerStatus


# Use async client for tests
@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
async def db():
    async with AsyncSessionLocal() as session:
        yield session


@pytest.fixture
def auth_headers(client):
    """Get auth headers."""
    client.post(
        "/api/v1/auth/login/sms/send",
        json={"phone": "13800139000"}
    )
    login_response = client.post(
        "/api/v1/auth/login/sms/verify",
        json={"phone": "13800139000", "code": "123456"}
    )
    tokens = login_response.json()
    return {"Authorization": f"Bearer {tokens['access_token']}"}


@pytest.mark.asyncio
async def test_customer_service_create(db):
    """Test customer creation via service layer."""
    service = CustomerService(db)
    
    customer = await service.create_customer(
        data={
            "name": "服务层测试客户",
            "contact_name": "测试联系人",
            "phone": "13800139001",
            "industry": "科技",
        },
        owner_id="user_test_001"
    )
    
    assert customer.name == "服务层测试客户"
    assert customer.contact_name == "测试联系人"
    assert customer.tier == "C"  # Default tier
    assert customer.status == "potential"  # Default status
    assert customer.owner_id == "user_test_001"


@pytest.mark.asyncio
async def test_customer_service_list(db):
    """Test customer listing with filters."""
    service = CustomerService(db)
    
    # Create test customers
    for i in range(3):
        await service.create_customer(
            data={
                "name": f"列表测试客户{i}",
                "industry": "互联网",
            },
            owner_id="user_test_002"
        )
    
    # List customers
    customers, total = await service.list_customers(
        user_id="user_test_002",
        user_role="sales_rep",
        limit=10,
        offset=0
    )
    
    assert len(customers) >= 3
    assert total >= 3


@pytest.mark.asyncio
async def test_customer_service_follow_up(db):
    """Test follow-up functionality."""
    service = CustomerService(db)
    
    # Create customer
    customer = await service.create_customer(
        data={"name": "跟进测试客户", "contact_name": "李四"},
        owner_id="user_test_003"
    )
    
    # Add follow-up
    follow_up = await service.add_follow_up(
        customer_id=customer.id,
        data={
            "follow_up_type": "phone",
            "content": "电话沟通，客户有意向",
        },
        sales_id="user_test_003"
    )
    
    assert follow_up.follow_up_type == "phone"
    assert follow_up.content == "电话沟通，客户有意向"
    assert follow_up.customer_id == customer.id
    
    # Get follow-ups
    follow_ups = await service.get_follow_ups(customer.id)
    assert len(follow_ups) >= 1


def test_api_create_customer(client, auth_headers):
    """Test API endpoint for customer creation."""
    response = client.post(
        "/api/v1/customers",
        json={
            "name": "API测试客户",
            "contact_name": "API联系人",
            "phone": "13800139002",
            "email": "api@test.com",
            "industry": "金融",
            "region": "上海",
        },
        headers=auth_headers
    )
    
    assert response.status_code == 201
    data = response.json()
    assert data["status"] == "success"
    assert data["data"]["name"] == "API测试客户"
    assert data["data"]["tier"] == "C"


def test_api_list_customers(client, auth_headers):
    """Test API endpoint for customer listing."""
    # First create a customer
    client.post(
        "/api/v1/customers",
        json={"name": "列表API测试客户", "industry": "教育"},
        headers=auth_headers
    )
    
    response = client.get(
        "/api/v1/customers",
        headers=auth_headers
    )
    
    assert response.status_code == 200
    data = response.json()
    assert "items" in data
    assert "total" in data


def test_api_get_customer_detail(client, auth_headers):
    """Test API endpoint for customer detail."""
    # Create customer
    create_response = client.post(
        "/api/v1/customers",
        json={"name": "详情API测试客户", "contact_name": "张三"},
        headers=auth_headers
    )
    customer_id = create_response.json()["data"]["id"]
    
    # Get detail
    response = client.get(
        f"/api/v1/customers/{customer_id}",
        headers=auth_headers
    )
    
    assert response.status_code == 200
    data = response.json()
    assert data["data"]["name"] == "详情API测试客户"
    assert "follow_ups" in data["data"]


def test_api_add_follow_up(client, auth_headers):
    """Test API endpoint for adding follow-up."""
    # Create customer
    create_response = client.post(
        "/api/v1/customers",
        json={"name": "跟进API测试客户"},
        headers=auth_headers
    )
    customer_id = create_response.json()["data"]["id"]
    
    # Add follow-up
    response = client.post(
        f"/api/v1/customers/{customer_id}/follow-ups",
        json={
            "follow_up_type": "visit",
            "content": "拜访客户，讨论合作细节",
        },
        headers=auth_headers
    )
    
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "success"
    assert data["data"]["follow_up_type"] == "visit"
