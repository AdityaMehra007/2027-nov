"""V17B Hyper-Pillar HP-07: Deep Open-Source Dev & CS Corpus Census."""

PILLAR_META = {
  "pillar_id": "HP-07",
  "name": "Deep Open-Source Dev & CS Corpus Census",
  "domain": "DEV_CORPUS",
  "primary_engine": "scan_hacker_dev_corpus",
  "verification_invariant": "Honest verified file/byte scan across 22 workspace repos",
  "hitl_gated": false
}

def describe() -> dict[str, object]:
    """Return verified hyper-pillar metadata cleanly."""
    return dict(PILLAR_META)
