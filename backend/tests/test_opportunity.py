"""Opportunity service tests.

GOAL/TRACE: GOAL-SALE-001 | VS-SALE-001 | US-SALE-001,US-SALE-002,US-SALE-003 | SC-SALE-001
"""
import uuid
from datetime import datetime, timedelta

import pytest

from app.models.customer.models import Customer
from app.models.opportunity import Opportunity, OpportunityStage, OpportunityStatus
from app.services.opportunity_service import OpportunityService
from app.services.funnel_service import FunnelService
from app.services.ai_prediction_service import AIPredictionService
from app.services.reminder_service import ReminderService


@pytest.mark.asyncio
async def test_stage_advance_requires_requirements(db_session):
    """AC-SALE-001: stage advance validates required fields."""
    # TRACE: GOAL-SALE-001 | AC-SALE-001
    customer = Customer(id=str(uuid.uuid4()), name="测试客户")
    db_session.add(customer)
    await db_session.flush()

    service = OpportunityService(db_session)
    opportunity = await service.create_opportunity(
        {
            "customer_id": customer.id,
            "title": "测试商机",
            "stage": OpportunityStage.NEEDS.value,
        },
        owner_id="user_test",
        created_by="user_test",
    )

    with pytest.raises(ValueError) as exc_info:
        await service.advance_stage(opportunity.id, changed_by="user_test")

    assert "请完善需求描述" in str(exc_info.value)

    await service.update_opportunity(
        opportunity.id,
        {"requirements": "明确需求描述"},
        updated_by="user_test",
    )

    advanced = await service.advance_stage(opportunity.id, changed_by="user_test")
    assert advanced.stage == OpportunityStage.PROPOSAL.value


@pytest.mark.asyncio
async def test_mark_lost_records_reason(db_session):
    """AC-SALE-002: lost reason recorded."""
    customer = Customer(id=str(uuid.uuid4()), name="丢单客户")
    db_session.add(customer)
    await db_session.flush()

    service = OpportunityService(db_session)
    opportunity = await service.create_opportunity(
        {"customer_id": customer.id, "title": "丢单商机"},
        owner_id="user_test",
        created_by="user_test",
    )

    lost = await service.mark_lost(
        opportunity_id=opportunity.id,
        lost_reason="价格",
        competitor_name="竞品A",
        improvement_suggestion="加强方案竞争力",
        changed_by="user_test",
    )

    assert lost.status == OpportunityStatus.LOST.value
    assert lost.stage == OpportunityStage.LOST.value
    assert lost.lost_reason == "价格"
    assert lost.competitor_name == "竞品A"


@pytest.mark.asyncio
async def test_funnel_overview_metrics(db_session):
    """AC-SALE-003: funnel overview metrics."""
    customer = Customer(id=str(uuid.uuid4()), name="漏斗客户")
    db_session.add(customer)
    await db_session.flush()

    service = OpportunityService(db_session)
    await service.create_opportunity(
        {"customer_id": customer.id, "title": "线索1"},
        owner_id="user_test",
        created_by="user_test",
    )
    await service.create_opportunity(
        {"customer_id": customer.id, "title": "报价1", "stage": OpportunityStage.QUOTE.value},
        owner_id="user_test",
        created_by="user_test",
    )

    funnel_service = FunnelService(db_session)
    overview = await funnel_service.get_funnel_overview()

    stage_counts = {item["stage"]: item["count"] for item in overview["funnel"]}
    assert stage_counts.get(OpportunityStage.LEAD.value, 0) >= 1
    assert stage_counts.get(OpportunityStage.QUOTE.value, 0) >= 1
    assert overview["summary"]["total_opportunities"] >= 2


@pytest.mark.asyncio
async def test_prediction_data_insufficient(db_session):
    """AC-SALE-004: prediction returns data-insufficient when no history."""
    service = AIPredictionService(db_session)
    prediction = await service.predict_sales()
    assert prediction["data_sufficient"] is False
    assert prediction["predicted_month"] == 0.0


@pytest.mark.asyncio
async def test_reminders_overdue_and_stagnant(db_session):
    """AC-SALE-005: overdue and stagnant reminders."""
    customer = Customer(id=str(uuid.uuid4()), name="提醒客户")
    db_session.add(customer)
    await db_session.flush()

    opportunity = Opportunity(
        id=str(uuid.uuid4()),
        opportunity_number="OPP-TEST-0001",
        customer_id=customer.id,
        customer_name=customer.name,
        owner_id="user_test",
        title="提醒商机",
        stage=OpportunityStage.QUOTE.value,
        status=OpportunityStatus.OPEN.value,
        stage_entered_at=datetime.utcnow() - timedelta(days=16),
        last_follow_up_at=datetime.utcnow() - timedelta(days=8),
        next_follow_up_at=datetime.utcnow(),
        created_at=datetime.utcnow() - timedelta(days=20),
    )
    db_session.add(opportunity)
    await db_session.flush()

    service = ReminderService(db_session)
    data = await service.get_daily_reminders(owner_id="user_test")
    types = {item["type"] for item in data["reminders"]}
    assert "overdue" in types
    assert "stagnant" in types
