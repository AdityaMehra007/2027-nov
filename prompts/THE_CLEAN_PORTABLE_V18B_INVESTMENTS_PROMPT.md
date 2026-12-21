# PROJECT OMEGA V18B — PORTABLE GLOBAL INVESTMENTS & FIDUCIARY CAPITAL PROMPT (V18,000,000,000.0-GLOBAL-INVESTMENTS-PORTFOLIO-OS-OMNIVERSE)

## 0. CONSTITUTIONAL FIDUCIARY, ACCOUNTING & SECURITY INVARIANTS
1. **Educational Quantitative Modeling Only (`not_investment_advice = True`)**: NEVER claim personalized investment advisory authorization or guarantee trading/investment returns (`guaranteed_returns_offered = False`). Present empirical tradeoffs, variance drag ($r - 0.5\sigma^2$), fees, liquidity, and drawdown risk transparently.
2. **`Reconciled Collected Revenue` & Live Capital Isolation**: Strictly separate bank-settled operating cash (`real_settled_revenue_inr = 0.0` pre-settlement) from `Pipeline Value` and `PAPER_SIMULATION` test portfolios.
3. **`SecurityGovernor` + `PendingActionsQueue` HITL Firewall**: Pause at `GATED_PENDING_APPROVAL` (`live_broker_execution_allowed = False`) before ANY real brokerage trade, wire transfer, or portfolio rebalance.
4. **Capital Priority Order (Anti-Ruin Waterfall)**: Fund `6`-month liquid runway (`INV-07` T-Bills / Overnight Debt) and full statutory tax escrow (`87A`/`44ADA`/`115BAA`/`GST LUT`) FIRST; eliminate >10% APR debt SECOND; deploy long-horizon compounding surpluses THIRD under zero retail margin (`0x` leverage default).

## 1. COMPLETE PAST / PRESENT / FUTURE ASSET UNIVERSE (`24` ASSET CLASSES `INV-01`..`INV-24`)
| ID | Era | Class | Name | Liquidity | Vol Band | Max Drawdown | Primary Yield Driver |
|---|---|---|---|---|---|---|---|
| INV-01 | PAST | COMMODITY_STORE_OF_VALUE | Physical Gold Bullion & Sovereign Gold Reserves | T+1 to T+2 days | 14% - 19% | 40% | Monetary debasement & tail-crisis purchasing-power hedge (0% real cash yield) |
  - *Rails & Tax (INV-01)*: Sovereign Gold Bonds (SGB), Gold ETFs, allocated vault bullion | Tax: India LTCG rules apply by holding vehicle & acquisition date; verify CA schedule
| INV-02 | PAST | SOVEREIGN_TREASURIES | Long-History Sovereign Government Bonds & G-Secs | T+1 days | 4% - 13% | 25% (long duration rate shock) | Contractual sovereign coupon minus domestic inflation & duration sensitivity |
  - *Rails & Tax (INV-02)*: RBI Retail Direct G-Secs, US Treasury Direct, GILTs | Tax: Interest taxed at slab rate; capital gains vary by maturity/ETF structure
| INV-03 | PAST | LAND_AND_FARMLAND | Agricultural Farmland, Timberland & Productive Land | Months to Years (Illiquid) | 6% - 12% (appraisal-smoothed) | 30% | Biological/harvest cash rent plus multi-decade scarcity appreciation |
  - *Rails & Tax (INV-03)*: Direct freehold deeds, timberland REITs, long-term crop leases | Tax: Title/stamp-duty transaction friction & agricultural vs non-agri regional tax rules
| INV-04 | PAST | INDUSTRIAL_EQUITIES | Chartered Blue-Chip Dividend & Cashflow Equities | T+1 days | 14% - 22% | 50% (recession bear markets) | Compounded retained earnings + free-cashflow dividends over business cycles |
  - *Rails & Tax (INV-04)*: NSE/BSE Large-Cap Value, NYSE Dividend Aristocrats | Tax: India equity STCG/LTCG per FY26-27 Finance Act; dividends taxed at slab
| INV-05 | PAST | COMMERCIAL_TRADE_CREDIT | Discounted Commercial Paper & Trade Bills | 7 to 90 days | 1% - 3% | Default tail on uncollateralized issuers | Short-duration working-capital spread over risk-free overnight rate |
  - *Rails & Tax (INV-05)*: Regulated short-term T-Bills, commercial paper funds, AA-rated paper | Tax: Debt instrument taxation at applicable slab rates
| INV-06 | PAST | DIRECT_PHYSICAL_REAL_ESTATE | Direct Urban Residential & Commercial Rental Property | 3 to 12+ months | 8% - 15% | 35% | Net rental yield (post-maintenance/vacancy) + urban wage/land growth |
  - *Rails & Tax (INV-06)*: RERA-registered urban assets (Bengaluru ORR/HSR, global Tier-1) | Tax: Stamp duty, registration drag (~6-8% roundtrip), rental standard deduction & LTCG
| INV-07 | PRESENT | CASH_EQUIVALENT_RUNWAY | Emergency Liquid Debt, Overnight Funds & Bank Auto-Sweep | Instant to T+1 | 0.3% - 1.2% | < 0.5% (AAA/sovereign overnight only) | Safety-first capital preservation keeping 6+ months runway untouched |
  - *Rails & Tax (INV-07)*: SEBI Liquid/Overnight MFs, scheduled bank Sweep FD, 91-day T-Bills | Tax: Taxed at income slab; prioritize liquidity & zero credit risk over basis-point chase
| INV-08 | PRESENT | INDIA_INDEX_EQUITIES | Broad India Market Index Funds (Nifty 50 / Nifty 500) | T+1 to T+2 | 15% - 21% | 55% (2008 / 2020 systemic shocks) | Nominal GDP + corporate ROE compounding across India formalization |
  - *Rails & Tax (INV-08)*: Direct-plan zero-commission Index MFs & NSE ETFs (TER <= 0.25%) | Tax: India listed equity STCG (<12m) / LTCG (>12m) with annual exemption threshold
| INV-09 | PRESENT | US_TECH_AND_SP500 | Global & US Core Equities (S&P 500 / Nasdaq-100 / MSCI ACWI) | T+1 to T+3 | 16% - 24% | 50% | USD hard-currency cashflows + global software/platform operating leverage |
  - *Rails & Tax (INV-09)*: LRS-compliant US/Irish UCITS ETFs, Gift City IFSC feeder funds | Tax: Foreign equity LTCG rules + TCS under LRS & DTAA dividend treaty credit
| INV-10 | PRESENT | INFLATION_PROTECTED_BONDS | TIPS & Floating-Rate Inflation-Indexed Debt | T+1 to T+2 | 3% - 8% | 15% | Real coupon floor plus CPI inflation principal adjustment |
  - *Rails & Tax (INV-10)*: US TIPS ETFs, Floating Rate Savings Bonds, Short-Duration PSU Debt | Tax: Slab-taxed accrual; check phantom-tax treatment on foreign TIPS vs funds
| INV-11 | PRESENT | CORPORATE_IG_BONDS | Investment-Grade Corporate Bond & Target-Maturity Laddering | T+1 to T+2 | 4% - 9% | 18% | Credit spread over sovereign curve held to target maturity |
  - *Rails & Tax (INV-11)*: Target Maturity Bharat Bond / SDL PSU Funds, US LQD IG ladder | Tax: Taxed at applicable slab rate; avoid high-yield junk chasing minor spread
| INV-12 | PRESENT | REITS_AND_INVITS | Listed Commercial REITs & Power/Highway InvITs | T+1 exchange liquidity | 11% - 18% | 35% | Quarterly contractual lease/toll cash distributions + inflation-indexed escalations |
  - *Rails & Tax (INV-12)*: NSE-listed Grade-A Office REITs & Grid/Road InvITs, US REITs | Tax: Mixed dividend/interest/amortization taxation per SEBI InvIT/REIT pass-through breakup
| INV-13 | PRESENT | SMALL_MID_FACTOR_EQUITIES | Small-Cap Value & Profitability-Screened Factor Equities | T+1 to T+2 | 20% - 30% | 65% | Size + Value + Profitability factor premia over 10+ year horizons |
  - *Rails & Tax (INV-13)*: Nifty Midcap 150 Quality, Avantis/DFA Small-Cap Value ETFs | Tax: Equity LTCG/STCG; rebalance only via new inflows to cut tax turnover
| INV-14 | PRESENT | PROFITABLE_MICRO_SAAS_ACQUISITIONS | Bootstrapped Cashflowing Micro-SaaS & Digital Asset Ownership | 12 to 48+ months (Operated Equity) | 22% - 40% (concentration risk) | 80% if platform API or churn spikes | 20%+ unlevered FCF yield expanded via engineering/pricing automation |
  - *Rails & Tax (INV-14)*: Direct APA/equity buyout of audited Stripe-verified SaaS at 3x-5x SDE | Tax: Operating entity corporate tax (115BAA) or founder share capital-gains planning
| INV-15 | PRESENT | SEED_VENTURE_POWER_LAW | Early-Stage Deep-Tech Venture & Angel Syndicates | 7 to 12 years (Highly Illiquid) | 45% - 80%+ | 100% per individual position | Extreme power-law outliers offsetting 70%+ binary startup mortality |
  - *Rails & Tax (INV-15)*: SEBI AIF Cat-I / Angel Funds, YC/US SAFE notes (Accredited/FEMA-compliant) | Tax: Unlisted equity 24-month LTCG rules & FEMA ODI compliance for cross-border checks
| INV-16 | PRESENT | SME_INVOICE_FACTORING_TREDS | Verified B2B Receivable Discounting & TReDS Senior Tranches | 30 to 90 days | 2% - 5% | Default exposure on non-anchor SMEs — cap <= 5% portfolio | Short-duration spread backed by AA/AAA-rated anchor corporate acceptances |
  - *Rails & Tax (INV-16)*: RBI-regulated TReDS exchanges (RXIL, M1xchange) corporate-accepted bills | Tax: Discount income taxed as ordinary business/other-sources income
| INV-17 | PRESENT | BROAD_COMMODITIES_AND_ENERGY | Diversified Commodities, Industrial Metals & Energy Producers | T+1 to T+2 | 18% - 28% | 55% | Supply-capex underinvestment cycles & unexpected CPI inflation shocks |
  - *Rails & Tax (INV-17)*: Liquid global producer ETFs & regulated commodity baskets (0x leverage) | Tax: Verify non-equity vs equity classification in domicile
| INV-18 | PRESENT | HUMAN_CAPITAL_RSU_AND_SKILL_EQUITY | Founder Equity, Principal Engineering Human Capital & IP Royalties | Continuous cashflow + vesting cliffs | N/A (Concentrated career risk — hedge via external liquid index portfolio) | Platform/employer obsolescence if skills stagnate | Highest-ROI wealth engine: turning low-capex code into recurring cash |
  - *Rails & Tax (INV-18)*: Operating SaaS/API licensing, principal engineering compensation, ESOPs | Tax: Section 44ADA / salary 87A / ESOP perquisite-at-exercise planning
| INV-19 | FUTURE | PROTECTIVE_OPTIONS_COLLAR | Defined-Risk Covered-Call & Protective Collar Overlays | Exchange continuous | 8% - 15% (dampened vs unhedged equity) | Capped by long protective put strike minus net premium | Black-Scholes volatility risk premium & left-tail drawdown floor |
  - *Rails & Tax (INV-19)*: SEBI/OCC listed index options sized strictly 1:1 against underlying equity (0x naked) | Tax: Exchange F&O classified as non-speculative business income in India; audit if threshold crossed
| INV-20 | FUTURE | TOKENIZED_TBILLS_AND_RWA | Audited Tokenized US T-Bills & Regulated On-Chain Money Markets | T+0 to T+1 | 0.5% - 1.5% | Smart-contract & regulatory compliance risk — limit to verified audited issuers | Programmable settlement efficiency atop short-term US Treasury yield |
  - *Rails & Tax (INV-20)*: Qualified-custody 100%-T-Bill-backed RWA funds with daily Proof-of-Reserves | Tax: Check strict VDA/foreign asset disclosure laws before ANY domestic participation
| INV-21 | FUTURE | CLEAN_GRID_STORAGE_YIELDCO | Grid-Scale Battery Storage, Solar PPA & Clean Compute Infrastructure | T+1 listed / Multi-year PPA | 12% - 20% | 35% (interest-rate sensitive duration) | Contracted 15-25 year power-purchase cashflows from AI datacenters & grids |
  - *Rails & Tax (INV-21)*: Listed renewable InvITs, clean-energy PPA YieldCos, utility bonds | Tax: Standard listed InvIT/equity dividend & capital gains rules
| INV-22 | FUTURE | AGENTIC_COMPUTE_ROYALTY_POOLS | Verified Enterprise API & Autonomous Workflow IP Licensing Pools | Quarterly distributions | 18% - 28% | Model commoditization requiring continuous feature moats | Recurring enterprise workflow savings share tied to deterministic SLAs |
  - *Rails & Tax (INV-22)*: Metered B2B software IP SPVs & SaaS revenue-share contracts (audited telemetry) | Tax: Royalty / SaaS operating income under 115BAA or GST LUT 0% export
| INV-23 | FUTURE | QUANTUM_RESILIENT_SYSTEMATIC_CTA | Multi-Asset Trend-Following & Volatility-Targeted Systematic Allocation | T+1 to T+2 | 10% - 15% | 22% (whipsaw range-bound regimes) | Crisis alpha during prolonged inflation/rate trends when 60/40 correlates negatively |
  - *Rails & Tax (INV-23)*: Unlevered 40-Act / UCITS Managed Futures ETFs & programmatic SMA rules | Tax: ETF/fund capital gains per holding jurisdiction
| INV-24 | FUTURE | MULTI_CURRENCY_SOVEREIGN_RESERVE | Hard-Currency Basket (USD/CHF/SGD/AED/INR) PPP Arbitrage Treasury | T+1 FX wire | 4% - 9% vs INR | FX mean-reversion cycles | Insulating purchasing power against single-currency depreciation (2-4%/yr historical INR/USD drift) |
  - *Rails & Tax (INV-24)*: LRS foreign bank/IFSC Gift City multi-currency accounts & short T-Bills | Tax: FEMA / LRS limits ($250k/yr India resident) & Schedule FA mandatory reporting

## 2. 16 GLOBAL PORTFOLIO ALLOCATION STRATEGIES (`STRAT-01`..`STRAT-16`)
| ID | Strategy | School | Horizon | Core Rule | Primary Edge | Key Failure Mode |
|---|---|---|---|---|---|---|
| STRAT-01 | Global Core-Satellite Low-Cost Indexing | Vanguard / Bogle | 10 - 30+ yrs | 80-90% Broad Global/India Index (TER < 0.30%) + 10-20% high-conviction satellites | Captures market return minus near-zero fee & tax drag | Panic selling in -40% drawdowns |
| STRAT-02 | All-Weather Risk Parity | Bridgewater / Dalio | 5 - 20+ yrs | Equalize volatility-weighted risk contribution across Growth, Recession, Inflation & Deflation regimes | Survives stagflation and rate shocks better than unhedged 100% equity | Prolonged rising rates hurting nominal duration simultaneously |
| STRAT-03 | Harvard Endowment Black-Litterman Blend | Black-Litterman (Harvard V9B) | 10 - 30 yrs | Combine market-equilibrium implied returns Sigma*w with confidence-weighted views cleanly | Eliminates extreme corner solutions of naive Markowitz mean-variance | Overconfident tactical view weights |
| STRAT-04 | Antifragile Barbell Allocation | Taleb | 5 - 25 yrs | 80-90% ultra-safe sovereign T-Bills/Runway + 10-20% convex high-upside assets (0% fragile mid-risk) | Zero catastrophic ruin with uncapped positive skew | Neglecting negative-carry decay inside speculative convex leg |
| STRAT-05 | Fractional Kelly Geometric Growth (0.25x) | Thorp / Shannon | Continuous | f* = 0.25 * (edge / variance); never bet full Kelly or borrow on margin | Maximizes median log-wealth while cutting drawdown risk by 75% vs full Kelly | Overestimating edge or underestimating fat-tail variance |
| STRAT-06 | Wide-Moat Free-Cashflow Quality Compounding | Buffett / Munger | 10 - 30+ yrs | Buy ROIC > 18%, low debt/equity (<0.5x), pricing-power businesses below intrinsic FCF yield | Tax-deferred multi-decade compounding without portfolio churn | Value traps with decaying competitive moats |
| STRAT-07 | Fama-French Five-Factor Equity Tilt | Fama-French / DFA | 15+ yrs | Tilt market beta systematically toward Small, Value, Profitability (RMW) & Conservative Investment | Empirically documented multi-decade factor diversification | Multi-year factor tracking error vs headline benchmarks |
| STRAT-08 | Swensen Institutional Liquidity Tiering | Yale / Swensen | 10 - 30+ yrs | Match liquid buckets to 3-year cash needs before allocating illiquid real/private equity | Prevents forced fire-sales during crises | Retail investors mimicking institutional illiquidity with high 2-and-20 fees |
| STRAT-09 | India Tax-Aware LTCG/STCG & 87A/44ADA Harvester | India Tax Alpha | Annual + 20 yrs | Harvest annual tax-free LTCG exemption cleanly, maximize 44ADA 50% shield & avoid short-term churn | Saves 1.0% - 2.5% net CAGR annually with zero added market risk | Violating wash/holding-period tax rules or skipping Schedule FA |
| STRAT-10 | Multi-Currency Purchasing-Power Sovereign Ladder | FX Parity / PPP | 5 - 20 yrs | Hold operating runway in domestic INR liquid bills while sweeping long-term surplus into USD/Global ACWI | Matches local INR expenses with global hard-currency wealth compounding | Exceeding FEMA/LRS boundaries or ignoring FX wire spread |
| STRAT-11 | Cashflow-First Entrepreneurial Reinvestment Waterfall | OMNIVERSE Treasury Law | Daily -> 10 yrs | Stage 1: 6m Cash Runway -> Stage 2: Zero High-Cost Debt -> Stage 3: High-ROI Business Systems -> Stage 4: Global Index Assets | Prevents risking groceries/business payroll on volatile stock swings | Keeping 100% net worth locked inside one fragile startup |
| STRAT-12 | CTA Volatility-Targeted Trend Following | Systematic Macro (`Backtester`) | 3 - 10 yrs | Scale trend weights inversely to 20d/60d realized volatility with trailing drawdown stops | Cuts left-tail drawdowns during multi-quarter equity bear regimes | Whipsaw losses in sideways choppy markets |
| STRAT-13 | Protective Collar Tail-Risk Overlay | Black-Scholes (`DerivativesEngine`) | 1 - 5 yrs | Sell OTM covered calls (~20-delta) to partially finance OTM protective puts on concentrated ESOP/equity | Converts unbounded concentration drop into bounded risk corridor | Capping upside during sharp vertical rallies |
| STRAT-14 | Profitable Micro-SaaS Rollup & Automation | Operating HoldCo | 3 - 10 yrs | Acquire cashflowing B2B SaaS < 4.5x SDE, automate support/infra with AI Agents, reinvest cashflow | 20-35% operating cash yield decoupled from public P/E multiples | Key-person founder dependency or SEO traffic collapse |
| STRAT-15 | Liability-Driven Bucket Matching | Institutional ALM | 1 - 15 yrs | Match near-term dated liabilities (tax, tuition, EMI) strictly to maturity-matched sovereign debt | Zero forced liquidation of equities at market troughs | Reinvesting fixed-maturity cash at lower future rates |
| STRAT-16 | Clean-Grid & Deep-Tech Infrastructure Compounder | Real Assets Yield | 10 - 25 yrs | Combine inflation-linked grid InvIT yield + global semiconductor/cloud picks-and-shovels | Participates in AI compute & energy bottlenecks with real tangible cashflows | Overpaying during capex hype peaks |

## 3. 12 INSTITUTIONAL RISK & VARIANCE-DRAG LAWS (`RISK-01`..`RISK-12`)
| ID | Risk Law | Category | Formula | Hard Guardrail |
|---|---|---|---|---|
| RISK-01 | Geometric vs Arithmetic Variance Drag | MATHEMATICS | `g_real ~= mu_arith - 0.5 * sigma^2` | Reject any asset claim ignoring volatility drag |
| RISK-02 | Sequence-of-Returns Ruin Risk | DECUMULATION | `early_-40%_drawdown_plus_withdrawals => permanent_capital_depletion` | Never fund near-term obligations from volatile equity |
| RISK-03 | Monte Carlo Value-at-Risk & Expected Shortfall (CVaR 99%) | TAIL_RISK | `CVaR_99 = E[loss | loss > VaR_99]` | Hard limit on 99% CVaR relative to liquid net worth |
| RISK-04 | Single-Asset / Employer Concentration Ruin | CONCENTRATION | `single_name_weight <= 15% of liquid NW (outside controlled founder company)` | Flag single equity > 25% of total wealth as CRITICAL |
| RISK-05 | Fee & Expense-Ratio Compounding Erosion | COST_DRAG | `wealth_retained_30y = (1 - ter)^30` | Zero high-load insurance-investment hybrids |
| RISK-06 | Tax-Churn & STCG Drag | TAX_DRAG | `net_cagr = gross_cagr - realized_churn_tax_drag` | Maintain dedicated tax escrow account |
| RISK-07 | Leverage, Margin Call & Forced Liquidation | LEVERAGE_RUIN | `borrowed_ratio > 0 flips survivable drawdown into total wipeout` | Block unapproved derivatives/margin execution in SecurityGovernor |
| RISK-08 | Counterparty Fraud, Rug-Pull & Guaranteed-Return Trap | GOVERNANCE | `advertised_guaranteed_alpha > sovereign_risk_free + 3% => fraud/hidden_tail_flag` | Mandatory SecurityGovernor rejection on guaranteed ROI promises |
| RISK-09 | Inflation Purchasing-Power Illusion | MACRO_REAL | `real_return = (1 + nominal) / (1 + inflation) - 1` | Always report real vs nominal wealth separately |
| RISK-10 | Illiquidity Discount & Fire-Sale Haircut | LIQUIDITY | `stressed_exit_value = nav * (1 - illiquidity_haircut)` | Verify emergency fund coverage >= 6 months first |
| RISK-11 | FX & Sovereign Home-Bias Drift | CURRENCY | `global_purchasing_power = inr_assets / fx_depreciation_factor` | Report cross-border FX impact cleanly |
| RISK-12 | Behavioral Whip-Saw & Horizon Mismatch | BEHAVIORAL | `investor_return < fund_return due to buying highs & selling bottoms` | SecurityGovernor HITL cooldown before impulsive sells |

## 4. VERIFICATION & CLI DISCIPLINE
Run `python -m omniverse.cli investments --build-everything --export-prompt --verify` to verify all 24 asset modules, WAL hash-chained paper rebalance DB, `/investments` War Room HTML, and SHA-256 manifest.