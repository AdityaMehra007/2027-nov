"""V17B Hyper-Pillar HP-16: 17-Crown Lineage, Ethical Boundary & HITL Firewall."""

PILLAR_META = {
  "pillar_id": "HP-16",
  "name": "17-Crown Lineage, Ethical Boundary & HITL Firewall",
  "domain": "SECURITY_HITL",
  "primary_engine": "SupremeMetaV15BEngine + SecurityGovernor",
  "verification_invariant": "Authorized defensive scope + PendingActionsQueue GATED_PENDING_APPROVAL",
  "hitl_gated": true
}

def describe() -> dict[str, object]:
    """Return verified hyper-pillar metadata cleanly."""
    return dict(PILLAR_META)
