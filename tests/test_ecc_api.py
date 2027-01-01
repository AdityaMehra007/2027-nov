"""Tests for the ECC FastAPI router and interactive HTML console UI."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from omniverse.api.routes.ecc_suite import (
    CreateMemoryRequest,
    get_ecc_suite_router,
)
from omniverse.security.ecc_console_ui import render_ecc_console_html


def _route_map(repo_root: Path, vault_root: Path) -> dict[tuple[str, str], Any]:
    router = get_ecc_suite_router(repo_root=repo_root, vault_root=vault_root)
    mapping: dict[tuple[str, str], Any] = {}
    for route in router.routes:
        for method in getattr(route, "methods", ()):
            mapping[(method, route.path)] = route.endpoint
    return mapping


def test_ecc_health_audit_and_ioc_endpoints(tmp_path: Path) -> None:
    (tmp_path / "AGENTS.md").write_text("# Agents\n", encoding="utf-8")
    (tmp_path / "package.json").write_text(json.dumps({"dependencies": {"zod": "^3.23.0"}}), encoding="utf-8")
    routes = _route_map(tmp_path, tmp_path / ".ecc" / "memory")

    health = routes[("GET", "/ecc/health")]()
    assert health["status"] == "operational"
    assert health["ecc_source_version"] == "2.2.3"
    assert health["ioc_packages"] >= 170
    assert health["memory_schema"] == "ecc.memory.v1"

    audit = routes[("GET", "/ecc/audit")]()
    assert audit["deterministic"] is True
    assert audit["overall_score"] >= 3

    ioc = routes[("GET", "/ecc/ioc-scan")]()
    assert ioc["passed"] is True
    assert ioc["inspected_files"] == 1


def test_ecc_memory_endpoints_create_only_secret_guard_and_read(tmp_path: Path) -> None:
    vault_dir = tmp_path / ".ecc" / "memory"
    routes = _route_map(tmp_path, vault_dir)

    save_fn = routes[("POST", "/ecc/memory")]
    read_fn = routes[("GET", "/ecc/memory/{memory_id}")]
    search_fn = routes[("GET", "/ecc/memory")]

    created = save_fn(
        CreateMemoryRequest(
            memory_id="run-1",
            title="Baseline audit",
            body="All checks clean.",
            tags=["ecc", "audit"],
        )
    )
    assert created["id"] == "run-1"
    assert created["trust"] == "unreviewed"

    dup = save_fn(CreateMemoryRequest(memory_id="run-1", title="Dup", body="Should fail"))
    assert dup.status_code == 409

    bad = save_fn(
        CreateMemoryRequest(
            memory_id="bad-sec",
            title="Leak",
            body="token = ghp_ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789",
        )
    )
    assert bad.status_code == 400
    assert json.loads(bad.body)["error"] == "SECRET_REJECTED"

    loaded = read_fn("run-1")
    assert loaded["id"] == "run-1"
    assert loaded["tags"] == ["ecc", "audit"]

    missing = read_fn("does-not-exist")
    assert missing.status_code == 404

    found = search_fn(q="Baseline")
    assert len(found["results"]) == 1
    assert found["incomplete"] is False


def test_ecc_memory_read_returns_503_on_incomplete_vault(tmp_path: Path) -> None:
    vault_dir = tmp_path / ".ecc" / "memory"
    vault_dir.mkdir(parents=True)
    (vault_dir / "corrupt.md").write_text("broken frontmatter", encoding="utf-8")

    routes = _route_map(tmp_path, vault_dir)
    resp = routes[("GET", "/ecc/memory/{memory_id}")]("corrupt")
    assert resp.status_code == 503
    assert json.loads(resp.body)["error"] == "ECC_MEMORY_INCOMPLETE"


def test_ecc_console_html_accessibility_and_endpoints() -> None:
    resp = render_ecc_console_html()
    assert resp.status_code == 200
    html = resp.body.decode("utf-8")
    assert 'name="color-scheme" content="light dark"' in html
    assert "<search>" in html
    assert 'role="region"' in html
    assert "/api/v1/ecc/audit" in html
    assert "/api/v1/ecc/ioc-scan" in html
    assert "/api/v1/ecc/memory" in html
    assert "onclick=" not in html.lower()
