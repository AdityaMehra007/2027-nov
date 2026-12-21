"""Persistent Agent Pattern: PAT-06 — Lease & Optimistic Lock Fencing."""

PATTERN = {
    "pattern_id": 'PAT-06',
    "category": 'COORDINATION',
    "name": 'Lease & Optimistic Lock Fencing',
    "problem_solved": 'Two workers mutating the same agent run concurrently',
    "mechanism": 'Monotonic lease epoch token verified on every state write',
    "invariant": 'Stale lease writes rejected',
}
