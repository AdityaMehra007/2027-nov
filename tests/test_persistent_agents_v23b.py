"""Red-Green TDD Suite: PROJECT OMEGA V23B — Patterns for Building Persistent Agents OS."""

from __future__ import annotations

import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_v23b_universe_invariants() -> None:
    from omniverse.persistent_agents_v23b import (
        LIFECYCLE_GATES_6,
        MEMORY_TIERS_6,
        PERSISTENT_AGENT_PATTERNS_12,
        list_persistent_agents_universe,
    )

    assert len(PERSISTENT_AGENT_PATTERNS_12) == 12
    assert len(MEMORY_TIERS_6) == 6
    assert len(LIFECYCLE_GATES_6) == 6
    uni = list_persistent_agents_universe()
    assert uni["invariants"]["wal_checkpointing_required"] is True
    assert uni["invariants"]["idempotency_fencing_required"] is True
    assert uni["invariants"]["settled_vs_pipeline_enforced"] is True


def test_v23b_crash_resume_idempotency_and_tenant_memory(tmp_path: Path) -> None:
    from omniverse.persistent_agents_v23b import PersistentAgentsV23BEngine

    eng = PersistentAgentsV23BEngine(repo_root=REPO_ROOT)
    db = tmp_path / "pa.db"

    with pytest.raises(ValueError):
        eng.simulate_crash_and_resume(db_path=db, crash_after_step=0, total_steps=4)

    sim = eng.simulate_crash_and_resume(db_path=db, run_id="r1", tenant_id="alpha", crash_after_step=2, total_steps=5)
    assert sim["status"] == "COMPLETED_AFTER_RESUME"
    assert sim["phase1_executed"] == 2
    assert sim["resumed_executed"] == 3
    assert sim["reexecuted_steps"] == 0
    assert sim["audit_chain_intact"] is True

    eng.record_memory(db_path=db, tenant_id="alpha", namespace="prefs", key="mode", value_text="strict")
    eng.record_memory(db_path=db, tenant_id="beta", namespace="prefs", key="mode", value_text="other")
    alpha = eng.recall_memory(db_path=db, tenant_id="alpha", namespace="prefs")
    assert len(alpha) == 1 and alpha[0]["value_text"] == "strict"


def test_v23b_build_everything_and_prompts_exceed_v22b(tmp_path: Path) -> None:
    from omniverse.persistent_agents_v23b import (
        PersistentAgentsV23BEngine,
        export_v23b_prompt_pack,
    )

    man = PersistentAgentsV23BEngine(repo_root=REPO_ROOT).build_everything(output_dir=tmp_path / "suite")
    assert man["status"] == "PERSISTENT_AGENTS_V23B_COMPLETE"
    assert man["patterns_count"] == 12
    assert man["reexecuted_steps"] == 0
    assert man["audit_chain_intact"] is True

    pack = export_v23b_prompt_pack(repo_root=tmp_path / "p_out")
    assert pack["markdown_bytes"] > pack["v22b_md_bytes"]
    assert pack["xml_bytes"] > pack["v22b_xml_bytes"]
    assert pack["xml_well_formed"] is True
    xml_path = tmp_path / "p_out" / "prompts" / "OMNIVERSE_V23B_PERSISTENT_AGENTS_PROMPT.xml"
    ET.fromstring(xml_path.read_text(encoding="utf-8"))


def test_v23b_fastapi_routes_and_skill_runner() -> None:
    from omniverse.api.app import create_app

    client = TestClient(create_app())
    assert client.get("/persistent-agents").status_code == 200
    assert client.get("/api/v1/persistent-agents/overview").status_code == 200
    assert client.get("/api/v1/persistent-agents/patterns").status_code == 200
    r_sim = client.post("/api/v1/persistent-agents/simulate-crash-resume")
    assert r_sim.status_code == 200
    assert r_sim.json()["reexecuted_steps"] == 0
    assert r_sim.json()["audit_chain_intact"] is True

    proc = subprocess.run(
        [sys.executable, "-u", ".agents/skills/persistent-agents-os/scripts/run_skill.py"],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
        timeout=60,
        check=False,
    )
    assert proc.returncode == 0
    out = json.loads(proc.stdout)
    assert out["status"] == "VERIFIED"
    assert out["reexecuted_steps"] == 0
    assert out["tenant_isolation_ok"] is True
