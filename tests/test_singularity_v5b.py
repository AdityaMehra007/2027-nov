"""Red-Green TDD Suite: PROJECT OMEGA V5B Singularity Master Plan, Prompt & Do-Everything Control Plane."""

from __future__ import annotations

import json
import sqlite3
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from fastapi.testclient import TestClient

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_v5b_master_plan_catalog_and_telemetry_snapshot():
    """Verify 12 execution phases, 7 time horizons & live cross-generation telemetry."""
    from omniverse.singularity_v5b.planner import (
        CROWN_LINEAGE_13,
        HORIZON_SCHEDULE_7,
        MASTER_PLAN_PHASES_12,
        SingularityV5BMasterPlanEngine,
    )

    assert len(MASTER_PLAN_PHASES_12) == 12
    assert len(HORIZON_SCHEDULE_7) == 7
    assert len(CROWN_LINEAGE_13) == 13

    plan = SingularityV5BMasterPlanEngine(repo_root=REPO_ROOT).generate_master_plan()
    assert plan["version"] == "V5,000,000,000.0-SINGULARITY-PLAN-OMNIVERSE"
    assert plan["totals"]["phases_count"] == 12
    assert plan["totals"]["horizons_count"] == 7
    assert plan["totals"]["skills_count"] >= 17
    assert plan["totals"]["agent_os_count"] == 25
    assert plan["totals"]["swarm_fleet_count"] == 8
    assert plan["totals"]["mcp_tools_count"] >= 42
    assert plan["totals"]["dev_universe_resources"] >= 40000
    assert plan["totals"]["careers_count"] == 100
    assert plan["totals"]["profit_ladder_levels"] == 11
    assert plan["security_and_accounting"]["settled_vs_pipeline_enforced"] is True
    assert plan["security_and_accounting"]["hitl_governor_enabled"] is True


def test_v5b_build_everything_sqlite_html_and_manifest(tmp_path):
    """Verify V5B suite materialization (SQLite DB, Master Plan MD, Warplan JSON, HTML cockpit & SHA-256 manifest)."""
    from omniverse.singularity_v5b.planner import SingularityV5BMasterPlanEngine

    out = tmp_path / "v5b_suite"
    man = SingularityV5BMasterPlanEngine(repo_root=REPO_ROOT).build_everything(output_dir=out)

    assert man["status"] == "SINGULARITY_V5B_BUILD_EVERYTHING_COMPLETE"
    assert man["phases_count"] == 12
    assert man["horizons_count"] == 7
    assert (out / "singularity_v5b.db").is_file()
    assert (out / "V5B_MASTER_EXECUTION_PLAN.md").is_file()
    assert (out / "V5B_WARPLAN_ROADMAP.json").is_file()
    assert (out / "index.html").is_file()
    assert (out / "V5B_MANIFEST.json").is_file()

    with sqlite3.connect(out / "singularity_v5b.db") as conn:
        assert conn.execute("SELECT COUNT(*) FROM master_plan_phases").fetchone()[0] == 12
        assert conn.execute("SELECT COUNT(*) FROM horizon_milestones").fetchone()[0] == 7
        assert conn.execute("SELECT COUNT(*) FROM crown_lineage").fetchone()[0] == 13


def test_v5b_supreme_prompt_markdown_and_valid_xml(tmp_path):
    """Verify V5B Markdown (>1.07 MB) and validated XML (>1.46 MB) unite Plan + V4B + V3B + V2B + V1B."""
    from omniverse.singularity_v5b.prompt_compiler import (
        V5B_VERSION_TAG,
        compile_v5b_master_prompt,
        export_v5b_master_prompt_pack,
    )

    md = compile_v5b_master_prompt(fmt="markdown", repo_root=REPO_ROOT)
    assert md["version"] == V5B_VERSION_TAG
    assert md["byte_count"] >= 1_070_000
    for marker in (
        "V5,000,000,000.0-SINGULARITY-PLAN-OMNIVERSE",
        "PLAN-01",
        "PLAN-12",
        "V4,000,000,000.0-HACKER-DEV-OMNIVERSE",
        "V3,000,000,000.0-OMEGA-INFINITY-GLOBAL-OS",
        "Reconciled Collected Revenue",
    ):
        assert marker in md["content"]

    xml_res = compile_v5b_master_prompt(fmt="xml", repo_root=REPO_ROOT)
    assert xml_res["byte_count"] >= 1_460_000
    root = ET.fromstring(xml_res["content"])
    assert root.tag == "omniverse_v5b_singularity_master_prompt"

    pack = export_v5b_master_prompt_pack(repo_root=tmp_path)
    assert len(pack["files"]) == 3
    for fp in pack["files"]:
        assert Path(fp).is_file()


def test_v5b_skill_mcp_api_and_cli(tmp_path):
    """Verify 17th skill, >=42 Omniverse MCP tools, >=44 omega-mcp tools, FastAPI /singularity-v5b & CLI."""
    from omega_mcp.tools import get_registered_tools

    from omniverse.api.app import create_app
    from omniverse.mcp.server import OmniverseMCPServer
    from omniverse.mcp.stdio_server import OmniverseStdioMCPServer

    skill_md = REPO_ROOT / ".agents" / "skills" / "singularity-v5b-plan" / "SKILL.md"
    assert skill_md.is_file()
    assert "name: singularity-v5b-plan" in skill_md.read_text(encoding="utf-8")

    mcp = OmniverseMCPServer()
    tools = mcp.list_tools()
    tool_names = {t["name"] for t in tools}
    assert len(tools) >= 42
    assert {"singularity_v5b_plan", "singularity_v5b_build_everything", "singularity_v5b_master_prompt"} <= tool_names

    mcp_plan = mcp.call_tool("singularity_v5b_plan", {})
    assert mcp_plan["totals"]["phases_count"] == 12

    stdio = OmniverseStdioMCPServer(mcp_server=mcp)
    res_list = stdio.handle_request({"jsonrpc": "2.0", "id": 1, "method": "resources/list", "params": {}})
    assert any(r["uri"] == "omniverse://v5b-plan" for r in res_list["result"]["resources"])
    pr_list = stdio.handle_request({"jsonrpc": "2.0", "id": 2, "method": "prompts/list", "params": {}})
    assert any(p["name"] == "supreme_v5b_singularity" for p in pr_list["result"]["prompts"])

    assert len(get_registered_tools()) >= 44

    client = TestClient(create_app())
    r_plan = client.get("/api/v1/singularity-v5b/plan")
    assert r_plan.status_code == 200
    assert r_plan.json()["totals"]["phases_count"] == 12

    r_build = client.post(
        "/api/v1/singularity-v5b/build-everything",
        json={"output_dir": str(tmp_path / "api_v5b")},
    )
    assert r_build.status_code == 200
    assert r_build.json()["phases_count"] == 12

    r_pr = client.get("/api/v1/singularity-v5b/prompt?fmt=markdown&include_body=false")
    assert r_pr.status_code == 200
    assert r_pr.json()["byte_count"] >= 1_070_000

    r_ui = client.get("/singularity-v5b")
    assert r_ui.status_code == 200
    assert "V5,000,000,000.0" in r_ui.text

    cli_dir = tmp_path / "cli_v5b"
    cli = subprocess.run(
        [
            sys.executable,
            "-m",
            "omniverse.cli",
            "singularity-v5b",
            "--build-everything",
            "--output-dir",
            str(cli_dir),
            "--verify",
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
        timeout=60,
        check=False,
    )
    assert cli.returncode == 0
    assert "VERIFIED" in cli.stdout
    manifest = json.loads((cli_dir / "V5B_MANIFEST.json").read_text(encoding="utf-8"))
    assert manifest["phases_count"] == 12
