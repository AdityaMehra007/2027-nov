"""Tests for deterministic Python harness audit and supply-chain IOC scanner."""

from __future__ import annotations

import json
from pathlib import Path

from omniverse.security.harness_audit import (
    audit_repository,
    scan_supply_chain_iocs,
)


def test_audit_repository_scores_clean_minimal_antigravity_repo(tmp_path: Path) -> None:
    (tmp_path / "AGENTS.md").write_text("# Agents\n", encoding="utf-8")
    (tmp_path / "SECURITY.md").write_text("# Security\n", encoding="utf-8")
    (tmp_path / ".gitignore").write_text(".env\n.env.*\n*.key\n", encoding="utf-8")
    (tmp_path / "tests").mkdir()
    (tmp_path / "tests" / "test_sample.py").write_text("def test_ok(): pass\n", encoding="utf-8")
    (tmp_path / ".agents" / "rules").mkdir(parents=True)
    (tmp_path / ".agents" / "skills" / "demo").mkdir(parents=True)
    (tmp_path / ".agents" / "skills" / "demo" / "SKILL.md").write_text("---\nname: demo\n---\n", encoding="utf-8")
    (tmp_path / ".github" / "ISSUE_TEMPLATE").mkdir(parents=True)
    (tmp_path / ".github" / "PULL_REQUEST_TEMPLATE.md").write_text("Checklist\n", encoding="utf-8")
    (tmp_path / ".github" / "dependabot.yml").write_text("version: 2\n", encoding="utf-8")
    (tmp_path / ".github" / "CODEOWNERS").write_text("* @owner\n", encoding="utf-8")
    (tmp_path / "deploy" / "ci_workflows").mkdir(parents=True)
    (tmp_path / "deploy" / "ci_workflows" / "ci.yml").write_text("name: CI\n", encoding="utf-8")

    report = audit_repository(tmp_path)
    assert report.overall_score > 0
    assert report.overall_score <= report.max_score
    by_id = {c.check_id: c for c in report.checks}
    assert by_id["agent-instructions"].passed is True
    assert by_id["agent-customizations"].passed is True
    assert by_id["security-policy"].passed is True
    assert by_id["secret-hygiene"].passed is True
    assert by_id["github-codeowners"].passed is True
    assert by_id["ci-workflow-present"].passed is True


def test_audit_repository_flags_missing_controls_on_empty_dir(tmp_path: Path) -> None:
    report = audit_repository(tmp_path)
    assert report.overall_score == 0
    assert len(report.failing_checks) == len(report.checks)


def test_scan_supply_chain_iocs_detects_compromised_npm_versions(tmp_path: Path) -> None:
    pkg_json = {
        "name": "sample-app",
        "dependencies": {
            "@mistralai/mistralai": "2.2.3",
            "safe-pkg": "1.0.0",
        },
    }
    (tmp_path / "package.json").write_text(json.dumps(pkg_json), encoding="utf-8")

    lock_json = {
        "name": "sample-app",
        "lockfileVersion": 3,
        "packages": {
            "node_modules/@cap-js/sqlite": {"version": "2.2.2"},
            "node_modules/safe-pkg": {"version": "1.0.0"},
        },
    }
    (tmp_path / "package-lock.json").write_text(json.dumps(lock_json), encoding="utf-8")

    result = scan_supply_chain_iocs(tmp_path)
    assert result.passed is False
    assert result.inspected_files == 2
    found_pkgs = {(f.package, f.version) for f in result.findings}
    assert ("@mistralai/mistralai", "2.2.3") in found_pkgs
    assert ("@cap-js/sqlite", "2.2.2") in found_pkgs
    assert all(f.package != "safe-pkg" for f in result.findings)


def test_scan_supply_chain_iocs_passes_clean_project(tmp_path: Path) -> None:
    (tmp_path / "package.json").write_text(
        json.dumps({"name": "clean-app", "dependencies": {"zod": "^3.23.0"}}),
        encoding="utf-8",
    )
    result = scan_supply_chain_iocs(tmp_path)
    assert result.passed is True
    assert result.inspected_files == 1
    assert result.findings == ()


def test_scan_supply_chain_iocs_handles_semver_prefixes_and_malformed_json(tmp_path: Path) -> None:
    (tmp_path / "package.json").write_text(
        json.dumps({"dependencies": {"@cap-js/postgres": "^2.2.2"}}),
        encoding="utf-8",
    )
    sub = tmp_path / "broken"
    sub.mkdir()
    (sub / "package.json").write_text("{not-json", encoding="utf-8")

    result = scan_supply_chain_iocs(tmp_path)
    assert result.passed is False
    assert any(f.package == "@cap-js/postgres" and f.version == "2.2.2" for f in result.findings)
    assert any("invalid JSON" in w for w in result.warnings)
