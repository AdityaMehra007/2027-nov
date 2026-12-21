"""Persistent Agent Pattern: PAT-07 — Scoped Hybrid RAG + Abstention."""

PATTERN = {
    "pattern_id": 'PAT-07',
    "category": 'GROUNDING',
    "name": 'Scoped Hybrid RAG + Abstention',
    "problem_solved": 'Hallucinated or cross-tenant leaked context',
    "mechanism": 'Pre-filter by `(tenant_id, department)` before BM25/vector rank',
    "invariant": 'Abstain on insufficient evidence',
}
