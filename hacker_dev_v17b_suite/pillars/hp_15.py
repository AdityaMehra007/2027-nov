"""V17B Hyper-Pillar HP-15: 12-Layer Perpetual 365 Architecture Control Plane."""

PILLAR_META = {
  "pillar_id": "HP-15",
  "name": "12-Layer Perpetual 365 Architecture Control Plane",
  "domain": "PERPETUAL_L11",
  "primary_engine": "Perpetual365Engine.get_overview",
  "verification_invariant": "All 12 layers L00..L11 & 7 continuous cadences verified",
  "hitl_gated": false
}

def describe() -> dict[str, object]:
    """Return verified hyper-pillar metadata cleanly."""
    return dict(PILLAR_META)
