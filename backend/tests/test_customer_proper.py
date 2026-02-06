"""Customer tests with proper async fixtures.

GOAL/TRACE: GOAL-CUST-001 | VS-CUST-001
"""
import pytest
from fastapi.testclient import TestClient

from app.services.customer_service import CustomerService


class TestCustomerCRUD:
    """Test customer CRUD operations."""
    
    @pytest.mark.asyncio
    async def test_create_customer_success(self, db_session):
        """Test creating a new customer via service."""
        service = CustomerService(db_session)
        
        customer = await service.create_customer(
            data={
                "name": "服务层测试客户",
                "contact_name": "张三",
                "phone": "13800138101",
                "email": "zhangsan@test.com",
                "industry": "互联网",
                "scale": "100-500人",
                "region": "北京",
                "source": "官网注册"
            },
            owner_id="user_13800138100"
        )
        
        assert customer.name == "服务层测试客户"
        assert customer.contact_name == "张三"
        assert customer.phone == "13800138101"
        assert customer.tier == "C"  # Default tier
        assert customer.status == "potential"  # Default status
        assert customer.owner_id == "user_13800138100"
        print(f"✅ Created customer: {customer.id}")
    
    @pytest.mark.asyncio
    async def test_list_customers(self, db_session):
        """Test listing customers."""
        service = CustomerService(db_session)
        
        # Create test customers
        for i in range(3):
            await service.create_customer(
                data={
                    "name": f"列表测试客户{i}",
                    "industry": "互联网",
                },
                owner_id="user_test_list"
            )
        
        # List customers
        customers, total = await service.list_customers(
            user_id="user_test_list",
            user_role="sales_rep",
            limit=10,
            offset=0
        )
        
        assert len(customers) >= 3
        assert total >= 3
        print(f"✅ Listed {len(customers)} customers")
    
    @pytest.mark.asyncio
    async def test_get_customer_detail(self, db_session):
        """Test getting customer detail."""
        service = CustomerService(db_session)
        
        # Create customer
        customer = await service.create_customer(
            data={
                "name": "详情测试客户",
                "contact_name": "李四",
                "phone": "13800138104",
                "industry": "金融"
            },
            owner_id="user_test_detail"
        )
        
        # Get customer
        found = await service.get_customer(customer.id)
        
        assert found is not None
        assert found.name == "详情测试客户"
        print(f"✅ Got customer detail: {found.id}")
    
    @pytest.mark.asyncio
    async def test_update_customer(self, db_session):
        """Test updating customer."""
        service = CustomerService(db_session)
        
        # Create customer
        customer = await service.create_customer(
            data={"name": "更新前名称", "industry": "教育"},
            owner_id="user_test_update"
        )
        
        # Update
        updated = await service.update_customer(
            customer_id=customer.id,
            data={"name": "更新后名称", "status": "following"}
        )
        
        assert updated is not None
        assert updated.name == "更新后名称"
        assert updated.status == "following"
        print(f"✅ Updated customer: {updated.id}")
    
    @pytest.mark.asyncio
    async def test_delete_customer(self, db_session):
        """Test deleting customer."""
        service = CustomerService(db_session)
        
        # Create customer
        customer = await service.create_customer(
            data={"name": "待删除客户", "industry": "医疗"},
            owner_id="user_test_delete"
        )
        
        # Delete
        success = await service.delete_customer(customer.id)
        
        assert success is True
        
        # Verify deleted
        found = await service.get_customer(customer.id)
        assert found is None
        print(f"✅ Deleted customer: {customer.id}")


class TestCustomerFollowUp:
    """Test follow-up functionality."""
    
    @pytest.mark.asyncio
    async def test_add_follow_up(self, db_session):
        """Test adding follow-up record."""
        service = CustomerService(db_session)
        
        # Create customer
        customer = await service.create_customer(
            data={"name": "跟进测试客户", "contact_name": "王五"},
            owner_id="user_test_followup"
        )
        
        # Add follow-up
        follow_up = await service.add_follow_up(
            customer_id=customer.id,
            data={
                "follow_up_type": "phone",
                "content": "电话沟通，客户对产品有浓厚兴趣，下周安排演示",
            },
            sales_id="user_test_followup"
        )
        
        assert follow_up.follow_up_type == "phone"
        assert "演示" in follow_up.content
        print(f"✅ Added follow-up: {follow_up.id}")
    
    @pytest.mark.asyncio
    async def test_get_follow_up_timeline(self, db_session):
        """Test getting follow-up timeline."""
        service = CustomerService(db_session)
        
        # Create customer
        customer = await service.create_customer(
            data={"name": "时间轴测试客户", "contact_name": "赵六"},
            owner_id="user_test_timeline"
        )
        
        # Add multiple follow-ups
        for i in range(3):
            await service.add_follow_up(
                customer_id=customer.id,
                data={
                    "follow_up_type": "phone",
                    "content": f"第{i+1}次跟进记录"
                },
                sales_id="user_test_timeline"
            )
        
        # Get timeline
        follow_ups = await service.get_follow_ups(customer.id)
        
        assert len(follow_ups) >= 3
        print(f"✅ Got {len(follow_ups)} follow-up records")


class TestCustomerPermissions:
    """Test customer data permissions."""
    
    @pytest.mark.asyncio
    async def test_list_with_permission_filter(self, db_session):
        """Test listing with permission filtering."""
        service = CustomerService(db_session)
        
        # Create customers for different owners
        await service.create_customer(
            data={"name": "销售A的客户"},
            owner_id="sales_a"
        )
        await service.create_customer(
            data={"name": "销售B的客户"},
            owner_id="sales_b"
        )
        
        # Sales A can only see own customers
        customers_a, _ = await service.list_customers(
            user_id="sales_a",
            user_role="sales_rep",
            limit=10,
            offset=0
        )
        
        for c in customers_a:
            assert c.owner_id == "sales_a"
        
        # Sales B can only see own customers  
        customers_b, _ = await service.list_customers(
            user_id="sales_b",
            user_role="sales_rep",
            limit=10,
            offset=0
        )
        
        for c in customers_b:
            assert c.owner_id == "sales_b"
        
        print(f"✅ Permission filter works: A sees {len(customers_a)}, B sees {len(customers_b)}")


class TestCustomerAPI:
    """Test customer API endpoints."""
    
    def test_api_create_customer(self, client, auth_headers):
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
        print(f"✅ API created customer: {data['data']['id']}")
    
    def test_api_list_customers(self, client, auth_headers):
        """Test API endpoint for customer listing."""
        response = client.get(
            "/api/v1/customers",
            headers=auth_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "items" in data
        assert "total" in data
        print(f"✅ API listed {data['total']} customers")
    
    def test_api_unauthorized_access(self, client):
        """Test unauthorized access."""
        response = client.get("/api/v1/customers")
        
        assert response.status_code == 401
        print("✅ Unauthorized access correctly rejected")
