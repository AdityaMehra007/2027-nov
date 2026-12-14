"""Red-Green TDD suite: OMEGA ATLAS 300 Ways to Use Everything in Day-to-Day Life."""

from __future__ import annotations

import json
import subprocess
import sys

import pytest
from fastapi.testclient import TestClient

from omniverse.api.app import create_app
from omniverse.mcp.server import OmniverseMCPServer
from omniverse.omega_atlas import OmegaAgentOS, Role, TenantContext, ToolRegistry
from omniverse.omega_atlas.daily_life_300 import (
    DAILY_LIFE_300_CATALOG,
    DailyLifePlaybookEngine,
)


def test_300_daily_life_ways_catalog_completeness_and_least_privilege_alignment():
    """Verify exactly 300 unique actionable playbooks across 10 domains mapped strictly to authorized agents/tools."""
    assert len(DAILY_LIFE_300_CATALOG) == 300
    assert len({w.way_id for w in DAILY_LIFE_300_CATALOG}) == 300
    assert len({w.slug for w in DAILY_LIFE_300_CATALOG}) == 300
    assert len({w.title for w in DAILY_LIFE_300_CATALOG}) == 300

    domains: dict[str, int] = {}
    agent_os = OmegaAgentOS()
    tools = {t.tool_name for t in ToolRegistry().list_tools()}

    for w in DAILY_LIFE_300_CATALOG:
        domains[w.domain_code] = domains.get(w.domain_code, 0) + 1
        assert w.daily_life_scenario and w.expected_outcome
        assert w.cli_command and w.api_endpoint
        assert w.cadence in {"DAILY", "WEEKLY", "MONTHLY", "ON_DEMAND", "EVENT_DRIVEN"}
        assert w.safety_gate in {"AUTO_READ_ONLY", "SANDBOX_SIMULATION", "GOVERNOR_HUMAN_APPROVAL"}
        assert w.tool_name in tools, f"{w.way_id}: unknown tool {w.tool_name}"
        agent = agent_os.get_agent(w.assigned_agent)
        assert w.tool_name in agent.authorized_tools, (
            f"{w.way_id}: tool {w.tool_name!r} not in {w.assigned_agent!r} whitelist"
        )

    assert len(domains) == 10
    assert all(count == 30 for count in domains.values())


def test_search_routine_execution_and_export_of_300_ways(tmp_path):
    """Verify search, daily routine generator, live agent execution & Markdown/JSON handbook export."""
    engine = DailyLifePlaybookEngine()
    ctx_admin = TenantContext(tenant_id="default", actor_id="user", role=Role.ADMIN)
    ctx_viewer = TenantContext(tenant_id="default", actor_id="viewer", role=Role.VIEWER)

    res = engine.search(domain_code="L02", cadence="MONTHLY", limit=30)
    assert len(res) >= 3
    assert len(engine.search(query="rent", limit=10)) >= 1

    routine = engine.build_daily_routine(ctx=ctx_admin)
    assert len(routine["blocks"]) == 6
    assert routine["total_ways_referenced"] == 6

    # Execute 1 representative way from every domain L01..L10 live via OmegaAgentOS + ToolRegistry
    for d_idx in range(1, 11):
        code = f"L{d_idx:02d}"
        sample_way = engine.search(domain_code=code, limit=1)[0]
        exec_res = engine.execute_way(ctx=ctx_admin, way_id=sample_way.way_id)
        assert exec_res["status"] == "COMPLETED"
        assert exec_res["way_id"] == sample_way.way_id
        assert exec_res["tool_output"] is not None

    # VIEWER cannot run privileged workflow/sandbox way
    privileged = next(w for w in DAILY_LIFE_300_CATALOG if w.safety_gate == "SANDBOX_SIMULATION")
    with pytest.raises(PermissionError):
        engine.execute_way(ctx=ctx_viewer, way_id=privileged.way_id)

    exported = engine.export_handbook(output_dir=tmp_path / "life_handbook")
    md_path = tmp_path / "life_handbook" / "300_DAILY_LIFE_PLAYBOOK.md"
    json_path = tmp_path / "life_handbook" / "300_DAILY_LIFE_PLAYBOOK.json"
    assert md_path.exists() and json_path.exists()
    assert len(json.loads(json_path.read_text(encoding="utf-8"))["ways"]) == 300
    assert "LIFE-300" in md_path.read_text(encoding="utf-8")
    assert exported["total_ways"] == 300


def test_life_300_api_ui_mcp_and_cli():
    """Verify FastAPI /api/v1/atlas/life300/*, MCP tool, /atlas console button & CLI flags."""
    mcp = OmniverseMCPServer()
    assert "atlas_life_300" in {t["name"] for t in mcp.list_tools()}
    mcp_res = mcp.call_tool("atlas_life_300", {"domain": "L01", "limit": 5})
    assert mcp_res["total_catalog"] == 300 and len(mcp_res["ways"]) == 5

    client = TestClient(create_app(), base_url="http://localhost")
    list_res = client.get("/api/v1/atlas/life300?limit=300").json()
    assert list_res["total_ways"] == 300 and len(list_res["ways"]) == 300

    routine_res = client.get("/api/v1/atlas/life300/routine")
    assert routine_res.status_code == 200 and len(routine_res.json()["blocks"]) == 6

    exec_res = client.post("/api/v1/atlas/life300/LIFE-001/execute", json={"role": "ADMIN"})
    assert exec_res.status_code == 200 and exec_res.json()["status"] == "COMPLETED"

    denied = client.post("/api/v1/atlas/life300/LIFE-001/execute", json={"role": "VIEWER"})
    assert denied.status_code == 403

    assert "life300" in client.get("/atlas").text

    proc = subprocess.run(
        [sys.executable, "-u", "-m", "omniverse.cli", "omega-atlas", "--life-300", "--verify"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    assert proc.returncode == 0, f"STDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
    assert "300 / 300" in proc.stdout
