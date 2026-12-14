"""Red-Green TDD Suite: PROJECT OMEGA V9B — Harvard, MIT, Stanford & Top-100 Universities Business Projects OS."""

from __future__ import annotations

import json
import sqlite3
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from fastapi.testclient import TestClient

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_top_100_university_business_catalog_includes_mit_stanford_harvard():
    """Verify catalog maps all 100 top global universities into concrete commercial B2B products."""
    from omniverse.university_business.catalog import (
        list_university_business_projects,
    )

    projects = list_university_business_projects()
    assert len(projects) == 100
    by_uni_id = {p.institution_id: p for p in projects}

    assert "Massachusetts Institute of Technology" in by_uni_id["UNI-001"].university_name
    assert "Stanford University" in by_uni_id["UNI-002"].university_name
    assert "Harvard University" in by_uni_id["UNI-003"].university_name
    assert "Wharton" in by_uni_id["UNI-012"].university_name
    assert "IIT Bombay" in by_uni_id["UNI-017"].university_name
    assert all(p.gross_margin_pct > 60.0 and p.monthly_b2b_price_usd > 0.0 for p in projects)


def test_flagship_mit_stanford_harvard_oxford_wharton_iisc_kernels_and_security():
    """Run real executable mathematical & commercial kernels for MIT, Stanford, Harvard, Oxford, ETH, Wharton & IISc."""
    from omniverse.university_business.runnable_kernels import UniversityBusinessEngine

    eng = UniversityBusinessEngine(repo_root=REPO_ROOT)
    flag = eng.run_flagship_university_kernels(hitl_approved=False)

    assert flag["flagship_kernels_verified"] is True
    assert flag["mit_rsa_and_grid"]["rsa_signature_roundtrip_verified"] is True
    assert flag["mit_rsa_and_grid"]["grid_dispatch_cost_usd"] > 0.0
    assert flag["stanford_flash_attention_and_router"]["exact_attention_match"] is True
    assert flag["stanford_flash_attention_and_router"]["max_abs_diff"] < 1e-6
    assert flag["harvard_black_litterman_and_governance"]["weights_sum_to_one"] is True
    assert flag["oxford_formal_verifier"]["invariant_proven"] is True
    assert flag["eth_bft_quorum"]["byzantine_safe"] is True
    assert flag["wharton_black_scholes_roic"]["roic_exceeds_wacc"] is True
    assert flag["iisc_iit_dpi_settlement"]["settlement_conservation_exact"] is True

    assert flag["accounting"]["settled_vs_pipeline_enforced"] is True
    assert flag["accounting"]["reconciled_collected_revenue_inr"] == 0.0
    assert flag["accounting"]["projected_pipeline_annual_usd"] > 0.0
    assert flag["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert flag["security_governor"]["outbound_launch_allowed"] is False


def test_university_business_build_100_projects_sqlite_html_and_v9b_prompt(tmp_path):
    """Materialize all 100 runnable university project modules, SQLite DB, HTML War Room & V9B prompt pack."""
    from omniverse.university_business.prompt_compiler import (
        V9B_VERSION_TAG,
        compile_v9b_university_business_prompt,
        export_v9b_university_business_prompt_pack,
    )
    from omniverse.university_business.runnable_kernels import UniversityBusinessEngine

    out = tmp_path / "university_business_suite"
    man = UniversityBusinessEngine(repo_root=REPO_ROOT).build_everything(output_dir=out)

    assert man["status"] == "UNIVERSITY_BUSINESS_V9B_COMPLETE"
    assert man["projects_materialized_count"] == 100
    assert (out / "university_business.db").is_file()
    assert (out / "index.html").is_file()
    assert (out / "UNIVERSITY_BUSINESS_BLUEPRINT.json").is_file()
    assert (out / "UNIVERSITY_BUSINESS_DOSSIER.md").is_file()
    assert (out / "UNIVERSITY_BUSINESS_MANIFEST.json").is_file()
    assert len(man["manifest_sha256"]) == 64

    proj_files = sorted((out / "projects").glob("*.py"))
    assert len(proj_files) == 100
    assert any("mit" in f.name for f in proj_files)
    assert any("stanford" in f.name for f in proj_files)
    assert any("harvard" in f.name for f in proj_files)

    with sqlite3.connect(out / "university_business.db") as conn:
        assert conn.execute("SELECT COUNT(*) FROM university_business_projects").fetchone()[0] == 100

    md = compile_v9b_university_business_prompt(fmt="markdown", repo_root=REPO_ROOT)
    assert md["version"] == V9B_VERSION_TAG
    assert md["byte_count"] >= 1_900_000
    for marker in (
        "V9,000,000,000.0-UNIVERSITY-100-BUSINESS-OMNIVERSE",
        "V8,000,000,000.0-GLOBAL-INFLUENCE-MARKET-VALUE-OMNIVERSE",
        "Massachusetts Institute of Technology",
        "Stanford University",
        "Harvard University",
    ):
        assert marker in md["content"]

    xml_res = compile_v9b_university_business_prompt(fmt="xml", repo_root=REPO_ROOT)
    assert xml_res["byte_count"] >= 6_200_000
    root = ET.fromstring(xml_res["content"])
    assert root.tag == "omniverse_v9b_university_business_prompt"

    pack = export_v9b_university_business_prompt_pack(repo_root=tmp_path)
    assert len(pack["files"]) == 3


def test_v9b_skill32_mcp_nexus_builder_api_and_cli(tmp_path):
    """Verify Skill #32, MCP (60/62 tools, 14 resources, 11 prompts), Nexus 26 consoles, 21-stage Builder, API & CLI."""
    sys.path.insert(0, str(REPO_ROOT / "packages" / "omega-mcp" / "src"))
    from omega_mcp.tools import get_registered_tools

    from omniverse.agents.unified_stack import UnifiedOmniStackEngine
    from omniverse.api.app import create_app
    from omniverse.build_everything import BuildEverythingOrchestrator
    from omniverse.mcp.server import OmniverseMCPServer
    from omniverse.mcp.stdio_server import OmniverseStdioMCPServer
    from omniverse.nexus_hub import NexusControlHubEngine

    skill_md = REPO_ROOT / ".agents" / "skills" / "university-business-forge" / "SKILL.md"
    assert skill_md.is_file()
    assert UnifiedOmniStackEngine(repo_root=REPO_ROOT).get_inventory(include_details=False)["skills_count"] >= 32

    server = OmniverseMCPServer()
    tools = server.list_tools()
    assert len(tools) >= 60
    assert {
        "university_business_overview",
        "university_business_run_flagships",
        "university_business_build_everything",
    }.issubset({t["name"] for t in tools})

    stdio = OmniverseStdioMCPServer(mcp_server=server)
    res_uris = {r["uri"] for r in stdio.handle_request({"jsonrpc": "2.0", "id": 1, "method": "resources/list", "params": {}})["result"]["resources"]}
    assert len(res_uris) >= 14
    assert "omniverse://university-projects" in res_uris

    prompt_names = {p["name"] for p in stdio.handle_request({"jsonrpc": "2.0", "id": 2, "method": "prompts/list", "params": {}})["result"]["prompts"]}
    assert len(prompt_names) >= 11
    assert "supreme_v9b_university_business" in prompt_names

    assert len(get_registered_tools()) >= 62

    nx = NexusControlHubEngine(repo_root=REPO_ROOT).get_overview()
    assert nx["totals"]["consoles_count"] >= 26
    assert "/university-projects" in {c["path"] for c in nx["consoles"]}

    orch = BuildEverythingOrchestrator(repo_root=REPO_ROOT)
    assert "university_business_v9b" in [s["id"] for s in orch.list_stages(include_heavy=False, include_toolchains=False)]

    client = TestClient(create_app())
    assert client.get("/university-projects").status_code == 200
    assert client.get("/api/v1/university-projects/overview").json()["totals"]["projects_count"] == 100
    assert client.get("/api/v1/university-projects/run-flagships").json()["flagship_kernels_verified"] is True
    assert client.get("/api/v1/university-projects/prompt?fmt=markdown&include_body=false").json()["byte_count"] >= 1_900_000
    assert client.post("/api/v1/university-projects/build-everything", json={"output_dir": str(tmp_path / "api_v9")}).status_code == 200

    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "omniverse.cli",
            "university-projects",
            "--build-everything",
            "--output-dir",
            str(tmp_path / "cli_v9"),
            "--verify",
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
        timeout=120,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr + proc.stdout
    assert "UNIVERSITY_BUSINESS_V9B_COMPLETE" in proc.stdout
    man = json.loads((tmp_path / "cli_v9" / "UNIVERSITY_BUSINESS_MANIFEST.json").read_text(encoding="utf-8"))
    assert man["projects_materialized_count"] == 100
