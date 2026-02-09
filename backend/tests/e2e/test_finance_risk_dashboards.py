"""E2E tests for finance + risk dashboards.

TRACE: GOAL-FIN-001, GOAL-RISK-001
SUBPLAN: WS05_TEST_ASSET_PHASE_C
"""
import uuid

import pytest


def _login(client, phone: str) -> dict:
    send = client.post("/api/v1/auth/login/sms/send", json={"phone": phone})
    assert send.status_code == 200
    verify = client.post(
        "/api/v1/auth/login/sms/verify",
        json={"phone": phone, "code": "123456"},
    )
    assert verify.status_code == 200
    token = verify.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def _create_customer(client, headers: dict, suffix: str) -> str:
    payload = {
        "name": f"E2E Finance {suffix}",
        "contact_name": "E2E Contact",
        "phone": "13800000001",
        "email": f"finance_{suffix}@example.com",
        "industry": "services",
        "region": "CN",
        "address": "Shanghai",
        "source": "e2e",
    }
    resp = client.post("/api/v1/customers", json=payload, headers=headers)
    assert resp.status_code == 201, resp.text
    return resp.json()["data"]["id"]


def _create_order(client, headers: dict, customer_id: str, suffix: str) -> dict:
    payload = {
        "customer_id": customer_id,
        "title": f"E2E Order {suffix}",
        "description": "E2E finance order",
        "items": [
            {
                "name": "E2E Service",
                "description": "Service package",
                "quantity": 1,
                "unit": "set",
                "unit_price": 1200.0,
                "discount_percent": 0.0,
            }
        ],
    }
    resp = client.post("/api/v1/orders", json=payload, headers=headers)
    assert resp.status_code == 201, resp.text
    return resp.json()["data"]


@pytest.mark.e2e
def test_finance_collection_dashboard_e2e(client):
    admin_headers = _login(client, "13900139000")
    suffix = uuid.uuid4().hex[:6]

    customer_id = _create_customer(client, admin_headers, suffix)
    order = _create_order(client, admin_headers, customer_id, suffix)

    task_resp = client.post(
        "/api/v1/finance/collection-tasks",
        json={
            "order_id": order["id"],
            "assigned_to": "sales-001",
            "priority": "high",
            "notes": "E2E collection task",
        },
        headers=admin_headers,
    )
    assert task_resp.status_code == 200, task_resp.text

    dashboard_resp = client.get(
        "/api/v1/finance/collection-tasks/dashboard",
        headers=admin_headers,
    )
    assert dashboard_resp.status_code == 200, dashboard_resp.text
    dashboard = dashboard_resp.json()

    assert dashboard["total_tasks"] >= 1
    assert dashboard["total_due"] >= (order.get("remaining_amount") or 0.0)
    assert "by_status" in dashboard


@pytest.mark.e2e
def test_risk_alert_dashboard_e2e(client):
    admin_headers = _login(client, "13900139000")
    suffix = uuid.uuid4().hex[:6]

    customer_id = _create_customer(client, admin_headers, f"risk-{suffix}")
    alert_resp = client.post(
        "/api/v1/risk/alerts",
        json={
            "customer_id": customer_id,
            "alert_type": "payment_overdue",
            "alert_level": "high",
            "signal_type": "overdue_payment",
            "title": "E2E Risk Alert",
            "description": "E2E risk signal detected.",
            "assigned_to": "sales-001",
        },
        headers=admin_headers,
    )
    assert alert_resp.status_code == 200, alert_resp.text

    list_resp = client.get("/api/v1/risk/alerts", headers=admin_headers)
    assert list_resp.status_code == 200, list_resp.text
    assert len(list_resp.json()) >= 1

    dashboard_resp = client.get("/api/v1/risk/alerts/dashboard", headers=admin_headers)
    assert dashboard_resp.status_code == 200, dashboard_resp.text
    dashboard = dashboard_resp.json()

    assert dashboard["by_status"].get("active", 0) >= 1
    assert dashboard["by_level"].get("high", 0) >= 1
