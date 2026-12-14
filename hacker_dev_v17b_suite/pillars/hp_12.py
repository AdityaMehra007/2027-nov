"""V17B Hyper-Pillar HP-12: Global Market Influence, FX & GST-LUT ROI Engine."""

PILLAR_META = {
  "pillar_id": "HP-12",
  "name": "Global Market Influence, FX & GST-LUT ROI Engine",
  "domain": "MARKETS",
  "primary_engine": "MarketValueEngine",
  "verification_invariant": "Pipeline quotes separated cleanly from settled revenue",
  "hitl_gated": true
}

def describe() -> dict[str, object]:
    """Return verified hyper-pillar metadata cleanly."""
    return dict(PILLAR_META)
