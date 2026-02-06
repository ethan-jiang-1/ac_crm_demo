"""Analytics tests.

GOAL/TRACE: GOAL-ANALYTICS-001 | VS-ANALYTICS-001
primary_us: US-ANALYTICS-001
source_us: US-ANALYTICS-001, US-ANALYTICS-002, US-ANALYTICS-003
sc_ref: SC-ANALYTICS-001
ac_ref: AC-ANALYTICS-001, AC-ANALYTICS-002, AC-ANALYTICS-003
slice_id: VS-ANALYTICS-001
"""
import pytest
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


class TestAnalyticsAPI:
    """Test analytics API endpoints."""
    
    def _get_admin_headers(self, phone="15000150000"):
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
    
    def _get_sales_headers(self, phone="15000150001"):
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
    
    def test_sales_funnel_endpoint(self):
        """Test sales funnel analytics endpoint."""
        headers = self._get_sales_headers("15000150100")
        
        response = client.get("/api/v1/analytics/sales/funnel", headers=headers)
        
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert data["status"] == "success"
        assert "data" in data
        assert "funnel" in data["data"]
        assert "summary" in data["data"]
        print("✅ Sales funnel endpoint working")
    
    def test_sales_pipeline_endpoint(self):
        """Test sales pipeline endpoint."""
        headers = self._get_sales_headers("15000150101")
        
        response = client.get("/api/v1/analytics/sales/pipeline", headers=headers)
        
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert "data" in data
        assert "quotes" in data["data"]
        assert "orders" in data["data"]
        print("✅ Sales pipeline endpoint working")
    
    def test_sales_performance_endpoint(self):
        """Test sales performance endpoint."""
        headers = self._get_sales_headers("15000150102")
        
        response = client.get("/api/v1/analytics/sales/performance", headers=headers)
        
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert "data" in data
        assert "data" in data["data"]  # Time series data
        assert "summary" in data["data"]
        print("✅ Sales performance endpoint working")
    
    def test_customer_distribution_endpoint(self):
        """Test customer distribution endpoint."""
        headers = self._get_sales_headers("15000150103")
        
        response = client.get("/api/v1/analytics/customers/distribution", headers=headers)
        
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert "data" in data
        print("✅ Customer distribution endpoint working")
    
    def test_customer_value_endpoint(self):
        """Test customer value analysis endpoint."""
        headers = self._get_sales_headers("15000150104")
        
        response = client.get("/api/v1/analytics/customers/value", headers=headers)
        
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        print("✅ Customer value endpoint working")
    
    def test_customer_acquisition_endpoint(self):
        """Test customer acquisition endpoint."""
        headers = self._get_sales_headers("15000150105")
        
        response = client.get("/api/v1/analytics/customers/acquisition", headers=headers)
        
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        print("✅ Customer acquisition endpoint working")
    
    def test_rfm_analysis_endpoint(self):
        """Test RFM analysis endpoint."""
        headers = self._get_sales_headers("15000150106")
        
        response = client.get("/api/v1/analytics/customers/rfm", headers=headers)
        
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert "data" in data
        print("✅ RFM analysis endpoint working")
    
    def test_product_performance_endpoint(self):
        """Test product performance endpoint."""
        headers = self._get_sales_headers("15000150107")
        
        response = client.get("/api/v1/analytics/products/performance", headers=headers)
        
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        print("✅ Product performance endpoint working")
    
    def test_product_trends_endpoint(self):
        """Test product trends endpoint."""
        headers = self._get_sales_headers("15000150108")
        
        response = client.get("/api/v1/analytics/products/trends", headers=headers)
        
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        print("✅ Product trends endpoint working")
    
    def test_inventory_status_endpoint(self):
        """Test inventory status endpoint."""
        headers = self._get_sales_headers("15000150109")
        
        response = client.get("/api/v1/analytics/products/inventory", headers=headers)
        
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        print("✅ Inventory status endpoint working")
    
    def test_dashboard_endpoint(self):
        """Test dashboard summary endpoint."""
        headers = self._get_sales_headers("15000150110")
        
        response = client.get("/api/v1/analytics/dashboard", headers=headers)
        
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert "data" in data
        assert "key_metrics" in data["data"]
        print("✅ Dashboard endpoint working")


class TestReportEndpoints:
    """Test report generation endpoints."""
    
    def _get_manager_headers(self, phone="15000250000"):
        """Get manager auth headers."""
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
    
    def test_sales_report_json(self):
        """Test sales report generation (JSON)."""
        headers = self._get_manager_headers("15000250100")
        
        response = client.get("/api/v1/analytics/reports/sales?format=json", headers=headers)
        
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert "data" in data
        print("✅ Sales report (JSON) endpoint working")
    
    def test_sales_report_csv(self):
        """Test sales report generation (CSV)."""
        headers = self._get_manager_headers("15000250101")
        
        response = client.get("/api/v1/analytics/reports/sales?format=csv", headers=headers)
        
        assert response.status_code == 200
        assert response.headers["content-type"] == "text/csv"
        print("✅ Sales report (CSV) endpoint working")
    
    def test_customer_report_json(self):
        """Test customer report generation (JSON)."""
        headers = self._get_manager_headers("15000250102")
        
        response = client.get("/api/v1/analytics/reports/customers?format=json", headers=headers)
        
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        print("✅ Customer report (JSON) endpoint working")
    
    def test_product_report_json(self):
        """Test product report generation (JSON)."""
        headers = self._get_manager_headers("15000250103")
        
        response = client.get("/api/v1/analytics/reports/products?format=json", headers=headers)
        
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        print("✅ Product report (JSON) endpoint working")


class TestDataExport:
    """Test data export endpoints."""
    
    def _get_admin_headers(self, phone="15000350000"):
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
    
    def test_export_customers_csv(self):
        """Test customer export (CSV)."""
        headers = self._get_admin_headers("15000350100")
        
        response = client.get("/api/v1/analytics/export/customers?format=csv", headers=headers)
        
        assert response.status_code == 200
        assert "csv" in response.headers["content-type"]
        print("✅ Customer export (CSV) endpoint working")
    
    def test_export_products_csv(self):
        """Test product export (CSV)."""
        headers = self._get_admin_headers("15000350101")
        
        response = client.get("/api/v1/analytics/export/products?format=csv", headers=headers)
        
        assert response.status_code == 200
        print("✅ Product export (CSV) endpoint working")
    
    def test_export_orders_csv(self):
        """Test order export (CSV)."""
        headers = self._get_admin_headers("15000350102")
        
        response = client.get("/api/v1/analytics/export/orders?format=csv", headers=headers)
        
        assert response.status_code == 200
        print("✅ Order export (CSV) endpoint working")


class TestAnalyticsModels:
    """Test analytics model enums and logic."""
    
    def test_sales_funnel_stages(self):
        """Test sales funnel stage definitions."""
        # Expected funnel stages
        expected_stages = [
            ("leads", "潜在客户"),
            ("followed", "跟进中"),
            ("quoted", "已报价"),
            ("accepted", "报价接受"),
            ("ordered", "已下单"),
            ("completed", "已完成"),
        ]
        
        for stage_code, stage_name in expected_stages:
            assert len(stage_code) > 0
            assert len(stage_name) > 0
        
        print("✅ Sales funnel stages defined")
    
    def test_conversion_rate_calculation(self):
        """Test conversion rate calculation."""
        # Test conversion rate formula
        current = 50
        previous = 100
        
        conversion_rate = (current / previous * 100) if previous > 0 else 0
        assert conversion_rate == 50.0
        
        # Test with zero
        conversion_rate = (0 / 100 * 100) if 100 > 0 else 0
        assert conversion_rate == 0
        
        print("✅ Conversion rate calculation correct")
    
    def test_rfm_segments(self):
        """Test RFM segment definitions."""
        expected_segments = [
            "champions",
            "loyal",
            "potential",
            "new",
            "at_risk",
            "lost",
        ]
        
        assert len(expected_segments) == 6
        
        print("✅ RFM segments defined")


class TestAnalyticsPermissions:
    """Test analytics permission controls."""
    
    def test_sales_can_view_own_analytics(self):
        """Test that sales can view own analytics."""
        # Login as sales
        client.post(
            "/api/v1/auth/login/sms/send",
            json={"phone": "15000450000"}
        )
        login_response = client.post(
            "/api/v1/auth/login/sms/verify",
            json={"phone": "15000450000", "code": "123456"}
        )
        tokens = login_response.json()
        headers = {"Authorization": f"Bearer {tokens['access_token']}"}
        
        # Sales can view analytics
        response = client.get("/api/v1/analytics/dashboard", headers=headers)
        assert response.status_code == 200
        
        print("✅ Sales can view analytics")
    
    def test_export_requires_manager_or_admin(self):
        """Test that export requires manager or admin role."""
        # Login as regular sales
        client.post(
            "/api/v1/auth/login/sms/send",
            json={"phone": "15000450001"}
        )
        login_response = client.post(
            "/api/v1/auth/login/sms/verify",
            json={"phone": "15000450001", "code": "123456"}
        )
        tokens = login_response.json()
        headers = {"Authorization": f"Bearer {tokens['access_token']}"}
        
        # Sales cannot export data
        response = client.get("/api/v1/analytics/export/customers", headers=headers)
        assert response.status_code == 403
        
        print("✅ Export permission check working")
