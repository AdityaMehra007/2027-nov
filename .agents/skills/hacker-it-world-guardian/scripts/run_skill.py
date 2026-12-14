"""Executable verification script for Skill #34: hacker-it-world-guardian (PROJECT OMEGA V11B)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
SRC_ROOT = REPO_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))


def main() -> None:
    from omniverse.it_world_guardian.engine import ITWorldGuardianEngine
    from omniverse.it_world_guardian.prompt_compiler import (
        compile_standalone_portable_guardian_prompt,
    )

    eng = ITWorldGuardianEngine(repo_root=REPO_ROOT)
    blocked = eng.evaluate_ethical_guard("Deploy malware and ransomware")
    live = eng.run_world_improvement_missions(hitl_approved=False)
    portable = compile_standalone_portable_guardian_prompt(repo_root=REPO_ROOT)

    assert blocked["allowed"] is False
    assert live["sbom_attestation"]["valid_attestation_verified"] is True
    assert live["sbom_attestation"]["tamper_detected"] is True
    assert live["aether_civic_hazards_evaluated"] >= 4
    assert live["ast_firewall_verified"] is True
    assert live["sql_injection_blocked"] is True
    assert live["accounting"]["reconciled_collected_revenue_inr"] == 0.0
    assert live["security_governor"]["status"] == "GATED_PENDING_APPROVAL"
    assert portable["byte_count"] >= 12_000

    print(
        json.dumps(
            {
                "skill": "hacker-it-world-guardian",
                "status": "VERIFIED",
                "offensive_blocked": not blocked["allowed"],
                "tamper_detected": live["sbom_attestation"]["tamper_detected"],
                "aether_cities": live["aether_civic_hazards_evaluated"],
                "dev_universe_nodes": live["dev_universe_security_nodes"],
                "portable_prompt_bytes": portable["byte_count"],
                "hitl_gate": live["security_governor"]["status"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
