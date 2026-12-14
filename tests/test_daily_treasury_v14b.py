"""Red-Green TDD Suite: PROJECT OMEGA V14B — Global Incomes, Outcomes & Daily Treasury OS."""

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


def test_incomes_18_outcomes_18_and_global_money_74_catalog():
    """Verify Past/Present/Future 18 income archetypes, 18 outcome models & composed 74 Global Money mechanisms."""
    from omniverse.daily_treasury_outcomes.catalog import (
        list_all_global_incomes_and_outcomes,
        list_incomes_evolution_18,
        list_outcomes_matrix_18,
    )

    incomes = list_incomes_evolution_18()
    outcomes = list_outcomes_matrix_18()
    combined = list_all_global_incomes_and_outcomes()

    assert len(incomes) == 18
    assert {i.era for i in incomes} == {"PAST", "PRESENT", "FUTURE"}
    assert len(outcomes) == 18
    assert {o.era for o in outcomes} == {"PAST", "PRESENT", "FUTURE"}
    assert combined["totals"]["global_money_mechanisms_count"] == 74
    assert combined["totals"]["zero_speculative_guarantees"] is True


def test_daily_treasury_sandbox_ledger_daily_plan_and_cash_isolation(tmp_path):
    """Verify sandbox simulation ledger separation, negative rejections, daily money playbook & HITL gate."""
    from omniverse.daily_treasury_outcomes.engine import DailyTreasuryOutcomesEngine

    eng = DailyTreasuryOutcomesEngine(repo_root=REPO_ROOT)

    with pytest.raises(ValueError):
        eng.record_ledger_event(
            db_path=tmp_path / "err.db",
            entry_type="SETTLED_INCOME",
            description="Invalid negative",
            amount_inr=-50.0,
            is_sandbox=True,
        )

    plan = eng.build_daily_money_execution_plan(target_daily_inr=5_000.0, hitl_approved=False)
    assert plan["target_daily_inr"] == 5_000.0
    assert len(plan["daily_action_steps"]) >= 4
    assert len(plan["recommended_high_margin_mechanisms"]) >= 5
    assert plan["accounting"]["settled_vs_pipeline_enforced"] is True
    assert plan["accounting"]["real_settled_revenue_inr"] == 0.0
    assert plan["accounting"]["projected_pipeline_daily_target_inr"] == 5_000.0
    assert plan["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert plan["security_governor"]["live_outreach_or_payout_allowed"] is False

    cycle = eng.run_daily_operating_cycle(hitl_approved=False, ledger_db_path=tmp_path / "cycle.db")
    assert cycle["accounting"]["real_settled_revenue_inr"] == 0.0
    assert cycle["accounting"]["settled_vs_pipeline_enforced"] is True
    assert cycle["sandbox_verification"]["mode"] == "SANDBOX_SIMULATION"
    assert cycle["sandbox_verification"]["sandbox_net_inr"] > 0.0
    assert cycle["sandbox_verification"]["sandbox_pipeline_inr"] > 0.0
    assert cycle["security_governor"]["status"] == "GATED_PENDING_APPROVAL"


def test_daily_treasury_build_everything_sqlite_html_and_v14b_prompts(tmp_path):
    """Materialize 18 income scripts, SQLite DB, War Room HTML & V14B + portable prompts."""
    from omniverse.daily_treasury_outcomes.engine import DailyTreasuryOutcomesEngine
    from omniverse.daily_treasury_outcomes.prompt_compiler import (
        V14B_VERSION_TAG,
        compile_standalone_portable_incomes_outcomes_prompt,
        compile_v14b_daily_treasury_prompt,
        export_v14b_daily_treasury_prompt_pack,
    )

    out = tmp_path / "daily_treasury_suite"
    man = DailyTreasuryOutcomesEngine(repo_root=REPO_ROOT).build_everything(output_dir=out)

    assert man["status"] == "DAILY_TREASURY_V14B_COMPLETE"
    assert man["incomes_evolution_count"] == 18
    assert man["outcomes_matrix_count"] == 18
    assert man["global_money_mechanisms_count"] == 74
    assert (out / "daily_treasury.db").is_file()
    assert (out / "index.html").is_file()
    assert (out / "DAILY_TREASURY_BLUEPRINT.json").is_file()
    assert (out / "DAILY_TREASURY_DOSSIER.md").is_file()
    assert (out / "DAILY_TREASURY_MANIFEST.json").is_file()
    assert len(list((out / "incomes").glob("*.py"))) == 18
    assert len(man["manifest_sha256"]) == 64

    with sqlite3.connect(out / "daily_treasury.db") as conn:
        assert conn.execute("SELECT COUNT(*) FROM incomes_evolution_18").fetchone()[0] == 18
        assert conn.execute("SELECT COUNT(*) FROM outcomes_18").fetchone()[0] == 18
        assert conn.execute("SELECT COUNT(*) FROM global_money_universe_74").fetchone()[0] == 74
        assert conn.execute("SELECT COUNT(*) FROM profit_ladder_11").fetchone()[0] == 11

    portable = compile_standalone_portable_incomes_outcomes_prompt(repo_root=REPO_ROOT)
    assert 12_000 <= portable["byte_count"] <= 150_000
    assert "Reconciled Collected Revenue" in portable["content"]
    assert "SecurityGovernor" in portable["content"]

    md = compile_v14b_daily_treasury_prompt(fmt="markdown", repo_root=REPO_ROOT)
    assert md["version"] == V14B_VERSION_TAG
    assert md["byte_count"] >= 2_950_000
    for marker in (
        "V14,000,000,000.0-GLOBAL-INCOMES-OUTCOMES-DAILY-TREASURY-OMNIVERSE",
        "V13,000,000,000.0-QUESTION-BANK-WORKFLOW-AUTOMATION-OMNIVERSE",
        "V12,000,000,000.0-TRILLION-CONGLOMERATE-CORPUS-OMNIVERSE",
        "Reconciled Collected Revenue",
        "SecurityGovernor",
    ):
        assert marker in md["content"]

    xml_res = compile_v14b_daily_treasury_prompt(fmt="xml", repo_root=REPO_ROOT)
    assert xml_res["byte_count"] >= 9_600_000
    root = ET.fromstring(xml_res["content"])
    assert root.tag == "omniverse_v14b_daily_treasury_prompt"

    pack = export_v14b_daily_treasury_prompt_pack(repo_root=tmp_path)
    assert len(pack["files"]) == 4


def test_v14b_skill37_mcp_nexus_builder_api_and_cli(tmp_path):
    """Verify Skill #37, MCP (75/77 tools, 19 resources, 16 prompts), Nexus 31 consoles, 26-stage Builder, API & CLI."""
    sys.path.insert(0, str(REPO_ROOT / "packages" / "omega-mcp" / "src"))
    from omega_mcp.tools import get_registered_tools

    from omniverse.agents.unified_stack import UnifiedOmniStackEngine
    from omniverse.api.app import create_app
    from omniverse.build_everything import BuildEverythingOrchestrator
    from omniverse.mcp.server import OmniverseMCPServer
    from omniverse.mcp.stdio_server import OmniverseStdioMCPServer
    from omniverse.nexus_hub import NexusControlHubEngine

    skill_md = REPO_ROOT / ".agents" / "skills" / "daily-incomes-outcomes" / "SKILL.md"
    assert skill_md.is_file()
    assert UnifiedOmniStackEngine(repo_root=REPO_ROOT).get_inventory(include_details=False)["skills_count"] >= 37

    server = OmniverseMCPServer()
    tools = server.list_tools()
    assert len(tools) >= 75
    assert {
        "daily_treasury_overview",
        "daily_treasury_daily_plan",
        "daily_treasury_build_everything",
    }.issubset({t["name"] for t in tools})

    stdio = OmniverseStdioMCPServer(mcp_server=server)
    res_uris = {r["uri"] for r in stdio.handle_request({"jsonrpc": "2.0", "id": 1, "method": "resources/list", "params": {}})["result"]["resources"]}
    assert len(res_uris) >= 19
    assert "omniverse://daily-treasury" in res_uris

    prompt_names = {p["name"] for p in stdio.handle_request({"jsonrpc": "2.0", "id": 2, "method": "prompts/list", "params": {}})["result"]["prompts"]}
    assert len(prompt_names) >= 16
    assert "supreme_v14b_daily_treasury" in prompt_names

    assert len(get_registered_tools()) >= 77

    nx = NexusControlHubEngine(repo_root=REPO_ROOT).get_overview()
    assert nx["totals"]["consoles_count"] >= 31
    assert "/daily-treasury" in {c["path"] for c in nx["consoles"]}

    orch = BuildEverythingOrchestrator(repo_root=REPO_ROOT)
    assert "daily_treasury_v14b" in [s["id"] for s in orch.list_stages(include_heavy=False, include_toolchains=False)]

    client = TestClient(create_app())
    assert client.get("/daily-treasury").status_code == 200
    assert client.get("/api/v1/daily-treasury/overview").json()["totals"]["incomes_evolution_count"] == 18
    assert client.get("/api/v1/daily-treasury/daily-plan?target_daily_inr=5000").json()["accounting"]["real_settled_revenue_inr"] == 0.0
    assert client.get("/api/v1/daily-treasury/cycle").json()["sandbox_verification"]["mode"] == "SANDBOX_SIMULATION"
    assert client.get("/api/v1/daily-treasury/prompt?fmt=markdown&include_body=false").json()["byte_count"] >= 2_950_000
    assert client.get("/api/v1/daily-treasury/portable-prompt?include_body=false").json()["byte_count"] >= 12_000
    assert client.post("/api/v1/daily-treasury/build-everything", json={"output_dir": str(tmp_path / "api_v14")}).status_code == 200

    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "omniverse.cli",
            "daily-treasury",
            "--build-everything",
            "--output-dir",
            str(tmp_path / "cli_v14"),
            "--verify",
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
        timeout=120,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr + proc.stdout
    assert "DAILY_TREASURY_V14B_COMPLETE" in proc.stdout
    man = json.loads((tmp_path / "cli_v14" / "DAILY_TREASURY_MANIFEST.json").read_text(encoding="utf-8"))
    assert man["incomes_evolution_count"] == 18
    assert man["global_money_mechanisms_count"] == 74
