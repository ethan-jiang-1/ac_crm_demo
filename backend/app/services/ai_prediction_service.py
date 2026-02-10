"""AI prediction service (heuristic fallback).

GOAL/TRACE: GOAL-SALE-001 | VS-SALE-001 | US-SALE-001,US-SALE-002,US-SALE-003 | SC-SALE-001
Primary: US-SALE-002
Slice: VS-SALE-001
"""
from datetime import datetime, timedelta
from typing import Optional, Dict, Any, List

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.time import utcnow
from app.models.opportunity import Opportunity, OpportunityStatus


class AIPredictionService:
    """Predict sales performance based on opportunity data."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def predict_sales(
        self,
        team_id: Optional[str] = None,
        owner_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """Predict monthly and quarterly sales."""
        query = select(Opportunity)
        if team_id:
            query = query.where(Opportunity.team_id == team_id)
        if owner_id:
            query = query.where(Opportunity.owner_id == owner_id)

        result = await self.db.execute(query)
        opportunities = result.scalars().all()

        if not opportunities:
            return self._empty_prediction()

        now = utcnow()
        earliest = min([o.created_at for o in opportunities if o.created_at] or [now])
        history_days = (now - earliest).days
        history_months = history_days / 30.0

        data_sufficient = history_months >= 3 and len(opportunities) >= 10

        open_opps = [o for o in opportunities if o.status == OpportunityStatus.OPEN.value]
        won_opps = [o for o in opportunities if o.status == OpportunityStatus.WON.value]

        pipeline_value = sum((o.expected_amount or 0) * (o.probability or 0) / 100.0 for o in open_opps)
        actual_value = sum(o.actual_amount or 0 for o in won_opps)

        team_average = 0.0
        if opportunities:
            team_average = sum(o.expected_amount or 0 for o in opportunities) / max(len(opportunities), 1)

        if data_sufficient:
            predicted_month = pipeline_value + actual_value
            confidence = min(0.9, 0.4 + history_months / 10.0)
            message = "预测基于历史数据与当前漏斗"
        else:
            predicted_month = max(team_average, pipeline_value) * max(1, len(open_opps) or 1)
            confidence = 0.35
            message = "数据不足，参考团队平均水平"

        predicted_quarter = predicted_month * 3
        interval = self._confidence_interval(predicted_month, confidence)

        return {
            "data_sufficient": data_sufficient,
            "confidence": round(confidence, 2),
            "confidence_interval": interval,
            "predicted_month": round(predicted_month, 2),
            "predicted_quarter": round(predicted_quarter, 2),
            "pipeline_value": round(pipeline_value, 2),
            "actual_value": round(actual_value, 2),
            "message": message,
            "generated_at": now.isoformat(),
        }

    def _confidence_interval(self, value: float, confidence: float) -> Dict[str, float]:
        """Compute simple confidence interval."""
        margin = max(0.05, 1 - confidence)
        lower = value * (1 - margin)
        upper = value * (1 + margin)
        return {"lower": round(lower, 2), "upper": round(upper, 2)}

    def _empty_prediction(self) -> Dict[str, Any]:
        """Return empty prediction payload."""
        now = utcnow()
        return {
            "data_sufficient": False,
            "confidence": 0.0,
            "confidence_interval": {"lower": 0.0, "upper": 0.0},
            "predicted_month": 0.0,
            "predicted_quarter": 0.0,
            "pipeline_value": 0.0,
            "actual_value": 0.0,
            "message": "暂无可用数据",
            "generated_at": now.isoformat(),
        }
