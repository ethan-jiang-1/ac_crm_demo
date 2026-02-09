"""Extended finance service tests.

GOAL/TRACE: GOAL-FIN-001 | VS-FIN-001
ac_ref: AC-FIN-001, AC-FIN-002, AC-FIN-003, AC-FIN-004
"""
import uuid
from datetime import datetime, timedelta

import pytest

from app.models.customer.models import Customer
from app.models.finance.models import CollectionStatus, CollectionPriority
from app.models.order.models import Order, OrderStatus, PaymentStatus, Payment
from app.services.finance.receivable_service import ReceivableService
from app.services.finance.collection_service import CollectionService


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
    paid_amount: float,
    remaining_amount: float,
    sales_id: str = "sales-001",
    created_at: datetime | None = None,
) -> Order:
    order = Order(
        id=_new_id(),
        order_number=order_number,
        customer_id=customer.id,
        customer_name=customer.name,
        sales_id=sales_id,
        sales_name="Sales Rep",
        status=OrderStatus.CONFIRMED.value,
        payment_status=payment_status,
        total_amount=total_amount,
        paid_amount=paid_amount,
        remaining_amount=remaining_amount,
        created_at=created_at or datetime.utcnow(),
    )
    db_session.add(order)
    await db_session.commit()
    return order


@pytest.mark.asyncio
async def test_receivable_aging_analysis_filters(db_session):
    customer_a = await _create_customer(db_session, "Cust A")
    customer_b = await _create_customer(db_session, "Cust B")

    await _create_order(
        db_session,
        customer_a,
        "ORD-A-1",
        PaymentStatus.OVERDUE.value,
        total_amount=1000,
        paid_amount=0,
        remaining_amount=1000,
    )
    await _create_order(
        db_session,
        customer_a,
        "ORD-A-2",
        PaymentStatus.PENDING.value,
        total_amount=500,
        paid_amount=0,
        remaining_amount=500,
    )
    await _create_order(
        db_session,
        customer_a,
        "ORD-A-3",
        PaymentStatus.PENDING.value,
        total_amount=100,
        paid_amount=100,
        remaining_amount=0,
    )
    await _create_order(
        db_session,
        customer_b,
        "ORD-B-1",
        PaymentStatus.PARTIAL.value,
        total_amount=800,
        paid_amount=200,
        remaining_amount=600,
    )

    service = ReceivableService(db_session)
    data = await service.calculate_aging_analysis()
    assert data["summary"]["total_orders"] == 3
    assert data["aging_buckets"]["current"] == 1100.0
    assert data["aging_buckets"]["days_1_30"] == 1000.0

    filtered = await service.calculate_aging_analysis(customer_id=customer_a.id)
    assert filtered["summary"]["total_orders"] == 2
    assert filtered["aging_buckets"]["current"] == 500.0


@pytest.mark.asyncio
async def test_receivable_grouping_and_plan_vs_actual(db_session):
    customer = await _create_customer(db_session, "Cust C")

    await _create_order(
        db_session,
        customer,
        "ORD-C-1",
        PaymentStatus.PENDING.value,
        total_amount=1200,
        paid_amount=200,
        remaining_amount=1000,
        sales_id="sales-100",
    )
    await _create_order(
        db_session,
        customer,
        "ORD-C-2",
        PaymentStatus.OVERDUE.value,
        total_amount=800,
        paid_amount=0,
        remaining_amount=800,
        sales_id="sales-200",
    )

    service = ReceivableService(db_session)
    by_customer = await service.get_receivable_by_customer()
    assert len(by_customer) == 1
    assert by_customer[0]["total_due"] == 1800.0

    by_sales = await service.get_receivable_by_sales()
    assert len(by_sales) == 2

    start_date = datetime.utcnow() - timedelta(days=10)
    end_date = datetime.utcnow() + timedelta(days=10)

    order_for_payment = await _create_order(
        db_session,
        customer,
        "ORD-C-3",
        PaymentStatus.PARTIAL.value,
        total_amount=1000,
        paid_amount=0,
        remaining_amount=1000,
        sales_id="sales-100",
    )

    planned_payment = Payment(
        id=_new_id(),
        order_id=order_for_payment.id,
        payment_number="PAY-PLAN-1",
        amount=1000,
        status="planned",
        scheduled_date=datetime.utcnow(),
    )
    actual_payment = Payment(
        id=_new_id(),
        order_id=order_for_payment.id,
        payment_number="PAY-ACT-1",
        amount=950,
        status="completed",
        paid_at=datetime.utcnow(),
    )
    db_session.add_all([planned_payment, actual_payment])
    await db_session.commit()

    comparison = await service.get_payment_plan_vs_actual(start_date, end_date)
    assert comparison["planned"]["count"] == 1
    assert comparison["actual"]["count"] == 1
    assert comparison["status"] == "on_track"

    behind = await service.get_payment_plan_vs_actual(
        datetime.utcnow() - timedelta(days=1),
        datetime.utcnow() + timedelta(days=1),
    )
    assert behind["status"] in {"on_track", "at_risk", "behind"}

    forecast = await service.get_monthly_collection_forecast(months=1)
    assert len(forecast) == 1
    assert "forecast" in forecast[0]


@pytest.mark.asyncio
async def test_collection_task_lifecycle_and_dashboard(db_session):
    customer = await _create_customer(db_session, "Cust D")
    order = await _create_order(
        db_session,
        customer,
        "ORD-D-1",
        PaymentStatus.OVERDUE.value,
        total_amount=2000,
        paid_amount=0,
        remaining_amount=2000,
    )

    service = CollectionService(db_session)

    task = await service.create_collection_task(
        order_id=order.id,
        assigned_to="collector-001",
        priority=CollectionPriority.HIGH.value,
        notes="Initial task",
    )
    assert task.priority == CollectionPriority.HIGH.value

    updated = await service.update_collection_task(
        task_id=task.id,
        promised_date=datetime.utcnow() + timedelta(days=7),
        notes="Promised payment",
    )
    assert updated.status == CollectionStatus.PROMISED.value
    assert "Promised payment" in (updated.notes or "")

    escalated = await service.update_collection_task(
        task_id=task.id,
        status=CollectionStatus.REFUSED.value,
        refusal_reason="Customer dispute",
    )
    assert escalated.priority == CollectionPriority.CRITICAL.value
    assert escalated.status in {
        CollectionStatus.REFUSED.value,
        CollectionStatus.ESCALATED.value,
    }

    completed = await service.update_collection_task(
        task_id=task.id,
        amount_collected=2000,
    )
    assert completed.status == CollectionStatus.COMPLETED.value

    dashboard = await service.get_collection_dashboard()
    assert "task_summary" in dashboard
    assert dashboard["total_due"] >= 0


@pytest.mark.asyncio
async def test_collection_reminders_processing(db_session):
    customer = await _create_customer(db_session, "Cust E")

    order = await _create_order(
        db_session,
        customer,
        "ORD-E-1",
        PaymentStatus.PENDING.value,
        total_amount=500,
        paid_amount=0,
        remaining_amount=500,
    )

    base_now = datetime.utcnow()
    due_soon_task = await CollectionService(db_session).create_collection_task(
        order_id=order.id,
        assigned_to="collector-002",
        priority=CollectionPriority.MEDIUM.value,
    )
    due_soon_task.due_date = base_now + timedelta(days=7, hours=1)

    overdue_task = await CollectionService(db_session).create_collection_task(
        order_id=order.id,
        assigned_to="collector-003",
        priority=CollectionPriority.MEDIUM.value,
    )
    overdue_task.due_date = base_now - timedelta(days=2, hours=1)

    escalate_task = await CollectionService(db_session).create_collection_task(
        order_id=order.id,
        assigned_to="collector-004",
        priority=CollectionPriority.MEDIUM.value,
    )
    escalate_task.due_date = base_now - timedelta(days=7, hours=1)

    db_session.add_all([due_soon_task, overdue_task, escalate_task])
    await db_session.commit()

    service = CollectionService(db_session)
    results = await service.process_daily_reminders()
    assert results["tasks_checked"] >= 3
    assert results["reminders_created"] >= 1

    reminders = await service.get_user_reminders("collector-002")
    if reminders:
        reminder = reminders[0]
        marked = await service.mark_reminder_read(reminder.id)
        assert marked.is_read is True
