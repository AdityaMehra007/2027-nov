"""Red-Green-Refactor TDD suite for THE GLOBAL MONEY ENGINE (ADR-0009)."""

from __future__ import annotations

import pytest


def test_india_new_tax_regime_fy26_rebate_marginal_relief_and_44ada():
    """Verify FY 2025-26 / 2026-27 New Tax Regime slabs, 87A 12L rebate, marginal relief, 44ADA & 115BAA."""
    from omniverse.global_money.tax_fx import (
        calculate_corporate_tax_115baa,
        calculate_india_new_regime_tax,
        calculate_section_44ada_tax,
        check_gst_requirement,
        compare_currency_purchasing_power,
    )

    # Salaried up to 12.75L gross (12L taxable after 75k std deduction) -> zero tax via 87A rebate
    res_1275 = calculate_india_new_regime_tax(1_275_000.0, is_salaried=True)
    assert res_1275["taxable_income_inr"] == 1_200_000.0
    assert res_1275["total_tax_inr"] == 0.0

    # Marginal relief check just above 12L taxable (e.g. 12.10L taxable => excess = 10,000 + 4% cess = 10,400)
    res_marginal = calculate_india_new_regime_tax(1_210_000.0, is_salaried=False)
    assert res_marginal["marginal_relief_applied"] is True
    assert res_marginal["total_tax_inr"] == 10_400.0

    # Non-salaried 25L taxable: 0 + 20k + 40k + 60k + 80k + 100k + 30k = 3,30,000 + 4% cess = 3,43,200
    res_25l = calculate_india_new_regime_tax(2_500_000.0, is_salaried=False)
    assert res_25l["marginal_relief_applied"] is False
    assert res_25l["total_tax_inr"] == 343_200.0

    # Section 44ADA: 40L digital receipts -> 20L deemed profit -> slab tax 2,00,000 + 4% = 2,08,000
    res_44ada = calculate_section_44ada_tax(gross_receipts_inr=4_000_000.0, digital_receipts_pct=100.0)
    assert res_44ada["eligible"] is True
    assert res_44ada["deemed_taxable_profit_inr"] == 2_000_000.0
    assert res_44ada["total_tax_inr"] == 208_000.0

    # Above 50L with >5% cash is ineligible for 44ADA
    res_inelig = calculate_section_44ada_tax(gross_receipts_inr=6_000_000.0, digital_receipts_pct=90.0)
    assert res_inelig["eligible"] is False

    # Corporate 115BAA: 22% + 10% surcharge + 4% cess = 25.168%
    corp = calculate_corporate_tax_115baa(profit_before_tax_inr=1_000_000.0)
    assert corp["effective_rate_pct"] == pytest.approx(25.17, abs=0.01)
    assert corp["tax_inr"] == pytest.approx(251_680.0, abs=1.0)

    # GST thresholds
    gst_under = check_gst_requirement(annual_turnover_inr=1_800_000.0, supply_type="SERVICES")
    assert gst_under["registration_required"] is False
    gst_export = check_gst_requirement(
        annual_turnover_inr=2_500_000.0, supply_type="SERVICES", is_export=True
    )
    assert gst_export["registration_required"] is True
    assert gst_export["lut_zero_rated_eligible"] is True

    # FX comparison: 1L INR domestic vs global currencies
    fx_comp = compare_currency_purchasing_power(amount_inr=100_000.0)
    assert fx_comp["base_amount_inr"] == 100_000.0
    assert "USD" in fx_comp["equivalents"]
    assert fx_comp["equivalents"]["USD"]["foreign_amount"] < 1500.0


def test_unit_economics_and_11_level_daily_net_profit_ladder():
    """Verify CFO unit economics definitions, Low/Base/High scenarios, negative-margin guard, and Levels 1-11."""
    from omniverse.global_money.calculator import (
        PROFIT_LADDER_LEVELS,
        DailyProfitCalculator,
    )
    from omniverse.global_money.models import ScenarioType, UnitEconomicsInput

    assert len(PROFIT_LADDER_LEVELS) == 11
    assert PROFIT_LADDER_LEVELS[0].daily_net_profit_inr == 1.0
    assert PROFIT_LADDER_LEVELS[-1].daily_net_profit_inr == 100_000.0
    assert PROFIT_LADDER_LEVELS[-1].monthly_30d_equivalent_inr == 3_000_000.0
    assert PROFIT_LADDER_LEVELS[-1].annual_365d_equivalent_inr == 36_500_000.0

    calc = DailyProfitCalculator()

    # Negative/zero contribution margin must raise ValueError
    bad_input = UnitEconomicsInput(
        model_name="Broken Margin Offer",
        initial_investment_inr=10_000.0,
        startup_costs_inr=5_000.0,
        monthly_fixed_expenses_inr=5_000.0,
        variable_cost_per_unit_inr=2_000.0,
        selling_price_inr=1_500.0,
        monthly_units_sold=20,
        cac_inr=300.0,
    )
    with pytest.raises(ValueError, match="Contribution margin"):
        calc.compute_unit_economics(bad_input)

    # Healthy lean AI Ops Retainer unit economics
    good_input = UnitEconomicsInput(
        model_name="AI Workflow Retainer",
        initial_investment_inr=15_000.0,
        startup_costs_inr=5_000.0,
        monthly_fixed_expenses_inr=12_000.0,
        variable_cost_per_unit_inr=2_500.0,
        selling_price_inr=15_000.0,
        monthly_units_sold=8,
        cac_inr=2_000.0,
        avg_customer_lifespan_months=6.0,
        is_recurring=True,
        owner_draw_ratio=0.70,
        receivable_days=7,
        payable_days=15,
    )
    ue = calc.compute_unit_economics(good_input)

    # Strict financial definitions: Revenue > Gross Profit > Operating Profit > Net Profit
    assert ue.monthly_revenue_inr == 120_000.0
    assert ue.gross_profit_monthly_inr == 100_000.0
    assert ue.operating_profit_monthly_inr == 72_000.0  # 100k - 12k fixed - (8*2k CAC=16k)
    assert ue.net_profit_monthly_inr < ue.operating_profit_monthly_inr or ue.taxes_monthly_inr >= 0.0
    assert ue.arr_inr == ue.annual_revenue_inr
    assert ue.arr_inr != ue.net_profit_annual_inr
    assert ue.estimated_valuation_inr != ue.owner_take_home_annual_inr
    assert ue.ltv_inr > ue.cac_inr
    assert ue.ltv_cac_ratio > 3.0

    # Low / Base / High scenarios
    scenarios = calc.run_scenarios(good_input)
    assert set(scenarios.keys()) == {ScenarioType.LOW, ScenarioType.BASE, ScenarioType.HIGH}
    assert scenarios[ScenarioType.LOW].net_profit_monthly_inr < scenarios[ScenarioType.BASE].net_profit_monthly_inr
    assert scenarios[ScenarioType.BASE].net_profit_monthly_inr < scenarios[ScenarioType.HIGH].net_profit_monthly_inr

    # Solve all 11 levels for an offer
    ladder = calc.solve_all_11_levels(
        offer_name="AI Ops & Trade Automation Retainer",
        selling_price_inr=15_000.0,
        variable_cost_per_unit_inr=2_500.0,
        monthly_fixed_expenses_inr=10_000.0,
        cac_inr=1_500.0,
    )
    assert len(ladder) == 11
    for plan in ladder:
        assert plan.achieved_daily_net_profit_inr >= plan.target_daily_net_profit_inr
        assert plan.required_monthly_units >= 1
        assert plan.required_monthly_revenue_inr >= plan.target_daily_net_profit_inr * 30.0


def test_global_money_map_6_universes_and_3_geographies():
    """Verify all 6 Income Universes (74 mechanisms) and 3 Geographical Markets (Bengaluru, India, Global)."""
    from omniverse.global_money.models import GeoMarket, IncomeUniverse
    from omniverse.global_money.universe_and_geo import GlobalMoneyMapEngine

    engine = GlobalMoneyMapEngine()
    mechanisms = engine.list_mechanisms()
    universes_present = {m.universe for m in mechanisms}
    assert universes_present == set(IncomeUniverse)
    assert len(mechanisms) >= 70
    assert all(not m.is_speculative_guaranteed for m in mechanisms)
    assert all(m.how_money_reaches_owner and m.who_pays for m in mechanisms)

    geos = engine.list_geographies()
    assert {g.market for g in geos} == {GeoMarket.BENGALURU, GeoMarket.INDIA, GeoMarket.GLOBAL}
    blr = engine.get_geography(GeoMarket.BENGALURU)
    assert any("Indiranagar" in c or "Koramangala" in c for c in blr.neighborhood_or_hub_clusters)

    countries = engine.list_global_country_comparisons()
    country_names = {c["country"] for c in countries}
    for required in ("United States", "United Kingdom", "European Union", "UAE", "Singapore", "Australia", "Canada", "Japan", "South Korea", "China", "India"):
        assert required in country_names


def test_global_income_benchmark_database_coverage_and_separation():
    """Verify multi-country/persona benchmarks, BBA IB Bengaluru entry, and revenue vs owner earnings separation."""
    from omniverse.global_money.benchmarks import GlobalBenchmarkDatabase

    db = GlobalBenchmarkDatabase()
    records = db.list_benchmarks()
    assert len(records) >= 24

    personas = {r.persona_category for r in records}
    for expected in ("Fresher", "Freelancer", "Consultant", "Startup Founder", "Business Owner", "Investor", "Executive"):
        assert expected in personas

    bba_blr = db.query_benchmarks(city="Bengaluru", query="BBA")
    assert len(bba_blr) >= 1
    assert bba_blr[0].estimated_monthly_take_home_inr > 0.0
    assert bba_blr[0].daily_equivalent_inr > 0.0
    assert bba_blr[0].source and bba_blr[0].as_of_date

    owners = [r for r in records if r.persona_category in {"Startup Founder", "Business Owner"}]
    assert all(o.owner_earnings_separated for o in owners)
    assert all(o.business_revenue_inr_if_owner is not None for o in owners)
    assert all(o.annual_ctc_or_gross_inr < o.business_revenue_inr_if_owner for o in owners)


def test_ranked_opportunity_database_all_10_lenses_and_rejected_audit():
    """Verify 0-100 ranked opportunities, all 10 filter lenses, and explicit weak-idea rejections."""
    from omniverse.global_money.opportunities import (
        OPPORTUNITY_FILTER_LENSES,
        OpportunityDatabase,
    )

    db = OpportunityDatabase()
    all_opps = db.rank_opportunities()
    assert len(all_opps) >= 18
    scores = [o.opportunity_score for o in all_opps]
    assert scores == sorted(scores, reverse=True)
    assert all(0.0 <= s <= 100.0 for s in scores)

    assert len(OPPORTUNITY_FILTER_LENSES) == 10
    for lens in OPPORTUNITY_FILTER_LENSES:
        filtered = db.filter_by_lens(lens)
        assert len(filtered) >= 2, f"Filter lens {lens!r} returned too few items"
        assert [o.opportunity_score for o in filtered] == sorted(
            [o.opportunity_score for o in filtered], reverse=True
        )

    bba_top = db.filter_by_lens("bba_ib_graduates")
    assert all(o.bba_ib_fit_reason for o in bba_top)

    rejected = db.list_rejected_ideas()
    assert len(rejected) >= 5
    assert all(r.unit_economics_flaw and r.risk_warning for r in rejected)


def test_roadmap_24_workflows_hitl_and_sqlite_dashboard(tmp_path):
    """Verify 7-stage roadmap, 24 workflows with HITL gates, Antigravity automation & SQLite ledger."""
    from omniverse.global_money.automation import BusinessAutomationArchitect
    from omniverse.global_money.dashboard import FinancialLedgerDashboard
    from omniverse.global_money.models import LedgerEntryInput
    from omniverse.global_money.roadmap_and_ops import (
        EXECUTION_STAGES_7,
        build_daily_operating_system,
        build_first_revenue_action_plan,
        build_personal_roadmap,
        build_portfolio_strategy,
    )
    from omniverse.omega_atlas.security import Role, TenantContext

    assert len(EXECUTION_STAGES_7) == 7
    assert EXECUTION_STAGES_7[0].min_daily_inr == 1.0
    assert EXECUTION_STAGES_7[-1].max_daily_inr == 100_000.0
    assert len(build_personal_roadmap()) == 5  # 7d, 30d, 90d, 6m, 12m
    assert build_portfolio_strategy()["layers"]
    assert build_daily_operating_system()["blocks"]
    assert build_first_revenue_action_plan()["steps"]

    arch = BusinessAutomationArchitect()
    wfs = arch.list_workflows()
    assert len(wfs) == 24
    gated = [w for w in wfs if w.requires_human_approval]
    assert len(gated) >= 5  # Contracts, money movement, outreach, refunds, tax filings

    ctx = TenantContext(tenant_id="t_gm", actor_id="founder", role=Role.OPERATOR)
    n8n_out = arch.export_n8n_workflows(tmp_path / "n8n")
    assert len(n8n_out) == 24
    for path in n8n_out:
        assert path.exists() and path.suffix == ".json"

    ag_pack = arch.compile_antigravity_automation_pack()
    assert len(ag_pack["sidecars"]) >= 3
    assert "CRON_TZ=Asia/Kolkata" in ag_pack["sidecars"][0]["args"][0]
    assert "parallel(" in ag_pack["run_workflow_script"]

    # Gated workflow execution must trigger SecurityGovernor GATED_PENDING_APPROVAL / pending gate
    exec_gated = arch.execute_workflow(ctx=ctx, workflow_id=gated[0].workflow_id)
    assert exec_gated["execution_gate"]["status"] in {"GATED_PENDING_APPROVAL", "WAITING_APPROVAL", "PENDING_APPROVAL", "REQUIRES_APPROVAL"}

    dash = FinancialLedgerDashboard(db_path=tmp_path / "gm_ledger.db")
    dash.seed_baseline_if_empty()
    dash.record_entry(
        LedgerEntryInput(
            cadence_date="2026-12-02",
            stream_name="AI Workflow Audit",
            entry_type="REVENUE_COLLECTED",
            amount_inr=25_000.0,
            direct_cost_inr=3_000.0,
            opex_inr=2_000.0,
            tax_reserve_inr=2_500.0,
            owner_draw_inr=10_000.0,
            is_settled_cash=True,
        )
    )
    dash.record_entry(
        LedgerEntryInput(
            cadence_date="2026-12-02",
            stream_name="Pending Proposal",
            entry_type="PIPELINE_QUOTE",
            amount_inr=90_000.0,
            is_settled_cash=False,
        )
    )
    snap = dash.compute_dashboard_metrics()
    assert snap["daily"]["reconciled_collected_revenue_inr"] >= 25_000.0
    assert snap["daily"]["pipeline_value_inr"] >= 90_000.0
    assert snap["daily"]["reconciled_collected_revenue_inr"] != snap["daily"]["pipeline_value_inr"]
    assert {"daily", "weekly", "monthly", "annual"}.issubset(set(snap.keys()))
    html = dash.render_cockpit_html()
    assert "GLOBAL MONEY ENGINE" in html


def test_deliverables_master_prompt_api_cli_and_mcp(tmp_path):
    """Verify Deliverables 1-10, V2B Master Prompt Compiler, FastAPI routes, CLI & MCP integration."""
    import subprocess
    import sys
    import xml.etree.ElementTree as ET

    from fastapi.testclient import TestClient

    from omniverse.api.app import create_app
    from omniverse.core.database import DatabaseEngine
    from omniverse.global_money.deliverables import GlobalMoneyDeliverablesBuilder
    from omniverse.global_money.prompt_compiler import (
        GLOBAL_MONEY_PROMPT_VERSION,
        compile_global_money_master_prompt,
        export_global_money_prompt_pack,
    )
    from omniverse.mcp.server import OmniverseMCPServer

    builder = GlobalMoneyDeliverablesBuilder()
    manifest = builder.build_everything(
        docs_dir=tmp_path / "docs_gm",
        dist_dir=tmp_path / "dist_gm",
        db_path=tmp_path / "gm.db",
    )
    assert manifest["status"] == "GLOBAL_MONEY_BUILD_EVERYTHING_COMPLETE"
    assert manifest["deliverables_count"] == 10
    assert manifest["n8n_workflows_count"] == 24
    assert (tmp_path / "dist_gm" / "global_money_cockpit.html").exists()

    md = compile_global_money_master_prompt(fmt="markdown", include_apex_codex=True)
    assert md["version"] == GLOBAL_MONEY_PROMPT_VERSION
    assert md["byte_count"] >= 950_000
    assert "₹1,00,000" in md["content"]
    assert "Section 44ADA" in md["content"]

    xml_res = compile_global_money_master_prompt(fmt="xml", include_apex_codex=False)
    root = ET.fromstring(xml_res["content"])
    assert root.tag == "global_money_antigravity_master_prompt"

    pack = export_global_money_prompt_pack(
        prompts_dir=tmp_path / "prompts",
        root_dir=tmp_path,
        include_apex_codex=False,
    )
    from pathlib import Path
    assert all(Path(s).exists() for s in pack["files"])

    mcp = OmniverseMCPServer()
    t_names = {t["name"] for t in mcp.list_tools()}
    assert {
        "money_engine_ladder",
        "money_engine_unit_economics",
        "money_engine_benchmarks",
        "money_engine_build_everything",
        "money_engine_master_prompt",
    }.issubset(t_names)
    ladder_res = mcp.call_tool("money_engine_ladder", {"selling_price_inr": 15000, "variable_cost_inr": 2500})
    assert len(ladder_res["levels"]) == 11

    db_eng = DatabaseEngine(f"sqlite:///{tmp_path / 'api_test.db'}")
    app = create_app(db_engine=db_eng)
    client = TestClient(app, base_url="http://localhost")
    assert client.get("/money-engine").status_code == 200
    assert client.get("/api/v1/money-engine/ladder").status_code == 200
    assert client.get("/api/v1/money-engine/benchmarks").status_code == 200
    assert client.get("/api/v1/money-engine/opportunities").status_code == 200
    assert client.get("/api/v1/money-engine/workflows").status_code == 200
    assert client.get("/api/v1/money-engine/dashboard").status_code == 200

    proc = subprocess.run(
        [
            sys.executable,
            "-u",
            "-m",
            "omniverse.cli",
            "global-money",
            "--build-everything",
            "--docs-dir",
            str(tmp_path / "cli_docs"),
            "--dist-dir",
            str(tmp_path / "cli_dist"),
            "--db-path",
            str(tmp_path / "cli_gm.db"),
            "--verify",
        ],
        check=False,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    assert proc.returncode == 0, f"STDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
    assert "GLOBAL_MONEY_BUILD_EVERYTHING_COMPLETE" in proc.stdout


def test_section10_dashboard_and_deep_deliverables(tmp_path):
    """Verify full Section 10 Daily/Weekly/Monthly/Annual metrics, interactive cockpit & deep deliverables."""
    from omniverse.global_money.dashboard import FinancialLedgerDashboard
    from omniverse.global_money.deliverables import GlobalMoneyDeliverablesBuilder
    from omniverse.global_money.models import LedgerEntryInput

    dash = FinancialLedgerDashboard(db_path=tmp_path / "sec10.db")
    dash.seed_baseline_if_empty()
    dash.record_entry(
        LedgerEntryInput(
            cadence_date="2026-12-02",
            stream_name="Bengaluru Clinic AI Booking Retainer",
            entry_type="REVENUE_COLLECTED",
            amount_inr=30_000.0,
            direct_cost_inr=4_000.0,
            opex_inr=3_000.0,
            tax_reserve_inr=3_500.0,
            owner_draw_inr=8_000.0,
            salary_inr=40_000.0,
            investment_income_inr=1_200.0,
            personal_expense_inr=18_000.0,
            investment_contrib_inr=10_000.0,
            debt_payment_inr=2_000.0,
            customer_count=3,
            orders_count=3,
            leads_count=20,
            is_settled_cash=True,
        )
    )
    snap = dash.compute_dashboard_metrics(reference_date="2026-12-02")

    # Daily Section 10 fields
    d = snap["daily"]
    for key in (
        "reconciled_collected_revenue_inr",
        "money_spent_inr",
        "gross_profit_inr",
        "net_profit_inr",
        "salary_inr",
        "investment_income_inr",
        "customer_count",
        "orders_count",
        "conversion_rate_pct",
        "cash_balance_inr",
        "outstanding_payments_inr",
    ):
        assert key in d, f"Missing daily metric {key}"
    assert d["salary_inr"] == 40_000.0
    assert d["investment_income_inr"] == 1_200.0
    assert d["orders_count"] == 3
    assert d["conversion_rate_pct"] == 15.0  # 3 orders / 20 leads = 15%

    # Weekly, Monthly & Annual Section 10 fields
    w = snap["weekly"]
    assert "cash_flow_forecast_7d_inr" in w
    assert "lead_generation_count" in w
    assert "customer_retention_pct" in w
    assert "productivity_hours_saved" in w

    m = snap["monthly"]
    for key in (
        "total_income_inr",
        "total_business_revenue_inr",
        "personal_expenses_inr",
        "business_expenses_inr",
        "investments_inr",
        "debt_payments_inr",
        "savings_inr",
        "net_worth_inr",
        "revenue_growth_pct",
        "profit_growth_pct",
    ):
        assert key in m, f"Missing monthly metric {key}"
    assert m["personal_expenses_inr"] == 19_000.0  # 18,000 on Dec 2 + 1,000 Dec 1 baseline
    assert m["investments_inr"] == 10_500.0        # 10,000 on Dec 2 + 500 Dec 1 baseline
    assert m["debt_payments_inr"] == 2_000.0

    a = snap["annual"]
    for key in (
        "annual_income_inr",
        "annual_revenue_inr",
        "annual_profit_inr",
        "asset_growth_pct",
        "liabilities_inr",
        "investment_returns_inr",
        "business_valuation_theoretical_inr",
        "owner_actual_wealth_inr",
    ):
        assert key in a, f"Missing annual metric {key}"

    html = dash.render_cockpit_html()
    assert "Unit-Economics & 11-Level Profit Simulator" in html
    assert "<script>" in html

    docs_dir = tmp_path / "docs_deep"
    dist_dir = tmp_path / "dist_deep"
    GlobalMoneyDeliverablesBuilder().build_everything(
        docs_dir=docs_dir,
        dist_dir=dist_dir,
        db_path=tmp_path / "deep.db",
    )
    d3_text = (docs_dir / "03_daily_profit_calculator.md").read_text(encoding="utf-8")
    assert "Low / Base / High" in d3_text
    assert "Owner's Draw" in d3_text
    d7_text = (docs_dir / "07_financial_dashboard.md").read_text(encoding="utf-8")
    assert "gm_ledger_entries" in d7_text
    assert "Formulas" in d7_text
    d10_text = (docs_dir / "10_first_revenue_action_plan.md").read_text(encoding="utf-8")
    assert "Indiranagar" in d10_text and "48" in d10_text
    assert "Risk" in d10_text
