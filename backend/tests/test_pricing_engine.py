"""Tests for pricing engine.

GOAL/TRACE: GOAL-QUOT-001 | VS-QUOT-001
ac_ref: AC-QUOT-001, AC-QUOT-002, AC-QUOT-003, AC-QUOT-004
"""
import pytest
from decimal import Decimal

from app.services.pricing_engine import (
    PricingEngine, PricingConfig, PriceTier, DiscountRule,
)

engine = PricingEngine()


# ── AC-QUOT-001: 一次性采购 ──────────────────────────────

class TestOneTime:
    def test_basic_price(self):
        cfg = PricingConfig(model="one_time", base_price=Decimal("10000"))
        item = engine.calc_one_time(cfg, Decimal("3"))
        assert item.subtotal == Decimal("30000.00")
        assert item.total == Decimal("30000.00")

    def test_tiered_volume_discount(self):
        """满10万额外95折 (AC-QUOT-001)"""
        cfg = PricingConfig(
            model="one_time",
            base_price=Decimal("10000"),
            discount_rules=[DiscountRule(min_amount=Decimal("100000"), discount_percent=Decimal("5"))],
        )
        item = engine.calc_one_time(cfg, Decimal("12"))  # 120000
        assert item.subtotal == Decimal("120000.00")
        assert item.discount_percent == Decimal("5")
        assert item.discount_amount == Decimal("6000.00")
        assert item.total == Decimal("114000.00")

    def test_below_discount_threshold(self):
        cfg = PricingConfig(
            model="one_time",
            base_price=Decimal("10000"),
            discount_rules=[DiscountRule(min_amount=Decimal("100000"), discount_percent=Decimal("5"))],
        )
        item = engine.calc_one_time(cfg, Decimal("5"))  # 50000 < 100000
        assert item.discount_percent == Decimal("0")
        assert item.total == Decimal("50000.00")


# ── AC-QUOT-002: SaaS订阅 ───────────────────────────────

class TestSubscription:
    def test_tiered_user_pricing(self):
        """1-10用户500元/月, 11-50用户400元/月, 25用户 → 25*400=10000 (AC-QUOT-002)"""
        cfg = PricingConfig(
            model="subscription",
            base_price=Decimal("500"),
            tiers=[
                PriceTier(min_qty=1, max_qty=10, unit_price=Decimal("500")),
                PriceTier(min_qty=11, max_qty=50, unit_price=Decimal("400")),
            ],
            billing_cycle="monthly", cycle_months=1,
        )
        item = engine.calc_subscription(cfg, user_count=25)
        assert item.unit_price == Decimal("400")
        assert item.subtotal == Decimal("10000.00")

    def test_yearly_subscription(self):
        cfg = PricingConfig(
            model="subscription",
            base_price=Decimal("500"),
            billing_cycle="yearly", cycle_months=12,
        )
        item = engine.calc_subscription(cfg, user_count=5)
        # 5 * 500 * 12 = 30000
        assert item.subtotal == Decimal("30000.00")

    def test_single_user_tier(self):
        cfg = PricingConfig(
            model="subscription",
            base_price=Decimal("500"),
            tiers=[
                PriceTier(min_qty=1, max_qty=10, unit_price=Decimal("500")),
                PriceTier(min_qty=11, max_qty=50, unit_price=Decimal("400")),
            ],
            billing_cycle="monthly", cycle_months=1,
        )
        item = engine.calc_subscription(cfg, user_count=3)
        assert item.unit_price == Decimal("500")
        assert item.subtotal == Decimal("1500.00")


# ── AC-QUOT-003: 用量计费 ───────────────────────────────

class TestUsage:
    def test_basic_usage(self):
        cfg = PricingConfig(model="usage_based", base_price=Decimal("0.10"))
        item = engine.calc_usage(cfg, Decimal("50000"))
        assert item.subtotal == Decimal("5000.00")

    def test_usage_with_cap(self):
        """封顶金额 (AC-QUOT-003)"""
        cfg = PricingConfig(
            model="usage_based",
            base_price=Decimal("0.10"),
            cap_amount=Decimal("3000"),
        )
        item = engine.calc_usage(cfg, Decimal("50000"))  # 5000 > cap 3000
        assert item.total == Decimal("3000.00")

    def test_usage_tiered(self):
        cfg = PricingConfig(
            model="usage_based",
            base_price=Decimal("0.10"),
            tiers=[
                PriceTier(min_qty=1, max_qty=10000, unit_price=Decimal("0.10")),
                PriceTier(min_qty=10001, max_qty=None, unit_price=Decimal("0.05")),
            ],
        )
        item = engine.calc_usage(cfg, Decimal("20000"))
        assert item.unit_price == Decimal("0.05")
        assert item.subtotal == Decimal("1000.00")


# ── AC-QUOT-004: 混合模式 ───────────────────────────────

class TestHybrid:
    def test_one_time_plus_subscription(self):
        """一次性实施费 + 年费 (AC-QUOT-004)"""
        cfg = PricingConfig(
            model="hybrid",
            components=[
                PricingConfig(model="one_time", base_price=Decimal("50000")),
                PricingConfig(
                    model="subscription",
                    base_price=Decimal("2000"),
                    billing_cycle="yearly", cycle_months=12,
                ),
            ],
        )
        items = engine.calc_hybrid(cfg, [Decimal("1"), Decimal("20")])
        assert len(items) == 2
        assert items[0].total == Decimal("50000.00")  # 实施费
        assert items[1].total == Decimal("480000.00")  # 20*2000*12

    def test_hybrid_with_discounts(self):
        """混合模式下分别折扣 (AC-QUOT-004 边界条件)"""
        cfg = PricingConfig(
            model="hybrid",
            components=[
                PricingConfig(
                    model="one_time", base_price=Decimal("100000"),
                    discount_rules=[DiscountRule(min_amount=Decimal("0"), discount_percent=Decimal("10"))],
                ),
                PricingConfig(
                    model="subscription", base_price=Decimal("1000"),
                    billing_cycle="yearly", cycle_months=12,
                    discount_rules=[DiscountRule(min_amount=Decimal("0"), discount_percent=Decimal("5"))],
                ),
            ],
        )
        items = engine.calc_hybrid(cfg, [Decimal("1"), Decimal("10")])
        # one_time: 100000 * 0.9 = 90000
        assert items[0].total == Decimal("90000.00")
        # subscription: 10*1000*12 = 120000 * 0.95 = 114000
        assert items[1].total == Decimal("114000.00")


# ── calculate (aggregate + tax) ─────────────────────────

class TestCalculate:
    def test_aggregate_with_tax(self):
        cfg = PricingConfig(model="one_time", base_price=Decimal("10000"))
        item = engine.calc_one_time(cfg, Decimal("10"))
        result = engine.calculate([item], tax_rate=Decimal("6"))
        assert result.subtotal == Decimal("100000.00")
        assert result.tax_amount == Decimal("6000.00")
        assert result.total == Decimal("106000.00")

    def test_zero_tax(self):
        cfg = PricingConfig(model="one_time", base_price=Decimal("999"))
        item = engine.calc_one_time(cfg, Decimal("1"))
        result = engine.calculate([item], tax_rate=Decimal("0"))
        assert result.tax_amount == Decimal("0.00")
        assert result.total == Decimal("999.00")
