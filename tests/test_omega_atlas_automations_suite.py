"""Red-Green TDD suite: Sovereign Automation Suite (30 n8n Workflows, DAG/Cron/DLQ, API, MCP & CLI)."""

from __future__ import annotations

import json
import subprocess
import sys

import pytest
from fastapi.testclient import TestClient

from omniverse.api.app import create_app
from omniverse.mcp.server import OmniverseMCPServer
from omniverse.omega_atlas import (
    AtlasPermissionError,
    OperationsWorkforceEngine,
    Role,
    TenantContext,
)
from omniverse.omega_atlas.automation_suite import (
    AUTOMATION_BLUEPRINTS_30,
    SovereignAutomationEngine,
)


def test_30_automation_blueprints_and_n8n_validation():
    """Verify all 30 automations (15 Ops + 10 SaaS + 5 Sovereign) compile into valid injection-clean n8n JSON."""
    assert len(AUTOMATION_BLUEPRINTS_30) == 30
    assert len({b.automation_id for b in AUTOMATION_BLUEPRINTS_30}) == 30

    ops = OperationsWorkforceEngine()
    engine = SovereignAutomationEngine(ops_engine=ops)

    for bp in AUTOMATION_BLUEPRINTS_30:
        assert engine.validate_cron_expression(bp.cron_schedule) is True
        wf = engine.compile_n8n_workflow(bp.automation_id)
        checked = ops.validate_n8n_workflow(wf)
        assert checked["valid"] is True
        assert checked["injection_flagged"] is False
        assert checked["node_count"] >= 4
        assert wf["settings"]["executionOrder"] == "v1"


def test_automation_execution_rbac_retry_dlq_replay_and_governor_gate(tmp_path):
    """Verify RBAC, retry/DLQ recovery, Governor staging & full artifact materialization."""
    engine = SovereignAutomationEngine()
    ctx_viewer = TenantContext(tenant_id="default", actor_id="v1", role=Role.VIEWER)
    ctx_admin = TenantContext(tenant_id="default", actor_id="op1", role=Role.ADMIN)

    with pytest.raises(AtlasPermissionError):
        engine.run_automation(ctx=ctx_viewer, automation_id="AUTO-001")

    # Non-gated sandbox execution feeds measured vs projected hours separately
    ok_run = engine.run_automation(ctx=ctx_admin, automation_id="AUTO-001", measured_hours=1.5)
    assert ok_run["status"] == "COMPLETED"
    assert ok_run["execution_gate"]["status"] == "AUTONOMOUS_SANDBOX_COMPLETED"
    assert ok_run["metrics"]["measured_hours_saved"] == 1.5

    # Gated external-action automation MUST stage inside SecurityGovernor
    gated_run = engine.run_automation(ctx=ctx_admin, automation_id="AUTO-010", stage_external_dispatch=True)
    assert gated_run["execution_gate"]["status"] == "GATED_PENDING_APPROVAL"

    # Simulated failure captures cleanly into DLQ and can be replayed
    dlq_run = engine.run_automation(ctx=ctx_admin, automation_id="AUTO-002", simulate_terminal_failure=True)
    assert dlq_run["status"] == "DEAD_LETTERED"
    assert len(engine.list_dlq(ctx_admin.tenant_id)) == 1
    replayed = engine.replay_dlq(ctx=ctx_admin, dlq_id=dlq_run["dlq_id"])
    assert replayed["status"] == "REPLAY_SUCCEEDED"
    assert len(engine.list_dlq(ctx_admin.tenant_id)) == 0

    # Full build_everything_in_automations materializes 60 JSON files + compose + manifest + runbook
    build = engine.build_everything(ctx=ctx_admin, output_dir=tmp_path / "automations_out")
    assert build["status"] == "AUTOMATIONS_BUILD_EVERYTHING_COMPLETE"
    assert build["total_workflows_compiled"] == 60
    assert build["n8n_validated_count"] == 60
    assert len(build["manifest_sha256"]) == 64

    n8n_dir = tmp_path / "automations_out" / "n8n_workflows"
    json_files = list(n8n_dir.glob("*.json"))
    assert len(json_files) == 60
    sample = json.loads(json_files[0].read_text(encoding="utf-8"))
    assert "nodes" in sample and "connections" in sample
    assert (tmp_path / "automations_out" / "docker-compose.n8n.yml").exists()
    assert (tmp_path / "automations_out" / "AUTOMATION_SUITE_MANIFEST.json").exists()
    assert (tmp_path / "automations_out" / "AUTOMATION_RUNBOOK.md").exists()


def test_automations_api_mcp_ui_and_cli():
    """Verify FastAPI /api/v1/atlas/automations/*, MCP tool, /atlas button & CLI flags."""
    mcp = OmniverseMCPServer()
    assert "atlas_automations_build" in {t["name"] for t in mcp.list_tools()}
    mcp_out = mcp.call_tool("atlas_automations_build", {})
    assert mcp_out["status"] == "AUTOMATIONS_BUILD_EVERYTHING_COMPLETE"
    assert mcp_out["total_workflows_compiled"] == 60

    client = TestClient(create_app(), base_url="http://localhost")
    cat_res = client.get("/api/v1/atlas/automations")
    assert cat_res.status_code == 200 and cat_res.json()["total_automations"] == 60

    denied = client.post("/api/v1/atlas/automations/build-everything", json={"role": "VIEWER"})
    assert denied.status_code == 403

    ok_build = client.post("/api/v1/atlas/automations/build-everything", json={"role": "ADMIN"})
    assert ok_build.status_code == 200 and ok_build.json()["n8n_validated_count"] == 60

    run_res = client.post("/api/v1/atlas/automations/AUTO-001/run", json={"role": "ADMIN"})
    assert run_res.status_code == 200 and run_res.json()["status"] == "COMPLETED"

    assert "/api/v1/atlas/automations" in client.get("/atlas").text

    proc = subprocess.run(
        [sys.executable, "-u", "-m", "omniverse.cli", "omega-atlas", "--automations-build", "--verify"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    assert proc.returncode == 0, f"STDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
    assert "AUTOMATIONS_BUILD_EVERYTHING_COMPLETE" in proc.stdout
    assert "60 / 60" in proc.stdout
