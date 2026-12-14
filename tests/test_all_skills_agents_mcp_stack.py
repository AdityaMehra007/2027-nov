"""Red-Green TDD Suite: Unified Skills, 25+8 Agents, Subagent/Workflow Hooks & 35-Tool MCP Stack."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from fastapi.testclient import TestClient

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_workspace_skills_and_antigravity_plugin_bundle():
    """Verify all 15 workspace skills + Antigravity omniverse-supreme plugin bundle."""
    skills_dir = REPO_ROOT / ".agents" / "skills"
    required_skills = {
        "browser-qa",
        "build-phase",
        "chaos-test",
        "eval-and-redteam",
        "global-money-engine",
        "omega-atlas-command",
        "omega-infinity-os",
        "omega-mcp-bridge",
        "omniverse-agency",
        "omniverse-command",
        "omniverse-intel",
        "omniverse-ops",
        "security-audit",
        "ship-prod",
        "swarm-subagent-orchestrator",
    }
    discovered = {p.name for p in skills_dir.iterdir() if p.is_dir() and (p / "SKILL.md").is_file()}
    assert required_skills.issubset(discovered)
    for skill_name in required_skills:
        text = (skills_dir / skill_name / "SKILL.md").read_text(encoding="utf-8")
        assert text.startswith("---"), f"{skill_name} missing YAML frontmatter"
        assert f"name: {skill_name}" in text
        assert "description:" in text

    plugin_dir = REPO_ROOT / ".agents" / "plugins" / "omniverse-supreme"
    plugin_json = json.loads((plugin_dir / "plugin.json").read_text(encoding="utf-8"))
    mcp_json = json.loads((plugin_dir / "mcp_config.json").read_text(encoding="utf-8"))
    rules_md = (plugin_dir / "rules" / "AGENTS.md").read_text(encoding="utf-8")
    assert plugin_json["name"] == "omniverse-supreme"
    assert "omniverse-mcp" in mcp_json["mcpServers"]
    assert "omniverse.mcp.stdio_server" in " ".join(mcp_json["mcpServers"]["omniverse-mcp"]["args"])
    assert "SecurityGovernor" in rules_md


def test_omniverse_mcp_server_35_tools_and_agent_swarm_dispatch(tmp_path):
    """Verify OmniverseMCPServer exposes >=35 tools including 25-Agent OS, 8-Agent Swarm & Stack Inventory."""
    from omniverse.mcp.server import OmniverseMCPServer

    server = OmniverseMCPServer()
    tools = server.list_tools()
    names = {t["name"] for t in tools}
    assert len(tools) >= 35
    for required in (
        "agent_os_list_agents",
        "agent_os_execute_agent",
        "swarm_list_fleet",
        "swarm_run_client_pipeline",
        "omni_stack_inventory",
        "omni_master_prompt_export",
        "omega_infinity_v3b_prompt",
        "money_engine_ladder",
    ):
        assert required in names

    agents_res = server.call_tool("agent_os_list_agents", {})
    assert agents_res["total"] == 25

    exec_res = server.call_tool(
        "agent_os_execute_agent",
        {
            "role_name": "Chief Intelligence Agent",
            "prompt": "Audit macro liquidity and settled revenue invariants cleanly.",
            "requested_tool": "omniverse_ledger_read",
        },
    )
    assert exec_res["status"] == "COMPLETED"
    assert exec_res["tool_output"]["tool_name"] == "omniverse_ledger_read"

    fleet_res = server.call_tool("swarm_list_fleet", {})
    assert fleet_res["total"] == 8

    swarm_res = server.call_tool(
        "swarm_run_client_pipeline",
        {"hub": "BENGALURU", "contract_value_usd": 12000.0, "build_root": str(tmp_path / "mcp_swarm")},
    )
    assert swarm_res["status"] == "SUCCESS"
    assert swarm_res["forged_package"]["total_files"] >= 3
    assert swarm_res["hitl_gate_status"] == "GATED_PENDING_APPROVAL"
    assert swarm_res["pipeline_quote_usd"] == 12000.0
    assert swarm_res["reconciled_settled_usd"] == 0.0

    inv_res = server.call_tool("omni_stack_inventory", {"include_details": False})
    assert inv_res["skills_count"] >= 15
    assert inv_res["agent_os_count"] == 25
    assert inv_res["swarm_fleet_count"] == 8
    assert inv_res["mcp_tools_count"] >= 35


def test_mcp_stdio_jsonrpc_and_omega_mcp_package_bridge():
    """Verify JSON-RPC 2.0 stdio transport (tools, resources, prompts) and omega-mcp 35+ tool bridge."""
    from omniverse.mcp.stdio_server import OmniverseStdioMCPServer

    stdio = OmniverseStdioMCPServer()
    init_resp = stdio.handle_request({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
    assert init_resp["result"]["serverInfo"]["name"] == "omniverse-mcp"
    assert "tools" in init_resp["result"]["capabilities"]
    assert "resources" in init_resp["result"]["capabilities"]
    assert "prompts" in init_resp["result"]["capabilities"]

    list_resp = stdio.handle_request({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
    assert len(list_resp["result"]["tools"]) >= 35

    res_resp = stdio.handle_request({"jsonrpc": "2.0", "id": 3, "method": "resources/list", "params": {}})
    uris = {r["uri"] for r in res_resp["result"]["resources"]}
    assert {"omniverse://status", "omniverse://skills", "omniverse://agents"} <= uris

    read_res = stdio.handle_request(
        {"jsonrpc": "2.0", "id": 4, "method": "resources/read", "params": {"uri": "omniverse://skills"}}
    )
    skills_payload = json.loads(read_res["result"]["contents"][0]["text"])
    assert skills_payload["skills_count"] >= 15

    prompts_resp = stdio.handle_request({"jsonrpc": "2.0", "id": 5, "method": "prompts/list", "params": {}})
    assert len(prompts_resp["result"]["prompts"]) >= 3

    # Real subprocess stdio round-trip
    lines = "\n".join([
        json.dumps({"jsonrpc": "2.0", "id": 10, "method": "initialize", "params": {}}),
        json.dumps({"jsonrpc": "2.0", "id": 11, "method": "tools/call", "params": {"name": "omni_stack_inventory", "arguments": {}}}),
    ]) + "\n"
    proc = subprocess.run(
        [sys.executable, "-m", "omniverse.mcp.stdio_server"],
        input=lines,
        text=True,
        capture_output=True,
        cwd=str(REPO_ROOT),
        timeout=30,
        check=False,
    )
    assert proc.returncode == 0
    out_msgs = [json.loads(line) for line in proc.stdout.strip().splitlines() if line.strip()]
    assert len(out_msgs) == 2
    call_data = json.loads(out_msgs[1]["result"]["content"][0]["text"])
    assert call_data["mcp_tools_count"] >= 35

    # Standalone omega-mcp package bridge
    from omega_mcp.tools import get_registered_tools

    pkg_tools = get_registered_tools()
    assert len(pkg_tools) >= 35


def test_unified_omni_stack_engine_execution_api_and_cli(tmp_path):
    """Verify UnifiedOmniStackEngine runs all skills, agents, MCP tools & writes report + API/CLI."""
    from omniverse.agents.unified_stack import UnifiedOmniStackEngine
    from omniverse.api.app import create_app

    eng = UnifiedOmniStackEngine(repo_root=REPO_ROOT)
    report = eng.execute_all(
        build_root=str(tmp_path / "unified_swarm"),
        report_dir=tmp_path / "artifacts",
    )
    assert report["status"] == "OMNI_STACK_ALL_VERIFIED"
    assert report["inventory"]["skills_count"] >= 15
    assert report["inventory"]["agent_os_count"] == 25
    assert report["inventory"]["swarm_fleet_count"] == 8
    assert report["inventory"]["internal_tools_count"] >= 22
    assert report["inventory"]["mcp_tools_count"] >= 35
    assert report["execution"]["agent_os_agents_verified"] == 25
    assert report["execution"]["least_privilege_enforced"] is True
    assert report["execution"]["hitl_gate_verified"] is True
    assert report["execution"]["settled_vs_pipeline_verified"] is True
    assert report["execution"]["swarm_pipeline_files"] >= 3
    assert report["execution"]["stdio_mcp_roundtrip_ok"] is True
    assert (tmp_path / "artifacts" / "ALL_SKILLS_AGENTS_MCP_REPORT.md").is_file()
    assert (tmp_path / "artifacts" / "ALL_SKILLS_AGENTS_MCP_REPORT.json").is_file()

    client = TestClient(create_app())
    inv = client.get("/api/v1/omni-stack/inventory")
    assert inv.status_code == 200
    assert inv.json()["mcp_tools_count"] >= 35

    exec_api = client.post(
        "/api/v1/omni-stack/agent-execute",
        json={
            "role_name": "Chief Intelligence Agent",
            "prompt": "Check settled cash vs pipeline value.",
            "requested_tool": "omniverse_ledger_read",
        },
    )
    assert exec_api.status_code == 200
    assert exec_api.json()["status"] == "COMPLETED"

    mcp_list = client.get("/api/v1/omni-stack/mcp/tools")
    assert mcp_list.status_code == 200
    assert mcp_list.json()["total"] >= 35

    ui_resp = client.get("/omni-stack")
    assert ui_resp.status_code == 200
    assert "OMNIVERSE" in ui_resp.text and "MCP" in ui_resp.text

    cli_res = subprocess.run(
        [sys.executable, "-m", "omniverse.cli", "omni-stack", "--verify"],
        text=True,
        capture_output=True,
        cwd=str(REPO_ROOT),
        timeout=30,
        check=False,
    )
    assert cli_res.returncode == 0
    assert "VERIFIED" in cli_res.stdout
