"""Red-Green TDD suite for Academy-100, Problems-Solutions Atlas & Global Macro Markets."""

from __future__ import annotations

import pytest

from omniverse.omniversal import (
    ACADEMY_100_UNIVERSITIES,
    GLOBAL_PROBLEMS_100,
    GlobalMacroMarketsEngine,
    list_universities,
    search_problems_solutions,
    verify_problem_solution,
)


def test_academy_100_covers_past_present_future_papers_and_scholarships():
    """Verify exactly 100 global universities/institutes with Past/Present/Future depth."""
    assert len(ACADEMY_100_UNIVERSITIES) == 100
    ranks = [u.rank for u in ACADEMY_100_UNIVERSITIES]
    assert ranks == list(range(1, 101))
    assert len({u.institution_id for u in ACADEMY_100_UNIVERSITIES}) == 100

    names = {u.name for u in ACADEMY_100_UNIVERSITIES}
    for required in (
        "Massachusetts Institute of Technology (MIT)",
        "Stanford University",
        "Harvard University",
        "University of Oxford",
        "University of Cambridge",
        "ETH Zurich",
        "Indian Institute of Science (IISc Bengaluru)",
        "IIT Bombay",
        "Tsinghua University",
        "National University of Singapore (NUS)",
    ):
        assert required in names, f"Missing flagship university: {required}"

    regions = {u.region for u in ACADEMY_100_UNIVERSITIES}
    assert {"Americas", "Europe", "Asia-Pacific", "Middle East"}.issubset(regions)

    for u in ACADEMY_100_UNIVERSITIES:
        assert u.past_breakthroughs and u.present_research and u.future_grand_challenges
        assert u.signature_paper_title and u.signature_paper_year >= 1600
        assert u.scholarship_track and u.top_faculty_archetype
        assert len(u.linked_cosmos_ids) >= 1

    india = list_universities(region="Asia-Pacific", query="IIT")
    assert len(india) >= 3


def test_global_problems_100_atlas_defines_equations_solutions_and_links():
    """Verify all 100 canonical problems have root causes, equations, solutions & links."""
    assert len(GLOBAL_PROBLEMS_100) == 100
    ids = [p.problem_id for p in GLOBAL_PROBLEMS_100]
    assert ids == [f"P{i:03d}" for i in range(1, 101)]

    domains = {p.domain for p in GLOBAL_PROBLEMS_100}
    assert len(domains) == 10

    for prob in GLOBAL_PROBLEMS_100:
        assert prob.title and prob.problem_statement and prob.root_cause
        assert prob.governing_equation and prob.verified_solution
        assert prob.verification_metric and prob.linked_university_rank in range(1, 101)
        assert prob.linked_omega_id.startswith("OMG-")

    matches = search_problems_solutions(query="Yield")
    assert len(matches) >= 1
    check = verify_problem_solution("P001")
    assert check["problem_id"] == "P001"
    assert check["verified"] is True


def test_money_market_bond_market_and_crypto_market_quantitative_engines():
    """Verify quantitative fixed-income, money market, crypto AMM & SecurityGovernor gates."""
    engine = GlobalMacroMarketsEngine()

    # 1. Money Market: 91-day US T-Bill at 4.85% discount yield & Basel LCR check
    mm = engine.analyze_money_market(
        instrument="US_TBILL_91D",
        face_value_usd=1_000_000.0,
        discount_yield_pct=4.85,
        tenor_days=91,
        repo_rate_pct=4.78,
        hqla_usd=12_500_000.0,
        net_30d_outflow_usd=10_000_000.0,
    )
    assert 980_000.0 < mm["purchase_price_usd"] < 1_000_000.0
    assert mm["bond_equivalent_yield_pct"] > mm["discount_yield_pct"]
    assert mm["lcr_pct"] == pytest.approx(125.0, abs=0.01)
    assert mm["basel_iii_compliant"] is True

    # 2. Bond Market: 10Y coupon bond PV, Modified Duration, Convexity, DV01 & curve check
    bond = engine.price_fixed_income_bond(
        issuer="US_TREASURY_10Y",
        face_value_usd=1_000.0,
        coupon_rate_pct=4.5,
        ytm_pct=4.5,
        years_to_maturity=10,
        frequency=2,
        yield_2y_pct=4.2,
        yield_10y_pct=4.5,
        oas_spread_bps=12.0,
    )
    # Par bond: coupon == ytm -> clean price == face value
    assert bond["present_value_usd"] == pytest.approx(1_000.0, abs=0.05)
    assert 7.0 < bond["macaulay_duration_years"] < 9.0
    assert bond["modified_duration_years"] < bond["macaulay_duration_years"]
    assert bond["convexity"] > 0.0
    assert bond["dv01_per_million_usd"] > 500.0
    assert bond["curve_regime"] == "NORMAL"

    # 3. Crypto & Digital Asset Market: Constant-Product AMM x*y=k & PoS / Funding Basis
    crypto = engine.analyze_crypto_market(
        pair="BTC-USDC",
        pool_base_reserve=500.0,
        pool_quote_reserve=36_250_000.0,
        trade_quote_in_usd=725_000.0,
        fee_bps=30,
        perp_price_usd=73_100.0,
        spot_price_usd=72_500.0,
        staking_apr_pct=4.2,
        slashing_penalty_prob=0.01,
    )
    assert crypto["constant_product_k"] == pytest.approx(500.0 * 36_250_000.0)
    assert crypto["base_out"] > 0.0
    assert crypto["price_impact_pct"] > 0.0
    assert crypto["annualized_basis_pct"] > 0.0
    assert crypto["regulatory_controls_verified"] is True

    # 4. Multi-trillion macro simulation MUST keep SecurityGovernor gate active above $10,000 USD
    sim_gated = engine.simulate_global_macro_portfolio(
        strategy_capital_usd=500_000.0,
        inflation_cpi_pct=4.2,
        repo_rate_pct=5.25,
        gdp_growth_pct=6.8,
        rebalance_trade_usd=250_000.0,
    )
    assert sim_gated["mode"] == "SIMULATED_REFERENCE_INDEX_USD"
    assert sim_gated["global_reference_pools"]["total_global_reference_trillions_usd"] > 900.0
    assert sim_gated["execution_gate"]["status"] == "GATED_PENDING_APPROVAL"
    assert sim_gated["execution_gate"]["action_id"] is not None

    sim_auto = engine.simulate_global_macro_portfolio(
        strategy_capital_usd=5_000.0,
        inflation_cpi_pct=4.2,
        repo_rate_pct=5.25,
        gdp_growth_pct=6.8,
        rebalance_trade_usd=5_000.0,
    )
    assert sim_auto["execution_gate"]["status"] == "AUTONOMOUS_SANDBOX_APPROVED"
