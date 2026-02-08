"""E2E CRM workflow test.

TRACE: ALL_GOALS GOAL-AUTH-001 GOAL-CUST-001 GOAL-PROD-001 GOAL-QUOT-001 GOAL-SALE-001 GOAL-RISK-001 GOAL-FIN-001 GOAL-REPT-001 GOAL-MOBILE-001
SUBPLAN: WS11_INTEGRATION_FINAL
"""
import pytest


def _login(client, phone: str) -> dict:
    """Login helper returning auth headers."""
    send = client.post("/api/v1/auth/login/sms/send", json={"phone": phone})
    assert send.status_code == 200
    verify = client.post(
        "/api/v1/auth/login/sms/verify",
        json={"phone": phone, "code": "123456"},
    )
    assert verify.status_code == 200
    token = verify.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


@pytest.mark.e2e
def test_full_crm_flow(client):
    """Run a full CRM flow from login to reporting."""
    admin_headers = _login(client, "13900139000")

    customer_payload = {
        "name": "Acme E2E Co",
        "contact_name": "Alice",
        "phone": "13800000000",
        "email": "alice@example.com",
        "industry": "software",
        "region": "CN",
        "address": "Shanghai",
        "source": "e2e",
    }
    customer_resp = client.post(
        "/api/v1/customers",
        json=customer_payload,
        headers=admin_headers,
    )
    assert customer_resp.status_code == 201
    customer_id = customer_resp.json()["data"]["id"]

    product_payload = {
        "name": "CRM Suite",
        "code": "CRM-E2E-001",
        "description": "E2E test product",
        "product_type": "software",
        "pricing_model": "one_time",
        "base_price": 1999.0,
        "currency": "CNY",
        "status": "active",
    }
    product_resp = client.post(
        "/api/v1/products",
        json=product_payload,
        headers=admin_headers,
    )
    assert product_resp.status_code == 201
    product_id = product_resp.json()["data"]["id"]

    quote_payload = {
        "customer_id": customer_id,
        "title": "CRM Suite Quote",
        "description": "E2E quote",
        "valid_days": 30,
        "items": [
            {
                "product_id": product_id,
                "item_type": "product",
                "name": "CRM Suite",
                "description": "Annual license",
                "quantity": 1,
                "unit": "set",
                "unit_price": 1999.0,
                "discount_percent": 0.0,
            }
        ],
    }
    quote_resp = client.post(
        "/api/v1/quotes",
        json=quote_payload,
        headers=admin_headers,
    )
    assert quote_resp.status_code == 201
    quote_id = quote_resp.json()["data"]["id"]

    send_resp = client.post(
        f"/api/v1/quotes/{quote_id}/send",
        headers=admin_headers,
    )
    assert send_resp.status_code == 200

    accept_resp = client.post(
        f"/api/v1/quotes/{quote_id}/accept",
        json={"notes": "E2E accept"},
        headers=admin_headers,
    )
    assert accept_resp.status_code == 200

    order_resp = client.post(
        f"/api/v1/orders/from-quote/{quote_id}",
        headers=admin_headers,
    )
    assert order_resp.status_code == 200
    order_id = order_resp.json()["data"]["id"]

    opportunity_payload = {
        "customer_id": customer_id,
        "title": "CRM Suite Opportunity",
        "requirements": "Need CRM rollout",
        "expected_amount": 1999.0,
        "probability": 60.0,
    }
    opportunity_resp = client.post(
        "/api/v1/opportunities",
        json=opportunity_payload,
        headers=admin_headers,
    )
    assert opportunity_resp.status_code == 201
    opportunity_id = opportunity_resp.json()["data"]["id"]

    last_response = None
    for _ in range(5):
        last_response = client.post(
            f"/api/v1/opportunities/{opportunity_id}/advance",
            headers=admin_headers,
        )
        assert last_response.status_code == 200

    opportunity_data = last_response.json()["data"]
    assert opportunity_data["status"] == "won"

    finance_aging = client.get(
        "/api/v1/finance/receivables/aging",
        headers=admin_headers,
    )
    assert finance_aging.status_code == 200

    finance_by_customer = client.get(
        "/api/v1/finance/receivables/by-customer",
        headers=admin_headers,
    )
    assert finance_by_customer.status_code == 200

    dashboard_resp = client.get(
        "/api/v1/analytics/dashboard",
        headers=admin_headers,
    )
    assert dashboard_resp.status_code == 200

    leaderboard_resp = client.get(
        "/api/v1/analytics/sales/leaderboard",
        headers=admin_headers,
    )
    assert leaderboard_resp.status_code == 200

    ability_resp = client.get(
        "/api/v1/analytics/sales/ability",
        headers=admin_headers,
    )
    assert ability_resp.status_code == 200

    order_detail = client.get(
        f"/api/v1/orders/{order_id}",
        headers=admin_headers,
    )
    assert order_detail.status_code == 200
