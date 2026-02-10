"""Funnel analytics service.

GOAL/TRACE: GOAL-SALE-001 | VS-SALE-001 | US-SALE-001,US-SALE-002,US-SALE-003 | SC-SALE-001
Primary: US-SALE-002
Slice: VS-SALE-001
"""
from datetime import datetime
from typing import Optional, Dict, Any, List

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.time import utcnow
from app.models.opportunity import Opportunity, OpportunityStage, OpportunityStatus


class FunnelService:
    """Funnel analytics and aggregation."""

    STAGES = [
        OpportunityStage.LEAD.value,
        OpportunityStage.NEEDS.value,
        OpportunityStage.PROPOSAL.value,
        OpportunityStage.QUOTE.value,
        OpportunityStage.NEGOTIATION.value,
        OpportunityStage.WON.value,
        OpportunityStage.LOST.value,
    ]

    STAGE_LABELS = {
        OpportunityStage.LEAD.value: "线索",
        OpportunityStage.NEEDS.value: "需求确认",
        OpportunityStage.PROPOSAL.value: "方案",
        OpportunityStage.QUOTE.value: "报价",
        OpportunityStage.NEGOTIATION.value: "谈判",
        OpportunityStage.WON.value: "签约",
        OpportunityStage.LOST.value: "丢单",
    }

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_funnel_overview(
        self,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None,
        team_id: Optional[str] = None,
        owner_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """Get funnel overview."""
        query = select(Opportunity)

        if start_date:
            query = query.where(Opportunity.created_at >= start_date)
        if end_date:
            query = query.where(Opportunity.created_at <= end_date)
        if team_id:
            query = query.where(Opportunity.team_id == team_id)
        if owner_id:
            query = query.where(Opportunity.owner_id == owner_id)

        result = await self.db.execute(query)
        opportunities = result.scalars().all()

        funnel = self._compute_funnel(opportunities)

        open_opps = [o for o in opportunities if o.status == OpportunityStatus.OPEN.value]
        summary = {
            "total_opportunities": len(opportunities),
            "open_opportunities": len(open_opps),
            "total_amount": sum(o.expected_amount or 0 for o in opportunities),
            "open_amount": sum(o.expected_amount or 0 for o in open_opps),
        }

        return {
            "summary": summary,
            "funnel": funnel,
        }

    def _compute_funnel(self, opportunities: List[Opportunity]) -> List[Dict[str, Any]]:
        """Compute funnel metrics."""
        now = utcnow()
        funnel_data = []
        previous_count = None

        for stage in self.STAGES:
            stage_opps = [o for o in opportunities if o.stage == stage]
            count = len(stage_opps)
            total_amount = sum(o.expected_amount or 0 for o in stage_opps)

            avg_days = 0.0
            if stage_opps:
                total_days = 0.0
                for opp in stage_opps:
                    entered_at = opp.stage_entered_at or opp.created_at or now
                    total_days += (now - entered_at).total_seconds() / 86400.0
                avg_days = total_days / len(stage_opps)

            conversion_rate = 100.0
            if previous_count is not None and previous_count > 0:
                conversion_rate = (count / previous_count) * 100.0

            funnel_data.append({
                "stage": stage,
                "name": self.STAGE_LABELS.get(stage, stage),
                "count": count,
                "amount": total_amount,
                "conversion_rate": round(conversion_rate, 2),
                "avg_days_in_stage": round(avg_days, 2),
            })

            previous_count = count

        return funnel_data
