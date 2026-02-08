"""Quote workflow integration tests.

TRACE: GOAL-QUOT-001, GOAL-SALE-001
SUBPLAN: WS11_INTEGRATION_FINAL
"""
import uuid

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def _login(phone: str) -> dict:
    send = client.post("/api/v1/auth/login/sms/send", json={"phone": phone})
    assert send.status_code == 200
    verify = client.post(
        "/api/v1/auth/login/sms/verify",
        json={"phone": phone, "code": "123456"},
    )
    assert verify.status_code == 200
    token = verify.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def _create_customer(headers: dict, suffix: str) -> str:
    resp = client.post(
        "/api/v1/customers",
        json={
            "name": f"Quote Workflow {suffix}",
            "contact_name": "Alice",
            "phone": "13800000000",
            "email": "alice@example.com",
            "industry": "software",
            "region": "CN",
            "address": "Shanghai",
            "source": "workflow",
        },
        headers=headers,
    )
    assert resp.status_code == 201
    return resp.json()["data"]["id"]


def _create_product(headers: dict, suffix: str) -> str:
    resp = client.post(
        "/api/v1/products",
        json={
            "name": f"Workflow Product {suffix}",
            "code": f"WF-PROD-{suffix}",
            "description": "Workflow product",
            "product_type": "software",
            "pricing_model": "one_time",
            "base_price": 1999.0,
            "currency": "CNY",
            "status": "active",
        },
        headers=headers,
    )
    assert resp.status_code == 201
    return resp.json()["data"]["id"]


def test_quote_template_and_approval_flow():
    headers = _login("13900139000")
    suffix = uuid.uuid4().hex[:6]

    customer_id = _create_customer(headers, suffix)
    product_id = _create_product(headers, suffix)

    template_resp = client.post(
        "/api/v1/quotes/templates",
        json={
            "name": f"Template {suffix}",
            "code": f"TPL-{suffix}",
            "title_template": "Template Quote",
            "default_valid_days": 15,
            "items_template": [
                {
                    "product_id": product_id,
                    "name": "Template Item",
                    "description": "Template item",
                    "quantity": 1,
                    "unit": "set",
                    "unit_price": 1999.0,
                    "discount_percent": 0.0,
                    "item_type": "product",
                }
            ],
        },
        headers=headers,
    )
    assert template_resp.status_code == 201
    template_id = template_resp.json()["data"]["id"]

    list_resp = client.get("/api/v1/quotes/templates/list", headers=headers)
    assert list_resp.status_code == 200

    from_template_resp = client.post(
        f"/api/v1/quotes/templates/{template_id}/create",
        json={"customer_id": customer_id, "overrides": {"title": "From Template"}},
        headers=headers,
    )
    assert from_template_resp.status_code == 200
    template_quote_id = from_template_resp.json()["data"]["id"]

    update_resp = client.put(
        f"/api/v1/quotes/{template_quote_id}",
        json={"title": "Updated Template Quote"},
        headers=headers,
    )
    assert update_resp.status_code == 200

    version_resp = client.post(
        f"/api/v1/quotes/{template_quote_id}/versions",
        headers=headers,
    )
    assert version_resp.status_code == 201

    versions_resp = client.get(
        f"/api/v1/quotes/{template_quote_id}/versions",
        headers=headers,
    )
    assert versions_resp.status_code == 200

    share_resp = client.post(
        f"/api/v1/quotes/{template_quote_id}/share",
        headers=headers,
    )
    assert share_resp.status_code == 200
    token = share_resp.json()["data"]["share_token"]

    shared_resp = client.get(f"/api/v1/quotes/share/{token}")
    assert shared_resp.status_code == 200

    high_quote_resp = client.post(
        "/api/v1/quotes",
        json={
            "customer_id": customer_id,
            "title": "High Value Quote",
            "description": "Requires approval",
            "valid_days": 30,
            "items": [
                {
                    "product_id": product_id,
                    "item_type": "product",
                    "name": "Enterprise Package",
                    "description": "Enterprise license",
                    "quantity": 1,
                    "unit": "set",
                    "unit_price": 60000.0,
                    "discount_percent": 0.0,
                }
            ],
        },
        headers=headers,
    )
    assert high_quote_resp.status_code == 201
    high_quote_id = high_quote_resp.json()["data"]["id"]

    submit_resp = client.post(
        f"/api/v1/quotes/{high_quote_id}/submit",
        headers=headers,
    )
    assert submit_resp.status_code == 200

    approve_resp = client.post(
        f"/api/v1/quotes/{high_quote_id}/approve",
        json={"comments": "Approved"},
        headers=headers,
    )
    assert approve_resp.status_code == 200

    send_resp = client.post(
        f"/api/v1/quotes/{high_quote_id}/send",
        headers=headers,
    )
    assert send_resp.status_code == 200

    accept_resp = client.post(
        f"/api/v1/quotes/{high_quote_id}/accept",
        json={"notes": "Accepted"},
        headers=headers,
    )
    assert accept_resp.status_code == 200

    convert_resp = client.post(
        f"/api/v1/quotes/{high_quote_id}/convert",
        headers=headers,
    )
    assert convert_resp.status_code == 200

    detail_resp = client.get(
        f"/api/v1/quotes/{high_quote_id}",
        headers=headers,
    )
    assert detail_resp.status_code == 200
