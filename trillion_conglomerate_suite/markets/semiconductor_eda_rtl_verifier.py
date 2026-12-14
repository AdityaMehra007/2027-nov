"""Global Market Unit Economics MK-10: RISC-V, SystemVerilog RTL & Formal Verification."""

from __future__ import annotations

import json

MARKET = {
    "market_id": "MK-10",
    "slug": "semiconductor_eda_rtl_verifier",
    "market_name": "RISC-V, SystemVerilog RTL & Formal Verification",
    "buyer_persona": "Fabless Chip Designers, AI Silicon Teams",
    "unit_label": "RTL Core/mo",
    "cost_price_usd": 850.0,
    "selling_price_usd": 5500.0,
    "contribution_margin_pct": 84.55,
    "cac_usd": 8200.0,
    "ltv_usd": 110000.0,
    "ltv_to_cac_ratio": 13.41,
    "payback_months": 1.7,
    "theoretical_steady_state_units_yr": 65000
}


def simulate_unit_margin(units: int = 10) -> dict[str, object]:
    """Compute COGS vs selling price keeping settled cash strictly isolated."""
    rev = round(units * float(MARKET['selling_price_usd']), 2)
    cogs = round(units * float(MARKET['cost_price_usd']), 2)
    return {
        "market_id": MARKET["market_id"],
        "market_name": MARKET["market_name"],
        "pipeline_monthly_revenue_usd": rev,
        "monthly_cogs_usd": cogs,
        "monthly_gross_profit_usd": round(rev - cogs, 2),
        "reconciled_collected_revenue_inr": 0.0,
        "settled_vs_pipeline_enforced": True,
    }


if __name__ == "__main__":
    print(json.dumps(simulate_unit_margin(), indent=2))
