"""V17B Hyper-Pillar HP-03: Defensive Hacker, Merkle SBOM, AST & SQL Firewall."""

PILLAR_META = {
  "pillar_id": "HP-03",
  "name": "Defensive Hacker, Merkle SBOM, AST & SQL Firewall",
  "domain": "APPSEC",
  "primary_engine": "ITWorldGuardianEngine + VibeCodingEngine + VerifiedSQL",
  "verification_invariant": "1-byte Merkle+HMAC tamper detection + AST SQLi/eval block",
  "hitl_gated": false
}

def describe() -> dict[str, object]:
    """Return verified hyper-pillar metadata cleanly."""
    return dict(PILLAR_META)
