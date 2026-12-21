"""Persistent Agent Pattern: PAT-08 — Heartbeat & Cron Wakeups."""

PATTERN = {
    "pattern_id": 'PAT-08',
    "category": 'AUTONOMY',
    "name": 'Heartbeat & Cron Wakeups',
    "problem_solved": 'Agents dying after a single turn with no follow-up',
    "mechanism": 'Persist wake schedule and resume cleanly on timer or event',
    "invariant": 'No shell sleep loops',
}
