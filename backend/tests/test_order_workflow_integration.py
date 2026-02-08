"""Order workflow integration tests.

TRACE: GOAL-SALE-001, GOAL-FIN-001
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
            "name": f"Order Workflow {suffix}",
            "contact_name": "Bob",
            "phone": "13900000000",
            "email": "bob@example.com",
            "industry": "services",
            "region": "CN",
            "address": "Beijing",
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
            "name": f"Order Product {suffix}",
            "code": f"ORD-PROD-{suffix}",
            "description": "Order product",
            "product_type": "service",
            "pricing_model": "one_time",
            "base_price": 5000.0,
            "currency": "CNY",
            "status": "active",
        },
        headers=headers,
    )
    assert resp.status_code == 201
    return resp.json()["data"]["id"]


def _create_order(headers: dict, customer_id: str, product_id: str, suffix: str) -> str:
    resp = client.post(
        "/api/v1/orders",
        json={
            "customer_id": customer_id,
            "title": f"Order {suffix}",
            "description": "Workflow order",
            "items": [
                {
                    "product_id": product_id,
                    "name": "Order Item",
                    "description": "Service package",
                    "quantity": 1,
                    "unit": "set",
                    "unit_price": 5000.0,
                    "discount_percent": 0.0,
                }
            ],
        },
        headers=headers,
    )
    assert resp.status_code == 201
    return resp.json()["data"]["id"]


def test_order_full_lifecycle():
    headers = _login("13900139000")
    suffix = uuid.uuid4().hex[:6]

    customer_id = _create_customer(headers, suffix)
    product_id = _create_product(headers, suffix)
    order_id = _create_order(headers, customer_id, product_id, suffix)

    update_resp = client.put(
        f"/api/v1/orders/{order_id}",
        json={"title": "Order Updated"},
        headers=headers,
    )
    assert update_resp.status_code == 200

    confirm_resp = client.post(
        f"/api/v1/orders/{order_id}/confirm",
        headers=headers,
    )
    assert confirm_resp.status_code == 200

    approve_resp = client.post(
        f"/api/v1/orders/{order_id}/approve",
        headers=headers,
    )
    assert approve_resp.status_code == 200

    process_resp = client.post(
        f"/api/v1/orders/{order_id}/process",
        headers=headers,
    )
    assert process_resp.status_code == 200

    ship_resp = client.post(
        f"/api/v1/orders/{order_id}/ship",
        json={"tracking_number": "TRACK-123"},
        headers=headers,
    )
    assert ship_resp.status_code == 200

    deliver_resp = client.post(
        f"/api/v1/orders/{order_id}/deliver",
        headers=headers,
    )
    assert deliver_resp.status_code == 200

    complete_resp = client.post(
        f"/api/v1/orders/{order_id}/complete",
        headers=headers,
    )
    assert complete_resp.status_code == 200

    payment_resp = client.post(
        f"/api/v1/orders/{order_id}/payments",
        json={
            "amount": 2500.0,
            "method": "bank_transfer",
            "is_deposit": True,
        },
        headers=headers,
    )
    assert payment_resp.status_code == 200
    payment_id = payment_resp.json()["data"]["id"]

    record_resp = client.post(
        f"/api/v1/orders/payments/{payment_id}/record",
        json={"transaction_id": f"TX-{suffix}"},
        headers=headers,
    )
    assert record_resp.status_code == 200


def test_order_cancel_and_delete():
    headers = _login("13900139000")
    suffix = uuid.uuid4().hex[:6]

    customer_id = _create_customer(headers, suffix)
    product_id = _create_product(headers, suffix)

    cancel_order_id = _create_order(headers, customer_id, product_id, f"cancel-{suffix}")
    cancel_resp = client.post(
        f"/api/v1/orders/{cancel_order_id}/cancel",
        json={"reason": "Customer changed mind"},
        headers=headers,
    )
    assert cancel_resp.status_code == 200

    delete_order_id = _create_order(headers, customer_id, product_id, f"delete-{suffix}")
    delete_resp = client.delete(
        f"/api/v1/orders/{delete_order_id}",
        headers=headers,
    )
    assert delete_resp.status_code == 200
