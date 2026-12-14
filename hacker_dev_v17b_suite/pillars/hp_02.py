"""V17B Hyper-Pillar HP-02: Polyglot 25-Language Registry & Parity."""

PILLAR_META = {
  "pillar_id": "HP-02",
  "name": "Polyglot 25-Language Registry & Parity",
  "domain": "POLYGLOT",
  "primary_engine": "PolyglotToolchain + PolyglotBuildEngine",
  "verification_invariant": "All 25 coding languages inventoried cleanly with zero-leak parity",
  "hitl_gated": false
}

def describe() -> dict[str, object]:
    """Return verified hyper-pillar metadata cleanly."""
    return dict(PILLAR_META)
