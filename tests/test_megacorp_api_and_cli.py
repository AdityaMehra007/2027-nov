"""API, UI Console, CLI, and V1,000,000.0 Ultimate Master Prompt tests for Megacorp-OS."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from fastapi.testclient import TestClient

from omniverse.api.app import create_app


def test_megacorp_api_endpoints_and_console():
    """Verify Top-1000, Compliance, Wealth, Shark Tank, Synthesis APIs, and /megacorp UI."""
    client = TestClient(create_app(), base_url="http://localhost")

    r_top = client.get("/api/v1/megacorp/top1000?sector=AI_COMPUTE&limit=15")
    assert r_top.status_code == 200
    assert r_top.json()["total_indexed"] == 1000
    assert len(r_top.json()["companies"]) == 15

    r_comp = client.post(
        "/api/v1/megacorp/compliance/check",
        json={"jurisdictions": ["US", "INDIA", "EU"], "deploys_autonomous_ai": True, "cross_border_transfer_usd": 15000.0},
    )
    assert r_comp.status_code == 200
    assert r_comp.json()["requires_security_governor_signoff"] is True

    r_wealth = client.post(
        "/api/v1/megacorp/money-engine/simulate",
        json={"archetype_code": "AI_SAAS_COMPOUNDER", "monthly_customers": 100, "arpu_usd": 299.0},
    )
    assert r_wealth.status_code == 200
    assert "ltv_cac_ratio" in r_wealth.json()

    r_shark = client.post(
        "/api/v1/megacorp/shark-tank/pitch",
        json={"company_name": "Aditya Apex Corp", "ask_usd": 250000.0, "offered_equity_pct": 5.0, "trailing_12m_revenue_usd": 900000.0},
    )
    assert r_shark.status_code == 200
    assert r_shark.json()["status"] == "GATED_PENDING_APPROVAL"
    assert len(r_shark.json()["investor_verdicts"]) >= 8

    r_syn = client.post(
        "/api/v1/megacorp/company/synthesize",
        json={"founder_company_name": "Aditya Sovereign Corp", "primary_sector": "FINTECH_PAYMENTS"},
    )
    assert r_syn.status_code == 200
    assert r_syn.json()["top1000_indexed"] == 1000
    assert r_syn.json()["chain_intact"] is True

    r_ui = client.get("/megacorp")
    assert r_ui.status_code == 200
    assert "V1,000,000.0" in r_ui.text
    assert "1,000" in r_ui.text


def test_megacorp_cli_and_v1000000_master_prompts(tmp_path: Path):
    """Verify CLI `megacorp` runner, charter export, and V1,000,000.0 Ultimate Master Prompts."""
    proc = subprocess.run(
        [
            sys.executable,
            "-u",
            "-m",
            "omniverse.cli",
            "megacorp",
            "--company",
            "Aditya Sovereign Megacorp",
            "--export-charter",
            "--output-dir",
            str(tmp_path),
            "--run-all",
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    assert proc.returncode == 0, f"STDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
    assert "1000 / 1000" in proc.stdout
    assert "Chain Intact" in proc.stdout
    assert (tmp_path / "VISION_MISSION_CHARTER.md").exists()

    for p in (
        Path("prompts/OMNIVERSE_V1000000_MEGACORP_ULTIMATE_PROMPT.md"),
        Path("prompts/OMNIVERSE_V1000000_MEGACORP_ULTIMATE_PROMPT.xml"),
        Path("THE_SUPREME_V1000000_MEGACORP_COSMOS_ULTIMATE_PROMPT.md"),
    ):
        assert p.exists(), f"Missing prompt artifact: {p}"
        txt = p.read_text(encoding="utf-8")
        assert len(txt) > 6000
        assert "1000" in txt or "1,000" in txt
        assert "Shark Tank" in txt
        assert "Air-Gapped Security Governor" in txt
