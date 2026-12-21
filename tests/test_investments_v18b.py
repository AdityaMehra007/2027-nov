"""Red-Green TDD Suite: PROJECT OMEGA V18B — Global Investments, Asset Universes & Fiduciary Capital OS."""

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


def test_v18b_24_assets_16_strategies_12_risks_universe():
    """Verify 24 Past/Present/Future asset classes, 16 allocation strategies & 12 institutional risk laws."""
    from omniverse.investments_v18b.universe import (
        ASSET_CLASSES_24,
        FINANCIAL_RISK_MODELS_12,
        INVESTMENT_STRATEGIES_16,
        list_full_investment_universe,
    )

    assert len(ASSET_CLASSES_24) == 24
    assert [a.asset_id for a in ASSET_CLASSES_24] == [f"INV-{i:02d}" for i in range(1, 25)]
    assert {a.era for a in ASSET_CLASSES_24} == {"PAST", "PRESENT", "FUTURE"}
    assert len(INVESTMENT_STRATEGIES_16) == 16
    assert [s.strategy_id for s in INVESTMENT_STRATEGIES_16] == [f"STRAT-{i:02d}" for i in range(1, 17)]
    assert len(FINANCIAL_RISK_MODELS_12) == 12
    assert [r.risk_id for r in FINANCIAL_RISK_MODELS_12] == [f"RISK-{i:02d}" for i in range(1, 13)]

    uni = list_full_investment_universe()
    assert uni["totals"]["asset_classes_count"] == 24
    assert uni["totals"]["strategies_count"] == 16
    assert uni["totals"]["risk_models_count"] == 12
    assert uni["totals"]["zero_speculative_guarantees"] is True
    assert uni["fiduciary_guard"]["not_investment_advice"] is True
    assert uni["fiduciary_guard"]["guaranteed_returns_offered"] is False


def test_v18b_allocation_quant_risk_and_paper_rebalance_isolation(tmp_path):
    """Verify input validation, geometric compounding, VaR/CVaR/Greeks, paper rebalance isolation & HITL firewall."""
    from omniverse.investments_v18b.engine import InvestmentsV18BEngine

    eng = InvestmentsV18BEngine(repo_root=REPO_ROOT)

    with pytest.raises(ValueError):
        eng.analyze_asset_allocation(investable_capital_inr=-1000.0, horizon_years=10, risk_profile="BALANCED")

    with pytest.raises(ValueError):
        eng.analyze_asset_allocation(investable_capital_inr=500_000.0, horizon_years=0, risk_profile="BALANCED")

    with pytest.raises(ValueError):
        eng.analyze_asset_allocation(investable_capital_inr=500_000.0, horizon_years=5, risk_profile="YOLO_LEVERAGE")

    plan = eng.analyze_asset_allocation(
        investable_capital_inr=1_200_000.0,
        horizon_years=15,
        risk_profile="BALANCED",
        monthly_contribution_inr=25_000.0,
        hitl_approved=False,
    )
    assert abs(sum(plan["target_weights_pct"].values()) - 100.0) < 0.05
    assert plan["emergency_runway_reserve_inr"] > 0.0
    assert plan["quant_telemetry"]["var_99_pct"] >= plan["quant_telemetry"]["var_95_pct"] > 0.0
    assert plan["quant_telemetry"]["protective_put_price_ref"] > 0.0
    assert plan["compounding_scenarios"]["LOW"]["final_real_inr"] < plan["compounding_scenarios"]["BASE"]["final_real_inr"] < plan["compounding_scenarios"]["HIGH"]["final_real_inr"]
    assert plan["fiduciary_guard"]["educational_quant_model_only"] is True
    assert plan["fiduciary_guard"]["guaranteed_returns_offered"] is False
    assert plan["accounting"]["settled_vs_pipeline_enforced"] is True
    assert plan["accounting"]["real_settled_revenue_inr"] == 0.0
    assert plan["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert plan["security_governor"]["live_broker_execution_allowed"] is False

    reb = eng.execute_paper_portfolio_rebalance(
        capital_inr=1_000_000.0,
        risk_profile="GROWTH",
        db_path=tmp_path / "paper_reb.db",
        hitl_approved=False,
    )
    assert reb["mode"] == "PAPER_SIMULATION"
    assert reb["live_broker_orders_executed"] == 0
    assert reb["hash_chain_intact"] is True
    assert reb["accounting"]["real_settled_revenue_inr"] == 0.0
    assert reb["security_governor"]["status"] == "GATED_PENDING_APPROVAL"


def test_v18b_build_everything_sqlite_assets_html_and_prompts_exceed_v17b(tmp_path):
    """Materialize 24 asset scripts, SQLite DB, HTML War Room & V18B > V17B prompts."""
    from omniverse.hacker_dev_ultimate.prompt_compiler import (
        compile_v17b_hacker_dev_prompt,
    )
    from omniverse.investments_v18b.engine import (
        V18B_VERSION_TAG,
        InvestmentsV18BEngine,
    )
    from omniverse.investments_v18b.prompt_compiler import (
        compile_portable_v18b_investments_prompt,
        compile_v18b_investments_prompt,
        export_v18b_investments_prompt_pack,
    )

    out = tmp_path / "investments_v18b_suite"
    man = InvestmentsV18BEngine(repo_root=REPO_ROOT).build_everything(output_dir=out)

    assert man["status"] == "INVESTMENTS_V18B_COMPLETE"
    assert man["asset_classes_count"] == 24
    assert man["strategies_count"] == 16
    assert man["risk_models_count"] == 12
    assert man["asset_scripts_count"] == 24
    assert man["real_settled_revenue_inr"] == 0.0
    assert man["hash_chain_intact"] is True
    assert len(man["manifest_sha256"]) == 64

    assert (out / "investments_v18b.db").is_file()
    assert (out / "index.html").is_file()
    assert (out / "INVESTMENTS_V18B_BLUEPRINT.json").is_file()
    assert (out / "INVESTMENTS_V18B_DOSSIER.md").is_file()
    assert (out / "INVESTMENTS_V18B_MANIFEST.json").is_file()
    assert len(list((out / "assets").glob("*.py"))) == 24

    with sqlite3.connect(out / "investments_v18b.db") as conn:
        assert conn.execute("SELECT COUNT(*) FROM asset_classes_24").fetchone()[0] == 24
        assert conn.execute("SELECT COUNT(*) FROM strategies_16").fetchone()[0] == 16
        assert conn.execute("SELECT COUNT(*) FROM risk_models_12").fetchone()[0] == 12
        assert conn.execute("SELECT COUNT(*) FROM paper_rebalances").fetchone()[0] >= 1

    portable = compile_portable_v18b_investments_prompt(repo_root=REPO_ROOT)
    assert 16_000 <= portable["byte_count"] <= 220_000
    for marker in ("SecurityGovernor", "Reconciled Collected Revenue", "INV-01", "INV-24", "STRAT-01", "RISK-01"):
        assert marker in portable["content"]

    v17_md = compile_v17b_hacker_dev_prompt(fmt="markdown", repo_root=REPO_ROOT)
    v17_xml = compile_v17b_hacker_dev_prompt(fmt="xml", repo_root=REPO_ROOT)

    md = compile_v18b_investments_prompt(fmt="markdown", repo_root=REPO_ROOT)
    assert md["version"] == V18B_VERSION_TAG
    assert md["byte_count"] > v17_md["byte_count"]
    assert md["byte_count"] >= 4_000_000
    for marker in (
        V18B_VERSION_TAG,
        "V17,000,000,000.0-SUPREME-HACKER-DEV-EVERYTHING-OMNIVERSE",
        "V16,000,000,000.0-PERPETUAL-247-365-MULTI-LAYER-OMNIVERSE",
        "Reconciled Collected Revenue",
        "SecurityGovernor",
    ):
        assert marker in md["content"]

    xml_res = compile_v18b_investments_prompt(fmt="xml", repo_root=REPO_ROOT)
    assert xml_res["byte_count"] > v17_xml["byte_count"]
    assert xml_res["byte_count"] >= 13_400_000
    root = ET.fromstring(xml_res["content"])
    assert root.tag == "omniverse_v18b_investments_prompt"

    pack = export_v18b_investments_prompt_pack(repo_root=tmp_path)
    assert len(pack["files"]) == 4
    for fp in pack["files"]:
        assert Path(fp).is_file()


def test_v18b_skill41_mcp_nexus_builder_api_and_cli(tmp_path):
    """Verify Skill #41, MCP (91/93 tools, 23 resources, 20 prompts), Nexus 35 consoles, 30-stage Builder, API & CLI."""
    sys.path.insert(0, str(REPO_ROOT / "packages" / "omega-mcp" / "src"))
    from omega_mcp.tools import get_registered_tools

    from omniverse.agents.unified_stack import UnifiedOmniStackEngine
    from omniverse.api.app import create_app
    from omniverse.build_everything import BuildEverythingOrchestrator
    from omniverse.mcp.server import OmniverseMCPServer
    from omniverse.mcp.stdio_server import OmniverseStdioMCPServer
    from omniverse.nexus_hub import NexusControlHubEngine

    skill_md = REPO_ROOT / ".agents" / "skills" / "global-investments-os" / "SKILL.md"
    assert skill_md.is_file()
    assert UnifiedOmniStackEngine(repo_root=REPO_ROOT).get_inventory(include_details=False)["skills_count"] >= 41

    server = OmniverseMCPServer()
    tools = server.list_tools()
    assert len(tools) >= 91
    assert {
        "investments_overview",
        "investments_allocate",
        "investments_rebalance_paper",
        "investments_build_everything",
    }.issubset({t["name"] for t in tools})

    stdio = OmniverseStdioMCPServer(mcp_server=server)
    res_uris = {
        r["uri"]
        for r in stdio.handle_request({"jsonrpc": "2.0", "id": 1, "method": "resources/list", "params": {}})["result"]["resources"]
    }
    assert len(res_uris) >= 23
    assert "omniverse://investments" in res_uris

    prompt_names = {
        p["name"]
        for p in stdio.handle_request({"jsonrpc": "2.0", "id": 2, "method": "prompts/list", "params": {}})["result"]["prompts"]
    }
    assert len(prompt_names) >= 20
    assert "supreme_v18b_investments" in prompt_names
    assert len(get_registered_tools()) >= 93

    nx = NexusControlHubEngine(repo_root=REPO_ROOT).get_overview()
    assert nx["totals"]["consoles_count"] >= 35
    assert "/investments" in {c["path"] for c in nx["consoles"]}

    orch = BuildEverythingOrchestrator(repo_root=REPO_ROOT)
    assert "investments_v18b" in [s["id"] for s in orch.list_stages(include_heavy=False, include_toolchains=False)]

    client = TestClient(create_app())
    assert client.get("/investments").status_code == 200
    assert client.get("/api/v1/investments/overview").json()["totals"]["asset_classes_count"] == 24
    assert client.get("/api/v1/investments/allocate?investable_capital_inr=1000000&horizon_years=10").json()["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert client.post("/api/v1/investments/rebalance-paper", json={"capital_inr": 1000000.0, "risk_profile": "BALANCED", "hitl_approved": False}).json()["mode"] == "PAPER_SIMULATION"
    assert client.get("/api/v1/investments/portable-prompt?include_body=false").json()["byte_count"] >= 16_000
    assert client.get("/api/v1/investments/prompt?fmt=markdown&include_body=false").json()["byte_count"] >= 4_000_000
    assert client.post("/api/v1/investments/build-everything", json={"output_dir": str(tmp_path / "api_v18")}).status_code == 200

    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "omniverse.cli",
            "investments",
            "--build-everything",
            "--output-dir",
            str(tmp_path / "cli_v18"),
            "--verify",
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=str(REPO_ROOT),
        timeout=300,
        check=False,
    )
    assert proc.returncode == 0, proc.stdout + "\n" + proc.stderr
    assert "INVESTMENTS_V18B_COMPLETE" in proc.stdout
    assert "VERIFIED" in proc.stdout
    man = json.loads((tmp_path / "cli_v18" / "INVESTMENTS_V18B_MANIFEST.json").read_text(encoding="utf-8"))
    assert man["asset_classes_count"] == 24
    assert man["strategies_count"] == 16
