#!/usr/bin/env python3
"""Lightweight Python static-analysis ratchets (inspired by stablyai/orca & L02-17).

Checks:
1. `check_local_markdown_links`: verifies relative Markdown links resolve on disk.
2. `check_flaky_test_patterns`: flags `time.sleep(` or ultra-tight latency checks in tests.
3. `check_silent_except_pass`: AST check for `except Exception: pass` (or bare `except: pass`).
4. `check_max_lines`: enforces line-count ceiling on targeted modules.
"""

from __future__ import annotations

import argparse
import ast
import contextlib
import json
import re
import sys
from pathlib import Path

_MD_LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
_EXTERNAL_PREFIXES = ("http://", "https://", "mailto:", "file://", "#", "tel:")
_SLEEP_RE = re.compile(r"\btime\.sleep\s*\(")


def check_local_markdown_links(root: Path, files: list[Path]) -> list[str]:
    """Return human-readable errors for broken relative links in `files`."""
    root_resolved = root.resolve()
    errors: list[str] = []
    for md_file in files:
        if not md_file.is_file():
            continue
        text = md_file.read_text(encoding="utf-8", errors="ignore")
        for raw_target in _MD_LINK_RE.findall(text):
            target = raw_target.strip().split()[0].strip("<>")
            if not target or target.startswith(_EXTERNAL_PREFIXES):
                continue
            target_path = target.split("#", 1)[0]
            if not target_path:
                continue
            candidate = (md_file.parent / target_path).resolve()
            if not candidate.exists():
                rel = md_file.resolve().relative_to(root_resolved) if root_resolved in md_file.resolve().parents else md_file
                errors.append(f"{rel}: broken local link -> {target_path}")
    return errors


def check_flaky_test_patterns(paths: list[Path]) -> list[str]:
    """Flag direct `time.sleep(` calls inside unit test files."""
    errors: list[str] = []
    for path in paths:
        if not path.is_file():
            continue
        for lineno, line in enumerate(path.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
            stripped = line.lstrip()
            if stripped.startswith("#"):
                continue
            if _SLEEP_RE.search(line):
                errors.append(f"{path}:{lineno}: flaky pattern `time.sleep(` detected")
    return errors


def check_silent_except_pass(paths: list[Path]) -> list[str]:
    """AST-based check rejecting bare `except: pass` or `except Exception: pass`."""
    errors: list[str] = []
    for path in paths:
        if not path.is_file():
            continue
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        except (OSError, SyntaxError) as exc:
            errors.append(f"{path}: failed to parse AST ({exc})")
            continue
        for node in ast.walk(tree):
            if not isinstance(node, ast.ExceptHandler):
                continue
            if (
                len(node.body) == 1
                and isinstance(node.body[0], ast.Pass)
                and (node.type is None or (isinstance(node.type, ast.Name) and node.type.id in ("Exception", "BaseException")))
            ):
                errors.append(f"{path}:{node.lineno}: silent broad `except ...: pass` detected")
    return errors


def check_max_lines(paths: list[Path], max_lines: int = 500) -> list[str]:
    """Flag Python files exceeding `max_lines`."""
    errors: list[str] = []
    for path in paths:
        if not path.is_file():
            continue
        count = sum(1 for _ in path.read_text(encoding="utf-8", errors="ignore").splitlines())
        if count > max_lines:
            errors.append(f"{path}: {count} lines exceeds ratchet budget of {max_lines}")
    return errors


def run_ratchets(
    root: Path | str = ".",
    *,
    python_paths: list[Path] | None = None,
    test_paths: list[Path] | None = None,
    markdown_paths: list[Path] | None = None,
    max_lines: int = 500,
) -> dict[str, object]:
    """Run all configured ratchets and return structured results."""
    root_path = Path(root).resolve()
    py_targets = python_paths if python_paths is not None else sorted(
        p for p in (root_path / "src" / "omniverse" / "hardening").glob("*.py")
    )
    py_targets = list(py_targets)
    if python_paths is None:
        for script in (root_path / "scripts" / "dev_doctor.py", root_path / "scripts" / "ci" / "check_ratchets.py", root_path / "scripts" / "ci" / "generate_sbom.py"):
            if script.is_file():
                py_targets.append(script)

    test_targets = test_paths if test_paths is not None else sorted(
        p
        for p in (
            root_path / "tests" / "test_dev_doctor_and_ratchets.py",
            root_path / "tests" / "test_pii_redactor.py",
            root_path / "tests" / "test_webhook_verifier.py",
            root_path / "tests" / "test_harness_eval_gate.py",
            root_path / "tests" / "test_structured_logging_and_sbom.py",
        )
        if p.is_file()
    )
    md_targets = markdown_paths if markdown_paths is not None else [
        p for p in (root_path / "docs" / "superpowers" / "plans" / "2027-01-01-omniverse-master-upgrade-plan.md",) if p.is_file()
    ]

    link_errs = check_local_markdown_links(root_path, md_targets)
    flaky_errs = check_flaky_test_patterns(test_targets)
    except_errs = check_silent_except_pass(py_targets + test_targets)
    size_errs = check_max_lines(py_targets, max_lines=max_lines)
    total = len(link_errs) + len(flaky_errs) + len(except_errs) + len(size_errs)

    return {
        "passed": total == 0,
        "total_issues": total,
        "broken_links": link_errs,
        "flaky_tests": flaky_errs,
        "silent_except_pass": except_errs,
        "max_lines": size_errs,
    }


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "encoding") and sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        with contextlib.suppress(AttributeError, OSError, ValueError):
            sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="OMNIVERSE static-analysis ratchets.")
    parser.add_argument("--root", default=".", help="Repository root")
    parser.add_argument("--max-lines", type=int, default=500)
    parser.add_argument("--check", action="store_true", help="Non-interactive verification mode")
    parser.add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args(argv)

    result = run_ratchets(args.root, max_lines=args.max_lines)
    if args.format == "json":
        print(json.dumps(result, indent=2))
    else:
        print(f"OMNIVERSE Ratchets: {'PASS' if result['passed'] else 'FAIL'} ({result['total_issues']} issues)")
        for key in ("broken_links", "flaky_tests", "silent_except_pass", "max_lines"):
            for err in result[key]:  # type: ignore[index]
                print(f"  [{key}] {err}")
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
