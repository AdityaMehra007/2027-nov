"""Persistent Agent Pattern: PAT-10 — Reconciliation & Fact Ledger."""

PATTERN = {
    "pattern_id": 'PAT-10',
    "category": 'TRUTH',
    "name": 'Reconciliation & Fact Ledger',
    "problem_solved": 'Drifting beliefs vs real-world DB/bank state',
    "mechanism": 'Re-verify settled cash vs pipeline and disk timestamps before claims',
    "invariant": 'Evidence before assertions',
}
