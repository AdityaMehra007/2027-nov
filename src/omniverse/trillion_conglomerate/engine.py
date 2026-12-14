"""Executable V12B Trillion-Scale Conglomerate OS: Paperwork, Papers, Cost/Selling Markets & Compounding Model."""

from __future__ import annotations

import datetime as dt
import hashlib
import html
import json
import math
import sqlite3
from pathlib import Path
from typing import Any

from omniverse.core.security import ActionType, ApprovalStatus, SecurityGovernor
from omniverse.global_market_influence.market_value_engine import _FX_TO_INR
from omniverse.hacker_codex.inventory import HackerDevUniverseInventory
from omniverse.modules.markets.engine import MultiMarketEngine
from omniverse.trillion_conglomerate.catalog import (
    list_global_markets_pricing,
    list_global_paperwork_corpus,
    list_research_papers_corpus,
)
from omniverse.university_business.runnable_kernels import UniversityBusinessEngine

REPO_ROOT = Path(__file__).resolve().parents[3]


class TrillionConglomerateEngine:
    """Models global paperwork, research papers, cost/selling pricing & theoretical capital compounding safely."""

    def __init__(self, repo_root: Path | None = None) -> None:
        self.repo_root = (repo_root or REPO_ROOT).resolve()
        self.multi_market = MultiMarketEngine()

    def get_overview(self) -> dict[str, Any]:
        """Return inventory across 18 global paperwork instruments, 16 research papers & 20 markets."""
        paperwork = list_global_paperwork_corpus()
        papers = list_research_papers_corpus()
        markets = list_global_markets_pricing()
        return {
            "version": "V12,000,000,000.0-TRILLION-CONGLOMERATE-CORPUS-OMNIVERSE",
            "status": "TRILLION_CONGLOMERATE_V12B_READY",
            "generated_at_utc": dt.datetime.now(dt.UTC).isoformat(),
            "totals": {
                "paperwork_docs_count": len(paperwork),
                "research_papers_count": len(papers),
                "markets_priced_count": len(markets),
                "avg_gross_margin_pct": round(sum(m.contribution_margin_pct for m in markets) / len(markets), 2),
                "avg_ltv_to_cac": round(sum(m.ltv_to_cac_ratio for m in markets) / len(markets), 2),
            },
            "paperwork": [p.to_dict() for p in paperwork],
            "research_papers": [r.to_dict() for r in papers],
            "markets": [m.to_dict() for m in markets],
        }

    def compute_cost_to_price_unit_economics(
        self,
        *,
        unit_cost_price_usd: float,
        unit_selling_price_usd: float,
        monthly_units: int = 100,
        currency: str = "USD",
        gst_lut_export: bool = True,
        fx_fee_pct: float = 2.0,
    ) -> dict[str, Any]:
        """Compute deterministic COGS vs selling price economics with strict settled-cash separation."""
        if unit_cost_price_usd < 0.0:
            raise ValueError("unit_cost_price_usd cannot be negative")
        if unit_selling_price_usd <= 0.0:
            raise ValueError("unit_selling_price_usd must be strictly positive")
        if monthly_units <= 0:
            raise ValueError("monthly_units must be strictly positive")

        cur = currency.strip().upper()
        fx_rate = _FX_TO_INR.get(cur, _FX_TO_INR["USD"])
        unit_gp_usd = round(unit_selling_price_usd - unit_cost_price_usd, 2)
        gross_margin_pct = round((unit_gp_usd / unit_selling_price_usd) * 100.0, 2)
        markup_pct = round((unit_gp_usd / unit_cost_price_usd) * 100.0, 2) if unit_cost_price_usd > 0 else 100.0

        monthly_rev_usd = round(unit_selling_price_usd * monthly_units, 2)
        monthly_cogs_usd = round(unit_cost_price_usd * monthly_units, 2)
        monthly_gp_usd = round(monthly_rev_usd - monthly_cogs_usd, 2)

        is_export = cur != "INR"
        gst_applied_lut = bool(is_export and gst_lut_export)
        gst_rate_pct = 0.0 if gst_applied_lut else 18.0
        gross_inr = round(monthly_rev_usd * fx_rate, 2)
        fx_fee_inr = round(gross_inr * (fx_fee_pct / 100.0) if is_export else 0.0, 2)
        net_realizable_pipeline_inr = round(gross_inr - fx_fee_inr - (monthly_cogs_usd * fx_rate), 2)

        return {
            "unit_cost_price_usd": round(unit_cost_price_usd, 2),
            "unit_selling_price_usd": round(unit_selling_price_usd, 2),
            "unit_gross_profit_usd": unit_gp_usd,
            "gross_margin_pct": gross_margin_pct,
            "markup_pct": markup_pct,
            "monthly_units": monthly_units,
            "monthly_pipeline_revenue_usd": monthly_rev_usd,
            "monthly_cogs_usd": monthly_cogs_usd,
            "monthly_gross_profit_usd": monthly_gp_usd,
            "annual_pipeline_gross_profit_usd": round(monthly_gp_usd * 12.0, 2),
            "fx_currency": cur,
            "fx_rate_inr": fx_rate,
            "gst_lut_applied": gst_applied_lut,
            "gst_rate_pct": gst_rate_pct,
            "estimated_monthly_net_pipeline_inr": net_realizable_pipeline_inr,
            "accounting": {
                "settled_vs_pipeline_enforced": True,
                "reconciled_collected_revenue_inr": 0.0,
                "quote_status": "PIPELINE_VALUE_ONLY",
            },
        }

    def run_conglomerate_os(self, *, hitl_approved: bool = False) -> dict[str, Any]:
        """Run unified paperwork, research paper kernels, 20-market cost/selling rollup & compounding sensitivity."""
        paperwork = list_global_paperwork_corpus()
        papers = list_research_papers_corpus()
        markets = list_global_markets_pricing()

        adr_dir = self.repo_root / "docs" / "adr"
        adrs = sorted(adr_dir.glob("*.md")) if adr_dir.is_dir() else []

        uni_flags = UniversityBusinessEngine(repo_root=self.repo_root).run_flagship_university_kernels(hitl_approved=False)
        dev_snap = HackerDevUniverseInventory(repo_root=self.repo_root).collect_snapshot(sample_query="distributed")
        live_quotes = [q.model_dump() for q in self.multi_market.get_global_overview()]

        sample_unit_model = self.compute_cost_to_price_unit_economics(
            unit_cost_price_usd=markets[0].cost_price_usd,
            unit_selling_price_usd=markets[0].selling_price_usd,
            monthly_units=100,
        )

        # Conservative theoretical model across all 20 markets (kept strictly separate from cash)
        total_pilot_annual_rev_usd = round(sum(m.selling_price_usd * 12.0 * 10.0 for m in markets), 2)
        total_pilot_annual_cogs_usd = round(sum(m.cost_price_usd * 12.0 * 10.0 for m in markets), 2)
        theoretical_steady_rev_usd = round(sum(m.selling_price_usd * 12.0 * m.theoretical_steady_state_units_yr for m in markets), 2)
        theoretical_steady_gp_usd = round(sum((m.selling_price_usd - m.cost_price_usd) * 12.0 * m.theoretical_steady_state_units_yr for m in markets), 2)
        # Assume 32% operating FCF conversion at maturity on steady-state theoretical model
        theoretical_steady_fcf_usd = round(theoretical_steady_gp_usd * 0.32, 2)

        target_val_usd = 1_000_000_000_000.0
        base_val_usd = max(1_000_000.0, total_pilot_annual_rev_usd * 5.0)
        ref_cagr = 0.42  # 42% annual compounding sensitivity metric (illustrative target, NOT guarantee)
        years_at_cagr = round(math.log(target_val_usd / base_val_usd) / math.log(1.0 + ref_cagr), 2)

        governor = SecurityGovernor(strict_mode=True)
        act_status = governor.check_action(
            ActionType.FINANCIAL_TRANSFER,
            {"scope": "V12B Conglomerate Capital & Market Launch", "projected_pipeline_usd": total_pilot_annual_rev_usd},
        )
        gated = act_status != ApprovalStatus.APPROVED and not hitl_approved
        approval_id = governor.request_approval(ActionType.FINANCIAL_TRANSFER, {"scope": "V12B Conglomerate Capital & Market Launch"}) if gated else "APPROVED_MANUALLY"

        return {
            "version": "V12,000,000,000.0-TRILLION-CONGLOMERATE-CORPUS-OMNIVERSE",
            "paperwork_audit": {
                "global_docs_count": len(paperwork),
                "past_docs": sum(1 for p in paperwork if p.horizon == "PAST"),
                "present_docs": sum(1 for p in paperwork if p.horizon == "PRESENT"),
                "future_docs": sum(1 for p in paperwork if p.horizon == "FUTURE"),
                "repo_adrs_count": len(adrs),
            },
            "research_verification": {
                "papers_indexed_count": len(papers),
                "university_kernels_verified": uni_flags["flagship_kernels_verified"],
                "mit_rsa_verified": uni_flags["mit_rsa_and_grid"]["rsa_signature_roundtrip_verified"],
                "stanford_flash_attention_verified": uni_flags["stanford_flash_attention_and_router"]["exact_attention_match"],
                "harvard_black_litterman_verified": uni_flags["harvard_black_litterman_and_governance"]["weights_sum_to_one"],
                "wharton_bsm_verified": uni_flags["wharton_black_scholes_roic"]["roic_exceeds_wacc"],
                "dev_universe_nodes": dev_snap["dev_universe_total_resources"],
            },
            "markets_overview": {
                "markets_priced_count": len(markets),
                "live_feed_quotes_count": len(live_quotes),
                "avg_gross_margin_pct": round(sum(m.contribution_margin_pct for m in markets) / len(markets), 2),
                "pilot_10_clients_per_market_annual_pipeline_usd": total_pilot_annual_rev_usd,
                "pilot_10_clients_per_market_annual_cogs_usd": total_pilot_annual_cogs_usd,
                "sample_market_unit_economics": sample_unit_model,
            },
            "trillion_compounding_model": {
                "model_classification": "THEORETICAL_TARGET_MODEL_ONLY",
                "disclaimer": "Long-horizon multi-decade analytical model; NOT current revenue or guaranteed valuation.",
                "target_valuation_usd": target_val_usd,
                "base_illustrative_valuation_usd": base_val_usd,
                "reference_cagr_pct": round(ref_cagr * 100.0, 1),
                "years_at_reference_cagr": years_at_cagr,
                "theoretical_steady_state_annual_rev_usd": theoretical_steady_rev_usd,
                "theoretical_steady_state_annual_fcf_usd": theoretical_steady_fcf_usd,
                "implied_val_at_20x_fcf_usd": round(theoretical_steady_fcf_usd * 20.0, 2),
                "implied_val_at_25x_fcf_usd": round(theoretical_steady_fcf_usd * 25.0, 2),
            },
            "accounting": {
                "settled_vs_pipeline_enforced": True,
                "reconciled_collected_revenue_inr": 0.0,
                "projected_annual_pipeline_usd": total_pilot_annual_rev_usd,
            },
            "security_governor": {
                "status": "GATED_PENDING_APPROVAL" if gated else "APPROVED",
                "live_capital_deploy_allowed": not gated,
                "approval_id": approval_id,
            },
        }

    def build_everything(self, *, output_dir: str | Path = "trillion_conglomerate_suite") -> dict[str, Any]:
        """Materialize 20 runnable market pricing engines, SQLite DB, HTML War Room & SHA-256 manifest."""
        out_dir = Path(output_dir)
        if not out_dir.is_absolute():
            out_dir = self.repo_root / out_dir
        out_dir.mkdir(parents=True, exist_ok=True)
        markets_dir = out_dir / "markets"
        markets_dir.mkdir(parents=True, exist_ok=True)

        paperwork = list_global_paperwork_corpus()
        papers = list_research_papers_corpus()
        markets = list_global_markets_pricing()
        live = self.run_conglomerate_os(hitl_approved=False)

        mat_files: list[Path] = []
        for mk in markets:
            fp = markets_dir / f"{mk.slug}.py"
            src = (
                f'"""Global Market Unit Economics {mk.market_id}: {mk.market_name}."""\n\n'
                "from __future__ import annotations\n\n"
                "import json\n\n"
                f"MARKET = {json.dumps(mk.to_dict(), indent=4)}\n\n\n"
                "def simulate_unit_margin(units: int = 10) -> dict[str, object]:\n"
                '    """Compute COGS vs selling price keeping settled cash strictly isolated."""\n'
                "    rev = round(units * float(MARKET['selling_price_usd']), 2)\n"
                "    cogs = round(units * float(MARKET['cost_price_usd']), 2)\n"
                "    return {\n"
                '        "market_id": MARKET["market_id"],\n'
                '        "market_name": MARKET["market_name"],\n'
                '        "pipeline_monthly_revenue_usd": rev,\n'
                '        "monthly_cogs_usd": cogs,\n'
                '        "monthly_gross_profit_usd": round(rev - cogs, 2),\n'
                '        "reconciled_collected_revenue_inr": 0.0,\n'
                '        "settled_vs_pipeline_enforced": True,\n'
                "    }\n\n\n"
                'if __name__ == "__main__":\n'
                "    print(json.dumps(simulate_unit_margin(), indent=2))\n"
            )
            fp.write_text(src, encoding="utf-8")
            mat_files.append(fp)

        db_path = out_dir / "trillion_conglomerate.db"
        if db_path.exists():
            db_path.unlink()
        with sqlite3.connect(db_path) as conn:
            conn.execute("CREATE TABLE global_paperwork (doc_id TEXT PRIMARY KEY, horizon TEXT, jurisdiction TEXT, document_name TEXT, governing_authority TEXT)")
            conn.execute("CREATE TABLE research_papers (paper_id TEXT PRIMARY KEY, era TEXT, year INTEGER, title TEXT, authors_institution TEXT, commercial_system_mapping TEXT)")
            conn.execute("CREATE TABLE global_markets_pricing (market_id TEXT PRIMARY KEY, market_name TEXT, cost_price_usd REAL, selling_price_usd REAL, contribution_margin_pct REAL, ltv_to_cac_ratio REAL)")
            for pw in paperwork:
                conn.execute("INSERT INTO global_paperwork VALUES (?, ?, ?, ?, ?)", (pw.doc_id, pw.horizon, pw.jurisdiction, pw.document_name, pw.governing_authority))
            for rp in papers:
                conn.execute("INSERT INTO research_papers VALUES (?, ?, ?, ?, ?, ?)", (rp.paper_id, rp.era, rp.year, rp.title, rp.authors_institution, rp.commercial_system_mapping))
            for mk in markets:
                conn.execute("INSERT INTO global_markets_pricing VALUES (?, ?, ?, ?, ?, ?)", (mk.market_id, mk.market_name, mk.cost_price_usd, mk.selling_price_usd, mk.contribution_margin_pct, mk.ltv_to_cac_ratio))

        blueprint = {
            "version": live["version"],
            "status": "TRILLION_CONGLOMERATE_V12B_COMPLETE",
            "live_summary": live,
            "paperwork": [p.to_dict() for p in paperwork],
            "research_papers": [r.to_dict() for r in papers],
            "markets": [m.to_dict() for m in markets],
        }
        bp_path = out_dir / "TRILLION_BLUEPRINT.json"
        bp_path.write_text(json.dumps(blueprint, indent=2, default=str), encoding="utf-8")

        dossier_lines = [
            "# PROJECT OMEGA V12B — TRILLION-SCALE CONGLOMERATE, GLOBAL PAPERWORK, RESEARCH & MARKETS DOSSIER",
            "",
            "- **Status:** `TRILLION_CONGLOMERATE_V12B_COMPLETE`",
            f"- **Model Classification:** `{live['trillion_compounding_model']['model_classification']}` *(Analytical target model only; never counted as settled cash)*",
            f"- **Paperwork Instruments (`PAST`/`PRESENT`/`FUTURE`):** `{len(paperwork)}` | **Repo ADRs:** `{live['paperwork_audit']['repo_adrs_count']}`",
            f"- **Research Papers Indexed:** `{len(papers)}` | **University Math Kernels Verified:** `{live['research_verification']['university_kernels_verified']}` | **DevUniverse:** `{live['research_verification']['dev_universe_nodes']:,}`",
            f"- **Global Markets Priced (Cost vs Selling):** `{len(mat_files)}` | **Avg Gross Margin:** `{live['markets_overview']['avg_gross_margin_pct']}%`",
            f"- **Accounting & Security:** `Reconciled Collected Revenue=INR {live['accounting']['reconciled_collected_revenue_inr']:,.2f}` | `Pilot Annual Pipeline Quote=USD {live['accounting']['projected_annual_pipeline_usd']:,.2f}` | `SecurityGovernor={live['security_governor']['status']}`",
        ]
        dossier_path = out_dir / "TRILLION_DOSSIER.md"
        dossier_path.write_text("\n".join(dossier_lines), encoding="utf-8")

        html_path = out_dir / "index.html"
        html_path.write_text(render_trillion_conglomerate_html(), encoding="utf-8")

        digest = hashlib.sha256(
            json.dumps({"pw": len(paperwork), "rp": len(papers), "mk": len(mat_files), "kernels": live["research_verification"]["university_kernels_verified"]}, sort_keys=True).encode("utf-8")
        ).hexdigest()
        manifest = {
            "version": live["version"],
            "status": "TRILLION_CONGLOMERATE_V12B_COMPLETE",
            "paperwork_docs_count": len(paperwork),
            "research_papers_count": len(papers),
            "markets_materialized_count": len(mat_files),
            "db_path": str(db_path),
            "blueprint_path": str(bp_path),
            "dossier_path": str(dossier_path),
            "index_html": str(html_path),
            "manifest_sha256": digest,
        }
        (out_dir / "TRILLION_MANIFEST.json").write_text(json.dumps(manifest, indent=2, default=str), encoding="utf-8")
        return manifest


def render_trillion_conglomerate_html() -> str:
    """Render Interactive V12B Trillion-Scale Conglomerate, Paperwork, Research & Cost/Selling War Room."""
    markets = list_global_markets_pricing()
    paperwork = list_global_paperwork_corpus()
    papers = list_research_papers_corpus()
    m_rows = "\n".join(
        f"<tr><td><code>{html.escape(m.market_id)}</code></td><td><strong>{html.escape(m.market_name)}</strong></td>"
        f"<td>USD {m.cost_price_usd:,.0f}</td><td>USD {m.selling_price_usd:,.0f}</td>"
        f"<td>{m.contribution_margin_pct:.1f}%</td><td>{m.ltv_to_cac_ratio:.1f}x</td><td>{m.payback_months:.1f}m</td></tr>"
        for m in markets
    )
    pw_rows = "\n".join(
        f"<tr><td><code>{html.escape(p.doc_id)}</code></td><td>{html.escape(p.horizon)}</td><td>{html.escape(p.jurisdiction)}</td><td><strong>{html.escape(p.document_name)}</strong></td><td>{html.escape(p.mandatory_clauses_and_controls)}</td></tr>"
        for p in paperwork
    )
    rp_rows = "\n".join(
        f"<tr><td><code>{html.escape(r.paper_id)}</code></td><td>{html.escape(r.era)} ({r.year})</td><td><strong>{html.escape(r.title)}</strong></td><td>{html.escape(r.commercial_system_mapping)}</td></tr>"
        for r in papers
    )
    return (
        "<!doctype html><html lang='en'><head><meta charset='utf-8'/>"
        "<title>V12B Trillion Conglomerate, Global Paperwork, Research & Markets OS</title>"
        "<style>body{background:#020617;color:#e2e8f0;font-family:ui-monospace,monospace;padding:24px;}"
        "h1{color:#38bdf8;}h2{color:#fbbf24;}table{width:100%;border-collapse:collapse;margin-top:14px;}"
        "th,td{border:1px solid #1e293b;padding:8px;text-align:left;}th{background:#0f172a;color:#38bdf8;}"
        "input{background:#0f172a;color:#f8fafc;border:1px solid #334155;padding:8px;border-radius:6px;margin:4px;}"
        "button{background:#0ea5e9;color:#020617;border:0;padding:10px 16px;font-weight:bold;border-radius:6px;cursor:pointer;}"
        "pre{background:#0f172a;padding:12px;border-radius:6px;overflow-x:auto;border:1px solid #1e293b;}</style></head><body>"
        "<h1>PROJECT OMEGA V12B // TRILLION-SCALE CONGLOMERATE, PAPERWORK, RESEARCH &amp; MARKETS OS</h1>"
        "<p>18 Paperwork Instruments (Past/Present/Future) · 16 Landmark Research Papers · 20 Markets Cost vs Selling Matrix · Theoretical Model Only (Cash Separated)</p>"
        "<h2>Live Cost Price vs Selling Price Calculator</h2>"
        "Cost USD: <input id='cUsd' type='number' value='350'/> Selling USD: <input id='sUsd' type='number' value='1800'/> Monthly Units: <input id='uCnt' type='number' value='250'/> "
        "<button onclick='calcEcon()'>Compute Unit Economics</button> "
        "<button onclick='runAll()'>Execute Conglomerate OS</button>"
        "<pre id='outBox'>Click Compute Unit Economics or Execute Conglomerate OS...</pre>"
        "<h2>20 Global Markets: Cost Price, Selling Price &amp; LTV:CAC Matrix</h2>"
        "<table><thead><tr><th>ID</th><th>Market</th><th>Cost Price</th><th>Selling Price</th><th>Margin</th><th>LTV:CAC</th><th>Payback</th></tr></thead>"
        f"<tbody>{m_rows}</tbody></table>"
        "<h2>18 Global Paperwork &amp; Regulatory Instruments (Past -&gt; Present -&gt; Future)</h2>"
        "<table><thead><tr><th>ID</th><th>Horizon</th><th>Jurisdiction</th><th>Instrument</th><th>Mandatory Controls</th></tr></thead>"
        f"<tbody>{pw_rows}</tbody></table>"
        "<h2>16 Foundational &amp; Frontier Research Papers Mapped to Systems</h2>"
        "<table><thead><tr><th>ID</th><th>Era</th><th>Paper</th><th>Executable System Mapping</th></tr></thead>"
        f"<tbody>{rp_rows}</tbody></table>"
        "<script>"
        "async function calcEcon(){const r=await fetch('/api/v1/trillion-conglomerate/economics',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({unit_cost_price_usd:Number(document.getElementById('cUsd').value),unit_selling_price_usd:Number(document.getElementById('sUsd').value),monthly_units:Number(document.getElementById('uCnt').value)})});document.getElementById('outBox').textContent=JSON.stringify(await r.json(),null,2);}"
        "async function runAll(){const r=await fetch('/api/v1/trillion-conglomerate/run-all');document.getElementById('outBox').textContent=JSON.stringify(await r.json(),null,2);}"
        "</script></body></html>"
    )
