"""Red-Green TDD Suite: PROJECT OMEGA V12B — Trillion Conglomerate, Global Paperwork, Papers & Market Pricing OS."""

from __future__ import annotations

import json
import sqlite3
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_global_paperwork_18_research_papers_16_and_markets_cost_selling_20():
    """Verify 18 global paperwork instruments, 16 landmark papers, and 20 global market pricing schedules."""
    from omniverse.trillion_conglomerate.catalog import (
        list_global_markets_pricing,
        list_global_paperwork_corpus,
        list_research_papers_corpus,
    )

    paperwork = list_global_paperwork_corpus()
    papers = list_research_papers_corpus()
    markets = list_global_markets_pricing()

    assert len(paperwork) == 18
    assert {p.horizon for p in paperwork} == {"PAST", "PRESENT", "FUTURE"}
    assert len(papers) == 16
    assert {r.era for r in papers} == {"PAST", "PRESENT", "FUTURE"}
    assert len(markets) == 20
    assert all(m.selling_price_usd > m.cost_price_usd > 0.0 for m in markets)
    assert all(m.contribution_margin_pct > 40.0 and m.ltv_to_cac_ratio >= 3.0 for m in markets)


def test_cost_selling_economics_paper_kernels_paperwork_and_security():
    """Verify cost/selling unit economics, negative guard, live paper/market checks & cash/HITL separation."""
    from omniverse.trillion_conglomerate.engine import TrillionConglomerateEngine

    eng = TrillionConglomerateEngine(repo_root=REPO_ROOT)

    with pytest.raises(ValueError):
        eng.compute_cost_to_price_unit_economics(unit_cost_price_usd=-10.0, unit_selling_price_usd=100.0)

    econ = eng.compute_cost_to_price_unit_economics(
        unit_cost_price_usd=350.0,
        unit_selling_price_usd=1800.0,
        monthly_units=250,
        gst_lut_export=True,
    )
    assert econ["unit_gross_profit_usd"] == 1450.0
    assert econ["gross_margin_pct"] == 80.56
    assert econ["gst_lut_applied"] is True
    assert econ["gst_rate_pct"] == 0.0
    assert econ["monthly_pipeline_revenue_usd"] == 450_000.0
    assert econ["monthly_cogs_usd"] == 87_500.0
    assert econ["accounting"]["settled_vs_pipeline_enforced"] is True
    assert econ["accounting"]["reconciled_collected_revenue_inr"] == 0.0

    os_res = eng.run_conglomerate_os(hitl_approved=False)
    assert os_res["paperwork_audit"]["global_docs_count"] == 18
    assert os_res["paperwork_audit"]["repo_adrs_count"] >= 17
    assert os_res["research_verification"]["papers_indexed_count"] == 16
    assert os_res["research_verification"]["university_kernels_verified"] is True
    assert os_res["research_verification"]["dev_universe_nodes"] >= 40000
    assert os_res["markets_overview"]["markets_priced_count"] == 20
    assert os_res["markets_overview"]["avg_gross_margin_pct"] > 65.0
    assert os_res["trillion_compounding_model"]["model_classification"] == "THEORETICAL_TARGET_MODEL_ONLY"
    assert os_res["trillion_compounding_model"]["target_valuation_usd"] == 1_000_000_000_000.0
    assert os_res["trillion_compounding_model"]["years_at_reference_cagr"] > 0.0
    assert os_res["accounting"]["settled_vs_pipeline_enforced"] is True
    assert os_res["accounting"]["reconciled_collected_revenue_inr"] == 0.0
    assert os_res["accounting"]["projected_annual_pipeline_usd"] > 0.0
    assert os_res["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert os_res["security_governor"]["live_capital_deploy_allowed"] is False


def test_trillion_conglomerate_build_everything_sqlite_html_and_v12b_prompts(tmp_path):
    """Materialize 20 market pricing modules, SQLite DB, War Room HTML & V12B + portable prompts."""
    from omniverse.trillion_conglomerate.engine import TrillionConglomerateEngine
    from omniverse.trillion_conglomerate.prompt_compiler import (
        V12B_VERSION_TAG,
        compile_standalone_portable_conglomerate_prompt,
        compile_v12b_trillion_prompt,
        export_v12b_trillion_prompt_pack,
    )

    out = tmp_path / "trillion_conglomerate_suite"
    man = TrillionConglomerateEngine(repo_root=REPO_ROOT).build_everything(output_dir=out)

    assert man["status"] == "TRILLION_CONGLOMERATE_V12B_COMPLETE"
    assert man["paperwork_docs_count"] == 18
    assert man["research_papers_count"] == 16
    assert man["markets_materialized_count"] == 20
    assert (out / "trillion_conglomerate.db").is_file()
    assert (out / "index.html").is_file()
    assert (out / "TRILLION_BLUEPRINT.json").is_file()
    assert (out / "TRILLION_DOSSIER.md").is_file()
    assert (out / "TRILLION_MANIFEST.json").is_file()
    assert len(list((out / "markets").glob("*.py"))) == 20
    assert len(man["manifest_sha256"]) == 64

    with sqlite3.connect(out / "trillion_conglomerate.db") as conn:
        assert conn.execute("SELECT COUNT(*) FROM global_paperwork").fetchone()[0] == 18
        assert conn.execute("SELECT COUNT(*) FROM research_papers").fetchone()[0] == 16
        assert conn.execute("SELECT COUNT(*) FROM global_markets_pricing").fetchone()[0] == 20

    portable = compile_standalone_portable_conglomerate_prompt(repo_root=REPO_ROOT)
    assert 12_000 <= portable["byte_count"] <= 150_000
    assert "Reconciled Collected Revenue" in portable["content"]
    assert "SecurityGovernor" in portable["content"]
    assert "THEORETICAL_TARGET_MODEL_ONLY" in portable["content"]

    md = compile_v12b_trillion_prompt(fmt="markdown", repo_root=REPO_ROOT)
    assert md["version"] == V12B_VERSION_TAG
    assert md["byte_count"] >= 2_280_000
    for marker in (
        "V12,000,000,000.0-TRILLION-CONGLOMERATE-CORPUS-OMNIVERSE",
        "V11,000,000,000.0-HACKER-IT-WORLD-GUARDIAN-OMNIVERSE",
        "V10,000,000,000.0-VIBE-CODING-OMNIVERSE",
        "V9,000,000,000.0-UNIVERSITY-100-BUSINESS-OMNIVERSE",
        "Reconciled Collected Revenue",
        "SecurityGovernor",
    ):
        assert marker in md["content"]

    xml_res = compile_v12b_trillion_prompt(fmt="xml", repo_root=REPO_ROOT)
    assert xml_res["byte_count"] >= 8_100_000
    root = ET.fromstring(xml_res["content"])
    assert root.tag == "omniverse_v12b_trillion_conglomerate_prompt"

    pack = export_v12b_trillion_prompt_pack(repo_root=tmp_path)
    assert len(pack["files"]) == 4


def test_v12b_skill35_mcp_nexus_builder_api_and_cli(tmp_path):
    """Verify Skill #35, MCP (69/71 tools, 17 resources, 14 prompts), Nexus 29 consoles, 24-stage Builder, API & CLI."""
    sys.path.insert(0, str(REPO_ROOT / "packages" / "omega-mcp" / "src"))
    from omega_mcp.tools import get_registered_tools

    from omniverse.agents.unified_stack import UnifiedOmniStackEngine
    from omniverse.api.app import create_app
    from omniverse.build_everything import BuildEverythingOrchestrator
    from omniverse.mcp.server import OmniverseMCPServer
    from omniverse.mcp.stdio_server import OmniverseStdioMCPServer
    from omniverse.nexus_hub import NexusControlHubEngine

    skill_md = REPO_ROOT / ".agents" / "skills" / "trillion-business-corpus" / "SKILL.md"
    assert skill_md.is_file()
    assert UnifiedOmniStackEngine(repo_root=REPO_ROOT).get_inventory(include_details=False)["skills_count"] >= 35

    server = OmniverseMCPServer()
    tools = server.list_tools()
    assert len(tools) >= 69
    assert {
        "trillion_conglomerate_overview",
        "trillion_conglomerate_unit_economics",
        "trillion_conglomerate_build_everything",
    }.issubset({t["name"] for t in tools})

    stdio = OmniverseStdioMCPServer(mcp_server=server)
    res_uris = {r["uri"] for r in stdio.handle_request({"jsonrpc": "2.0", "id": 1, "method": "resources/list", "params": {}})["result"]["resources"]}
    assert len(res_uris) >= 17
    assert "omniverse://trillion-conglomerate" in res_uris

    prompt_names = {p["name"] for p in stdio.handle_request({"jsonrpc": "2.0", "id": 2, "method": "prompts/list", "params": {}})["result"]["prompts"]}
    assert len(prompt_names) >= 14
    assert "supreme_v12b_trillion_conglomerate" in prompt_names

    assert len(get_registered_tools()) >= 71

    nx = NexusControlHubEngine(repo_root=REPO_ROOT).get_overview()
    assert nx["totals"]["consoles_count"] >= 29
    assert "/trillion-conglomerate" in {c["path"] for c in nx["consoles"]}

    orch = BuildEverythingOrchestrator(repo_root=REPO_ROOT)
    assert "trillion_conglomerate_v12b" in [s["id"] for s in orch.list_stages(include_heavy=False, include_toolchains=False)]

    client = TestClient(create_app())
    assert client.get("/trillion-conglomerate").status_code == 200
    assert client.get("/api/v1/trillion-conglomerate/overview").json()["totals"]["markets_priced_count"] == 20
    econ_res = client.post(
        "/api/v1/trillion-conglomerate/economics",
        json={"unit_cost_price_usd": 300.0, "unit_selling_price_usd": 1500.0, "monthly_units": 100},
    )
    assert econ_res.status_code == 200 and econ_res.json()["gross_margin_pct"] == 80.0
    assert client.get("/api/v1/trillion-conglomerate/run-all").json()["research_verification"]["university_kernels_verified"] is True
    assert client.get("/api/v1/trillion-conglomerate/prompt?fmt=markdown&include_body=false").json()["byte_count"] >= 2_280_000
    assert client.get("/api/v1/trillion-conglomerate/portable-prompt?include_body=false").json()["byte_count"] >= 12_000
    assert client.post("/api/v1/trillion-conglomerate/build-everything", json={"output_dir": str(tmp_path / "api_v12")}).status_code == 200

    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "omniverse.cli",
            "trillion-conglomerate",
            "--build-everything",
            "--output-dir",
            str(tmp_path / "cli_v12"),
            "--verify",
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
        timeout=120,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr + proc.stdout
    assert "TRILLION_CONGLOMERATE_V12B_COMPLETE" in proc.stdout
    man = json.loads((tmp_path / "cli_v12" / "TRILLION_MANIFEST.json").read_text(encoding="utf-8"))
    assert man["markets_materialized_count"] == 20
