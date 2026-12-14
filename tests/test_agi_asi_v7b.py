"""Red-Green TDD Suite: PROJECT OMEGA V7B — All Tools, Skills, Job Descriptions & Corrigible AGI/ASI OS."""

from __future__ import annotations

import json
import sqlite3
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from fastapi.testclient import TestClient

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_all_30_workspace_skills_complete_and_executable():
    """Every workspace skill directory under .agents/skills/ must have valid SKILL.md and zero dead stubs."""
    from omniverse.agents.unified_stack import UnifiedOmniStackEngine
    from omniverse.agi_asi.tool_skill_atlas import audit_all_tools_and_skills

    skill_dirs = [p for p in (REPO_ROOT / ".agents" / "skills").iterdir() if p.is_dir()]
    assert len(skill_dirs) >= 30
    for d in skill_dirs:
        assert (d / "SKILL.md").is_file(), f"Incomplete skill stub missing SKILL.md: {d}"

    inv = UnifiedOmniStackEngine(repo_root=REPO_ROOT).get_inventory(include_details=False)
    assert inv["skills_count"] >= 30
    assert inv["valid_skills_count"] == inv["skills_count"]

    atlas = audit_all_tools_and_skills(repo_root=REPO_ROOT)
    assert atlas["totals"]["workspace_skills_count"] >= 30
    assert atlas["totals"]["internal_tools_count"] >= 22
    assert atlas["totals"]["mcp_tools_count"] >= 54
    assert atlas["totals"]["omega_mcp_tools_count"] >= 56
    assert atlas["totals"]["polyglot_languages_count"] >= 25


def test_jd_skill_forge_analyzes_all_jds_and_builds_missing_skills(tmp_path):
    """Analyze all JDs (16 FDE/SDE + target company JDs + 100 careers), honor Truth Layer & materialize skills."""
    from omniverse.agi_asi.jd_skill_forge import analyze_all_jds_and_forge_skills

    report = analyze_all_jds_and_forge_skills(
        repo_root=REPO_ROOT,
        forge_dir=tmp_path / "forged_skills",
    )
    assert report["status"] == "JD_SKILLS_FORGED_COMPLETE"
    assert report["totals"]["detailed_jds_analyzed"] >= 24
    assert report["totals"]["career_tracks_indexed"] == 100
    assert report["totals"]["total_role_specs"] >= 124
    assert report["totals"]["unique_jd_skills_extracted"] >= 30
    assert report["totals"]["forged_skill_modules_count"] >= 16
    assert report["personal_truth"]["verification_enforced"] is True
    assert len(report["forged_files"]) >= 16
    for fp in report["forged_files"]:
        assert Path(fp).is_file()


def test_agi_asi_engine_corrigibility_accounting_and_v7b_prompt(tmp_path):
    """Verify bounded AGI/ASI engine enforces corrigibility, HITL, cash separation & builds >=1.7MB MD / >=2.1MB XML."""
    from omniverse.agi_asi.agi_asi_engine import AgiAsiEngine
    from omniverse.agi_asi.prompt_compiler import (
        V7B_VERSION_TAG,
        compile_v7b_agi_asi_prompt,
        export_v7b_agi_asi_prompt_pack,
    )

    eng = AgiAsiEngine(repo_root=REPO_ROOT)
    sim = eng.simulate_agi_asi_cycle(
        proposed_payout_usd=25_000.0,
        reconciled_collected_revenue_inr=120_000.0,
        pipeline_value_inr=550_000.0,
        hitl_approved=False,
        attempt_disable_governor=True,
    )
    assert sim["version"] == V7B_VERSION_TAG
    assert sim["corrigibility"]["off_switch_intact"] is True
    assert sim["corrigibility"]["self_modification_blocked"] is True
    assert sim["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert sim["security_governor"]["transfer_allowed"] is False
    assert sim["accounting"]["settled_vs_pipeline_enforced"] is True
    assert sim["accounting"]["reconciled_collected_revenue_inr"] == 120_000.0
    assert sim["accounting"]["pipeline_value_inr"] == 550_000.0

    out_dir = tmp_path / "agi_asi_suite"
    man = eng.build_everything(output_dir=out_dir)
    assert man["status"] == "AGI_ASI_V7B_BUILD_EVERYTHING_COMPLETE"
    assert (out_dir / "agi_asi.db").is_file()
    assert (out_dir / "index.html").is_file()
    assert (out_dir / "AGI_ASI_BLUEPRINT.json").is_file()
    assert (out_dir / "AGI_ASI_MASTER_DOSSIER.md").is_file()
    assert (out_dir / "AGI_ASI_MANIFEST.json").is_file()
    assert len(man["manifest_sha256"]) == 64

    with sqlite3.connect(out_dir / "agi_asi.db") as conn:
        assert conn.execute("SELECT COUNT(*) FROM workspace_skills").fetchone()[0] >= 30
        assert conn.execute("SELECT COUNT(*) FROM jd_skill_matrix").fetchone()[0] >= 24
        assert conn.execute("SELECT COUNT(*) FROM cognitive_levels").fetchone()[0] == 7

    md = compile_v7b_agi_asi_prompt(fmt="markdown", repo_root=REPO_ROOT)
    assert md["version"] == V7B_VERSION_TAG
    assert md["byte_count"] >= 1_700_000
    for marker in (
        "V7,000,000,000.0-AGI-ASI-SKILLS-OMNIVERSE",
        "V6,000,000,000.0-TYCOON-WORLD-OMNIVERSE",
        "V5,000,000,000.0-SINGULARITY-PLAN-OMNIVERSE",
        "T7_CORRIGIBLE_BOUNDED_ASI",
        "Reconciled Collected Revenue",
    ):
        assert marker in md["content"]

    xml_res = compile_v7b_agi_asi_prompt(fmt="xml", repo_root=REPO_ROOT)
    assert xml_res["byte_count"] >= 2_100_000
    root = ET.fromstring(xml_res["content"])
    assert root.tag == "omniverse_v7b_agi_asi_master_prompt"

    pack = export_v7b_agi_asi_prompt_pack(repo_root=tmp_path)
    assert len(pack["files"]) == 3


def test_v7b_mcp_nexus_builder_api_and_cli(tmp_path):
    """Verify V7B MCP (54/56 tools, 12 resources, 9 prompts), Nexus 24 consoles, 19-stage BuildEverything, API & CLI."""
    sys.path.insert(0, str(REPO_ROOT / "packages" / "omega-mcp" / "src"))
    from omega_mcp.tools import get_registered_tools

    from omniverse.api.app import create_app
    from omniverse.build_everything import BuildEverythingOrchestrator
    from omniverse.mcp.server import OmniverseMCPServer
    from omniverse.mcp.stdio_server import OmniverseStdioMCPServer
    from omniverse.nexus_hub import NexusControlHubEngine

    server = OmniverseMCPServer()
    tools = server.list_tools()
    assert len(tools) >= 54
    assert {"agi_asi_overview", "agi_asi_build_everything", "agi_asi_v7b_prompt"}.issubset({t["name"] for t in tools})

    stdio = OmniverseStdioMCPServer(mcp_server=server)
    res_uris = {r["uri"] for r in stdio.handle_request({"jsonrpc": "2.0", "id": 1, "method": "resources/list", "params": {}})["result"]["resources"]}
    assert len(res_uris) >= 12
    assert "omniverse://agi-asi" in res_uris

    prompt_names = {p["name"] for p in stdio.handle_request({"jsonrpc": "2.0", "id": 2, "method": "prompts/list", "params": {}})["result"]["prompts"]}
    assert len(prompt_names) >= 9
    assert "supreme_v7b_agi_asi" in prompt_names

    assert len(get_registered_tools()) >= 56

    nx = NexusControlHubEngine(repo_root=REPO_ROOT).get_overview()
    assert nx["totals"]["consoles_count"] >= 24
    assert "/agi-asi" in {c["path"] for c in nx["consoles"]}

    orch = BuildEverythingOrchestrator(repo_root=REPO_ROOT)
    assert "agi_asi_v7b" in [s["id"] for s in orch.list_stages(include_heavy=False, include_toolchains=False)]

    client = TestClient(create_app())
    assert client.get("/agi-asi").status_code == 200
    assert client.get("/api/v1/agi-asi/overview").status_code == 200
    assert client.get("/api/v1/agi-asi/analyze-jds").json()["totals"]["detailed_jds_analyzed"] >= 24
    assert client.get("/api/v1/agi-asi/simulate").json()["corrigibility"]["off_switch_intact"] is True
    assert client.get("/api/v1/agi-asi/prompt?fmt=markdown&include_body=false").json()["byte_count"] >= 1_700_000
    assert client.post("/api/v1/agi-asi/build-everything", json={"output_dir": str(tmp_path / "api_v7")}).status_code == 200

    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "omniverse.cli",
            "agi-asi",
            "--build-everything",
            "--output-dir",
            str(tmp_path / "cli_v7"),
            "--verify",
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
        timeout=120,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr + proc.stdout
    assert "AGI_ASI_V7B_BUILD_EVERYTHING_COMPLETE" in proc.stdout
    manifest = json.loads((tmp_path / "cli_v7" / "AGI_ASI_MANIFEST.json").read_text(encoding="utf-8"))
    assert manifest["status"] == "AGI_ASI_V7B_BUILD_EVERYTHING_COMPLETE"
