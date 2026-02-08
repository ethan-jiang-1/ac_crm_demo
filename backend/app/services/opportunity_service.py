"""Opportunity service layer.

GOAL/TRACE: GOAL-SALE-001 | VS-SALE-001 | US-SALE-001,US-SALE-002,US-SALE-003 | SC-SALE-001
Primary: US-SALE-001
Slice: VS-SALE-001
"""
import uuid
from datetime import datetime
from typing import Optional, Dict, Any, List, Tuple

from sqlalchemy import select, func, or_
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.customer.models import Customer
from app.models.opportunity import (
    Opportunity,
    OpportunityStageHistory,
    OpportunityStage,
    OpportunityStatus,
)


class OpportunityService:
    """Opportunity business logic service."""

    DEFAULT_STAGES = [
        OpportunityStage.LEAD.value,
        OpportunityStage.NEEDS.value,
        OpportunityStage.PROPOSAL.value,
        OpportunityStage.QUOTE.value,
        OpportunityStage.NEGOTIATION.value,
        OpportunityStage.WON.value,
    ]

    REQUIRED_FIELDS_BY_STAGE = {
        OpportunityStage.NEEDS.value: ["requirements"],
    }

    def __init__(self, db: AsyncSession):
        self.db = db

    # ============ Opportunity CRUD ============

    async def create_opportunity(
        self,
        data: Dict[str, Any],
        owner_id: str,
        created_by: Optional[str] = None
    ) -> Opportunity:
        """Create a new opportunity."""
        customer_id = data.get("customer_id")
        if not customer_id:
            raise ValueError("customer_id is required")

        customer = await self.db.get(Customer, customer_id)
        if not customer:
            raise ValueError(f"Customer not found: {customer_id}")

        opportunity_number = await self._generate_opportunity_number()

        opportunity = Opportunity(
            id=str(uuid.uuid4()),
            opportunity_number=opportunity_number,
            customer_id=customer_id,
            customer_name=customer.name,
            customer_contact=customer.contact_name,
            customer_phone=customer.phone,
            owner_id=owner_id,
            owner_name=data.get("owner_name"),
            team_id=data.get("team_id"),
            title=data.get("title") or f"商机 - {customer.name}",
            description=data.get("description"),
            requirements=data.get("requirements"),
            source=data.get("source"),
            stage=data.get("stage") or OpportunityStage.LEAD.value,
            status=OpportunityStatus.OPEN.value,
            stage_entered_at=datetime.utcnow(),
            expected_amount=data.get("expected_amount", 0.0),
            probability=data.get("probability", 0.0),
            expected_close_date=data.get("expected_close_date"),
            last_follow_up_at=data.get("last_follow_up_at"),
            next_follow_up_at=data.get("next_follow_up_at"),
            last_activity_at=data.get("last_activity_at"),
            created_by=created_by,
        )

        self.db.add(opportunity)
        await self.db.flush()

        await self._log_stage_change(
            opportunity_id=opportunity.id,
            from_stage=None,
            to_stage=opportunity.stage,
            changed_by=created_by,
            notes="创建商机"
        )

        await self.db.commit()
        await self.db.refresh(opportunity)
        return opportunity

    async def get_opportunity(self, opportunity_id: str, include_history: bool = True) -> Optional[Opportunity]:
        """Get opportunity by ID."""
        query = select(Opportunity).where(Opportunity.id == opportunity_id)
        if include_history:
            query = query.options(selectinload(Opportunity.stage_history))
        result = await self.db.execute(query)
        return result.scalar_one_or_none()

    async def list_opportunities(
        self,
        filters: Optional[Dict[str, Any]] = None,
        limit: int = 20,
        offset: int = 0
    ) -> Tuple[List[Opportunity], int]:
        """List opportunities with filters."""
        query = select(Opportunity)
        count_query = select(func.count(Opportunity.id))

        if filters:
            conditions = []
            if "owner_id" in filters:
                conditions.append(Opportunity.owner_id == filters["owner_id"])
            if "team_id" in filters:
                conditions.append(Opportunity.team_id == filters["team_id"])
            if "customer_id" in filters:
                conditions.append(Opportunity.customer_id == filters["customer_id"])
            if "stage" in filters:
                conditions.append(Opportunity.stage == filters["stage"])
            if "status" in filters:
                conditions.append(Opportunity.status == filters["status"])
            if "keyword" in filters:
                keyword = f"%{filters['keyword']}%"
                conditions.append(or_(
                    Opportunity.title.ilike(keyword),
                    Opportunity.customer_name.ilike(keyword),
                    Opportunity.opportunity_number.ilike(keyword)
                ))

            if conditions:
                for cond in conditions:
                    query = query.where(cond)
                    count_query = count_query.where(cond)

        query = query.order_by(Opportunity.created_at.desc()).limit(limit).offset(offset)
        result = await self.db.execute(query)
        items = result.scalars().all()

        total_result = await self.db.execute(count_query)
        total = total_result.scalar() or 0

        return items, total

    async def update_opportunity(
        self,
        opportunity_id: str,
        data: Dict[str, Any],
        updated_by: Optional[str] = None
    ) -> Opportunity:
        """Update opportunity data."""
        opportunity = await self.get_opportunity(opportunity_id, include_history=False)
        if not opportunity:
            raise ValueError(f"Opportunity not found: {opportunity_id}")

        for field, value in data.items():
            if hasattr(opportunity, field) and value is not None:
                setattr(opportunity, field, value)

        opportunity.updated_by = updated_by
        opportunity.updated_at = datetime.utcnow()

        await self.db.flush()
        await self.db.commit()
        await self.db.refresh(opportunity)
        return opportunity

    async def delete_opportunity(self, opportunity_id: str) -> bool:
        """Delete opportunity."""
        opportunity = await self.get_opportunity(opportunity_id, include_history=False)
        if not opportunity:
            return False

        await self.db.delete(opportunity)
        await self.db.flush()
        await self.db.commit()
        return True

    # ============ Stage Workflow ============

    async def advance_stage(
        self,
        opportunity_id: str,
        changed_by: Optional[str] = None,
        notes: Optional[str] = None
    ) -> Opportunity:
        """Advance opportunity to next stage."""
        # TRACE: GOAL-SALE-001 | AC-SALE-001
        opportunity = await self.get_opportunity(opportunity_id, include_history=False)
        if not opportunity:
            raise ValueError(f"Opportunity not found: {opportunity_id}")

        if opportunity.status != OpportunityStatus.OPEN.value:
            raise ValueError("Opportunity is already closed")

        current_stage = opportunity.stage
        if current_stage not in self.DEFAULT_STAGES:
            raise ValueError(f"Unknown stage: {current_stage}")

        self._validate_required_fields(opportunity, current_stage)

        try:
            next_stage = self.DEFAULT_STAGES[self.DEFAULT_STAGES.index(current_stage) + 1]
        except IndexError as exc:
            raise ValueError("Opportunity is already at final stage") from exc

        opportunity.stage = next_stage
        opportunity.stage_entered_at = datetime.utcnow()
        opportunity.updated_by = changed_by
        opportunity.updated_at = datetime.utcnow()

        if next_stage == OpportunityStage.WON.value:
            opportunity.status = OpportunityStatus.WON.value
            opportunity.closed_at = datetime.utcnow()

        await self.db.flush()

        await self._log_stage_change(
            opportunity_id=opportunity.id,
            from_stage=current_stage,
            to_stage=next_stage,
            changed_by=changed_by,
            notes=notes or "阶段推进"
        )

        await self.db.commit()
        await self.db.refresh(opportunity)
        return opportunity

    async def mark_lost(
        self,
        opportunity_id: str,
        lost_reason: str,
        changed_by: Optional[str] = None,
        competitor_name: Optional[str] = None,
        improvement_suggestion: Optional[str] = None
    ) -> Opportunity:
        """Mark opportunity as lost and record reasons."""
        opportunity = await self.get_opportunity(opportunity_id, include_history=False)
        if not opportunity:
            raise ValueError(f"Opportunity not found: {opportunity_id}")

        previous_stage = opportunity.stage
        opportunity.status = OpportunityStatus.LOST.value
        opportunity.stage = OpportunityStage.LOST.value
        opportunity.lost_reason = lost_reason
        opportunity.competitor_name = competitor_name
        opportunity.improvement_suggestion = improvement_suggestion
        opportunity.closed_at = datetime.utcnow()
        opportunity.updated_by = changed_by
        opportunity.updated_at = datetime.utcnow()

        await self.db.flush()

        await self._log_stage_change(
            opportunity_id=opportunity.id,
            from_stage=previous_stage,
            to_stage=OpportunityStage.LOST.value,
            changed_by=changed_by,
            notes="丢单"
        )

        await self.db.commit()
        await self.db.refresh(opportunity)
        return opportunity

    # ============ Helpers ============

    def _validate_required_fields(self, opportunity: Opportunity, stage: str) -> None:
        """Validate required fields for stage transition."""
        required_fields = self.REQUIRED_FIELDS_BY_STAGE.get(stage, [])
        missing = []
        for field in required_fields:
            value = getattr(opportunity, field, None)
            if value in (None, "", []):
                missing.append(field)
        if missing:
            raise ValueError("请完善需求描述后再推进")

    async def _generate_opportunity_number(self) -> str:
        """Generate opportunity number."""
        now = datetime.utcnow()
        date_str = now.strftime("%Y%m%d")
        start_of_day = now.replace(hour=0, minute=0, second=0, microsecond=0)
        result = await self.db.execute(
            select(func.count(Opportunity.id))
            .where(Opportunity.created_at >= start_of_day)
        )
        count_today = result.scalar() or 0
        return f"OPP-{date_str}-{count_today + 1:04d}"

    async def _log_stage_change(
        self,
        opportunity_id: str,
        from_stage: Optional[str],
        to_stage: str,
        changed_by: Optional[str],
        notes: Optional[str]
    ) -> None:
        """Create stage history record."""
        history = OpportunityStageHistory(
            id=str(uuid.uuid4()),
            opportunity_id=opportunity_id,
            from_stage=from_stage,
            to_stage=to_stage,
            changed_by=changed_by,
            notes=notes
        )
        self.db.add(history)
        await self.db.flush()
