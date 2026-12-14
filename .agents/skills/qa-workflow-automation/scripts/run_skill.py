"""Executable verification script for Skill #36: qa-workflow-automation (PROJECT OMEGA V13B)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
SRC_ROOT = REPO_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))


def main() -> None:
    from omniverse.qa_workflow_os.prompt_compiler import (
        compile_standalone_portable_qa_workflow_prompt,
    )
    from omniverse.qa_workflow_os.workflow_engine import QAWorkflowAutomationOS

    eng = QAWorkflowAutomationOS(repo_root=REPO_ROOT)
    ov = eng.get_overview()
    hits = eng.search_qa("MIT Stanford FlashAttention", limit=5)
    work = eng.do_all_work(hitl_approved=False)
    portable = compile_standalone_portable_qa_workflow_prompt(repo_root=REPO_ROOT)

    assert ov["totals"]["qa_count"] == 1000
    assert ov["totals"]["workflows_count"] == 100
    assert len(hits) >= 1
    assert work["dlq_count"] == 0
    assert work["accounting"]["reconciled_collected_revenue_inr"] == 0.0
    assert work["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert portable["byte_count"] >= 15_000

    print(
        json.dumps(
            {
                "skill": "qa-workflow-automation",
                "status": "VERIFIED",
                "qa_count": ov["totals"]["qa_count"],
                "workflows_executed": work["workflows_executed_count"],
                "dlq_count": work["dlq_count"],
                "fts5_hits": len(hits),
                "portable_prompt_bytes": portable["byte_count"],
                "hitl_gate": work["security_governor"]["status"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
