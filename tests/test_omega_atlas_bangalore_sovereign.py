"""Red-Green TDD suite: Sovereign Bengaluru V200,000,000.0 Master Prompt & Execution Engine."""

from __future__ import annotations

import subprocess
import sys
import xml.etree.ElementTree as ET

import pytest
from fastapi.testclient import TestClient

from omniverse.api.app import create_app
from omniverse.mcp.server import OmniverseMCPServer
from omniverse.omega_atlas import AtlasPermissionError, Role, TenantContext
from omniverse.omega_atlas.bangalore_sovereign import (
    BENGALURU_VERSION_TAG,
    BangaloreSovereignEngine,
    compile_bangalore_sovereign_prompt,
    export_bangalore_sovereign_pack,
)


def test_compile_biggest_bengaluru_master_prompt_markdown_and_xml(tmp_path):
    """Verify V200M Bengaluru Master Prompt exceeds 800 KB, parses as XML & covers all engines."""
    md = compile_bangalore_sovereign_prompt(fmt="markdown", founder_company="Bengaluru Sovereign Megacorp")
    assert md["version"] == BENGALURU_VERSION_TAG
    assert md["byte_count"] >= 800_000
    assert md["bangalore_clusters_count"] == 8
    assert md["gcc_accounts_count"] >= 10
    assert md["life_ways_count"] == 300
    assert md["cosmos_count"] == 300
    assert md["top1000_count"] == 1000
    for needle in (
        "Koramangala",
        "Indiranagar",
        "HSR Layout",
        "Whitefield",
        "Bellandur",
        "Indian Institute of Science (IISc Bengaluru)",
        "Goldman Sachs Services",
        "pacs.008",
        "CERT-In",
        "Air-Gapped Security Governor",
    ):
        assert needle in md["content"]

    xml_res = compile_bangalore_sovereign_prompt(fmt="xml", founder_company="Bengaluru Sovereign Megacorp")
    root = ET.fromstring(xml_res["content"])
    assert root.tag == "omniverse_v200m_bengaluru_sovereign"
    assert xml_res["byte_count"] >= 800_000

    pack = export_bangalore_sovereign_pack(
        prompts_dir=tmp_path / "prompts",
        root_dir=tmp_path,
        founder_company="Bengaluru Sovereign Megacorp",
    )
    assert pack["markdown_bytes"] >= 800_000
    assert pack["xml_bytes"] >= 800_000
    assert (tmp_path / "prompts" / "BENGALURU_V200000000_SOVEREIGN_MASTER_PROMPT.md").exists()
    assert (tmp_path / "prompts" / "BENGALURU_V200000000_SOVEREIGN_MASTER_PROMPT.xml").exists()
    assert (tmp_path / "THE_SUPREME_BENGALURU_V200000000_MASTER_PROMPT.md").exists()


def test_execute_bengaluru_do_everything_and_security_gate(tmp_path):
    """Verify end-to-end execution across all Bengaluru banking, UPI, ISO, CIT, GCC, COL & Atlas engines."""
    engine = BangaloreSovereignEngine()
    ctx_admin = TenantContext(tenant_id="default", actor_id="blr_founder", role=Role.ADMIN)
    ctx_viewer = TenantContext(tenant_id="default", actor_id="viewer", role=Role.VIEWER)

    with pytest.raises(AtlasPermissionError):
        engine.execute_all(ctx=ctx_viewer)

    res = engine.execute_all(ctx=ctx_admin, materialize_dir=tmp_path / "blr_exec", propose_gcc_capex_gate=True)
    assert res["status"] == "BENGALURU_DO_EVERYTHING_COMPLETE"
    assert res["version"] == BENGALURU_VERSION_TAG
    assert res["bank_offices_count"] >= 10
    assert res["gcc_accounts_count"] >= 10
    assert res["npci_upi"]["success_count"] >= 1
    assert res["iso20022_pacs008_valid"] is True
    assert res["rbi_compliance_score"] == 100.0
    assert res["regulatory_lcr_pct"] >= 100.0
    assert res["aether_bengaluru_risk"]["vulnerability_index"] >= 0.0
    assert res["execution_gate"]["status"] == "GATED_PENDING_APPROVAL"
    assert (tmp_path / "blr_exec" / "BENGALURU_SOVEREIGN_EXECUTION_REPORT.json").exists()


def test_bengaluru_sovereign_api_mcp_ui_and_cli():
    """Verify FastAPI /api/v1/atlas/bangalore/* routes, MCP tool, /atlas UI & CLI flags."""
    mcp = OmniverseMCPServer()
    assert "atlas_bangalore_sovereign" in {t["name"] for t in mcp.list_tools()}
    mcp_res = mcp.call_tool("atlas_bangalore_sovereign", {"include_prompt_meta": True})
    assert mcp_res["status"] == "BENGALURU_DO_EVERYTHING_COMPLETE"
    assert mcp_res["prompt_bytes"] >= 800_000

    client = TestClient(create_app(), base_url="http://localhost")
    p_meta = client.get("/api/v1/atlas/bangalore/prompt?fmt=markdown&include_body=false")
    assert p_meta.status_code == 200 and p_meta.json()["byte_count"] >= 800_000

    denied = client.post("/api/v1/atlas/bangalore/do-everything", json={"role": "VIEWER"})
    assert denied.status_code == 403

    exec_ok = client.post("/api/v1/atlas/bangalore/do-everything", json={"role": "ADMIN"})
    assert exec_ok.status_code == 200 and exec_ok.json()["status"] == "BENGALURU_DO_EVERYTHING_COMPLETE"

    assert "/api/v1/atlas/bangalore/" in client.get("/atlas").text

    proc = subprocess.run(
        [sys.executable, "-u", "-m", "omniverse.cli", "omega-atlas", "--bangalore-master", "--verify"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    assert proc.returncode == 0, f"STDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
    assert "BENGALURU_DO_EVERYTHING_COMPLETE" in proc.stdout
    assert BENGALURU_VERSION_TAG in proc.stdout
