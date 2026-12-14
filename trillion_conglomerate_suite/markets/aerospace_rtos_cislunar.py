"""Global Market Unit Economics MK-18: Deterministic RTOS & Satellite Telemetry Ops."""

from __future__ import annotations

import json

MARKET = {
    "market_id": "MK-18",
    "slug": "aerospace_rtos_cislunar",
    "market_name": "Deterministic RTOS & Satellite Telemetry Ops",
    "buyer_persona": "Aerospace, Defense Contractors, Robotics",
    "unit_label": "Fleet Channel/mo",
    "cost_price_usd": 980.0,
    "selling_price_usd": 6500.0,
    "contribution_margin_pct": 84.92,
    "cac_usd": 10500.0,
    "ltv_usd": 130000.0,
    "ltv_to_cac_ratio": 12.38,
    "payback_months": 1.9,
    "theoretical_steady_state_units_yr": 45000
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
