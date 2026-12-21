"""Persistent Agent Pattern: PAT-09 — Token & Step Budget Guardrails."""

PATTERN = {
    "pattern_id": 'PAT-09',
    "category": 'FINOPS',
    "name": 'Token & Step Budget Guardrails',
    "problem_solved": 'Runaway reasoning loops burning unbounded cost',
    "mechanism": 'Hard `max_steps` and `max_tokens` ceiling with checkpoint save',
    "invariant": 'Status BUDGET_EXCEEDED on cap',
}
