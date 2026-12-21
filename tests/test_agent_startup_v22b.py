"""Red-Green TDD Suite: PROJECT OMEGA V22B — Agent-First Startup & Gemini Autonomous Workforce OS."""

from __future__ import annotations

import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_v22b_universe_invariants() -> None:
    from omniverse.agent_startup_v22b import (
        DEPLOYMENT_PLAYBOOKS_8,
        GEMINI_WORKFORCE_ROLES_12,
        STARTUP_DEPARTMENTS_10,
        list_agent_first_startup_universe,
    )

    assert len(STARTUP_DEPARTMENTS_10) == 10
    assert len(GEMINI_WORKFORCE_ROLES_12) == 12
    assert len(DEPLOYMENT_PLAYBOOKS_8) == 8
    uni = list_agent_first_startup_universe()
    assert uni["totals"]["model_tier_counts"]["PLANNER"] >= 1
    assert uni["totals"]["model_tier_counts"]["EXECUTOR"] >= 1
    assert uni["totals"]["model_tier_counts"]["VERIFIER"] >= 1
    assert uni["invariants"]["settled_vs_pipeline_enforced"] is True
    assert uni["invariants"]["security_governor_hitl_required"] is True
    assert uni["invariants"]["live_external_actions_allowed"] is False


def test_v22b_plan_simulation_hash_chain_and_hitl(tmp_path: Path) -> None:
    from omniverse.agent_startup_v22b import AgentFirstStartupV22BEngine

    eng = AgentFirstStartupV22BEngine(repo_root=REPO_ROOT)
    with pytest.raises(ValueError):
        eng.plan_workforce(monthly_token_usd_budget=0.0)
    with pytest.raises(ValueError):
        eng.plan_workforce(target_active_clients=-1)

    plan = eng.plan_workforce(startup_name="Gemini Labs", monthly_token_usd_budget=1000.0, target_active_clients=8)
    assert plan["mode"] == "SANDBOX_SIMULATION_ONLY"
    assert plan["accounting"]["real_settled_revenue_inr"] == 0.0
    assert plan["accounting"]["guaranteed_returns_offered"] is False
    assert plan["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert plan["security_governor"]["live_external_actions_allowed"] is False

    db = tmp_path / "wf.db"
    s1 = eng.simulate_workforce_day(db_path=db, startup_name="Gemini Labs")
    s2 = eng.simulate_workforce_day(db_path=db, startup_name="Gemini Labs")
    assert s1["hash_chain_intact"] is True
    assert s2["hash_chain_intact"] is True
    assert s2["prev_hash"] == s1["entry_hash"]
    assert s2["live_external_actions_executed"] == 0


def test_v22b_build_everything_and_prompts_exceed_v21b(tmp_path: Path) -> None:
    from omniverse.agent_startup_v22b import (
        AgentFirstStartupV22BEngine,
        export_v22b_prompt_pack,
    )

    man = AgentFirstStartupV22BEngine(repo_root=REPO_ROOT).build_everything(output_dir=tmp_path / "suite")
    assert man["status"] == "AGENT_STARTUP_V22B_COMPLETE"
    assert man["departments_count"] == 10
    assert man["roles_count"] == 12
    assert man["playbooks_count"] == 8
    assert man["hash_chain_intact"] is True
    assert man["real_settled_revenue_inr"] == 0.0

    pack = export_v22b_prompt_pack(repo_root=tmp_path / "p_out")
    assert pack["markdown_bytes"] > pack["v21b_md_bytes"]
    assert pack["xml_bytes"] > pack["v21b_xml_bytes"]
    assert pack["xml_well_formed"] is True
    xml_path = tmp_path / "p_out" / "prompts" / "OMNIVERSE_V22B_AGENT_STARTUP_PROMPT.xml"
    ET.fromstring(xml_path.read_text(encoding="utf-8"))


def test_v22b_fastapi_routes_and_skill_runner() -> None:
    from omniverse.api.app import create_app

    client = TestClient(create_app())
    assert client.get("/agent-startup").status_code == 200
    assert client.get("/api/v1/agent-startup/overview").status_code == 200
    assert client.get("/api/v1/agent-startup/universe").status_code == 200
    r_plan = client.get("/api/v1/agent-startup/plan?startup_name=Test&monthly_token_usd_budget=400&target_active_clients=4")
    assert r_plan.status_code == 200
    assert r_plan.json()["security_governor"]["status"] == "GATED_PENDING_APPROVAL"

    proc = subprocess.run(
        [sys.executable, "-u", ".agents/skills/agent-first-startup-os/scripts/run_skill.py"],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
        timeout=60,
        check=False,
    )
    assert proc.returncode == 0
    payload = json.loads(proc.stdout)
    assert payload["status"] == "VERIFIED"
    assert payload["simulation_hash_chain"] is True
