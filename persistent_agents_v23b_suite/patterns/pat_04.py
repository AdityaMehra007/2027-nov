"""Persistent Agent Pattern: PAT-04 — HITL Approval Interrupts."""

PATTERN = {
    "pattern_id": 'PAT-04',
    "category": 'SAFETY',
    "name": 'HITL Approval Interrupts',
    "problem_solved": 'Runaway agents performing irreversible external actions',
    "mechanism": 'Persist `WAITING_APPROVAL` snapshot until human signs off',
    "invariant": 'GATED_PENDING_APPROVAL default',
}
