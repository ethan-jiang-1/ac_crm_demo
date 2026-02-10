"""Extended risk service tests.

GOAL/TRACE: GOAL-RISK-001 | VS-RISK-001
ac_ref: AC-RISK-001, AC-RISK-002
"""
import uuid
from datetime import datetime, timedelta

import pytest

from app.core.time import utcnow
from app.models.customer.models import Customer, FollowUpRecord
from app.models.order.models import Order, OrderStatus, PaymentStatus
from app.models.risk.models import CustomerHealthScore, HealthLevel, AlertLevel, AlertStatus
from app.services.risk.health_score_service import HealthScoreService
from app.services.risk.alert_service import AlertService
from sqlalchemy import select


def _new_id() -> str:
    return str(uuid.uuid4())


async def _create_customer(db_session, name: str, tier: str = "A") -> Customer:
    customer = Customer(
        id=_new_id(),
        name=name,
        tier=tier,
        owner_id="sales-001",
        team_id="team-001",
    )
    db_session.add(customer)
    await db_session.commit()
    return customer


async def _create_order(
    db_session,
    customer: Customer,
    order_number: str,
    payment_status: str,
    total_amount: float,
    created_at: datetime | None = None,
) -> Order:
    order = Order(
        id=_new_id(),
        order_number=order_number,
        customer_id=customer.id,
        customer_name=customer.name,
        status=OrderStatus.CONFIRMED.value,
        payment_status=payment_status,
        total_amount=total_amount,
        paid_amount=0,
        remaining_amount=total_amount,
        created_at=created_at or utcnow(),
    )
    db_session.add(order)
    await db_session.commit()
    return order


@pytest.mark.asyncio
async def test_health_score_calculation_and_update(db_session):
    customer = await _create_customer(db_session, "Risky Cust", tier="B")

    await _create_order(
        db_session,
        customer,
        "ORD-R-1",
        PaymentStatus.OVERDUE.value,
        total_amount=500,
    )
    await _create_order(
        db_session,
        customer,
        "ORD-R-2",
        PaymentStatus.OVERDUE.value,
        total_amount=700,
    )
    await _create_order(
        db_session,
        customer,
        "ORD-R-3",
        PaymentStatus.OVERDUE.value,
        total_amount=900,
    )

    service = HealthScoreService(db_session)
    score = await service.calculate_health_score(customer.id)
    assert score.overall_score == 55
    assert score.health_level == HealthLevel.RISK.value
    assert len(score.risk_factors) >= 1
    assert len(score.positive_factors) == 0

    # Improve payment status and interaction
    result = await db_session.execute(
        select(Order).where(Order.customer_id == customer.id)
    )
    orders = result.scalars().all()
    for order in orders:
        order.payment_status = PaymentStatus.PAID.value
    await db_session.commit()

    follow_up = FollowUpRecord(
        id=_new_id(),
        customer_id=customer.id,
        follow_up_type="phone",
        content="Recent check-in",
        sales_id="sales-001",
        created_at=utcnow() - timedelta(days=2),
    )
    db_session.add(follow_up)
    await db_session.commit()

    updated = await service.calculate_health_score(customer.id)
    assert updated.previous_score == 55
    assert updated.score_change > 0
    assert updated.health_level == HealthLevel.HEALTHY.value
    assert len(updated.positive_factors) >= 1


@pytest.mark.asyncio
async def test_health_score_summary_and_at_risk(db_session):
    customer_a = await _create_customer(db_session, "Cust A", tier="A")
    customer_b = await _create_customer(db_session, "Cust B", tier="S")

    score_a = CustomerHealthScore(
        id=_new_id(),
        customer_id=customer_a.id,
        overall_score=35,
        health_level=HealthLevel.HIGH_RISK.value,
    )
    score_b = CustomerHealthScore(
        id=_new_id(),
        customer_id=customer_b.id,
        overall_score=90,
        health_level=HealthLevel.HEALTHY.value,
    )
    db_session.add_all([score_a, score_b])
    await db_session.commit()

    service = HealthScoreService(db_session)
    summary = await service.get_health_score_summary()
    assert summary["distribution"][HealthLevel.HIGH_RISK.value] == 1
    assert summary["distribution"][HealthLevel.HEALTHY.value] == 1

    at_risk = await service.get_at_risk_customers()
    assert any(item.customer_id == customer_a.id for item in at_risk)


@pytest.mark.asyncio
async def test_alert_detection_and_resolution(db_session):
    customer = await _create_customer(db_session, "Alert Cust", tier="A")
    overdue_order = Order(
        id=_new_id(),
        order_number="ORD-A-1",
        customer_id=customer.id,
        customer_name=customer.name,
        status=OrderStatus.CONFIRMED.value,
        payment_status=PaymentStatus.OVERDUE.value,
        total_amount=1200,
        paid_amount=0,
        remaining_amount=1200,
    )
    db_session.add(overdue_order)
    await db_session.commit()

    service = AlertService(db_session)
    overdue_alerts = await service.detect_overdue_alerts()
    assert len(overdue_alerts) == 1
    assert overdue_alerts[0].alert_level == AlertLevel.MEDIUM.value

    # Duplicate detection should create none
    second_pass = await service.detect_overdue_alerts()
    assert len(second_pass) == 0

    inactivity_alerts = await service.detect_inactivity_alerts()
    assert len(inactivity_alerts) == 1

    acknowledged = await service.acknowledge_alert(overdue_alerts[0].id, user_id="agent-1")
    assert acknowledged.status == AlertStatus.ACKNOWLEDGED.value

    resolved = await service.resolve_alert(overdue_alerts[0].id, resolution_notes="Handled")
    assert resolved.status == AlertStatus.RESOLVED.value
    assert "Handled" in resolved.description

    detection_summary = await service.run_risk_detection()
    assert detection_summary["total_created"] >= 0


@pytest.mark.asyncio
async def test_alert_dashboard_and_filters(db_session):
    customer = await _create_customer(db_session, "Dash Cust", tier="A")
    service = AlertService(db_session)

    alert_high = await service.create_alert(
        customer_id=customer.id,
        alert_type="payment_overdue",
        alert_level=AlertLevel.HIGH.value,
        signal_type="overdue_payment",
        title="High risk",
        description="Overdue payment",
    )
    alert_low = await service.create_alert(
        customer_id=customer.id,
        alert_type="inactivity",
        alert_level=AlertLevel.LOW.value,
        signal_type="no_interaction",
        title="Low risk",
        description="Inactive",
    )

    filtered = await service.get_alerts(level=AlertLevel.HIGH.value)
    assert any(item.id == alert_high.id for item in filtered)

    dashboard = await service.get_alert_dashboard()
    assert dashboard["by_status"][AlertStatus.ACTIVE.value] >= 2
    assert dashboard["by_level"][AlertLevel.HIGH.value] >= 1

    fetched = await service.get_alert(alert_low.id)
    assert fetched is not None
