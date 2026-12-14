"""Red-Green TDD Suite: PROJECT OMEGA V6B — World Intelligence, Official Job & Business Tycoon OS."""

from __future__ import annotations

import json
import sqlite3
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from fastapi.testclient import TestClient

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_world_ontology_global_hubs_and_tycoon_ladder():
    """Verify 10 global civilization domains, 12 global economic hubs, and 7 Tycoon tiers."""
    from omniverse.tycoon_world.world_atlas import (
        GLOBAL_HUBS_12,
        TYCOON_PROGRESSION_LADDER_7,
        WORLD_CIVILIZATION_DOMAINS_10,
    )

    assert len(WORLD_CIVILIZATION_DOMAINS_10) == 10
    assert len(GLOBAL_HUBS_12) == 12
    assert len(TYCOON_PROGRESSION_LADDER_7) == 7

    hub_codes = {h.hub_id for h in GLOBAL_HUBS_12}
    assert {"BLR", "NYC", "LON", "SGP", "DXB"}.issubset(hub_codes)
    assert all(t.hitl_required_above_usd > 0 for t in TYCOON_PROGRESSION_LADDER_7)


def test_tycoon_world_dual_track_simulation_accounting_and_security():
    """Verify Job + Business Tycoon official simulation enforces strict cash separation and SecurityGovernor HITL."""
    from omniverse.tycoon_world.tycoon_engine import TycoonWorldEngine

    eng = TycoonWorldEngine(repo_root=REPO_ROOT)
    ov = eng.get_overview()
    assert ov["version"] == "V6,000,000,000.0-TYCOON-WORLD-OMNIVERSE"
    assert ov["totals"]["world_domains_count"] == 10
    assert ov["totals"]["global_hubs_count"] == 12
    assert ov["totals"]["tycoon_tiers_count"] == 7
    assert ov["totals"]["careers_count"] == 100
    assert ov["totals"]["companies_indexed_count"] == 1000
    assert ov["totals"]["dev_universe_resources"] >= 40000
    assert ov["accounting_invariants"]["settled_vs_pipeline_enforced"] is True

    sim = eng.simulate_official_dual_track(
        annual_job_ctc_inr=1_200_000.0,
        agency_retainer_clients=4,
        retainer_price_inr=35_000.0,
        monthly_fixed_opex_inr=18_000.0,
        reconciled_collected_revenue_inr=95_000.0,
        pipeline_value_inr=420_000.0,
        proposed_payout_usd=25_000.0,
        hitl_approved=False,
    )
    acc = sim["accounting"]
    assert acc["settled_vs_pipeline_enforced"] is True
    assert acc["reconciled_collected_revenue_inr"] == 95_000.0
    assert acc["pipeline_value_inr"] == 420_000.0
    assert acc["active_job_monthly_net_inr"] > 0.0
    assert acc["enterprise_paper_valuation_inr"] != acc["reconciled_collected_revenue_inr"]
    assert sim["personal_truth"]["verification_enforced"] is True
    assert sim["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert sim["security_governor"]["transfer_allowed"] is False


def test_tycoon_world_build_everything_sqlite_html_and_v6b_prompt(tmp_path):
    """Verify V6B materializes SQLite DB + War Room + largest Markdown (>=1.20 MB) & valid XML (>=1.60 MB)."""
    from omniverse.tycoon_world.prompt_compiler import (
        V6B_VERSION_TAG,
        compile_v6b_tycoon_world_prompt,
        export_v6b_tycoon_world_prompt_pack,
    )
    from omniverse.tycoon_world.tycoon_engine import TycoonWorldEngine

    out = tmp_path / "tycoon_world_suite"
    man = TycoonWorldEngine(repo_root=REPO_ROOT).build_everything(output_dir=out)
    assert man["status"] == "TYCOON_WORLD_V6B_BUILD_EVERYTHING_COMPLETE"
    assert (out / "tycoon_world.db").is_file()
    assert (out / "TYCOON_WORLD_MASTER_DOSSIER.md").is_file()
    assert (out / "TYCOON_WORLD_BLUEPRINT.json").is_file()
    assert (out / "index.html").is_file()
    assert (out / "TYCOON_WORLD_MANIFEST.json").is_file()
    assert len(man["manifest_sha256"]) == 64

    with sqlite3.connect(out / "tycoon_world.db") as conn:
        assert conn.execute("SELECT COUNT(*) FROM world_domains").fetchone()[0] == 10
        assert conn.execute("SELECT COUNT(*) FROM global_hubs").fetchone()[0] == 12
        assert conn.execute("SELECT COUNT(*) FROM tycoon_ladder").fetchone()[0] == 7

    md = compile_v6b_tycoon_world_prompt(fmt="markdown", repo_root=REPO_ROOT)
    assert md["version"] == V6B_VERSION_TAG
    assert md["byte_count"] >= 1_200_000
    for marker in (
        "V6,000,000,000.0-TYCOON-WORLD-OMNIVERSE",
        "V5,000,000,000.0-SINGULARITY-PLAN-OMNIVERSE",
        "V4,000,000,000.0-HACKER-DEV-OMNIVERSE",
        "Reconciled Collected Revenue",
        "T7_SOVEREIGN_CONGLOMERATE",
    ):
        assert marker in md["content"]

    xml_res = compile_v6b_tycoon_world_prompt(fmt="xml", repo_root=REPO_ROOT)
    assert xml_res["byte_count"] >= 1_600_000
    root = ET.fromstring(xml_res["content"])
    assert root.tag == "omniverse_v6b_tycoon_world_master_prompt"

    pack = export_v6b_tycoon_world_prompt_pack(repo_root=tmp_path)
    assert len(pack["files"]) == 3
    for fp in pack["files"]:
        assert Path(fp).is_file()


def test_tycoon_world_skill19_mcp_nexus_api_builder_and_cli(tmp_path):
    """Verify Skill #19, MCP tools (>=49 Omniverse / >=51 omega-mcp), Nexus UI, BuildEverything, API & CLI."""
    sys.path.insert(0, str(REPO_ROOT / "packages" / "omega-mcp" / "src"))
    from omega_mcp.tools import get_registered_tools

    from omniverse.agents.unified_stack import UnifiedOmniStackEngine
    from omniverse.api.app import create_app
    from omniverse.build_everything import BuildEverythingOrchestrator
    from omniverse.mcp.server import OmniverseMCPServer
    from omniverse.mcp.stdio_server import OmniverseStdioMCPServer
    from omniverse.nexus_hub import NexusControlHubEngine

    skill_file = REPO_ROOT / ".agents" / "skills" / "tycoon-world-v6b" / "SKILL.md"
    assert skill_file.is_file()
    stack_inv = UnifiedOmniStackEngine(repo_root=REPO_ROOT).get_inventory(include_details=False)
    assert stack_inv["skills_count"] >= 19

    server = OmniverseMCPServer()
    tools = server.list_tools()
    assert len(tools) >= 49
    for req in ("tycoon_world_overview", "tycoon_world_build_everything", "tycoon_world_v6b_prompt"):
        assert req in {t["name"] for t in tools}

    stdio = OmniverseStdioMCPServer(mcp_server=server)
    res_uris = {r["uri"] for r in stdio.handle_request({"jsonrpc": "2.0", "id": 1, "method": "resources/list", "params": {}})["result"]["resources"]}
    assert len(res_uris) >= 10
    assert "omniverse://tycoon-world" in res_uris

    prompt_names = {p["name"] for p in stdio.handle_request({"jsonrpc": "2.0", "id": 2, "method": "prompts/list", "params": {}})["result"]["prompts"]}
    assert len(prompt_names) >= 7
    assert "supreme_v6b_tycoon_world" in prompt_names

    assert len(get_registered_tools()) >= 51

    nx = NexusControlHubEngine(repo_root=REPO_ROOT).get_overview()
    assert nx["totals"]["consoles_count"] >= 22
    assert "/tycoon-world" in {c["path"] for c in nx["consoles"]}

    orch = BuildEverythingOrchestrator(repo_root=REPO_ROOT)
    assert "tycoon_world" in [s["id"] for s in orch.list_stages(include_heavy=False, include_toolchains=False)]

    client = TestClient(create_app())
    assert client.get("/tycoon-world").status_code == 200
    assert client.get("/api/v1/tycoon-world/overview").status_code == 200
    assert client.get("/api/v1/tycoon-world/simulate?annual_job_ctc_inr=1200000&agency_retainer_clients=3").status_code == 200
    assert client.get("/api/v1/tycoon-world/prompt?fmt=markdown&include_body=false").json()["byte_count"] >= 1_200_000
    assert client.post("/api/v1/tycoon-world/build-everything", json={"output_dir": str(tmp_path / "api_tw")}).status_code == 200

    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "omniverse.cli",
            "tycoon-world",
            "--build-everything",
            "--output-dir",
            str(tmp_path / "cli_tw"),
            "--verify",
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
        timeout=90,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr + proc.stdout
    assert "TYCOON_WORLD_V6B_BUILD_EVERYTHING_COMPLETE" in proc.stdout
    manifest = json.loads((tmp_path / "cli_tw" / "TYCOON_WORLD_MANIFEST.json").read_text(encoding="utf-8"))
    assert manifest["status"] == "TYCOON_WORLD_V6B_BUILD_EVERYTHING_COMPLETE"
