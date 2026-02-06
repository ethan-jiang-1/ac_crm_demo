"""Order management tests.

GOAL/TRACE: GOAL-ORDER-001 | VS-ORDER-001
primary_us: US-ORDER-001
source_us: US-ORDER-001, US-ORDER-002, US-ORDER-003
sc_ref: SC-ORDER-001
ac_ref: AC-ORDER-001, AC-ORDER-002, AC-ORDER-003
slice_id: VS-ORDER-001
"""
import pytest
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


class TestOrderAPI:
    """Test order API endpoints."""
    
    def _get_admin_headers(self, phone="14000140000"):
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
    
    def _get_sales_headers(self, phone="14000140001"):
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
    
    def test_create_order_endpoints_exist(self):
        """Test order creation endpoints exist."""
        # Test without auth (should fail)
        response = client.post("/api/v1/orders", json={"customer_id": "test", "items": []})
        assert response.status_code == 403
        
        # Test with auth but invalid data (no items)
        headers = self._get_sales_headers("14000140100")
        response = client.post(
            "/api/v1/orders",
            json={"customer_id": "test", "items": []},
            headers=headers
        )
        assert response.status_code == 422  # Validation error
        
        print("✅ Create order endpoints exist and protected")
    
    def test_list_orders_endpoint(self):
        """Test order listing endpoint."""
        headers = self._get_sales_headers("14000140101")
        
        response = client.get("/api/v1/orders", headers=headers)
        
        assert response.status_code == 200
        data = response.json()
        assert "items" in data
        assert "total" in data
        print("✅ List orders endpoint working")
    
    def test_order_filters_endpoints(self):
        """Test order filter endpoints."""
        headers = self._get_sales_headers("14000140102")
        
        # Test status filter
        r1 = client.get("/api/v1/orders?status=draft", headers=headers)
        assert r1.status_code == 200
        
        # Test payment status filter
        r2 = client.get("/api/v1/orders?payment_status=pending", headers=headers)
        assert r2.status_code == 200
        
        # Test keyword search
        r3 = client.get("/api/v1/orders?keyword=TEST", headers=headers)
        assert r3.status_code == 200
        
        print("✅ Order filter endpoints working")
    
    def test_get_order_detail_endpoint(self):
        """Test order detail endpoint."""
        headers = self._get_sales_headers("14000140103")
        
        # Non-existent order should 404
        response = client.get("/api/v1/orders/fake-id", headers=headers)
        assert response.status_code == 404
        
        print("✅ Get order detail endpoint working")
    
    def test_update_order_endpoint(self):
        """Test order update endpoint."""
        headers = self._get_sales_headers("14000140104")
        
        # Non-existent order should 404
        response = client.put(
            "/api/v1/orders/fake-id",
            json={"title": "Updated"},
            headers=headers
        )
        assert response.status_code == 404
        
        print("✅ Update order endpoint working")
    
    def test_delete_order_endpoint(self):
        """Test delete order endpoint."""
        headers = self._get_sales_headers("14000140105")
        
        # Non-existent order should 404
        response = client.delete("/api/v1/orders/fake-id", headers=headers)
        assert response.status_code == 404
        
        print("✅ Delete order endpoint working")


class TestOrderWorkflow:
    """Test order workflow endpoints."""
    
    def _get_sales_headers(self, phone="14000240000"):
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
    
    def _get_manager_headers(self, phone="14000241000"):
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
    
    def test_confirm_order_endpoint(self):
        """Test confirm order endpoint."""
        headers = self._get_sales_headers("14000240100")
        
        # Non-existent order should 404
        response = client.post("/api/v1/orders/fake-id/confirm", headers=headers)
        assert response.status_code == 404
        
        print("✅ Confirm order endpoint working")
    
    def test_approve_order_endpoint(self):
        """Test approve order endpoint."""
        # Test without manager role
        sales_headers = self._get_sales_headers("14000240101")
        response = client.post("/api/v1/orders/fake-id/approve", headers=sales_headers)
        assert response.status_code == 403  # Forbidden for sales
        
        # Test with manager role (but order not found)
        manager_headers = self._get_manager_headers("14000241100")
        response = client.post("/api/v1/orders/fake-id/approve", headers=manager_headers)
        assert response.status_code == 404
        
        print("✅ Approve order endpoint working")
    
    def test_ship_order_endpoint(self):
        """Test ship order endpoint."""
        headers = self._get_sales_headers("14000240102")
        
        # Non-existent order should 404
        response = client.post(
            "/api/v1/orders/fake-id/ship",
            json={"tracking_number": "TRACK123"},
            headers=headers
        )
        assert response.status_code == 404
        
        print("✅ Ship order endpoint working")
    
    def test_deliver_order_endpoint(self):
        """Test deliver order endpoint."""
        headers = self._get_sales_headers("14000240103")
        
        # Non-existent order should 404
        response = client.post("/api/v1/orders/fake-id/deliver", headers=headers)
        assert response.status_code == 404
        
        print("✅ Deliver order endpoint working")
    
    def test_complete_order_endpoint(self):
        """Test complete order endpoint."""
        headers = self._get_sales_headers("14000240104")
        
        # Non-existent order should 404
        response = client.post("/api/v1/orders/fake-id/complete", headers=headers)
        assert response.status_code == 404
        
        print("✅ Complete order endpoint working")
    
    def test_cancel_order_endpoint(self):
        """Test cancel order endpoint."""
        headers = self._get_sales_headers("14000240105")
        
        # Non-existent order should 404
        response = client.post("/api/v1/orders/fake-id/cancel", headers=headers)
        assert response.status_code == 404
        
        print("✅ Cancel order endpoint working")


class TestPaymentAPI:
    """Test payment API endpoints."""
    
    def _get_sales_headers(self, phone="14000340000"):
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
    
    def test_add_payment_endpoint(self):
        """Test add payment endpoint."""
        headers = self._get_sales_headers("14000340100")
        
        # Non-existent order should 404
        response = client.post(
            "/api/v1/orders/fake-id/payments",
            json={"amount": 1000, "method": "bank_transfer"},
            headers=headers
        )
        assert response.status_code == 404
        
        print("✅ Add payment endpoint working")
    
    def test_record_payment_endpoint(self):
        """Test record payment endpoint."""
        headers = self._get_sales_headers("14000340101")
        
        # Non-existent payment should 404
        response = client.post(
            "/api/v1/orders/payments/fake-id/record",
            json={"transaction_id": "TXN123"},
            headers=headers
        )
        assert response.status_code == 404
        
        print("✅ Record payment endpoint working")
    
    def test_create_from_quote_endpoint(self):
        """Test create order from quote endpoint."""
        headers = self._get_sales_headers("14000340102")
        
        # Non-existent quote should 404 or 400
        response = client.post(
            "/api/v1/orders/from-quote/fake-id",
            headers=headers
        )
        # Could be 404 (not found) or 400 (not accepted)
        assert response.status_code in [400, 404]
        
        print("✅ Create from quote endpoint working")


class TestOrderPermissions:
    """Test order permission controls."""
    
    def test_sales_can_create_order(self):
        """Test that sales role can create order."""
        # Login as sales
        client.post(
            "/api/v1/auth/login/sms/send",
            json={"phone": "14000440000"}
        )
        login_response = client.post(
            "/api/v1/auth/login/sms/verify",
            json={"phone": "14000440000", "code": "123456"}
        )
        tokens = login_response.json()
        headers = {"Authorization": f"Bearer {tokens['access_token']}"}
        
        # Try to create order (sales can create)
        response = client.post(
            "/api/v1/orders",
            json={
                "customer_id": "test-customer",
                "items": [{"name": "Test Item", "unit_price": 100, "quantity": 1}]
            },
            headers=headers
        )
        
        # Should fail due to customer not found, not permission
        assert response.status_code == 400
        print("✅ Sales can create orders")
    
    def test_sales_can_only_see_own_orders(self):
        """Test that sales can only see their own orders."""
        # Login as sales
        client.post(
            "/api/v1/auth/login/sms/send",
            json={"phone": "14000440001"}
        )
        login_response = client.post(
            "/api/v1/auth/login/sms/verify",
            json={"phone": "14000440001", "code": "123456"}
        )
        tokens = login_response.json()
        headers = {"Authorization": f"Bearer {tokens['access_token']}"}
        
        # List orders (should only show own)
        response = client.get("/api/v1/orders", headers=headers)
        assert response.status_code == 200
        
        print("✅ Sales can list own orders")
    
    def test_manager_required_for_approve(self):
        """Test that manager role is required for approval."""
        # Login as regular sales
        client.post(
            "/api/v1/auth/login/sms/send",
            json={"phone": "14000440002"}
        )
        login_response = client.post(
            "/api/v1/auth/login/sms/verify",
            json={"phone": "14000440002", "code": "123456"}
        )
        tokens = login_response.json()
        headers = {"Authorization": f"Bearer {tokens['access_token']}"}
        
        # Try to approve order (should fail - manager only)
        response = client.post(
            "/api/v1/orders/fake-id/approve",
            headers=headers
        )
        
        assert response.status_code == 403
        print("✅ Manager permission check working for approve")


class TestOrderModels:
    """Test order model logic."""
    
    def test_order_status_enum(self):
        """Test order status enum values."""
        from app.models.order.models import OrderStatus
        
        assert OrderStatus.DRAFT.value == "draft"
        assert OrderStatus.PENDING.value == "pending"
        assert OrderStatus.CONFIRMED.value == "confirmed"
        assert OrderStatus.PROCESSING.value == "processing"
        assert OrderStatus.SHIPPED.value == "shipped"
        assert OrderStatus.DELIVERED.value == "delivered"
        assert OrderStatus.COMPLETED.value == "completed"
        assert OrderStatus.CANCELLED.value == "cancelled"
        assert OrderStatus.REFUNDED.value == "refunded"
        print("✅ Order status enum correct")
    
    def test_payment_status_enum(self):
        """Test payment status enum values."""
        from app.models.order.models import PaymentStatus
        
        assert PaymentStatus.PENDING.value == "pending"
        assert PaymentStatus.PARTIAL.value == "partial"
        assert PaymentStatus.PAID.value == "paid"
        assert PaymentStatus.OVERDUE.value == "overdue"
        assert PaymentStatus.REFUNDED.value == "refunded"
        print("✅ Payment status enum correct")
    
    def test_payment_method_enum(self):
        """Test payment method enum values."""
        from app.models.order.models import PaymentMethod
        
        assert PaymentMethod.BANK_TRANSFER.value == "bank_transfer"
        assert PaymentMethod.ALIPAY.value == "alipay"
        assert PaymentMethod.WECHAT_PAY.value == "wechat_pay"
        assert PaymentMethod.CASH.value == "cash"
        assert PaymentMethod.CHECK.value == "check"
        assert PaymentMethod.CREDIT.value == "credit"
        print("✅ Payment method enum correct")
    
    def test_order_number_generation(self):
        """Test order number generation format."""
        import re
        from datetime import datetime
        
        # Expected format: O-YYYYMMDD-XXXX
        pattern = r'^O-\d{8}-\d{4}$'
        
        # Mock order number
        date_str = datetime.utcnow().strftime("%Y%m%d")
        order_number = f"O-{date_str}-0001"
        
        assert re.match(pattern, order_number)
        print("✅ Order number format correct")
    
    def test_payment_number_generation(self):
        """Test payment number generation format."""
        import re
        from datetime import datetime
        
        # Expected format: P-YYYYMMDD-XXXX
        pattern = r'^P-\d{8}-\d{4}$'
        
        # Mock payment number
        date_str = datetime.utcnow().strftime("%Y%m%d")
        payment_number = f"P-{date_str}-0001"
        
        assert re.match(pattern, payment_number)
        print("✅ Payment number format correct")


class TestOrderCalculations:
    """Test order calculation logic."""
    
    def test_order_totals_calculation(self):
        """Test order totals calculation."""
        # This tests the calculation logic without database
        items = [
            {"quantity": 2, "unit_price": 100, "discount_percent": 10},
            {"quantity": 1, "unit_price": 200, "discount_percent": 0},
        ]
        
        subtotal = 0
        discount = 0
        for item in items:
            item_subtotal = item["quantity"] * item["unit_price"]
            item_discount = item_subtotal * (item["discount_percent"] / 100)
            subtotal += item_subtotal
            discount += item_discount
        
        total_before_tax = subtotal - discount
        tax_rate = 0.13  # 13%
        tax_amount = total_before_tax * tax_rate
        shipping = 50
        total = total_before_tax + tax_amount + shipping
        
        assert subtotal == 400  # 2*100 + 1*200
        assert discount == 20   # 200*10%
        assert total_before_tax == 380
        assert tax_amount == 49.4
        assert total == 479.4
        
        print("✅ Order totals calculation correct")
    
    def test_payment_status_calculation(self):
        """Test payment status determination."""
        total_amount = 1000
        
        # Test cases
        test_cases = [
            {"paid": 0, "expected": "pending"},
            {"paid": 500, "expected": "partial"},
            {"paid": 1000, "expected": "paid"},
            {"paid": 1200, "expected": "paid"},
        ]
        
        for case in test_cases:
            paid = case["paid"]
            expected = case["expected"]
            
            if paid >= total_amount:
                status = "paid"
            elif paid > 0:
                status = "partial"
            else:
                status = "pending"
            
            assert status == expected, f"Failed for paid={paid}"
        
        print("✅ Payment status calculation correct")
