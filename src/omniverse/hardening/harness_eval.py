"""Immutable SQLite SHA-256 harness evaluation & promotion gate (ECC2 pattern).

Mirrors the bounded deterministic `harness-eval` promotion gate from `affaan-m/ECC`
`ecc2/`: canonical JSON SHA-256 addressing, paired-seed arithmetic evaluation,
atomic active-pointer promotion with health-assertion rollback, and SQLite triggers
rejecting `UPDATE`/`DELETE` on `candidates`, `evaluations`, and `audit_events`.
"""

from __future__ import annotations

import hashlib
import json
import sqlite3
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


def canonical_digest(config: dict[str, Any]) -> str:
    """Return canonical SHA-256 hex digest independent of dict key order."""
    encoded = json.dumps(config, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


@dataclass(frozen=True)
class EvaluationGateResult:
    """Outcome of a single bounded paired-seed promotion gate."""

    candidate_digest: str
    baseline_digest: str
    samples: int
    mean_delta: float
    win_rate: float
    promoted: bool
    rolled_back: bool
    reason: str


class HarnessEvalRegistry:
    """Append-only SQLite registry and promotion gate for harness configs."""

    def __init__(self, db_path: Path | str) -> None:
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA foreign_keys=ON")
        return conn

    def _init_schema(self) -> None:
        with self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS candidates (
                    digest TEXT PRIMARY KEY,
                    config_json TEXT NOT NULL,
                    trace_ref TEXT NOT NULL,
                    evidence_ref TEXT NOT NULL,
                    created_at TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS active_pointer (
                    slot INTEGER PRIMARY KEY CHECK (slot = 1),
                    digest TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS evaluations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    candidate_digest TEXT NOT NULL,
                    baseline_digest TEXT NOT NULL,
                    samples INTEGER NOT NULL,
                    mean_delta REAL NOT NULL,
                    win_rate REAL NOT NULL,
                    promoted INTEGER NOT NULL,
                    rolled_back INTEGER NOT NULL,
                    evidence_ref TEXT NOT NULL,
                    reason TEXT NOT NULL,
                    created_at TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS audit_events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    event_type TEXT NOT NULL,
                    digest TEXT NOT NULL,
                    evidence_ref TEXT NOT NULL,
                    detail TEXT NOT NULL,
                    created_at TEXT NOT NULL
                );
                CREATE TRIGGER IF NOT EXISTS trg_candidates_no_update
                    BEFORE UPDATE ON candidates
                    BEGIN SELECT RAISE(ABORT, 'candidates table is immutable'); END;
                CREATE TRIGGER IF NOT EXISTS trg_candidates_no_delete
                    BEFORE DELETE ON candidates
                    BEGIN SELECT RAISE(ABORT, 'candidates table is immutable'); END;
                CREATE TRIGGER IF NOT EXISTS trg_evaluations_no_update
                    BEFORE UPDATE ON evaluations
                    BEGIN SELECT RAISE(ABORT, 'evaluations table is immutable'); END;
                CREATE TRIGGER IF NOT EXISTS trg_evaluations_no_delete
                    BEFORE DELETE ON evaluations
                    BEGIN SELECT RAISE(ABORT, 'evaluations table is immutable'); END;
                CREATE TRIGGER IF NOT EXISTS trg_audit_no_update
                    BEFORE UPDATE ON audit_events
                    BEGIN SELECT RAISE(ABORT, 'audit_events table is immutable'); END;
                CREATE TRIGGER IF NOT EXISTS trg_audit_no_delete
                    BEFORE DELETE ON audit_events
                    BEGIN SELECT RAISE(ABORT, 'audit_events table is immutable'); END;
                """
            )

    def record_candidate(self, config: dict[str, Any], *, trace_ref: str, evidence_ref: str) -> str:
        digest = canonical_digest(config)
        canonical = json.dumps(config, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
        now = datetime.now(UTC).isoformat()
        with self._connect() as conn:
            conn.execute(
                "INSERT OR IGNORE INTO candidates (digest, config_json, trace_ref, evidence_ref, created_at) VALUES (?, ?, ?, ?, ?)",
                (digest, canonical, trace_ref, evidence_ref, now),
            )
            conn.execute(
                "INSERT INTO audit_events (event_type, digest, evidence_ref, detail, created_at) VALUES (?, ?, ?, ?, ?)",
                ("record_candidate", digest, evidence_ref, trace_ref, now),
            )
        return digest

    def activate_initial(self, digest: str, *, evidence_ref: str) -> None:
        now = datetime.now(UTC).isoformat()
        with self._connect() as conn:
            row = conn.execute("SELECT 1 FROM candidates WHERE digest = ?", (digest,)).fetchone()
            if row is None:
                raise ValueError(f"Unknown candidate digest: {digest}")
            existing = conn.execute("SELECT digest FROM active_pointer WHERE slot = 1").fetchone()
            if existing is not None:
                raise ValueError("Initial active pointer is already set")
            conn.execute(
                "INSERT INTO active_pointer (slot, digest, updated_at) VALUES (1, ?, ?)",
                (digest, now),
            )
            conn.execute(
                "INSERT INTO audit_events (event_type, digest, evidence_ref, detail, created_at) VALUES (?, ?, ?, ?, ?)",
                ("activate_initial", digest, evidence_ref, "baseline activated", now),
            )

    def active_digest(self) -> str | None:
        with self._connect() as conn:
            row = conn.execute("SELECT digest FROM active_pointer WHERE slot = 1").fetchone()
            return str(row[0]) if row else None

    def evaluate_and_promote(
        self,
        *,
        candidate_digest: str,
        baseline_digest: str,
        seeds: tuple[int, ...],
        candidate_scores: dict[int, float],
        baseline_scores: dict[int, float],
        candidate_healthy: bool,
        evidence_ref: str,
        min_samples: int = 2,
        min_mean_delta: float = 0.05,
        min_win_rate: float = 0.5,
    ) -> EvaluationGateResult:
        unique_seeds = tuple(dict.fromkeys(seeds))
        if len(unique_seeds) < min_samples:
            raise ValueError(f"Need at least {min_samples} unique seeds")
        deltas: list[float] = []
        wins = 0
        for seed in unique_seeds:
            if seed not in candidate_scores or seed not in baseline_scores:
                raise ValueError(f"Missing score for seed {seed}")
            delta = float(candidate_scores[seed]) - float(baseline_scores[seed])
            deltas.append(delta)
            if delta > 0:
                wins += 1

        samples = len(unique_seeds)
        mean_delta = sum(deltas) / samples
        win_rate = wins / samples
        meets_metrics = mean_delta >= min_mean_delta and win_rate >= min_win_rate

        now = datetime.now(UTC).isoformat()
        promoted = False
        rolled_back = False
        reason = "metrics passed and healthy"

        with self._connect() as conn:
            prior = conn.execute("SELECT digest FROM active_pointer WHERE slot = 1").fetchone()
            prior_digest = str(prior[0]) if prior else baseline_digest
            if meets_metrics and candidate_healthy:
                conn.execute(
                    "UPDATE active_pointer SET digest = ?, updated_at = ? WHERE slot = 1",
                    (candidate_digest, now),
                )
                promoted = True
                event_type = "promote"
            elif meets_metrics and not candidate_healthy:
                # Explicitly retain prior pointer and log rollback evidence.
                conn.execute(
                    "UPDATE active_pointer SET digest = ?, updated_at = ? WHERE slot = 1",
                    (prior_digest, now),
                )
                rolled_back = True
                reason = "candidate failed health assertion; rolled back to baseline"
                event_type = "rollback"
            else:
                reason = f"below gate (mean_delta={mean_delta:.4f}, win_rate={win_rate:.4f})"
                event_type = "reject"

            conn.execute(
                """
                INSERT INTO evaluations (
                    candidate_digest, baseline_digest, samples, mean_delta, win_rate,
                    promoted, rolled_back, evidence_ref, reason, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    candidate_digest,
                    baseline_digest,
                    samples,
                    mean_delta,
                    win_rate,
                    int(promoted),
                    int(rolled_back),
                    evidence_ref,
                    reason,
                    now,
                ),
            )
            conn.execute(
                "INSERT INTO audit_events (event_type, digest, evidence_ref, detail, created_at) VALUES (?, ?, ?, ?, ?)",
                (event_type, candidate_digest, evidence_ref, reason, now),
            )

        return EvaluationGateResult(
            candidate_digest=candidate_digest,
            baseline_digest=baseline_digest,
            samples=samples,
            mean_delta=mean_delta,
            win_rate=win_rate,
            promoted=promoted,
            rolled_back=rolled_back,
            reason=reason,
        )

    def audit_log(self) -> list[dict[str, object]]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT id, event_type, digest, evidence_ref, detail, created_at FROM audit_events ORDER BY id ASC"
            ).fetchall()
            return [
                {
                    "id": r[0],
                    "event_type": r[1],
                    "digest": r[2],
                    "evidence_ref": r[3],
                    "detail": r[4],
                    "created_at": r[5],
                }
                for r in rows
            ]
