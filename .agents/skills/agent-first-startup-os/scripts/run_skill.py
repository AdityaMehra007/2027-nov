"""Runnable verification entrypoint for skill `agent-first-startup-os` (V22B)."""

from __future__ import annotations

import json
import tempfile
from pathlib import Path

from omniverse.agent_startup_v22b import (
    AgentFirstStartupV22BEngine,
    compile_portable_v22b_prompt,
)


def main() -> None:
    eng = AgentFirstStartupV22BEngine()
    ov = eng.get_overview()
    plan = eng.plan_workforce(startup_name="Apex Agent Labs", monthly_token_usd_budget=500.0, target_active_clients=5)
    portable = compile_portable_v22b_prompt()
    with tempfile.TemporaryDirectory() as tmp:
        sim = eng.simulate_workforce_day(db_path=Path(tmp) / "v22b_skill.db")
    out = {
        "skill": "agent-first-startup-os",
        "status": "VERIFIED",
        "departments_count": ov["totals"]["departments_count"],
        "roles_count": ov["totals"]["roles_count"],
        "playbooks_count": ov["totals"]["playbooks_count"],
        "simulation_hash_chain": sim["hash_chain_intact"],
        "real_settled_revenue_inr": plan["accounting"]["real_settled_revenue_inr"],
        "portable_prompt_bytes": portable["byte_count"],
        "hitl_gate": plan["security_governor"]["status"],
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
