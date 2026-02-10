"""Phase B integration tests for money + workflow.

TRACE: GOAL-FIN-001, GOAL-RISK-001, GOAL-SALE-001, GOAL-ANALYTICS-001
SUBPLAN: WS05_TEST_ASSET_PHASE_B
"""
from datetime import timedelta

import pytest
from sqlalchemy import select, func, and_

from app.core.time import utcnow
from app.models.order.models import Order, PaymentStatus
from app.services.analytics.sales_funnel import SalesFunnelAnalytics
from app.services.finance.collection_service import CollectionService
from app.services.finance.receivable_service import ReceivableService
from app.services.reminder_service import ReminderService


pytestmark = pytest.mark.asyncio


async def test_quote_converted_to_order_story_link(story_data):
    """Converted quote should map to an order and preserve story linkage."""
    story = story_data["overdue_collection"]
    quote = story["quote"]
    order = story["order"]

    assert quote is not None
    assert order is not None
    assert quote.status == "converted"
    assert quote.order_id == order.id
    assert order.quote_id == quote.id
    assert order.customer_id == quote.customer_id
    assert round(order.total_amount, 2) == round(quote.total_amount, 2)


async def test_receivable_aging_matches_outstanding(story_data, db_session):
    """Receivable aging should match outstanding order balances."""
    story_order = story_data["risk_overdue"]["order"]
    assert story_order is not None

    service = ReceivableService(db_session)
    analysis = await service.calculate_aging_analysis()

    result = await db_session.execute(
        select(Order).where(
            Order.payment_status.in_([
                PaymentStatus.PENDING.value,
                PaymentStatus.PARTIAL.value,
                PaymentStatus.OVERDUE.value,
            ])
        )
    )
    orders = result.scalars().all()
    expected_total = sum(
        max(0.0, (order.remaining_amount or (order.total_amount - order.paid_amount)))
        for order in orders
    )

    assert analysis["summary"]["total_outstanding"] == round(expected_total, 2)
    assert analysis["summary"]["total_outstanding"] >= (story_order.remaining_amount or 0.0)
    assert analysis["overdue_amount"] >= 0.0
    assert len(analysis["buckets"]) == 6


async def test_collection_dashboard_contract(story_data, db_session):
    """Collection dashboard should return a stable payload contract."""
    task = story_data["overdue_collection"]["collection_task"]
    assert task is not None

    service = CollectionService(db_session)
    dashboard = await service.get_collection_dashboard()

    expected_keys = {
        "task_summary",
        "by_status",
        "total_tasks",
        "overdue_tasks",
        "total_due",
        "total_collected",
        "collection_rate",
        "pending_reminders",
        "as_of",
    }
    assert expected_keys.issubset(dashboard.keys())
    assert isinstance(dashboard["by_status"], dict)
    assert dashboard["total_tasks"] == sum(dashboard["by_status"].values())
    assert dashboard["total_tasks"] >= 1


async def test_risk_alerts_include_overdue_payment(story_data):
    """Overdue story should surface a payment-overdue risk alert."""
    alert = story_data["risk_overdue"]["risk_alert"]
    assert alert is not None
    assert alert.alert_type == "payment_overdue"
    assert alert.status == "active"


async def test_stagnant_quote_reminder(story_data, db_session):
    """Stagnant quote story should yield a stagnant reminder."""
    opportunity = story_data["stagnant_quote"]["opportunity"]
    assert opportunity is not None

    service = ReminderService(db_session)
    payload = await service.get_daily_reminders(opportunity.owner_id)
    reminders = payload.get("reminders", [])

    assert any(
        reminder["type"] == "stagnant" and reminder["opportunity_id"] == opportunity.id
        for reminder in reminders
    )


async def test_sales_funnel_summary_counts(story_data, db_session):
    """Sales funnel summary should reflect DB order counts."""
    order = story_data["strategic_upgrade"]["order"]
    assert order is not None

    end_date = utcnow()
    start_date = end_date - timedelta(days=30)

    service = SalesFunnelAnalytics(db_session)
    data = await service.get_funnel_overview(start_date, end_date)

    count_result = await db_session.execute(
        select(func.count(Order.id)).where(
            and_(Order.created_at >= start_date, Order.created_at <= end_date)
        )
    )
    expected_orders = count_result.scalar() or 0

    assert data["summary"]["total_orders"] == expected_orders
    assert len(data["funnel"]) == 6
