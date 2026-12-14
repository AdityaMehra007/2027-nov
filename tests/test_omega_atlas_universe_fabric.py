"""Red-Green TDD suite: OMEGA ATLAS Universe Hyper-Fabric ('build everything use everything')."""

from __future__ import annotations

import subprocess
import sys

from fastapi.testclient import TestClient

from omniverse.api.app import create_app
from omniverse.mcp.server import OmniverseMCPServer
from omniverse.omega_atlas import (
    OmegaAgentOS,
    OmegaCommandCenter,
    Role,
    TenantContext,
    ToolRegistry,
)
from omniverse.omega_atlas.universe_fabric import UniverseHyperFabric


def test_dev_universe_and_omniverse_ledger_adapters_with_safety():
    """Verify read-only FTS5 dev_universe (44.9k+) & segregated revenue vs pipeline SQLite ledger."""
    fabric = UniverseHyperFabric()

    du = fabric.search_dev_universe(query="fastapi", limit=5)
    assert du["total_indexed"] >= 40_000
    assert len(du["results"]) >= 1
    assert du["results"][0]["trust_level"] == "UNTRUSTED_DATA"

    ledger = fabric.read_ledger_telemetry()
    assert ledger["leads_count"] >= 200
    assert ledger["invoices_total"] >= 90
    assert ledger["reconciled_collected_revenue_inr"] > 0.0
    assert ledger["pipeline_value_inr"] > 0.0
    assert ledger["reconciled_vs_pipeline_segregated"] is True


def test_expanded_tool_registry_and_least_privilege_fabric_tools():
    """Verify all 22+ tools including DevUniverse, Ledger, Aether, PBFT, Derivatives & Cosmos-300."""
    tools = ToolRegistry()
    names = {t.tool_name for t in tools.list_tools()}
    assert {
        "dev_universe_search",
        "omniverse_ledger_read",
        "aether_hazard_assess",
        "pbft_consensus_verify",
        "derivatives_greeks",
        "cosmos_execute",
    }.issubset(names)

    agent_os = OmegaAgentOS(tool_registry=tools)
    for agent in agent_os.list_agents():
        assert "*" not in agent.authorized_tools
        assert 1 <= len(agent.authorized_tools) <= 6

    ctx = TenantContext(tenant_id="default", actor_id="architect", role=Role.ADMIN)
    res = agent_os.execute_agent_task(
        ctx=ctx,
        role_name="Chief Intelligence Agent",
        prompt="Inspect live DB revenue vs pipeline safely.",
        requested_tool="omniverse_ledger_read",
        tool_payload={},
    )
    assert res["status"] == "COMPLETED"
    assert res["tool_output"]["result"]["reconciled_vs_pipeline_segregated"] is True


def test_build_and_use_everything_fabric_api_mcp_and_cli(tmp_path):
    """Verify end-to-end Hyper-Fabric build, materialization, MCP tools, FastAPI routes & CLI."""
    cmd = OmegaCommandCenter()
    ctx = TenantContext(tenant_id="default", actor_id="founder", role=Role.ADMIN)
    fabric = UniverseHyperFabric(command_center=cmd)

    report = fabric.build_and_use_everything(
        ctx=ctx,
        materialize_dir=tmp_path / "atlas_build",
        propose_allocation_usd=50_000.0,
    )
    assert report["status"] == "BUILD_EVERYTHING_COMPLETE"
    assert report["subsystems_executed"] >= 10
    assert report["cosmos300"]["invariants_passed"] == 300
    assert report["omega100"]["invariants_passed"] == 100
    assert report["megacorp"]["top1000_indexed"] == 1000
    assert report["dev_universe_indexed"] >= 40_000
    assert report["aether_risk"]["vulnerability_index"] >= 0.0
    assert report["pbft_consensus"]["is_finalized"] is True
    assert report["derivatives_greeks"]["call_price"] > 0.0
    assert report["execution_gate"]["status"] == "GATED_PENDING_APPROVAL"
    assert len(report["manifest_sha256"]) == 64
    assert (tmp_path / "atlas_build" / "OMEGA_ATLAS_MASTER_MANIFEST.json").exists()
    assert (tmp_path / "atlas_build" / "UNIVERSE_SYNTHESIS_REPORT.md").exists()

    # MCP server integration preserves legacy 3 tools + adds 4 ATLAS tools
    mcp = OmniverseMCPServer()
    mcp_names = {t["name"] for t in mcp.list_tools()}
    assert {"generate_growth_kit", "get_system_status", "evaluate_resilience_risk"}.issubset(mcp_names)
    assert {"atlas_command_status", "atlas_ask", "atlas_dev_universe_search", "atlas_build_everything"}.issubset(mcp_names)
    mcp_du = mcp.call_tool("atlas_dev_universe_search", {"query": "python", "limit": 3})
    assert mcp_du["total_indexed"] >= 40_000

    # FastAPI endpoints & RBAC check
    client = TestClient(create_app(), base_url="http://localhost")
    assert client.get("/api/v1/atlas/fabric/dev-universe?q=fastapi&limit=3").status_code == 200
    ledger_res = client.get("/api/v1/atlas/fabric/ledger")
    assert ledger_res.status_code == 200 and ledger_res.json()["reconciled_vs_pipeline_segregated"] is True

    # VIEWER cannot run build-everything (403 Forbidden)
    denied = client.post("/api/v1/atlas/fabric/build-everything", json={"role": "VIEWER"})
    assert denied.status_code == 403

    ok_build = client.post("/api/v1/atlas/fabric/build-everything", json={"role": "ADMIN"})
    assert ok_build.status_code == 200 and ok_build.json()["cosmos300"]["invariants_passed"] == 300

    # CLI verification
    proc = subprocess.run(
        [sys.executable, "-u", "-m", "omniverse.cli", "omega-atlas", "--build-everything", "--verify"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    assert proc.returncode == 0, f"STDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
    assert "BUILD_EVERYTHING_COMPLETE" in proc.stdout
