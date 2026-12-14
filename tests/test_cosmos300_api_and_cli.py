"""API, UI, CLI, and V100,000.0 Master Prompt integration tests for Cosmos-300."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from fastapi.testclient import TestClient

from omniverse.api.app import create_app


def test_cosmos300_api_endpoints_and_ui_console():
    """Verify Cosmos-300 FastAPI endpoints, gating enforcement, batch execution, and HTML console."""
    client = TestClient(create_app(), base_url="http://localhost")

    # Catalog & filters
    res_cat = client.get("/api/v1/cosmos300/catalog")
    assert res_cat.status_code == 200
    data_cat = res_cat.json()
    assert data_cat["total"] == 300
    assert data_cat["levels"] == 6
    assert data_cat["domains"] == 30

    res_filtered = client.get("/api/v1/cosmos300/catalog?level=LEVEL_5_FRONTIER&domain=D25")
    assert res_filtered.status_code == 200
    assert len(res_filtered.json()["projects"]) == 10

    # Single project execution & 404 on unknown
    res_q = client.post("/api/v1/cosmos300/execute/241", json={"params": {"qubits": 2}})
    assert res_q.status_code == 200
    assert res_q.json()["project_id"] == 241
    assert res_q.json()["invariant_held"] is True

    res_404 = client.post("/api/v1/cosmos300/execute/999", json={})
    assert res_404.status_code == 404

    # High-value Gated Operation enforcement
    res_gated = client.post("/api/v1/cosmos300/execute/58", json={"params": {"amount_usd": 30000.0}})
    assert res_gated.status_code == 200
    assert res_gated.json()["status"] == "GATED_PENDING_APPROVAL"
    assert res_gated.json()["approval_request_id"]

    # Batch 300 execution & audit verification
    res_all = client.post("/api/v1/cosmos300/execute-all", json={"primary": 8, "secondary": 2})
    assert res_all.status_code == 200
    assert res_all.json()["total_projects"] == 300
    assert res_all.json()["chain_intact"] is True

    res_audit = client.get("/api/v1/cosmos300/audit-verify")
    assert res_audit.status_code == 200
    assert res_audit.json()["chain_intact"] is True
    assert res_audit.json()["total_entries"] >= 300

    # Dark-mode UI Console
    res_ui = client.get("/cosmos300")
    assert res_ui.status_code == 200
    assert "V100,000.0" in res_ui.text
    assert "300" in res_ui.text


def test_cosmos300_cli_and_master_prompt_pack(tmp_path: Path):
    """Verify CLI `cosmos-300` subcommand, `do-everything`, and V100,000.0 prompt artifacts."""
    proc = subprocess.run(
        [
            sys.executable,
            "-u",
            "-m",
            "omniverse.cli",
            "cosmos-300",
            "--materialize",
            "--output-dir",
            str(tmp_path),
            "--execute-all",
            "--verify",
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    assert proc.returncode == 0, f"STDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
    assert "300 / 300" in proc.stdout
    assert "Chain Intact" in proc.stdout

    # Verify V100,000.0 Master Prompt artifacts exist cleanly
    prompt_md = Path("prompts/OMNIVERSE_V100000_APEX_COSMOS_MASTER_PROMPT.md")
    prompt_xml = Path("prompts/OMNIVERSE_V100000_APEX_COSMOS_MASTER_PROMPT.xml")
    prompt_root = Path("THE_SUPREME_OMNIVERSE_V100000_APEX_COSMOS_MASTER_PROMPT.md")
    for p in (prompt_md, prompt_xml, prompt_root):
        assert p.exists(), f"Missing Master Prompt artifact: {p}"
        text = p.read_text(encoding="utf-8")
        assert len(text) > 5000
        assert "300" in text
        assert "Air-Gapped Security Governor" in text
