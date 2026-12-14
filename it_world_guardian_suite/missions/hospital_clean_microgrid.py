"""World-Improvement Civic Mission WM-02: Hospital & Rural Clinic Clean-Power Microgrid Optimizer."""

from __future__ import annotations

import json

MISSION = {
    "mission_id": "WM-02",
    "slug": "hospital_clean_microgrid",
    "mission_name": "Hospital & Rural Clinic Clean-Power Microgrid Optimizer",
    "humanitarian_focus": "Healthcare Energy Continuity",
    "system_integration": "MIT Economic Dispatch Kernel + Battery Reserve",
    "verifiable_metric": "Minimized generation USD keeping clean/emergency reserve online",
    "ethical_guardrail": "Zero unverified automated grid switching without operator check"
}


def mission_brief() -> dict[str, object]:
    """Return verified defensive/civic mission contract."""
    return {"mission_id": MISSION["mission_id"], "humanitarian_focus": MISSION["humanitarian_focus"], "ethical_guardrail": MISSION["ethical_guardrail"]}


if __name__ == "__main__":
    print(json.dumps(mission_brief(), indent=2))
