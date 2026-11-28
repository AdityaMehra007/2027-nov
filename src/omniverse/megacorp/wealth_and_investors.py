"""Global Money-Making Engine & Shark Tank / Venture / Institutional Investor Panel."""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Tuple

from omniverse.core.security import ActionType, ApprovalStatus, SecurityGovernor
from omniverse.megacorp.models import InvestorProfile, WealthArchetype
from omniverse.modules.opportunities.taxonomy import RevenueModel, RevenueModelCatalogue

GLOBAL_WEALTH_ARCHETYPES: Tuple[WealthArchetype, ...] = (
    WealthArchetype(
        code="AI_SAAS_COMPOUNDER",
        name="Recurring Enterprise SaaS + Usage AI Compounding",
        revenue_mechanism="Annual prepaid SaaS seats + metered LLM/workflow execution",
        typical_gross_margin_pct=82.0,
        working_capital_cycle="Negative (-365 days upfront annual cash)",
        compounding_moat="System-of-record lock-in & NDR > 125%",
        target_roic_pct=38.0,
    ),
    WealthArchetype(
        code="PAYMENT_RAIL_INTERCHANGE",
        name="Global Payment Rail & FX Take-Rate Compounder",
        revenue_mechanism="15-290 bps per transaction + FX spread + settlement float",
        typical_gross_margin_pct=74.0,
        working_capital_cycle="Daily instant T+0/T+1 merchant float",
        compounding_moat="Two-sided regulatory/issuer acceptance graph",
        target_roic_pct=34.0,
    ),
    WealthArchetype(
        code="HOLDCO_FLOAT_COMPOUNDER",
        name="Berkshire / Constellation Decentralized M&A HoldCo",
        revenue_mechanism="Low-cost insurance/retainer float reinvested into high-ROIC vertical software",
        typical_gross_margin_pct=65.0,
        working_capital_cycle="Perpetual zero-cost capital float",
        compounding_moat="Disciplined hurdle-rate (>20% IRR) serial acquisition engine",
        target_roic_pct=28.0,
    ),
    WealthArchetype(
        code="SEMICONDUCTOR_IP_ROYALTY",
        name="Silicon Design IP Licensing & Per-Wafer Royalty",
        revenue_mechanism="Upfront architecture license + perpetual per-chip volume royalty",
        typical_gross_margin_pct=94.0,
        working_capital_cycle="Asset-light zero inventory fabless model",
        compounding_moat="Instruction-set / EDA compiler toolchain lock-in",
        target_roic_pct=45.0,
    ),
    WealthArchetype(
        code="MARKETPLACE_TAKE_RATE",
        name="Two-Sided Liquidity Marketplace & Escrow",
        revenue_mechanism="8-22% GMV take-rate + promoted listings + working capital factoring",
        typical_gross_margin_pct=71.0,
        working_capital_cycle="Cash collected before supplier payout",
        compounding_moat="Cross-side buyer/supplier liquidity flywheels",
        target_roic_pct=31.0,
    ),
    WealthArchetype(
        code="SOVEREIGN_GOVTECH_CONTRACT",
        name="Multi-Year Sovereign Defense / GovTech Infrastructure",
        revenue_mechanism="Indexed multi-year SLA milestones & mission-critical maintenance",
        typical_gross_margin_pct=58.0,
        working_capital_cycle="Government milestone progress billing",
        compounding_moat="Security clearance + statutory DPI integration",
        target_roic_pct=24.0,
    ),
    WealthArchetype(
        code="QUANT_AUM_CARRY",
        name="Systematic Alpha, Market Making & 2/20 Capital",
        revenue_mechanism="2% management fee + 20% high-watermark performance + bid-ask spread",
        typical_gross_margin_pct=85.0,
        working_capital_cycle="Daily mark-to-market collateral clearing",
        compounding_moat="Proprietary microsecond execution & factor orthogonality",
        target_roic_pct=32.0,
    ),
    WealthArchetype(
        code="BENGALURU_GCC_ARBITRAGE",
        name="US Revenue / Bengaluru Sovereign Engineering Hub",
        revenue_mechanism="USD/EUR enterprise retainers fulfilled from Bengaluru R&D centers",
        typical_gross_margin_pct=76.0,
        working_capital_cycle="Monthly prepaid retainer billing",
        compounding_moat="3x talent cost-efficiency + 24/7 Agentic Forge amplification",
        target_roic_pct=42.0,
    ),
    WealthArchetype(
        code="CLEAN_GRID_PPA",
        name="Energy Generation, BESS Arbitrage & Carbon Credits",
        revenue_mechanism="Indexed 15-yr PPA + merchant peak dispatch + CBAM verified certificates",
        typical_gross_margin_pct=62.0,
        working_capital_cycle="Monthly utility settlement",
        compounding_moat="Interconnect queue seniority + lowest LCOE/LCOS",
        target_roic_pct=19.0,
    ),
    WealthArchetype(
        code="BIOTECH_PATENT_PLATFORM",
        name="Programmable Bio / mRNA Discovery & Royalty Milestones",
        revenue_mechanism="Exclusivity patent monopoly + pharma co-development upfronts & milestones",
        typical_gross_margin_pct=86.0,
        working_capital_cycle="Milestone upfront + 20-year patent tail",
        compounding_moat="Proprietary biological assay & clinical trial dataset",
        target_roic_pct=29.0,
    ),
    WealthArchetype(
        code="DATA_EXCHANGE_LICENSING",
        name="Proprietary Terminal & Financial Data Feed",
        revenue_mechanism="Per-terminal $24k/yr license + API index redistribution rights",
        typical_gross_margin_pct=88.0,
        working_capital_cycle="Annual advance subscription",
        compounding_moat="Benchmark standard status & audit compliance dependency",
        target_roic_pct=44.0,
    ),
    WealthArchetype(
        code="ROBOTICS_RAAS",
        name="Autonomous Robotics-as-a-Service (RaaS)",
        revenue_mechanism="Per-pick / per-km autonomous labor replacement SLA fee",
        typical_gross_margin_pct=64.0,
        working_capital_cycle="Hardware depreciation recovered via 12-mo SLA contracts",
        compounding_moat="Closed-loop real-world fleet sensor data flywheel",
        target_roic_pct=26.0,
    ),
)

_ARCHETYPE_BY_CODE: Dict[str, WealthArchetype] = {a.code: a for a in GLOBAL_WEALTH_ARCHETYPES}


class WealthMonetizationEngine:
    """Combines all global wealth archetypes with strict financial ledger simulation."""

    def __init__(self) -> None:
        self._catalogue = RevenueModelCatalogue()

    def list_global_wealth_archetypes(self) -> List[WealthArchetype]:
        """Return all 12 institutional wealth-compounding archetypes."""
        return list(GLOBAL_WEALTH_ARCHETYPES)

    def catalog_50_models(self) -> List[RevenueModel]:
        """Return all 50 proven monetization models from core taxonomy."""
        return self._catalogue.list_models()

    def simulate_wealth_engine(
        self,
        *,
        archetype_code: str = "AI_SAAS_COMPOUNDER",
        monthly_customers: int = 100,
        arpu_usd: float = 299.0,
        gross_margin_pct: Optional[float] = None,
        cac_usd: float = 500.0,
        monthly_churn_rate: float = 0.025,
        reconciled_cash_usd: float = 0.0,
        pipeline_value_usd: float = 0.0,
        roic_pct: Optional[float] = None,
        wacc_pct: float = 10.5,
    ) -> Dict[str, Any]:
        """Evaluate unit economics, EVA capital spread, and segregated financial totals."""
        code_norm = archetype_code.strip().upper()
        archetype = _ARCHETYPE_BY_CODE.get(code_norm)
        if archetype is None:
            raise KeyError(f"Unknown wealth archetype={archetype_code!r}")

        gm_pct = gross_margin_pct if gross_margin_pct is not None else archetype.typical_gross_margin_pct
        eff_roic = roic_pct if roic_pct is not None else archetype.target_roic_pct
        churn = max(0.002, monthly_churn_rate)
        mrr = round(monthly_customers * arpu_usd, 2)
        arr = round(mrr * 12.0, 2)
        gross_monthly_profit = arpu_usd * (gm_pct / 100.0)
        ltv = round(gross_monthly_profit / churn, 2)
        ltv_cac = round(ltv / max(1.0, cac_usd), 2)
        payback_months = round(cac_usd / max(1.0, gross_monthly_profit), 2)
        eva_spread = round(eff_roic - wacc_pct, 2)

        if eva_spread >= 10.0 and ltv_cac >= 4.0:
            verdict = "COMPOUNDING_VALUE_CREATOR"
        elif eva_spread > 0.0 and ltv_cac >= 2.0:
            verdict = "POSITIVE_UNIT_ECONOMICS_SCALE"
        else:
            verdict = "CAPITAL_DESTRUCTOR_FIX_MARGINS"

        return {
            "archetype_code": archetype.code,
            "archetype_name": archetype.name,
            "working_capital_cycle": archetype.working_capital_cycle,
            "compounding_moat": archetype.compounding_moat,
            "monthly_recurring_revenue_usd": mrr,
            "annualized_run_rate_usd": arr,
            "gross_margin_pct": round(gm_pct, 2),
            "ltv_usd": ltv,
            "cac_usd": round(cac_usd, 2),
            "ltv_cac_ratio": ltv_cac,
            "cac_payback_months": payback_months,
            "roic_pct": round(eff_roic, 2),
            "wacc_pct": round(wacc_pct, 2),
            "eva_spread_pct": eva_spread,
            "reconciled_collected_revenue_usd": round(reconciled_cash_usd, 2),
            "pipeline_value_usd": round(pipeline_value_usd, 2),
            "verdict": verdict,
        }


INVESTOR_PANEL_PROFILES: Tuple[InvestorProfile, ...] = (
    InvestorProfile(
        investor_id="SHARK_ROYALTY_OP",
        name="Mr. Wonderful (Cashflow & Royalty Shark)",
        archetype="SHARK_TANK_ROYALTY",
        typical_check_usd="$200k - $2M",
        target_return_profile="3x cash payback via per-unit royalty + minority equity kicker",
        focus_metrics=("Gross Margin >= 65%", "Immediate free cashflow", "Zero customer acquisition bloat"),
        deal_style="Offers fast cash structured as perpetual or capped royalty plus 5-10% advisory equity",
    ),
    InvestorProfile(
        investor_id="SHARK_TECH_SCALE",
        name="Mark Cuban (Tech Disruption & B2B Margin Shark)",
        archetype="SHARK_TANK_EQUITY",
        typical_check_usd="$250k - $5M",
        target_return_profile="10x-25x straight equity appreciation",
        focus_metrics=("Software moat", "Sales velocity", "Founder technical command of numbers"),
        deal_style="Strict straight-equity deals; walks away immediately on vague unit economics",
    ),
    InvestorProfile(
        investor_id="SHARK_OMNI_RETAIL",
        name="Lori Greiner (Hero-Product Distribution Shark)",
        archetype="SHARK_TANK_DISTRIBUTION",
        typical_check_usd="$150k - $1.5M",
        target_return_profile="5x-15x via QVC / mass retail & enterprise channel unlock",
        focus_metrics=("Patent/copyright moat", "Instant product clarity", "70%+ retail margin"),
        deal_style="Equity paired with instant omnichannel shelf & broadcast distribution",
    ),
    InvestorProfile(
        investor_id="SHARK_INDIA_D2C_TECH",
        name="Bengaluru / Mumbai Operator Angel (India Scale Shark)",
        archetype="SHARK_TANK_INDIA_OPERATOR",
        typical_check_usd="₹1 Cr - ₹10 Cr ($120k - $1.2M)",
        target_return_profile="15x-30x India + Global GCC corridor scaling",
        focus_metrics=("CM1/CM2 positive unit economics", "UPI conversion", "Clean GST/compliance"),
        deal_style="Clean founder-friendly equity + distribution across tier-1/tier-2 Indian hubs",
    ),
    InvestorProfile(
        investor_id="ACCEL_SEED_YC",
        name="YC / Top-Decile Pre-Seed Accelerator",
        archetype="SEED_ACCELERATOR",
        typical_check_usd="$500k",
        target_return_profile="100x+ power-law outliers via uncapped MFN + 7% fixed SAFE",
        focus_metrics=("Weekly organic user/revenue growth >= 10%", "Founder technical ship velocity"),
        deal_style="Standard $125k for 7% post-money SAFE + $375k MFN SAFE; zero board seats",
    ),
    InvestorProfile(
        investor_id="TIER1_VC_SERIES_A",
        name="Sequoia / a16z Tier-1 Venture Capital",
        archetype="VENTURE_CAPITAL_POWERLAW",
        typical_check_usd="$5M - $40M",
        target_return_profile="10x-50x fund-maker on $1B+ TAM category monopolies",
        focus_metrics=("NDR > 125%", "Rule of 40 > 60%", "Proprietary AI/network moat"),
        deal_style="1x non-participating preferred, pro-rata rights, 10-18% Series A ownership",
    ),
    InvestorProfile(
        investor_id="GROWTH_PE_BUYOUT",
        name="Thoma Bravo / KKR Software Private Equity",
        archetype="GROWTH_PRIVATE_EQUITY",
        typical_check_usd="$50M - $1B",
        target_return_profile="22%+ Net IRR / 3.0x MOIC via EBITDA expansion & rollups",
        focus_metrics=("GRR > 92%", "Rule of 50 profitability", "Deterministic cash conversion"),
        deal_style="Structured preferred or majority control recap + bolt-on M&A playbooks",
    ),
    InvestorProfile(
        investor_id="SOVEREIGN_ENDOWMENT",
        name="Sovereign Wealth & Perpetual Endowment Capital",
        archetype="SOVEREIGN_INSTITUTIONAL",
        typical_check_usd="$25M - $500M",
        target_return_profile="12%-18% compounding over 15-30 year sovereign horizons",
        focus_metrics=("DPDP/GDPR/SOX governance", "National resilience / DeepTech IP"),
        deal_style="Patient non-predatory minority equity or project-finance infrastructure debt",
    ),
)


class SharkTankInvestorPanel:
    """Simulates Shark Tank deals, VC/PE term sheets & enforces SecurityGovernor gating."""

    def __init__(self, governor: Optional[SecurityGovernor] = None) -> None:
        self.governor = governor or SecurityGovernor(strict_mode=True)

    def list_investors(self) -> List[InvestorProfile]:
        """Return all 8 Shark Tank and institutional investor profiles."""
        return list(INVESTOR_PANEL_PROFILES)

    def evaluate_pitch(
        self,
        *,
        company_name: str,
        ask_usd: float,
        offered_equity_pct: float,
        trailing_12m_revenue_usd: float = 1_000_000.0,
        growth_rate_yoy_pct: float = 100.0,
        gross_margin_pct: float = 75.0,
        net_margin_pct: float = 15.0,
        proprietary_moat: bool = True,
        royalty_per_unit_pct: float = 0.0,
        participating_preferred_multiple: float = 1.0,
        approval_request_id: Optional[str] = None,
        approval_signature: Optional[str] = None,
        governor_secret: str = "omniverse-governor-secret",
    ) -> Dict[str, Any]:
        """Score founder pitch across Shark Tank & Institutional VCs and detect deal traps."""
        if offered_equity_pct <= 0.0 or offered_equity_pct > 100.0:
            raise ValueError("offered_equity_pct must be in (0, 100]")
        implied_post_money = round(ask_usd / (offered_equity_pct / 100.0), 2)
        rev_multiple = round(implied_post_money / max(1.0, trailing_12m_revenue_usd), 2)

        # Deterministic Readiness Score out of 100
        score = 35.0
        score += min(20.0, (gross_margin_pct / 80.0) * 20.0)
        score += min(15.0, (growth_rate_yoy_pct / 120.0) * 15.0)
        score += 10.0 if net_margin_pct > 0 else 0.0
        score += 10.0 if proprietary_moat else 0.0
        score += 10.0 if rev_multiple <= 12.0 else max(0.0, 10.0 - (rev_multiple - 12.0) * 0.5)
        readiness = round(min(100.0, max(0.0, score)), 2)

        trap_warnings: List[str] = []
        if royalty_per_unit_pct > 0.0:
            trap_warnings.append(
                f"ROYALTY_DRAG_TRAP: {royalty_per_unit_pct}% per-unit royalty drains operating cashflow; cap payback at <= 1.5x or decline."
            )
        if participating_preferred_multiple > 1.0:
            trap_warnings.append(
                f"LIQUIDATION_PREF_TRAP: {participating_preferred_multiple}x participating preference double-dips exit proceeds; negotiate 1x non-participating."
            )
        if offered_equity_pct >= 25.0:
            trap_warnings.append(
                "DEAD_EQUITY_DILUTION_RISK: Giving >=25% early severely hurts Series A founder incentives."
            )

        investor_verdicts: List[Dict[str, Any]] = []
        for inv in INVESTOR_PANEL_PROFILES:
            if inv.archetype == "SHARK_TANK_ROYALTY":
                offer = f"${ask_usd:,.0f} for {max(3.0, offered_equity_pct * 0.5):.1f}% + {max(2.0, royalty_per_unit_pct or 3.0):.1f}% capped royalty"
                verdict = "BID_STRUCTURED_ROYALTY" if gross_margin_pct >= 60.0 else "OUT_LOW_MARGIN"
            elif inv.archetype.startswith("SHARK_TANK"):
                counter_eq = min(30.0, round(offered_equity_pct * 1.4, 1))
                offer = f"${ask_usd:,.0f} for {offered_equity_pct:.1f}% (counter up to {counter_eq}%)"
                verdict = "SHARK_BID_IN" if readiness >= 65.0 else "SHARK_OUT_PROVE_TRACTION"
            elif inv.archetype == "VENTURE_CAPITAL_POWERLAW":
                offer = f"Lead check up to ${max(ask_usd, 2_000_000.0):,.0f} (1x non-participating pref, 10-15%)"
                verdict = "TERM_SHEET_ELIGIBLE" if (growth_rate_yoy_pct >= 80.0 and proprietary_moat) else "WATCHLIST_NEXT_QUARTER"
            elif inv.archetype == "GROWTH_PRIVATE_EQUITY":
                offer = f"Growth buyout / structured equity on EV/Rev {min(8.0, rev_multiple):.1f}x"
                verdict = "PE_FIT" if (trailing_12m_revenue_usd >= 1_000_000.0 and net_margin_pct >= 10.0) else "TOO_EARLY_FOR_PE"
            else:
                offer = f"Institutional alignment check ${ask_usd:,.0f} under 1x clean governance"
                verdict = "ALIGNED" if readiness >= 60.0 else "PASS"

            investor_verdicts.append(
                {
                    "investor_id": inv.investor_id,
                    "name": inv.name,
                    "archetype": inv.archetype,
                    "verdict": verdict,
                    "proposed_terms": offer,
                }
            )

        # Air-Gapped Security Governor Gate for Capital Raises > $10,000 USD
        requires_gate = self.governor.strict_mode and ask_usd > SecurityGovernor.CAPITAL_THRESHOLD_USD
        status = "APPROVED_FOR_TERM_SHEET"
        req_id_out: Optional[str] = approval_request_id

        if requires_gate:
            verified = False
            if approval_request_id and approval_signature:
                verified = self.governor.verify_and_grant_signature(
                    approval_request_id,
                    approval_signature,
                    governor_secret,
                )
            if not verified:
                req_id_out = self.governor.request_approval(
                    ActionType.FINANCIAL_TRANSFER,
                    details={
                        "company_name": company_name,
                        "ask_usd": ask_usd,
                        "offered_equity_pct": offered_equity_pct,
                        "implied_post_money_usd": implied_post_money,
                    },
                )
                status = ApprovalStatus.REQUIRES_APPROVAL.value
                status = "GATED_PENDING_APPROVAL"

        return {
            "company_name": company_name,
            "ask_usd": round(ask_usd, 2),
            "offered_equity_pct": round(offered_equity_pct, 2),
            "implied_post_money_usd": implied_post_money,
            "revenue_multiple": rev_multiple,
            "shark_readiness_score": readiness,
            "trap_warnings": trap_warnings,
            "investor_verdicts": investor_verdicts,
            "status": status,
            "approval_request_id": req_id_out,
        }
