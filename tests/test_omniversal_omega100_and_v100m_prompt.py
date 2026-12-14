"""Red-Green TDD suite for Omega-100 Projects, V100M Codex Prompt, API & CLI."""

from __future__ import annotations

import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from fastapi.testclient import TestClient

from omniverse.api.app import create_app
from omniverse.omniversal import (
    ACADEMY_100_UNIVERSITIES,
    GLOBAL_PROBLEMS_100,
    OMEGA_100_CATALOG,
    Omega100Engine,
    compile_omega_codex_prompt,
    export_omega_codex_pack,
    materialize_omega_100,
)


def test_omega_100_catalog_executes_and_materializes_cleanly(tmp_path: Path):
    """Verify all 100 Omega projects execute with unbroken SHA-256 chain & zero stubs."""
    assert len(OMEGA_100_CATALOG) == 100
    ids = [p.project_id for p in OMEGA_100_CATALOG]
    assert ids == [f"OMG-{i:03d}" for i in range(1, 101)]

    engine = Omega100Engine()
    summary = engine.execute_all(alpha=14, beta=6)
    assert summary["total_projects"] == 100
    assert summary["invariants_passed"] == 100
    assert summary["chain_intact"] is True
    assert len(summary["terminal_sha256"]) == 64

    mat = materialize_omega_100(output_dir=tmp_path / "omega_100_projects")
    assert mat["total_projects"] == 100
    assert mat["total_files"] == 300
    assert mat["empty_files"] == 0
    assert mat["placeholder_violations"] == 0


def test_v100m_omega_codex_compiler_markdown_and_xml(tmp_path: Path):
    """Verify V100,000,000.0 Codex unites Academy-100, Problems-100, Omega-100, Cosmos-300 & Top-1000."""
    md = compile_omega_codex_prompt(fmt="markdown", founder_company="Aditya Sovereign Omega Corp")
    text = md["content"]
    assert md["version"] == "V100,000,000.0-OMNI-SINGULARITY-OMEGA"
    assert md["byte_count"] > 700_000
    assert md["universities_count"] == 100
    assert md["problems_count"] == 100
    assert md["omega_count"] == 100
    assert md["cosmos_count"] == 300
    assert md["top1000_count"] == 1000

    for marker in (
        "V100,000,000.0",
        "Massachusetts Institute of Technology (MIT)",
        "IISc Bengaluru",
        "P001",
        "P100",
        "OMG-001",
        "OMG-100",
        "SOFR",
        "Modified Duration",
        "Constant-Product AMM",
        "Air-Gapped Security Governor",
        "Core Alpha (Autonomous Commerce)",
        "Core Beta (Aether Resilience Fabric)",
        "SIMULATED_REFERENCE_INDEX_USD",
    ):
        assert marker in text, f"Missing marker: {marker}"

    for u in ACADEMY_100_UNIVERSITIES[:10]:
        assert u.name in text
    for p in GLOBAL_PROBLEMS_100[:10]:
        assert p.problem_id in text

    xml_res = compile_omega_codex_prompt(fmt="xml", founder_company="Aditya Sovereign Omega Corp")
    root = ET.fromstring(xml_res["content"])
    assert root.tag == "omniverse_v100m_omega_codex"
    assert len(root.findall(".//university")) == 100
    assert len(root.findall(".//problem_solution")) == 100
    assert len(root.findall(".//omega_project")) == 100
    assert len(root.findall(".//cosmos_project")) == 300
    assert len(root.findall(".//top_company")) == 1000

    pack = export_omega_codex_pack(
        prompts_dir=tmp_path / "prompts",
        root_dir=tmp_path,
        founder_company="Aditya Sovereign Omega Corp",
    )
    assert pack["markdown_bytes"] > 700_000
    assert pack["xml_bytes"] > 700_000
    for fpath in pack["files"]:
        assert Path(fpath).stat().st_size > 700_000


def test_omega_fastapi_routes_ui_and_cli_omega_codex(tmp_path: Path):
    """Verify /api/v1/omega/* endpoints, /omega UI HTML, and `omega-codex` CLI."""
    client = TestClient(create_app(), base_url="http://localhost")
    assert client.get("/omega").status_code == 200
    assert "V100,000,000.0" in client.get("/omega").text

    unis = client.get("/api/v1/omega/universities?limit=15").json()
    assert unis["total_indexed"] == 100 and len(unis["universities"]) == 15

    probs = client.get("/api/v1/omega/problems?limit=15").json()
    assert probs["total_indexed"] == 100 and len(probs["problems"]) == 15

    macro = client.post("/api/v1/omega/markets/macro", json={"rebalance_trade_usd": 250000.0}).json()
    assert macro["execution_gate"]["status"] == "GATED_PENDING_APPROVAL"

    exec_all = client.post("/api/v1/omega/projects/execute-all", json={"alpha": 14, "beta": 6}).json()
    assert exec_all["invariants_passed"] == 100 and exec_all["chain_intact"] is True

    prompt_meta = client.get("/api/v1/omega/prompt/omega?fmt=markdown&include_body=false").json()
    assert prompt_meta["version"] == "V100,000,000.0-OMNI-SINGULARITY-OMEGA"
    assert prompt_meta["omega_count"] == 100

    proc = subprocess.run(
        [
            sys.executable,
            "-u",
            "-m",
            "omniverse.cli",
            "omega-codex",
            "--company",
            "Aditya Sovereign Omega Corp",
            "--materialize",
            "--output-dir",
            str(tmp_path / "omega_dist"),
            "--export-prompt",
            "--prompts-dir",
            str(tmp_path / "prompts"),
            "--root-dir",
            str(tmp_path),
            "--verify",
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    assert proc.returncode == 0, f"STDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
    assert "V100,000,000.0" in proc.stdout
    assert "100 / 100" in proc.stdout
