"""Official Dual-Track Job + Business Tycoon Simulator, Builder & War Room HTML."""

from __future__ import annotations

import datetime as dt
import hashlib
import html
import json
import sqlite3
from pathlib import Path
from typing import Any

from omniverse.agents.unified_stack import UnifiedOmniStackEngine
from omniverse.bba_portfolio.catalog import BBA_12_PROJECTS
from omniverse.core.security import ActionType, ApprovalStatus, SecurityGovernor
from omniverse.cosmos300 import list_projects as list_cosmos_projects
from omniverse.global_money.automation import BusinessAutomationArchitect
from omniverse.global_money.benchmarks import GlobalBenchmarkDatabase
from omniverse.global_money.calculator import PROFIT_LADDER_LEVELS
from omniverse.global_money.tax_fx import calculate_india_new_regime_tax
from omniverse.hacker_codex.inventory import HackerDevUniverseInventory
from omniverse.megacorp.governments_markets import GLOBAL_JURISDICTIONS
from omniverse.megacorp.top1000 import TOP_1000_COMPANIES
from omniverse.modules.opportunities.taxonomy import (
    CustomerTaxonomy,
    RevenueModelCatalogue,
)
from omniverse.omega_atlas.automation_suite import AUTOMATION_BLUEPRINTS_60
from omniverse.omega_atlas.universe_fabric import OmniverseLedgerAdapter
from omniverse.omega_infinity.career_universities import (
    FDE_VS_SDE_MATRIX_16,
    GLOBAL_CAREER_UNIVERSE_100,
    GLOBAL_UNIVERSITIES_16,
)
from omniverse.omega_infinity.engines import ENGINEERING_PROJECTS_50
from omniverse.omega_infinity.truth_profile import (
    build_personal_truth_database,
    run_reality_audit,
)
from omniverse.omniversal import ACADEMY_100_UNIVERSITIES, GLOBAL_PROBLEMS_100
from omniverse.tycoon_world.world_atlas import (
    GLOBAL_HUBS_12,
    TYCOON_PROGRESSION_LADDER_7,
    WORLD_CIVILIZATION_DOMAINS_10,
)

REPO_ROOT = Path(__file__).resolve().parents[3]
V6B_TAG = "V6,000,000,000.0-TYCOON-WORLD-OMNIVERSE"


class TycoonWorldEngine:
    """Master V6B engine uniting Global Knowledge, Official Job OS & Official Business Tycoon OS."""

    def __init__(self, repo_root: Path | None = None) -> None:
        self.repo_root = (repo_root or REPO_ROOT).resolve()

    def get_overview(self) -> dict[str, Any]:
        """Return live unified census across World, Career/Job, Business Tycoon & Engineering layers."""
        stack_inv = UnifiedOmniStackEngine(repo_root=self.repo_root).get_inventory(include_details=False)
        du_snap = HackerDevUniverseInventory(repo_root=self.repo_root).collect_snapshot(sample_query="distributed")
        ledger_snap = OmniverseLedgerAdapter(omniverse_db=self.repo_root / "data" / "omniverse.db").read_summary()
        customer_segments = CustomerTaxonomy().list_categories()
        revenue_models = RevenueModelCatalogue().list_models()
        truth_db = build_personal_truth_database(self.repo_root)
        reality = run_reality_audit(truth_db)

        totals = {
            "world_domains_count": len(WORLD_CIVILIZATION_DOMAINS_10),
            "global_hubs_count": len(GLOBAL_HUBS_12),
            "jurisdictions_count": len(GLOBAL_JURISDICTIONS),
            "tycoon_tiers_count": len(TYCOON_PROGRESSION_LADDER_7),
            "profit_ladder_levels": len(PROFIT_LADDER_LEVELS),
            "customer_segments_count": len(customer_segments),
            "revenue_models_count": len(revenue_models),
            "careers_count": len(GLOBAL_CAREER_UNIVERSE_100),
            "fde_sde_roles_count": len(FDE_VS_SDE_MATRIX_16),
            "bba_projects_count": len(BBA_12_PROJECTS),
            "target_universities_count": len(GLOBAL_UNIVERSITIES_16),
            "academy_100_count": len(ACADEMY_100_UNIVERSITIES),
            "global_problems_count": len(GLOBAL_PROBLEMS_100),
            "companies_indexed_count": len(TOP_1000_COMPANIES),
            "cosmos_systems_count": len(list_cosmos_projects()),
            "engineering_projects_count": len(ENGINEERING_PROJECTS_50),
            "automations_total_count": len(AUTOMATION_BLUEPRINTS_60) + len(BusinessAutomationArchitect().list_workflows()),
            "benchmarks_count": len(GlobalBenchmarkDatabase().list_benchmarks()),
            "dev_universe_resources": du_snap["dev_universe_total_resources"],
            "skills_count": stack_inv["skills_count"],
            "agent_os_count": stack_inv["agent_os_count"],
            "swarm_fleet_count": stack_inv["swarm_fleet_count"],
            "mcp_tools_count": stack_inv["mcp_tools_count"],
        }

        return {
            "version": V6B_TAG,
            "status": "TYCOON_WORLD_V6B_READY",
            "generated_at_utc": dt.datetime.now(dt.UTC).isoformat(),
            "totals": totals,
            "world_domains": [d.to_dict() for d in WORLD_CIVILIZATION_DOMAINS_10],
            "global_hubs": [h.to_dict() for h in GLOBAL_HUBS_12],
            "tycoon_ladder": [t.to_dict() for t in TYCOON_PROGRESSION_LADDER_7],
            "personal_truth": {
                "identity": truth_db["identity"],
                "education": truth_db["education"],
                "verification_enforced": bool(
                    truth_db["epistemic_policy"]["zero_fabrication"] and reality.get("honest_constraints")
                ),
                "primary_recommendation": reality["primary_recommendation"],
            },
            "accounting_invariants": {
                "settled_vs_pipeline_enforced": True,
                "reconciled_collected_revenue_inr": ledger_snap["reconciled_collected_revenue_inr"],
                "pipeline_value_inr": ledger_snap["pipeline_value_inr"],
                "ethical_guardrail": "AUTHORIZED_DEFENSIVE_AND_COMPLIANT_ONLY",
            },
        }

    def simulate_official_dual_track(
        self,
        *,
        annual_job_ctc_inr: float = 1_200_000.0,
        agency_retainer_clients: int = 3,
        retainer_price_inr: float = 35_000.0,
        monthly_fixed_opex_inr: float = 15_000.0,
        gross_margin_pct: float = 80.0,
        reconciled_collected_revenue_inr: float = 75_000.0,
        pipeline_value_inr: float = 280_000.0,
        proposed_payout_usd: float = 12_000.0,
        hitl_approved: bool = False,
    ) -> dict[str, Any]:
        """Simulate combined Job Salary + Business Tycoon engine keeping Settled Cash vs Pipeline vs Valuation separate."""
        if annual_job_ctc_inr < 0 or agency_retainer_clients < 0 or retainer_price_inr < 0:
            raise ValueError("Financial inputs must be non-negative")

        job_tax = calculate_india_new_regime_tax(annual_job_ctc_inr, is_salaried=True)
        active_job_monthly_net = round(job_tax["annual_net_after_tax_inr"] / 12.0, 2)

        monthly_business_billed = round(agency_retainer_clients * retainer_price_inr, 2)
        monthly_gross_profit = round(monthly_business_billed * (gross_margin_pct / 100.0), 2)
        monthly_ebitda = round(monthly_gross_profit - monthly_fixed_opex_inr, 2)
        corporate_tax_rate = 0.25168
        est_biz_tax = round(max(0.0, monthly_ebitda) * corporate_tax_rate, 2)
        monthly_biz_net_profit = round(monthly_ebitda - est_biz_tax, 2)
        recommended_owner_draw = round(max(0.0, monthly_biz_net_profit * 0.45), 2)
        retained_reinvestment = round(max(0.0, monthly_biz_net_profit - recommended_owner_draw), 2)

        annualized_arr = round(monthly_business_billed * 12.0, 2)
        enterprise_paper_valuation = round(max(0.0, annualized_arr * 4.5), 2)
        daily_net_rupees = round((active_job_monthly_net + monthly_biz_net_profit) / 30.0, 2)

        tier = self._classify_tycoon_tier(daily_net_rupees)

        governor = SecurityGovernor(strict_mode=True)
        action_status = governor.check_action(
            ActionType.FINANCIAL_TRANSFER,
            {"amount_usd": proposed_payout_usd, "purpose": "Vendor/Dividend Treasury Dispatch"},
        )
        requires_gate = action_status != ApprovalStatus.APPROVED and not hitl_approved
        approval_id = (
            governor.request_approval(
                ActionType.FINANCIAL_TRANSFER,
                {"amount_usd": proposed_payout_usd, "purpose": "Official Tycoon Capital Deployment"},
            )
            if requires_gate
            else "APPROVED_MANUALLY"
        )

        truth_db = build_personal_truth_database(self.repo_root)
        reality = run_reality_audit(truth_db)

        return {
            "version": V6B_TAG,
            "tycoon_tier_achieved": tier.to_dict(),
            "accounting": {
                "settled_vs_pipeline_enforced": True,
                "reconciled_collected_revenue_inr": round(reconciled_collected_revenue_inr, 2),
                "pipeline_value_inr": round(pipeline_value_inr, 2),
                "active_job_annual_ctc_inr": round(annual_job_ctc_inr, 2),
                "active_job_annual_tax_inr": job_tax["total_tax_inr"],
                "active_job_monthly_net_inr": active_job_monthly_net,
                "business_monthly_billed_inr": monthly_business_billed,
                "business_monthly_ebitda_inr": monthly_ebitda,
                "business_monthly_net_profit_inr": monthly_biz_net_profit,
                "owner_draw_inr": recommended_owner_draw,
                "retained_treasury_inr": retained_reinvestment,
                "combined_monthly_net_cash_inr": round(active_job_monthly_net + monthly_biz_net_profit, 2),
                "combined_daily_net_run_rate_inr": daily_net_rupees,
                "annualized_arr_inr": annualized_arr,
                "enterprise_paper_valuation_inr": enterprise_paper_valuation,
                "valuation_disclaimer": "NON_CASH_ESTIMATED_MULTIPLE_NEVER_MIX_WITH_SETTLED_CASH",
            },
            "personal_truth": {
                "candidate": truth_db["identity"]["full_name"],
                "degree": truth_db["education"]["degree"],
                "verification_enforced": bool(
                    truth_db["epistemic_policy"]["zero_fabrication"] and reality.get("honest_constraints")
                ),
            },
            "security_governor": {
                "status": "GATED_PENDING_APPROVAL" if requires_gate else "APPROVED",
                "transfer_allowed": not requires_gate,
                "proposed_payout_usd": proposed_payout_usd,
                "approval_id": approval_id,
            },
        }

    @staticmethod
    def _classify_tycoon_tier(daily_net_inr: float) -> Any:
        thresholds = (
            (2_500_000.0, 6),
            (500_000.0, 5),
            (100_000.0, 4),
            (25_000.0, 3),
            (10_000.0, 2),
            (2_500.0, 1),
        )
        for cutoff, idx in thresholds:
            if daily_net_inr >= cutoff:
                return TYCOON_PROGRESSION_LADDER_7[idx]
        return TYCOON_PROGRESSION_LADDER_7[0]

    def build_everything(self, output_dir: Path | str = "tycoon_world_suite") -> dict[str, Any]:
        """Materialize V6B SQLite DB, Blueprint JSON, Master Dossier MD, HTML Terminal & SHA-256 Manifest."""
        out = Path(output_dir)
        out.mkdir(parents=True, exist_ok=True)
        ov = self.get_overview()
        sim = self.simulate_official_dual_track()

        db_path = out / "tycoon_world.db"
        self._write_sqlite_db(db_path, ov, sim)

        bp_path = out / "TYCOON_WORLD_BLUEPRINT.json"
        blueprint = {"overview": ov, "default_simulation": sim}
        bp_path.write_text(json.dumps(blueprint, indent=2), encoding="utf-8")

        dossier_path = out / "TYCOON_WORLD_MASTER_DOSSIER.md"
        dossier_path.write_text(_render_dossier_markdown(ov, sim), encoding="utf-8")

        html_path = out / "index.html"
        html_path.write_text(render_tycoon_world_html(repo_root=self.repo_root), encoding="utf-8")

        manifest = {
            "status": "TYCOON_WORLD_V6B_BUILD_EVERYTHING_COMPLETE",
            "version": V6B_TAG,
            "generated_at_utc": ov["generated_at_utc"],
            "output_dir": str(out),
            "db_path": str(db_path),
            "blueprint_json": str(bp_path),
            "dossier_md": str(dossier_path),
            "index_html": str(html_path),
            "totals": ov["totals"],
            "accounting": sim["accounting"],
        }
        manifest["manifest_sha256"] = hashlib.sha256(
            json.dumps(manifest, sort_keys=True, default=str).encode("utf-8")
        ).hexdigest()
        (out / "TYCOON_WORLD_MANIFEST.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        return manifest

    @staticmethod
    def _write_sqlite_db(db_path: Path, ov: dict[str, Any], sim: dict[str, Any]) -> None:
        if db_path.exists():
            db_path.unlink()
        with sqlite3.connect(db_path) as conn:
            conn.execute("CREATE TABLE world_domains (domain_id TEXT PRIMARY KEY, name TEXT, scale_t REAL, buyer TEXT)")
            conn.execute("CREATE TABLE global_hubs (hub_id TEXT PRIMARY KEY, city TEXT, jurisdiction TEXT, corp_tax REAL)")
            conn.execute("CREATE TABLE tycoon_ladder (tier_id TEXT PRIMARY KEY, title TEXT, daily_band TEXT, hitl_usd REAL)")
            conn.execute("CREATE TABLE job_strategy_matrix (key TEXT PRIMARY KEY, value TEXT)")
            conn.execute("CREATE TABLE accounting_ledger (metric TEXT PRIMARY KEY, amount_inr REAL, category TEXT)")

            for d in ov["world_domains"]:
                conn.execute(
                    "INSERT INTO world_domains VALUES (?, ?, ?, ?)",
                    (d["domain_id"], d["name"], d["global_market_scale_usd_t"], d["economic_buyer"]),
                )
            for h in ov["global_hubs"]:
                conn.execute(
                    "INSERT INTO global_hubs VALUES (?, ?, ?, ?)",
                    (h["hub_id"], h["city"], h["jurisdiction_code"], h["effective_corporate_tax_pct"]),
                )
            for t in ov["tycoon_ladder"]:
                conn.execute(
                    "INSERT INTO tycoon_ladder VALUES (?, ?, ?, ?)",
                    (t["tier_id"], t["title"], t["daily_net_profit_band_inr"], t["hitl_required_above_usd"]),
                )
            for k, v in (
                ("candidate", sim["personal_truth"]["candidate"]),
                ("degree", sim["personal_truth"]["degree"]),
                ("tier_achieved", sim["tycoon_tier_achieved"]["tier_id"]),
                ("security_gate", sim["security_governor"]["status"]),
            ):
                conn.execute("INSERT INTO job_strategy_matrix VALUES (?, ?)", (k, str(v)))

            acc = sim["accounting"]
            for metric, cat in (
                ("reconciled_collected_revenue_inr", "SETTLED_CASH"),
                ("pipeline_value_inr", "OPEN_PIPELINE"),
                ("active_job_monthly_net_inr", "SALARY_NET_CASH"),
                ("business_monthly_net_profit_inr", "BUSINESS_NET_PROFIT"),
                ("owner_draw_inr", "OWNER_DISTRIBUTABLE"),
                ("enterprise_paper_valuation_inr", "NON_CASH_VALUATION"),
            ):
                conn.execute("INSERT INTO accounting_ledger VALUES (?, ?, ?)", (metric, float(acc[metric]), cat))
            conn.commit()


def _render_dossier_markdown(ov: dict[str, Any], sim: dict[str, Any]) -> str:
    t = ov["totals"]
    acc = sim["accounting"]
    lines = [
        f"# PROJECT OMEGA {V6B_VERSION_SHORT} — OFFICIAL WORLD, JOB & BUSINESS TYCOON DOSSIER",
        "",
        f"- **Domains / Hubs / Jurisdictions:** `{t['world_domains_count']}` World Pillars · `{t['global_hubs_count']}` Global Hubs · `{t['jurisdictions_count']}` Legal Regimes",
        f"- **Official Career Universe:** `{t['careers_count']}` Careers · `{t['fde_sde_roles_count']}` FDE/SDE Roles · `{t['bba_projects_count']}` BBA Projects · `{t['target_universities_count']}` Universities",
        f"- **Official Tycoon Matrix:** `{t['tycoon_tiers_count']}` Tycoon Tiers · `{t['profit_ladder_levels']}` Daily Profit Levels · `{t['customer_segments_count']}` Segments · `{t['revenue_models_count']}` Revenue Models · `{t['automations_total_count']}` Workflows",
        f"- **Settled Cash:** `₹{acc['reconciled_collected_revenue_inr']:,.2f}` | **Pipeline:** `₹{acc['pipeline_value_inr']:,.2f}` | **Job Net/mo:** `₹{acc['active_job_monthly_net_inr']:,.2f}` | **Paper EV (Non-Cash):** `₹{acc['enterprise_paper_valuation_inr']:,.2f}`",
        "",
        "## 10 Global Civilization Domains",
        "",
        "| ID | Domain | Scale ($T) | Economic Buyer |",
        "|---|---|---:|---|",
    ]
    for d in ov["world_domains"]:
        lines.append(f"| `{d['domain_id']}` | {d['name']} | ${d['global_market_scale_usd_t']:.1f}T | {d['economic_buyer']} |")
    return "\n".join(lines) + "\n"


V6B_VERSION_SHORT = "V6B (V6,000,000,000.0)"


def render_tycoon_world_html(repo_root: Path | None = None) -> str:
    """Render interactive CSP-compliant War Room UI for /tycoon-world."""
    ov = TycoonWorldEngine(repo_root=repo_root).get_overview()
    sim = TycoonWorldEngine(repo_root=repo_root).simulate_official_dual_track()
    t = ov["totals"]
    acc = sim["accounting"]

    domain_rows = "".join(
        f"<tr><td><code>{html.escape(d['domain_id'])}</code></td><td>{html.escape(d['name'])}</td>"
        f"<td>${d['global_market_scale_usd_t']:.1f}T</td><td>{html.escape(d['economic_buyer'])}</td></tr>"
        for d in ov["world_domains"]
    )
    hub_rows = "".join(
        f"<tr><td><code>{html.escape(h['hub_id'])}</code></td><td>{html.escape(h['city'])}</td>"
        f"<td>{html.escape(h['currency'])}</td><td>{h['effective_corporate_tax_pct']:.2f}%</td>"
        f"<td>{html.escape(h['business_entity_strategy'])}</td></tr>"
        for h in ov["global_hubs"]
    )
    tier_rows = "".join(
        f"<tr><td><code>{html.escape(tr['tier_id'])}</code></td><td>{html.escape(tr['title'])}</td>"
        f"<td>{html.escape(tr['daily_net_profit_band_inr'])}</td><td>{html.escape(tr['operating_vehicle'])}</td></tr>"
        for tr in ov["tycoon_ladder"]
    )

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>OMEGA V6B // WORLD INTELLIGENCE, JOB &amp; BUSINESS TYCOON OS</title>
<style>
  body {{ font-family: ui-monospace, Consolas, monospace; background: #04070d; color: #e2e8f0; margin: 0; padding: 24px; }}
  h1, h2 {{ color: #38bdf8; }}
  .kpis {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 12px; margin: 16px 0; }}
  .card {{ background: #0d1424; border: 1px solid #1e293b; border-radius: 8px; padding: 14px; }}
  .val {{ font-size: 22px; font-weight: 700; color: #34d399; margin-top: 6px; }}
  .row {{ display: flex; flex-wrap: wrap; gap: 10px; align-items: center; margin: 10px 0; }}
  input {{ background: #050a14; color: #f8fafc; border: 1px solid #334155; padding: 8px; border-radius: 6px; }}
  button {{ background: #0284c7; color: #fff; border: none; border-radius: 6px; padding: 8px 14px; font-weight: 700; cursor: pointer; }}
  table {{ width: 100%; border-collapse: collapse; margin-top: 10px; }}
  th, td {{ border: 1px solid #1e293b; padding: 8px; font-size: 12.5px; text-align: left; }}
  th {{ background: #111827; color: #facc15; }}
  pre {{ background: #050a14; border: 1px solid #1e293b; border-radius: 6px; padding: 12px; overflow: auto; max-height: 260px; }}
</style>
</head>
<body>
  <h1>PROJECT OMEGA V6B // WORLD, JOB &amp; BUSINESS TYCOON OFFICIAL OS</h1>
  <p>Settled Collected Cash: <strong>INR {acc['reconciled_collected_revenue_inr']:,.2f}</strong> · Open Pipeline: <strong>INR {acc['pipeline_value_inr']:,.2f}</strong> · Non-Cash Paper EV: <strong>INR {acc['enterprise_paper_valuation_inr']:,.2f}</strong> · SecurityGovernor: <strong>{html.escape(sim['security_governor']['status'])}</strong></p>
  <div class="kpis">
    <div class="card"><div>World Domains</div><div class="val">{t['world_domains_count']}</div></div>
    <div class="card"><div>Global Hubs</div><div class="val">{t['global_hubs_count']}</div></div>
    <div class="card"><div>Tycoon Tiers</div><div class="val">{t['tycoon_tiers_count']}</div></div>
    <div class="card"><div>Global Careers</div><div class="val">{t['careers_count']}</div></div>
    <div class="card"><div>Top Companies</div><div class="val">{t['companies_indexed_count']}</div></div>
    <div class="card"><div>DevUniverse Nodes</div><div class="val">{t['dev_universe_resources']:,}</div></div>
  </div>

  <h2>Dual-Track Official Job + Business Tycoon Simulator</h2>
  <div class="card">
    <div class="row">
      <label>Job CTC (INR): <input id="ctc" type="number" value="1200000"/></label>
      <label>Retainer Clients: <input id="clients" type="number" value="4"/></label>
      <label>Retainer Price (INR): <input id="price" type="number" value="35000"/></label>
      <button onclick="runSim()">Simulate Official Dual Track</button>
    </div>
    <pre id="sim-out">Click Simulate Official Dual Track...</pre>
  </div>

  <h2>10 Global Civilization Domains</h2>
  <table><thead><tr><th>ID</th><th>Domain</th><th>Market Scale</th><th>Primary Buyer</th></tr></thead><tbody>{domain_rows}</tbody></table>

  <h2>12 Official Career &amp; Business Formation Hubs</h2>
  <table><thead><tr><th>Hub</th><th>City</th><th>Currency</th><th>Corp Tax</th><th>Entity Strategy</th></tr></thead><tbody>{hub_rows}</tbody></table>

  <h2>7-Tier Official Business Tycoon Ladder</h2>
  <table><thead><tr><th>Tier</th><th>Title</th><th>Daily Net Band</th><th>Vehicle</th></tr></thead><tbody>{tier_rows}</tbody></table>

<script>
async function runSim() {{
  const ctc = document.getElementById('ctc').value;
  const clients = document.getElementById('clients').value;
  const price = document.getElementById('price').value;
  const r = await fetch(`/api/v1/tycoon-world/simulate?annual_job_ctc_inr=${{ctc}}&agency_retainer_clients=${{clients}}&retainer_price_inr=${{price}}`);
  document.getElementById('sim-out').textContent = JSON.stringify(await r.json(), null, 2);
}}
</script>
</body>
</html>"""
