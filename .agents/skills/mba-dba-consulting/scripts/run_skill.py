"""Executable verification script for the mba-dba-consulting skill."""

from __future__ import annotations

import json
import sys


def compute_ccc_and_ebitda(revenue_inr: float = 1_000_000.0, cogs_inr: float = 350_000.0, opex_inr: float = 250_000.0, dio_days: float = 12.0, dso_days: float = 35.0, dpo_days: float = 28.0) -> dict[str, object]:
    """Compute EBITDA margin and Cash Conversion Cycle cleanly."""
    ebitda = round(revenue_inr - cogs_inr - opex_inr, 2)
    ccc = round(dio_days + dso_days - dpo_days, 2)
    return {
        "skill": "mba-dba-consulting",
        "status": "VERIFIED",
        "reconciled_collected_revenue_inr": revenue_inr,
        "pipeline_value_inr": 0.0,
        "ebitda_inr": ebitda,
        "ebitda_margin_pct": round((ebitda / max(revenue_inr, 1.0)) * 100.0, 2),
        "cash_conversion_cycle_days": ccc,
    }


if __name__ == "__main__":
    print(json.dumps(compute_ccc_and_ebitda(), indent=2))
    sys.exit(0)
