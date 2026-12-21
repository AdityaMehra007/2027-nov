"""Tests for the Million/Billion/Trillion-Dollar Global Industries Portfolio Engine."""

from __future__ import annotations

from decimal import Decimal

import pytest

from omniverse.global_money.industries_empire import (
    GlobalIndustriesEngine,
    IndustryTier,
)


def test_industries_catalog_covers_all_tiers_and_12_sectors() -> None:
    engine = GlobalIndustriesEngine()
    portfolio = engine.build_portfolio_summary()

    assert portfolio["industry_count"] == 12
    tiers = {ind.tier for ind in portfolio["industries"]}
    assert IndustryTier.MILLION_NICHE in tiers
    assert IndustryTier.BILLION_SCALE in tiers
    assert IndustryTier.TRILLION_INFRASTRUCTURE in tiers
    assert portfolio["total_theoretical_tam_usd_b"] > Decimal("10000.00")
    assert portfolio["reconciled_collected_revenue_usd"] == Decimal("0.00")
    assert portfolio["gate_status"] == "GATED_PENDING_APPROVAL"


def test_generate_antigravity_build_blueprint_for_industry() -> None:
    engine = GlobalIndustriesEngine()
    bp = engine.generate_build_blueprint("IND-01")

    assert bp["industry_id"] == "IND-01"
    assert bp["stack"]
    assert bp["verification_gates"]
    assert bp["reconciled_collected_revenue_usd"] == Decimal("0.00")
    assert bp["gate_status"] == "GATED_PENDING_APPROVAL"


def test_unknown_industry_raises_key_error() -> None:
    engine = GlobalIndustriesEngine()
    with pytest.raises(KeyError, match="Unknown industry_id"):
        engine.generate_build_blueprint("IND-999")
