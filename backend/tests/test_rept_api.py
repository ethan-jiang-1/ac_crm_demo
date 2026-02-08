"""Report analytics API tests.

GOAL/TRACE: GOAL-REPT-001 | VS-REPT-001 | US-REPT-001,US-REPT-002 | SC-REPT-001
"""
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def _get_sales_headers(phone: str = "15000150109") -> dict:
    """Get sales auth headers."""
    client.post("/api/v1/auth/login/sms/send", json={"phone": phone})
    response = client.post(
        "/api/v1/auth/login/sms/verify",
        json={"phone": phone, "code": "123456"}
    )
    tokens = response.json()
    return {"Authorization": f"Bearer {tokens['access_token']}"}


def test_dashboard_contains_executive_kpis():
    """AC-REPT-001/002: dashboard returns KPIs and insights."""
    headers = _get_sales_headers("15000150200")
    response = client.get("/api/v1/analytics/dashboard", headers=headers)
    assert response.status_code == 200
    data = response.json()["data"]
    assert "executive_kpis" in data
    assert "insights" in data


def test_sales_leaderboard_endpoint():
    """AC-REPT-004: leaderboard endpoint returns ranking data."""
    headers = _get_sales_headers("15000150201")
    response = client.get("/api/v1/analytics/sales/leaderboard", headers=headers)
    assert response.status_code == 200
    data = response.json()["data"]
    assert "signed_rank" in data
    assert "collected_rank" in data
    assert "improvement_rank" in data


def test_sales_ability_endpoint():
    """AC-REPT-005: ability endpoint returns radar data."""
    headers = _get_sales_headers("15000150202")
    response = client.get("/api/v1/analytics/sales/ability", headers=headers)
    assert response.status_code == 200
    data = response.json()["data"]
    assert "dimensions" in data
