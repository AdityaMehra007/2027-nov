"""World-Improvement Civic Mission WM-03: Population-Scale Welfare & DPI Settlement Conservation."""

from __future__ import annotations

import json

MISSION = {
    "mission_id": "WM-03",
    "slug": "public_dpi_zero_leak_clearing",
    "mission_name": "Population-Scale Welfare & DPI Settlement Conservation",
    "humanitarian_focus": "Financial Inclusion",
    "system_integration": "IISc / IIT Bombay Double-Entry Settlement",
    "verifiable_metric": "sum(debits) == sum(credits) with 0 leakage",
    "ethical_guardrail": "Reconciled Collected Revenue strictly separated from quotes"
}


def mission_brief() -> dict[str, object]:
    """Return verified defensive/civic mission contract."""
    return {"mission_id": MISSION["mission_id"], "humanitarian_focus": MISSION["humanitarian_focus"], "ethical_guardrail": MISSION["ethical_guardrail"]}


if __name__ == "__main__":
    print(json.dumps(mission_brief(), indent=2))
