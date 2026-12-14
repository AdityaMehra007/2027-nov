"""Red-Green TDD suite for OMNIVERSE V10,000,000.0 Infinity Codex Prompt Compiler."""

from __future__ import annotations

import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from fastapi.testclient import TestClient

from omniverse.api.app import create_app
from omniverse.cosmos300 import COSMOS_300_CATALOG
from omniverse.megacorp.prompt_compiler import (
    compile_infinity_prompt,
    export_infinity_prompt_pack,
)


def test_compile_infinity_prompt_markdown_covers_every_system_and_exceeds_prior_sizes():
    """Verify V10M Markdown prompt compiles all 300 Cosmos + 1,000 Companies + formulas."""
    res = compile_infinity_prompt(
        fmt="markdown",
        founder_company="Aditya Sovereign Megacorp",
    )
    text = res["content"]
    assert res["version"] == "V10,000,000.0-INFINITY-CODEX"
    assert res["byte_count"] > 200_000, f"Expected >200KB codex, got {res['byte_count']}"
    assert len(res["sha256"]) == 64
    assert res["cosmos_count"] == 300
    assert res["top1000_count"] == 1000

    # Verify canonical terms & sections
    for marker in (
        "V10,000,000.0",
        "Core Alpha (Autonomous Commerce)",
        "Core Beta (Aether Resilience Fabric)",
        "Air-Gapped Security Governor",
        "PendingActionsQueue",
        "Reconciled Collected Revenue",
        "Pipeline Value",
        "Shark Tank",
        "NVIDIA",
        "Berkshire Hathaway",
        "Reliance Industries",
        "#001",
        "#300",
        "#1000",
        "apex-singularity-transcender",
        "Aditya Sovereign Megacorp",
    ):
        assert marker in text, f"Missing marker: {marker}"

    # Verify all 300 Cosmos slugs appear verbatim
    for spec in COSMOS_300_CATALOG:
        assert spec.slug in text, f"Missing Cosmos project slug {spec.slug}"


def test_compile_infinity_prompt_xml_is_valid_well_formed_xml():
    """Verify V10M XML prompt parses cleanly via ElementTree without escaping flaws."""
    res = compile_infinity_prompt(fmt="xml", founder_company="Aditya Sovereign Megacorp")
    assert res["byte_count"] > 200_000
    root = ET.fromstring(res["content"])
    assert root.tag == "omniverse_infinity_codex_prompt"
    assert root.attrib.get("version") == "10000000.0-INFINITY-CODEX"
    assert len(root.findall(".//cosmos_project")) == 300
    assert len(root.findall(".//top_company")) == 1000


def test_export_infinity_prompt_pack_writes_all_files(tmp_path: Path):
    """Exported prompt pack generates root & prompts/*.{md,xml} strictly non-empty."""
    prompts_dir = tmp_path / "prompts"
    summary = export_infinity_prompt_pack(
        prompts_dir=prompts_dir,
        root_dir=tmp_path,
        founder_company="Aditya Sovereign Megacorp",
    )
    assert summary["markdown_bytes"] > 200_000
    assert summary["xml_bytes"] > 200_000
    for fpath in summary["files"]:
        p = Path(fpath)
        assert p.exists() and p.stat().st_size > 200_000


def test_api_supreme_prompt_and_cli_do_everything_step_11(tmp_path: Path):
    """Verify REST endpoint, CLI `supreme-prompt`, and `do-everything` integration."""
    client = TestClient(create_app(), base_url="http://localhost")
    resp = client.get("/api/v1/megacorp/prompt/supreme?fmt=markdown&include_body=false")
    assert resp.status_code == 200
    payload = resp.json()
    assert payload["version"] == "V10,000,000.0-INFINITY-CODEX"
    assert payload["cosmos_count"] == 300
    assert payload["top1000_count"] == 1000
    assert payload["byte_count"] > 200_000

    proc = subprocess.run(
        [
            sys.executable,
            "-u",
            "-m",
            "omniverse.cli",
            "supreme-prompt",
            "--company",
            "Aditya Sovereign Megacorp",
            "--export",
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
    assert "V10,000,000.0" in proc.stdout
    assert "300" in proc.stdout and "1000" in proc.stdout
