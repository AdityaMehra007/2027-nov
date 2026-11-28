# Copyright 2026 CASHFLOW INFINITY: OMNIVERSE
# Apache License, Version 2.0

"""Regression tests for bugs and discrepancies surfaced during repository audit."""

from __future__ import annotations

import ast
import re
import sys
from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient

from byox.benchmarks.bench_redis import run_redis_benchmark_sync
from omniverse.api.app import create_app
from omniverse.cli import main as cli_main
from omniverse.core.config import OmniverseSettings, get_settings
from omniverse.core.database import DatabaseEngine
from omniverse.core.security import ActionType, SecurityAuditRecord, SecurityGovernor
from omniverse.operations.health import HealthDiagnostics
from sqlmodel import select


def test_cli_settle_tx_executes_without_unbound_local_error(tmp_path, monkeypatch, capsys):
    db_file = tmp_path / "settle_cli.db"
    engine = DatabaseEngine(db_url=f"sqlite:///{db_file.as_posix()}")
    engine.init_db()
    monkeypatch.setattr("omniverse.cli.get_engine", lambda: engine)
    monkeypatch.setattr("omniverse.cli.init_db", engine.init_db)

    args = ["omniverse", "settle-tx", "--amount", "1000", "--source", "INR", "--target", "USD"]
    with patch.object(sys, "argv", args):
        cli_main()

    out = capsys.readouterr().out
    assert "MULTI-CURRENCY ATOMIC CLEARING HOUSE" in out
    assert "INR 1,000.00" in out


def test_cli_approvals_lists_and_signs_persisted_records(tmp_path, monkeypatch, capsys):
    db_file = tmp_path / "approvals_cli.db"
    engine = DatabaseEngine(db_url=f"sqlite:///{db_file.as_posix()}")
    engine.init_db()

    with engine.get_session() as session:
        gov = SecurityGovernor(strict_mode=True, session=session)
        req_id = gov.request_approval(
            ActionType.FINANCIAL_TRANSFER,
            {"amount_usd": 25000.0, "recipient": "GLOBAL_VENDOR"},
        )

    monkeypatch.setattr("omniverse.cli.get_engine", lambda: engine)
    monkeypatch.setattr("omniverse.cli.init_db", engine.init_db)

    with patch.object(sys, "argv", ["omniverse", "approvals", "--list"]):
        cli_main()
    list_out = capsys.readouterr().out
    assert req_id in list_out

    with patch.object(sys, "argv", ["omniverse", "approvals", "--sign", req_id]):
        cli_main()
    sign_out = capsys.readouterr().out
    assert req_id in sign_out
    assert "Cryptographically signed" in sign_out

    with engine.get_session() as session:
        rec = session.exec(
            select(SecurityAuditRecord).where(SecurityAuditRecord.request_id == req_id)
        ).first()
        assert rec is not None
        assert rec.status == "approved"


def test_default_allowed_hosts_blocks_untrusted_host(tmp_path, monkeypatch):
    monkeypatch.delenv("ALLOWED_HOSTS", raising=False)
    get_settings.cache_clear()
    try:
        db_file = tmp_path / "trusted_default.db"
        engine = DatabaseEngine(db_url=f"sqlite:///{db_file.as_posix()}")
        engine.init_db()
        app = create_app(db_engine=engine)
        with TestClient(app) as client:
            assert client.get("/", headers={"host": "testserver"}).status_code == 200
            assert client.get("/", headers={"host": "localhost"}).status_code == 200
            assert client.get("/", headers={"host": "evil-attacker.com"}).status_code == 400
    finally:
        get_settings.cache_clear()


def test_render_yaml_env_var_matches_settings(monkeypatch):
    render_text = Path("e:/2027 nov/render.yaml").read_text(encoding="utf-8")
    keys = re.findall(r"-\s+key:\s*([A-Z0-9_]+)\s*\n\s*value:\s*([^\s]+)", render_text)
    monkeypatch.delenv("ENV", raising=False)
    for k, v in keys:
        monkeypatch.setenv(k, v)
    settings = OmniverseSettings()
    assert settings.env == "production"


def test_health_diagnostics_measures_real_memory_without_psutil(tmp_path, monkeypatch):
    monkeypatch.setitem(sys.modules, "psutil", None)
    db_file = tmp_path / "health_mem.db"
    engine = DatabaseEngine(db_url=f"sqlite:///{db_file.as_posix()}")
    engine.init_db()

    with engine.get_session() as session:
        diag = HealthDiagnostics(session)
        before = diag.run_diagnostics()["memory_usage_mb"]
        buf = bytearray(24 * 1024 * 1024)
        for idx in range(0, len(buf), 4096):
            buf[idx] = 1
        after = diag.run_diagnostics()["memory_usage_mb"]
        del buf

    assert after - before >= 10.0


def test_byox_redis_benchmark_never_zero_ops_for_small_batches():
    results = run_redis_benchmark_sync(num_requests=20, concurrency=4)
    assert len(results) == 2
    assert all(r.total_ops > 0 for r in results)


def test_no_duplicate_class_fields_or_methods_or_shadowing():
    tax_tree = ast.parse(Path("e:/2027 nov/src/omniverse/modules/opportunities/taxonomy.py").read_text(encoding="utf-8"))
    for node in ast.walk(tax_tree):
        if isinstance(node, ast.ClassDef) and node.name == "CustomerCategory":
            ann_names = [n.target.id for n in node.body if isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name)]
            assert len(ann_names) == len(set(ann_names)), f"Duplicate fields in CustomerCategory: {ann_names}"

    eng_tree = ast.parse(Path("e:/2027 nov/src/omniverse/modules/opportunity/engine.py").read_text(encoding="utf-8"))
    for node in ast.walk(eng_tree):
        if isinstance(node, ast.ClassDef):
            methods = [n.name for n in node.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
            assert len(methods) == len(set(methods)), f"Duplicate methods in {node.name}: {methods}"

    omnia_src = Path("e:/2027 nov/src/omniverse/api/routes/omnia.py").read_text(encoding="utf-8")
    omnia_tree = ast.parse(omnia_src)
    imported_status = any(
        isinstance(n, ast.ImportFrom) and any(alias.name == "status" for alias in n.names)
        for n in omnia_tree.body
    )
    assert not imported_status
