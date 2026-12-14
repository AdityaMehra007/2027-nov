"""V17B Hyper-Pillar HP-06: 24/7 WAL Hash-Chain, Circuit Breaker & DLQ Replay."""

PILLAR_META = {
  "pillar_id": "HP-06",
  "name": "24/7 WAL Hash-Chain, Circuit Breaker & DLQ Replay",
  "domain": "PERPETUAL_OPS",
  "primary_engine": "Perpetual365Engine",
  "verification_invariant": "CLOSED->OPEN->HALF_OPEN recovery with dlq_unresolved == 0",
  "hitl_gated": false
}

def describe() -> dict[str, object]:
    """Return verified hyper-pillar metadata cleanly."""
    return dict(PILLAR_META)
