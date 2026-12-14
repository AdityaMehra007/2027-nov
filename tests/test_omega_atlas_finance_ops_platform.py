"""Red-Green TDD suite: Finance Engine, Quant Lab, AI Ops Workforce, FDE, Venture, CareerHub, Math & Command UI."""

from __future__ import annotations

import subprocess
import sys

import pytest
from fastapi.testclient import TestClient

from omniverse.api.app import create_app
from omniverse.omega_atlas import (
    CareerHubTruthService,
    CompanyIntelligenceService,
    FDEWorkbench,
    GlobalFinancialIntelligenceEngine,
    LookAheadBiasError,
    MathSimulationLab,
    OmegaCommandCenter,
    OperationsWorkforceEngine,
    QuantResearchLab,
    Role,
    TenantContext,
    VentureStudioEngine,
)


def test_asset_class_isolated_financial_engine_and_bias_free_quant_lab():
    """Verify Equity/Bond/Money/FX/Commodity/Crypto isolation, timestamps, bias guard & Governor gate."""
    fin = GlobalFinancialIntelligenceEngine()

    eq = fin.analyze_equity(
        ticker="NVDA",
        fcf_usd=60_000_000_000.0,
        growth_rate_pct=18.0,
        wacc_pct=10.5,
        terminal_growth_pct=3.5,
        shares_outstanding=24_500_000_000.0,
        peer_ev_ebitda=28.0,
        ebitda_usd=72_000_000_000.0,
        precedent_multiple_ev_ebitda=31.0,
        source="SEC_EDGAR_SANDBOX",
    )
    assert eq["asset_class"] == "EQUITY"
    assert eq["dcf_intrinsic_per_share_usd"] > 0.0
    assert eq["comps_implied_per_share_usd"] > 0.0
    assert eq["precedent_implied_per_share_usd"] > 0.0
    assert eq["source"] == "SEC_EDGAR_SANDBOX" and eq["as_of_utc"]

    fx = fin.analyze_fx(
        pair="USD/INR",
        spot_rate=84.10,
        base_rate_pct=5.25,
        quote_rate_pct=6.50,
        horizon_days=90,
        vol_30d_pct=3.8,
    )
    assert fx["asset_class"] == "FOREX" and fx["cip_forward_rate"] > fx["spot_rate"]

    com = fin.analyze_commodity(
        commodity="BRENT_CRUDE",
        spot_usd=76.50,
        forward_3m_usd=75.10,
        inventory_days=24.0,
    )
    assert com["asset_class"] == "COMMODITY"
    assert com["curve_structure"] == "BACKWARDATION"

    fixed_money_crypto = fin.multi_asset_snapshot()
    assert {"money_market", "bond_market", "crypto_market"}.issubset(fixed_money_crypto.keys())

    # Look-ahead & survivorship bias guard inside QuantResearchLab
    quant = QuantResearchLab()
    # Future signal timestamp >= execution timestamp MUST fail loudly
    with pytest.raises(LookAheadBiasError):
        quant.run_walkforward_backtest(
            strategy_id="strat_leaky",
            bars=[
                {"bar_ts": 100, "feature_ts": 100, "signal_ts": 100, "close": 100.0},
                {"bar_ts": 200, "feature_ts": 210, "signal_ts": 200, "close": 102.0},
            ],
            propose_live_trade_usd=25_000.0,
        )

    clean = quant.run_walkforward_backtest(
        strategy_id="strat_clean_momentum",
        bars=[
            {"bar_ts": 100, "feature_ts": 90, "signal_ts": 95, "close": 100.0},
            {"bar_ts": 200, "feature_ts": 190, "signal_ts": 195, "close": 103.0},
            {"bar_ts": 300, "feature_ts": 290, "signal_ts": 295, "close": 105.5},
        ],
        propose_live_trade_usd=25_000.0,
    )
    assert clean["lookahead_bias_checked"] is True
    assert clean["survivorship_bias_checked"] is True
    assert clean["execution_gate"]["status"] == "GATED_PENDING_APPROVAL"


def test_ai_ops_workforce_15_templates_n8n_rollback_and_fde_12_stage_workbench():
    """Verify 15 ops templates, n8n JSON validation, rollback & FDE 12-stage lifecycle."""
    ops = OperationsWorkforceEngine()
    templates = ops.list_templates()
    assert len(templates) == 15

    # Versioned workflow + rollback check
    ops.update_workflow_step(template_id=templates[0].template_id, new_note="v2 tighter QA")
    assert ops.get_template(templates[0].template_id).version == 2
    ops.rollback_template(templates[0].template_id, target_version=1)
    assert ops.get_template(templates[0].template_id).version == 1

    # Realized savings MUST start at 0 separately from hypothetical projected savings
    metrics = ops.record_execution(
        template_id=templates[0].template_id,
        projected_hours=10.0,
        measured_verified_hours=3.5,
        qa_passed=True,
    )
    assert metrics["measured_hours_saved"] == 3.5
    assert metrics["projected_hours_saved"] == 10.0

    valid_n8n = ops.validate_n8n_workflow(
        {
            "name": "InvoiceIntakeSafe",
            "nodes": [
                {"name": "Webhook", "type": "n8n-nodes-base.webhook"},
                {"name": "GovernorCheck", "type": "n8n-nodes-base.httpRequest"},
            ],
            "connections": {"Webhook": {"main": [[{"node": "GovernorCheck"}]]}},
        }
    )
    assert valid_n8n["valid"] is True

    # FDE 12-stage enterprise workbench
    fde = FDEWorkbench()
    ws = fde.create_workspace(tenant_id="acme", customer_name="Acme Global Manufacturing")
    assert ws.current_stage == 1 and len(ws.stages) == 12
    ws_adv = fde.advance_stage(tenant_id="acme", workspace_id=ws.workspace_id, target_stage=5, measured_roi_pct=42.5)
    assert ws_adv.current_stage == 5 and ws_adv.measured_roi_pct == 42.5


def test_venture_studio_company_intel_careerhub_truth_and_math_lab():
    """Verify Venture 13 categories + TAM/SAM/SOM, Company Intel, CareerHub Truth & Math Lab."""
    studio = VentureStudioEngine()
    assert len(studio.list_categories()) == 13
    bp = studio.create_blueprint(
        venture_name="Atlas FinOps Copilot",
        category="FinTech",
        tam_usd=50_000_000_000.0,
        sam_usd=4_000_000_000.0,
        som_realistically_obtainable_usd=18_000_000.0,
        arpu_monthly_usd=1_500.0,
        cac_usd=4_500.0,
    )
    assert bp["som_realistically_obtainable_usd"] <= bp["sam_usd"] <= bp["tam_usd"]
    assert bp["theoretical_vs_obtainable_distinguished"] is True

    cos = CompanyIntelligenceService()
    dossiers = cos.search_companies(query="NVIDIA", limit=5)
    assert len(dossiers) >= 1 and dossiers[0]["freshness_utc"]

    # CareerHub + Candidate Truth Layer wrapping CareerOSEngine without fabrication
    career_hub = CareerHubTruthService()
    profile = career_hub.get_verified_candidate_summary()
    assert profile["verification_hash"] and len(profile["verified_achievements"]) >= 3
    check = career_hub.verify_claim_against_truth_layer(claim="Architected 440+ Test Production Distributed System Monorepo")
    assert check["verified"] is True
    forged = career_hub.verify_claim_against_truth_layer(claim="Served as CEO of Mars Colony in 2019")
    assert forged["verified"] is False

    # Math Simulation Lab: reproducible seeded Monte Carlo + Queuing M/M/1
    math_lab = MathSimulationLab()
    mc1 = math_lab.run_monte_carlo_gbm(s0=100.0, mu=0.08, sigma=0.2, years=1.0, paths=200, seed=42)
    mc2 = math_lab.run_monte_carlo_gbm(s0=100.0, mu=0.08, sigma=0.2, years=1.0, paths=200, seed=42)
    assert mc1["mean_terminal"] == mc2["mean_terminal"]
    assert mc1["assumptions"] and mc1["method"]

    queue = math_lab.analyze_mm1_queue(arrival_rate=8.0, service_rate=12.0)
    assert queue["utilization_rho"] == pytest.approx(8.0 / 12.0, abs=1e-4)
    assert queue["avg_wait_total_time"] > 0.0


def test_omega_command_center_api_ui_and_cli_integration():
    """Verify Omega Command Center Q&A, /api/v1/atlas/* REST endpoints, /atlas UI & CLI."""
    cmd_center = OmegaCommandCenter()
    ctx = TenantContext(tenant_id="default", actor_id="founder", role=Role.ADMIN)
    answer = cmd_center.ask(ctx=ctx, question="Show security approvals, bond market duration, and agents count")
    assert answer["pending_approvals_count"] >= 0
    assert answer["agents_count"] == 25
    assert answer["evidence"] and answer["recommended_actions"]

    client = TestClient(create_app(), base_url="http://localhost")
    assert client.get("/atlas").status_code == 200
    assert "OMEGA ATLAS" in client.get("/atlas").text

    status_res = client.get("/api/v1/atlas/command/status").json()
    assert status_res["agents_count"] == 25
    assert status_res["ops_templates_count"] == 15
    assert status_res["venture_categories_count"] == 13

    qa_res = client.post(
        "/api/v1/atlas/command/ask",
        json={"question": "Summarize bond market risk and top companies", "tenant_id": "default", "role": "ADMIN"},
    )
    assert qa_res.status_code == 200 and qa_res.json()["agents_count"] == 25

    # Verify full /api/v1/atlas/* REST surface & RBAC / bias guards over HTTP
    agents_res = client.get("/api/v1/atlas/agents")
    assert agents_res.status_code == 200 and agents_res.json()["total_agents"] == 25
    tools_res = client.get("/api/v1/atlas/tools")
    assert tools_res.status_code == 200 and tools_res.json()["total_tools"] >= 16
    assert client.get("/api/v1/atlas/ops/templates").json()["total_templates"] == 15
    assert client.get("/api/v1/atlas/venture/categories").json()["total_categories"] == 13
    assert client.get("/api/v1/atlas/career/truth").json()["zero_fabrication_policy"] is True
    assert client.post("/api/v1/atlas/career/verify-claim", json={"claim": "Mars Colony CEO"}).json()["verified"] is False

    assert client.get("/api/v1/atlas/finance/snapshot").status_code == 200
    assert client.get("/api/v1/atlas/research/sources?limit=5").json()["returned"] == 5
    assert client.post("/api/v1/atlas/math/monte-carlo", json={"seed": 42, "paths": 50}).status_code == 200
    assert client.post("/api/v1/atlas/fde/workspaces", json={"customer_name": "API Tenant", "tenant_id": "api_t", "role": "FDE_ENGINEER"}).status_code == 200
    assert len(client.get("/api/v1/atlas/fde/workspaces?tenant_id=api_t").json()["workspaces"]) == 1

    # Unauthorized VIEWER attempting sandbox agent execution MUST receive 403 Forbidden
    denied_role = client.post(
        "/api/v1/atlas/agents/execute",
        json={"role_name": "Quantitative Analysis Agent", "prompt": "test", "role": "VIEWER"},
    )
    assert denied_role.status_code == 403

    # Leaky backtest submitted to POST /api/v1/atlas/quant/backtest MUST fail loudly with 400
    leaky_bt = client.post(
        "/api/v1/atlas/quant/backtest",
        json={
            "strategy_id": "api_leaky",
            "bars": [
                {"bar_ts": 100, "feature_ts": 90, "signal_ts": 95, "close": 100.0},
                {"bar_ts": 200, "feature_ts": 205, "signal_ts": 195, "close": 101.0},
            ],
            "role": "ANALYST",
        },
    )
    assert leaky_bt.status_code == 400
    clean_bt = client.post(
        "/api/v1/atlas/quant/backtest",
        json={
            "strategy_id": "api_clean",
            "bars": [
                {"bar_ts": 100, "feature_ts": 90, "signal_ts": 95, "close": 100.0},
                {"bar_ts": 200, "feature_ts": 190, "signal_ts": 195, "close": 104.0},
            ],
            "propose_live_trade_usd": 15000.0,
            "role": "ANALYST",
        },
    )
    assert clean_bt.status_code == 200
    assert clean_bt.json()["execution_gate"]["status"] == "GATED_PENDING_APPROVAL"

    proc = subprocess.run(
        [sys.executable, "-u", "-m", "omniverse.cli", "omega-atlas", "--verify"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    assert proc.returncode == 0, f"STDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
    assert "OMEGA ATLAS" in proc.stdout
    assert "25 / 25" in proc.stdout
