"""Report analytics insight tests.

GOAL/TRACE: GOAL-REPT-001 | VS-REPT-001 | US-REPT-001,US-REPT-002 | SC-REPT-001
"""
import uuid
from datetime import timedelta

import pytest

from app.core.time import utcnow
from app.models.customer.models import Customer
from app.models.order.models import Order, OrderStatus, PaymentStatus
from app.models.quoting.models import Quote, QuoteStatus
from app.services.analytics.executive_insights import ExecutiveInsightService


@pytest.mark.asyncio
async def test_executive_overview_kpis_and_insights(db_session):
    """AC-REPT-001/002: executive KPIs and AI insights payload."""
    now = utcnow()
    customer = Customer(
        id=str(uuid.uuid4()),
        name="洞察客户",
        owner_id="sales_1",
        created_at=now - timedelta(days=5),
    )
    db_session.add(customer)

    quote = Quote(
        id=str(uuid.uuid4()),
        quote_number="Q-REPT-0001",
        customer_id=customer.id,
        customer_name=customer.name,
        sales_id="sales_1",
        status=QuoteStatus.SENT.value,
        created_at=now - timedelta(days=7),
    )
    db_session.add(quote)

    order = Order(
        id=str(uuid.uuid4()),
        order_number="O-REPT-0001",
        customer_id=customer.id,
        customer_name=customer.name,
        sales_id="sales_1",
        total_amount=12000,
        paid_amount=8000,
        remaining_amount=4000,
        status=OrderStatus.COMPLETED.value,
        payment_status=PaymentStatus.PARTIAL.value,
        created_at=now - timedelta(days=4),
    )
    db_session.add(order)

    await db_session.flush()

    service = ExecutiveInsightService(db_session)
    overview = await service.get_executive_overview(
        start_date=now - timedelta(days=30),
        end_date=now,
        sales_id="sales_1",
    )

    kpis = overview["kpis"]
    assert "signed_amount" in kpis
    assert "collected_amount" in kpis
    assert "gross_margin" in kpis
    assert "new_customers" in kpis
    assert len(overview["insights"]) == 3


@pytest.mark.asyncio
async def test_leaderboard_and_radar_payloads(db_session):
    """AC-REPT-004/005: leaderboard and ability radar payloads."""
    now = utcnow()

    customer1 = Customer(
        id=str(uuid.uuid4()),
        name="客户A",
        owner_id="sales_1",
        created_at=now - timedelta(days=10),
    )
    customer2 = Customer(
        id=str(uuid.uuid4()),
        name="客户B",
        owner_id="sales_2",
        created_at=now - timedelta(days=8),
    )
    db_session.add_all([customer1, customer2])

    order1 = Order(
        id=str(uuid.uuid4()),
        order_number="O-REPT-0002",
        customer_id=customer1.id,
        customer_name=customer1.name,
        sales_id="sales_1",
        total_amount=15000,
        paid_amount=15000,
        remaining_amount=0,
        status=OrderStatus.COMPLETED.value,
        payment_status=PaymentStatus.PAID.value,
        created_at=now - timedelta(days=6),
    )
    order2 = Order(
        id=str(uuid.uuid4()),
        order_number="O-REPT-0003",
        customer_id=customer2.id,
        customer_name=customer2.name,
        sales_id="sales_2",
        total_amount=9000,
        paid_amount=4000,
        remaining_amount=5000,
        status=OrderStatus.CONFIRMED.value,
        payment_status=PaymentStatus.PARTIAL.value,
        created_at=now - timedelta(days=6),
    )
    quote = Quote(
        id=str(uuid.uuid4()),
        quote_number="Q-REPT-0002",
        customer_id=customer1.id,
        customer_name=customer1.name,
        sales_id="sales_1",
        status=QuoteStatus.SENT.value,
        created_at=now - timedelta(days=12),
    )
    db_session.add_all([order1, order2, quote])
    await db_session.flush()

    service = ExecutiveInsightService(db_session)
    leaderboard = await service.get_sales_leaderboard(
        start_date=now - timedelta(days=30),
        end_date=now,
    )
    assert len(leaderboard["signed_rank"]) >= 1
    assert len(leaderboard["collected_rank"]) >= 1
    assert len(leaderboard["improvement_rank"]) >= 1

    radar = await service.get_sales_ability_radar(
        "sales_1",
        start_date=now - timedelta(days=30),
        end_date=now,
    )
    assert len(radar["dimensions"]) == 4
    for item in radar["dimensions"]:
        assert 0 <= item["value"] <= 100
