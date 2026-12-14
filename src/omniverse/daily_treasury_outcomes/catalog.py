"""Past, Present & Future Incomes, Outcomes & 74 Global Money Mechanisms Catalog (ADR-0020 / V14B)."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

from omniverse.global_money.calculator import PROFIT_LADDER_LEVELS
from omniverse.global_money.universe_and_geo import GLOBAL_MONEY_UNIVERSE


@dataclass(frozen=True)
class IncomeEraArchetype:
    """One historical (PAST), modern (PRESENT), or frontier (FUTURE) income creation mechanism."""

    archetype_id: str
    era: str
    era_window: str
    title: str
    settlement_rail: str
    value_exchanged: str
    unit_economics_lever: str
    working_capital_cycle_days: int
    typical_gross_margin_band_pct: str
    automation_readiness_pct: int
    daily_repeatability_score: int
    speculative_guarantee: bool
    script_slug: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class OutcomeModel:
    """One Past/Present/Future outcome, leakage, or measurable value-delivery model."""

    outcome_id: str
    era: str
    category: str
    financial_impact_direction: str
    title: str
    quantified_formula: str
    mitigation_or_proof_protocol: str
    daily_monitoring_metric: str
    target_benchmark: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


INCOMES_EVOLUTION_18: tuple[IncomeEraArchetype, ...] = (
    # PAST (6 archetypes: 3000 BCE - 1970 CE)
    IncomeEraArchetype(
        archetype_id="IN-01",
        era="PAST",
        era_window="3000 BCE - 600 BCE",
        title="Agrarian Surplus & Granary Commodity Settlement",
        settlement_rail="Physical grain tallies, clay tablets, silver hacksilver weight",
        value_exchanged="Caloric surplus, textile staples, storage security",
        unit_economics_lever="Seed-to-yield multiplier minus spoilage & storage rent",
        working_capital_cycle_days=180,
        typical_gross_margin_band_pct="15% - 30%",
        automation_readiness_pct=5,
        daily_repeatability_score=25,
        speculative_guarantee=False,
        script_slug="agrarian_surplus_barter",
    ),
    IncomeEraArchetype(
        archetype_id="IN-02",
        era="PAST",
        era_window="500 CE - 1600 CE",
        title="Guild Apprenticeship & Artisanal Craft Fee-for-Work",
        settlement_rail="Minted gold/silver specie & town guild tokens",
        value_exchanged="Bespoke metalwork, masonry, navigation, manuscript labor",
        unit_economics_lever="Hourly artisanal scarcity capped by physical hand-hours",
        working_capital_cycle_days=30,
        typical_gross_margin_band_pct="35% - 55%",
        automation_readiness_pct=10,
        daily_repeatability_score=45,
        speculative_guarantee=False,
        script_slug="guild_artisanal_craft",
    ),
    IncomeEraArchetype(
        archetype_id="IN-03",
        era="PAST",
        era_window="1100 CE - 1750 CE",
        title="Hundi & Venetian Bills of Exchange Trade Finance",
        settlement_rail="Cross-border promissory bills, banker-house clearing",
        value_exchanged="Safe long-distance capital settlement & cargo underwriting",
        unit_economics_lever="Spread across spatial liquidity shortages minus default risk",
        working_capital_cycle_days=75,
        typical_gross_margin_band_pct="20% - 40%",
        automation_readiness_pct=20,
        daily_repeatability_score=55,
        speculative_guarantee=False,
        script_slug="bills_of_exchange_hundi",
    ),
    IncomeEraArchetype(
        archetype_id="IN-04",
        era="PAST",
        era_window="1602 CE - 1900 CE",
        title="Joint-Stock Equity & Industrial Dividend Pooling",
        settlement_rail="Ledger share transfers & bank clearing drafts",
        value_exchanged="Pooled high-capex risk sharing & residual cashflow rights",
        unit_economics_lever="Compound capital scale plus secondary-market liquidity",
        working_capital_cycle_days=90,
        typical_gross_margin_band_pct="12% - 28%",
        automation_readiness_pct=35,
        daily_repeatability_score=60,
        speculative_guarantee=False,
        script_slug="joint_stock_dividends",
    ),
    IncomeEraArchetype(
        archetype_id="IN-05",
        era="PAST",
        era_window="1780 CE - 1950 CE",
        title="Standardized Factory Throughput & Assembly Margin",
        settlement_rail="Central-bank fiat checks & double-entry commercial ledgers",
        value_exchanged="Interchangeable mass-produced physical goods",
        unit_economics_lever="Declining marginal unit cost along Wright's learning curve",
        working_capital_cycle_days=45,
        typical_gross_margin_band_pct="25% - 45%",
        automation_readiness_pct=45,
        daily_repeatability_score=75,
        speculative_guarantee=False,
        script_slug="industrial_factory_margin",
    ),
    IncomeEraArchetype(
        archetype_id="IN-06",
        era="PAST",
        era_window="1900 CE - 1975 CE",
        title="Metered Utilities & Branded Franchise Royalty Systems",
        settlement_rail="Monthly paper invoicing, clearinghouse ACH precursors",
        value_exchanged="Reliable power/telecom access & replicable operating playbooks",
        unit_economics_lever="Predictable recurring subscription revenue atop fixed grid capex",
        working_capital_cycle_days=30,
        typical_gross_margin_band_pct="40% - 65%",
        automation_readiness_pct=55,
        daily_repeatability_score=85,
        speculative_guarantee=False,
        script_slug="metered_utilities_franchises",
    ),
    # PRESENT (6 archetypes: 1995 - 2026)
    IncomeEraArchetype(
        archetype_id="IN-07",
        era="PRESENT",
        era_window="2010 - 2026+",
        title="Cross-Border B2B SaaS & Enterprise Annual Retainers",
        settlement_rail="Stripe, Wise, RazorpayX FX, 0% GST Export LUT wires",
        value_exchanged="Automated workflow reliability & compliance uptime for SMB/Enterprise",
        unit_economics_lever="Near-zero marginal replication cost + Net Dollar Retention > 105%",
        working_capital_cycle_days=7,
        typical_gross_margin_band_pct="78% - 92%",
        automation_readiness_pct=88,
        daily_repeatability_score=95,
        speculative_guarantee=False,
        script_slug="cross_border_b2b_saas",
    ),
    IncomeEraArchetype(
        archetype_id="IN-08",
        era="PRESENT",
        era_window="2020 - 2026+",
        title="Productized AI Engineering & Cloud Cost-Audit Sprints",
        settlement_rail="USD/EUR milestone invoices, Section 44ADA digital receipts",
        value_exchanged="Verified cloud/latency savings & shipped production systems",
        unit_economics_lever="Reusable templates + Bengaluru cost base billing global value",
        working_capital_cycle_days=14,
        typical_gross_margin_band_pct="70% - 88%",
        automation_readiness_pct=75,
        daily_repeatability_score=82,
        speculative_guarantee=False,
        script_slug="productized_engineering_sprints",
    ),
    IncomeEraArchetype(
        archetype_id="IN-09",
        era="PRESENT",
        era_window="2020 - 2026+",
        title="Remote Dollarized Principal Engineering & Fractional Leadership",
        settlement_rail="Deel, Remote.com, direct SWIFT/LRS compliant retainers",
        value_exchanged="Executive architecture, reliability, and shipping velocity",
        unit_economics_lever="High deterministic base cashflow funding proprietary IP",
        working_capital_cycle_days=15,
        typical_gross_margin_band_pct="85% - 96%",
        automation_readiness_pct=40,
        daily_repeatability_score=92,
        speculative_guarantee=False,
        script_slug="remote_dollarized_engineering",
    ),
    IncomeEraArchetype(
        archetype_id="IN-10",
        era="PRESENT",
        era_window="2018 - 2026+",
        title="India DPI Micro-Commerce & Recurring Mandate Rail",
        settlement_rail="UPI 2.0 AutoPay, ONDC open protocol, Account Aggregator",
        value_exchanged="Frictionless instant domestic SaaS, tools & micro-services",
        unit_economics_lever="Near-zero UPI MDR converting long-tail SMB volume daily",
        working_capital_cycle_days=1,
        typical_gross_margin_band_pct="60% - 85%",
        automation_readiness_pct=90,
        daily_repeatability_score=96,
        speculative_guarantee=False,
        script_slug="india_dpi_upi_ondc",
    ),
    IncomeEraArchetype(
        archetype_id="IN-11",
        era="PRESENT",
        era_window="2015 - 2026+",
        title="Programmatic Developer APIs, SDKs & Usage-Metered Tooling",
        settlement_rail="Prepaid API credits, usage-metered webhook billing",
        value_exchanged="Deterministic validation, data enrichment, and compliance APIs",
        unit_economics_lever="Self-serve PLG acquisition compounding daily per API request",
        working_capital_cycle_days=2,
        typical_gross_margin_band_pct="75% - 90%",
        automation_readiness_pct=94,
        daily_repeatability_score=94,
        speculative_guarantee=False,
        script_slug="programmatic_developer_apis",
    ),
    IncomeEraArchetype(
        archetype_id="IN-12",
        era="PRESENT",
        era_window="2015 - 2026+",
        title="Idle Treasury Yield Sweep (Bank Auto-Sweep & T-Bill Reserves)",
        settlement_rail="Regulated scheduled bank sweep, RBI Retail Direct T-Bills",
        value_exchanged="Inflation-offsetting liquidity reserve on genuinely settled cash",
        unit_economics_lever="Risk-managed yield ONLY after core operating cashflow settles",
        working_capital_cycle_days=1,
        typical_gross_margin_band_pct="95% - 99% of yield",
        automation_readiness_pct=85,
        daily_repeatability_score=90,
        speculative_guarantee=False,
        script_slug="treasury_cash_sweep_tbills",
    ),
    # FUTURE (6 archetypes: 2026 - 2035+)
    IncomeEraArchetype(
        archetype_id="IN-13",
        era="FUTURE",
        era_window="2026 - 2032+",
        title="Verifiable Agentic Workflow-as-a-Service (Signed SLA Outputs)",
        settlement_rail="Automated enterprise API billing with SHA-256 execution receipts",
        value_exchanged="Audited end-to-end back-office QA, compliance, and ops throughput",
        unit_economics_lever="Token/eval cost drops while fixed B2B workflow value holds",
        working_capital_cycle_days=7,
        typical_gross_margin_band_pct="72% - 88%",
        automation_readiness_pct=92,
        daily_repeatability_score=93,
        speculative_guarantee=False,
        script_slug="verifiable_agentic_workflows",
    ),
    IncomeEraArchetype(
        archetype_id="IN-14",
        era="FUTURE",
        era_window="2026 - 2035+",
        title="Machine-to-Machine Compute, Model Routing & Latency Clearing",
        settlement_rail="Sub-cent metered HTTP/L402/enterprise credit escrow",
        value_exchanged="Cheapest SLA-compliant LLM routing across local/cloud tiers",
        unit_economics_lever="Automated gross-margin floor via OmniRoute tier arbitrage",
        working_capital_cycle_days=3,
        typical_gross_margin_band_pct="55% - 80%",
        automation_readiness_pct=96,
        daily_repeatability_score=91,
        speculative_guarantee=False,
        script_slug="m2m_compute_router_clearing",
    ),
    IncomeEraArchetype(
        archetype_id="IN-15",
        era="FUTURE",
        era_window="2026 - 2035+",
        title="Outcome-Indexed B2B Contracts (Verified Savings Share)",
        settlement_rail="Milestone escrow released upon SQL/telemetry outcome proof",
        value_exchanged="Mathematically proven cloud, fraud, or DSO leakage recovered",
        unit_economics_lever="Uncapped enterprise ticket sizes tied directly to ROI",
        working_capital_cycle_days=14,
        typical_gross_margin_band_pct="80% - 92%",
        automation_readiness_pct=78,
        daily_repeatability_score=80,
        speculative_guarantee=False,
        script_slug="outcome_indexed_b2b_sla",
    ),
    IncomeEraArchetype(
        archetype_id="IN-16",
        era="FUTURE",
        era_window="2026 - 2033+",
        title="Real-Time e-Invoice Verification & Instant Working-Capital Clearing",
        settlement_rail="OCEN / TReDS / Account Aggregator verified B2B settlement",
        value_exchanged="Converting 60-day SME receivables into same-day audited liquidity",
        unit_economics_lever="Software verification fee per settled B2B invoice without balance-sheet risk",
        working_capital_cycle_days=2,
        typical_gross_margin_band_pct="70% - 86%",
        automation_readiness_pct=88,
        daily_repeatability_score=87,
        speculative_guarantee=False,
        script_slug="realtime_einvoice_clearing",
    ),
    IncomeEraArchetype(
        archetype_id="IN-17",
        era="FUTURE",
        era_window="2026 - 2035+",
        title="Autonomous Zero-Trust SBOM & Supply-Chain Patch Subscriptions",
        settlement_rail="Annual enterprise security licensing + continuous CI attestation",
        value_exchanged="Cryptographic Merkle/HMAC proof blocking supply-chain tampering",
        unit_economics_lever="Compliance urgency + zero marginal validation cost per repo",
        working_capital_cycle_days=10,
        typical_gross_margin_band_pct="82% - 94%",
        automation_readiness_pct=91,
        daily_repeatability_score=89,
        speculative_guarantee=False,
        script_slug="autonomous_sbom_security",
    ),
    IncomeEraArchetype(
        archetype_id="IN-18",
        era="FUTURE",
        era_window="2027 - 2035+",
        title="Sovereign Microgrid, Clean-Compute & Carbon Telemetry Settlement",
        settlement_rail="Regulated grid dispatch settlement & audited carbon registries",
        value_exchanged="Peak-load balancing for edge inference clusters and industrial estates",
        unit_economics_lever="Energy-to-compute scheduling spread with hardware-attested uptime",
        working_capital_cycle_days=15,
        typical_gross_margin_band_pct="35% - 60%",
        automation_readiness_pct=86,
        daily_repeatability_score=84,
        speculative_guarantee=False,
        script_slug="clean_compute_grid_telemetry",
    ),
)

OUTCOMES_MATRIX_18: tuple[OutcomeModel, ...] = (
    # PAST (6)
    OutcomeModel(
        outcome_id="OUT-01",
        era="PAST",
        category="MONETARY_DEBASEMENT",
        financial_impact_direction="COST_LEAKAGE",
        title="Debased Coinage & Transit Spoilage Haircut",
        quantified_formula="real_value = face_value * (1 - purity_haircut - transit_loss_pct)",
        mitigation_or_proof_protocol="Assay weights + diversified convoy routing + verified bills of exchange",
        daily_monitoring_metric="settlement_purity_ratio",
        target_benchmark=">= 0.995 settled bullion parity",
    ),
    OutcomeModel(
        outcome_id="OUT-02",
        era="PAST",
        category="GUILD_RENT_TAX",
        financial_impact_direction="COST_LEAKAGE",
        title="Monopoly Guild Tolls & Sovereign Charter Extraction",
        quantified_formula="margin_drag = guild_levy + customs_tariff + monopoly_licensing_fee",
        mitigation_or_proof_protocol="Direct customer contracts + open port trade hubs",
        daily_monitoring_metric="take_home_retention_pct",
        target_benchmark=">= 70% retained net contribution",
    ),
    OutcomeModel(
        outcome_id="OUT-03",
        era="PAST",
        category="SEASONAL_LIQUIDITY",
        financial_impact_direction="COST_LEAKAGE",
        title="Harvest-Cycle Working Capital Gap & Predatory Debt Drag",
        quantified_formula="interest_leak = borrowed_bridge_capital * annualized_usury_rate * (cycle_days / 365)",
        mitigation_or_proof_protocol="Maintain multi-month cash buffer; eliminate negative-carry debt",
        daily_monitoring_metric="debt_service_coverage_ratio",
        target_benchmark="Zero predatory short-term debt",
    ),
    OutcomeModel(
        outcome_id="OUT-04",
        era="PAST",
        category="VALUE_OUTCOME",
        financial_impact_direction="VALUE_OUTCOME",
        title="Verified Granary & Cargo Arrival Proof",
        quantified_formula="settled_outcome = delivered_units_passing_weight_assay / contracted_units",
        mitigation_or_proof_protocol="Dual-key tallies matched before final silver settlement",
        daily_monitoring_metric="delivered_quality_pass_pct",
        target_benchmark=">= 99% contracted delivery",
    ),
    OutcomeModel(
        outcome_id="OUT-05",
        era="PAST",
        category="VALUE_OUTCOME",
        financial_impact_direction="VALUE_OUTCOME",
        title="Interchangeable Part Yield & Industrial Scrap Reduction",
        quantified_formula="unit_savings = (legacy_scrap_rate - gauge_controlled_scrap_rate) * unit_cost",
        mitigation_or_proof_protocol="Go/no-go tolerance gauges on every batch step",
        daily_monitoring_metric="first_pass_yield_pct",
        target_benchmark=">= 98% batch acceptance",
    ),
    OutcomeModel(
        outcome_id="OUT-06",
        era="PAST",
        category="VALUE_OUTCOME",
        financial_impact_direction="VALUE_OUTCOME",
        title="Actuarial Marine & Property Risk Mutualization",
        quantified_formula="expected_solvency = reserve_pool - (loss_frequency * severity)",
        mitigation_or_proof_protocol="Empirical mortality/voyage loss tables prior to underwriting",
        daily_monitoring_metric="reserve_solvency_ratio",
        target_benchmark=">= 1.5x catastrophic loss buffer",
    ),
    # PRESENT (6)
    OutcomeModel(
        outcome_id="OUT-07",
        era="PRESENT",
        category="TAX_COMPLIANCE",
        financial_impact_direction="COST_LEAKAGE",
        title="India FY26-27 Income Tax, 87A 12L Rebate & 44ADA Shield Optimization",
        quantified_formula="tax_saved = regular_slab_tax(gross) - section_44ada_new_regime_tax(gross * 0.50)",
        mitigation_or_proof_protocol=">=95% digital receipts <=75L qualifying for Section 44ADA; CA sign-off",
        daily_monitoring_metric="tax_escrow_reserve_pct",
        target_benchmark="100% advance tax funded in separate escrow",
    ),
    OutcomeModel(
        outcome_id="OUT-08",
        era="PRESENT",
        category="FX_SPREAD",
        financial_impact_direction="COST_LEAKAGE",
        title="Cross-Border FX Spread & Payment Gateway MDR Bleed",
        quantified_formula="fx_bleed_inr = monthly_usd_volume * rate_inr * (retail_bank_spread_pct - wisefx_spread_pct)",
        mitigation_or_proof_protocol="Transparent mid-market multi-currency rail + FIRA documentation",
        daily_monitoring_metric="effective_fx_gateway_fee_pct",
        target_benchmark="<= 1.2% total collection + FX friction",
    ),
    OutcomeModel(
        outcome_id="OUT-09",
        era="PRESENT",
        category="GST_LOCKUP",
        financial_impact_direction="COST_LEAKAGE",
        title="Export Services 0% GST LUT vs 18% Working-Capital Lockup",
        quantified_formula="working_capital_freed = export_turnover * 0.18 * (refund_lag_days / 365)",
        mitigation_or_proof_protocol="File annual GST Letter of Undertaking (LUT) prior to export invoicing",
        daily_monitoring_metric="lut_compliance_status",
        target_benchmark="0% GST charged on valid export LUT invoices",
    ),
    OutcomeModel(
        outcome_id="OUT-10",
        era="PRESENT",
        category="WORKING_CAPITAL_DSO",
        financial_impact_direction="COST_LEAKAGE",
        title="Accounts Receivable DSO Delay & Cash-Conversion Freeze",
        quantified_formula="trapped_cash_inr = (monthly_revenue_inr / 30) * max(0, receivable_days - payable_days)",
        mitigation_or_proof_protocol="50% upfront milestone or prepaid card/UPI AutoPay before delivery",
        daily_monitoring_metric="days_sales_outstanding",
        target_benchmark="DSO <= 14 days on B2B retainers",
    ),
    OutcomeModel(
        outcome_id="OUT-11",
        era="PRESENT",
        category="CLOUD_WASTE",
        financial_impact_direction="COST_LEAKAGE",
        title="Unmonitored LLM Token Burn & Idle Cloud Instance Leakage",
        quantified_formula="gross_margin_saved = (unrouted_frontier_spend - tier_routed_spend) / revenue",
        mitigation_or_proof_protocol="OmniRoute Gateway cheap-tier routing + strict hard daily token cap",
        daily_monitoring_metric="inference_cogs_pct_of_revenue",
        target_benchmark="<= 8% SaaS revenue spent on inference/cloud",
    ),
    OutcomeModel(
        outcome_id="OUT-12",
        era="PRESENT",
        category="CLIENT_ROI_OUTCOME",
        financial_impact_direction="VALUE_OUTCOME",
        title="Measurable B2B Client Payback & Pipeline Conversion Outcome",
        quantified_formula="client_net_gain = (hours_saved * loaded_rate + cost_cut + net_rev) - vendor_fee",
        mitigation_or_proof_protocol="Deliver before/after SQL telemetry & 3x payback proof inside 90 days",
        daily_monitoring_metric="verified_client_payback_days",
        target_benchmark="<= 60 days verified client payback",
    ),
    # FUTURE (6)
    OutcomeModel(
        outcome_id="OUT-13",
        era="FUTURE",
        category="RUIN_SPECULATION_TRAP",
        financial_impact_direction="COST_LEAKAGE",
        title="Speculative Leverage & 'Guaranteed Return' Counterparty Wipeout",
        quantified_formula="geometric_growth = arithmetic_mean - 0.5 * variance^2 (kelly ruin when leverage > threshold)",
        mitigation_or_proof_protocol="Hard ban on guaranteed-return promises, martingale, or unhedged leverage",
        daily_monitoring_metric="speculative_leverage_exposure_pct",
        target_benchmark="0.0% unapproved speculative exposure",
    ),
    OutcomeModel(
        outcome_id="OUT-14",
        era="FUTURE",
        category="AGENT_SPEND_RUNAWAY",
        financial_impact_direction="COST_LEAKAGE",
        title="Autonomous Agent Loop Runaway & Indirect Prompt-Injection Drain",
        quantified_formula="prevented_loss = blocked_unbounded_loops + halted_unauthorized_transfers",
        mitigation_or_proof_protocol="SecurityGovernor HITL queue + circuit breaker on 5x errors + SQL AST block",
        daily_monitoring_metric="governor_blocked_violations_count",
        target_benchmark="Zero bypassed HITL financial approvals",
    ),
    OutcomeModel(
        outcome_id="OUT-15",
        era="FUTURE",
        category="AGENTIC_SLA_OUTCOME",
        financial_impact_direction="VALUE_OUTCOME",
        title="Cryptographically Proven Agentic Task Outcome & Replay Audit",
        quantified_formula="sla_settlement = eligible_runs * verified_golden_eval_pass_rate",
        mitigation_or_proof_protocol="SHA-256 hash-chained audit logs + Golden 100 Eval regression score >= 99%",
        daily_monitoring_metric="golden_eval_pass_rate_pct",
        target_benchmark=">= 99% deterministic workflow pass",
    ),
    OutcomeModel(
        outcome_id="OUT-16",
        era="FUTURE",
        category="TREASURY_ESCROW_OUTCOME",
        financial_impact_direction="VALUE_OUTCOME",
        title="Real-Time Cash-vs-Pipeline Separation & Instant Tax Escrow",
        quantified_formula="spendable_cash = reconciled_collected_bank_inr - tax_reserve - 6m_runway_floor",
        mitigation_or_proof_protocol="Strict ledger rule blocking Pipeline/Sandbox from treasury drawdown",
        daily_monitoring_metric="real_settled_vs_pipeline_divergence",
        target_benchmark="Zero confusion between pipeline and settled cash",
    ),
    OutcomeModel(
        outcome_id="OUT-17",
        era="FUTURE",
        category="SBOM_PROVENANCE_OUTCOME",
        financial_impact_direction="VALUE_OUTCOME",
        title="Zero-Trust Artifact Merkle Provenance & Uptime Warranty",
        quantified_formula="enterprise_trust_premium = retention_uplift_pct * acv_inr",
        mitigation_or_proof_protocol="Merkle + HMAC-SHA256 SBOM verification gate before every release",
        daily_monitoring_metric="sbom_verification_integrity_pct",
        target_benchmark="100% artifact hash-chain verification",
    ),
    OutcomeModel(
        outcome_id="OUT-18",
        era="FUTURE",
        category="AUTONOMOUS_UNIT_ECON",
        financial_impact_direction="VALUE_OUTCOME",
        title="Continuous Daily Treasury Margin & Cash-Cycle Compression",
        quantified_formula="daily_free_cash = (settled_rev - cogs - opex - tax_reserve) / 30",
        mitigation_or_proof_protocol="Automated daily checkpoint review against 11 Profit Ladder milestones",
        daily_monitoring_metric="net_free_cash_conversion_pct",
        target_benchmark=">= 65% contribution margin converting to settled cash",
    ),
)


def list_incomes_evolution_18() -> tuple[IncomeEraArchetype, ...]:
    """Return all 18 Past, Present, and Future income archetypes."""
    return INCOMES_EVOLUTION_18


def list_outcomes_matrix_18() -> tuple[OutcomeModel, ...]:
    """Return all 18 Past, Present, and Future outcome and leakage models."""
    return OUTCOMES_MATRIX_18


def _serialize_global_mechanism(m: Any) -> dict[str, Any]:
    if hasattr(m, "to_dict"):
        return dict(m.to_dict())
    univ = getattr(m, "universe", "")
    univ_str = univ.value if hasattr(univ, "value") else str(univ)
    return {
        "mechanism_id": str(getattr(m, "mechanism_id", "")),
        "universe": univ_str,
        "name": str(getattr(m, "name", "")),
        "who_pays": str(getattr(m, "who_pays", "")),
        "what_is_sold": str(getattr(m, "what_is_sold", "")),
        "value_created": str(getattr(m, "value_created", "")),
        "how_money_reaches_owner": str(getattr(m, "how_money_reaches_owner", "")),
        "startup_capital_band_inr": str(getattr(m, "startup_capital_band_inr", "")),
        "gross_margin_band_pct": str(getattr(m, "gross_margin_band_pct", "")),
        "automation_potential_pct": int(getattr(m, "automation_potential_pct", 0)),
        "is_speculative_guaranteed": bool(getattr(m, "is_speculative_guaranteed", False)),
    }


def list_all_global_incomes_and_outcomes() -> dict[str, Any]:
    """Return unified inventory of 18 Era Incomes, 18 Era Outcomes, 74 Global Money mechanisms, and 11 Profit Ladder rungs."""
    incomes = [item.to_dict() for item in INCOMES_EVOLUTION_18]
    outcomes = [item.to_dict() for item in OUTCOMES_MATRIX_18]
    mechanisms = [_serialize_global_mechanism(m) for m in GLOBAL_MONEY_UNIVERSE]
    ladder = [lvl.to_dict() if hasattr(lvl, "to_dict") else asdict(lvl) for lvl in PROFIT_LADDER_LEVELS]

    era_counts: dict[str, int] = {"PAST": 0, "PRESENT": 0, "FUTURE": 0}
    for inc in INCOMES_EVOLUTION_18:
        era_counts[inc.era] = era_counts.get(inc.era, 0) + 1

    outcome_direction_counts: dict[str, int] = {"VALUE_OUTCOME": 0, "COST_LEAKAGE": 0}
    for out in OUTCOMES_MATRIX_18:
        outcome_direction_counts[out.financial_impact_direction] = (
            outcome_direction_counts.get(out.financial_impact_direction, 0) + 1
        )

    return {
        "incomes_evolution_18": incomes,
        "outcomes_matrix_18": outcomes,
        "global_money_universe_74": mechanisms,
        "profit_ladder_11": ladder,
        "totals": {
            "incomes_evolution_count": len(incomes),
            "outcomes_matrix_count": len(outcomes),
            "global_money_mechanisms_count": len(mechanisms),
            "profit_ladder_levels_count": len(ladder),
            "era_distribution": era_counts,
            "outcome_direction_distribution": outcome_direction_counts,
            "zero_speculative_guarantees": all(not m["is_speculative_guaranteed"] for m in mechanisms)
            and all(not i.speculative_guarantee for i in INCOMES_EVOLUTION_18),
        },
    }


__all__ = [
    "INCOMES_EVOLUTION_18",
    "OUTCOMES_MATRIX_18",
    "IncomeEraArchetype",
    "OutcomeModel",
    "list_all_global_incomes_and_outcomes",
    "list_incomes_evolution_18",
    "list_outcomes_matrix_18",
]
