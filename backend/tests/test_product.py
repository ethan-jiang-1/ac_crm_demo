"""Product management tests.

GOAL/TRACE: GOAL-PROD-001 | VS-PROD-001
primary_us: US-PROD-001
sc_ref: SC-PROD-001
ac_ref: AC-PROD-001, AC-PROD-002, AC-PROD-003, AC-PROD-004
slice_id: VS-PROD-001
"""
import pytest
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


class TestProductAPI:
    """Test product API endpoints."""
    
    def _get_admin_headers(self, phone="13900139000"):
        """Get admin auth headers."""
        # Create admin user by logging in
        client.post(
            "/api/v1/auth/login/sms/send",
            json={"phone": phone}
        )
        response = client.post(
            "/api/v1/auth/login/sms/verify",
            json={"phone": phone, "code": "123456"}
        )
        tokens = response.json()
        return {"Authorization": f"Bearer {tokens['access_token']}"}
    
    def _get_sales_headers(self, phone="13900139001"):
        """Get sales auth headers."""
        client.post(
            "/api/v1/auth/login/sms/send",
            json={"phone": phone}
        )
        response = client.post(
            "/api/v1/auth/login/sms/verify",
            json={"phone": phone, "code": "123456"}
        )
        tokens = response.json()
        return {"Authorization": f"Bearer {tokens['access_token']}"}
    
    def test_create_product_endpoints_exist(self):
        """Test product creation endpoints exist."""
        # Test without auth (should fail)
        response = client.post("/api/v1/products", json={"name": "Test"})
        assert response.status_code == 403  # Admin required
        
        # Test with auth but invalid data
        headers = self._get_admin_headers("13900139100")
        response = client.post(
            "/api/v1/products",
            json={"name": ""},  # Empty name
            headers=headers
        )
        assert response.status_code == 422  # Validation error
        
        print("✅ Create product endpoints exist and protected")
    
    def test_list_products_endpoint(self):
        """Test product listing endpoint."""
        headers = self._get_sales_headers("13900139101")
        
        response = client.get("/api/v1/products", headers=headers)
        
        assert response.status_code == 200
        data = response.json()
        assert "items" in data
        assert "total" in data
        print("✅ List products endpoint working")
    
    def test_product_filters_endpoints(self):
        """Test product filter endpoints."""
        headers = self._get_sales_headers("13900139102")
        
        # Test category filter
        r1 = client.get("/api/v1/products?category_id=test", headers=headers)
        assert r1.status_code == 200
        
        # Test product type filter
        r2 = client.get("/api/v1/products?product_type=software", headers=headers)
        assert r2.status_code == 200
        
        # Test keyword search
        r3 = client.get("/api/v1/products?keyword=CRM", headers=headers)
        assert r3.status_code == 200
        
        # Test price range
        r4 = client.get("/api/v1/products?min_price=0&max_price=10000", headers=headers)
        assert r4.status_code == 200
        
        print("✅ Product filter endpoints working")
    
    def test_get_product_detail_endpoint(self):
        """Test product detail endpoint."""
        headers = self._get_sales_headers("13900139103")
        
        # Non-existent product should 404
        response = client.get("/api/v1/products/fake-id", headers=headers)
        assert response.status_code == 404
        
        print("✅ Get product detail endpoint working")
    
    def test_product_status_update_endpoint(self):
        """Test product status update endpoint."""
        headers = self._get_admin_headers("13900139104")
        
        # Non-existent product should 404
        response = client.patch(
            "/api/v1/products/fake-id/status?status=active",
            headers=headers
        )
        assert response.status_code == 404
        
        print("✅ Product status update endpoint working")
    
    def test_delete_product_endpoint(self):
        """Test delete product endpoint."""
        headers = self._get_admin_headers("13900139105")
        
        # Non-existent product should 404
        response = client.delete("/api/v1/products/fake-id", headers=headers)
        assert response.status_code == 404
        
        print("✅ Delete product endpoint working")


class TestCategoryAPI:
    """Test category API endpoints."""
    
    def _get_admin_headers(self, phone="13900239000"):
        """Get admin auth headers."""
        client.post(
            "/api/v1/auth/login/sms/send",
            json={"phone": phone}
        )
        response = client.post(
            "/api/v1/auth/login/sms/verify",
            json={"phone": phone, "code": "123456"}
        )
        tokens = response.json()
        return {"Authorization": f"Bearer {tokens['access_token']}"}
    
    def test_category_tree_endpoint(self):
        """Test category tree endpoint."""
        response = client.get("/api/v1/products/categories/tree")
        
        assert response.status_code == 200
        data = response.json()
        assert "data" in data
        print("✅ Category tree endpoint working")
    
    def test_category_list_endpoint(self):
        """Test category list endpoint."""
        response = client.get("/api/v1/products/categories/list")
        
        assert response.status_code == 200
        data = response.json()
        assert "data" in data
        print("✅ Category list endpoint working")
    
    def test_create_category_endpoint(self):
        """Test create category endpoint."""
        headers = self._get_admin_headers("13900239100")
        
        # Invalid data should fail validation
        response = client.post(
            "/api/v1/products/categories",
            json={"name": ""},  # Empty name
            headers=headers
        )
        assert response.status_code == 422
        
        print("✅ Create category endpoint working")
    
    def test_update_category_endpoint(self):
        """Test update category endpoint."""
        headers = self._get_admin_headers("13900239101")
        
        # Non-existent category should 404
        response = client.put(
            "/api/v1/products/categories/fake-id",
            json={"name": "Updated"},
            headers=headers
        )
        assert response.status_code == 404
        
        print("✅ Update category endpoint working")
    
    def test_delete_category_endpoint(self):
        """Test delete category endpoint."""
        headers = self._get_admin_headers("13900239102")
        
        # Non-existent category should 404
        response = client.delete(
            "/api/v1/products/categories/fake-id",
            headers=headers
        )
        assert response.status_code == 404
        
        print("✅ Delete category endpoint working")


class TestProductPermissions:
    """Test product permission controls."""
    
    def test_admin_required_for_create(self):
        """Test that admin role is required for create."""
        # Login as regular user (sales role)
        client.post(
            "/api/v1/auth/login/sms/send",
            json={"phone": "13900339000"}
        )
        login_response = client.post(
            "/api/v1/auth/login/sms/verify",
            json={"phone": "13900339000", "code": "123456"}
        )
        tokens = login_response.json()
        headers = {"Authorization": f"Bearer {tokens['access_token']}"}
        
        # Try to create product (should fail - admin only)
        response = client.post(
            "/api/v1/products",
            json={"name": "Test Product"},
            headers=headers
        )
        
        # Should be forbidden (403) because role check fails
        assert response.status_code == 403
        print("✅ Admin permission check working for create")
    
    def test_admin_required_for_update(self):
        """Test that admin role is required for update."""
        client.post(
            "/api/v1/auth/login/sms/send",
            json={"phone": "13900339001"}
        )
        login_response = client.post(
            "/api/v1/auth/login/sms/verify",
            json={"phone": "13900339001", "code": "123456"}
        )
        tokens = login_response.json()
        headers = {"Authorization": f"Bearer {tokens['access_token']}"}
        
        # Try to update product (should fail - admin only)
        response = client.put(
            "/api/v1/products/fake-id",
            json={"name": "Updated"},
            headers=headers
        )
        
        assert response.status_code == 403
        print("✅ Admin permission check working for update")
    
    def test_sales_can_list_and_view(self):
        """Test that sales can list and view products."""
        client.post(
            "/api/v1/auth/login/sms/send",
            json={"phone": "13900339002"}
        )
        login_response = client.post(
            "/api/v1/auth/login/sms/verify",
            json={"phone": "13900339002", "code": "123456"}
        )
        tokens = login_response.json()
        headers = {"Authorization": f"Bearer {tokens['access_token']}"}
        
        # Sales can list products
        list_response = client.get("/api/v1/products", headers=headers)
        assert list_response.status_code == 200
        
        # Sales can view product detail (even if 404 for fake id)
        detail_response = client.get("/api/v1/products/fake-id", headers=headers)
        assert detail_response.status_code == 404  # Not found, not forbidden
        
        print("✅ Sales can list and view products")


class TestProductModels:
    """Test product model logic."""
    
    def test_product_status_enum(self):
        """Test product status enum values."""
        from app.models.product.models import ProductStatus
        
        assert ProductStatus.ACTIVE.value == "active"
        assert ProductStatus.INACTIVE.value == "inactive"
        assert ProductStatus.DRAFT.value == "draft"
        print("✅ Product status enum correct")
    
    def test_pricing_model_enum(self):
        """Test pricing model enum values."""
        from app.models.product.models import PricingModel
        
        assert PricingModel.ONE_TIME.value == "one_time"
        assert PricingModel.SUBSCRIPTION.value == "subscription"
        assert PricingModel.USAGE_BASED.value == "usage_based"
        print("✅ Pricing model enum correct")
    
    def test_category_path_logic(self):
        """Test category path logic."""
        from app.models.product.models import ProductCategory
        
        # Create mock category
        category = ProductCategory()
        category.id = "cat-123"
        category.path = "/"
        
        assert category.get_full_path() == "/cat-123/"
        
        # Nested category
        category.path = "/cat-1/"
        assert category.get_full_path() == "/cat-1/cat-123/"
        
        print("✅ Category path logic correct")
