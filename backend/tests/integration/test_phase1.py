"""Phase A integration tests for AUTH/CUST/PROD.

TRACE: GOAL-AUTH-001, GOAL-CUST-001, GOAL-PROD-001
sc_ref: SC-AUTH-001, SC-CUST-001, SC-PROD-001
SUBPLAN: WS10_INTEGRATION_PHASE1
"""
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def _login(client: TestClient, phone: str) -> dict:
    """Login via SMS and return token payload."""
    client.post("/api/v1/auth/login/sms/send", json={"phone": phone})
    response = client.post(
        "/api/v1/auth/login/sms/verify",
        json={"phone": phone, "code": "123456"}
    )
    assert response.status_code == 200, response.text
    return response.json()


def _auth_headers(client: TestClient, phone: str) -> dict:
    """Return Authorization header for phone."""
    tokens = _login(client, phone)
    return {"Authorization": f"Bearer {tokens['access_token']}"}


def test_phase1_auth_customer_product_integration():
    """Integration path: auth -> customer -> product -> opportunity."""
    # TRACE: GOAL-AUTH-001, GOAL-CUST-001, GOAL-PROD-001 | WS10_INTEGRATION_PHASE1
    sales_headers = _auth_headers(client, "13900139001")
    admin_headers = _auth_headers(client, "13900139000")

    product_payload = {
        "name": "Phase1 Product",
        "product_type": "software",
        "pricing_model": "one_time",
        "base_price": 1999.0,
        "status": "active"
    }
    response = client.post(
        "/api/v1/products",
        json=product_payload,
        headers=admin_headers
    )
    assert response.status_code == 201, response.text
    product = response.json()["data"]

    customer_payload = {
        "name": "Phase1 Customer",
        "contact_name": "Integration Tester",
        "phone": "13800138088",
        "industry": "software"
    }
    response = client.post(
        "/api/v1/customers",
        json=customer_payload,
        headers=sales_headers
    )
    assert response.status_code == 201, response.text
    customer = response.json()["data"]

    response = client.get(
        "/api/v1/integration/phase1/health",
        headers=sales_headers
    )
    assert response.status_code == 200, response.text
    health = response.json()
    assert health["status"] == "ok"
    assert health["phase"] == "integration_phase1"

    response = client.get("/api/v1/products", headers=sales_headers)
    assert response.status_code == 200, response.text
    items = response.json()["items"]
    assert any(item["id"] == product["id"] for item in items)

    opportunity_payload = {
        "customer_id": customer["id"],
        "title": f"Need: {product['name']}",
        "expected_amount": 30000.0,
        "probability": 30
    }
    response = client.post(
        "/api/v1/opportunities",
        json=opportunity_payload,
        headers=sales_headers
    )
    assert response.status_code == 201, response.text
    opportunity = response.json()["data"]
    assert opportunity["customer_id"] == customer["id"]
