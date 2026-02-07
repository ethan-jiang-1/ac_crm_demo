"""Pricing engine for flexible billing model calculations.

GOAL/TRACE: GOAL-QUOT-001 | VS-QUOT-001
primary_us: US-QUOT-001
ac_ref: AC-QUOT-001, AC-QUOT-002, AC-QUOT-003, AC-QUOT-004
"""
from dataclasses import dataclass, field
from typing import List, Optional
from decimal import Decimal, ROUND_HALF_UP


@dataclass
class PriceTier:
    """A pricing tier (e.g., 1-10 users = 500/user, 11-50 = 400/user)."""
    min_qty: int
    max_qty: Optional[int]  # None = unlimited
    unit_price: Decimal


@dataclass
class DiscountRule:
    """Volume discount rule (e.g., total >= 100000 → 5% off)."""
    min_amount: Decimal
    discount_percent: Decimal  # e.g. 5.0 means 5%


@dataclass
class PricingConfig:
    """Configuration for a pricing calculation."""
    model: str  # one_time | subscription | usage_based | hybrid
    base_price: Decimal = Decimal("0")
    tiers: List[PriceTier] = field(default_factory=list)
    discount_rules: List[DiscountRule] = field(default_factory=list)
    # Subscription-specific
    billing_cycle: str = "monthly"  # monthly | yearly
    cycle_months: int = 1
    # Usage-specific
    cap_amount: Optional[Decimal] = None  # max charge
    # Hybrid: list of sub-configs
    components: List["PricingConfig"] = field(default_factory=list)


@dataclass
class PriceLineItem:
    """Result of a single line item calculation."""
    description: str
    quantity: Decimal
    unit_price: Decimal
    subtotal: Decimal
    discount_percent: Decimal = Decimal("0")
    discount_amount: Decimal = Decimal("0")
    total: Decimal = Decimal("0")


@dataclass
class PriceResult:
    """Full pricing calculation result."""
    items: List[PriceLineItem]
    subtotal: Decimal
    discount_amount: Decimal
    total_before_tax: Decimal
    tax_rate: Decimal
    tax_amount: Decimal
    total: Decimal


class PricingEngine:
    """Calculates prices for the four billing models.

    AC-QUOT-001: one_time with tiered volume discounts
    AC-QUOT-002: subscription with user-count tiers
    AC-QUOT-003: usage_based with tiered pricing + cap
    AC-QUOT-004: hybrid combining multiple components
    """

    def _round(self, v: Decimal) -> Decimal:
        return v.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    # ── tier lookup ─────────────────────────────────────────
    def _get_tier_price(self, tiers: List[PriceTier], qty: int, base_price: Decimal) -> Decimal:
        """Return the unit price for *qty* from the tier list.
        Falls back to *base_price* when no tier matches."""
        if not tiers:
            return base_price
        for t in sorted(tiers, key=lambda x: x.min_qty):
            if qty >= t.min_qty and (t.max_qty is None or qty <= t.max_qty):
                return t.unit_price
        return base_price

    # ── volume discount ─────────────────────────────────────
    def _apply_discount_rules(self, amount: Decimal, rules: List[DiscountRule]) -> tuple[Decimal, Decimal]:
        """Return (discount_percent, discount_amount) for the best matching rule."""
        if not rules:
            return Decimal("0"), Decimal("0")
        # pick the rule with the highest min_amount that still qualifies
        applicable = [r for r in rules if amount >= r.min_amount]
        if not applicable:
            return Decimal("0"), Decimal("0")
        best = max(applicable, key=lambda r: r.min_amount)
        disc_amt = self._round(amount * best.discount_percent / Decimal("100"))
        return best.discount_percent, disc_amt

    # ── one-time (AC-QUOT-001) ──────────────────────────────
    def calc_one_time(self, cfg: PricingConfig, quantity: Decimal) -> PriceLineItem:
        unit_price = self._get_tier_price(cfg.tiers, int(quantity), cfg.base_price)
        subtotal = self._round(quantity * unit_price)
        disc_pct, disc_amt = self._apply_discount_rules(subtotal, cfg.discount_rules)
        total = self._round(subtotal - disc_amt)
        return PriceLineItem(
            description="一次性采购",
            quantity=quantity, unit_price=unit_price,
            subtotal=subtotal, discount_percent=disc_pct,
            discount_amount=disc_amt, total=total,
        )

    # ── subscription (AC-QUOT-002) ──────────────────────────
    def calc_subscription(self, cfg: PricingConfig, user_count: int, months: Optional[int] = None) -> PriceLineItem:
        months = months or cfg.cycle_months or 1
        unit_price = self._get_tier_price(cfg.tiers, user_count, cfg.base_price)
        subtotal = self._round(Decimal(user_count) * unit_price * Decimal(months))
        disc_pct, disc_amt = self._apply_discount_rules(subtotal, cfg.discount_rules)
        total = self._round(subtotal - disc_amt)
        cycle_label = f"{months}个月" if months != 12 else "年"
        return PriceLineItem(
            description=f"SaaS订阅({cycle_label}, {user_count}用户)",
            quantity=Decimal(user_count), unit_price=unit_price,
            subtotal=subtotal, discount_percent=disc_pct,
            discount_amount=disc_amt, total=total,
        )

    # ── usage-based (AC-QUOT-003) ───────────────────────────
    def calc_usage(self, cfg: PricingConfig, usage_qty: Decimal) -> PriceLineItem:
        unit_price = self._get_tier_price(cfg.tiers, int(usage_qty), cfg.base_price)
        subtotal = self._round(usage_qty * unit_price)
        if cfg.cap_amount is not None and subtotal > cfg.cap_amount:
            subtotal = cfg.cap_amount
        disc_pct, disc_amt = self._apply_discount_rules(subtotal, cfg.discount_rules)
        total = self._round(subtotal - disc_amt)
        return PriceLineItem(
            description="用量计费",
            quantity=usage_qty, unit_price=unit_price,
            subtotal=subtotal, discount_percent=disc_pct,
            discount_amount=disc_amt, total=total,
        )

    # ── hybrid (AC-QUOT-004) ────────────────────────────────
    def calc_hybrid(self, cfg: PricingConfig, quantities: List[Decimal]) -> List[PriceLineItem]:
        """Calculate each component of a hybrid config.
        *quantities* maps 1:1 to cfg.components."""
        results = []
        for i, comp in enumerate(cfg.components):
            qty = quantities[i] if i < len(quantities) else Decimal("1")
            if comp.model == "one_time":
                results.append(self.calc_one_time(comp, qty))
            elif comp.model == "subscription":
                results.append(self.calc_subscription(comp, int(qty)))
            elif comp.model == "usage_based":
                results.append(self.calc_usage(comp, qty))
        return results

    # ── full quote calculation ──────────────────────────────
    def calculate(self, items: List[PriceLineItem], tax_rate: Decimal = Decimal("0")) -> PriceResult:
        """Aggregate line items into a full PriceResult with tax."""
        subtotal = sum((it.subtotal for it in items), Decimal("0"))
        discount_amount = sum((it.discount_amount for it in items), Decimal("0"))
        total_before_tax = sum((it.total for it in items), Decimal("0"))
        tax_amount = self._round(total_before_tax * tax_rate / Decimal("100"))
        total = self._round(total_before_tax + tax_amount)
        return PriceResult(
            items=items,
            subtotal=self._round(subtotal),
            discount_amount=self._round(discount_amount),
            total_before_tax=self._round(total_before_tax),
            tax_rate=tax_rate,
            tax_amount=tax_amount,
            total=total,
        )
