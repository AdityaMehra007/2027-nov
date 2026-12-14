"""Red-Green TDD Suite: PROJECT OMEGA V8B — Global Influence, Global Markets & Practical Value OS."""

from __future__ import annotations

import json
import sqlite3
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from fastapi.testclient import TestClient

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_global_influence_levers_and_distribution_playbook():
    """Verify 12 global influence levers, authority distribution channels & scoring."""
    from omniverse.global_market_influence.influence_graph import (
        GLOBAL_INFLUENCE_LEVERS_12,
        INFLUENCE_CHANNELS_8,
        score_global_leverage,
    )

    assert len(GLOBAL_INFLUENCE_LEVERS_12) == 12
    assert len(INFLUENCE_CHANNELS_8) == 8

    res = score_global_leverage(hub_code="INDIA", open_source_repos=5, verified_case_studies=3, target_region="US")
    assert res["jurisdiction"] == "INDIA"
    assert res["target_region"] == "US"
    assert 0.0 < res["leverage_index_100"] <= 100.0
    assert res["pricing_power_multiplier"] >= 2.0
    assert len(res["actionable_moves"]) >= 3


def test_market_value_pricer_shock_stress_and_roi_proposal_security():
    """Verify practical FX/LUT offer pricing, macro shock survival, client ROI math, cash split & HITL gate."""
    from omniverse.global_market_influence.market_value_engine import MarketValueEngine

    eng = MarketValueEngine(repo_root=REPO_ROOT)

    quote = eng.price_cross_border_offer(
        client_currency="USD",
        monthly_fee_foreign=3_500.0,
        setup_fee_foreign=2_500.0,
        india_delivery_cost_inr=65_000.0,
        gst_lut_export=True,
    )
    assert quote["pipeline_quote_only"] is True
    assert quote["reconciled_collected_revenue_inr"] == 0.0
    assert quote["pipeline_value_inr"] > 0.0
    assert quote["net_margin_pct"] > 50.0
    assert quote["gst_rate_pct"] == 0.0

    proposal = eng.build_roi_proposal_pack(
        client_name="Northwind Logistics US",
        bottleneck="Manual multi-vendor invoice reconciliation",
        hours_saved_per_week=25.0,
        loaded_hourly_cost_usd=65.0,
        monthly_retainer_usd=3_000.0,
        setup_fee_usd=2_000.0,
        hitl_approved=False,
    )
    assert proposal["client_annual_gross_savings_usd"] == 84_500.0
    assert proposal["client_roi_multiple"] > 1.5
    assert proposal["payback_days"] < 60.0
    assert proposal["accounting"]["reconciled_collected_revenue_inr"] == 0.0
    assert proposal["accounting"]["pipeline_value_inr"] > 0.0
    assert proposal["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert proposal["security_governor"]["outbound_send_allowed"] is False

    shock = eng.evaluate_market_regime_and_shocks(
        monthly_burn_inr=120_000.0,
        cash_reserve_inr=1_200_000.0,
        fx_shock_pct=-6.0,
        dso_days=60,
        inflation_cpi_pct=6.5,
        repo_rate_pct=6.75,
        gdp_growth_pct=4.8,
    )
    assert shock["macro_regime"] == "STAGFLATION"
    assert shock["stressed_runway_months"] > 0.0
    assert shock["recommended_min_cash_buffer_inr"] > 0.0


def test_market_influence_build_everything_sqlite_html_and_v8b_prompt(tmp_path):
    """Verify V8B materializes SQLite DB, HTML War Room, SOW drafts & >=1.8MB MD / >=4.1MB valid XML."""
    from omniverse.global_market_influence.market_value_engine import MarketValueEngine
    from omniverse.global_market_influence.prompt_compiler import (
        V8B_VERSION_TAG,
        compile_v8b_market_influence_prompt,
        export_v8b_market_influence_prompt_pack,
    )

    out = tmp_path / "market_influence_suite"
    man = MarketValueEngine(repo_root=REPO_ROOT).build_everything(output_dir=out)
    assert man["status"] == "MARKET_INFLUENCE_V8B_COMPLETE"
    assert (out / "market_influence.db").is_file()
    assert (out / "index.html").is_file()
    assert (out / "MARKET_INFLUENCE_BLUEPRINT.json").is_file()
    assert (out / "MARKET_INFLUENCE_DOSSIER.md").is_file()
    assert (out / "CLIENT_PROPOSAL_SAMPLE.md").is_file()
    assert (out / "SOW_AND_EXPORT_INVOICE_CHECKLIST.md").is_file()
    assert (out / "MARKET_INFLUENCE_MANIFEST.json").is_file()
    assert len(man["manifest_sha256"]) == 64

    with sqlite3.connect(out / "market_influence.db") as conn:
        assert conn.execute("SELECT COUNT(*) FROM influence_levers").fetchone()[0] == 12
        assert conn.execute("SELECT COUNT(*) FROM distribution_channels").fetchone()[0] == 8
        assert conn.execute("SELECT COUNT(*) FROM cross_border_offers").fetchone()[0] >= 5

    md = compile_v8b_market_influence_prompt(fmt="markdown", repo_root=REPO_ROOT)
    assert md["version"] == V8B_VERSION_TAG
    assert md["byte_count"] >= 1_800_000
    for marker in (
        "V8,000,000,000.0-GLOBAL-INFLUENCE-MARKET-VALUE-OMNIVERSE",
        "V7,000,000,000.0-AGI-ASI-SKILLS-OMNIVERSE",
        "Reconciled Collected Revenue",
    ):
        assert marker in md["content"]

    xml_res = compile_v8b_market_influence_prompt(fmt="xml", repo_root=REPO_ROOT)
    assert xml_res["byte_count"] >= 4_100_000
    root = ET.fromstring(xml_res["content"])
    assert root.tag == "omniverse_v8b_global_influence_market_prompt"

    pack = export_v8b_market_influence_prompt_pack(repo_root=tmp_path)
    assert len(pack["files"]) == 3


def test_v8b_skill31_mcp_nexus_builder_api_and_cli(tmp_path):
    """Verify Skill #31, MCP (57/59 tools, 13 resources, 10 prompts), Nexus 25 consoles, 20-stage Builder, API & CLI."""
    sys.path.insert(0, str(REPO_ROOT / "packages" / "omega-mcp" / "src"))
    from omega_mcp.tools import get_registered_tools

    from omniverse.agents.unified_stack import UnifiedOmniStackEngine
    from omniverse.api.app import create_app
    from omniverse.build_everything import BuildEverythingOrchestrator
    from omniverse.mcp.server import OmniverseMCPServer
    from omniverse.mcp.stdio_server import OmniverseStdioMCPServer
    from omniverse.nexus_hub import NexusControlHubEngine

    skill_md = REPO_ROOT / ".agents" / "skills" / "global-market-influence" / "SKILL.md"
    assert skill_md.is_file()
    assert UnifiedOmniStackEngine(repo_root=REPO_ROOT).get_inventory(include_details=False)["skills_count"] >= 31

    server = OmniverseMCPServer()
    tools = server.list_tools()
    assert len(tools) >= 57
    assert {
        "market_influence_overview",
        "market_influence_roi_proposal",
        "market_influence_build_everything",
    }.issubset({t["name"] for t in tools})

    stdio = OmniverseStdioMCPServer(mcp_server=server)
    res_uris = {r["uri"] for r in stdio.handle_request({"jsonrpc": "2.0", "id": 1, "method": "resources/list", "params": {}})["result"]["resources"]}
    assert len(res_uris) >= 13
    assert "omniverse://market-influence" in res_uris

    prompt_names = {p["name"] for p in stdio.handle_request({"jsonrpc": "2.0", "id": 2, "method": "prompts/list", "params": {}})["result"]["prompts"]}
    assert len(prompt_names) >= 10
    assert "supreme_v8b_global_market_influence" in prompt_names

    assert len(get_registered_tools()) >= 59

    nx = NexusControlHubEngine(repo_root=REPO_ROOT).get_overview()
    assert nx["totals"]["consoles_count"] >= 25
    assert "/market-influence" in {c["path"] for c in nx["consoles"]}

    orch = BuildEverythingOrchestrator(repo_root=REPO_ROOT)
    assert "global_market_influence" in [s["id"] for s in orch.list_stages(include_heavy=False, include_toolchains=False)]

    client = TestClient(create_app())
    assert client.get("/market-influence").status_code == 200
    assert client.get("/api/v1/market-influence/overview").status_code == 200
    assert client.get("/api/v1/market-influence/price-offer?monthly_fee_foreign=3500").json()["pipeline_quote_only"] is True
    assert client.get("/api/v1/market-influence/roi-proposal").json()["security_governor"]["outbound_send_allowed"] is False
    assert client.get("/api/v1/market-influence/shock-test").json()["macro_regime"] in {"EXPANSION", "STAGFLATION", "RECESSION", "SLOWDOWN"}
    assert client.post("/api/v1/market-influence/build-everything", json={"output_dir": str(tmp_path / "api_v8")}).status_code == 200

    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "omniverse.cli",
            "market-influence",
            "--build-everything",
            "--output-dir",
            str(tmp_path / "cli_v8"),
            "--verify",
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
        timeout=120,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr + proc.stdout
    assert "MARKET_INFLUENCE_V8B_COMPLETE" in proc.stdout
    man = json.loads((tmp_path / "cli_v8" / "MARKET_INFLUENCE_MANIFEST.json").read_text(encoding="utf-8"))
    assert man["status"] == "MARKET_INFLUENCE_V8B_COMPLETE"
