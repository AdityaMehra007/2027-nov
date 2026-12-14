"""V17B Hyper-Pillar HP-11: Daily Treasury & 11-Level Profit Ladder (₹1–₹1L/day)."""

PILLAR_META = {
  "pillar_id": "HP-11",
  "name": "Daily Treasury & 11-Level Profit Ladder (\u20b91\u2013\u20b91L/day)",
  "domain": "TREASURY",
  "primary_engine": "DailyTreasuryOutcomesEngine + DailyProfitCalculator",
  "verification_invariant": "Reconciled Collected Revenue == INR 0.00 isolated from sandbox/pipeline",
  "hitl_gated": true
}

def describe() -> dict[str, object]:
    """Return verified hyper-pillar metadata cleanly."""
    return dict(PILLAR_META)
