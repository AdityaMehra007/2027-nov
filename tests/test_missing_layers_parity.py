"""Red-Green TDD Suite: Missing Layers Parity (Skill #18, MCP 46/48 Tools, Nexus UI Build-All, Hardware/Quantum & Rust Check)."""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

from fastapi.testclient import TestClient

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_skill_18_nexus_build_everything_registered():
    """Verify .agents/skills/nexus-build-everything/SKILL.md exists with valid frontmatter and >=18 workspace skills."""
    from omniverse.agents.unified_stack import UnifiedOmniStackEngine

    skill_md = REPO_ROOT / ".agents" / "skills" / "nexus-build-everything" / "SKILL.md"
    assert skill_md.is_file()
    content = skill_md.read_text(encoding="utf-8")
    assert content.startswith("---")
    assert "name: nexus-build-everything" in content
    assert "description:" in content

    inv = UnifiedOmniStackEngine(repo_root=REPO_ROOT).get_inventory(include_details=False)
    assert inv["skills_count"] >= 18
    assert inv["valid_skills_count"] >= 18


def test_mcp_nexus_build_everything_tools_resources_prompts_and_omega_bridge(tmp_path):
    """Verify OmniverseMCPServer (>=46 tools), stdio (>=9 resources, >=6 prompts) & omega-mcp (>=48 tools)."""
    sys.path.insert(0, str(REPO_ROOT / "packages" / "omega-mcp" / "src"))
    from omega_mcp.tools import get_registered_tools

    from omniverse.mcp.server import OmniverseMCPServer
    from omniverse.mcp.stdio_server import OmniverseStdioMCPServer

    server = OmniverseMCPServer()
    tools = server.list_tools()
    tool_names = {t["name"] for t in tools}
    assert len(tools) >= 46
    for req in (
        "nexus_overview",
        "nexus_build_everything",
        "build_everything_status",
        "build_everything_execute",
    ):
        assert req in tool_names

    ov = server.call_tool("nexus_overview", {})
    assert ov["status"] == "NEXUS_CONTROL_HUB_READY"
    assert ov["totals"]["skills_count"] >= 18
    assert ov["totals"]["mcp_tools_count"] >= 46
    assert "toolchains" in ov

    st = server.call_tool("build_everything_status", {})
    assert "toolchains" in st
    assert "stages_defined" in st and st["stages_defined"] >= 14

    exec_res = server.call_tool(
        "build_everything_execute",
        {
            "output_dir": str(tmp_path / "mcp_build"),
            "report_path": str(tmp_path / "MCP_BUILD.md"),
            "suite_root": str(tmp_path / "mcp_suites"),
            "include_prompts": False,
            "include_heavy": False,
            "include_toolchains": False,
        },
    )
    assert exec_res["status"] == "BUILD_EVERYTHING_MASTER_COMPLETE"
    assert exec_res["stages_failed"] == 0

    stdio = OmniverseStdioMCPServer(mcp_server=server)
    res_list = stdio.handle_request({"jsonrpc": "2.0", "id": 1, "method": "resources/list", "params": {}})
    uris = {r["uri"] for r in res_list["result"]["resources"]}
    assert len(uris) >= 9
    assert "omniverse://nexus" in uris
    assert "omniverse://build-manifest" in uris

    read_nx = stdio.handle_request({"jsonrpc": "2.0", "id": 2, "method": "resources/read", "params": {"uri": "omniverse://nexus"}})
    assert "NEXUS_CONTROL_HUB_READY" in read_nx["result"]["contents"][0]["text"]

    read_bm = stdio.handle_request({"jsonrpc": "2.0", "id": 3, "method": "resources/read", "params": {"uri": "omniverse://build-manifest"}})
    assert "toolchains" in read_bm["result"]["contents"][0]["text"]

    prompts_list = stdio.handle_request({"jsonrpc": "2.0", "id": 4, "method": "prompts/list", "params": {}})
    prompt_names = {p["name"] for p in prompts_list["result"]["prompts"]}
    assert len(prompt_names) >= 6
    assert "omniverse_build_everything" in prompt_names

    omega_names = {t["name"] for t in get_registered_tools()}
    assert len(omega_names) >= 48
    assert {"nexus_overview", "build_everything_status", "build_everything_execute"}.issubset(omega_names)


def test_nexus_ui_toolchains_panel_and_hardware_quantum_stage(tmp_path):
    """Verify /nexus exposes built toolchains + build-all trigger, and BuildEverything runs hardware/quantum checks."""
    from omniverse.api.app import create_app
    from omniverse.build_everything import BuildEverythingOrchestrator
    from omniverse.nexus_hub import NexusControlHubEngine

    hub_ov = NexusControlHubEngine(repo_root=REPO_ROOT).get_overview()
    assert "toolchains" in hub_ov
    assert hub_ov["toolchains"]["rust_libs"]["target/release/libaether_core.rlib"]["exists"] is True

    client = TestClient(create_app())
    ui_html = client.get("/nexus").text
    assert "/api/v1/nexus/build-all" in ui_html
    assert "triggerBuildAll()" in ui_html
    assert "Built Native &amp; Package Toolchains" in ui_html

    orch = BuildEverythingOrchestrator(repo_root=REPO_ROOT)
    stage_ids = [s["id"] for s in orch.list_stages(include_heavy=False, include_toolchains=False)]
    assert "hardware_rtos_and_2052" in stage_ids

    res = orch.build_everything(
        output_dir=tmp_path / "out",
        report_path=tmp_path / "REP.md",
        suite_root=tmp_path / "suites",
        include_prompts=False,
        include_heavy=False,
        include_toolchains=False,
    )
    hw_stage = next(s for s in res["stages"] if s["id"] == "hardware_rtos_and_2052")
    assert hw_stage["details"]["hardware_all_passed"] is True
    assert len(hw_stage["details"]["quantum_bitstring"]) == 4
    assert isinstance(hw_stage["details"]["quantum_eigenvalue"], float)
    assert hw_stage["details"]["institutional_engines_count"] == 100
    assert hw_stage["details"]["selfhosted_stacks_count"] >= 10
    assert hw_stage["details"]["examples_count"] >= 8


def test_cargo_check_all_targets_zero_errors():
    """Verify root Cargo.toml lib + planetary_node bin typecheck cleanly with `cargo check --all-targets`."""
    if not shutil.which("cargo"):
        return
    proc = subprocess.run(
        ["cargo", "check", "--all-targets", "--manifest-path", "Cargo.toml"],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr + proc.stdout
