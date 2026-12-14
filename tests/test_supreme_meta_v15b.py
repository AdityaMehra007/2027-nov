"""Red-Green TDD Suite: PROJECT OMEGA V15B — Supreme Meta Prompt & Do-Everything Sovereign OS."""

from __future__ import annotations

import sqlite3
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from fastapi.testclient import TestClient

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_v15b_grand_taxonomy_and_invariants():
    """Verify 15-crown lineage registry and 12 autonomous Do-Everything divisions."""
    from omniverse.supreme_meta_v15b.engine import (
        CROWN_LINEAGE_15,
        EXECUTION_DIVISIONS_12,
        V15B_VERSION_TAG,
        SupremeMetaV15BEngine,
    )

    assert len(CROWN_LINEAGE_15) == 15
    assert CROWN_LINEAGE_15[-1]["crown"] == "V15B"
    assert len(EXECUTION_DIVISIONS_12) == 12
    assert {d["division_id"] for d in EXECUTION_DIVISIONS_12} == {f"DIV-{i:02d}" for i in range(1, 13)}

    ov = SupremeMetaV15BEngine(repo_root=REPO_ROOT).get_overview()
    assert ov["version"] == V15B_VERSION_TAG
    assert ov["totals"]["crown_lineages_count"] == 15
    assert ov["totals"]["execution_divisions_count"] == 12
    assert ov["accounting"]["settled_vs_pipeline_enforced"] is True
    assert ov["accounting"]["reconciled_collected_revenue_inr"] == 0.0
    assert ov["security_governor"]["hitl_required_by_default"] is True


def test_v15b_do_everything_grand_cycle_and_hitl_firewall(tmp_path):
    """Verify V15B do_everything executes all 12 divisions while enforcing cash separation and HITL gates."""
    from omniverse.supreme_meta_v15b.engine import SupremeMetaV15BEngine

    eng = SupremeMetaV15BEngine(repo_root=REPO_ROOT)
    res = eng.do_everything(
        target_daily_inr=5_000.0,
        hitl_approved=False,
        output_dir=tmp_path / "do_everything_v15b",
    )

    assert res["status"] == "SUPREME_V15B_DO_EVERYTHING_COMPLETE"
    assert res["divisions_executed_count"] == 12
    assert res["divisions_passed_count"] == 12
    assert res["accounting"]["settled_vs_pipeline_enforced"] is True
    assert res["accounting"]["reconciled_collected_revenue_inr"] == 0.0
    assert res["accounting"]["pipeline_value_inr"] > 0.0
    assert res["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert res["security_governor"]["live_transfers_or_outreach_allowed"] is False
    assert (tmp_path / "do_everything_v15b" / "SUPREME_META_V15B_DO_EVERYTHING_RECEIPT.json").is_file()
    assert len(res["execution_sha256"]) == 64


def test_v15b_biggest_and_most_powerful_prompt_compiler_and_pack(tmp_path):
    """Verify Portable Prompt and full V15B MD/XML prompts strictly surpass V14B and validate cleanly."""
    from omniverse.daily_treasury_outcomes.prompt_compiler import (
        compile_v14b_daily_treasury_prompt,
    )
    from omniverse.supreme_meta_v15b.engine import V15B_VERSION_TAG
    from omniverse.supreme_meta_v15b.prompt_compiler import (
        compile_portable_v15b_prompt,
        compile_v15b_supreme_meta_prompt,
        export_v15b_supreme_meta_prompt_pack,
    )

    portable = compile_portable_v15b_prompt(repo_root=REPO_ROOT)
    assert 18_000 <= portable["byte_count"] <= 200_000
    for marker in (
        "Reconciled Collected Revenue",
        "Pipeline Value",
        "SecurityGovernor",
        "PendingActionsQueue",
        "Red-Green-Refactor TDD",
        "44ADA",
        "GST LUT",
        "VerifiedSQLEngine",
        "do-everything",
        "build-everything",
    ):
        assert marker in portable["content"], f"Missing marker in portable prompt: {marker}"

    v14_md = compile_v14b_daily_treasury_prompt(fmt="markdown", repo_root=REPO_ROOT)
    v14_xml = compile_v14b_daily_treasury_prompt(fmt="xml", repo_root=REPO_ROOT)

    md = compile_v15b_supreme_meta_prompt(fmt="markdown", repo_root=REPO_ROOT)
    assert md["version"] == V15B_VERSION_TAG
    assert md["byte_count"] > v14_md["byte_count"]
    assert md["byte_count"] >= 3_250_000
    for marker in (
        "V15,000,000,000.0-OMNIVERSE-INFINITE-SOVEREIGN-META-PROMPT-OS",
        "V14,000,000,000.0-GLOBAL-INCOMES-OUTCOMES-DAILY-TREASURY-OMNIVERSE",
        "V13,000,000,000.0-QUESTION-BANK-WORKFLOW-AUTOMATION-OMNIVERSE",
        "V12,000,000,000.0-TRILLION-CONGLOMERATE-CORPUS-OMNIVERSE",
        "Reconciled Collected Revenue",
        "SecurityGovernor",
    ):
        assert marker in md["content"]

    xml_res = compile_v15b_supreme_meta_prompt(fmt="xml", repo_root=REPO_ROOT)
    assert xml_res["byte_count"] > v14_xml["byte_count"]
    assert xml_res["byte_count"] >= 10_350_000
    root = ET.fromstring(xml_res["content"])
    assert root.tag == "omniverse_v15b_supreme_meta_prompt"

    pack = export_v15b_supreme_meta_prompt_pack(repo_root=tmp_path)
    assert len(pack["files"]) == 4
    assert pack["markdown_bytes"] == md["byte_count"]
    assert pack["xml_bytes"] == xml_res["byte_count"]
    assert pack["portable_bytes"] == portable["byte_count"]
    for fpath in pack["files"]:
        assert Path(fpath).is_file()


def test_v15b_build_everything_skill38_mcp_nexus_api_and_cli(tmp_path):
    """Verify Skill #38, MCP (79+/81+ tools, 20 resources, 17 prompts), Nexus 32+ consoles, Builder, API & CLI."""
    sys.path.insert(0, str(REPO_ROOT / "packages" / "omega-mcp" / "src"))
    from omega_mcp.tools import get_registered_tools

    from omniverse.agents.unified_stack import UnifiedOmniStackEngine
    from omniverse.api.app import create_app
    from omniverse.build_everything import BuildEverythingOrchestrator
    from omniverse.mcp.server import OmniverseMCPServer
    from omniverse.mcp.stdio_server import OmniverseStdioMCPServer
    from omniverse.nexus_hub import NexusControlHubEngine
    from omniverse.supreme_meta_v15b.engine import SupremeMetaV15BEngine

    out = tmp_path / "supreme_meta_v15b_suite"
    man = SupremeMetaV15BEngine(repo_root=REPO_ROOT).build_everything(output_dir=out)
    assert man["status"] == "SUPREME_META_V15B_COMPLETE"
    assert man["crown_lineages_count"] == 15
    assert man["execution_divisions_count"] == 12
    assert (out / "supreme_meta.db").is_file()
    assert (out / "index.html").is_file()
    assert (out / "SUPREME_META_V15B_DOSSIER.md").is_file()
    assert (out / "SUPREME_META_V15B_BLUEPRINT.json").is_file()
    assert (out / "SUPREME_META_V15B_MANIFEST.json").is_file()
    assert len(man["manifest_sha256"]) == 64

    with sqlite3.connect(out / "supreme_meta.db") as conn:
        assert conn.execute("SELECT COUNT(*) FROM prompt_lineage_15").fetchone()[0] == 15
        assert conn.execute("SELECT COUNT(*) FROM execution_divisions_12").fetchone()[0] == 12

    skill_md = REPO_ROOT / ".agents" / "skills" / "supreme-meta-v15b" / "SKILL.md"
    assert skill_md.is_file()
    assert UnifiedOmniStackEngine(repo_root=REPO_ROOT).get_inventory(include_details=False)["skills_count"] >= 38

    server = OmniverseMCPServer()
    tools = server.list_tools()
    assert len(tools) >= 79
    assert {
        "supreme_meta_overview",
        "supreme_meta_compile_prompt",
        "supreme_meta_do_everything",
        "supreme_meta_build_everything",
    }.issubset({t["name"] for t in tools})

    stdio = OmniverseStdioMCPServer(mcp_server=server)
    res_uris = {
        r["uri"]
        for r in stdio.handle_request({"jsonrpc": "2.0", "id": 1, "method": "resources/list", "params": {}})["result"]["resources"]
    }
    assert len(res_uris) >= 20
    assert "omniverse://supreme-meta" in res_uris

    prompt_names = {
        p["name"]
        for p in stdio.handle_request({"jsonrpc": "2.0", "id": 2, "method": "prompts/list", "params": {}})["result"]["prompts"]
    }
    assert len(prompt_names) >= 17
    assert "supreme_v15b_meta_prompt" in prompt_names
    assert len(get_registered_tools()) >= 81

    nx = NexusControlHubEngine(repo_root=REPO_ROOT).get_overview()
    assert nx["totals"]["consoles_count"] >= 32
    assert "/supreme-meta" in {c["path"] for c in nx["consoles"]}

    orch = BuildEverythingOrchestrator(repo_root=REPO_ROOT)
    assert "supreme_meta_v15b" in [s["id"] for s in orch.list_stages(include_heavy=False, include_toolchains=False)]

    client = TestClient(create_app())
    assert client.get("/supreme-meta").status_code == 200
    assert client.get("/api/v1/supreme-meta/overview").json()["totals"]["crown_lineages_count"] == 15
    assert client.get("/api/v1/supreme-meta/portable-prompt?include_body=false").json()["byte_count"] >= 18_000
    assert client.get("/api/v1/supreme-meta/prompt?fmt=markdown&include_body=false").json()["byte_count"] >= 3_250_000
    assert client.post("/api/v1/supreme-meta/do-everything", json={"target_daily_inr": 5000.0, "hitl_approved": False}).json()["divisions_passed_count"] == 12
    assert client.post("/api/v1/supreme-meta/build-everything", json={"output_dir": str(tmp_path / "api_v15")}).status_code == 200

    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "omniverse.cli",
            "supreme-meta",
            "--build-everything",
            "--do-everything",
            "--output-dir",
            str(tmp_path / "cli_v15"),
            "--verify",
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    assert proc.returncode == 0, proc.stdout + "\n" + proc.stderr
    assert "SUPREME_META_V15B_COMPLETE" in proc.stdout
    assert "VERIFIED" in proc.stdout
