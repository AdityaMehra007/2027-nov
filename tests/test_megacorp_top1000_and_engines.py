"""Red-Green TDD suite for Sovereign Megacorp-OS: Top 1,000 Global Companies,
Governments/Regulations/Markets, Global Wealth Engines, Shark Tank & VC Evaluators.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from omniverse.megacorp import (
    GLOBAL_JURISDICTIONS,
    TOP_1000_COMPANIES,
    RegulatoryMarketEngine,
    SharkTankInvestorPanel,
    SovereignMegacorpOS,
    WealthMonetizationEngine,
    get_company_profile,
    search_top1000,
)


def test_top_1000_companies_complete_past_present_future_coverage():
    """Verify exact 1,000-company matrix across 20 sectors with Past/Present/Future blueprints."""
    assert len(TOP_1000_COMPANIES) == 1000

    ranks = [c.rank for c in TOP_1000_COMPANIES]
    names = [c.company_name for c in TOP_1000_COMPANIES]
    sectors = {c.sector for c in TOP_1000_COMPANIES}

    assert ranks == list(range(1, 1001))
    assert len(set(names)) == 1000
    assert len(sectors) == 20

    # Sample iconic global flagships across sectors
    top_names = set(names)
    for required in ("NVIDIA", "Microsoft", "Apple", "Alphabet", "Amazon", "TSMC", "ASML", "Stripe", "OpenAI", "Reliance Industries", "TCS", "Berkshire Hathaway"):
        assert required in top_names, f"Missing flagship {required}"

    # Verify Past, Present, Future vectors populated for every single one of 1,000 companies
    for c in TOP_1000_COMPANIES:
        assert len(c.has_built_past) >= 10
        assert len(c.is_building_present) >= 10
        assert len(c.will_build_future) >= 10
        assert 0.0 < c.gross_margin_pct <= 100.0
        assert len(c.monetization_mechanism) >= 5

    # Out-of-bounds rank raises KeyError explicitly
    with pytest.raises(KeyError):
        get_company_profile(0)
    with pytest.raises(KeyError):
        get_company_profile(1001)

    ai_matches = search_top1000(query="NVIDIA")
    assert len(ai_matches) >= 1 and ai_matches[0].company_name == "NVIDIA"


def test_governments_rules_and_market_regimes_engine():
    """Verify multi-jurisdiction compliance checks, tax/AI rules, and macro market integration."""
    assert len(GLOBAL_JURISDICTIONS) >= 8
    engine = RegulatoryMarketEngine()

    check = engine.evaluate_compliance(
        jurisdictions=["US", "INDIA", "EU"],
        handles_personal_data=True,
        deploys_autonomous_ai=True,
        cross_border_transfer_usd=25000.0,
    )
    assert check["jurisdictions_checked"] == 3
    assert len(check["mandatory_controls"]) >= 5
    assert check["requires_security_governor_signoff"] is True
    assert "macro_environment" in check
    assert len(check["market_quotes"]) >= 7


def test_global_wealth_and_monetization_engine():
    """Verify money-making models, unit economics, ROIC vs WACC spread, and revenue segregation."""
    wealth = WealthMonetizationEngine()
    models = wealth.list_global_wealth_archetypes()
    assert len(models) >= 12
    assert len(wealth.catalog_50_models()) >= 50

    sim = wealth.simulate_wealth_engine(
        archetype_code="AI_SAAS_COMPOUNDER",
        monthly_customers=200,
        arpu_usd=499.0,
        gross_margin_pct=82.0,
        cac_usd=600.0,
        monthly_churn_rate=0.02,
        reconciled_cash_usd=185000.0,
        pipeline_value_usd=620000.0,
        roic_pct=34.0,
        wacc_pct=10.5,
    )
    assert sim["reconciled_collected_revenue_usd"] == 185000.0
    assert sim["pipeline_value_usd"] == 620000.0
    assert sim["eva_spread_pct"] == pytest.approx(23.5)
    assert sim["ltv_cac_ratio"] > 10.0
    assert sim["verdict"] == "COMPOUNDING_VALUE_CREATOR"


def test_shark_tank_and_institutional_investor_panel():
    """Verify Shark Tank / VC / PE evaluators, trap detection, and Air-Gapped Security Governor gating."""
    panel = SharkTankInvestorPanel()
    assert len(panel.list_investors()) >= 8

    # Evaluate a predatory royalty + lowball equity pitch
    eval_res = panel.evaluate_pitch(
        company_name="Aether Commerce AI",
        ask_usd=500000.0,
        offered_equity_pct=10.0,
        trailing_12m_revenue_usd=1200000.0,
        growth_rate_yoy_pct=140.0,
        gross_margin_pct=78.0,
        net_margin_pct=22.0,
        proprietary_moat=True,
        royalty_per_unit_pct=7.5,
    )
    assert eval_res["implied_post_money_usd"] == pytest.approx(5_000_000.0)
    assert eval_res["shark_readiness_score"] >= 70.0
    assert len(eval_res["investor_verdicts"]) >= 8
    assert eval_res["trap_warnings"], "Should flag perpetuity royalty drag"
    assert eval_res["status"] == "GATED_PENDING_APPROVAL"
    assert eval_res["approval_request_id"] is not None

    # Cryptographic sign-off releases deal close cleanly
    sig = panel.governor.generate_signature(eval_res["approval_request_id"], "test-deal-secret")
    closed = panel.evaluate_pitch(
        company_name="Aether Commerce AI",
        ask_usd=500000.0,
        offered_equity_pct=10.0,
        trailing_12m_revenue_usd=1200000.0,
        growth_rate_yoy_pct=140.0,
        gross_margin_pct=78.0,
        net_margin_pct=22.0,
        proprietary_moat=True,
        approval_request_id=eval_res["approval_request_id"],
        approval_signature=sig,
        governor_secret="test-deal-secret",
    )
    assert closed["status"] == "APPROVED_FOR_TERM_SHEET"


def test_sovereign_megacorp_os_synthesizes_and_exports_charter(tmp_path: Path):
    """Verify full Megacorp synthesis uniting Vision/Mission, Top1000, Govs, Wealth & Sharks."""
    os_engine = SovereignMegacorpOS()
    report = os_engine.synthesize_megacorp(
        founder_company_name="Aditya Omniverse Holdings",
        primary_sector="AI_COMPUTE",
        jurisdictions=["US", "INDIA", "EU", "SINGAPORE"],
        target_ask_usd=2_000_000.0,
        offered_equity_pct=8.0,
        export_dir=tmp_path,
    )
    assert report["company_name"] == "Aditya Omniverse Holdings"
    assert report["top1000_indexed"] == 1000
    assert report["cosmos300_systems"] == 300
    assert report["chain_intact"] is True
    assert len(report["vision"]) > 40
    assert len(report["mission"]) > 40
    assert (tmp_path / "VISION_MISSION_CHARTER.md").exists()
    assert (tmp_path / "TOP_1000_INTELLIGENCE_SUMMARY.md").exists()
    assert (tmp_path / "REGULATORY_MARKET_MATRIX.md").exists()
    assert (tmp_path / "MONETIZATION_AND_SHARKTANK_PLAYBOOK.md").exists()
    assert (tmp_path / "megacorp_state.json").exists()
