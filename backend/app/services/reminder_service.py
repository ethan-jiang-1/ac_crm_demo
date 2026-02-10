"""Opportunity reminder service.

GOAL/TRACE: GOAL-SALE-001 | VS-SALE-001 | US-SALE-001,US-SALE-002,US-SALE-003 | SC-SALE-001
Primary: US-SALE-003
Slice: VS-SALE-001
"""
from datetime import timedelta
from typing import Dict, Any, List

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.time import utcnow
from app.models.opportunity import Opportunity, OpportunityStage, OpportunityStatus


class ReminderService:
    """Generate follow-up reminders for opportunities."""

    OVERDUE_DAYS = 7
    STAGNANT_DAYS = 15

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_daily_reminders(self, owner_id: str) -> Dict[str, Any]:
        """Get daily reminders for a sales rep."""
        now = utcnow()
        start_of_day = now.replace(hour=0, minute=0, second=0, microsecond=0)
        end_of_day = start_of_day + timedelta(days=1)

        result = await self.db.execute(
            select(Opportunity)
            .where(Opportunity.owner_id == owner_id)
            .where(Opportunity.status == OpportunityStatus.OPEN.value)
        )
        opportunities = result.scalars().all()

        reminders: List[Dict[str, Any]] = []

        for opp in opportunities:
            if opp.next_follow_up_at and start_of_day <= opp.next_follow_up_at < end_of_day:
                reminders.append(self._build_reminder("due_today", opp, "今日待办"))

            last_follow = opp.last_follow_up_at or opp.created_at or now
            if (now - last_follow).days >= self.OVERDUE_DAYS:
                reminders.append(self._build_reminder("overdue", opp, f"已{self.OVERDUE_DAYS}天未跟进"))

            if opp.stage == OpportunityStage.QUOTE.value:
                entered = opp.stage_entered_at or opp.created_at or now
                if (now - entered).days >= self.STAGNANT_DAYS:
                    reminders.append(self._build_reminder("stagnant", opp, "商机停滞，建议推进"))

        reminders = self._prioritize(reminders)

        return {
            "reminders": reminders,
            "generated_at": now.isoformat(),
        }

    def _build_reminder(self, reminder_type: str, opp: Opportunity, message: str) -> Dict[str, Any]:
        """Build reminder payload."""
        return {
            "type": reminder_type,
            "opportunity_id": opp.id,
            "opportunity_title": opp.title,
            "customer_name": opp.customer_name,
            "stage": opp.stage,
            "message": message,
            "priority": self._priority_for(reminder_type),
        }

    def _priority_for(self, reminder_type: str) -> int:
        """Priority order for reminders."""
        if reminder_type == "overdue":
            return 1
        if reminder_type == "stagnant":
            return 2
        return 3

    def _prioritize(self, reminders: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Sort reminders by priority and customer."""
        return sorted(reminders, key=lambda r: (r["priority"], r.get("customer_name") or ""))
