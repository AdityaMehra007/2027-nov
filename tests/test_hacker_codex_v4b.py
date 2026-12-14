"""Red-Green TDD Suite: V4,000,000,000.0 Hacker, Developer & Open-Source Build-Everything OS."""

from __future__ import annotations

import json
import sqlite3
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from fastapi.testclient import TestClient

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_hacker_dev_universe_inventory_and_scratch_catalog():
    """Verify live workspace hacker/dev repo audit, 16 scratch builds, 12 archetypes & DevUniverse index."""
    from omniverse.hacker_codex.inventory import (
        DEV_PROTOTYPES_4,
        HACKER_DEV_ARCHETYPES_12,
        SCRATCH_BUILD_SYSTEMS_16,
        HackerDevUniverseInventory,
    )

    assert len(SCRATCH_BUILD_SYSTEMS_16) == 16
    assert len(HACKER_DEV_ARCHETYPES_12) == 12
    assert len(DEV_PROTOTYPES_4) == 4

    inv = HackerDevUniverseInventory(repo_root=REPO_ROOT).collect_snapshot(sample_query="compiler")
    assert inv["workspace_repos_count"] >= 18
    assert inv["dev_universe_total_resources"] >= 40000
    assert len(inv["dev_universe_sources"]) == 14
    assert len(inv["byox_benchmarks"]) >= 20
    assert inv["anti996_stats"]["whitelisted_wlb_companies"] >= 1
    assert inv["ethical_guardrail"] == "AUTHORIZED_DEFENSIVE_LAB_ONLY"


def test_hacker_codex_build_everything_and_runnable_prototypes(tmp_path):
    """Verify SQLite DB, markdown/JSON specs, HTML terminal & 4 runnable scratch prototypes."""
    from omniverse.hacker_codex.builder import HackerDevBuildEverythingEngine

    out_dir = tmp_path / "hacker_suite"
    manifest = HackerDevBuildEverythingEngine(repo_root=REPO_ROOT).build_everything(output_dir=out_dir)

    assert manifest["status"] == "HACKER_CODEX_BUILD_EVERYTHING_COMPLETE"
    assert manifest["scratch_systems_count"] == 16
    assert manifest["archetypes_count"] == 12
    assert manifest["prototypes_built"] == 4
    assert (out_dir / "hacker_codex.db").is_file()
    assert (out_dir / "BYOX_BENCHMARKS_AND_SYSTEMS.md").is_file()
    assert (out_dir / "HACKER_DEV_MATRICES.json").is_file()
    assert (out_dir / "index.html").is_file()
    assert (out_dir / "HACKER_CODEX_MANIFEST.json").is_file()

    with sqlite3.connect(out_dir / "hacker_codex.db") as conn:
        assert conn.execute("SELECT COUNT(*) FROM repo_atlas").fetchone()[0] >= 18
        assert conn.execute("SELECT COUNT(*) FROM scratch_builds").fetchone()[0] == 16
        assert conn.execute("SELECT COUNT(*) FROM dev_archetypes").fetchone()[0] == 12

    proto_dir = out_dir / "prototypes"
    for fname in ("mini_lsm_kv.py", "tiny_bytecode_vm.py", "merkle_git_dag.py", "consistent_hash_ring.py"):
        fpath = proto_dir / fname
        assert fpath.is_file()
        run = subprocess.run(
            [sys.executable, str(fpath)],
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
        assert run.returncode == 0, f"Prototype {fname} failed: {run.stderr}"
        assert "VERIFIED" in run.stdout


def test_v4b_hacker_dev_master_prompt_markdown_and_valid_xml(tmp_path):
    """Verify V4B Markdown (>1.05 MB) & XML (>1.45 MB, well-formed) unite V3B+V2B+V1B & hacker repos."""
    from omniverse.hacker_codex.prompt_compiler import (
        V4B_HACKER_VERSION_TAG,
        compile_v4b_hacker_dev_prompt,
        export_v4b_hacker_dev_prompt_pack,
    )

    md = compile_v4b_hacker_dev_prompt(fmt="markdown")
    assert md["version"] == V4B_HACKER_VERSION_TAG
    assert md["byte_count"] >= 1_050_000
    for marker in (
        "V4,000,000,000.0-HACKER-DEV-OMNIVERSE",
        "build-your-own-x",
        "developer-roadmap",
        "system-design-primer",
        "AUTHORIZED_DEFENSIVE_LAB_ONLY",
        "V3,000,000,000.0-OMEGA-INFINITY-GLOBAL-OS",
    ):
        assert marker in md["content"]

    xml_res = compile_v4b_hacker_dev_prompt(fmt="xml")
    assert xml_res["byte_count"] >= 1_450_000
    root = ET.fromstring(xml_res["content"])
    assert root.tag == "omniverse_v4b_hacker_dev_master_prompt"

    pack = export_v4b_hacker_dev_prompt_pack(repo_root=tmp_path)
    assert len(pack["files"]) == 3
    for fp in pack["files"]:
        assert Path(fp).is_file()


def test_hacker_codex_skill_mcp_api_and_cli(tmp_path):
    """Verify 16th skill, >=39 Omniverse MCP tools, >=41 omega-mcp tools, FastAPI /hacker-codex & CLI."""
    from omega_mcp.tools import get_registered_tools

    from omniverse.api.app import create_app
    from omniverse.mcp.server import OmniverseMCPServer
    from omniverse.mcp.stdio_server import OmniverseStdioMCPServer

    skill_md = REPO_ROOT / ".agents" / "skills" / "hacker-dev-omniverse" / "SKILL.md"
    assert skill_md.is_file()
    skill_text = skill_md.read_text(encoding="utf-8")
    assert "name: hacker-dev-omniverse" in skill_text

    mcp = OmniverseMCPServer()
    tools = mcp.list_tools()
    tool_names = {t["name"] for t in tools}
    assert len(tools) >= 39
    assert {"hacker_codex_inventory", "hacker_codex_build_everything", "hacker_codex_v4b_prompt"} <= tool_names

    mcp_inv = mcp.call_tool("hacker_codex_inventory", {})
    assert mcp_inv["dev_universe_total_resources"] >= 40000

    stdio = OmniverseStdioMCPServer(mcp_server=mcp)
    res_list = stdio.handle_request({"jsonrpc": "2.0", "id": 1, "method": "resources/list", "params": {}})
    assert any(r["uri"] == "omniverse://hacker-codex" for r in res_list["result"]["resources"])
    pr_list = stdio.handle_request({"jsonrpc": "2.0", "id": 2, "method": "prompts/list", "params": {}})
    assert any(p["name"] == "supreme_v4b_hacker_dev" for p in pr_list["result"]["prompts"])

    assert len(get_registered_tools()) >= 41

    client = TestClient(create_app())
    r_inv = client.get("/api/v1/hacker-codex/inventory")
    assert r_inv.status_code == 200
    assert r_inv.json()["workspace_repos_count"] >= 18

    r_bp = client.get("/api/v1/hacker-codex/blueprints")
    assert r_bp.status_code == 200
    assert len(r_bp.json()["scratch_builds"]) == 16

    r_build = client.post(
        "/api/v1/hacker-codex/build-everything",
        json={"output_dir": str(tmp_path / "api_suite")},
    )
    assert r_build.status_code == 200
    assert r_build.json()["prototypes_built"] == 4

    r_pr = client.get("/api/v1/hacker-codex/prompt?fmt=markdown&include_body=false")
    assert r_pr.status_code == 200
    assert r_pr.json()["byte_count"] >= 1_050_000

    r_ui = client.get("/hacker-codex")
    assert r_ui.status_code == 200
    assert "HACKER" in r_ui.text and "44,976" in r_ui.text

    cli_out_dir = tmp_path / "cli_hacker_suite"
    cli = subprocess.run(
        [
            sys.executable,
            "-m",
            "omniverse.cli",
            "hacker-codex",
            "--build-everything",
            "--output-dir",
            str(cli_out_dir),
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
    manifest = json.loads((cli_out_dir / "HACKER_CODEX_MANIFEST.json").read_text(encoding="utf-8"))
    assert manifest["prototypes_built"] == 4
