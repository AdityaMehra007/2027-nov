"""Persistent Agent Pattern: PAT-02 — Idempotency Key Fencing."""

PATTERN = {
    "pattern_id": 'PAT-02',
    "category": 'RELIABILITY',
    "name": 'Idempotency Key Fencing',
    "problem_solved": 'Double-billing, duplicate emails, or duplicate DB writes',
    "mechanism": 'Deterministic `(run_id, step_index)` unique constraint & replay return',
    "invariant": 'Same key never executes twice',
}
