"""Opportunity API tests.

GOAL/TRACE: GOAL-SALE-001 | VS-SALE-001 | US-SALE-001,US-SALE-002,US-SALE-003 | SC-SALE-001
ac_ref: AC-SALE-001, AC-SALE-002, AC-SALE-003, AC-SALE-004, AC-SALE-005
"""
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def _get_sales_headers(phone: str) -> dict:
    """Get auth headers for a sales user."""
    client.post("/api/v1/auth/login/sms/send", json={"phone": phone})
    response = client.post(
        "/api/v1/auth/login/sms/verify",
        json={"phone": phone, "code": "123456"}
    )
    tokens = response.json()
    return {"Authorization": f"Bearer {tokens['access_token']}"}


def _create_customer(headers: dict, name: str) -> str:
    """Create a customer via API and return ID."""
    response = client.post(
        "/api/v1/customers",
        json={"name": name},
        headers=headers
    )
    assert response.status_code == 201
    return response.json()["data"]["id"]


def _create_opportunity(headers: dict, customer_id: str, title: str) -> str:
    """Create an opportunity and return ID."""
    response = client.post(
        "/api/v1/opportunities",
        json={"customer_id": customer_id, "title": title},
        headers=headers
    )
    assert response.status_code == 201
    return response.json()["data"]["id"]


def test_opportunity_stage_advance_requires_requirements():
    """AC-SALE-001: stage advance requires requirements at needs stage."""
    headers = _get_sales_headers("13900000010")
    customer_id = _create_customer(headers, "API客户A")
    opportunity_id = _create_opportunity(headers, customer_id, "API商机A")

    response = client.post(
        f"/api/v1/opportunities/{opportunity_id}/advance",
        headers=headers
    )
    assert response.status_code == 200

    response = client.post(
        f"/api/v1/opportunities/{opportunity_id}/advance",
        headers=headers
    )
    assert response.status_code == 400
    assert "需求描述" in response.json().get("detail", "")

    response = client.put(
        f"/api/v1/opportunities/{opportunity_id}",
        json={"requirements": "已补需求描述"},
        headers=headers
    )
    assert response.status_code == 200

    response = client.post(
        f"/api/v1/opportunities/{opportunity_id}/advance",
        headers=headers
    )
    assert response.status_code == 200


def test_opportunity_lost_and_funnel_endpoints():
    """AC-SALE-002..005: lost, funnel overview, prediction, reminders."""
    headers = _get_sales_headers("13900000011")
    customer_id = _create_customer(headers, "API客户B")
    opportunity_id = _create_opportunity(headers, customer_id, "API商机B")

    response = client.post(
        f"/api/v1/opportunities/{opportunity_id}/lost",
        json={"lost_reason": "price"},
        headers=headers
    )
    assert response.status_code == 200
    assert response.json()["data"]["status"] == "lost"

    overview = client.get("/api/v1/funnel/overview", headers=headers)
    assert overview.status_code == 200
    assert "funnel" in overview.json()["data"]

    predictions = client.get("/api/v1/funnel/predictions", headers=headers)
    assert predictions.status_code == 200
    assert "predicted_month" in predictions.json()["data"]

    reminders = client.get("/api/v1/funnel/reminders", headers=headers)
    assert reminders.status_code == 200
    assert "reminders" in reminders.json()["data"]
