"""Red-Green TDD suite: V1,000,000,000.0 Apex Master Prompt & Full 60-Workflow Automation Suite."""

from __future__ import annotations

import subprocess
import sys
import xml.etree.ElementTree as ET

from fastapi.testclient import TestClient

from omniverse.api.app import create_app
from omniverse.mcp.server import OmniverseMCPServer
from omniverse.omega_atlas import OperationsWorkforceEngine, Role, TenantContext
from omniverse.omega_atlas.apex_billion_prompt import (
    APEX_BILLION_VERSION_TAG,
    compile_apex_billion_prompt,
    export_apex_billion_pack,
)
from omniverse.omega_atlas.automation_suite import (
    AUTOMATION_BLUEPRINTS_30,
    AUTOMATION_BLUEPRINTS_60,
    SovereignAutomationEngine,
)


def test_60_workflows_cover_ops_saas_fde_venture_quant_career_and_ci(tmp_path):
    """Verify full 60-workflow catalog compiles into valid injection-free n8n JSON & CI YAML."""
    assert len(AUTOMATION_BLUEPRINTS_30) == 30
    assert len(AUTOMATION_BLUEPRINTS_60) == 60
    assert len({b.automation_id for b in AUTOMATION_BLUEPRINTS_60}) == 60
    assert len({b.slug for b in AUTOMATION_BLUEPRINTS_60}) == 60

    categories = {b.category for b in AUTOMATION_BLUEPRINTS_60}
    assert "FDE_DELIVERY_STAGE" in categories
    assert "VENTURE_STUDIO_VERTICAL" in categories
    assert "ENGINEERING_CI" in categories

    ops = OperationsWorkforceEngine()
    engine = SovereignAutomationEngine(ops_engine=ops)
    for bp in AUTOMATION_BLUEPRINTS_60:
        assert engine.validate_cron_expression(bp.cron_schedule) is True
        wf = engine.compile_n8n_workflow(bp.automation_id)
        chk = ops.validate_n8n_workflow(wf)
        assert chk["valid"] is True and chk["injection_flagged"] is False

    ctx = TenantContext(tenant_id="default", actor_id="apex_ops", role=Role.ADMIN)
    build = engine.build_everything(ctx=ctx, output_dir=tmp_path / "auto60")
    assert build["total_workflows_compiled"] == 60
    assert build["n8n_validated_count"] == 60
    assert len(list((tmp_path / "auto60" / "n8n_workflows").glob("*.json"))) == 60
    assert (tmp_path / "auto60" / "ci-omega-atlas.yml").exists()


def test_compile_and_export_v1_billion_apex_master_prompt(tmp_path):
    """Verify V1,000,000,000.0 Apex Prompt is >= 900 KB MD, valid >= 1 MB XML, and unifies all systems."""
    md = compile_apex_billion_prompt(fmt="markdown", founder_company="Aditya Sovereign Apex Empire")
    assert md["version"] == APEX_BILLION_VERSION_TAG
    assert md["workflows_count"] == 60
    assert md["byte_count"] >= 900_000
    for needle in (
        "AUTO-001",
        "AUTO-060",
        "LIFE-001",
        "LIFE-300",
        "Koramangala",
        "Indian Institute of Science (IISc Bengaluru)",
        "Chief Risk Officer Agent",
        "Air-Gapped Security Governor",
    ):
        assert needle in md["content"]

    xml_res = compile_apex_billion_prompt(fmt="xml", founder_company="Aditya Sovereign Apex Empire")
    root = ET.fromstring(xml_res["content"])
    assert root.tag == "omniverse_v1b_atlas_apex"
    assert xml_res["byte_count"] >= 1_000_000

    pack = export_apex_billion_pack(
        prompts_dir=tmp_path / "prompts",
        root_dir=tmp_path,
        founder_company="Aditya Sovereign Apex Empire",
    )
    assert pack["markdown_bytes"] >= 900_000
    assert pack["xml_bytes"] >= 1_000_000
    assert (tmp_path / "prompts" / "OMNIVERSE_V1000000000_APEX_MASTER_PROMPT.md").exists()
    assert (tmp_path / "prompts" / "OMNIVERSE_V1000000000_APEX_MASTER_PROMPT.xml").exists()
    assert (tmp_path / "THE_SUPREME_V1000000000_APEX_MASTER_PROMPT.md").exists()


def test_v1_billion_apex_api_mcp_ui_and_cli():
    """Verify FastAPI /api/v1/atlas/apex/*, MCP tool, /atlas console & CLI flags."""
    mcp = OmniverseMCPServer()
    assert "atlas_apex_billion_prompt" in {t["name"] for t in mcp.list_tools()}
    mcp_res = mcp.call_tool("atlas_apex_billion_prompt", {})
    assert mcp_res["version"] == APEX_BILLION_VERSION_TAG
    assert mcp_res["byte_count"] >= 900_000

    client = TestClient(create_app(), base_url="http://localhost")
    p_res = client.get("/api/v1/atlas/apex/prompt?fmt=markdown&include_body=false")
    assert p_res.status_code == 200 and p_res.json()["byte_count"] >= 900_000

    denied = client.post("/api/v1/atlas/apex/make-everything", json={"role": "VIEWER"})
    assert denied.status_code == 403

    ok_res = client.post("/api/v1/atlas/apex/make-everything", json={"role": "ADMIN"})
    assert ok_res.status_code == 200 and ok_res.json()["workflows_count"] == 60

    assert "/api/v1/atlas/apex/" in client.get("/atlas").text

    proc = subprocess.run(
        [sys.executable, "-u", "-m", "omniverse.cli", "omega-atlas", "--apex-billion", "--verify"],
        check=False,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    assert proc.returncode == 0, f"STDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
    assert APEX_BILLION_VERSION_TAG in proc.stdout
    assert "60 / 60" in proc.stdout
