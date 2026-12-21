"""Persistent Agent Pattern: PAT-05 — Circuit Breaker & DLQ Replay."""

PATTERN = {
    "pattern_id": 'PAT-05',
    "category": 'RESILIENCE',
    "name": 'Circuit Breaker & DLQ Replay',
    "problem_solved": 'Downstream HTTP 500 storms stalling workers',
    "mechanism": 'Open breaker after N failures; capture payload in DLQ for replay',
    "invariant": 'DLQ replay is idempotent',
}
