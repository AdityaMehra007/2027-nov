"""One-command launcher and snapshot exporter for OMNIVERSE World Empire."""

from __future__ import annotations

import argparse
import hashlib
import json
from dataclasses import asdict
from decimal import Decimal
from pathlib import Path

from omniverse.global_money.industries_empire import GlobalIndustriesEngine
from omniverse.global_money.world_gdp_moneyflow import (
    AccountingEntry,
    DoubleEntryLedger,
    WorldGDPMoneyFlowEngine,
)


def export_world_empire_snapshot(output_dir: Path) -> dict:
    """Export unified World GDP, 12 Industries, and Double-Entry Ledger snapshot."""
    output_dir.mkdir(parents=True, exist_ok=True)
    gdp_engine = WorldGDPMoneyFlowEngine()
    ind_engine = GlobalIndustriesEngine()
    ledger = DoubleEntryLedger()
    ledger.post_balanced_transaction(
        txn_id="WORLD-PIPE-001",
        description="Theoretical multi-industry pipeline baseline (unsettled)",
        debits=[AccountingEntry("Accounts Receivable", "ASSET", Decimal("100000.00"))],
        credits=[AccountingEntry("Deferred Pipeline Revenue", "LIABILITY", Decimal("100000.00"))],
        is_settled_cash=False,
    )

    gdp = gdp_engine.compute_world_gdp_summary()
    ind = ind_engine.build_portfolio_summary()
    tb = ledger.trial_balance()

    snapshot = {
        "total_world_gdp_usd_t": str(gdp["total_world_gdp_usd_t"]),
        "global_money_velocity": str(gdp["global_money_velocity"]),
        "industry_count": ind["industry_count"],
        "total_theoretical_tam_usd_b": str(ind["total_theoretical_tam_usd_b"]),
        "model_classification": ind["model_classification"],
        "reconciled_collected_revenue_usd": str(tb["reconciled_collected_revenue"]),
        "pipeline_value_usd": str(tb["pipeline_value"]),
        "ledger_balanced": tb["balanced"],
        "gate_status": ind["gate_status"],
        "blocs": [
            {k: str(v) if isinstance(v, Decimal) else v for k, v in asdict(b).items()}
            for b in gdp["blocs"]
        ],
        "industries": [
            {
                **{k: str(v) if isinstance(v, Decimal) else v for k, v in asdict(i).items()},
                "tier": i.tier.value,
            }
            for i in ind["industries"]
        ],
    }
    raw = json.dumps(snapshot, indent=2, sort_keys=True)
    sha256 = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    snapshot["snapshot_sha256"] = sha256

    out_path = output_dir / "WORLD_EMPIRE_SNAPSHOT.json"
    out_path.write_text(json.dumps(snapshot, indent=2), encoding="utf-8")
    return {"path": str(out_path), "sha256": sha256, "snapshot": snapshot}


def main() -> None:
    parser = argparse.ArgumentParser(description="OMNIVERSE World Empire Snapshot & Server Launcher")
    parser.add_argument("--output-dir", default="dist/world_empire_master", help="Output directory")
    parser.add_argument("--serve", action="store_true", help="Start uvicorn server on 127.0.0.1:8091")
    args = parser.parse_args()

    res = export_world_empire_snapshot(Path(args.output_dir))
    snap = res["snapshot"]
    print(f"[WORLD EMPIRE] Snapshot: {res['path']}")
    print(f"[WORLD EMPIRE] SHA-256 : {res['sha256']}")
    print(
        f"[WORLD EMPIRE] GDP=${snap['total_world_gdp_usd_t']}T | "
        f"Industries={snap['industry_count']} | TAM=${snap['total_theoretical_tam_usd_b']}B | "
        f"Settled=${snap['reconciled_collected_revenue_usd']} | Gate={snap['gate_status']}"
    )

    if args.serve:
        import uvicorn

        uvicorn.run("omniverse.api.app:app", host="127.0.0.1", port=8091, reload=False)


if __name__ == "__main__":
    main()
