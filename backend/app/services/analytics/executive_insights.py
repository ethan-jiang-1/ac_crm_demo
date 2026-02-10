"""Executive insights and sales performance analytics.

GOAL/TRACE: GOAL-REPT-001 | VS-REPT-001 | US-REPT-001,US-REPT-002 | SC-REPT-001
Primary: US-REPT-001
Slice: VS-REPT-001
"""
from datetime import datetime, timedelta
from typing import Dict, Any, Optional, List

from sqlalchemy import select, func, and_, case
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.time import utcnow
from app.models.customer.models import Customer
from app.models.order.models import Order, OrderStatus, PaymentStatus
from app.models.quoting.models import Quote
from app.services.analytics.sales_funnel import SalesFunnelAnalytics


class ExecutiveInsightService:
    """Provide executive KPI and insight analysis."""

    SIGNED_STATUSES = [
        OrderStatus.CONFIRMED.value,
        OrderStatus.PROCESSING.value,
        OrderStatus.SHIPPED.value,
        OrderStatus.DELIVERED.value,
        OrderStatus.COMPLETED.value,
    ]
    GROSS_MARGIN_RATE = 0.3
    ANOMALY_DROP_THRESHOLD = 0.2
    OPPORTUNITY_GROWTH_THRESHOLD = 0.2
    PIPELINE_MULTIPLIER_THRESHOLD = 1.5

    def __init__(self, db: AsyncSession):
        self.db = db
        self.sales_analytics = SalesFunnelAnalytics(db)

    async def get_executive_overview(
        self,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None,
        sales_id: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Get executive KPIs and AI insights."""
        if not end_date:
            end_date = utcnow()
        if not start_date:
            start_date = end_date - timedelta(days=30)

        period_days = (end_date - start_date).days or 30
        prev_start = start_date - timedelta(days=period_days)
        prev_end = start_date
        yoy_start = start_date - timedelta(days=365)
        yoy_end = end_date - timedelta(days=365)

        current = await self._period_metrics(start_date, end_date, sales_id)
        previous = await self._period_metrics(prev_start, prev_end, sales_id)
        yoy = await self._period_metrics(yoy_start, yoy_end, sales_id)

        pipeline = await self.sales_analytics.get_sales_pipeline(sales_id)
        pipeline_value = (
            pipeline.get("quotes", {}).get("total_value", 0)
            + pipeline.get("orders", {}).get("total_value", 0)
        )

        kpis = self._build_kpis(current, previous, yoy)
        insights = self._build_insights(current, previous, pipeline_value)

        return {
            "period": {
                "start_date": start_date.isoformat(),
                "end_date": end_date.isoformat(),
            },
            "kpis": kpis,
            "insights": insights,
            "pipeline_value": round(pipeline_value or 0, 2),
        }

    async def get_sales_leaderboard(
        self,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None,
    ) -> Dict[str, Any]:
        """Get sales leaderboard and improvement ranking."""
        if not end_date:
            end_date = utcnow()
        if not start_date:
            start_date = end_date - timedelta(days=30)

        period_days = (end_date - start_date).days or 30
        prev_start = start_date - timedelta(days=period_days)
        prev_end = start_date
        yoy_start = start_date - timedelta(days=365)
        yoy_end = end_date - timedelta(days=365)

        current = await self._sales_aggregates(start_date, end_date)
        previous = await self._sales_aggregates(prev_start, prev_end)
        yoy = await self._sales_aggregates(yoy_start, yoy_end)

        leaderboard = []
        for sales_id, data in current.items():
            prev = previous.get(sales_id, {})
            yoy_data = yoy.get(sales_id, {})
            leaderboard.append({
                "sales_id": sales_id,
                "sales_name": data.get("sales_name") or sales_id,
                "signed_amount": data.get("signed_amount", 0),
                "collected_amount": data.get("collected_amount", 0),
                "order_count": data.get("order_count", 0),
                "mom_growth_rate": self._pct_change(
                    data.get("signed_amount", 0),
                    prev.get("signed_amount", 0)
                ),
                "yoy_growth_rate": self._pct_change(
                    data.get("signed_amount", 0),
                    yoy_data.get("signed_amount", 0)
                ),
            })

        signed_rank = sorted(leaderboard, key=lambda x: x["signed_amount"], reverse=True)
        collected_rank = sorted(leaderboard, key=lambda x: x["collected_amount"], reverse=True)
        improvement_rank = sorted(leaderboard, key=lambda x: x["yoy_growth_rate"], reverse=True)

        return {
            "period": {
                "start_date": start_date.isoformat(),
                "end_date": end_date.isoformat(),
            },
            "signed_rank": signed_rank,
            "collected_rank": collected_rank,
            "team_comparison": signed_rank,
            "improvement_rank": improvement_rank,
        }

    async def get_sales_ability_radar(
        self,
        sales_id: str,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None,
    ) -> Dict[str, Any]:
        """Get sales ability radar scores."""
        if not end_date:
            end_date = utcnow()
        if not start_date:
            start_date = end_date - timedelta(days=30)

        aggregates = await self._sales_aggregates(start_date, end_date)
        quotes = await self._quote_counts(start_date, end_date)
        customers = await self._new_customer_counts(start_date, end_date)

        if sales_id not in aggregates:
            return {
                "sales_id": sales_id,
                "period": {
                    "start_date": start_date.isoformat(),
                    "end_date": end_date.isoformat(),
                },
                "dimensions": self._empty_radar(),
            }

        for sid, data in aggregates.items():
            data["quotes"] = quotes.get(sid, 0)
            data["new_customers"] = customers.get(sid, 0)

        max_values = self._max_values(aggregates)
        current = aggregates[sales_id]

        scores = self._compute_scores(current, max_values)

        return {
            "sales_id": sales_id,
            "period": {
                "start_date": start_date.isoformat(),
                "end_date": end_date.isoformat(),
            },
            "dimensions": scores,
        }

    async def _period_metrics(
        self,
        start_date: datetime,
        end_date: datetime,
        sales_id: Optional[str],
    ) -> Dict[str, Any]:
        """Compute KPI metrics for a period."""
        order_filters = [
            Order.created_at >= start_date,
            Order.created_at <= end_date,
            Order.status.in_(self.SIGNED_STATUSES),
        ]
        if sales_id:
            order_filters.append(Order.sales_id == sales_id)

        orders_result = await self.db.execute(
            select(
                func.sum(Order.total_amount),
                func.sum(Order.paid_amount)
            ).where(and_(*order_filters))
        )
        signed_amount, collected_amount = orders_result.one_or_none() or (0, 0)

        customer_filters = [
            Customer.created_at >= start_date,
            Customer.created_at <= end_date,
        ]
        if sales_id:
            customer_filters.append(Customer.owner_id == sales_id)

        customer_result = await self.db.execute(
            select(func.count(Customer.id)).where(and_(*customer_filters))
        )
        new_customers = customer_result.scalar() or 0

        overdue_filters = [
            Order.payment_status == PaymentStatus.OVERDUE.value,
            Order.created_at >= start_date,
            Order.created_at <= end_date,
        ]
        if sales_id:
            overdue_filters.append(Order.sales_id == sales_id)

        overdue_result = await self.db.execute(
            select(
                func.count(Order.id),
                func.sum(Order.remaining_amount)
            ).where(and_(*overdue_filters))
        )
        overdue_count, overdue_amount = overdue_result.one_or_none() or (0, 0)

        signed_amount = signed_amount or 0
        collected_amount = collected_amount or 0

        return {
            "signed_amount": round(signed_amount, 2),
            "collected_amount": round(collected_amount, 2),
            "gross_margin": round(signed_amount * self.GROSS_MARGIN_RATE, 2),
            "new_customers": int(new_customers or 0),
            "overdue_count": int(overdue_count or 0),
            "overdue_amount": round(overdue_amount or 0, 2),
        }

    def _build_kpis(
        self,
        current: Dict[str, Any],
        previous: Dict[str, Any],
        yoy: Dict[str, Any],
    ) -> Dict[str, Any]:
        """Build KPI payload with MoM/YoY deltas."""
        return {
            "signed_amount": self._metric_block("signed_amount", current, previous, yoy),
            "collected_amount": self._metric_block("collected_amount", current, previous, yoy),
            "gross_margin": self._metric_block("gross_margin", current, previous, yoy),
            "new_customers": self._metric_block("new_customers", current, previous, yoy),
        }

    def _metric_block(
        self,
        key: str,
        current: Dict[str, Any],
        previous: Dict[str, Any],
        yoy: Dict[str, Any],
    ) -> Dict[str, Any]:
        """Build metric block for dashboard."""
        current_value = current.get(key, 0)
        return {
            "current": current_value,
            "mom_change": self._pct_change(current_value, previous.get(key, 0)),
            "yoy_change": self._pct_change(current_value, yoy.get(key, 0)),
        }

    def _build_insights(
        self,
        current: Dict[str, Any],
        previous: Dict[str, Any],
        pipeline_value: float,
    ) -> List[Dict[str, Any]]:
        """Generate AI insights (rule-based)."""
        anomaly = self._anomaly_insight(current, previous)
        opportunity = self._opportunity_insight(current, previous, pipeline_value)
        risk = self._risk_insight(current)
        return [anomaly, opportunity, risk]

    def _anomaly_insight(self, current: Dict[str, Any], previous: Dict[str, Any]) -> Dict[str, Any]:
        """Detect anomaly insight."""
        prev_signed = previous.get("signed_amount", 0)
        curr_signed = current.get("signed_amount", 0)
        if prev_signed > 0 and curr_signed < prev_signed * (1 - self.ANOMALY_DROP_THRESHOLD):
            drop_pct = self._pct_change(curr_signed, prev_signed)
            return {
                "type": "anomaly",
                "title": "签约额下滑",
                "summary": f"本期签约额较上期下降 {abs(drop_pct)}%，建议检查重点客户推进情况。",
                "level": "warning",
            }
        return {
            "type": "anomaly",
            "title": "异常波动",
            "summary": "本期未发现明显异常波动。",
            "level": "info",
        }

    def _opportunity_insight(
        self,
        current: Dict[str, Any],
        previous: Dict[str, Any],
        pipeline_value: float,
    ) -> Dict[str, Any]:
        """Detect opportunity insight."""
        curr_customers = current.get("new_customers", 0)
        prev_customers = previous.get("new_customers", 0)
        if prev_customers > 0 and curr_customers > prev_customers * (1 + self.OPPORTUNITY_GROWTH_THRESHOLD):
            growth_pct = self._pct_change(curr_customers, prev_customers)
            return {
                "type": "opportunity",
                "title": "新增客户增长",
                "summary": f"新增客户较上期增长 {growth_pct}%，建议加大转化资源投入。",
                "level": "success",
            }
        if pipeline_value > 0 and pipeline_value > current.get("signed_amount", 0) * self.PIPELINE_MULTIPLIER_THRESHOLD:
            return {
                "type": "opportunity",
                "title": "销售管道充足",
                "summary": "当前管道金额充足，可提前规划交付与资源配置。",
                "level": "success",
            }
        return {
            "type": "opportunity",
            "title": "业务机会",
            "summary": "暂无明显机会点，建议关注重点行业客户。",
            "level": "info",
        }

    def _risk_insight(self, current: Dict[str, Any]) -> Dict[str, Any]:
        """Detect risk insight."""
        overdue_count = current.get("overdue_count", 0)
        overdue_amount = current.get("overdue_amount", 0)
        if overdue_count > 0 or overdue_amount > 0:
            return {
                "type": "risk",
                "title": "回款逾期风险",
                "summary": f"发现 {overdue_count} 笔逾期订单，逾期金额约 ¥{overdue_amount}。",
                "level": "warning",
            }
        return {
            "type": "risk",
            "title": "风险预警",
            "summary": "暂无显著回款风险。",
            "level": "info",
        }

    async def _sales_aggregates(
        self,
        start_date: datetime,
        end_date: datetime,
    ) -> Dict[str, Dict[str, Any]]:
        """Aggregate sales performance by sales_id."""
        result = await self.db.execute(
            select(
                Order.sales_id,
                func.max(Order.sales_name),
                func.sum(Order.total_amount),
                func.sum(Order.paid_amount),
                func.count(Order.id),
                func.sum(
                    case(
                        (Order.status == OrderStatus.COMPLETED.value, 1),
                        else_=0
                    )
                )
            )
            .where(and_(
                Order.created_at >= start_date,
                Order.created_at <= end_date,
                Order.status.in_(self.SIGNED_STATUSES),
            ))
            .group_by(Order.sales_id)
        )

        aggregates: Dict[str, Dict[str, Any]] = {}
        for row in result.all():
            sales_id, sales_name, signed_amount, collected_amount, order_count, completed_count = row
            if not sales_id:
                continue
            aggregates[sales_id] = {
                "sales_name": sales_name,
                "signed_amount": round(signed_amount or 0, 2),
                "collected_amount": round(collected_amount or 0, 2),
                "order_count": int(order_count or 0),
                "completed_count": int(completed_count or 0),
            }

        return aggregates

    async def _quote_counts(
        self,
        start_date: datetime,
        end_date: datetime,
    ) -> Dict[str, int]:
        """Get quote counts per sales."""
        result = await self.db.execute(
            select(Quote.sales_id, func.count(Quote.id))
            .where(and_(
                Quote.created_at >= start_date,
                Quote.created_at <= end_date,
            ))
            .group_by(Quote.sales_id)
        )
        return {sales_id: int(count or 0) for sales_id, count in result.all() if sales_id}

    async def _new_customer_counts(
        self,
        start_date: datetime,
        end_date: datetime,
    ) -> Dict[str, int]:
        """Get new customer counts per sales."""
        result = await self.db.execute(
            select(Customer.owner_id, func.count(Customer.id))
            .where(and_(
                Customer.created_at >= start_date,
                Customer.created_at <= end_date,
            ))
            .group_by(Customer.owner_id)
        )
        return {owner_id: int(count or 0) for owner_id, count in result.all() if owner_id}

    def _max_values(self, aggregates: Dict[str, Dict[str, Any]]) -> Dict[str, float]:
        """Get max values for normalization."""
        max_new_customers = max(
            (data.get("new_customers", 0) for data in aggregates.values()),
            default=0
        )
        max_conversion = max(
            (self._safe_ratio(data.get("completed_count", 0), data.get("quotes", 0)) for data in aggregates.values()),
            default=0
        )
        max_deal = max(
            (self._safe_ratio(data.get("signed_amount", 0), data.get("order_count", 0)) for data in aggregates.values()),
            default=0
        )
        max_collection = max(
            (self._safe_ratio(data.get("collected_amount", 0), data.get("signed_amount", 0)) for data in aggregates.values()),
            default=0
        )
        return {
            "new_customers": max_new_customers or 1,
            "conversion": max_conversion or 1,
            "deal_size": max_deal or 1,
            "collection_rate": max_collection or 1,
        }

    def _compute_scores(
        self,
        data: Dict[str, Any],
        max_values: Dict[str, float],
    ) -> List[Dict[str, Any]]:
        """Compute normalized radar scores."""
        prospecting = self._normalize(data.get("new_customers", 0), max_values["new_customers"])
        conversion = self._normalize(
            self._safe_ratio(data.get("completed_count", 0), data.get("quotes", 0)),
            max_values["conversion"]
        )
        deal_size = self._normalize(
            self._safe_ratio(data.get("signed_amount", 0), data.get("order_count", 0)),
            max_values["deal_size"]
        )
        collection_rate = self._normalize(
            self._safe_ratio(data.get("collected_amount", 0), data.get("signed_amount", 0)),
            max_values["collection_rate"]
        )

        return [
            {"label": "拓客能力", "value": prospecting},
            {"label": "转化率", "value": conversion},
            {"label": "客单价", "value": deal_size},
            {"label": "回款率", "value": collection_rate},
        ]

    def _empty_radar(self) -> List[Dict[str, Any]]:
        """Return empty radar payload."""
        return [
            {"label": "拓客能力", "value": 0},
            {"label": "转化率", "value": 0},
            {"label": "客单价", "value": 0},
            {"label": "回款率", "value": 0},
        ]

    def _pct_change(self, current: float, previous: float) -> float:
        """Percentage change helper."""
        if previous in (0, None):
            return 0.0 if current == 0 else 100.0
        return round(((current - previous) / previous) * 100, 2)

    def _safe_ratio(self, numerator: float, denominator: float) -> float:
        """Safe ratio helper."""
        if not denominator:
            return 0.0
        return round(numerator / denominator, 4)

    def _normalize(self, value: float, max_value: float) -> float:
        """Normalize value to 0-100 range."""
        if max_value <= 0:
            return 0.0
        return round(min(100.0, (value / max_value) * 100), 2)
