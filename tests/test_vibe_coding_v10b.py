"""Red-Green TDD Suite: PROJECT OMEGA V10B — Supreme Vibe Coding OS & Prompt Forge."""

from __future__ import annotations

import json
import py_compile
import sqlite3
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from fastapi.testclient import TestClient

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_vibe_coding_catalog_archetypes_laws_and_blueprints():
    """Verify 12 Vibe Archetypes, 8 Engineering/Security Laws, and 16 Surgical Prompt Blueprints."""
    from omniverse.vibe_coding.catalog import (
        list_vibe_archetypes,
        list_vibe_laws,
        list_vibe_prompt_blueprints,
    )

    archetypes = list_vibe_archetypes()
    laws = list_vibe_laws()
    blueprints = list_vibe_prompt_blueprints()

    assert len(archetypes) == 12
    assert len({a.archetype_id for a in archetypes}) == 12
    assert len(laws) == 8
    assert len({law.law_id for law in laws}) == 8
    assert len(blueprints) == 16
    assert len({bp.blueprint_id for bp in blueprints}) == 16


def test_vibe_coding_compiler_ast_auditor_scaffolder_and_security(tmp_path):
    """Verify intent->blueprint compiler, real AST Vibe Code Auditor, app scaffolder, cash isolation & HITL gate."""
    from omniverse.vibe_coding.engine import VibeCodingEngine

    eng = VibeCodingEngine(repo_root=REPO_ROOT)

    bp = eng.compile_vibe_blueprint(
        intent="Build an autonomous B2B SaaS invoice clearinghouse that blasts client emails and wires payouts",
        stack="fullstack_fastapi_ts",
        hitl_approved=False,
    )
    assert bp["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert bp["security_governor"]["outbound_or_payout_allowed"] is False
    assert bp["accounting"]["settled_vs_pipeline_enforced"] is True
    assert bp["accounting"]["reconciled_collected_revenue_inr"] == 0.0
    assert bp["accounting"]["projected_pipeline_usd"] > 0.0
    for term in ("Reconciled Collected Revenue", "Pipeline Value", "SecurityGovernor", "Red-Green-Refactor"):
        assert term in bp["execution_prompt"]
    assert len(bp["file_blueprint"]) >= 4
    assert len(bp["verification_commands"]) >= 3

    unsafe_vibe = '''
import sqlite3, subprocess
SECRET = "sk-live-hardcoded-12345"
def bad_handler(uid, cmd):
    eval("1+1")
    subprocess.run(cmd, shell=True)
    conn = sqlite3.connect(":memory:")
    conn.execute(f"SELECT * FROM users WHERE id = {uid}")
    try:
        return 1
    except Exception:
        pass
'''
    bad_audit = eng.audit_vibe_code(unsafe_vibe)
    assert bad_audit["status"] == "REJECTED_UNSAFE_VIBE"
    assert bad_audit["vibe_safety_score"] < 60
    assert bad_audit["critical_violations_count"] >= 4

    clean_vibe = '''"""Parameterized read handler."""
from __future__ import annotations
import sqlite3

def fetch_user(conn: sqlite3.Connection, user_id: int) -> tuple | None:
    """Safely fetch one user record using parameterized SQL."""
    cur = conn.execute("SELECT id, email FROM users WHERE id = ?", (user_id,))
    return cur.fetchone()
'''
    good_audit = eng.audit_vibe_code(clean_vibe)
    assert good_audit["status"] == "VERIFIED_CLEAN_VIBE"
    assert good_audit["vibe_safety_score"] == 100
    assert good_audit["critical_violations_count"] == 0

    app_dir = tmp_path / "scaffolded_app"
    scaf = eng.scaffold_vibe_app(
        app_slug="invoice_guard",
        intent="Build a B2B invoice verification micro-SaaS API",
        output_dir=app_dir,
    )
    assert scaf["compiled_cleanly"] is True
    assert (app_dir / "api.py").is_file()
    assert (app_dir / "test_app.py").is_file()
    assert (app_dir / "VIBE_SPEC.md").is_file()
    assert (app_dir / "index.html").is_file()
    py_compile.compile(str(app_dir / "api.py"), doraise=True)


def test_vibe_coding_build_everything_sqlite_html_and_v10b_prompt(tmp_path):
    """Materialize 12 archetype modules, runnable micro-app, SQLite DB, War Room HTML & V10B + portable prompts."""
    from omniverse.vibe_coding.engine import VibeCodingEngine
    from omniverse.vibe_coding.prompt_compiler import (
        V10B_VERSION_TAG,
        compile_standalone_portable_vibe_prompt,
        compile_v10b_vibe_coding_prompt,
        export_v10b_vibe_coding_prompt_pack,
    )

    out = tmp_path / "vibe_coding_suite"
    man = VibeCodingEngine(repo_root=REPO_ROOT).build_everything(output_dir=out)

    assert man["status"] == "VIBE_CODING_V10B_COMPLETE"
    assert man["archetypes_materialized_count"] == 12
    assert man["audits_verified"] is True
    assert (out / "vibe_coding.db").is_file()
    assert (out / "index.html").is_file()
    assert (out / "VIBE_CODING_BLUEPRINT.json").is_file()
    assert (out / "VIBE_CODING_DOSSIER.md").is_file()
    assert (out / "VIBE_CODING_MANIFEST.json").is_file()
    assert (out / "sample_vibe_app" / "api.py").is_file()
    assert len(list((out / "archetypes").glob("*.py"))) == 12
    assert len(man["manifest_sha256"]) == 64

    with sqlite3.connect(out / "vibe_coding.db") as conn:
        assert conn.execute("SELECT COUNT(*) FROM vibe_archetypes").fetchone()[0] == 12
        assert conn.execute("SELECT COUNT(*) FROM vibe_laws").fetchone()[0] == 8
        assert conn.execute("SELECT COUNT(*) FROM vibe_prompt_blueprints").fetchone()[0] == 16

    portable = compile_standalone_portable_vibe_prompt(repo_root=REPO_ROOT)
    assert 12_000 <= portable["byte_count"] <= 150_000
    assert "Reconciled Collected Revenue" in portable["content"]
    assert "SecurityGovernor" in portable["content"]

    md = compile_v10b_vibe_coding_prompt(fmt="markdown", repo_root=REPO_ROOT)
    assert md["version"] == V10B_VERSION_TAG
    assert md["byte_count"] >= 2_000_000
    for marker in (
        "V10,000,000,000.0-VIBE-CODING-OMNIVERSE",
        "V9,000,000,000.0-UNIVERSITY-100-BUSINESS-OMNIVERSE",
        "V8,000,000,000.0-GLOBAL-INFLUENCE-MARKET-VALUE-OMNIVERSE",
        "Reconciled Collected Revenue",
        "SecurityGovernor",
    ):
        assert marker in md["content"]

    xml_res = compile_v10b_vibe_coding_prompt(fmt="xml", repo_root=REPO_ROOT)
    assert xml_res["byte_count"] >= 6_750_000
    root = ET.fromstring(xml_res["content"])
    assert root.tag == "omniverse_v10b_vibe_coding_prompt"

    pack = export_v10b_vibe_coding_prompt_pack(repo_root=tmp_path)
    assert len(pack["files"]) == 4


def test_v10b_skill33_mcp_nexus_builder_api_and_cli(tmp_path):
    """Verify Skill #33, MCP (63/65 tools, 15 resources, 12 prompts), Nexus 27 consoles, 22-stage Builder, API & CLI."""
    sys.path.insert(0, str(REPO_ROOT / "packages" / "omega-mcp" / "src"))
    from omega_mcp.tools import get_registered_tools

    from omniverse.agents.unified_stack import UnifiedOmniStackEngine
    from omniverse.api.app import create_app
    from omniverse.build_everything import BuildEverythingOrchestrator
    from omniverse.mcp.server import OmniverseMCPServer
    from omniverse.mcp.stdio_server import OmniverseStdioMCPServer
    from omniverse.nexus_hub import NexusControlHubEngine

    skill_md = REPO_ROOT / ".agents" / "skills" / "vibe-coding-forge" / "SKILL.md"
    assert skill_md.is_file()
    assert UnifiedOmniStackEngine(repo_root=REPO_ROOT).get_inventory(include_details=False)["skills_count"] >= 33

    server = OmniverseMCPServer()
    tools = server.list_tools()
    assert len(tools) >= 63
    assert {
        "vibe_coding_overview",
        "vibe_coding_compile_and_audit",
        "vibe_coding_build_everything",
    }.issubset({t["name"] for t in tools})

    stdio = OmniverseStdioMCPServer(mcp_server=server)
    res_uris = {r["uri"] for r in stdio.handle_request({"jsonrpc": "2.0", "id": 1, "method": "resources/list", "params": {}})["result"]["resources"]}
    assert len(res_uris) >= 15
    assert "omniverse://vibe-coding" in res_uris

    prompt_names = {p["name"] for p in stdio.handle_request({"jsonrpc": "2.0", "id": 2, "method": "prompts/list", "params": {}})["result"]["prompts"]}
    assert len(prompt_names) >= 12
    assert "supreme_v10b_vibe_coding" in prompt_names

    assert len(get_registered_tools()) >= 65

    nx = NexusControlHubEngine(repo_root=REPO_ROOT).get_overview()
    assert nx["totals"]["consoles_count"] >= 27
    assert "/vibe-coding" in {c["path"] for c in nx["consoles"]}

    orch = BuildEverythingOrchestrator(repo_root=REPO_ROOT)
    assert "vibe_coding_v10b" in [s["id"] for s in orch.list_stages(include_heavy=False, include_toolchains=False)]

    client = TestClient(create_app())
    assert client.get("/vibe-coding").status_code == 200
    assert client.get("/api/v1/vibe-coding/overview").json()["totals"]["archetypes_count"] == 12
    comp_res = client.post("/api/v1/vibe-coding/compile", json={"intent": "Build a B2B telemetry API", "stack": "fullstack_fastapi_ts"})
    assert comp_res.status_code == 200 and "execution_prompt" in comp_res.json()
    audit_res = client.post("/api/v1/vibe-coding/audit", json={"code": "def ok() -> int:\n    '''Return 1.'''\n    return 1\n"})
    assert audit_res.status_code == 200 and audit_res.json()["status"] == "VERIFIED_CLEAN_VIBE"
    assert client.get("/api/v1/vibe-coding/prompt?fmt=markdown&include_body=false").json()["byte_count"] >= 2_000_000
    assert client.post("/api/v1/vibe-coding/build-everything", json={"output_dir": str(tmp_path / "api_v10")}).status_code == 200

    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "omniverse.cli",
            "vibe-coding",
            "--build-everything",
            "--output-dir",
            str(tmp_path / "cli_v10"),
            "--verify",
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
        timeout=120,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr + proc.stdout
    assert "VIBE_CODING_V10B_COMPLETE" in proc.stdout
    man = json.loads((tmp_path / "cli_v10" / "VIBE_CODING_MANIFEST.json").read_text(encoding="utf-8"))
    assert man["archetypes_materialized_count"] == 12
