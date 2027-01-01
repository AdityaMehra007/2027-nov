"""Tests for ECC2-inspired immutable SHA-256 harness evaluation promotion gate."""

from __future__ import annotations

import sqlite3
from pathlib import Path

import pytest

from omniverse.hardening.harness_eval import (
    HarnessEvalRegistry,
    canonical_digest,
)


def test_canonical_digest_is_key_order_independent() -> None:
    d1 = canonical_digest({"b": 2, "a": {"y": 1, "x": 0}})
    d2 = canonical_digest({"a": {"x": 0, "y": 1}, "b": 2})
    assert d1 == d2
    assert len(d1) == 64


def test_promotion_gate_promotes_winner_and_rolls_back_unhealthy_candidate(tmp_path: Path) -> None:
    db = tmp_path / "eval.db"
    reg = HarnessEvalRegistry(db)

    base = reg.record_candidate({"model": "v1"}, trace_ref="trace://base", evidence_ref="ev://base")
    good = reg.record_candidate({"model": "v2"}, trace_ref="trace://v2", evidence_ref="ev://v2")
    sick = reg.record_candidate({"model": "v3"}, trace_ref="trace://v3", evidence_ref="ev://v3")

    reg.activate_initial(base, evidence_ref="ev://init")
    assert reg.active_digest() == base

    # Good candidate wins on paired seeds and passes health check.
    promoted = reg.evaluate_and_promote(
        candidate_digest=good,
        baseline_digest=base,
        seeds=(1, 2),
        candidate_scores={1: 0.90, 2: 0.85},
        baseline_scores={1: 0.75, 2: 0.70},
        candidate_healthy=True,
        evidence_ref="ev://eval-good",
        min_samples=2,
        min_mean_delta=0.05,
        min_win_rate=0.5,
    )
    assert promoted.promoted is True
    assert promoted.rolled_back is False
    assert reg.active_digest() == good

    # High-scoring but unhealthy candidate must roll back to `good`.
    failed_health = reg.evaluate_and_promote(
        candidate_digest=sick,
        baseline_digest=good,
        seeds=(1, 2),
        candidate_scores={1: 0.99, 2: 0.99},
        baseline_scores={1: 0.90, 2: 0.85},
        candidate_healthy=False,
        evidence_ref="ev://eval-sick",
        min_samples=2,
        min_mean_delta=0.05,
        min_win_rate=0.5,
    )
    assert failed_health.promoted is False
    assert failed_health.rolled_back is True
    assert reg.active_digest() == good

    events = reg.audit_log()
    assert len(events) >= 3


def test_immutable_sqlite_triggers_block_update_and_delete(tmp_path: Path) -> None:
    db = tmp_path / "immut.db"
    reg = HarnessEvalRegistry(db)
    digest = reg.record_candidate({"k": "v"}, trace_ref="t://1", evidence_ref="e://1")
    reg.activate_initial(digest, evidence_ref="e://init")

    with sqlite3.connect(db) as conn:
        for table in ("candidates", "audit_events"):
            with pytest.raises(sqlite3.IntegrityError):
                conn.execute(f"DELETE FROM {table}")
        with pytest.raises(sqlite3.IntegrityError):
            conn.execute("UPDATE candidates SET trace_ref = 'tampered'")
