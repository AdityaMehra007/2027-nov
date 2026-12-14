"""Red-Green TDD Suite: Unified Sovereign Nexus Switchboard (/nexus) & Prompt Explorer."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from fastapi.testclient import TestClient

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_nexus_overview_prompts_and_console_registry():
    """Verify NexusControlHubEngine inventories all consoles, Master Prompts, skills, agents & MCP tools."""
    from omniverse.nexus_hub import NexusControlHubEngine

    ov = NexusControlHubEngine(repo_root=REPO_ROOT).get_overview()
    assert ov["status"] == "NEXUS_CONTROL_HUB_READY"
    assert ov["totals"]["consoles_count"] >= 20
    assert ov["totals"]["prompt_packs_count"] >= 10
    assert ov["totals"]["skills_count"] >= 17
    assert ov["totals"]["agent_os_count"] == 25
    assert ov["totals"]["swarm_fleet_count"] == 8
    assert ov["totals"]["mcp_tools_count"] >= 42
    assert ov["totals"]["dev_universe_resources"] >= 40000
    assert ov["settled_vs_pipeline_enforced"] is True
    names = {p["filename"] for p in ov["prompt_packs"]}
    assert "THE_SUPREME_V5B_SINGULARITY_MASTER_PROMPT.md" in names
    assert "THE_SUPREME_V4B_HACKER_DEV_OMNIVERSE_MASTER_PROMPT.md" in names


def test_nexus_api_prompt_traversal_guard_and_static_export(tmp_path):
    """Verify Nexus HTTP endpoints, path traversal protection, and static hub materialization."""
    from omniverse.api.app import create_app
    from omniverse.nexus_hub import NexusControlHubEngine

    out = tmp_path / "nexus_hub"
    man = NexusControlHubEngine(repo_root=REPO_ROOT).build_everything(output_dir=out)
    assert man["status"] == "NEXUS_BUILD_EVERYTHING_COMPLETE"
    assert (out / "index.html").is_file()
    assert (out / "nexus_catalog.json").is_file()
    assert (out / "NEXUS_MANIFEST.json").is_file()

    client = TestClient(create_app())
    r_ov = client.get("/api/v1/nexus/overview")
    assert r_ov.status_code == 200
    assert r_ov.json()["totals"]["mcp_tools_count"] >= 42

    r_pr = client.get("/api/v1/nexus/prompts")
    assert r_pr.status_code == 200
    assert r_pr.json()["total"] >= 10

    r_v5 = client.get("/api/v1/nexus/prompts/THE_SUPREME_V5B_SINGULARITY_MASTER_PROMPT.md?include_body=false")
    assert r_v5.status_code == 200
    assert r_v5.json()["byte_count"] >= 1_070_000

    # Strict path traversal guard
    for bad in ("../AGENTS.md", "..\\GLOSSARY.md", "pyproject.toml"):
        r_bad = client.get(f"/api/v1/nexus/prompts/{bad}")
        assert r_bad.status_code in (400, 404)


def test_nexus_interactive_ui_and_cli(tmp_path):
    """Verify /nexus interactive web switchboard (CSP-clean) & `omniverse.cli nexus` command."""
    from omniverse.api.app import create_app

    client = TestClient(create_app())
    ui = client.get("/nexus")
    assert ui.status_code == 200
    for marker in (
        "/api/v1/money-engine/ladder",
        "/api/v1/atlas/fabric/dev-universe",
        "/api/v1/omni-stack/agent-execute",
        "/api/v1/omni-stack/mcp/call",
        "/singularity-v5b",
        "/hacker-codex",
        "/money-engine",
    ):
        assert marker in ui.text

    cli_dir = tmp_path / "cli_nexus"
    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "omniverse.cli",
            "nexus",
            "--build-everything",
            "--output-dir",
            str(cli_dir),
            "--verify",
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
        timeout=30,
        check=False,
    )
    assert proc.returncode == 0
    assert "VERIFIED" in proc.stdout
    manifest = json.loads((cli_dir / "NEXUS_MANIFEST.json").read_text(encoding="utf-8"))
    assert manifest["consoles_count"] >= 20
