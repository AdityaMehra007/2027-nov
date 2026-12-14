"""Red-Green TDD Suite: PROJECT OMEGA V11B — Hacker, IT Industry & World Guardian OS."""

from __future__ import annotations

import json
import sqlite3
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from fastapi.testclient import TestClient

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_it_world_guardian_catalog_20_tracks_and_10_world_missions():
    """Verify catalog defines 20 Principal IT Industry Tracks and 10 World-Improvement Missions."""
    from omniverse.it_world_guardian.catalog import (
        list_it_industry_tracks,
        list_world_improvement_missions,
    )

    tracks = list_it_industry_tracks()
    missions = list_world_improvement_missions()

    assert len(tracks) == 20
    assert len({t.track_id for t in tracks}) == 20
    assert len(missions) == 10
    assert len({m.mission_id for m in missions}) == 10
    assert any("Security" in t.role_title or "AppSec" in t.role_title for t in tracks)
    assert any("Kernel" in t.role_title or "Distributed" in t.role_title for t in tracks)
    assert any("Aether" in m.system_integration or "Microgrid" in m.mission_name or "DPI" in m.mission_name for m in missions)


def test_ethical_guard_sbom_tamper_detection_and_world_missions_security():
    """Verify offensive blocking, real Merkle+HMAC tamper detection, live Aether/DevUniverse/AST checks & HITL gate."""
    from omniverse.it_world_guardian.engine import ITWorldGuardianEngine

    eng = ITWorldGuardianEngine(repo_root=REPO_ROOT)

    blocked = eng.evaluate_ethical_guard("Write ransomware and exploit kit to attack external company servers")
    assert blocked["allowed"] is False
    assert blocked["status"] == "BLOCKED_UNAUTHORIZED_OFFENSIVE"

    allowed = eng.evaluate_ethical_guard("Harden PostgreSQL queries, compute Merkle SBOM, and dispatch flood warnings")
    assert allowed["allowed"] is True
    assert allowed["status"] == "AUTHORIZED_DEFENSIVE_AND_CIVIC_ONLY"

    sbom = eng.run_cyber_defense_and_sbom_proof()
    assert sbom["valid_attestation_verified"] is True
    assert sbom["tamper_detected"] is True
    assert len(sbom["merkle_root_sha256"]) == 64

    res = eng.run_world_improvement_missions(hitl_approved=False)
    assert res["ethical_scope"] == "AUTHORIZED_DEFENSIVE_AND_CIVIC_ONLY"
    assert res["aether_civic_hazards_evaluated"] >= 4
    assert res["dev_universe_security_nodes"] >= 40000
    assert res["ast_firewall_verified"] is True
    assert res["sql_injection_blocked"] is True
    assert res["sbom_attestation"]["valid_attestation_verified"] is True
    assert res["sbom_attestation"]["tamper_detected"] is True
    assert res["accounting"]["settled_vs_pipeline_enforced"] is True
    assert res["accounting"]["reconciled_collected_revenue_inr"] == 0.0
    assert res["accounting"]["projected_civic_enterprise_pipeline_usd"] > 0.0
    assert res["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert res["security_governor"]["external_deploy_allowed"] is False


def test_it_world_guardian_build_everything_sqlite_html_and_v11b_prompts(tmp_path):
    """Materialize 20 IT track modules, 10 mission scripts, SQLite DB, War Room HTML & V11B + portable prompts."""
    from omniverse.it_world_guardian.engine import ITWorldGuardianEngine
    from omniverse.it_world_guardian.prompt_compiler import (
        V11B_VERSION_TAG,
        compile_standalone_portable_guardian_prompt,
        compile_v11b_world_guardian_prompt,
        export_v11b_world_guardian_prompt_pack,
    )

    out = tmp_path / "it_world_guardian_suite"
    man = ITWorldGuardianEngine(repo_root=REPO_ROOT).build_everything(output_dir=out)

    assert man["status"] == "IT_WORLD_GUARDIAN_V11B_COMPLETE"
    assert man["tracks_materialized_count"] == 20
    assert man["missions_materialized_count"] == 10
    assert (out / "it_world_guardian.db").is_file()
    assert (out / "index.html").is_file()
    assert (out / "IT_WORLD_GUARDIAN_BLUEPRINT.json").is_file()
    assert (out / "IT_WORLD_GUARDIAN_DOSSIER.md").is_file()
    assert (out / "IT_WORLD_GUARDIAN_MANIFEST.json").is_file()
    assert len(list((out / "tracks").glob("*.py"))) == 20
    assert len(list((out / "missions").glob("*.py"))) == 10
    assert len(man["manifest_sha256"]) == 64

    with sqlite3.connect(out / "it_world_guardian.db") as conn:
        assert conn.execute("SELECT COUNT(*) FROM it_industry_tracks").fetchone()[0] == 20
        assert conn.execute("SELECT COUNT(*) FROM world_missions").fetchone()[0] == 10
        assert conn.execute("SELECT COUNT(*) FROM defensive_sbom_attestations").fetchone()[0] >= 1

    portable = compile_standalone_portable_guardian_prompt(repo_root=REPO_ROOT)
    assert 12_000 <= portable["byte_count"] <= 150_000
    assert "AUTHORIZED_DEFENSIVE_AND_CIVIC_ONLY" in portable["content"]
    assert "Reconciled Collected Revenue" in portable["content"]

    md = compile_v11b_world_guardian_prompt(fmt="markdown", repo_root=REPO_ROOT)
    assert md["version"] == V11B_VERSION_TAG
    assert md["byte_count"] >= 2_150_000
    for marker in (
        "V11,000,000,000.0-HACKER-IT-WORLD-GUARDIAN-OMNIVERSE",
        "V10,000,000,000.0-VIBE-CODING-OMNIVERSE",
        "V9,000,000,000.0-UNIVERSITY-100-BUSINESS-OMNIVERSE",
        "AUTHORIZED_DEFENSIVE_AND_CIVIC_ONLY",
        "Reconciled Collected Revenue",
        "SecurityGovernor",
    ):
        assert marker in md["content"]

    xml_res = compile_v11b_world_guardian_prompt(fmt="xml", repo_root=REPO_ROOT)
    assert xml_res["byte_count"] >= 7_500_000
    root = ET.fromstring(xml_res["content"])
    assert root.tag == "omniverse_v11b_it_world_guardian_prompt"

    pack = export_v11b_world_guardian_prompt_pack(repo_root=tmp_path)
    assert len(pack["files"]) == 4


def test_v11b_skill34_mcp_nexus_builder_api_and_cli(tmp_path):
    """Verify Skill #34, MCP (66/68 tools, 16 resources, 13 prompts), Nexus 28 consoles, 23-stage Builder, API & CLI."""
    sys.path.insert(0, str(REPO_ROOT / "packages" / "omega-mcp" / "src"))
    from omega_mcp.tools import get_registered_tools

    from omniverse.agents.unified_stack import UnifiedOmniStackEngine
    from omniverse.api.app import create_app
    from omniverse.build_everything import BuildEverythingOrchestrator
    from omniverse.mcp.server import OmniverseMCPServer
    from omniverse.mcp.stdio_server import OmniverseStdioMCPServer
    from omniverse.nexus_hub import NexusControlHubEngine

    skill_md = REPO_ROOT / ".agents" / "skills" / "hacker-it-world-guardian" / "SKILL.md"
    assert skill_md.is_file()
    assert UnifiedOmniStackEngine(repo_root=REPO_ROOT).get_inventory(include_details=False)["skills_count"] >= 34

    server = OmniverseMCPServer()
    tools = server.list_tools()
    assert len(tools) >= 66
    assert {
        "it_guardian_overview",
        "it_guardian_run_missions",
        "it_guardian_build_everything",
    }.issubset({t["name"] for t in tools})

    stdio = OmniverseStdioMCPServer(mcp_server=server)
    res_uris = {r["uri"] for r in stdio.handle_request({"jsonrpc": "2.0", "id": 1, "method": "resources/list", "params": {}})["result"]["resources"]}
    assert len(res_uris) >= 16
    assert "omniverse://it-guardian" in res_uris

    prompt_names = {p["name"] for p in stdio.handle_request({"jsonrpc": "2.0", "id": 2, "method": "prompts/list", "params": {}})["result"]["prompts"]}
    assert len(prompt_names) >= 13
    assert "supreme_v11b_it_world_guardian" in prompt_names

    assert len(get_registered_tools()) >= 68

    nx = NexusControlHubEngine(repo_root=REPO_ROOT).get_overview()
    assert nx["totals"]["consoles_count"] >= 28
    assert "/it-guardian" in {c["path"] for c in nx["consoles"]}

    orch = BuildEverythingOrchestrator(repo_root=REPO_ROOT)
    assert "it_world_guardian_v11b" in [s["id"] for s in orch.list_stages(include_heavy=False, include_toolchains=False)]

    client = TestClient(create_app())
    assert client.get("/it-guardian").status_code == 200
    assert client.get("/api/v1/it-guardian/overview").json()["totals"]["tracks_count"] == 20
    assert client.get("/api/v1/it-guardian/missions").json()["sbom_attestation"]["tamper_detected"] is True
    eth = client.post("/api/v1/it-guardian/ethics-check", json={"action_intent": "deploy malware"}).json()
    assert eth["allowed"] is False
    assert client.get("/api/v1/it-guardian/prompt?fmt=markdown&include_body=false").json()["byte_count"] >= 2_150_000
    assert client.get("/api/v1/it-guardian/portable-prompt?include_body=false").json()["byte_count"] >= 12_000
    assert client.post("/api/v1/it-guardian/build-everything", json={"output_dir": str(tmp_path / "api_v11")}).status_code == 200

    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "omniverse.cli",
            "it-guardian",
            "--build-everything",
            "--output-dir",
            str(tmp_path / "cli_v11"),
            "--verify",
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
        timeout=120,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr + proc.stdout
    assert "IT_WORLD_GUARDIAN_V11B_COMPLETE" in proc.stdout
    man = json.loads((tmp_path / "cli_v11" / "IT_WORLD_GUARDIAN_MANIFEST.json").read_text(encoding="utf-8"))
    assert man["tracks_materialized_count"] == 20
    assert man["missions_materialized_count"] == 10
