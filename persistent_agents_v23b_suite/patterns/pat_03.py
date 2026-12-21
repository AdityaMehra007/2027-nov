"""Persistent Agent Pattern: PAT-03 — Tiered Memory Hierarchy."""

PATTERN = {
    "pattern_id": 'PAT-03',
    "category": 'MEMORY',
    "name": 'Tiered Memory Hierarchy',
    "problem_solved": 'Context window bloat and forgetting facts across sessions',
    "mechanism": 'Split ephemeral, checkpoint, episodic, semantic, procedural, and audit tiers',
    "invariant": 'Bounded prompt budget with recall',
}
