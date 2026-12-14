"""V17B Hyper-Pillar HP-13: 1,000-QA FTS5 Knowledge Bank & 100 Workflow DAGs."""

PILLAR_META = {
  "pillar_id": "HP-13",
  "name": "1,000-QA FTS5 Knowledge Bank & 100 Workflow DAGs",
  "domain": "WORKFLOWS",
  "primary_engine": "QAWorkflowAutomationOS",
  "verification_invariant": "100/100 workflows pass with dlq_count == 0 under HITL",
  "hitl_gated": true
}

def describe() -> dict[str, object]:
    """Return verified hyper-pillar metadata cleanly."""
    return dict(PILLAR_META)
