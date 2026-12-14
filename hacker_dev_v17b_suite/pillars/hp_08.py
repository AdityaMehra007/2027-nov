"""V17B Hyper-Pillar HP-08: Vibe Coding 12-Archetype & Blueprint Factory."""

PILLAR_META = {
  "pillar_id": "HP-08",
  "name": "Vibe Coding 12-Archetype & Blueprint Factory",
  "domain": "VIBE_CODING",
  "primary_engine": "VibeCodingEngine",
  "verification_invariant": "Zero unguarded eval/SQLi findings in clean vibe blueprints",
  "hitl_gated": false
}

def describe() -> dict[str, object]:
    """Return verified hyper-pillar metadata cleanly."""
    return dict(PILLAR_META)
