"""Persistent Agent Pattern: PAT-11 — Hash-Chained Event Sourcing."""

PATTERN = {
    "pattern_id": 'PAT-11',
    "category": 'AUDIT',
    "name": 'Hash-Chained Event Sourcing',
    "problem_solved": 'Tampering or untraceable agent decisions',
    "mechanism": 'SHA-256 chain linking `prev_hash -> entry_hash` per mutation',
    "invariant": 'verify_hash_chain() == True',
}
