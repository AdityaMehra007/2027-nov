"""Red-Green TDD Suite: PROJECT OMEGA V13B — 1,000-QA Bank, 100 Workflows & Automation OS."""

from __future__ import annotations

import json
import sqlite3
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from fastapi.testclient import TestClient

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_1000_question_bank_and_100_workflows_catalog():
    """Verify exact 1,000 unique grounded Q&As across 10+ categories and 100 validated workflow blueprints."""
    from omniverse.qa_workflow_os.question_bank import list_question_bank_1000
    from omniverse.qa_workflow_os.workflow_engine import list_all_100_workflows

    qas = list_question_bank_1000()
    workflows = list_all_100_workflows()

    assert len(qas) == 1000
    assert len({q.qa_id for q in qas}) == 1000
    assert len({q.question for q in qas}) == 1000
    assert all(len(q.answer) >= 40 and q.question.endswith("?") for q in qas)
    assert len({q.category for q in qas}) >= 10

    assert len(workflows) == 100
    assert len({w["workflow_id"] for w in workflows}) == 100
    assert any(w["requires_governor_gate"] for w in workflows)


def test_qa_fts5_search_and_do_all_work_automation_and_security(tmp_path):
    """Verify SQLite FTS5 instant Q&A search, 100-workflow execution (0 DLQ) & cash/HITL enforcement."""
    from omniverse.qa_workflow_os.workflow_engine import QAWorkflowAutomationOS

    os_eng = QAWorkflowAutomationOS(repo_root=REPO_ROOT)

    hits_sec = os_eng.search_qa("Merkle SQL injection", limit=5)
    assert len(hits_sec) >= 1
    hits_uni = os_eng.search_qa("MIT Stanford FlashAttention", limit=5)
    assert len(hits_uni) >= 1

    work_res = os_eng.do_all_work(hitl_approved=False, output_dir=tmp_path / "work_run")
    assert work_res["status"] == "ALL_WORK_AND_WORKFLOWS_EXECUTED"
    assert work_res["qa_total"] == 1000
    assert work_res["workflows_executed_count"] == 100
    assert work_res["dlq_count"] == 0
    assert work_res["cross_engine_checks"]["trillion_markets_priced"] == 20
    assert work_res["cross_engine_checks"]["it_tracks_verified"] == 20
    assert work_res["cross_engine_checks"]["vibe_ast_audit_verified"] is True
    assert work_res["accounting"]["settled_vs_pipeline_enforced"] is True
    assert work_res["accounting"]["reconciled_collected_revenue_inr"] == 0.0
    assert work_res["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert work_res["security_governor"]["gated_workflows_paused_count"] >= 1
    assert work_res["security_governor"]["unapproved_external_execution_blocked"] is True


def test_qa_workflow_build_everything_sqlite_n8n_html_and_v13b_prompts(tmp_path):
    """Materialize 1,000-QA FTS5 DB, 100 n8n JSON graphs, War Room HTML & V13B + portable prompts."""
    from omniverse.qa_workflow_os.prompt_compiler import (
        V13B_VERSION_TAG,
        compile_standalone_portable_qa_workflow_prompt,
        compile_v13b_qa_workflow_prompt,
        export_v13b_qa_workflow_prompt_pack,
    )
    from omniverse.qa_workflow_os.workflow_engine import QAWorkflowAutomationOS

    out = tmp_path / "qa_workflow_suite"
    man = QAWorkflowAutomationOS(repo_root=REPO_ROOT).build_everything(output_dir=out)

    assert man["status"] == "QA_WORKFLOW_V13B_COMPLETE"
    assert man["qa_count"] == 1000
    assert man["workflows_count"] == 100
    assert man["n8n_json_exported_count"] == 100
    assert (out / "qa_workflow.db").is_file()
    assert (out / "index.html").is_file()
    assert (out / "QA_BANK_1000.md").is_file()
    assert (out / "QA_WORKFLOW_BLUEPRINT.json").is_file()
    assert (out / "QA_WORKFLOW_MANIFEST.json").is_file()
    assert (out / "docker-compose.n8n.yml").is_file()
    assert len(list((out / "n8n_workflows").glob("*.json"))) == 100
    assert len(man["manifest_sha256"]) == 64

    with sqlite3.connect(out / "qa_workflow.db") as conn:
        assert conn.execute("SELECT COUNT(*) FROM question_bank_1000").fetchone()[0] == 1000
        assert conn.execute("SELECT COUNT(*) FROM qa_fts WHERE qa_fts MATCH 'FlashAttention'").fetchone()[0] >= 1
        assert conn.execute("SELECT COUNT(*) FROM workflows_100").fetchone()[0] == 100

    portable = compile_standalone_portable_qa_workflow_prompt(repo_root=REPO_ROOT)
    assert 15_000 <= portable["byte_count"] <= 150_000
    assert "Reconciled Collected Revenue" in portable["content"]
    assert "SecurityGovernor" in portable["content"]

    md = compile_v13b_qa_workflow_prompt(fmt="markdown", repo_root=REPO_ROOT)
    assert md["version"] == V13B_VERSION_TAG
    assert md["byte_count"] >= 2_500_000
    for marker in (
        "V13,000,000,000.0-QUESTION-BANK-WORKFLOW-AUTOMATION-OMNIVERSE",
        "V12,000,000,000.0-TRILLION-CONGLOMERATE-CORPUS-OMNIVERSE",
        "V11,000,000,000.0-HACKER-IT-WORLD-GUARDIAN-OMNIVERSE",
        "Reconciled Collected Revenue",
        "SecurityGovernor",
    ):
        assert marker in md["content"]

    xml_res = compile_v13b_qa_workflow_prompt(fmt="xml", repo_root=REPO_ROOT)
    assert xml_res["byte_count"] >= 8_700_000
    root = ET.fromstring(xml_res["content"])
    assert root.tag == "omniverse_v13b_qa_workflow_prompt"

    pack = export_v13b_qa_workflow_prompt_pack(repo_root=tmp_path)
    assert len(pack["files"]) == 4


def test_v13b_skill36_mcp_nexus_builder_api_and_cli(tmp_path):
    """Verify Skill #36, MCP (72/74 tools, 18 resources, 15 prompts), Nexus 30 consoles, 25-stage Builder, API & CLI."""
    sys.path.insert(0, str(REPO_ROOT / "packages" / "omega-mcp" / "src"))
    from omega_mcp.tools import get_registered_tools

    from omniverse.agents.unified_stack import UnifiedOmniStackEngine
    from omniverse.api.app import create_app
    from omniverse.build_everything import BuildEverythingOrchestrator
    from omniverse.mcp.server import OmniverseMCPServer
    from omniverse.mcp.stdio_server import OmniverseStdioMCPServer
    from omniverse.nexus_hub import NexusControlHubEngine

    skill_md = REPO_ROOT / ".agents" / "skills" / "qa-workflow-automation" / "SKILL.md"
    assert skill_md.is_file()
    assert UnifiedOmniStackEngine(repo_root=REPO_ROOT).get_inventory(include_details=False)["skills_count"] >= 36

    server = OmniverseMCPServer()
    tools = server.list_tools()
    assert len(tools) >= 72
    assert {
        "qa_workflow_search",
        "qa_workflow_do_all_work",
        "qa_workflow_build_everything",
    }.issubset({t["name"] for t in tools})

    stdio = OmniverseStdioMCPServer(mcp_server=server)
    res_uris = {r["uri"] for r in stdio.handle_request({"jsonrpc": "2.0", "id": 1, "method": "resources/list", "params": {}})["result"]["resources"]}
    assert len(res_uris) >= 18
    assert "omniverse://qa-workflows" in res_uris

    prompt_names = {p["name"] for p in stdio.handle_request({"jsonrpc": "2.0", "id": 2, "method": "prompts/list", "params": {}})["result"]["prompts"]}
    assert len(prompt_names) >= 15
    assert "supreme_v13b_qa_workflows" in prompt_names

    assert len(get_registered_tools()) >= 74

    nx = NexusControlHubEngine(repo_root=REPO_ROOT).get_overview()
    assert nx["totals"]["consoles_count"] >= 30
    assert "/qa-workflows" in {c["path"] for c in nx["consoles"]}

    orch = BuildEverythingOrchestrator(repo_root=REPO_ROOT)
    assert "qa_workflow_v13b" in [s["id"] for s in orch.list_stages(include_heavy=False, include_toolchains=False)]

    client = TestClient(create_app())
    assert client.get("/qa-workflows").status_code == 200
    assert client.get("/api/v1/qa-workflows/overview").json()["totals"]["qa_count"] == 1000
    sr = client.get("/api/v1/qa-workflows/search?query=SecurityGovernor&limit=5")
    assert sr.status_code == 200 and len(sr.json()["results"]) >= 1
    dr = client.get("/api/v1/qa-workflows/do-all-work")
    assert dr.status_code == 200 and dr.json()["workflows_executed_count"] == 100
    assert client.get("/api/v1/qa-workflows/prompt?fmt=markdown&include_body=false").json()["byte_count"] >= 2_500_000
    assert client.get("/api/v1/qa-workflows/portable-prompt?include_body=false").json()["byte_count"] >= 15_000
    assert client.post("/api/v1/qa-workflows/build-everything", json={"output_dir": str(tmp_path / "api_v13")}).status_code == 200

    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "omniverse.cli",
            "qa-workflows",
            "--build-everything",
            "--output-dir",
            str(tmp_path / "cli_v13"),
            "--verify",
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
        timeout=120,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr + proc.stdout
    assert "QA_WORKFLOW_V13B_COMPLETE" in proc.stdout
    man = json.loads((tmp_path / "cli_v13" / "QA_WORKFLOW_MANIFEST.json").read_text(encoding="utf-8"))
    assert man["qa_count"] == 1000
    assert man["workflows_count"] == 100
