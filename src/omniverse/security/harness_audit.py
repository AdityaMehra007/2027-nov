"""Deterministic Python harness audit and supply-chain IOC scanner.

Pure-stdlib port inspired by `affaan-m/ECC`:
- `scripts/harness-audit.js` (recognizes both `.agents/` and `.claude/` harnesses
  plus decoupled CI workflow blueprints under `deploy/ci_workflows/` / `deploy/ci-workflow.yml`)
- `scripts/ci/scan-supply-chain-iocs.js` (checks `package.json` & `package-lock.json`
  against the verified IOC table stored in `ecc_iocs.json`)

CLI usage:
    python -m omniverse.security.harness_audit --root . --ioc-scan --format text
"""

from __future__ import annotations

import argparse
import contextlib
import json
import os
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

_IOC_DB_PATH = Path(__file__).with_name("ecc_iocs.json")
_SKIP_DIRS = frozenset({".git", "node_modules", ".venv", "venv", "target", "__pycache__", "dist", "build"})
_SECRET_IGNORE_TOKENS = (".env", "*.key", "*.pem")


@dataclass(frozen=True)
class AuditCheck:
    """One deterministic harness audit check."""

    check_id: str
    category: str
    points: int
    path: str
    description: str
    passed: bool


@dataclass(frozen=True)
class HarnessAuditReport:
    """Aggregate deterministic harness audit result."""

    root_dir: str
    overall_score: int
    max_score: int
    checks: tuple[AuditCheck, ...]

    @property
    def failing_checks(self) -> tuple[AuditCheck, ...]:
        return tuple(c for c in self.checks if not c.passed)

    def to_dict(self) -> dict[str, Any]:
        return {
            "root_dir": self.root_dir,
            "deterministic": True,
            "overall_score": self.overall_score,
            "max_score": self.max_score,
            "checks": [asdict(c) for c in self.checks],
        }


@dataclass(frozen=True)
class IocFinding:
    """One compromised package-version hit."""

    package: str
    version: str
    file_path: str
    section: str


@dataclass(frozen=True)
class IocScanResult:
    """Aggregate supply-chain IOC scan result."""

    root_dir: str
    inspected_files: int
    findings: tuple[IocFinding, ...]
    warnings: tuple[str, ...]

    @property
    def passed(self) -> bool:
        return len(self.findings) == 0

    def to_dict(self) -> dict[str, Any]:
        return {
            "root_dir": self.root_dir,
            "passed": self.passed,
            "inspected_files": self.inspected_files,
            "findings": [asdict(f) for f in self.findings],
            "warnings": list(self.warnings),
        }


def load_ioc_database(path: Path | None = None) -> dict[str, frozenset[str]]:
    """Load compromised npm package versions from `ecc_iocs.json`."""
    target = path or _IOC_DB_PATH
    raw = json.loads(target.read_text(encoding="utf-8"))
    mapping = raw.get("malicious_package_versions", {})
    return {pkg: frozenset(versions) for pkg, versions in mapping.items()}


def _has_any_file(directory: Path, pattern: str = "*") -> bool:
    if not directory.is_dir():
        return False
    return any(p.is_file() for p in directory.rglob(pattern))


def _gitignore_covers_secrets(root: Path) -> bool:
    gitignore = root / ".gitignore"
    if not gitignore.is_file():
        return False
    text = gitignore.read_text(encoding="utf-8", errors="ignore")
    return any(tok in text for tok in _SECRET_IGNORE_TOKENS)


def audit_repository(root: Path | str) -> HarnessAuditReport:
    """Run deterministic harness & governance checks against `root`."""
    root_path = Path(root).resolve()

    has_instructions = (root_path / "AGENTS.md").is_file() or (root_path / "CLAUDE.md").is_file()
    has_agent_customs = (
        _has_any_file(root_path / ".agents" / "skills", "SKILL.md")
        or _has_any_file(root_path / ".agents" / "rules", "*.md")
        or _has_any_file(root_path / ".claude")
    )
    has_project_mcp = (
        (root_path / ".mcp.json").is_file()
        or _has_any_file(root_path / ".agents" / "plugins", "*.json")
        or (root_path / ".claude" / "settings.json").is_file()
    )
    has_tests = _has_any_file(root_path / "tests", "test_*.py") or _has_any_file(root_path / "tests", "*.test.*")
    has_ci = (
        _has_any_file(root_path / ".github" / "workflows", "*.yml")
        or _has_any_file(root_path / ".github" / "workflows", "*.yaml")
        or _has_any_file(root_path / "deploy" / "ci_workflows", "*.yml")
        or (root_path / "deploy" / "ci-workflow.yml").is_file()
    )
    has_memory = (
        (root_path / ".claude" / "memory.md").is_file()
        or _has_any_file(root_path / ".ecc" / "memory", "*.md")
        or _has_any_file(root_path / ".agents" / "knowledge", "*.md")
    )
    has_evals = (
        (root_path / "evals").is_dir()
        or (root_path / ".claude" / "evals").is_dir()
        or (sum(1 for _ in (root_path / "tests").glob("test_*.py")) >= 5 if (root_path / "tests").is_dir() else False)
    )
    has_security_policy = (root_path / "SECURITY.md").is_file()
    has_secret_hygiene = _gitignore_covers_secrets(root_path)
    has_guardrail_rules = (
        _has_any_file(root_path / ".agents" / "rules", "*guardrail*.md")
        or (root_path / ".claude" / "settings.json").is_file()
        or (root_path / ".agents" / "plugins" / "ecc" / "hooks.json").is_file()
    )
    has_pr_template = (root_path / ".github" / "PULL_REQUEST_TEMPLATE.md").is_file()
    has_issue_templates = (root_path / ".github" / "ISSUE_TEMPLATE").is_dir() and any(
        (root_path / ".github" / "ISSUE_TEMPLATE").iterdir()
    )
    has_codeowners = (root_path / ".github" / "CODEOWNERS").is_file() or (root_path / "CODEOWNERS").is_file()
    has_dependabot = (root_path / ".github" / "dependabot.yml").is_file() or (
        root_path / ".github" / "dependabot.yaml"
    ).is_file()

    checks = (
        AuditCheck("agent-instructions", "Context Efficiency", 3, "AGENTS.md / CLAUDE.md", "Explicit agent instructions exist", has_instructions),
        AuditCheck("agent-customizations", "Tool Coverage", 4, ".agents/ or .claude/", "Project-local skills, rules, or overrides exist", has_agent_customs),
        AuditCheck("project-mcp-config", "Context Efficiency", 2, ".mcp.json / .agents/plugins/", "Local MCP or plugin configuration exists", has_project_mcp),
        AuditCheck("automated-tests", "Quality Gates", 4, "tests/", "Automated test suite exists", has_tests),
        AuditCheck("ci-workflow-present", "Quality Gates", 3, ".github/workflows/ or deploy/ci_workflows/", "CI workflow or decoupled blueprint exists", has_ci),
        AuditCheck("memory-persistence", "Memory Persistence", 2, ".ecc/memory/ or .agents/knowledge/ or .claude/memory.md", "Durable memory or knowledge notes exist", has_memory),
        AuditCheck("eval-coverage", "Eval Coverage", 2, "evals/ or tests/", "Eval suite or broad regression test suite exists", has_evals),
        AuditCheck("security-policy", "Security Guardrails", 2, "SECURITY.md", "Security policy is checked in", has_security_policy),
        AuditCheck("secret-hygiene", "Security Guardrails", 2, ".gitignore", ".gitignore excludes common secret files", has_secret_hygiene),
        AuditCheck("hook-or-rule-guardrails", "Security Guardrails", 2, ".agents/rules/*guardrail*.md or hooks", "Guardrail rules or hook settings exist", has_guardrail_rules),
        AuditCheck("github-pr-template", "GitHub Integration", 2, ".github/PULL_REQUEST_TEMPLATE.md", "Pull request template is configured", has_pr_template),
        AuditCheck("github-issue-templates", "GitHub Integration", 2, ".github/ISSUE_TEMPLATE/", "Issue templates are configured", has_issue_templates),
        AuditCheck("github-codeowners", "GitHub Integration", 1, ".github/CODEOWNERS", "CODEOWNERS routes reviews", has_codeowners),
        AuditCheck("github-dep-updates", "GitHub Integration", 2, ".github/dependabot.yml", "Automated dependency updates are configured", has_dependabot),
    )

    overall = sum(c.points for c in checks if c.passed)
    maximum = sum(c.points for c in checks)
    return HarnessAuditReport(
        root_dir=str(root_path),
        overall_score=overall,
        max_score=maximum,
        checks=checks,
    )


def _normalize_version(spec: str) -> str:
    cleaned = spec.strip()
    match = re.search(r"\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?", cleaned)
    return match.group(0) if match else cleaned


def _extract_package_name_from_lock_key(key: str) -> str:
    marker = "node_modules/"
    if marker in key:
        return key.rsplit(marker, 1)[-1]
    return key


def scan_supply_chain_iocs(
    root: Path | str,
    *,
    ioc_db: dict[str, frozenset[str]] | None = None,
) -> IocScanResult:
    """Scan `package.json` and `package-lock.json` under `root` for known malicious versions."""
    root_path = Path(root).resolve()
    db = ioc_db if ioc_db is not None else load_ioc_database()
    inspected = 0
    findings: list[IocFinding] = []
    warnings: list[str] = []

    for dirpath, dirnames, filenames in os.walk(root_path):
        dirnames[:] = sorted(d for d in dirnames if d not in _SKIP_DIRS)
        for filename in sorted(filenames):
            if filename not in ("package.json", "package-lock.json"):
                continue
            file_path = Path(dirpath) / filename
            if file_path.is_symlink():
                warnings.append(f"skipped symlink: {file_path}")
                continue
            inspected += 1
            try:
                data = json.loads(file_path.read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
                warnings.append(f"invalid JSON in {file_path}: {exc}")
                continue
            if not isinstance(data, dict):
                continue

            rel_path = str(file_path.relative_to(root_path))
            if filename == "package.json":
                for section in ("dependencies", "devDependencies", "optionalDependencies", "peerDependencies"):
                    deps = data.get(section)
                    if not isinstance(deps, dict):
                        continue
                    for pkg, spec in deps.items():
                        if not isinstance(spec, str) or pkg not in db:
                            continue
                        ver = _normalize_version(spec)
                        if ver in db[pkg]:
                            findings.append(IocFinding(pkg, ver, rel_path, section))
            else:
                packages = data.get("packages")
                if isinstance(packages, dict):
                    for key, meta in packages.items():
                        if not isinstance(meta, dict):
                            continue
                        ver = meta.get("version")
                        if not isinstance(ver, str):
                            continue
                        pkg = _extract_package_name_from_lock_key(key)
                        if pkg in db and _normalize_version(ver) in db[pkg]:
                            findings.append(IocFinding(pkg, _normalize_version(ver), rel_path, "packages"))

    return IocScanResult(
        root_dir=str(root_path),
        inspected_files=inspected,
        findings=tuple(findings),
        warnings=tuple(warnings),
    )


def _format_text(report: HarnessAuditReport, ioc: IocScanResult | None) -> str:
    lines = [
        f"OMNIVERSE Harness Audit: {report.overall_score}/{report.max_score}",
        f"Root: {report.root_dir}",
        "",
    ]
    for check in report.checks:
        status = "PASS" if check.passed else "FAIL"
        lines.append(f"[{status}] ({check.points} pts) {check.check_id}: {check.description} ({check.path})")
    if ioc is not None:
        lines.append("")
        verdict = "PASS" if ioc.passed else "FAIL"
        lines.append(f"Supply-chain IOC scan: {verdict} ({ioc.inspected_files} files inspected, {len(ioc.findings)} findings)")
        for finding in ioc.findings:
            lines.append(f"  - {finding.package}@{finding.version} in {finding.file_path} [{finding.section}]")
        for warn in ioc.warnings:
            lines.append(f"  ! {warn}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "encoding") and sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        with contextlib.suppress(AttributeError, OSError, ValueError):
            sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(
        description="Deterministic harness audit and supply-chain IOC scanner (ECC-inspired)."
    )
    parser.add_argument("--root", default=".", help="Repository root to inspect")
    parser.add_argument("--ioc-scan", action="store_true", help="Also run npm supply-chain IOC scan")
    parser.add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args(argv)

    report = audit_repository(args.root)
    ioc = scan_supply_chain_iocs(args.root) if args.ioc_scan else None

    if args.format == "json":
        payload: dict[str, Any] = {"audit": report.to_dict()}
        if ioc is not None:
            payload["ioc_scan"] = ioc.to_dict()
        print(json.dumps(payload, indent=2))
    else:
        print(_format_text(report, ioc))

    if ioc is not None and not ioc.passed:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
