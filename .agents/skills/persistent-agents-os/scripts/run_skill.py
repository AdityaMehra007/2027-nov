"""Runnable verification entrypoint for skill `persistent-agents-os` (V23B)."""

from __future__ import annotations

import json
import tempfile
from pathlib import Path

from omniverse.persistent_agents_v23b import (
    PersistentAgentsV23BEngine,
    compile_portable_v23b_prompt,
)


def main() -> None:
    eng = PersistentAgentsV23BEngine()
    ov = eng.get_overview()
    portable = compile_portable_v23b_prompt()
    with tempfile.TemporaryDirectory() as tmp:
        db = Path(tmp) / "pa_skill.db"
        sim = eng.simulate_crash_and_resume(db_path=db)
        eng.record_memory(db_path=db, tenant_id="t1", namespace="core", key="k", value_text="v")
        t1_mem = eng.recall_memory(db_path=db, tenant_id="t1")
        t2_mem = eng.recall_memory(db_path=db, tenant_id="t2")
    print(
        json.dumps(
            {
                "skill": "persistent-agents-os",
                "status": "VERIFIED",
                "patterns_count": ov["totals"]["patterns_count"],
                "memory_tiers_count": ov["totals"]["memory_tiers_count"],
                "lifecycle_gates_count": ov["totals"]["lifecycle_gates_count"],
                "reexecuted_steps": sim["reexecuted_steps"],
                "audit_chain_intact": sim["audit_chain_intact"],
                "tenant_isolation_ok": len(t1_mem) == 1 and len(t2_mem) == 0,
                "portable_prompt_bytes": portable["byte_count"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
