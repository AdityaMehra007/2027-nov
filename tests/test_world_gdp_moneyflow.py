"""Tests for the integrated World GDP, Global Money Flow, Accounting & Business Engine."""

from __future__ import annotations

from decimal import Decimal

import pytest

from omniverse.global_money.world_gdp_moneyflow import (
    AccountingEntry,
    DoubleEntryLedger,
    EconomicBlocGDP,
    MacroBusinessStressScenario,
    MoneyFlowCorridor,
    WorldGDPMoneyFlowEngine,
)


def test_world_gdp_expenditure_identity_and_totals() -> None:
    engine = WorldGDPMoneyFlowEngine()
    summary = engine.compute_world_gdp_summary()

    assert len(summary["blocs"]) == 8
    assert summary["total_world_gdp_usd_t"] > Decimal("100.00")
    for bloc in summary["blocs"]:
        expected = (
            bloc.consumption_usd_t
            + bloc.investment_usd_t
            + bloc.government_usd_t
            + (bloc.exports_usd_t - bloc.imports_usd_t)
        )
        assert bloc.gdp_usd_t == expected


def test_money_velocity_and_corridor_settlement_gating() -> None:
    engine = WorldGDPMoneyFlowEngine()
    bloc = EconomicBlocGDP(
        bloc_id="SOUTH_ASIA_INDIA",
        name="India & South Asia",
        consumption_usd_t=Decimal("2.90"),
        investment_usd_t=Decimal("1.50"),
        government_usd_t=Decimal("0.55"),
        exports_usd_t=Decimal("0.90"),
        imports_usd_t=Decimal("1.00"),
        broad_money_m2_usd_t=Decimal("3.20"),
        real_growth_pct=Decimal("6.50"),
    )
    velocity = engine.compute_money_velocity(bloc)
    assert velocity == (bloc.gdp_usd_t / bloc.broad_money_m2_usd_t).quantize(Decimal("0.0001"))

    corridor = MoneyFlowCorridor(
        corridor_id="US-IN-LUT",
        source_bloc="NORTH_AMERICA",
        target_bloc="SOUTH_ASIA_INDIA",
        rail="SWIFT_ISO20022_EFIRC",
        annual_volume_usd_b=Decimal("145.00"),
        avg_fee_bps=Decimal("18.00"),
        settlement_hours=Decimal("4.0"),
    )
    fx_quote = engine.simulate_cross_border_flow(corridor, amount_usd=Decimal("100000.00"))
    assert fx_quote["gate_status"] == "GATED_PENDING_APPROVAL"
    assert fx_quote["reconciled_collected_revenue_usd"] == Decimal("0.00")
    assert fx_quote["pipeline_value_usd"] == Decimal("100000.00")
    assert fx_quote["net_after_fee_usd"] < Decimal("100000.00")


def test_double_entry_ledger_conservation_and_cash_isolation() -> None:
    ledger = DoubleEntryLedger()
    ledger.post_balanced_transaction(
        txn_id="TXN-001",
        description="B2B SaaS invoice issued (pipeline/AR, not yet settled cash)",
        debits=[AccountingEntry("Accounts Receivable", "ASSET", Decimal("5000.00"))],
        credits=[AccountingEntry("Deferred Pipeline Revenue", "LIABILITY", Decimal("5000.00"))],
        is_settled_cash=False,
    )
    ledger.post_balanced_transaction(
        txn_id="TXN-002",
        description="Cash settlement collected via UPI/FEMA e-FIRC",
        debits=[AccountingEntry("Cash and Bank", "ASSET", Decimal("2000.00"))],
        credits=[AccountingEntry("Reconciled Collected Revenue", "REVENUE", Decimal("2000.00"))],
        is_settled_cash=True,
    )

    tb = ledger.trial_balance()
    assert tb["total_debits"] == tb["total_credits"] == Decimal("7000.00")
    assert tb["balanced"] is True
    assert tb["reconciled_collected_revenue"] == Decimal("2000.00")
    assert tb["pipeline_value"] == Decimal("5000.00")


def test_double_entry_ledger_rejects_unbalanced_entries() -> None:
    ledger = DoubleEntryLedger()
    with pytest.raises(ValueError, match="unbalanced"):
        ledger.post_balanced_transaction(
            txn_id="BAD-001",
            description="Broken entry",
            debits=[AccountingEntry("Cash and Bank", "ASSET", Decimal("100.00"))],
            credits=[AccountingEntry("Reconciled Collected Revenue", "REVENUE", Decimal("99.00"))],
            is_settled_cash=True,
        )


def test_macro_to_business_stress_simulation() -> None:
    engine = WorldGDPMoneyFlowEngine()
    scenario = MacroBusinessStressScenario(
        name="Rate Hike + DSO Shock",
        base_revenue_usd=Decimal("1000000.00"),
        cogs_pct=Decimal("0.20"),
        opex_usd=Decimal("400000.00"),
        base_dso_days=Decimal(30),
        dso_shock_days=Decimal(15),
        gdp_growth_delta_pct=Decimal("-1.50"),
        fx_shock_pct=Decimal("2.00"),
    )
    result = engine.run_macro_business_stress(scenario)
    assert result["stressed_revenue_usd"] < scenario.base_revenue_usd
    assert result["working_capital_locked_usd"] > Decimal("0.00")
    assert result["gate_status"] == "GATED_PENDING_APPROVAL"
    assert result["reconciled_collected_revenue_usd"] == Decimal("0.00")
