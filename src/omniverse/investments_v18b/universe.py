"""Past, Present & Future Global Investment Universe: 24 Asset Classes, 16 Strategies & 12 Risk Models (ADR-0024 / V18B)."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class AssetClassSpec:
    """One Past, Present, or Future investable asset class with explicit liquidity, risk & tax metadata."""

    asset_id: str
    era: str
    asset_class: str
    name: str
    india_global_rails: str
    liquidity_horizon: str
    primary_yield_driver: str
    historical_vol_band_pct: str
    max_drawdown_risk_pct: str
    tax_treatment_note: str
    speculative_guarantee: bool
    script_slug: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class InvestmentStrategySpec:
    """One institutional portfolio allocation or capital deployment methodology."""

    strategy_id: str
    name: str
    school: str
    target_horizon_years: str
    core_formula_or_rule: str
    primary_edge: str
    key_failure_mode: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class FinancialRiskModelSpec:
    """One quantitative risk, variance-drag, or ruin-prevention model."""

    risk_id: str
    name: str
    category: str
    formula: str
    mitigation_protocol: str
    hard_guardrail: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


ASSET_CLASSES_24: tuple[AssetClassSpec, ...] = (
    # PAST / HISTORICAL BEDROCK ASSETS (6)
    AssetClassSpec(
        asset_id="INV-01",
        era="PAST",
        asset_class="COMMODITY_STORE_OF_VALUE",
        name="Physical Gold Bullion & Sovereign Gold Reserves",
        india_global_rails="Sovereign Gold Bonds (SGB), Gold ETFs, allocated vault bullion",
        liquidity_horizon="T+1 to T+2 days",
        primary_yield_driver="Monetary debasement & tail-crisis purchasing-power hedge (0% real cash yield)",
        historical_vol_band_pct="14% - 19%",
        max_drawdown_risk_pct="40%",
        tax_treatment_note="India LTCG rules apply by holding vehicle & acquisition date; verify CA schedule",
        speculative_guarantee=False,
        script_slug="gold_bullion_sovereign_reserves",
    ),
    AssetClassSpec(
        asset_id="INV-02",
        era="PAST",
        asset_class="SOVEREIGN_TREASURIES",
        name="Long-History Sovereign Government Bonds & G-Secs",
        india_global_rails="RBI Retail Direct G-Secs, US Treasury Direct, GILTs",
        liquidity_horizon="T+1 days",
        primary_yield_driver="Contractual sovereign coupon minus domestic inflation & duration sensitivity",
        historical_vol_band_pct="4% - 13%",
        max_drawdown_risk_pct="25% (long duration rate shock)",
        tax_treatment_note="Interest taxed at slab rate; capital gains vary by maturity/ETF structure",
        speculative_guarantee=False,
        script_slug="sovereign_government_bonds",
    ),
    AssetClassSpec(
        asset_id="INV-03",
        era="PAST",
        asset_class="LAND_AND_FARMLAND",
        name="Agricultural Farmland, Timberland & Productive Land",
        india_global_rails="Direct freehold deeds, timberland REITs, long-term crop leases",
        liquidity_horizon="Months to Years (Illiquid)",
        primary_yield_driver="Biological/harvest cash rent plus multi-decade scarcity appreciation",
        historical_vol_band_pct="6% - 12% (appraisal-smoothed)",
        max_drawdown_risk_pct="30%",
        tax_treatment_note="Title/stamp-duty transaction friction & agricultural vs non-agri regional tax rules",
        speculative_guarantee=False,
        script_slug="farmland_timberland_real_assets",
    ),
    AssetClassSpec(
        asset_id="INV-04",
        era="PAST",
        asset_class="INDUSTRIAL_EQUITIES",
        name="Chartered Blue-Chip Dividend & Cashflow Equities",
        india_global_rails="NSE/BSE Large-Cap Value, NYSE Dividend Aristocrats",
        liquidity_horizon="T+1 days",
        primary_yield_driver="Compounded retained earnings + free-cashflow dividends over business cycles",
        historical_vol_band_pct="14% - 22%",
        max_drawdown_risk_pct="50% (recession bear markets)",
        tax_treatment_note="India equity STCG/LTCG per FY26-27 Finance Act; dividends taxed at slab",
        speculative_guarantee=False,
        script_slug="bluechip_dividend_equities",
    ),
    AssetClassSpec(
        asset_id="INV-05",
        era="PAST",
        asset_class="COMMERCIAL_TRADE_CREDIT",
        name="Discounted Commercial Paper & Trade Bills",
        india_global_rails="Regulated short-term T-Bills, commercial paper funds, AA-rated paper",
        liquidity_horizon="7 to 90 days",
        primary_yield_driver="Short-duration working-capital spread over risk-free overnight rate",
        historical_vol_band_pct="1% - 3%",
        max_drawdown_risk_pct="Default tail on uncollateralized issuers",
        tax_treatment_note="Debt instrument taxation at applicable slab rates",
        speculative_guarantee=False,
        script_slug="commercial_paper_trade_bills",
    ),
    AssetClassSpec(
        asset_id="INV-06",
        era="PAST",
        asset_class="DIRECT_PHYSICAL_REAL_ESTATE",
        name="Direct Urban Residential & Commercial Rental Property",
        india_global_rails="RERA-registered urban assets (Bengaluru ORR/HSR, global Tier-1)",
        liquidity_horizon="3 to 12+ months",
        primary_yield_driver="Net rental yield (post-maintenance/vacancy) + urban wage/land growth",
        historical_vol_band_pct="8% - 15%",
        max_drawdown_risk_pct="35%",
        tax_treatment_note="Stamp duty, registration drag (~6-8% roundtrip), rental standard deduction & LTCG",
        speculative_guarantee=False,
        script_slug="direct_urban_real_estate",
    ),
    # PRESENT INSTITUTIONAL & RETAIL ASSETS (12)
    AssetClassSpec(
        asset_id="INV-07",
        era="PRESENT",
        asset_class="CASH_EQUIVALENT_RUNWAY",
        name="Emergency Liquid Debt, Overnight Funds & Bank Auto-Sweep",
        india_global_rails="SEBI Liquid/Overnight MFs, scheduled bank Sweep FD, 91-day T-Bills",
        liquidity_horizon="Instant to T+1",
        primary_yield_driver="Safety-first capital preservation keeping 6+ months runway untouched",
        historical_vol_band_pct="0.3% - 1.2%",
        max_drawdown_risk_pct="< 0.5% (AAA/sovereign overnight only)",
        tax_treatment_note="Taxed at income slab; prioritize liquidity & zero credit risk over basis-point chase",
        speculative_guarantee=False,
        script_slug="liquid_runway_tbills",
    ),
    AssetClassSpec(
        asset_id="INV-08",
        era="PRESENT",
        asset_class="INDIA_INDEX_EQUITIES",
        name="Broad India Market Index Funds (Nifty 50 / Nifty 500)",
        india_global_rails="Direct-plan zero-commission Index MFs & NSE ETFs (TER <= 0.25%)",
        liquidity_horizon="T+1 to T+2",
        primary_yield_driver="Nominal GDP + corporate ROE compounding across India formalization",
        historical_vol_band_pct="15% - 21%",
        max_drawdown_risk_pct="55% (2008 / 2020 systemic shocks)",
        tax_treatment_note="India listed equity STCG (<12m) / LTCG (>12m) with annual exemption threshold",
        speculative_guarantee=False,
        script_slug="india_nifty_index_funds",
    ),
    AssetClassSpec(
        asset_id="INV-09",
        era="PRESENT",
        asset_class="US_TECH_AND_SP500",
        name="Global & US Core Equities (S&P 500 / Nasdaq-100 / MSCI ACWI)",
        india_global_rails="LRS-compliant US/Irish UCITS ETFs, Gift City IFSC feeder funds",
        liquidity_horizon="T+1 to T+3",
        primary_yield_driver="USD hard-currency cashflows + global software/platform operating leverage",
        historical_vol_band_pct="16% - 24%",
        max_drawdown_risk_pct="50%",
        tax_treatment_note="Foreign equity LTCG rules + TCS under LRS & DTAA dividend treaty credit",
        speculative_guarantee=False,
        script_slug="us_sp500_global_acwi",
    ),
    AssetClassSpec(
        asset_id="INV-10",
        era="PRESENT",
        asset_class="INFLATION_PROTECTED_BONDS",
        name="TIPS & Floating-Rate Inflation-Indexed Debt",
        india_global_rails="US TIPS ETFs, Floating Rate Savings Bonds, Short-Duration PSU Debt",
        liquidity_horizon="T+1 to T+2",
        primary_yield_driver="Real coupon floor plus CPI inflation principal adjustment",
        historical_vol_band_pct="3% - 8%",
        max_drawdown_risk_pct="15%",
        tax_treatment_note="Slab-taxed accrual; check phantom-tax treatment on foreign TIPS vs funds",
        speculative_guarantee=False,
        script_slug="tips_inflation_protected_bonds",
    ),
    AssetClassSpec(
        asset_id="INV-11",
        era="PRESENT",
        asset_class="CORPORATE_IG_BONDS",
        name="Investment-Grade Corporate Bond & Target-Maturity Laddering",
        india_global_rails="Target Maturity Bharat Bond / SDL PSU Funds, US LQD IG ladder",
        liquidity_horizon="T+1 to T+2",
        primary_yield_driver="Credit spread over sovereign curve held to target maturity",
        historical_vol_band_pct="4% - 9%",
        max_drawdown_risk_pct="18%",
        tax_treatment_note="Taxed at applicable slab rate; avoid high-yield junk chasing minor spread",
        speculative_guarantee=False,
        script_slug="investment_grade_corporate_ladder",
    ),
    AssetClassSpec(
        asset_id="INV-12",
        era="PRESENT",
        asset_class="REITS_AND_INVITS",
        name="Listed Commercial REITs & Power/Highway InvITs",
        india_global_rails="NSE-listed Grade-A Office REITs & Grid/Road InvITs, US REITs",
        liquidity_horizon="T+1 exchange liquidity",
        primary_yield_driver="Quarterly contractual lease/toll cash distributions + inflation-indexed escalations",
        historical_vol_band_pct="11% - 18%",
        max_drawdown_risk_pct="35%",
        tax_treatment_note="Mixed dividend/interest/amortization taxation per SEBI InvIT/REIT pass-through breakup",
        speculative_guarantee=False,
        script_slug="listed_reits_and_invits",
    ),
    AssetClassSpec(
        asset_id="INV-13",
        era="PRESENT",
        asset_class="SMALL_MID_FACTOR_EQUITIES",
        name="Small-Cap Value & Profitability-Screened Factor Equities",
        india_global_rails="Nifty Midcap 150 Quality, Avantis/DFA Small-Cap Value ETFs",
        liquidity_horizon="T+1 to T+2",
        primary_yield_driver="Size + Value + Profitability factor premia over 10+ year horizons",
        historical_vol_band_pct="20% - 30%",
        max_drawdown_risk_pct="65%",
        tax_treatment_note="Equity LTCG/STCG; rebalance only via new inflows to cut tax turnover",
        speculative_guarantee=False,
        script_slug="small_cap_value_factor",
    ),
    AssetClassSpec(
        asset_id="INV-14",
        era="PRESENT",
        asset_class="PROFITABLE_MICRO_SAAS_ACQUISITIONS",
        name="Bootstrapped Cashflowing Micro-SaaS & Digital Asset Ownership",
        india_global_rails="Direct APA/equity buyout of audited Stripe-verified SaaS at 3x-5x SDE",
        liquidity_horizon="12 to 48+ months (Operated Equity)",
        primary_yield_driver="20%+ unlevered FCF yield expanded via engineering/pricing automation",
        historical_vol_band_pct="22% - 40% (concentration risk)",
        max_drawdown_risk_pct="80% if platform API or churn spikes",
        tax_treatment_note="Operating entity corporate tax (115BAA) or founder share capital-gains planning",
        speculative_guarantee=False,
        script_slug="bootstrapped_micro_saas_acquisitions",
    ),
    AssetClassSpec(
        asset_id="INV-15",
        era="PRESENT",
        asset_class="SEED_VENTURE_POWER_LAW",
        name="Early-Stage Deep-Tech Venture & Angel Syndicates",
        india_global_rails="SEBI AIF Cat-I / Angel Funds, YC/US SAFE notes (Accredited/FEMA-compliant)",
        liquidity_horizon="7 to 12 years (Highly Illiquid)",
        primary_yield_driver="Extreme power-law outliers offsetting 70%+ binary startup mortality",
        historical_vol_band_pct="45% - 80%+",
        max_drawdown_risk_pct="100% per individual position",
        tax_treatment_note="Unlisted equity 24-month LTCG rules & FEMA ODI compliance for cross-border checks",
        speculative_guarantee=False,
        script_slug="seed_venture_power_law",
    ),
    AssetClassSpec(
        asset_id="INV-16",
        era="PRESENT",
        asset_class="SME_INVOICE_FACTORING_TREDS",
        name="Verified B2B Receivable Discounting & TReDS Senior Tranches",
        india_global_rails="RBI-regulated TReDS exchanges (RXIL, M1xchange) corporate-accepted bills",
        liquidity_horizon="30 to 90 days",
        primary_yield_driver="Short-duration spread backed by AA/AAA-rated anchor corporate acceptances",
        historical_vol_band_pct="2% - 5%",
        max_drawdown_risk_pct="Default exposure on non-anchor SMEs — cap <= 5% portfolio",
        tax_treatment_note="Discount income taxed as ordinary business/other-sources income",
        speculative_guarantee=False,
        script_slug="treds_invoice_discounting",
    ),
    AssetClassSpec(
        asset_id="INV-17",
        era="PRESENT",
        asset_class="BROAD_COMMODITIES_AND_ENERGY",
        name="Diversified Commodities, Industrial Metals & Energy Producers",
        india_global_rails="Liquid global producer ETFs & regulated commodity baskets (0x leverage)",
        liquidity_horizon="T+1 to T+2",
        primary_yield_driver="Supply-capex underinvestment cycles & unexpected CPI inflation shocks",
        historical_vol_band_pct="18% - 28%",
        max_drawdown_risk_pct="55%",
        tax_treatment_note="Verify non-equity vs equity classification in domicile",
        speculative_guarantee=False,
        script_slug="broad_commodities_producers",
    ),
    AssetClassSpec(
        asset_id="INV-18",
        era="PRESENT",
        asset_class="HUMAN_CAPITAL_RSU_AND_SKILL_EQUITY",
        name="Founder Equity, Principal Engineering Human Capital & IP Royalties",
        india_global_rails="Operating SaaS/API licensing, principal engineering compensation, ESOPs",
        liquidity_horizon="Continuous cashflow + vesting cliffs",
        primary_yield_driver="Highest-ROI wealth engine: turning low-capex code into recurring cash",
        historical_vol_band_pct="N/A (Concentrated career risk — hedge via external liquid index portfolio)",
        max_drawdown_risk_pct="Platform/employer obsolescence if skills stagnate",
        tax_treatment_note="Section 44ADA / salary 87A / ESOP perquisite-at-exercise planning",
        speculative_guarantee=False,
        script_slug="human_capital_ip_equity",
    ),
    # FUTURE / FRONTIER INSTITUTIONAL ASSETS (6)
    AssetClassSpec(
        asset_id="INV-19",
        era="FUTURE",
        asset_class="PROTECTIVE_OPTIONS_COLLAR",
        name="Defined-Risk Covered-Call & Protective Collar Overlays",
        india_global_rails="SEBI/OCC listed index options sized strictly 1:1 against underlying equity (0x naked)",
        liquidity_horizon="Exchange continuous",
        primary_yield_driver="Black-Scholes volatility risk premium & left-tail drawdown floor",
        historical_vol_band_pct="8% - 15% (dampened vs unhedged equity)",
        max_drawdown_risk_pct="Capped by long protective put strike minus net premium",
        tax_treatment_note="Exchange F&O classified as non-speculative business income in India; audit if threshold crossed",
        speculative_guarantee=False,
        script_slug="protective_options_collar",
    ),
    AssetClassSpec(
        asset_id="INV-20",
        era="FUTURE",
        asset_class="TOKENIZED_TBILLS_AND_RWA",
        name="Audited Tokenized US T-Bills & Regulated On-Chain Money Markets",
        india_global_rails="Qualified-custody 100%-T-Bill-backed RWA funds with daily Proof-of-Reserves",
        liquidity_horizon="T+0 to T+1",
        primary_yield_driver="Programmable settlement efficiency atop short-term US Treasury yield",
        historical_vol_band_pct="0.5% - 1.5%",
        max_drawdown_risk_pct="Smart-contract & regulatory compliance risk — limit to verified audited issuers",
        tax_treatment_note="Check strict VDA/foreign asset disclosure laws before ANY domestic participation",
        speculative_guarantee=False,
        script_slug="tokenized_sovereign_tbills_rwa",
    ),
    AssetClassSpec(
        asset_id="INV-21",
        era="FUTURE",
        asset_class="CLEAN_GRID_STORAGE_YIELDCO",
        name="Grid-Scale Battery Storage, Solar PPA & Clean Compute Infrastructure",
        india_global_rails="Listed renewable InvITs, clean-energy PPA YieldCos, utility bonds",
        liquidity_horizon="T+1 listed / Multi-year PPA",
        primary_yield_driver="Contracted 15-25 year power-purchase cashflows from AI datacenters & grids",
        historical_vol_band_pct="12% - 20%",
        max_drawdown_risk_pct="35% (interest-rate sensitive duration)",
        tax_treatment_note="Standard listed InvIT/equity dividend & capital gains rules",
        speculative_guarantee=False,
        script_slug="clean_grid_storage_yieldco",
    ),
    AssetClassSpec(
        asset_id="INV-22",
        era="FUTURE",
        asset_class="AGENTIC_COMPUTE_ROYALTY_POOLS",
        name="Verified Enterprise API & Autonomous Workflow IP Licensing Pools",
        india_global_rails="Metered B2B software IP SPVs & SaaS revenue-share contracts (audited telemetry)",
        liquidity_horizon="Quarterly distributions",
        primary_yield_driver="Recurring enterprise workflow savings share tied to deterministic SLAs",
        historical_vol_band_pct="18% - 28%",
        max_drawdown_risk_pct="Model commoditization requiring continuous feature moats",
        tax_treatment_note="Royalty / SaaS operating income under 115BAA or GST LUT 0% export",
        speculative_guarantee=False,
        script_slug="agentic_workflow_ip_royalties",
    ),
    AssetClassSpec(
        asset_id="INV-23",
        era="FUTURE",
        asset_class="QUANTUM_RESILIENT_SYSTEMATIC_CTA",
        name="Multi-Asset Trend-Following & Volatility-Targeted Systematic Allocation",
        india_global_rails="Unlevered 40-Act / UCITS Managed Futures ETFs & programmatic SMA rules",
        liquidity_horizon="T+1 to T+2",
        primary_yield_driver="Crisis alpha during prolonged inflation/rate trends when 60/40 correlates negatively",
        historical_vol_band_pct="10% - 15%",
        max_drawdown_risk_pct="22% (whipsaw range-bound regimes)",
        tax_treatment_note="ETF/fund capital gains per holding jurisdiction",
        speculative_guarantee=False,
        script_slug="systematic_trend_cta",
    ),
    AssetClassSpec(
        asset_id="INV-24",
        era="FUTURE",
        asset_class="MULTI_CURRENCY_SOVEREIGN_RESERVE",
        name="Hard-Currency Basket (USD/CHF/SGD/AED/INR) PPP Arbitrage Treasury",
        india_global_rails="LRS foreign bank/IFSC Gift City multi-currency accounts & short T-Bills",
        liquidity_horizon="T+1 FX wire",
        primary_yield_driver="Insulating purchasing power against single-currency depreciation (2-4%/yr historical INR/USD drift)",
        historical_vol_band_pct="4% - 9% vs INR",
        max_drawdown_risk_pct="FX mean-reversion cycles",
        tax_treatment_note="FEMA / LRS limits ($250k/yr India resident) & Schedule FA mandatory reporting",
        speculative_guarantee=False,
        script_slug="multi_currency_sovereign_reserve",
    ),
)

INVESTMENT_STRATEGIES_16: tuple[InvestmentStrategySpec, ...] = (
    InvestmentStrategySpec("STRAT-01", "Global Core-Satellite Low-Cost Indexing", "Vanguard / Bogle", "10 - 30+ yrs", "80-90% Broad Global/India Index (TER < 0.30%) + 10-20% high-conviction satellites", "Captures market return minus near-zero fee & tax drag", "Panic selling in -40% drawdowns"),
    InvestmentStrategySpec("STRAT-02", "All-Weather Risk Parity", "Bridgewater / Dalio", "5 - 20+ yrs", "Equalize volatility-weighted risk contribution across Growth, Recession, Inflation & Deflation regimes", "Survives stagflation and rate shocks better than unhedged 100% equity", "Prolonged rising rates hurting nominal duration simultaneously"),
    InvestmentStrategySpec("STRAT-03", "Harvard Endowment Black-Litterman Blend", "Black-Litterman (Harvard V9B)", "10 - 30 yrs", "Combine market-equilibrium implied returns Sigma*w with confidence-weighted views cleanly", "Eliminates extreme corner solutions of naive Markowitz mean-variance", "Overconfident tactical view weights"),
    InvestmentStrategySpec("STRAT-04", "Antifragile Barbell Allocation", "Taleb", "5 - 25 yrs", "80-90% ultra-safe sovereign T-Bills/Runway + 10-20% convex high-upside assets (0% fragile mid-risk)", "Zero catastrophic ruin with uncapped positive skew", "Neglecting negative-carry decay inside speculative convex leg"),
    InvestmentStrategySpec("STRAT-05", "Fractional Kelly Geometric Growth (0.25x)", "Thorp / Shannon", "Continuous", "f* = 0.25 * (edge / variance); never bet full Kelly or borrow on margin", "Maximizes median log-wealth while cutting drawdown risk by 75% vs full Kelly", "Overestimating edge or underestimating fat-tail variance"),
    InvestmentStrategySpec("STRAT-06", "Wide-Moat Free-Cashflow Quality Compounding", "Buffett / Munger", "10 - 30+ yrs", "Buy ROIC > 18%, low debt/equity (<0.5x), pricing-power businesses below intrinsic FCF yield", "Tax-deferred multi-decade compounding without portfolio churn", "Value traps with decaying competitive moats"),
    InvestmentStrategySpec("STRAT-07", "Fama-French Five-Factor Equity Tilt", "Fama-French / DFA", "15+ yrs", "Tilt market beta systematically toward Small, Value, Profitability (RMW) & Conservative Investment", "Empirically documented multi-decade factor diversification", "Multi-year factor tracking error vs headline benchmarks"),
    InvestmentStrategySpec("STRAT-08", "Swensen Institutional Liquidity Tiering", "Yale / Swensen", "10 - 30+ yrs", "Match liquid buckets to 3-year cash needs before allocating illiquid real/private equity", "Prevents forced fire-sales during crises", "Retail investors mimicking institutional illiquidity with high 2-and-20 fees"),
    InvestmentStrategySpec("STRAT-09", "India Tax-Aware LTCG/STCG & 87A/44ADA Harvester", "India Tax Alpha", "Annual + 20 yrs", "Harvest annual tax-free LTCG exemption cleanly, maximize 44ADA 50% shield & avoid short-term churn", "Saves 1.0% - 2.5% net CAGR annually with zero added market risk", "Violating wash/holding-period tax rules or skipping Schedule FA"),
    InvestmentStrategySpec("STRAT-10", "Multi-Currency Purchasing-Power Sovereign Ladder", "FX Parity / PPP", "5 - 20 yrs", "Hold operating runway in domestic INR liquid bills while sweeping long-term surplus into USD/Global ACWI", "Matches local INR expenses with global hard-currency wealth compounding", "Exceeding FEMA/LRS boundaries or ignoring FX wire spread"),
    InvestmentStrategySpec("STRAT-11", "Cashflow-First Entrepreneurial Reinvestment Waterfall", "OMNIVERSE Treasury Law", "Daily -> 10 yrs", "Stage 1: 6m Cash Runway -> Stage 2: Zero High-Cost Debt -> Stage 3: High-ROI Business Systems -> Stage 4: Global Index Assets", "Prevents risking groceries/business payroll on volatile stock swings", "Keeping 100% net worth locked inside one fragile startup"),
    InvestmentStrategySpec("STRAT-12", "CTA Volatility-Targeted Trend Following", "Systematic Macro (`Backtester`)", "3 - 10 yrs", "Scale trend weights inversely to 20d/60d realized volatility with trailing drawdown stops", "Cuts left-tail drawdowns during multi-quarter equity bear regimes", "Whipsaw losses in sideways choppy markets"),
    InvestmentStrategySpec("STRAT-13", "Protective Collar Tail-Risk Overlay", "Black-Scholes (`DerivativesEngine`)", "1 - 5 yrs", "Sell OTM covered calls (~20-delta) to partially finance OTM protective puts on concentrated ESOP/equity", "Converts unbounded concentration drop into bounded risk corridor", "Capping upside during sharp vertical rallies"),
    InvestmentStrategySpec("STRAT-14", "Profitable Micro-SaaS Rollup & Automation", "Operating HoldCo", "3 - 10 yrs", "Acquire cashflowing B2B SaaS < 4.5x SDE, automate support/infra with AI Agents, reinvest cashflow", "20-35% operating cash yield decoupled from public P/E multiples", "Key-person founder dependency or SEO traffic collapse"),
    InvestmentStrategySpec("STRAT-15", "Liability-Driven Bucket Matching", "Institutional ALM", "1 - 15 yrs", "Match near-term dated liabilities (tax, tuition, EMI) strictly to maturity-matched sovereign debt", "Zero forced liquidation of equities at market troughs", "Reinvesting fixed-maturity cash at lower future rates"),
    InvestmentStrategySpec("STRAT-16", "Clean-Grid & Deep-Tech Infrastructure Compounder", "Real Assets Yield", "10 - 25 yrs", "Combine inflation-linked grid InvIT yield + global semiconductor/cloud picks-and-shovels", "Participates in AI compute & energy bottlenecks with real tangible cashflows", "Overpaying during capex hype peaks"),
)

FINANCIAL_RISK_MODELS_12: tuple[FinancialRiskModelSpec, ...] = (
    FinancialRiskModelSpec("RISK-01", "Geometric vs Arithmetic Variance Drag", "MATHEMATICS", "g_real ~= mu_arith - 0.5 * sigma^2", "Prefer diversified moderate volatility over high-variance concentration", "Reject any asset claim ignoring volatility drag"),
    FinancialRiskModelSpec("RISK-02", "Sequence-of-Returns Ruin Risk", "DECUMULATION", "early_-40%_drawdown_plus_withdrawals => permanent_capital_depletion", "Keep 12-24 months expenses in L07 Liquid/T-Bills separate from equities", "Never fund near-term obligations from volatile equity"),
    FinancialRiskModelSpec("RISK-03", "Monte Carlo Value-at-Risk & Expected Shortfall (CVaR 99%)", "TAIL_RISK", "CVaR_99 = E[loss | loss > VaR_99]", "Evaluate `Backtester.run_monte_carlo_var` before sizing satellite bets", "Hard limit on 99% CVaR relative to liquid net worth"),
    FinancialRiskModelSpec("RISK-04", "Single-Asset / Employer Concentration Ruin", "CONCENTRATION", "single_name_weight <= 15% of liquid NW (outside controlled founder company)", "Systematically diversify vested ESOPs/RSUs into global index funds", "Flag single equity > 25% of total wealth as CRITICAL"),
    FinancialRiskModelSpec("RISK-05", "Fee & Expense-Ratio Compounding Erosion", "COST_DRAG", "wealth_retained_30y = (1 - ter)^30", "Prefer index funds TER <= 0.30% instead of 2.0%+ active/ULIP fees", "Zero high-load insurance-investment hybrids"),
    FinancialRiskModelSpec("RISK-06", "Tax-Churn & STCG Drag", "TAX_DRAG", "net_cagr = gross_cagr - realized_churn_tax_drag", "Rebalance primarily via new savings inflows; track FIFO/LTCG dates", "Maintain dedicated tax escrow account"),
    FinancialRiskModelSpec("RISK-07", "Leverage, Margin Call & Forced Liquidation", "LEVERAGE_RUIN", "borrowed_ratio > 0 flips survivable drawdown into total wipeout", "Default retail/personal investment allocation strictly 0x margin leverage", "Block unapproved derivatives/margin execution in SecurityGovernor"),
    FinancialRiskModelSpec("RISK-08", "Counterparty Fraud, Rug-Pull & Guaranteed-Return Trap", "GOVERNANCE", "advertised_guaranteed_alpha > sovereign_risk_free + 3% => fraud/hidden_tail_flag", "Require regulated custody, audited reserves & zero guaranteed-return claims", "Mandatory SecurityGovernor rejection on guaranteed ROI promises"),
    FinancialRiskModelSpec("RISK-09", "Inflation Purchasing-Power Illusion", "MACRO_REAL", "real_return = (1 + nominal) / (1 + inflation) - 1", "Measure every portfolio scenario in real inflation-adjusted INR/USD", "Always report real vs nominal wealth separately"),
    FinancialRiskModelSpec("RISK-10", "Illiquidity Discount & Fire-Sale Haircut", "LIQUIDITY", "stressed_exit_value = nav * (1 - illiquidity_haircut)", "Restrict lockup > 3yr assets to <= 15% of investable surplus after 6m runway", "Verify emergency fund coverage >= 6 months first"),
    FinancialRiskModelSpec("RISK-11", "FX & Sovereign Home-Bias Drift", "CURRENCY", "global_purchasing_power = inr_assets / fx_depreciation_factor", "Maintain hard-currency geographic diversification per legal LRS limits", "Report cross-border FX impact cleanly"),
    FinancialRiskModelSpec("RISK-12", "Behavioral Whip-Saw & Horizon Mismatch", "BEHAVIORAL", "investor_return < fund_return due to buying highs & selling bottoms", "Written Investment Policy Statement (IPS) + scheduled annual rebalance bands", "SecurityGovernor HITL cooldown before impulsive sells"),
)


def list_full_investment_universe() -> dict[str, Any]:
    """Return full Past/Present/Future catalog of 24 Asset Classes, 16 Strategies & 12 Risk Models."""
    assets = [a.to_dict() for a in ASSET_CLASSES_24]
    strategies = [s.to_dict() for s in INVESTMENT_STRATEGIES_16]
    risks = [r.to_dict() for r in FINANCIAL_RISK_MODELS_12]
    era_counts: dict[str, int] = {"PAST": 0, "PRESENT": 0, "FUTURE": 0}
    for asset in ASSET_CLASSES_24:
        era_counts[asset.era] = era_counts.get(asset.era, 0) + 1

    return {
        "asset_classes_24": assets,
        "strategies_16": strategies,
        "risk_models_12": risks,
        "totals": {
            "asset_classes_count": len(assets),
            "strategies_count": len(strategies),
            "risk_models_count": len(risks),
            "era_distribution": era_counts,
            "zero_speculative_guarantees": all(not a.speculative_guarantee for a in ASSET_CLASSES_24),
        },
        "fiduciary_guard": {
            "educational_model_only": True,
            "not_investment_advice": True,
            "guaranteed_returns_offered": False,
        },
    }


__all__ = [
    "ASSET_CLASSES_24",
    "FINANCIAL_RISK_MODELS_12",
    "INVESTMENT_STRATEGIES_16",
    "AssetClassSpec",
    "FinancialRiskModelSpec",
    "InvestmentStrategySpec",
    "list_full_investment_universe",
]
