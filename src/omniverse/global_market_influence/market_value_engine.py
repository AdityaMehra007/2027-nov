"""Practical Global Market Calculator, Client ROI Proposal Forge, Macro Shock Tester & War Room."""

from __future__ import annotations

import datetime as dt
import hashlib
import html
import json
import sqlite3
from pathlib import Path
from typing import Any

from omniverse.core.security import ActionType, ApprovalStatus, SecurityGovernor
from omniverse.global_market_influence.influence_graph import (
    GLOBAL_INFLUENCE_LEVERS_12,
    INFLUENCE_CHANNELS_8,
    score_global_leverage,
)
from omniverse.megacorp.governments_markets import GLOBAL_JURISDICTIONS
from omniverse.modules.markets.engine import MultiMarketEngine

REPO_ROOT = Path(__file__).resolve().parents[3]

_FX_TO_INR = {
    "USD": 84.10,
    "EUR": 89.20,
    "GBP": 106.50,
    "SGD": 62.80,
    "AED": 22.90,
    "INR": 1.0,
}


class MarketValueEngine:
    """Practical engine translating global macro & influence dynamics into usable pricing, ROI & SOW tools."""

    def __init__(self, repo_root: Path | None = None) -> None:
        self.repo_root = (repo_root or REPO_ROOT).resolve()
        self.market_engine = MultiMarketEngine()

    def get_overview(self) -> dict[str, Any]:
        quotes = [q.model_dump() for q in self.market_engine.get_global_overview()]
        return {
            "version": "V8,000,000,000.0-GLOBAL-INFLUENCE-MARKET-VALUE-OMNIVERSE",
            "status": "MARKET_INFLUENCE_V8B_READY",
            "generated_at_utc": dt.datetime.now(dt.UTC).isoformat(),
            "totals": {
                "influence_levers_count": len(GLOBAL_INFLUENCE_LEVERS_12),
                "distribution_channels_count": len(INFLUENCE_CHANNELS_8),
                "market_quotes_count": len(quotes),
                "jurisdictions_count": len(GLOBAL_JURISDICTIONS),
            },
            "influence_levers": [l.to_dict() for l in GLOBAL_INFLUENCE_LEVERS_12],
            "distribution_channels": [c.to_dict() for c in INFLUENCE_CHANNELS_8],
            "market_quotes": quotes,
            "jurisdictions": sorted(GLOBAL_JURISDICTIONS.keys()),
        }

    def price_cross_border_offer(
        self,
        *,
        client_currency: str = "USD",
        monthly_fee_foreign: float = 3_500.0,
        setup_fee_foreign: float = 2_500.0,
        india_delivery_cost_inr: float = 65_000.0,
        fx_fee_pct: float = 2.25,
        gst_lut_export: bool = True,
    ) -> dict[str, Any]:
        """Compute cross-border offer pricing, net INR realization & keep quotes strictly in Pipeline Value."""
        cur = client_currency.strip().upper()
        fx = _FX_TO_INR.get(cur, 84.10)
        is_export = cur != "INR"
        gst_pct = 0.0 if (is_export and gst_lut_export) else 18.0

        month1_foreign = monthly_fee_foreign + setup_fee_foreign
        gross_month1_inr = round(month1_foreign * fx, 2)
        fx_spread_inr = round(gross_month1_inr * (fx_fee_pct / 100.0) if is_export else 0.0, 2)
        net_realizable_inr = round(gross_month1_inr - fx_spread_inr, 2)
        net_profit_inr = round(net_realizable_inr - india_delivery_cost_inr, 2)
        net_margin_pct = round((net_profit_inr / max(net_realizable_inr, 1.0)) * 100.0, 2)

        return {
            "client_currency": cur,
            "fx_rate_to_inr": fx,
            "gst_rate_pct": gst_pct,
            "gst_lut_applied": bool(is_export and gst_lut_export),
            "monthly_fee_foreign": round(monthly_fee_foreign, 2),
            "setup_fee_foreign": round(setup_fee_foreign, 2),
            "gross_month1_quote_inr": gross_month1_inr,
            "fx_gateway_fee_inr": fx_spread_inr,
            "net_realizable_month1_inr": net_realizable_inr,
            "india_delivery_cost_inr": round(india_delivery_cost_inr, 2),
            "estimated_month1_net_inr": net_profit_inr,
            "net_margin_pct": net_margin_pct,
            "pipeline_quote_only": True,
            "reconciled_collected_revenue_inr": 0.0,
            "pipeline_value_inr": gross_month1_inr,
        }

    def build_roi_proposal_pack(
        self,
        *,
        client_name: str = "Northwind Logistics US",
        bottleneck: str = "Manual multi-vendor invoice reconciliation",
        hours_saved_per_week: float = 25.0,
        loaded_hourly_cost_usd: float = 65.0,
        monthly_retainer_usd: float = 3_000.0,
        setup_fee_usd: float = 2_000.0,
        hitl_approved: bool = False,
    ) -> dict[str, Any]:
        """Generate a quantitative Client ROI & Payback proposal gated by SecurityGovernor HITL."""
        annual_savings_usd = round(hours_saved_per_week * 52.0 * loaded_hourly_cost_usd, 2)
        year1_fee_usd = round(setup_fee_usd + (12.0 * monthly_retainer_usd), 2)
        roi_mult = round(annual_savings_usd / max(year1_fee_usd, 1.0), 2)
        monthly_savings_usd = round(annual_savings_usd / 12.0, 2)
        upfront_plus_m1 = setup_fee_usd + monthly_retainer_usd
        payback_days = round((upfront_plus_m1 / max(monthly_savings_usd / 30.0, 1.0)), 1)

        pipeline_inr = round(upfront_plus_m1 * _FX_TO_INR["USD"], 2)
        governor = SecurityGovernor(strict_mode=True)
        act_status = governor.check_action(
            ActionType.OUTBOUND_COMMUNICATION,
            {"client": client_name, "proposal_value_usd": upfront_plus_m1},
        )
        requires_gate = act_status != ApprovalStatus.APPROVED and not hitl_approved
        approval_id = (
            governor.request_approval(
                ActionType.OUTBOUND_COMMUNICATION,
                {"client": client_name, "bottleneck": bottleneck, "quote_usd": upfront_plus_m1},
            )
            if requires_gate
            else "APPROVED_MANUALLY"
        )

        proposal_md = "\n".join(
            [
                f"# Executive Value Proposal — {client_name}",
                "",
                f"- **Target Bottleneck:** {bottleneck}",
                f"- **Estimated Annual Client Savings:** USD {annual_savings_usd:,.2f}/yr (`{hours_saved_per_week}` hrs/week @ USD {loaded_hourly_cost_usd}/hr)",
                f"- **14-Day Pilot Setup + Monthly Retainer:** USD {setup_fee_usd:,.2f} setup + USD {monthly_retainer_usd:,.2f}/mo",
                f"- **Year-1 Net ROI Multiple:** `{roi_mult}x` | **Estimated Payback:** `{payback_days}` days",
                f"- **Accounting Rule:** Drafted quote held in Pipeline Value (`INR {pipeline_inr:,.2f}`); settled cash remains `INR 0.00` until settlement confirmation.",
                f"- **Outreach Dispatch Gate:** `{'GATED_PENDING_APPROVAL' if requires_gate else 'APPROVED'}` (`{approval_id}`)",
            ]
        )

        return {
            "client_name": client_name,
            "bottleneck": bottleneck,
            "client_annual_gross_savings_usd": annual_savings_usd,
            "year1_total_fee_usd": year1_fee_usd,
            "client_roi_multiple": roi_mult,
            "payback_days": payback_days,
            "proposal_markdown": proposal_md,
            "accounting": {
                "settled_vs_pipeline_enforced": True,
                "reconciled_collected_revenue_inr": 0.0,
                "pipeline_value_inr": pipeline_inr,
            },
            "security_governor": {
                "status": "GATED_PENDING_APPROVAL" if requires_gate else "APPROVED",
                "outbound_send_allowed": not requires_gate,
                "approval_id": approval_id,
            },
        }

    def evaluate_market_regime_and_shocks(
        self,
        *,
        monthly_burn_inr: float = 120_000.0,
        cash_reserve_inr: float = 1_200_000.0,
        fx_shock_pct: float = -6.0,
        dso_days: int = 60,
        inflation_cpi_pct: float = 6.5,
        repo_rate_pct: float = 6.75,
        gdp_growth_pct: float = 4.8,
    ) -> dict[str, Any]:
        """Evaluate macroeconomic regime plus FX and Days-Sales-Outstanding working capital stress."""
        macro = self.market_engine.assess_macro_environment(
            inflation_cpi_pct=inflation_cpi_pct,
            repo_rate_pct=repo_rate_pct,
            gdp_growth_pct=gdp_growth_pct,
        )
        dso_working_capital_drag = round((max(dso_days - 30, 0) / 30.0) * monthly_burn_inr, 2)
        fx_drag_multiplier = 1.0 + max(0.0, -fx_shock_pct) / 100.0
        effective_monthly_burn = round(monthly_burn_inr * fx_drag_multiplier, 2)
        usable_cash = max(0.0, cash_reserve_inr - dso_working_capital_drag)
        stressed_runway_months = round(usable_cash / max(effective_monthly_burn, 1.0), 2)
        recommended_buffer = round((effective_monthly_burn * 6.0) + dso_working_capital_drag, 2)

        return {
            "macro_regime": macro.regime,
            "monetary_stance": macro.monetary_stance,
            "strategic_asset_allocation": macro.strategic_asset_allocation,
            "fx_shock_pct": fx_shock_pct,
            "dso_days": dso_days,
            "dso_working_capital_drag_inr": dso_working_capital_drag,
            "effective_monthly_burn_inr": effective_monthly_burn,
            "stressed_runway_months": stressed_runway_months,
            "recommended_min_cash_buffer_inr": recommended_buffer,
            "action_guidance": "Enforce milestone billing (50% upfront) + 0% GST LUT export collection to compress DSO under 21 days.",
        }

    def build_everything(self, *, output_dir: str | Path = "market_influence_suite") -> dict[str, Any]:
        """Materialize practical SQLite DB, offers, client proposal, SOW/export checklist & HTML War Room."""
        out_dir = Path(output_dir)
        if not out_dir.is_absolute():
            out_dir = self.repo_root / out_dir
        out_dir.mkdir(parents=True, exist_ok=True)

        ov = self.get_overview()
        lev = score_global_leverage()
        offers = [
            self.price_cross_border_offer(client_currency=c, monthly_fee_foreign=f, setup_fee_foreign=s)
            for c, f, s in (
                ("USD", 3_500.0, 2_500.0),
                ("EUR", 3_200.0, 2_000.0),
                ("GBP", 2_800.0, 2_000.0),
                ("SGD", 4_500.0, 3_000.0),
                ("AED", 12_000.0, 8_000.0),
            )
        ]
        proposal = self.build_roi_proposal_pack(hitl_approved=False)
        shock = self.evaluate_market_regime_and_shocks()

        db_path = out_dir / "market_influence.db"
        if db_path.exists():
            db_path.unlink()
        with sqlite3.connect(db_path) as conn:
            conn.execute("CREATE TABLE influence_levers (lever_id TEXT PRIMARY KEY, name TEXT, mechanism TEXT, weight_pct REAL)")
            conn.execute("CREATE TABLE distribution_channels (channel_id TEXT PRIMARY KEY, name TEXT, proof_artifact TEXT, target_buyer TEXT)")
            conn.execute("CREATE TABLE cross_border_offers (currency TEXT PRIMARY KEY, gross_inr REAL, net_profit_inr REAL, margin_pct REAL)")

            for lv in ov["influence_levers"]:
                conn.execute("INSERT INTO influence_levers VALUES (?, ?, ?, ?)", (lv["lever_id"], lv["name"], lv["mechanism"], lv["weight_pct"]))
            for ch in ov["distribution_channels"]:
                conn.execute("INSERT INTO distribution_channels VALUES (?, ?, ?, ?)", (ch["channel_id"], ch["name"], ch["proof_artifact"], ch["target_buyer"]))
            for off in offers:
                conn.execute("INSERT INTO cross_border_offers VALUES (?, ?, ?, ?)", (off["client_currency"], off["gross_month1_quote_inr"], off["estimated_month1_net_inr"], off["net_margin_pct"]))

        bp_data = {
            "version": ov["version"],
            "status": "MARKET_INFLUENCE_V8B_COMPLETE",
            "leverage": lev,
            "cross_border_offers": offers,
            "sample_proposal": proposal,
            "shock_stress_test": shock,
            "overview_totals": ov["totals"],
        }
        bp_path = out_dir / "MARKET_INFLUENCE_BLUEPRINT.json"
        bp_path.write_text(json.dumps(bp_data, indent=2, default=str), encoding="utf-8")

        proposal_path = out_dir / "CLIENT_PROPOSAL_SAMPLE.md"
        proposal_path.write_text(proposal["proposal_markdown"], encoding="utf-8")

        sow_path = out_dir / "SOW_AND_EXPORT_INVOICE_CHECKLIST.md"
        sow_text = (
            "# Practical SOW & Cross-Border Export Invoice Checklist (India -> Global)\n\n"
            "1. Define 14-day measurable pilot deliverable & acceptance criteria (no open-ended scope creep).\n"
            "2. Collect 50% upfront milestone before engineering kick-off to prevent DSO working-capital crunch.\n"
            "3. File annual GST Letter of Undertaking (LUT RFD-11) for 0% GST zero-rated service export + obtain FIRC/e-BRC on bank inward remittance.\n"
            "4. Record drafted invoice purely under `Pipeline Value`; credit `Reconciled Collected Revenue` ONLY once bank/gateway settlement clears.\n"
            "5. Route all external emails, payouts, and contract blasts through `SecurityGovernor` HITL confirmation.\n"
        )
        sow_path.write_text(sow_text, encoding="utf-8")

        dossier_path = out_dir / "MARKET_INFLUENCE_DOSSIER.md"
        dossier_path.write_text(
            "\n".join(
                [
                    f"# PROJECT OMEGA {ov['version']} — PRACTICAL MARKET & INFLUENCE DOSSIER",
                    "",
                    f"- **Influence Levers Indexed:** `{ov['totals']['influence_levers_count']}`",
                    f"- **Distribution Channels:** `{ov['totals']['distribution_channels_count']}`",
                    f"- **US Purchasing Leverage Multiple:** `{lev['pricing_power_multiplier']}x` (`Index={lev['leverage_index_100']}/100`)",
                    f"- **Sample Proposal ROI / Payback:** `{proposal['client_roi_multiple']}x` / `{proposal['payback_days']}` days (`Gate={proposal['security_governor']['status']}`)",
                    f"- **Macro Stress Test:** Regime=`{shock['macro_regime']}` | Stressed Runway=`{shock['stressed_runway_months']} mo` | Min Buffer=`INR {shock['recommended_min_cash_buffer_inr']:,.2f}`",
                ]
            ),
            encoding="utf-8",
        )

        html_path = out_dir / "index.html"
        html_path.write_text(render_market_influence_html(bp_data), encoding="utf-8")

        digest = hashlib.sha256(json.dumps(bp_data, sort_keys=True, default=str).encode("utf-8")).hexdigest()
        manifest = {
            "version": ov["version"],
            "status": "MARKET_INFLUENCE_V8B_COMPLETE",
            "db_path": str(db_path),
            "blueprint_path": str(bp_path),
            "dossier_path": str(dossier_path),
            "proposal_path": str(proposal_path),
            "sow_checklist_path": str(sow_path),
            "index_html": str(html_path),
            "totals": ov["totals"],
            "manifest_sha256": digest,
        }
        (out_dir / "MARKET_INFLUENCE_MANIFEST.json").write_text(json.dumps(manifest, indent=2, default=str), encoding="utf-8")
        return manifest


def render_market_influence_html(summary: dict[str, Any] | None = None) -> str:
    """Render interactive Global Influence, Offer Pricer & Client ROI Calculator War Room."""
    eng = MarketValueEngine()
    ov = eng.get_overview()
    data = summary or {
        "cross_border_offers": [eng.price_cross_border_offer(client_currency=c) for c in ("USD", "EUR", "GBP", "SGD")],
        "leverage": score_global_leverage(),
    }
    offer_rows = "\n".join(
        f"<tr><td><code>{html.escape(o['client_currency'])}</code></td><td>{o['fx_rate_to_inr']:.2f}</td>"
        f"<td>INR {o['gross_month1_quote_inr']:,.2f}</td><td>INR {o['estimated_month1_net_inr']:,.2f}</td>"
        f"<td>{o['net_margin_pct']:.1f}%</td><td><code>Pipeline Only</code></td></tr>"
        for o in data.get("cross_border_offers", [])
    )
    lever_rows = "\n".join(
        f"<tr><td><code>{html.escape(l['lever_id'])}</code></td><td><strong>{html.escape(l['name'])}</strong></td>"
        f"<td>{html.escape(l['control_nodes'])}</td><td>{html.escape(l['operator_edge'])}</td></tr>"
        for l in ov["influence_levers"]
    )
    return (
        "<!doctype html><html lang='en'><head><meta charset='utf-8'/>"
        "<title>V8B Global Influence & Practical Market OS</title>"
        "<style>body{background:#020617;color:#e2e8f0;font-family:ui-monospace,monospace;padding:24px;}"
        "h1,h2{color:#38bdf8;}table{width:100%;border-collapse:collapse;margin-top:12px;}th,td{border:1px solid #1e293b;padding:8px;text-align:left;}"
        "th{background:#0f172a;color:#f59e0b;}input,button{padding:8px 12px;margin:4px;border-radius:6px;}button{background:#10b981;color:#020617;border:0;font-weight:bold;cursor:pointer;}</style></head><body>"
        "<h1>PROJECT OMEGA V8B // GLOBAL INFLUENCE &amp; PRACTICAL MARKET VALUE OS</h1>"
        "<p>Cross-Border Offer Pricer · Client ROI &amp; Payback Proposal Forge · Macro &amp; DSO Stress-Tester · SecurityGovernor HITL Enforced</p>"
        "<div>Hours Saved/Wk: <input id='hrs' type='number' value='25'/> Retainer USD: <input id='ret' type='number' value='3000'/> "
        "<button onclick='calcRoi()'>Generate Client ROI Proposal</button></div>"
        "<pre id='roiOut'>Click Generate Client ROI Proposal to run /api/v1/market-influence/roi-proposal...</pre>"
        "<h2>Cross-Border Offer Economics (Pipeline Quotes Only)</h2>"
        "<table><thead><tr><th>Currency</th><th>FX/INR</th><th>Gross Quote</th><th>Net INR</th><th>Net Margin</th><th>Cash Status</th></tr></thead>"
        f"<tbody>{offer_rows}</tbody></table>"
        "<h2>12 Global Influence &amp; Geoeconomic Levers</h2>"
        "<table><thead><tr><th>ID</th><th>Lever</th><th>Control Nodes</th><th>Practical Edge</th></tr></thead>"
        f"<tbody>{lever_rows}</tbody></table>"
        "<script>async function calcRoi(){const h=document.getElementById('hrs').value;const r=document.getElementById('ret').value;const res=await fetch(`/api/v1/market-influence/roi-proposal?hours_saved_per_week=${h}&monthly_retainer_usd=${r}`);document.getElementById('roiOut').textContent=JSON.stringify(await res.json(),null,2);}</script>"
        "</body></html>"
    )
