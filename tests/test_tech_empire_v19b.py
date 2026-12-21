"""Red-Green TDD Suite: PROJECT OMEGA V19B — Global Tech Empire, GCC, MNC & Startup OS."""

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


def test_v19b_24_projects_18_orgs_12_engines_universe():
    """Verify 24 Past/Present/Future projects, 18 GCC/MNC/Startup archetypes & 12 core tech engines."""
    from omniverse.tech_empire_v19b.universe import (
        CORE_COMPANY_ENGINES_12,
        FLAGSHIP_PROJECTS_24,
        GCC_MNC_STARTUP_ARCHETYPES_18,
        list_full_tech_empire_universe,
    )

    assert len(FLAGSHIP_PROJECTS_24) == 24
    assert [p.project_id for p in FLAGSHIP_PROJECTS_24] == [f"EMP-{i:02d}" for i in range(1, 25)]
    assert {p.era for p in FLAGSHIP_PROJECTS_24} == {"PAST", "PRESENT", "FUTURE"}
    assert len(GCC_MNC_STARTUP_ARCHETYPES_18) == 18
    assert [o.org_id for o in GCC_MNC_STARTUP_ARCHETYPES_18] == [f"ORG-{i:02d}" for i in range(1, 19)]
    assert {o.org_type for o in GCC_MNC_STARTUP_ARCHETYPES_18} == {"GCC", "MNC", "STARTUP"}
    assert len(CORE_COMPANY_ENGINES_12) == 12
    assert [e.engine_id for e in CORE_COMPANY_ENGINES_12] == [f"ENG-{i:02d}" for i in range(1, 13)]

    uni = list_full_tech_empire_universe()
    assert uni["totals"]["flagship_projects_count"] == 24
    assert uni["totals"]["era_counts"] == {"PAST": 8, "PRESENT": 8, "FUTURE": 8}
    assert uni["totals"]["org_archetypes_count"] == 18
    assert uni["totals"]["org_type_counts"] == {"GCC": 6, "MNC": 6, "STARTUP": 6}
    assert uni["totals"]["company_engines_count"] == 12
    assert uni["invariants"]["settled_vs_pipeline_enforced"] is True
    assert uni["invariants"]["security_governor_hitl_required"] is True


def test_v19b_architect_simulation_hash_chain_and_hitl_isolation(tmp_path):
    """Verify strict input validation, budget math, hash-chained SQLite WAL simulation & HITL firewall."""
    from omniverse.tech_empire_v19b.engine import TechEmpireV19BEngine

    eng = TechEmpireV19BEngine(repo_root=REPO_ROOT)

    with pytest.raises(ValueError):
        eng.architect_company_blueprint(company_mode="INVALID_MODE", target_scale="SEED", budget_usd=100_000.0)

    with pytest.raises(ValueError):
        eng.architect_company_blueprint(company_mode="STARTUP", target_scale="TINY", budget_usd=100_000.0)

    with pytest.raises(ValueError):
        eng.architect_company_blueprint(company_mode="GCC", target_scale="GROWTH", budget_usd=0.0)

    bp = eng.architect_company_blueprint(
        company_mode="HYBRID_EMPIRE",
        target_scale="GLOBAL_CONGLOMERATE",
        budget_usd=50_000_000.0,
        hitl_approved=False,
    )
    assert bp["selected_projects_count"] == 24
    assert bp["selected_orgs_count"] == 18
    assert bp["selected_engines_count"] == 12
    assert abs(sum(bp["budget_allocation_pct"].values()) - 100.0) < 0.01
    assert bp["accounting"]["settled_vs_pipeline_enforced"] is True
    assert bp["accounting"]["real_settled_revenue_inr"] == 0.0
    assert bp["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert bp["security_governor"]["live_infra_provisioning_allowed"] is False

    sim_db = tmp_path / "sim.db"
    s1 = eng.run_empire_simulation(company_mode="GCC", target_scale="GROWTH", budget_usd=5_000_000.0, db_path=sim_db)
    s2 = eng.run_empire_simulation(company_mode="STARTUP", target_scale="SEED", budget_usd=1_000_000.0, db_path=sim_db)
    assert s1["mode"] == "SANDBOX_SIMULATION_ONLY"
    assert s1["live_infra_deployments_executed"] == 0
    assert s1["hash_chain_intact"] is True
    assert s2["prev_hash"] == s1["entry_hash"]
    assert s2["hash_chain_intact"] is True
    assert s2["accounting"]["real_settled_revenue_inr"] == 0.0


def test_v19b_build_everything_sqlite_scripts_html_and_prompts_exceed_v18b(tmp_path):
    """Materialize 24 project scripts, SQLite DB, HTML War Room & V19B > V18B prompts."""
    from omniverse.investments_v18b.prompt_compiler import (
        compile_v18b_investments_prompt,
    )
    from omniverse.tech_empire_v19b.engine import (
        V19B_VERSION_TAG,
        TechEmpireV19BEngine,
    )
    from omniverse.tech_empire_v19b.prompt_compiler import (
        compile_portable_v19b_tech_empire_prompt,
        compile_v19b_tech_empire_prompt,
        export_v19b_tech_empire_prompt_pack,
    )

    out = tmp_path / "tech_empire_v19b_suite"
    man = TechEmpireV19BEngine(repo_root=REPO_ROOT).build_everything(output_dir=out)

    assert man["status"] == "TECH_EMPIRE_V19B_COMPLETE"
    assert man["flagship_projects_count"] == 24
    assert man["org_archetypes_count"] == 18
    assert man["company_engines_count"] == 12
    assert man["project_scripts_count"] == 24
    assert man["real_settled_revenue_inr"] == 0.0
    assert man["hash_chain_intact"] is True
    assert len(man["manifest_sha256"]) == 64

    assert (out / "tech_empire_v19b.db").is_file()
    assert (out / "index.html").is_file()
    assert (out / "TECH_EMPIRE_V19B_BLUEPRINT.json").is_file()
    assert (out / "TECH_EMPIRE_V19B_DOSSIER.md").is_file()
    assert (out / "TECH_EMPIRE_V19B_MANIFEST.json").is_file()
    assert len(list((out / "projects").glob("*.py"))) == 24

    with sqlite3.connect(out / "tech_empire_v19b.db") as conn:
        assert conn.execute("SELECT COUNT(*) FROM flagship_projects_24").fetchone()[0] == 24
        assert conn.execute("SELECT COUNT(*) FROM org_archetypes_18").fetchone()[0] == 18
        assert conn.execute("SELECT COUNT(*) FROM company_engines_12").fetchone()[0] == 12
        assert conn.execute("SELECT COUNT(*) FROM empire_simulations").fetchone()[0] >= 1

    portable = compile_portable_v19b_tech_empire_prompt(repo_root=REPO_ROOT)
    assert 16_000 <= portable["byte_count"] <= 220_000
    for marker in ("SecurityGovernor", "Reconciled Collected Revenue", "EMP-01", "EMP-24", "ORG-01", "ORG-18", "ENG-01", "ENG-12"):
        assert marker in portable["content"]

    v18_md = compile_v18b_investments_prompt(fmt="markdown", repo_root=REPO_ROOT)
    v18_xml = compile_v18b_investments_prompt(fmt="xml", repo_root=REPO_ROOT)

    md = compile_v19b_tech_empire_prompt(fmt="markdown", repo_root=REPO_ROOT)
    assert md["version"] == V19B_VERSION_TAG
    assert md["byte_count"] > v18_md["byte_count"]
    assert md["byte_count"] >= 4_150_000
    for marker in (
        V19B_VERSION_TAG,
        "V18,000,000,000.0-GLOBAL-INVESTMENTS-PORTFOLIO-OS-OMNIVERSE",
        "V17,000,000,000.0-SUPREME-HACKER-DEV-EVERYTHING-OMNIVERSE",
        "Reconciled Collected Revenue",
        "SecurityGovernor",
    ):
        assert marker in md["content"]

    xml_res = compile_v19b_tech_empire_prompt(fmt="xml", repo_root=REPO_ROOT)
    assert xml_res["byte_count"] > v18_xml["byte_count"]
    assert xml_res["byte_count"] >= 13_700_000
    root = ET.fromstring(xml_res["content"])
    assert root.tag == "omniverse_v19b_tech_empire_prompt"

    pack = export_v19b_tech_empire_prompt_pack(repo_root=tmp_path)
    assert len(pack["files"]) == 4
    for fp in pack["files"]:
        assert Path(fp).is_file()


def test_v19b_skill42_mcp_nexus_builder_api_and_cli(tmp_path):
    """Verify Skill #42, MCP (95/97 tools, 24 resources, 21 prompts), Nexus 36 consoles, Builder, API & CLI."""
    sys.path.insert(0, str(REPO_ROOT / "packages" / "omega-mcp" / "src"))
    from omega_mcp.tools import get_registered_tools

    from omniverse.agents.unified_stack import UnifiedOmniStackEngine
    from omniverse.api.app import create_app
    from omniverse.build_everything import BuildEverythingOrchestrator
    from omniverse.mcp.server import OmniverseMCPServer
    from omniverse.mcp.stdio_server import OmniverseStdioMCPServer
    from omniverse.nexus_hub import NexusControlHubEngine

    skill_md = REPO_ROOT / ".agents" / "skills" / "global-tech-empire-os" / "SKILL.md"
    assert skill_md.is_file()
    assert UnifiedOmniStackEngine(repo_root=REPO_ROOT).get_inventory(include_details=False)["skills_count"] >= 42

    server = OmniverseMCPServer()
    tools = server.list_tools()
    assert len(tools) >= 95
    assert {
        "tech_empire_overview",
        "tech_empire_architect",
        "tech_empire_simulate",
        "tech_empire_build_everything",
    }.issubset({t["name"] for t in tools})

    stdio = OmniverseStdioMCPServer(mcp_server=server)
    res_uris = {
        r["uri"]
        for r in stdio.handle_request({"jsonrpc": "2.0", "id": 1, "method": "resources/list", "params": {}})["result"]["resources"]
    }
    assert len(res_uris) >= 24
    assert "omniverse://tech-empire" in res_uris

    prompt_names = {
        p["name"]
        for p in stdio.handle_request({"jsonrpc": "2.0", "id": 2, "method": "prompts/list", "params": {}})["result"]["prompts"]
    }
    assert len(prompt_names) >= 21
    assert "supreme_v19b_tech_empire" in prompt_names
    assert len(get_registered_tools()) >= 97

    nx = NexusControlHubEngine(repo_root=REPO_ROOT).get_overview()
    assert nx["totals"]["consoles_count"] >= 36
    assert "/tech-empire" in {c["path"] for c in nx["consoles"]}

    orch = BuildEverythingOrchestrator(repo_root=REPO_ROOT)
    assert "tech_empire_v19b" in [s["id"] for s in orch.list_stages(include_heavy=False, include_toolchains=False)]

    client = TestClient(create_app())
    assert client.get("/tech-empire").status_code == 200
    assert client.get("/api/v1/tech-empire/overview").json()["totals"]["flagship_projects_count"] == 24
    assert client.get("/api/v1/tech-empire/architect?company_mode=HYBRID_EMPIRE&budget_usd=5000000").json()["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert client.post("/api/v1/tech-empire/simulate", json={"company_mode": "GCC", "target_scale": "GROWTH", "budget_usd": 5_000_000.0, "hitl_approved": False}).json()["mode"] == "SANDBOX_SIMULATION_ONLY"
    assert client.get("/api/v1/tech-empire/portable-prompt?include_body=false").json()["byte_count"] >= 16_000
    assert client.get("/api/v1/tech-empire/prompt?fmt=markdown&include_body=false").json()["byte_count"] >= 4_150_000
    assert client.post("/api/v1/tech-empire/build-everything", json={"output_dir": str(tmp_path / "api_v19")}).status_code == 200

    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "omniverse.cli",
            "tech-empire",
            "--build-everything",
            "--output-dir",
            str(tmp_path / "cli_v19"),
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
    assert "TECH_EMPIRE_V19B_COMPLETE" in proc.stdout
    assert "VERIFIED" in proc.stdout
    man = json.loads((tmp_path / "cli_v19" / "TECH_EMPIRE_V19B_MANIFEST.json").read_text(encoding="utf-8"))
    assert man["flagship_projects_count"] == 24
    assert man["org_archetypes_count"] == 18
    assert man["company_engines_count"] == 12
