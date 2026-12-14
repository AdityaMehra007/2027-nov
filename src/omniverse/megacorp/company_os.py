"""Sovereign Megacorp-OS: Unites Vision/Mission, Top-1,000, Govs, Markets, Wealth & Cosmos-300."""

from __future__ import annotations

import hashlib
import json
from collections.abc import Iterable
from pathlib import Path
from typing import Any

from omniverse.cosmos300 import Cosmos300Engine
from omniverse.megacorp.governments_markets import RegulatoryMarketEngine
from omniverse.megacorp.top1000 import TOP_1000_COMPANIES, search_top1000
from omniverse.megacorp.wealth_and_investors import (
    SharkTankInvestorPanel,
    WealthMonetizationEngine,
)


class SovereignMegacorpOS:
    """Master Company Operating System synthesizing the world's top 1,000 companies,
    governments, markets, monetization models, and Shark Tank / VC capital mechanics.
    """

    def __init__(self) -> None:
        self.regulatory_markets = RegulatoryMarketEngine()
        self.wealth_engine = WealthMonetizationEngine()
        self.investor_panel = SharkTankInvestorPanel()
        self.cosmos_engine = Cosmos300Engine(strict_governance=True)

    def synthesize_megacorp(
        self,
        *,
        founder_company_name: str = "Sovereign Omniverse Megacorp",
        primary_sector: str = "AI_COMPUTE",
        jurisdictions: Iterable[str] = ("US", "INDIA", "EU", "SINGAPORE"),
        target_ask_usd: float = 2_000_000.0,
        offered_equity_pct: float = 8.0,
        export_dir: Path | str | None = None,
    ) -> dict[str, Any]:
        """Compile end-to-end Megacorp Vision, Mission, Benchmarks, Compliance, Cashflow & Deal Posture."""
        sector_peers = search_top1000(sector=primary_sector, limit=10)
        compliance = self.regulatory_markets.evaluate_compliance(
            jurisdictions=jurisdictions,
            handles_personal_data=True,
            deploys_autonomous_ai=True,
            cross_border_transfer_usd=target_ask_usd,
        )
        wealth_sim = self.wealth_engine.simulate_wealth_engine(
            archetype_code="AI_SAAS_COMPOUNDER",
            monthly_customers=250,
            arpu_usd=499.0,
            reconciled_cash_usd=210_000.0,
            pipeline_value_usd=850_000.0,
        )
        pitch_eval = self.investor_panel.evaluate_pitch(
            company_name=founder_company_name,
            ask_usd=target_ask_usd,
            offered_equity_pct=offered_equity_pct,
            trailing_12m_revenue_usd=1_500_000.0,
            growth_rate_yoy_pct=150.0,
            gross_margin_pct=82.0,
            net_margin_pct=24.0,
            proprietary_moat=True,
        )
        cosmos_summary = self.cosmos_engine.execute_all(primary=12, secondary=4)

        vision = (
            f"Build {founder_company_name} into a sovereign, self-compounding Core Alpha + Core Beta conglomerate "
            f"uniting top-1000 enterprise lessons from Past, Present, and Future under mathematical truth."
        )
        mission = (
            "Operate zero-placeholder autonomous workflows across 300 Cosmos systems, obey every sovereign tax/AI/privacy rule, "
            "segregate Pipeline Value from Reconciled Collected Revenue, compound ROIC > WACC capital via global cashflow engines, "
            "and gate every major capital raise or transfer through the Air-Gapped Security Governor."
        )

        seal_payload = json.dumps(
            {
                "company_name": founder_company_name,
                "sector": primary_sector,
                "top1000": len(TOP_1000_COMPANIES),
                "cosmos_seal": cosmos_summary["terminal_sha256"],
                "eva_spread_pct": wealth_sim["eva_spread_pct"],
                "shark_readiness": pitch_eval["shark_readiness_score"],
            },
            sort_keys=True,
        )
        megacorp_seal = hashlib.sha256(seal_payload.encode("utf-8")).hexdigest()

        report = {
            "company_name": founder_company_name,
            "primary_sector": primary_sector,
            "vision": vision,
            "mission": mission,
            "top1000_indexed": len(TOP_1000_COMPANIES),
            "sector_benchmarks": [c.to_dict() for c in sector_peers],
            "cosmos300_systems": cosmos_summary["total_projects"],
            "chain_intact": cosmos_summary["chain_intact"],
            "cosmos_terminal_sha256": cosmos_summary["terminal_sha256"],
            "megacorp_seal": megacorp_seal,
            "compliance_and_markets": compliance,
            "wealth_simulation": wealth_sim,
            "investor_panel_evaluation": pitch_eval,
        }

        if export_dir is not None:
            self._export_charter(Path(export_dir), report)

        return report

    @staticmethod
    def _export_charter(target: Path, report: dict[str, Any]) -> None:
        target.mkdir(parents=True, exist_ok=True)
        (target / "VISION_MISSION_CHARTER.md").write_text(
            f"# {report['company_name']} — Vision, Mission & Constitutional Charter\n\n"
            f"## Vision\n{report['vision']}\n\n"
            f"## Mission\n{report['mission']}\n\n"
            f"- **Primary Sector:** `{report['primary_sector']}`\n"
            f"- **Top-1,000 Benchmark Scope:** `{report['top1000_indexed']}` global companies (Past / Present / Future)\n"
            f"- **Cosmos-300 Runtime:** `{report['cosmos300_systems']}` systems (`chain_intact={report['chain_intact']}`)\n"
            f"- **Cryptographic Seal:** `{report['megacorp_seal']}`\n",
            encoding="utf-8",
        )

        peer_lines = "\n".join(
            f"| #{p['rank']} | {p['company_name']} | {p['era_origin']} | {p['gross_margin_pct']}% | {p['is_building_present']} | {p['will_build_future']} |"
            for p in report["sector_benchmarks"]
        )
        (target / "TOP_1000_INTELLIGENCE_SUMMARY.md").write_text(
            f"# Top-1,000 Global Companies Intelligence ({report['primary_sector']})\n\n"
            "| Rank | Company | Era | GM % | Present Build | Future Build |\n"
            "|---|---|---|---|---|---|\n"
            f"{peer_lines}\n",
            encoding="utf-8",
        )

        comp = report["compliance_and_markets"]
        controls = "\n".join(f"- {c}" for c in comp["mandatory_controls"])
        (target / "REGULATORY_MARKET_MATRIX.md").write_text(
            "# Global Jurisdictions, Legal Controls & Market Posture\n\n"
            f"- **Jurisdictions Checked:** {', '.join(comp['jurisdiction_codes'])}\n"
            f"- **Effective Avg Corporate Tax:** `{comp['effective_avg_corporate_tax_pct']}%`\n"
            f"- **SecurityGovernor Sign-Off Required:** `{comp['requires_security_governor_signoff']}`\n"
            f"- **Macro Regime:** `{comp['macro_environment'].get('regime')}`\n\n"
            f"## Mandatory Controls\n{controls}\n",
            encoding="utf-8",
        )

        wealth = report["wealth_simulation"]
        inv = report["investor_panel_evaluation"]
        verdict_lines = "\n".join(
            f"- **{v['name']}** (`{v['verdict']}`): {v['proposed_terms']}"
            for v in inv["investor_verdicts"]
        )
        (target / "MONETIZATION_AND_SHARKTANK_PLAYBOOK.md").write_text(
            "# Global Wealth Engine & Shark Tank / VC Playbook\n\n"
            f"- **Wealth Archetype:** `{wealth['archetype_code']}` (`{wealth['verdict']}`)\n"
            f"- **ARR Run-Rate:** `${wealth['annualized_run_rate_usd']:,.2f}` | **LTV/CAC:** `{wealth['ltv_cac_ratio']}x` | **EVA Spread (ROIC-WACC):** `{wealth['eva_spread_pct']}%`\n"
            f"- **Reconciled Collected Revenue:** `${wealth['reconciled_collected_revenue_usd']:,.2f}` | **Pipeline Value:** `${wealth['pipeline_value_usd']:,.2f}`\n"
            f"- **Pitch Ask:** `${inv['ask_usd']:,.2f}` for `{inv['offered_equity_pct']}%` (`Post-Money: ${inv['implied_post_money_usd']:,.2f}` | `Readiness: {inv['shark_readiness_score']}/100` | `Governor Status: {inv['status']}`)\n\n"
            f"## Investor & Shark Verdicts\n{verdict_lines}\n",
            encoding="utf-8",
        )

        (target / "megacorp_state.json").write_text(
            json.dumps(report, indent=2, default=str) + "\n",
            encoding="utf-8",
        )
