"""Executable verification script for Skill #33: vibe-coding-forge (PROJECT OMEGA V10B)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
SRC_ROOT = REPO_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))


def main() -> None:
    from omniverse.vibe_coding.engine import VibeCodingEngine
    from omniverse.vibe_coding.prompt_compiler import (
        compile_standalone_portable_vibe_prompt,
    )

    eng = VibeCodingEngine(repo_root=REPO_ROOT)
    bad = eng.audit_vibe_code("eval('1')\ntry:\n    pass\nexcept:\n    pass\n")
    good = eng.audit_vibe_code('"""Clean."""\ndef ping() -> str:\n    """Return pong."""\n    return "pong"\n')
    bp = eng.compile_vibe_blueprint("Build a B2B payment API with email notifications", hitl_approved=False)
    portable = compile_standalone_portable_vibe_prompt(repo_root=REPO_ROOT)

    assert bad["status"] == "REJECTED_UNSAFE_VIBE"
    assert good["status"] == "VERIFIED_CLEAN_VIBE"
    assert bp["accounting"]["settled_vs_pipeline_enforced"] is True
    assert bp["accounting"]["reconciled_collected_revenue_inr"] == 0.0
    assert bp["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert portable["byte_count"] >= 12_000

    print(
        json.dumps(
            {
                "skill": "vibe-coding-forge",
                "status": "VERIFIED",
                "unsafe_vibe_rejected": bad["status"] == "REJECTED_UNSAFE_VIBE",
                "clean_vibe_score": good["vibe_safety_score"],
                "portable_prompt_bytes": portable["byte_count"],
                "hitl_gate": bp["security_governor"]["status"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
