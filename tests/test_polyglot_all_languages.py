"""Red-Green TDD Suite: OMEGA POLYGLOT OS — Build & Verify Across All Coding Languages."""

from __future__ import annotations

import sqlite3
import subprocess
import sys
from pathlib import Path

from fastapi.testclient import TestClient

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_polyglot_toolchain_discovery_and_catalog():
    """Verify honest host toolchain discovery across compiled, scripted, SQL, and repo-spec languages."""
    from omniverse.polyglot.toolchain_registry import discover_language_catalog

    catalog = discover_language_catalog(repo_root=REPO_ROOT)
    by_id = {entry["lang_id"]: entry for entry in catalog["languages"]}

    required_langs = {
        "python",
        "rust",
        "go",
        "typescript",
        "nodejs",
        "webassembly",
        "csharp",
        "vbnet",
        "msil",
        "jscript_net",
        "sqlite_sql",
        "duckdb_sql",
        "perl",
        "gnu_awk",
        "bash",
        "powershell",
        "batch",
        "cpp23_rtos",
        "c_ebpf",
        "cuda",
        "systemverilog",
        "openqasm",
        "protobuf",
        "react_tsx_vite",
    }
    assert required_langs.issubset(by_id.keys())
    assert catalog["totals"]["languages_cataloged"] >= 24
    assert by_id["python"]["available"] is True
    assert by_id["rust"]["available"] is True
    assert by_id["go"]["available"] is True
    assert by_id["csharp"]["available"] is True
    assert by_id["webassembly"]["available"] is True


def test_polyglot_compile_execute_and_cross_language_parity(tmp_path):
    """Build all executable language binaries/modules and prove mathematical + HITL parity across every language."""
    from omniverse.polyglot.polyglot_engine import PolyglotBuildEngine

    eng = PolyglotBuildEngine(repo_root=REPO_ROOT)
    out_dir = tmp_path / "polyglot_suite"
    bin_dir = tmp_path / "polyglot_bin"

    man = eng.build_everything(
        output_dir=out_dir,
        bin_dir=bin_dir,
        include_heavy_monorepo_checks=False,
    )

    assert man["status"] == "POLYGLOT_ALL_LANGUAGES_COMPLETE"
    assert man["parity_all_passed"] is True
    assert man["totals"]["languages_compiled_and_executed"] >= 8
    assert man["totals"]["languages_executed_total"] >= 16
    assert man["totals"]["languages_offline_verified"] >= 7
    assert (out_dir / "polyglot.db").is_file()
    assert (out_dir / "index.html").is_file()
    assert (out_dir / "POLYGLOT_BLUEPRINT.json").is_file()
    assert (out_dir / "POLYGLOT_MASTER_DOSSIER.md").is_file()
    assert (out_dir / "POLYGLOT_MANIFEST.json").is_file()
    assert len(man["manifest_sha256"]) == 64

    # Compiled executables & artifacts must physically exist
    for expected_rel in (
        "omniverse_go_engine.exe",
        "omniverse_cs_governor.exe",
        "omniverse_vb_ledger.exe",
        "omniverse_il_kernel.exe",
        "omniverse_js_net_cli.exe",
        "omniverse_ts_core.js",
        "omniverse_ledger.wasm",
        "planetary_node.s",
    ):
        fp = bin_dir / expected_rel
        assert fp.is_file() and fp.stat().st_size > 0, f"Missing compiled artifact: {fp}"

    # Verify cross-language parity results: settled cash = 100000 strictly separate from pipeline = 280000
    for lang_res in man["results"]:
        if lang_res["mode"] in {"COMPILED_AND_EXECUTED", "EXECUTED"}:
            parity = lang_res["parity"]
            assert parity["settled_cash_inr"] == 100000, lang_res
            assert parity["pipeline_value_inr"] == 280000, lang_res
            assert parity["hitl_required"] is True, lang_res
            assert parity["transfer_allowed"] is False, lang_res
            assert parity["settled_vs_pipeline_isolated"] is True, lang_res

    with sqlite3.connect(out_dir / "polyglot.db") as conn:
        cnt = conn.execute("SELECT COUNT(*) FROM language_builds WHERE status = 'PASSED'").fetchone()[0]
        assert cnt >= 24


def test_polyglot_skill20_mcp_nexus_builder_api_and_cli(tmp_path):
    """Verify Skill #20, MCP (51/53 tools, 11 resources, 8 prompts), Nexus, BuildEverything stage, API & CLI."""
    sys.path.insert(0, str(REPO_ROOT / "packages" / "omega-mcp" / "src"))
    from omega_mcp.tools import get_registered_tools

    from omniverse.agents.unified_stack import UnifiedOmniStackEngine
    from omniverse.api.app import create_app
    from omniverse.build_everything import BuildEverythingOrchestrator
    from omniverse.mcp.server import OmniverseMCPServer
    from omniverse.mcp.stdio_server import OmniverseStdioMCPServer
    from omniverse.nexus_hub import NexusControlHubEngine

    skill_md = REPO_ROOT / ".agents" / "skills" / "polyglot-build-everything" / "SKILL.md"
    assert skill_md.is_file()
    inv = UnifiedOmniStackEngine(repo_root=REPO_ROOT).get_inventory(include_details=False)
    assert inv["skills_count"] >= 20

    server = OmniverseMCPServer()
    tools = server.list_tools()
    assert len(tools) >= 51
    tool_names = {t["name"] for t in tools}
    assert {"polyglot_inventory", "polyglot_build_everything"}.issubset(tool_names)

    stdio = OmniverseStdioMCPServer(mcp_server=server)
    res_uris = {r["uri"] for r in stdio.handle_request({"jsonrpc": "2.0", "id": 1, "method": "resources/list", "params": {}})["result"]["resources"]}
    assert len(res_uris) >= 11
    assert "omniverse://polyglot" in res_uris

    prompt_names = {p["name"] for p in stdio.handle_request({"jsonrpc": "2.0", "id": 2, "method": "prompts/list", "params": {}})["result"]["prompts"]}
    assert len(prompt_names) >= 8
    assert "polyglot_build_everything_all_languages" in prompt_names

    assert len(get_registered_tools()) >= 53

    nx = NexusControlHubEngine(repo_root=REPO_ROOT).get_overview()
    assert nx["totals"]["consoles_count"] >= 23
    assert "/polyglot" in {c["path"] for c in nx["consoles"]}

    orch = BuildEverythingOrchestrator(repo_root=REPO_ROOT)
    assert "polyglot_all_languages" in [s["id"] for s in orch.list_stages(include_heavy=False, include_toolchains=False)]

    client = TestClient(create_app())
    assert client.get("/polyglot").status_code == 200
    assert client.get("/api/v1/polyglot/overview").status_code == 200
    exec_resp = client.get("/api/v1/polyglot/execute?settled_inr=75000&new_settled_inr=25000&pipeline_inr=280000&payout_usd=12000")
    assert exec_resp.status_code == 200
    assert exec_resp.json()["parity_all_passed"] is True
    assert client.post(
        "/api/v1/polyglot/build-everything",
        json={"output_dir": str(tmp_path / "api_pg"), "bin_dir": str(tmp_path / "api_pg_bin")},
    ).status_code == 200

    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "omniverse.cli",
            "polyglot",
            "--build-everything",
            "--output-dir",
            str(tmp_path / "cli_pg"),
            "--bin-dir",
            str(tmp_path / "cli_pg_bin"),
            "--verify",
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
        timeout=120,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr + proc.stdout
    assert "POLYGLOT_ALL_LANGUAGES_COMPLETE" in proc.stdout
