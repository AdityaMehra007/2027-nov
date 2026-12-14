"""Red-Green TDD Suite: Unified Master BuildEverythingOrchestrator & CLI `build-everything`."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from fastapi.testclient import TestClient

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_build_everything_orchestrator_heremetic_core_stages(tmp_path):
    """Verify BuildEverythingOrchestrator runs all core builders hermetically and seals a SHA-256 manifest."""
    from omniverse.build_everything import BuildEverythingOrchestrator

    orchestrator = BuildEverythingOrchestrator(repo_root=REPO_ROOT)
    stages = orchestrator.list_stages(include_heavy=False, include_toolchains=False)
    assert len(stages) >= 10

    result = orchestrator.build_everything(
        output_dir=tmp_path / "build_master",
        report_path=tmp_path / "BUILD_EVERYTHING_REPORT.md",
        suite_root=tmp_path / "suites",
        include_prompts=False,
        include_heavy=False,
        include_toolchains=False,
    )

    assert result["status"] == "BUILD_EVERYTHING_MASTER_COMPLETE"
    assert result["stages_failed"] == 0
    assert result["stages_succeeded"] == result["stages_total"]
    assert result["accounting"]["settled_vs_pipeline_enforced"] is True
    assert Path(result["manifest_path"]).is_file()
    assert Path(result["report_path"]).is_file()
    assert Path(result["dashboard_html_path"]).is_file()

    manifest = json.loads(Path(result["manifest_path"]).read_text(encoding="utf-8"))
    assert manifest["manifest_sha256"] == result["manifest_sha256"]
    assert len(manifest["manifest_sha256"]) == 64

    report_md = Path(result["report_path"]).read_text(encoding="utf-8")
    assert "BUILD_EVERYTHING_MASTER_COMPLETE" in report_md


def test_build_everything_toolchain_inventory():
    """Verify native Rust libs, Python wheels, and Vite UI production bundles are tracked accurately."""
    from omniverse.build_everything import BuildEverythingOrchestrator

    inv = BuildEverythingOrchestrator(repo_root=REPO_ROOT).inspect_toolchain_artifacts()
    assert inv["rust_libs"]["target/release/libaether_core.rlib"]["exists"] is True
    assert inv["rust_libs"]["target/release/libplanetary_node.rlib"]["exists"] is True
    assert inv["python_wheels"]["dist/omniverse-0.1.0-py3-none-any.whl"]["exists"] is True
    assert inv["python_wheels"]["packages/apex-core/dist/apex_core-1.0.0-py3-none-any.whl"]["exists"] is True
    assert inv["python_wheels"]["packages/omega-mcp/dist/omega_mcp-1.0.0-py3-none-any.whl"]["exists"] is True
    assert inv["vite_ui_bundles"]["omni-titan-master-monorepo/dist/index.html"]["exists"] is True
    assert inv["vite_ui_bundles"]["omni-titan-master-monorepo/ui/dist/index.html"]["exists"] is True


def test_makefile_and_api_build_all_and_cli(tmp_path):
    """Verify Makefile target, POST /api/v1/nexus/build-all, and CLI `build-everything --verify`."""
    from omniverse.api.app import create_app

    makefile_text = (REPO_ROOT / "Makefile").read_text(encoding="utf-8")
    assert "build-everything:" in makefile_text

    client = TestClient(create_app())
    resp = client.post(
        "/api/v1/nexus/build-all",
        json={
            "output_dir": str(tmp_path / "api_build"),
            "report_path": str(tmp_path / "API_BUILD_REPORT.md"),
            "suite_root": str(tmp_path / "api_suites"),
            "include_prompts": False,
            "include_heavy": False,
            "include_toolchains": False,
        },
    )
    assert resp.status_code == 200
    body = resp.json()
    assert body["status"] == "BUILD_EVERYTHING_MASTER_COMPLETE"
    assert body["stages_failed"] == 0

    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "omniverse.cli",
            "build-everything",
            "--output-dir",
            str(tmp_path / "cli_build"),
            "--report-path",
            str(tmp_path / "CLI_BUILD_REPORT.md"),
            "--suite-root",
            str(tmp_path / "cli_suites"),
            "--skip-prompts",
            "--verify",
            "--json",
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
        timeout=300,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr + proc.stdout
    parsed = json.loads(proc.stdout)
    assert parsed["status"] == "BUILD_EVERYTHING_MASTER_COMPLETE"
    assert parsed["stages_failed"] == 0
