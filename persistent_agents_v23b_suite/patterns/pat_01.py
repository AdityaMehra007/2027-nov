"""Persistent Agent Pattern: PAT-01 — Write-Ahead Checkpoint Log (WAL)."""

PATTERN = {
    "pattern_id": 'PAT-01',
    "category": 'DURABILITY',
    "name": 'Write-Ahead Checkpoint Log (WAL)',
    "problem_solved": 'Losing multi-step progress on crashes or restarts',
    "mechanism": 'Commit each step output to SQLite/Postgres WAL before advancing',
    "invariant": 'reexecuted_steps == 0 on resume',
}
