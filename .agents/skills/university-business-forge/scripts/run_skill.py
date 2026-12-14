"""Executable verification runner for the university-business-forge V9B skill."""

from __future__ import annotations

import json
import sys
from pathlib import Path


def main() -> int:
    repo_root = Path(__file__).resolve().parents[4]
    if str(repo_root / "src") not in sys.path:
        sys.path.insert(0, str(repo_root / "src"))
    from omniverse.university_business.runnable_kernels import UniversityBusinessEngine

    res = UniversityBusinessEngine(repo_root=repo_root).run_flagship_university_kernels(hitl_approved=False)
    print(
        json.dumps(
            {
                "skill": "university-business-forge",
                "status": "VERIFIED" if res["flagship_kernels_verified"] else "FAILED",
                "flagship_kernels_verified": res["flagship_kernels_verified"],
                "mit_verified": res["mit_rsa_and_grid"]["rsa_signature_roundtrip_verified"],
                "stanford_verified": res["stanford_flash_attention_and_router"]["exact_attention_match"],
                "harvard_verified": res["harvard_black_litterman_and_governance"]["weights_sum_to_one"],
                "projected_pipeline_annual_usd": res["accounting"]["projected_pipeline_annual_usd"],
                "reconciled_collected_revenue_inr": res["accounting"]["reconciled_collected_revenue_inr"],
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
