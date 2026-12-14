"""Executable Unit-Economics & Outcome Simulator for IN-17: Autonomous Zero-Trust SBOM & Supply-Chain Patch Subscriptions (FUTURE)."""

from __future__ import annotations

import json
import sys

ARCHETYPE = {
    "archetype_id": "IN-17",
    "era": "FUTURE",
    "era_window": "2026 - 2035+",
    "title": "Autonomous Zero-Trust SBOM & Supply-Chain Patch Subscriptions",
    "settlement_rail": "Annual enterprise security licensing + continuous CI attestation",
    "value_exchanged": "Cryptographic Merkle/HMAC proof blocking supply-chain tampering",
    "unit_economics_lever": "Compliance urgency + zero marginal validation cost per repo",
    "working_capital_cycle_days": 10,
    "typical_gross_margin_band_pct": "82% - 94%",
    "automation_readiness_pct": 91,
    "daily_repeatability_score": 89,
    "speculative_guarantee": false,
    "script_slug": "autonomous_sbom_security"
}


def simulate_daily_target(*, target_daily_net_inr: float = 5000.0, gross_margin_pct: float = 75.0) -> dict:
    """Compute required daily gross billings and working-capital buffer strictly in SANDBOX mode."""
    if target_daily_net_inr <= 0.0:
        raise ValueError("target_daily_net_inr must be strictly positive")
    margin = max(0.05, min(0.98, gross_margin_pct / 100.0))
    required_daily_gross = round(target_daily_net_inr / margin, 2)
    wc_buffer_inr = round(required_daily_gross * 10, 2)
    return {
        "archetype_id": "IN-17",
        "script_slug": "autonomous_sbom_security",
        "era": "FUTURE",
        "mode": "SANDBOX_SIMULATION",
        "real_settled_revenue_inr": 0.0,
        "target_daily_net_inr": round(target_daily_net_inr, 2),
        "required_daily_gross_inr": required_daily_gross,
        "working_capital_cycle_days": 10,
        "working_capital_buffer_inr": wc_buffer_inr,
        "automation_readiness_pct": 91,
        "speculative_guarantee": False,
    }


if __name__ == "__main__":
    target = float(sys.argv[1]) if len(sys.argv) > 1 else 5000.0
    print(json.dumps(simulate_daily_target(target_daily_net_inr=target), indent=2))
