"""V17B Hyper-Pillar HP-01: From-Scratch Systems Kernels Lab."""

PILLAR_META = {
  "pillar_id": "HP-01",
  "name": "From-Scratch Systems Kernels Lab",
  "domain": "SYSTEMS",
  "primary_engine": "pydb + pygit + pyredis + src/py*",
  "verification_invariant": "Live roundtrip verified across Paged SQL, Git DAG & TTL KV",
  "hitl_gated": false
}

def describe() -> dict[str, object]:
    """Return verified hyper-pillar metadata cleanly."""
    return dict(PILLAR_META)
