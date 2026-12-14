"""Canonical data models and strict semantic schemas for THE GLOBAL MONEY ENGINE (ADR-0009)."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from enum import Enum
from typing import Any


class ScenarioType(str, Enum):
    LOW = "LOW"
    BASE = "BASE"
    HIGH = "HIGH"


class DataBasis(str, Enum):
    ACTUAL = "ACTUAL"
    REPORTED_BENCHMARK = "REPORTED_BENCHMARK"
    ESTIMATED = "ESTIMATED"
    PROJECTED = "PROJECTED"


class IncomeUniverse(str, Enum):
    A_EMPLOYMENT = "A_EMPLOYMENT_AND_PROFESSIONAL"
    B_FREELANCING = "B_FREELANCING_AND_SERVICES"
    C_BUSINESSES = "C_BUSINESSES_AND_ENTREPRENEURSHIP"
    D_INTERNET_DIGITAL = "D_INTERNET_AND_DIGITAL"
    E_ASSET_INVESTMENTS = "E_ASSET_AND_INVESTMENT"
    F_ADVANCED_MODELS = "F_ADVANCED_MODELS"


class GeoMarket(str, Enum):
    BENGALURU = "BENGALURU"
    INDIA = "INDIA"
    GLOBAL = "GLOBAL"


GeographyTier = GeoMarket


@dataclass(frozen=True)
class ProfitLadderLevel:
    """Single target rung in the 11-level ₹1/day to ₹1,00,000/day progression."""

    level: int
    label: str
    daily_net_profit_inr: float
    monthly_30d_equivalent_inr: float
    annual_365d_equivalent_inr: float
    usd_per_day_ref: float

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class UnitEconomicsInput:
    """Inputs for computing full 27-metric unit economics & CFO income statement."""

    model_name: str
    initial_investment_inr: float = 0.0
    startup_costs_inr: float = 0.0
    monthly_fixed_expenses_inr: float = 0.0
    variable_cost_per_unit_inr: float = 0.0
    selling_price_inr: float = 0.0
    monthly_units_sold: int = 1
    cac_inr: float = 0.0
    avg_customer_lifespan_months: float = 6.0
    is_recurring: bool = False
    owner_draw_ratio: float = 0.70
    receivable_days: int = 0
    payable_days: int = 15
    tax_mode: str = "NEW_REGIME"


@dataclass(frozen=True)
class UnitEconomicsResult:
    """Complete financial and unit-economics snapshot with strict semantic separation."""

    model_name: str
    initial_investment_inr: float
    startup_costs_inr: float
    monthly_fixed_expenses_inr: float
    variable_cost_per_unit_inr: float
    selling_price_inr: float
    monthly_units_sold: int
    daily_transactions: float
    monthly_revenue_inr: float
    weekly_revenue_inr: float
    daily_revenue_inr: float
    annual_revenue_inr: float
    cogs_monthly_inr: float
    gross_profit_monthly_inr: float
    gross_margin_pct: float
    operating_expenses_monthly_inr: float
    operating_profit_monthly_inr: float
    taxes_monthly_inr: float
    net_profit_monthly_inr: float
    net_profit_annual_inr: float
    daily_net_profit_inr: float
    net_margin_pct: float
    owner_take_home_annual_inr: float
    arr_inr: float
    estimated_valuation_inr: float
    break_even_units: int
    working_capital_inr: float
    cash_conversion_cycle_days: int
    roic_pct: float
    cac_inr: float
    ltv_inr: float
    ltv_cac_ratio: float
    payback_months: float
    data_basis: str = DataBasis.ESTIMATED.value

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class LadderLevelPlan:
    """Reverse-solved customer volume and revenue plan for one profit rung."""

    level: int
    offer_name: str
    target_daily_net_profit_inr: float
    achieved_daily_net_profit_inr: float
    required_monthly_units: int
    required_daily_transactions: float
    required_monthly_revenue_inr: float
    required_monthly_net_profit_inr: float
    estimated_monthly_tax_inr: float
    required_working_capital_inr: float

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class MoneyMechanism:
    """One legitimate revenue mechanism mapped across the 6 global universes."""

    mechanism_id: str
    universe: IncomeUniverse
    name: str
    who_pays: str
    what_is_sold: str
    value_created: str
    how_money_reaches_owner: str
    startup_capital_band_inr: str
    gross_margin_band_pct: str
    automation_potential_pct: int
    is_speculative_guaranteed: bool = False

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["universe"] = self.universe.value
        return d


@dataclass(frozen=True)
class GeographyMarketProfile:
    """Market economics and positioning profile for Bengaluru, India, or Global."""

    market: GeoMarket
    title: str
    currency: str
    countries: tuple[str, ...]
    neighborhood_or_hub_clusters: tuple[str, ...]
    demand_drivers: tuple[str, ...]
    typical_b2b_ticket_range: str
    solo_daily_profit_ceiling_inr: str
    payment_rails: tuple[str, ...]
    notes: str

    @property
    def tier(self) -> GeoMarket:
        return self.market

    @property
    def key_clusters_or_hubs(self) -> tuple[str, ...]:
        return self.neighborhood_or_hub_clusters

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["market"] = self.market.value
        return d


@dataclass(frozen=True)
class BenchmarkRecord:
    """Verifiable compensation or owner-earnings benchmark across geographies and personas."""

    benchmark_id: str
    persona_category: str
    role_title: str
    country: str
    city: str
    industry: str
    experience_band: str
    employment_type: str
    annual_gross_local: float
    local_currency: str
    annual_ctc_or_gross_inr: float
    monthly_gross_inr: float
    estimated_monthly_take_home_inr: float
    daily_equivalent_inr: float
    business_revenue_inr_if_owner: float | None
    business_revenue_note: str
    owner_earnings_separated: bool
    source: str
    as_of_date: str
    data_basis: DataBasis
    confidence: str

    @property
    def persona_group(self) -> str:
        return self.persona_category

    @property
    def annual_gross_inr(self) -> float:
        return self.annual_ctc_or_gross_inr

    @property
    def monthly_take_home_inr(self) -> float:
        return self.estimated_monthly_take_home_inr

    @property
    def owner_earnings_separated_from_revenue(self) -> bool:
        return self.owner_earnings_separated

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["data_basis"] = self.data_basis.value
        return d


@dataclass(frozen=True)
class OpportunityRecord:
    """Evaluated business/income opportunity scored dynamically (0-100) without vanity overrides."""

    opportunity_id: str
    title: str
    customer: str
    geography: str
    startup_capital_inr: float
    skill_requirement: str
    time_to_first_payment_days: int
    revenue_model: str
    pricing_summary: str
    gross_margin_pct: float
    net_margin_pct: float
    scalability_score: float
    automation_score: float
    competition_score: float
    risks: str
    evidence_source: str
    confidence: str
    lenses: tuple[str, ...]
    bba_ib_fit_reason: str = ""
    opportunity_score: float = 0.0

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class RejectedIdeaRecord:
    """Audited weak or high-failure business idea explaining exact financial/operational flaws."""

    idea: str
    unit_economics_flaw: str
    risk_warning: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class ExecutionStage:
    """One of the 7 progressive execution stages from ₹1 to ₹1,00,000/day net profit."""

    stage: int
    name: str
    min_daily_inr: float
    max_daily_inr: float
    required_sales_per_month: str
    target_customers: str
    typical_aov_inr: str
    profit_per_tx_inr: str
    capital_needed_inr: str
    weekly_work_hours: str
    skills_required: tuple[str, ...]
    core_tools: tuple[str, ...]
    bottlenecks: str
    main_risks: str
    next_milestone: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class BusinessWorkflowSpec:
    """One of the 24 core business-ops automation workflows with HITL safety boundaries."""

    workflow_id: str
    index: int
    name: str
    category: str
    trigger_type: str
    cron_schedule: str
    integrations: tuple[str, ...]
    error_handling: str
    setup_cost_inr: float
    monthly_maintenance_inr: float
    requires_human_approval: bool
    human_gate_reason: str
    steps: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class LedgerEntryInput:
    """Accounting entry for SQLite Financial Ledger (segregating settled cash vs pipeline)."""

    cadence_date: str
    stream_name: str
    entry_type: str
    amount_inr: float
    direct_cost_inr: float = 0.0
    opex_inr: float = 0.0
    tax_reserve_inr: float = 0.0
    owner_draw_inr: float = 0.0
    salary_inr: float = 0.0
    investment_income_inr: float = 0.0
    personal_expense_inr: float = 0.0
    investment_contrib_inr: float = 0.0
    debt_payment_inr: float = 0.0
    customer_count: int = 0
    orders_count: int = 0
    leads_count: int = 0
    is_settled_cash: bool = True
    notes: str = ""
    metadata: dict[str, Any] = field(default_factory=dict)
