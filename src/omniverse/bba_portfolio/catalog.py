"""BBA Interview Portfolio Catalog: 12 Killer Projects, Past-Present-Future Evolution & 500+ MNC/Startup Matrix."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any, Dict, List, Optional, Tuple


@dataclass(frozen=True)
class BBAProjectSpec:
    """Canonical specification for an interview-ready BBA portfolio project."""

    project_id: int
    code: str
    slug: str
    folder_name: str
    domain: str
    title: str
    business_problem: str
    target_roles: Tuple[str, ...]
    target_companies: Tuple[str, ...]
    tools: Tuple[str, ...]
    dataset_name: str
    deliverable_files: Tuple[str, ...]
    headline_metrics: Tuple[str, ...]
    elevator_pitch_30s: str
    walkthrough_3min: str
    grilling_qas: Tuple[Tuple[str, str], ...]

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class PastPresentFutureDomain:
    """Chronological evolution across Past (1900-2015), Present (2016-2026) & Future (2027-2050+)."""

    domain_id: str
    domain_name: str
    past_era_1900_2015: str
    present_era_2016_2026: str
    future_era_2027_2050: str
    core_frameworks: Tuple[str, ...]
    interview_bridge_qa: Tuple[str, str]

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class CompanyCrackingPlaybook:
    """Company-specific interview & portfolio strategy for MNCs, GCCs & Startups."""

    rank: int
    company_name: str
    tier: str
    sector: str
    region: str
    bba_roles: Tuple[str, ...]
    hiring_funnel_rounds: Tuple[str, ...]
    core_evaluation_criteria: Tuple[str, ...]
    recommended_projects: Tuple[str, ...]
    winning_angle: str
    smart_interviewer_questions: Tuple[str, ...]

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


# ---------------------------------------------------------------------------
# 1. THE 12 KILLER BBA PORTFOLIO PROJECTS
# ---------------------------------------------------------------------------

BBA_12_PROJECTS: Tuple[BBAProjectSpec, ...] = (
    BBAProjectSpec(
        project_id=1,
        code="PRJ-01",
        slug="fmcg-3-statement-dcf-valuation",
        folder_name="01_financial_model_fmcg",
        domain="Finance & Accounting",
        title="Integrated 3-Statement Financial Model & DCF Valuation (FMCG Case)",
        business_problem=(
            "A listed Indian FMCG company has suffered ~300 bps EBITDA margin compression over 3 years "
            "while Cash Conversion Cycle ballooned from 45 to 72 days. Management needs a full 3-statement "
            "diagnostic, working capital audit, and intrinsic DCF valuation."
        ),
        target_roles=("Financial Analyst", "FP&A Associate", "Investment Banking Analyst", "Big 4 Advisory Analyst"),
        target_companies=("Goldman Sachs", "JPMorgan Chase", "Deloitte", "EY", "KPMG", "PwC", "Genpact", "ITC"),
        tools=("Microsoft Excel (Live Formulas, Scenario Toggle, Charts)", "DCF & CAPM Valuation", "ReportLab Executive Memo"),
        dataset_name="SIMULATED_PORTFOLIO_DATASET: 3Y Historical + 5Y Forecast FMCG Financials (FY24-FY31)",
        deliverable_files=("01_FMCG_3Statement_DCF_Model.xlsx", "01_Executive_Valuation_Memo.pdf", "README.md"),
        headline_metrics=(
            "Balance Sheet Check = 0.00 across all 8 years",
            "Cash Conversion Cycle expanded 45 -> 72 days (INR 340 Cr capital trapped)",
            "Base DCF vs Market Price valuation gap + 5x5 WACC x Terminal Growth grid",
        ),
        elevator_pitch_30s=(
            "I built a fully linked 3-statement model and DCF valuation for an Indian FMCG peer facing 300 bps margin pressure. "
            "With zero-error balance checks across 8 years, the model isolated INR 340 Cr trapped by a 45-to-72-day Cash Conversion Cycle "
            "expansion and benchmarked intrinsic equity value across Bull, Base, and Bear scenarios."
        ),
        walkthrough_3min=(
            "Step 1: Built segment revenue & COGS drivers in Assumptions_Drivers with a live scenario selector. "
            "Step 2: Linked Income Statement -> Balance Sheet -> Cash Flow Statement dynamically via Working Capital days (DSO/DIO/DPO) and Debt/PP&E schedules. "
            "Step 3: Computed WACC via CAPM (Risk-Free + Beta*ERP) and Unlevered FCF over 5 forecast years, cross-checked by Gordon Growth & Exit Multiple terminal values plus a 5x5 sensitivity grid."
        ),
        grilling_qas=(
            ("Walk me through how all 3 financial statements link together.", "Net Income flows from the Income Statement to Retained Earnings on the Balance Sheet and starts the Cash Flow Statement. Non-cash D&A and Working Capital deltas adjust CFO; CapEx flows to CFI and PP&E; Debt/Dividends flow to CFF; Ending Cash links directly back to Cash on the Balance Sheet."),
            ("What happens to all 3 statements if Depreciation increases by INR 10 Cr (tax rate 25%)?", "IS: EBIT drops 10 Cr, taxes drop 2.5 Cr, Net Income drops 7.5 Cr. CFS: Net Income -7.5 Cr + D&A +10 Cr = CFO up +2.5 Cr (tax shield). BS: Cash +2.5 Cr, Net PP&E -10 Cr -> Assets -7.5 Cr; Retained Earnings -7.5 Cr -> Balances."),
            ("Why did Cash Conversion Cycle expansion trap cash?", "CCC = DIO + DSO - DPO. Rising inventory days (DIO) and slower customer collections (DSO) tie up operating cash before suppliers are paid."),
            ("Why use Unlevered Free Cash Flow in DCF?", "UFCF represents cash available to all capital providers (debt + equity), matching Enterprise Value discounted at WACC before subtracting Net Debt."),
            ("When is Exit Multiple preferable to Perpetuity Growth for Terminal Value?", "When cyclical peers trade on clear EV/EBITDA bands; Gordon Growth works best for mature, steady-state cash compounders where terminal growth stays below nominal GDP."),
        ),
    ),
    BBAProjectSpec(
        project_id=2,
        code="PRJ-02",
        slug="saas-bva-variance-fpa",
        folder_name="02_bva_variance_fpa",
        domain="Finance & Accounting (FP&A)",
        title="Budget vs. Actual (BvA) Variance & Cost Governance Dashboard",
        business_problem=(
            "A growth-stage B2B SaaS firm overshot its Q3 operating budget by ~22%, compressing runway. "
            "The CFO needs price-vs-volume variance decomposition, department drill-downs, and governance controls."
        ),
        target_roles=("FP&A Analyst", "Business Finance Partner", "Management Accountant", "GCC Finance Associate"),
        target_companies=("Amazon", "Flipkart", "Swiggy", "Wells Fargo", "Genpact", "Accenture", "SAP"),
        tools=("Microsoft Excel (Variance Formulas & RAG)", "SQLite + SQL Audit Queries", "ReportLab CFO Commentary PDF"),
        dataset_name="SIMULATED_PORTFOLIO_DATASET: 12-Month x 5-Department SaaS Operating Budget & Actuals",
        deliverable_files=("02_SaaS_BvA_Variance_Model.xlsx", "02_bva_queries.sql", "02_CFO_Variance_Commentary.pdf", "README.md"),
        headline_metrics=(
            "68%+ of Q3 overrun isolated to Engineering Cloud Infrastructure volume variance",
            "Exact Price Variance vs Volume Variance decomposition across 5 cost centers",
            "Automated Red/Amber/Green variance threshold rules",
        ),
        elevator_pitch_30s=(
            "I engineered a SaaS Budget vs. Actual variance framework across 5 departments. Decomposing overruns into Price vs. Volume variance "
            "proved that 68%+ of the Q3 overspend came from unbudgeted cloud compute scaling (volume), not unit rate hikes, enabling targeted FinOps governance."
        ),
        walkthrough_3min=(
            "Step 1: Modeled monthly Budget vs. Actual spend across Engineering, Sales, Marketing, G&A, and CS. "
            "Step 2: Separated Volume Variance ((Actual Qty - Budget Qty) * Budget Price) from Rate Variance ((Actual Price - Budget Price) * Actual Qty). "
            "Step 3: Built RAG threshold alerts in Excel and SQL rollups, delivering a 1-page CFO action brief recommending reserved cloud instances and budget gates."
        ),
        grilling_qas=(
            ("Difference between Price Variance and Volume Variance?", "Volume variance measures spend deviation from consuming more or fewer units at planned unit cost; Price/Rate variance measures deviation in cost per unit."),
            ("Is an unfavorable Marketing spend variance always bad?", "No — if higher spend scales customer acquisition at healthy CAC Payback (<12 months) and LTV:CAC (>3x), revenue growth justifies controlled variance."),
            ("What does a waterfall bridge show a CFO?", "It visually reconciles budgeted EBIT to actual EBIT step-by-step across revenue mix, COGS, and departmental opex drivers."),
            ("How do you enforce cloud cost governance without slowing Engineering?", "Tag workloads by team, set 80%/100% automated spend alerts, and use 1-year reserved commitments for predictable baseline compute."),
            ("What is a rolling forecast vs static annual budget?", "A static budget locks targets at year-start; a rolling forecast updates the next 4-6 quarters monthly/quarterly using latest run-rate reality."),
        ),
    ),
    BBAProjectSpec(
        project_id=3,
        code="PRJ-03",
        slug="credit-risk-nbfc-scoring",
        folder_name="03_credit_risk_nbfc",
        domain="FinTech & Risk Management",
        title="Credit Risk Scoring, Logistic PD Model & NPA Reduction Policy",
        business_problem=(
            "A retail NBFC's Non-Performing Asset (NPA) ratio climbed toward ~15% in high-risk personal loan segments. "
            "Risk leadership needs data-driven underwriting cutoffs that slash expected credit losses without choking growth."
        ),
        target_roles=("Credit Risk Analyst", "Fintech Lending Ops", "Banking Risk Associate", "Decision Scientist"),
        target_companies=("Bajaj Finance", "HDFC Bank", "ICICI Bank", "Razorpay", "CRED", "Paytm", "JPMorgan Chase"),
        tools=("Python Logistic Regression & ROC-AUC", "SQLite + SQL Portfolio Audits", "Excel Risk Matrix", "ReportLab Policy Brief"),
        dataset_name="credit_loan_portfolio_2000.csv (2,000 Retail Loan Applications)",
        deliverable_files=("credit_loan_portfolio_2000.csv", "03_Credit_Risk_Scorecard.xlsx", "03_credit_risk_queries.sql", "03_Credit_Underwriting_Policy_Brief.pdf", "README.md"),
        headline_metrics=(
            "2,000 loan records modeled with Logistic Regression PD scoring (AUC >= 0.70)",
            "DTI > 0.42 & Tenure < 2 yrs cohorts drive ~3x-4x default multiplier",
            "Targeted cutoff cuts portfolio NPA significantly while rejecting < 15% of applications",
        ),
        elevator_pitch_30s=(
            "I analyzed 2,000 retail loans using SQL and a Logistic Regression Probability-of-Default model. Borrowers with DTI above 0.42 and under 2 years "
            "of tenure defaulted at over 3x the base rate; simulating a targeted underwriting rule cut portfolio NPA substantially while preserving >85% approval volume."
        ),
        walkthrough_3min=(
            "Step 1: Audited loan cohorts by income tier, DTI, credit score, and employment tenure via SQLite queries. "
            "Step 2: Trained an L2-regularized Logistic Regression model predicting PD and Expected Loss (EL = PD * LGD * EAD). "
            "Step 3: Constructed a 2x2 Risk vs. Ticket-Size Matrix and quantified NPA reduction vs. lost interest revenue trade-offs."
        ),
        grilling_qas=(
            ("Define Expected Loss (EL) in banking.", "EL = PD (Probability of Default) x LGD (Loss Given Default, 1 - Recovery Rate) x EAD (Exposure at Default)."),
            ("Why not reject everyone with any risk?", "Lending optimizes risk-adjusted spread (Yield - Expected Loss - Cost of Funds), not zero defaults; overly tight rules kill profitable interest margin."),
            ("What does ROC-AUC tell you for credit scoring?", "The probability that a randomly chosen defaulter receives a higher predicted risk score than a randomly chosen non-defaulter."),
            ("Difference between Gross NPA and Net NPA?", "Gross NPA is total overdue principal (>90 DPD); Net NPA subtracts specific loss provisions already held by the lender."),
            ("How would you prevent model drift after deploying new rules?", "Track Population Stability Index (PSI) monthly on application features and monitor vintage 30+/90+ DPD curves."),
        ),
    ),
    BBAProjectSpec(
        project_id=4,
        code="PRJ-04",
        slug="rfm-clv-customer-segmentation",
        folder_name="04_rfm_clv_ecommerce",
        domain="Marketing & Consumer Analytics",
        title="RFM Customer Segmentation, CLV:CAC & Churn Retention Engine",
        business_problem=(
            "An e-commerce brand spends heavily on blanket customer acquisition without knowing which cohorts drive compounding "
            "Lifetime Value versus unprofitable one-and-done discount hunters."
        ),
        target_roles=("Growth Marketing Analyst", "CRM Manager", "Consumer Insights Analyst", "Category Management Trainee"),
        target_companies=("Amazon", "Flipkart", "Nykaa", "Swiggy", "Zomato", "Hindustan Unilever", "Procter & Gamble"),
        tools=("Python RFM Quintile Scoring", "SQLite + SQL Cohort Queries", "Excel Dashboards", "PowerPoint CMO Deck (8 Slides)"),
        dataset_name="ecommerce_transactions_5000.csv (5,000 Orders across 800 Customers)",
        deliverable_files=("ecommerce_transactions_5000.csv", "04_RFM_CLV_Optimization.xlsx", "04_rfm_queries.sql", "04_CMO_Retention_Deck.pptx", "README.md"),
        headline_metrics=(
            "5,000 transactions segmented into Champions, Loyal, Potential, At Risk, Hibernating & Lost",
            "Top Champions tier generates disproportionate share of net margin",
            "30% acquisition-to-retention budget shift expands blended CLV:CAC ratio",
        ),
        elevator_pitch_30s=(
            "I segmented 5,000 e-commerce transactions across 800 customers via RFM quintile scoring and SQL cohorts. "
            "Finding that top Champions drove over a third of revenue while low-AOV discount buyers churned after order 1, I pitched an 8-slide CMO deck "
            "shifting 30% of broad ad spend into automated At-Risk retention triggers."
        ),
        walkthrough_3min=(
            "Step 1: Aggregated raw transaction logs in SQLite to compute Recency (days since last purchase), Frequency, and Monetary spend per customer. "
            "Step 2: Scored R, F, M on 1-5 quintiles and mapped 6 actionable segments with cohort CLV and CAC payback. "
            "Step 3: Built an 8-slide CMO presentation detailing 3 targeted retention campaigns (VIP early access, win-back bundles, subscription nudges)."
        ),
        grilling_qas=(
            ("Explain RFM and why Recency matters most.", "Recency measures freshness of engagement, Frequency measures habit, and Monetary measures spend capacity. Customers who bought recently have far higher response propensity than dormant whales."),
            ("Formula for Customer Lifetime Value (CLV) and healthy CLV:CAC?", "Simple CLV = (AOV x Purchase Frequency x Gross Margin %) / Churn Rate (or x Avg Lifespan). Healthy SaaS/D2C targets CLV:CAC >= 3.0x with CAC payback <= 12 months."),
            ("When can high CLV:CAC actually be a problem?", "If CLV:CAC is 10x+, the company may be under-investing in growth and ceding market share to faster rivals."),
            ("How do you avoid vanity metrics in CRM retention?", "Measure incremental lift via randomized holdout control groups rather than raw email open rates."),
            ("Difference between Cohort Retention and Aggregate Churn?", "Aggregate churn blends old loyal users with new signups, masking early onboarding drop-offs that Cohort Curves expose immediately."),
        ),
    ),
    BBAProjectSpec(
        project_id=5,
        code="PRJ-05",
        slug="multi-channel-marketing-attribution",
        folder_name="05_marketing_attribution",
        domain="Performance Marketing & Growth",
        title="5-Model Multi-Touch Marketing Attribution & ROAS Budget Simulator",
        business_problem=(
            "A D2C brand runs Google Search, Instagram, YouTube, Email, and Influencer campaigns but relies solely on Last-Click attribution, "
            "starving upper-funnel discovery channels and misallocating ad spend."
        ),
        target_roles=("Performance Marketing Analyst", "Growth Associate", "Media Strategist", "Digital Marketing Lead"),
        target_companies=("Google", "Meta", "Meesho", "CRED", "Mamaearth", "Nykaa", "GroupM"),
        tools=("Python 5-Model Attribution Engine", "Excel Interactive Budget Simulator", "ReportLab Media Brief"),
        dataset_name="attribution_journeys_3000.csv (3,000 Multi-Touch Customer Journeys)",
        deliverable_files=("attribution_journeys_3000.csv", "05_Marketing_Attribution_Simulator.xlsx", "05_Media_Allocation_Brief.pdf", "README.md"),
        headline_metrics=(
            "3,000 multi-touch paths compared across Last-Click, First-Click, Linear, Time-Decay & U-Shaped",
            "100% revenue conservation across all 5 attribution models",
            "Budget reallocation simulator modeling marginal diminishing ROAS curves",
        ),
        elevator_pitch_30s=(
            "I evaluated 3,000 multi-touch customer journeys across 5 attribution models. Last-Click over-credited Google Search and Email while blinding "
            "the team to YouTube and Instagram discovery assists; applying Time-Decay and U-Shaped modeling enabled a budget rebalance lifting blended ROAS."
        ),
        walkthrough_3min=(
            "Step 1: Parsed ordered touchpoint sequences across 5 channels in Python, conserving 100% of conversion revenue under every model. "
            "Step 2: Contrasted Last-Click, First-Click, Linear, Exponential Time-Decay (7-day half-life), and Position-Based (40/20/40) credits. "
            "Step 3: Built an Excel ROAS budget-shift simulator accounting for diminishing marginal returns at higher spend."
        ),
        grilling_qas=(
            ("Why is Last-Click attribution flawed for D2C brands?", "It gives 100% credit to the bottom-funnel closer (often branded search) and 0% to awareness video/social ads that generated demand."),
            ("When would you choose Time-Decay over Linear attribution?", "When purchase cycles are short (3-14 days) and later touches genuinely exert stronger conversion influence than early impressions."),
            ("Distinguish ROAS from Marketing ROI.", "ROAS = Ad Revenue / Ad Spend (ignores COGS/margins). ROI = (Gross Profit - Marketing Cost) / Marketing Cost."),
            ("How do you validate attribution changes in production?", "Run Geo-Lift or Conversion Lift Holdout tests (incrementality experiments), because observational attribution only measures correlation."),
            ("What is ad fatigue and how does it appear in your simulator?", "Rising CPM/CPA and falling CTR at scale cause marginal ROAS to drop below average ROAS — the exact signal to cap channel spend."),
        ),
    ),
    BBAProjectSpec(
        project_id=6,
        code="PRJ-06",
        slug="voc-sentiment-brand-monitor",
        folder_name="06_brand_sentiment_voc",
        domain="Brand Strategy & Consumer Insights",
        title="Voice of Customer (VoC) Aspect Sentiment & Brand Health Scorecard",
        business_problem=(
            "After launching a flagship consumer device, aggregate star ratings look mediocre without showing which specific product aspects "
            "(Camera, Battery, Display, Build, After-Sales) drive promoter delight versus detractor backlash."
        ),
        target_roles=("Brand Management Trainee", "Consumer Insights Associate", "Product Marketing Analyst", "CX Manager"),
        target_companies=("Hindustan Unilever", "Procter & Gamble", "Samsung", "Apple", "Boat", "ITC", "Tata Consumer Products"),
        tools=("Python Lexicon Aspect Sentiment Analyzer", "Excel Brand Scorecard & Trend Charts", "ReportLab PR & Product Memo"),
        dataset_name="product_reviews_1500.csv (1,500 Customer Reviews over 3 Launch Phases)",
        deliverable_files=("product_reviews_1500.csv", "06_Brand_Health_Scorecard.xlsx", "06_Brand_PR_Action_Report.pdf", "README.md"),
        headline_metrics=(
            "1,500 reviews scored across 5 product aspects and 3 lifecycle phases",
            "Net Sentiment Score (% Positive - % Negative) benchmarked vs competitor",
            "Root-cause breakdown separating Camera strength from Battery/Service pain",
        ),
        elevator_pitch_30s=(
            "I ran aspect-based sentiment analysis on 1,500 product reviews across 5 hardware/service dimensions. While Camera sentiment stayed strongly positive, "
            "Battery drain and After-Sales delays drove the majority of negative mentions — allowing Product and PR to target fixes instead of generic discounts."
        ),
        walkthrough_3min=(
            "Step 1: Tagged 1,500 timestamped customer reviews by product aspect (Camera, Battery, Display, Build, After-Sales) and launch phase. "
            "Step 2: Calculated Net Sentiment Score (%Pos - %Neg) and star-rating correlation per aspect. "
            "Step 3: Packaged competitive benchmarks and concrete OTA software + service SLA recovery actions into an executive scorecard."
        ),
        grilling_qas=(
            ("Why is Net Sentiment Score better than average star rating alone?", "Average rating hides bimodal polarization (5-star camera fans vs 1-star battery critics) and offers zero diagnostic actionability."),
            ("How does Net Sentiment differ from NPS?", "NPS asks future willingness-to-recommend (Promoters 9-10 minus Detractors 0-6); Net Sentiment measures unsolicited emotional polarity in real feedback text."),
            ("Why track sentiment from Launch Week through Month 3?", "Early adopters forgive bugs for features; Month 2-3 reviews reflect mainstream buyer expectations and after-sales service reality."),
            ("What is the business risk of ignoring After-Sales sentiment?", "Negative service experiences collapse repeat brand loyalty and double future CAC via poor organic word-of-mouth."),
            ("How would a Brand Manager prioritize fixes?", "Rank issues on a 2x2 Matrix of Mention Volume x Negative Impact on Star Rating to tackle high-volume detractors first."),
        ),
    ),
    BBAProjectSpec(
        project_id=7,
        code="PRJ-07",
        slug="fulfillment-bottleneck-ops",
        folder_name="07_fulfillment_bottleneck_ops",
        domain="Operations & Supply Chain",
        title="E-Commerce Fulfillment Bottleneck, Pareto & M/M/1 Queueing Analysis",
        business_problem=(
            "During peak festive sale volume, an e-commerce fulfillment network's On-Time In-Full (OTIF) delivery rate slipped sharply, "
            "spiking WISMO support tickets and COD returns."
        ),
        target_roles=("Operations Analyst", "Area Manager (Amazon)", "Supply Chain Associate", "Process Excellence Trainee"),
        target_companies=("Amazon", "Flipkart", "Delhivery", "Swiggy", "Zomato", "Zepto", "DHL"),
        tools=("Python M/M/1 Queueing & Pareto Engine", "Excel Ops Control Tower + Fishbone", "ReportLab COO Memo"),
        dataset_name="fulfillment_orders_3000.csv (3,000 Timestamped Order Fulfillment Logs)",
        deliverable_files=("fulfillment_orders_3000.csv", "07_Fulfillment_Bottleneck_Analysis.xlsx", "07_COO_Fulfillment_Turnaround_Memo.pdf", "README.md"),
        headline_metrics=(
            "3,000 orders decomposed across Pick, Pack, Linehaul & Last-Mile SLA stages",
            "Pareto analysis + M/M/1 utilization ratio (rho < 1.0) proving picking shift congestion",
            "Staggered shift + Fast-Moving Zone slotting lifts projected OTIF above 94%",
        ),
        elevator_pitch_30s=(
            "I diagnosed OTIF fulfillment SLA drops across 3,000 orders using stage-level timestamp analytics, Pareto charts, and M/M/1 queueing math. "
            "Proving that internal warehouse picking during peak shift handoffs caused the majority of delays — not external couriers — I designed staggered shifts and velocity slotting."
        ),
        walkthrough_3min=(
            "Step 1: Computed stage durations (Pick, Pack, Linehaul, Last-Mile) and SLA breach shares across 3,000 order logs. "
            "Step 2: Applied Pareto 80/20 breakdown and M/M/1 Markov queueing equations to quantify exponential wait-time spikes as utilization approaches 90%+. "
            "Step 3: Built an Excel Operations Control Tower with Fishbone/5-Whys RCA, Carrier SLA scorecards, and staggered shift ROI."
        ),
        grilling_qas=(
            ("Explain why wait time explodes non-linearly near 90% warehouse utilization.", "In M/M/1 queueing, Wq = rho / (mu * (1 - rho)). As utilization rho -> 1, the denominator approaches zero, causing queue wait times to blow up exponentially."),
            ("What does OTIF measure and why is it superior to On-Time Delivery?", "On-Time In-Full requires both meeting the promised delivery window AND delivering 100% of ordered items without missing/damaged units."),
            ("Walk through the 5 Whys on warehouse picking delays.", "1. Orders missed carrier cutoff -> 2. Pick stage took 3x SLA -> 3. Pickers crowded same aisle -> 4. High-velocity SKUs scattered randomly -> 5. No ABC slotting policy."),
            ("How do you evaluate third-party logistics (3PL) carriers?", "Scorecard combining OTIF %, First-Attempt Delivery Rate (FADR), COD Return/RTO %, Damage Claim Rate, and Cost per Shipment."),
            ("Difference between Lean and Six Sigma in fulfillment?", "Lean eliminates non-value-adding waste (walking, waiting, over-handling); Six Sigma reduces process variation and defects (<3.4 DPMO)."),
        ),
    ),
    BBAProjectSpec(
        project_id=8,
        code="PRJ-08",
        slug="inventory-abc-xyz-eoq-forecast",
        folder_name="08_inventory_eoq_forecast",
        domain="Inventory, Procurement & Demand Planning",
        title="ABC-XYZ Inventory Classification, EOQ, Safety Stock & Forecasting",
        business_problem=(
            "A multi-region FMCG distributor suffers simultaneous stockouts on top hero SKUs while tying up crores of working capital "
            "in slow-moving, erratic CZ dead stock."
        ),
        target_roles=("Demand Planner", "Supply Chain Analyst", "Procurement Trainee", "Category Operations Associate"),
        target_companies=("Walmart Global Tech", "Reliance Retail", "Unilever", "P&G", "DMart", "Asian Paints", "Nestle"),
        tools=("Excel Dynamic Formulas (EOQ, Safety Stock, MAPE)", "Python Exponential Smoothing", "ReportLab Working Capital Memo"),
        dataset_name="sku_inventory_200.csv (200 SKUs with 12-Month Demand History)",
        deliverable_files=("sku_inventory_200.csv", "08_ABC_XYZ_EOQ_Forecast.xlsx", "08_Working_Capital_Cash_Release_Memo.pdf", "README.md"),
        headline_metrics=(
            "200 SKUs mapped into 9-box ABC (Value) x XYZ (Volatility) matrix",
            "Live Excel EOQ, Safety Stock (Z * sigma * sqrt(LT)) & Reorder Point calculators",
            "Dead-stock CZ liquidation + AX automated replenishment frees working capital",
        ),
        elevator_pitch_30s=(
            "I built an ABC-XYZ inventory optimization engine across 200 SKUs and 12 months of demand. Combining Economic Order Quantity, "
            "service-level Safety Stock formulas, and Exponential Smoothing forecasts eliminated hero AX stockouts while releasing trapped CZ dead-stock cash."
        ),
        walkthrough_3min=(
            "Step 1: Classified 200 SKUs by cumulative annual revenue (ABC) and demand Coefficient of Variation (XYZ). "
            "Step 2: Implemented live Excel formulas for EOQ = SQRT(2*D*S/H), Safety Stock = Z * sigma * SQRT(Lead Time), and Reorder Point. "
            "Step 3: Benchmarked Simple Exponential Smoothing (MAPE accuracy) and quantified carrying-cost savings from liquidating CZ SKUs."
        ),
        grilling_qas=(
            ("Why combine XYZ with ABC instead of using ABC alone?", "ABC only tracks revenue importance; XYZ tracks demand predictability. An AZ item (high revenue, erratic demand) requires very different buffering than an AX steady staple."),
            ("What trade-off does Economic Order Quantity (EOQ) optimize?", "EOQ minimizes total annual inventory cost by balancing fixed Ordering Costs (decreases with bigger batches) against Holding Costs (increases with bigger batches)."),
            ("What is the Bullwhip Effect and how do you dampen it?", "Small retail demand swings amplify up the supply chain due to batch ordering, promotions, and lead-time delays; dampened via POS data sharing, smaller lot sizes, and EDLP pricing."),
            ("Why prefer MAPE or WAPE over raw MSE for BBA business stakeholders?", "Percentage errors (MAPE / Weighted APE) are scale-independent, letting executives compare forecast accuracy across high-volume and low-volume SKUs instantly."),
            ("How does Lead Time variability affect Safety Stock?", "Both longer lead time and erratic supplier lead times increase buffer stock non-linearly under joint demand-and-supply variance formulas."),
        ),
    ),
    BBAProjectSpec(
        project_id=9,
        code="PRJ-09",
        slug="market-entry-consulting-deck",
        folder_name="09_market_entry_consulting",
        domain="Corporate Strategy & Consulting",
        title="Southeast Asia FinTech Market Entry Strategy (McKinsey SCR Deck)",
        business_problem=(
            "An Indian digital payments leader wants to expand across Southeast Asia (Indonesia vs. Vietnam) and needs an executive "
            "board recommendation on TAM/SAM/SOM, regulatory risk, entry mode, and 3-year financial returns."
        ),
        target_roles=("Business Analyst (MBB)", "Management Trainee", "Corporate Strategy Associate", "Founder's Office"),
        target_companies=("McKinsey & Company", "Boston Consulting Group", "Bain & Company", "Accenture", "Kearney", "Razorpay", "PhonePe"),
        tools=("PowerPoint 12-Slide SCR Deck (python-pptx)", "Excel TAM & Entry Mode Model", "MECE & Porter Frameworks"),
        dataset_name="SIMULATED_PORTFOLIO_DATASET: Indonesia Digital Payments Bottom-Up Market Model",
        deliverable_files=("09_Market_Entry_Fintech_SEA.pptx", "09_Market_Entry_Model.xlsx", "README.md"),
        headline_metrics=(
            "12-slide McKinsey SCR Pyramid Deck ready to present on screen",
            "Bottom-up TAM / SAM / SOM (SOM <= SAM <= TAM strictly enforced)",
            "Weighted Entry Matrix selects Local Telco JV over Organic Build for faster breakeven & IRR",
        ),
        elevator_pitch_30s=(
            "I authored a 12-slide McKinsey SCR market entry deck and Excel model evaluating Southeast Asian fintech expansion. "
            "After bottoms-up TAM/SAM/SOM sizing, PESTLE, and Porter's Five Forces analysis, a weighted decision matrix proved a local telco Joint Venture "
            "beats organic entry on licensing speed and CAC, projecting Month 18 breakeven."
        ),
        walkthrough_3min=(
            "Step 1: Framed executive recommendation upfront via Situation-Complication-Resolution (SCR). "
            "Step 2: Built a bottoms-up TAM/SAM/SOM model (SMB merchants x annual GPV x net take-rate) alongside PESTLE and Porter's 5 Forces. "
            "Step 3: Scored Organic vs. Joint Venture vs. M&A across Regulatory Speed, CapEx, CAC, and Control, backing the JV recommendation with a 36M P&L, break-even, and 10-risk register."
        ),
        grilling_qas=(
            ("Explain the Pyramid Principle / SCR in consulting decks.", "Lead with the governing Answer/Resolution first so busy executives know the recommendation immediately, then support it with MECE data pillars."),
            ("Top-down vs Bottom-up market sizing — which wins interviews?", "Bottom-up (Number of target buyers x frequency x price/take-rate), cross-checked against top-down macro industry spend for sanity."),
            ("Why pick a Joint Venture over 100% Organic build in regulated fintech?", "Payment licenses (BI/QRIS in Indonesia) take 18-36 months solo; partnering with a licensed telco/bank slashes regulatory lag and gives instant distribution."),
            ("What is the biggest hidden risk in cross-border JVs?", "Governance deadlock, cultural misalignment, and IP/margin leakage if exit clauses and KPIs aren't contractually clear."),
            ("What metrics prove Product-Market Fit in a Phase 2 city pilot?", "30-day merchant retention >= 75%, net payment take-rate stability, and LTV:CAC >= 3.0x within 6 months."),
        ),
    ),
    BBAProjectSpec(
        project_id=10,
        code="PRJ-10",
        slug="erp-digital-transformation-brd",
        folder_name="10_erp_transformation_brd",
        domain="Business Analysis & Tech Consulting",
        title="Mid-Market Manufacturing ERP Transformation Business Case & BRD",
        business_problem=(
            "A growing manufacturer still runs Order-to-Cash, Procure-to-Pay, and month-end close across disconnected Excel sheets, "
            "causing 14-day financial closes, frequent GST mismatches, and high order error rates."
        ),
        target_roles=("Business Analyst", "Technology Consulting Analyst", "ERP Functional Consultant", "Transformation Associate"),
        target_companies=("Deloitte", "Accenture", "TCS", "Infosys", "Wipro", "Cognizant", "Capgemini", "SAP"),
        tools=("ReportLab Formal BRD PDF (20 Requirements)", "Excel 5Y NPV/IRR & Vendor Matrix", "As-Is / To-Be Process Design"),
        dataset_name="SIMULATED_PORTFOLIO_DATASET: 5-Year ERP TCO, Labor Savings & 4-Vendor Weighted Scorecard",
        deliverable_files=("10_ERP_ROI_Vendor_Matrix.xlsx", "10_ERP_Transformation_BRD.pdf", "README.md"),
        headline_metrics=(
            "20 structured Functional, Non-Functional & Integration requirements (REQ-001..REQ-020)",
            "4-vendor weighted scoring: Zoho ERP / NetSuite / SAP Business One / Tally Prime",
            "5-Year NPV, Payback Period & IRR model quantifying Month-End Close drop (14 -> 4 days)",
        ),
        elevator_pitch_30s=(
            "I built a complete Big 4 style ERP Transformation Business Case and 20-requirement BRD for a mid-market manufacturer. "
            "Mapping As-Is vs. To-Be O2C/P2P workflows and modeling 5-year TCO across 4 ERP vendors demonstrated a sub-2-year payback and 70% faster monthly close."
        ),
        walkthrough_3min=(
            "Step 1: Mapped As-Is vs. To-Be workflows for Order-to-Cash, Procure-to-Pay, and Financial Close, pinning exact delay hours and error rework. "
            "Step 2: Authored a formal Business Requirements Document covering Functional, NFR (uptime/RBAC), and GST/Bank API Integrations. "
            "Step 3: Built a weighted Vendor Scorecard and 5-year discounted cash flow ROI model plus a role-based Change Management training rollout."
        ),
        grilling_qas=(
            ("What distinguishes a BRD from an SRS/FRD?", "A BRD captures 'what' the business needs and why (objectives, KPIs, high-level scope); an SRS/FRD defines technical system behavior and APIs for engineers."),
            ("Why do 50%+ of ERP implementations fail?", "Poor change management, over-customizing core software to mimic broken legacy habits, and dirty master data migration."),
            ("How do you calculate NPV vs Payback Period for IT investments?", "Payback counts years until cumulative net savings cover upfront CapEx; NPV discounts all 5-year cash flows at corporate WACC to capture time value of money."),
            ("What non-functional requirements matter most for finance ERPs?", "Immutable audit trails, maker-checker RBAC segregation of duties, 99.9% uptime, and automated encrypted backups."),
            ("How would you handle shop-floor resistance to the new ERP?", "Recruit departmental super-users early, run parallel sandbox UAT, tie training to daily role pain points, and phase go-live by module."),
        ),
    ),
    BBAProjectSpec(
        project_id=11,
        code="PRJ-11",
        slug="hr-attrition-people-analytics",
        folder_name="11_hr_attrition_analytics",
        domain="HR & People Analytics",
        title="Enterprise IT Services Attrition Diagnostics & Retention ROI Model",
        business_problem=(
            "An IT services employer suffers ~24% voluntary attrition in mid-tenure engineering & analyst bands, "
            "burning hundreds of crores annually on hiring, bench idle time, and lost project ramp-up."
        ),
        target_roles=("People Analytics Specialist", "HR Analyst", "HRBP Management Trainee", "Talent Operations Associate"),
        target_companies=("TCS", "Infosys", "Wipro", "HCLTech", "Accenture", "Deloitte Human Capital", "Darwinbox"),
        tools=("Python Attrition Analytics", "SQLite + SQL Workforce Queries", "Excel Dashboard", "ReportLab CHRO Brief"),
        dataset_name="hr_employees_1500.csv (1,500 Employee Profiles & Exit Records)",
        deliverable_files=("hr_employees_1500.csv", "11_HR_Attrition_Dashboard.xlsx", "11_hr_attrition_queries.sql", "11_CHRO_Retention_Strategy_Brief.pdf", "README.md"),
        headline_metrics=(
            "1,500 employee records analyzed across Tenure, Compa-Ratio, Overtime & Manager Rating",
            "Targeted retention ROI comparing program spend vs 1.5x replacement cost",
            "Manager Effectiveness & Promotion-Stagnation risk matrix",
        ),
        elevator_pitch_30s=(
            "I diagnosed voluntary attrition across 1,500 employee records using SQL and Excel risk matrices. "
            "Proving that chronic overtime combined with promotion stagnation (>3 years) and low manager ratings drove >2.5x exit rates, "
            "I built a CHRO ROI model showing targeted skill-linked retention yields over 3x return versus replacement costs."
        ),
        walkthrough_3min=(
            "Step 1: Loaded 1,500 HR records into SQLite and segmented attrition across department, tenure band, overtime flag, compa-ratio, and manager rating. "
            "Step 2: Identified the exact high-risk 'Flight Zone' (2-4 yr tenure + overtime + stagnant promo) and clustered exit interview root causes. "
            "Step 3: Quantified replacement cost (recruiting + onboarding + productivity ramp) against targeted intervention ROI."
        ),
        grilling_qas=(
            ("Define Compa-Ratio and why it predicts flight risk.", "Compa-Ratio = Employee Salary / Market Midpoint for that grade. Falling below 0.85 while market demand is hot triggers poaching."),
            ("Difference between Regrettable and Non-Regrettable attrition?", "Regrettable attrition loses top/high-potential performers; non-regrettable attrition exits chronic underperformers. Strategy focuses on slashing regrettable exits."),
            ("Why shouldn't HR just give everyone a flat 15% raise?", "Flat raises waste budget on low-risk cohorts while failing to fix bad managers or career stagnation — the real drivers for top talent."),
            ("What is a Stay Interview vs an Exit Interview?", "Exit interviews explain why someone already left; Stay Interviews proactively uncover friction for high performers before they start interviewing elsewhere."),
            ("How do you quantify the hidden cost of employee turnover?", "Direct recruiting fees + HR/manager interview hours + signing bonuses + 3-6 months productivity ramp gap + client SLA risk."),
        ),
    ),
    BBAProjectSpec(
        project_id=12,
        code="PRJ-12",
        slug="startup-preseed-pitch-deck",
        folder_name="12_startup_pitch_deck",
        domain="Entrepreneurship, Startups & Founder's Office",
        title="B2B Autonomous Workflow Copilot: Pre-Seed Business Plan & Sequoia Pitch Deck",
        business_problem=(
            "Indian SMB logistics & D2C finance teams lose 18+ hours/week reconciling GST invoices, COD payouts, and freight bills manually. "
            "You architect and pitch a Pre-Seed SaaS startup raising INR 1.5 Cr with validated unit economics."
        ),
        target_roles=("Founder's Office Associate", "Startup BizOps / Chief of Staff", "Associate Product Manager", "VC Analyst"),
        target_companies=("Razorpay", "Zepto", "CRED", "Swiggy", "Meesho", "Freshworks", "Postman", "Blume Ventures"),
        tools=("PowerPoint 10-Slide Sequoia Deck (python-pptx)", "Excel 36M Cohort & Burn Model", "Survey Validation CSV"),
        dataset_name="startup_validation_survey_60.csv (60 SMB Buyer Discovery Responses + 36M SaaS Model)",
        deliverable_files=("startup_validation_survey_60.csv", "12_Startup_PreSeed_Pitch_Deck.pptx", "12_Startup_36M_Financial_Model.xlsx", "README.md"),
        headline_metrics=(
            "10-slide Sequoia-format Pitch Deck + 60-respondent customer validation survey",
            "SOM <= SAM <= TAM bottoms-up discipline + LTV:CAC > 4.0x unit economics",
            "36-month monthly cohort ARR, gross burn, net burn, runway & breakeven month",
        ),
        elevator_pitch_30s=(
            "I built an investor-ready Pre-Seed startup package — 60 validated SMB discovery responses, a 36-month Excel cohort & burn model, and a 10-slide Sequoia pitch deck. "
            "Enforcing strict SOM <= SAM <= TAM discipline, the model achieves healthy >4x LTV:CAC, sub-7-month CAC payback, and clear 18-month seed milestones."
        ),
        walkthrough_3min=(
            "Step 1: Validated SMB invoice reconciliation pain across 60 survey responses (measuring hours lost and willingness to pay INR 4,999/mo). "
            "Step 2: Enforced strict VentureStudio SOM <= SAM <= TAM bottoms-up sizing and modeled 36 monthly customer cohorts with churn, gross margin, burn rate, and runway. "
            "Step 3: Synthesized everything into a 10-slide Sequoia pitch deck with competitive 2x2 moat, First-100-Customer GTM playbook, and use-of-funds milestones."
        ),
        grilling_qas=(
            ("Difference between Gross Burn and Net Burn?", "Gross Burn is total monthly cash opex; Net Burn = Gross Burn - Monthly Cash Receipts. Runway = Cash Balance / Net Burn."),
            ("How do you get your first 20 B2B customers with near-zero marketing budget?", "Founder-led outbound using free 10-minute workflow tear-down audits, hyper-targeted LinkedIn DMs, and design-partner discounts in one tight cluster (e.g., Bengaluru freight/D2C)."),
            ("Why do VCs reject inflated '1% of China/India' TAM slides?", "Top-down percentages show laziness; bottoms-up (Target Logo Count x ACV) proves you know exactly who signs the check."),
            ("What is Negative Working Capital / Cash Float in SaaS?", "Collecting 12 months of annual subscription cash upfront while delivering service monthly turns customer growth into a self-funding cash engine."),
            ("What does 'Founder's Office' actually do day-to-day?", "Owns whatever critical bottleneck the founder lacks bandwidth for: investor deck metrics, pilot onboarding, GTM ops, vendor deals, or KPI war-rooms."),
        ),
    ),
)


# ---------------------------------------------------------------------------
# 2. PAST (1900-2015) -> PRESENT (2016-2026) -> FUTURE (2027-2050+) MATRIX
# ---------------------------------------------------------------------------

PAST_PRESENT_FUTURE_MATRIX: Tuple[PastPresentFutureDomain, ...] = (
    PastPresentFutureDomain(
        domain_id="PPF-01",
        domain_name="Corporate Finance & Valuation",
        past_era_1900_2015="Double-entry ledgers, DuPont ROE decomposition, CAPM (1964), Black-Scholes, static annual spreadsheets, manual PDF 10-K scraping.",
        present_era_2016_2026="Integrated 3-statement dynamic Excel models, WACC/DCF sensitivity grids, real-time API market feeds, XBRL filings & automated comps.",
        future_era_2027_2050="Continuous real-time close, AI-audited scenario trees, programmatic treasury sweeping & asset-class-isolated autonomous capital allocation.",
        core_frameworks=("3-Statement Linkage", "DCF & WACC (CAPM)", "DuPont 5-Factor ROE", "ROIC - WACC EVA Spread"),
        interview_bridge_qa=("How has valuation evolved from classic CAPM spreadsheets to AI-era finance?", "Core cash-flow math (PV = sum FCF/(1+r)^t) never changes; what changed is real-time telemetry, 1,000-path Monte Carlo tail testing, and instant sensitivity auditing."),
    ),
    PastPresentFutureDomain(
        domain_id="PPF-02",
        domain_name="FP&A & Managerial Accounting",
        past_era_1900_2015="Static annual budgets, delayed T+20 month-end closes, cost-center silos, paper voucher audits.",
        present_era_2016_2026="Rolling driver-based forecasts, Price vs. Volume variance bridges, Power BI executive dashboards, FinOps cloud cost governance.",
        future_era_2027_2050="Zero-touch continuous accounting (T+0 close), predictive anomaly prevention, autonomous SaaS unit-margin guardrails.",
        core_frameworks=("Price vs Volume Variance", "Zero-Based Budgeting", "Unit Economics Waterfall", "Driver-Based Forecasting"),
        interview_bridge_qa=("Why do modern startups replace annual budgets with driver-based rolling forecasts?", "Markets shift faster than 12-month cycles; driver models tie spend dynamically to active customer count, CAC, and cloud compute throughput."),
    ),
    PastPresentFutureDomain(
        domain_id="PPF-03",
        domain_name="Credit Risk, Banking & FinTech",
        past_era_1900_2015="Manual branch underwriting, collateral-heavy lending, batch ACH/NEFT checks, Basel I/II rules.",
        present_era_2016_2026="Logistic/ML PD scorecards, Account Aggregator cash-flow underwriting, NPCI UPI 2.0 real-time rails, ISO 20022 pacs.008 & Basel III LCR.",
        future_era_2027_2050="Sub-second multilateral FX clearing, privacy-preserving federated risk models, Air-Gapped Security Governor HITL oversight.",
        core_frameworks=("EL = PD x LGD x EAD", "Basel III LCR (>=100%)", "ROC-AUC & PSI Drift", "Risk-Adjusted Return on Capital"),
        interview_bridge_qa=("How do UPI Account Aggregators change credit underwriting vs traditional CIBIL scores?", "Bureau scores are backward-looking; Account Aggregators expose real-time cash-flow velocity and invoice liquidity for thin-file MSMEs."),
    ),
    PastPresentFutureDomain(
        domain_id="PPF-04",
        domain_name="Consumer Insights & CRM Analytics",
        past_era_1900_2015="Demographic mass segmentation, focus groups, periodic loyalty punch cards, aggregate monthly churn.",
        present_era_2016_2026="Behavioral RFM quintiles, SQL cohort decay curves, CLV:CAC unit gating, hyper-personalized lifecycle triggers.",
        future_era_2027_2050="Real-time propensity digital twins, autonomous win-back pricing within margin floors, zero-party privacy-first personalization.",
        core_frameworks=("RFM Quintile Scoring", "CLV:CAC >= 3.0x", "Cohort Retention Matrix", "Holdout Incrementality"),
        interview_bridge_qa=("Why does behavioral RFM outperform pure demographic segmentation?", "Two 28-year-old buyers in the same city behave completely differently; recent purchase frequency predicts future cash flow 5x better than age."),
    ),
    PastPresentFutureDomain(
        domain_id="PPF-05",
        domain_name="Growth, Performance Marketing & Attribution",
        past_era_1900_2015="Print/TV reach GRP, billboard brand spend ('half my ad spend is wasted'), single-touch Last-Click cookies.",
        present_era_2016_2026="Multi-touch attribution (Time-Decay / U-Shaped), ROAS marginal curves, Geo-Lift incrementality experiments, CAC payback tracking.",
        future_era_2027_2050="AI-synthesized creative testing loops, privacy-safe Media Mix Modeling (MMM) + autonomous bid/budget reallocation.",
        core_frameworks=("5-Model Attribution", "Marginal ROAS Curve", "Geo-Lift A/B Testing", "CAC Payback Months"),
        interview_bridge_qa=("How do modern teams solve cookie deprecation while proving ad ROI?", "By tripling down on causal Geo-Lift holdouts and Bayesian Media Mix Modeling rather than fragile cookie-level click tracking."),
    ),
    PastPresentFutureDomain(
        domain_id="PPF-06",
        domain_name="Brand Strategy & Voice of Customer (VoC)",
        past_era_1900_2015="4Ps McCarthy model, annual brand tracking surveys, one-way broadcast advertising, delayed PR crisis management.",
        present_era_2016_2026="Aspect-based review sentiment mining, Net Sentiment Score, creator-led trust ecosystems, rapid social listening war-rooms.",
        future_era_2027_2050="Continuous product-feedback loops linking review clusters directly to software OTA patches, engineering backlogs & AI brand agents.",
        core_frameworks=("Aspect Sentiment Matrix", "Net Promoter Score", "Keller Brand Equity", "2x2 Detractor Triage"),
        interview_bridge_qa=("How does social listening convert into hard revenue?", "Isolating high-frequency negative aspects (like battery or delivery) lets product/ops fix churn root causes before organic ratings collapse."),
    ),
    PastPresentFutureDomain(
        domain_id="PPF-07",
        domain_name="Supply Chain & Fulfillment Operations",
        past_era_1900_2015="Taylorism time-motion studies, Toyota Production System (TPS), Six Sigma DMAIC, weekly EDI warehouse batching.",
        present_era_2016_2026="10-minute dark-store quick commerce, real-time OTIF control towers, M/M/1 bottleneck modeling, dynamic carrier SLA routing.",
        future_era_2027_2050="Self-healing Core Beta resilience networks, autonomous warehouse robotics, weather/climate hazard pre-positioned inventory.",
        core_frameworks=("OTIF & SLA Pareto", "M/M/1 Queueing Math", "Ishikawa Fishbone & 5-Whys", "DMAIC Six Sigma"),
        interview_bridge_qa=("Why do Toyota's 1970s Lean concepts still win Amazon/Zepto interviews?", "Waste elimination (Muda) and bottleneck theory apply equally to assembly lines and 10-minute dark-store picking."),
    ),
    PastPresentFutureDomain(
        domain_id="PPF-08",
        domain_name="Inventory, Procurement & Demand Planning",
        past_era_1900_2015="Harris EOQ (1913), manual bin cards, static seasonal safety buffers, reactive emergency air-freight.",
        present_era_2016_2026="Joint ABC-XYZ dynamic matrices, probabilistic safety stock, exponential smoothing & ML seasonality, multi-echelon balancing.",
        future_era_2027_2050="Autonomous supplier renegotiation, digital-twin supply stress tests, zero-dead-stock circular clearance marketplaces.",
        core_frameworks=("ABC-XYZ 9-Box Matrix", "EOQ = sqrt(2DS/H)", "Safety Stock & ROP", "MAPE / WAPE Accuracy"),
        interview_bridge_qa=("How does ABC-XYZ balance working capital efficiency against stockout risk?", "It puts maximum capital protection (high Z-score) on steady hero AX items while slashing buffers and liquidating volatile dead CZ SKUs."),
    ),
    PastPresentFutureDomain(
        domain_id="PPF-09",
        domain_name="Corporate Strategy & Management Consulting",
        past_era_1900_2015="Porter's 5 Forces (1979), BCG Growth-Share Matrix, SWOT, 100-page static strategic plans.",
        present_era_2016_2026="Hypothesis-driven MECE issue trees, McKinsey SCR Pyramid decks, bottoms-up SOM <= SAM <= TAM sizing, ecosystem moat design.",
        future_era_2027_2050="Living strategy twins simulating competitor moves in real time, AI-speed strategic due diligence, sovereign dual-core resilience.",
        core_frameworks=("MECE Issue Trees", "McKinsey SCR Pyramid", "Porter's 5 Forces + PESTLE", "Entry Mode Weighted Matrix"),
        interview_bridge_qa=("What differentiates a BBA graduate using MECE from one memorizing SWOT?", "SWOT dumps unprioritized bullets; MECE structures mutually exclusive drivers tied directly to quantified P&L levers."),
    ),
    PastPresentFutureDomain(
        domain_id="PPF-10",
        domain_name="Digital Transformation & Enterprise BA",
        past_era_1900_2015="Waterfall SDLC, monolithic on-prem ERPs, multi-year multi-million dollar SAP rollouts with manual spreadsheets.",
        present_era_2016_2026="Agile sprints, As-Is/To-Be BPMN mapping, API-first cloud ERPs (NetSuite/Zoho), crisp 20-item BRDs & 5-year NPV/IRR gates.",
        future_era_2027_2050="Forward-Deployed Engineers (12-stage FDE) shipping zero-egress agentic workflows over legacy ERPs in 6-week ROI pilots.",
        core_frameworks=("As-Is vs To-Be Mapping", "Traceable BRD (FR/NFR)", "Vendor Scoring & TCO", "ADKAR Change Management"),
        interview_bridge_qa=("Why must Business Analysts quantify NPV & Change Management alongside technical specs?", "Code alone delivers zero ROI if users refuse adoption or implementation costs exceed labor and error-reduction savings."),
    ),
    PastPresentFutureDomain(
        domain_id="PPF-11",
        domain_name="HR, People Analytics & Org Design",
        past_era_1900_2015="Personnel administration, annual bell-curve appraisals, intuition-based hiring, exit interviews ignored in binders.",
        present_era_2016_2026="Predictive attrition dashboards, Compa-Ratio benchmarking, structured competency rubrics, Stay Interviews & retention ROI.",
        future_era_2027_2050="Skills-graph talent marketplaces, human+agent hybrid org charts, real-time burnout prevention telemetry.",
        core_frameworks=("Compa-Ratio Analysis", "Regrettable vs Non-Regrettable", "Replacement Cost ROI", "9-Box Talent Grid"),
        interview_bridge_qa=("How can HR speak the CFO's language in interviews?", "Translate attrition into exact rupee replacement cost and prove how targeted retention delivers >3x ROI."),
    ),
    PastPresentFutureDomain(
        domain_id="PPF-12",
        domain_name="Entrepreneurship, VC & AI-Native Business",
        past_era_1900_2015="Heavy upfront CapEx, traditional bank loans, 50-page business plans written before talking to 1 customer.",
        present_era_2016_2026="Lean Startup MVP validation, Sequoia 10-slide decks, strict LTV:CAC & Burn/Runway tracking, AI leverage with small teams.",
        future_era_2027_2050="Single-founder $100M+ AI-native conglomerates running Core Alpha autonomous commerce with Air-Gapped security governance.",
        core_frameworks=("Sequoia 10-Slide Format", "SOM <= SAM <= TAM", "Gross/Net Burn & Runway", "Founder-Led GTM Loop"),
        interview_bridge_qa=("What makes an AI-era startup founder's office candidate lethal?", "Combining customer discovery speed, unit-economics discipline, and AI workflow automation to execute 5 roles' worth of output cleanly."),
    ),
)


# ---------------------------------------------------------------------------
# 3. 100+ FLAGSHIP COMPANY CRACKING PLAYBOOKS + BRIDGE TO TOP-1000
# ---------------------------------------------------------------------------

_TIER_TEMPLATES: Dict[str, Dict[str, Any]] = {
    "MBB_STRATEGY": {
        "bba_roles": ("Business Analyst", "Junior Associate", "Research & Knowledge Analyst"),
        "rounds": ("Resume + Portfolio Screen", "Problem Solving Test (PST/Game)", "2-3 Case + PEI Rounds", "Partner Final"),
        "criteria": ("MECE Structuring", "Mental Math Speed", "McKinsey SCR Synthesis", "Personal Experience Impact"),
        "projects": ("PRJ-09", "PRJ-01", "PRJ-10"),
        "questions": (
            "What distinguishes top-10% analysts in their first 6 months here?",
            "How is AI changing entry-level research vs client synthesis on cases?",
            "What industry practice is growing fastest in the India/APAC office right now?",
        ),
    },
    "WALL_STREET_BANK": {
        "bba_roles": ("Operations Analyst", "Investment Banking / Markets Analyst", "FP&A / Risk Analyst"),
        "rounds": ("Online Quant/Finance Assessment", "HireVue / Technical Screen", "Superday (3-4 Technical + Behavioral)", "MD Fit"),
        "criteria": ("3-Statement Fluency", "Attention to Detail", "Risk & Control Mindset", "Commercial Market Awareness"),
        "projects": ("PRJ-01", "PRJ-03", "PRJ-02"),
        "questions": (
            "What operational risk or regulatory change is top-of-mind for this desk?",
            "How do analysts balance speed with zero-defect accuracy under market cutoffs?",
            "What makes an entry-level analyst immediately trusted by VPs?",
        ),
    },
    "BIG_TECH_F500": {
        "bba_roles": ("Business / Operations Analyst", "Account / Program Coordinator", "Sales / BizOps Associate"),
        "rounds": ("Online Assessment", "Recruiter Screen", "3-4 Functional + Behavioral Loops", "Bar Raiser / Culture Fit"),
        "criteria": ("Structured Data Thinking", "Customer Obsession", "Cross-Functional Ownership", "Metrics Fluency"),
        "projects": ("PRJ-07", "PRJ-04", "PRJ-05"),
        "questions": (
            "Which North Star metric does this team move every week?",
            "What is the hardest operational or adoption bottleneck on your roadmap?",
            "How does an associate earn scope beyond day-one tasks?",
        ),
    },
    "BIG4_CONSULTING": {
        "bba_roles": ("Advisory / Assurance Analyst", "Business Transformation Analyst", "Tax / Deal Advisory Associate"),
        "rounds": ("Aptitude & Verbal Test", "Group Discussion / Case", "Manager Technical Round", "Partner HR Round"),
        "criteria": ("Process Mapping & BRD", "Accounting & Financial Rigor", "Client Communication", "Excel/BI Readiness"),
        "projects": ("PRJ-10", "PRJ-01", "PRJ-02"),
        "questions": (
            "What client transformation pain points are most urgent this quarter?",
            "How quickly can analysts get exposure across multiple engagements?",
            "Which technical tools beyond Excel give new joiners the fastest edge?",
        ),
    },
    "GLOBAL_GCC": {
        "bba_roles": ("Management Trainee", "Process & Analytics Associate", "Finance / Risk Operations Analyst"),
        "rounds": ("Aptitude + SQL/Excel Test", "Case / Situation Assessment", "Hiring Manager Technical", "HR & Stability Round"),
        "criteria": ("SLA & Process Rigor", "Data & SQL Literacy", "Cost/Efficiency Orientation", "Stakeholder Clarity"),
        "projects": ("PRJ-02", "PRJ-07", "PRJ-11"),
        "questions": (
            "How does this India GCC center own global decision-making vs execution?",
            "Where is automation creating the highest productivity leverage for the team?",
            "What separates high performers ready for lead roles in 18 months?",
        ),
    },
    "FMCG_RETAIL_F500": {
        "bba_roles": ("Management Trainee (Sales/Marketing)", "Supply Chain / Demand Planner", "Brand & Trade Associate"),
        "rounds": ("Gamified Aptitude", "Case / Group Discussion", "Functional Panel (Sales/Brand/SCM)", "Leadership Round"),
        "criteria": ("Consumer Empathy", "Distribution & Margin Math", "Inventory & Forecast Rigor", "Field Execution Grit"),
        "projects": ("PRJ-04", "PRJ-06", "PRJ-08"),
        "questions": (
            "How is quick-commerce changing traditional general-trade channel margins?",
            "What makes a Management Trainee thrive during initial field/sales stints?",
            "Which category innovation is driving incremental household penetration?",
        ),
    },
    "HIGH_GROWTH_STARTUP": {
        "bba_roles": ("Founder's Office Associate", "Growth / Revenue Ops Analyst", "City Ops / APM"),
        "rounds": ("Take-Home Case / Assignment", "Hiring Manager Deep-Dive", "Cross-Functional / Product Round", "Founder Culture Chat"),
        "criteria": ("High Ownership & Bias for Action", "First-Principles Unit Economics", "0-to-1 Scrappiness", "Data-Backed Speed"),
        "projects": ("PRJ-12", "PRJ-04", "PRJ-05"),
        "questions": (
            "What is the single hair-on-fire bottleneck I could own in week 1?",
            "Which unit-economics metric matters most to the company over the next 2 quarters?",
            "What distinguishes people who 10x their scope in this startup?",
        ),
    },
}

# (company_name, tier, sector, region, winning_angle, custom_roles_or_none)
_FLAGSHIP_COMPANY_SEEDS: Tuple[Tuple[str, str, str, str, str, Optional[Tuple[str, ...]]], ...] = (
    # MBB & Elite Strategy (10)
    ("McKinsey & Company", "MBB_STRATEGY", "Strategy Consulting", "Global / India", "Lead with PRJ-09 SCR Market Entry & MECE bottoms-up sizing; prep PEI stories around personal leadership impact.", ("Business Analyst", "Junior Research Analyst", "Capabilities & Insights Analyst")),
    ("Boston Consulting Group (BCG)", "MBB_STRATEGY", "Strategy Consulting", "Global / India", "Emphasize quantitative business model innovation (PRJ-09 + PRJ-04) and hypothesis-first structured trees.", ("Associate", "Knowledge Analyst", "Business Operations Analyst")),
    ("Bain & Company", "MBB_STRATEGY", "Strategy Consulting", "Global / BCN India", "Highlight Private Equity commercial due diligence fluency (PRJ-01 DCF + PRJ-09 Market Entry).", ("Associate Consultant", "Analyst (BCN)", "Data Analytics Associate")),
    ("Kearney", "MBB_STRATEGY", "Operations & Strategy Consulting", "Global / India", "Showcase PRJ-07 Fulfillment Bottleneck & PRJ-08 ABC-XYZ EOQ procurement savings.", None),
    ("Oliver Wyman", "MBB_STRATEGY", "Financial & Strategy Consulting", "Global / India", "Combine PRJ-03 Credit Risk PD modeling with PRJ-01 financial valuation precision.", None),
    ("Strategy& (PwC)", "MBB_STRATEGY", "Strategy Consulting", "Global / India", "Bridge corporate strategy (PRJ-09) directly into digital ERP execution (PRJ-10).", None),
    ("L.E.K. Consulting", "MBB_STRATEGY", "Strategy & Healthcare Consulting", "Global / India", "Focus on bottoms-up TAM/SAM/SOM rigor (PRJ-09 & PRJ-12).", None),
    ("Roland Berger", "MBB_STRATEGY", "Industrial & Strategy Consulting", "EU / Global", "Combine manufacturing ERP ROI (PRJ-10) with supply chain inventory math (PRJ-08).", None),
    ("Alvarez & Marsal", "MBB_STRATEGY", "Turnaround & Restructuring", "Global / India", "Bring cash-flow liquidity focus: PRJ-01 Cash Conversion Cycle + PRJ-02 BvA cost cuts.", None),
    ("Arthur D. Little", "MBB_STRATEGY", "Technology & Innovation Consulting", "Global / India", "Connect Past-Present-Future tech transitions (PRJ-10 + PRJ-12) to P&L impact.", None),

    # Wall Street & Global Banking (15)
    ("Goldman Sachs", "WALL_STREET_BANK", "Investment Banking & Operations", "US / Bengaluru", "Demonstrate rock-solid 3-statement accuracy (PRJ-01), risk discipline (PRJ-03), and zero-defect execution.", ("Operations Analyst", "Global Banking & Markets Analyst", "Controllers Analyst")),
    ("JPMorgan Chase", "WALL_STREET_BANK", "Commercial & Investment Banking", "US / Mumbai / Bengaluru", "Pair PRJ-01 DCF/Working Capital mastery with PRJ-03 credit underwriting and regulatory awareness.", ("Commercial Banking Analyst", "Finance & Business Management Analyst", "Risk Analyst")),
    ("Morgan Stanley", "WALL_STREET_BANK", "Wealth & Institutional Securities", "US / Mumbai / Bengaluru", "Highlight PRJ-01 intrinsic valuation + PRJ-02 variance reporting precision.", None),
    ("Citigroup", "WALL_STREET_BANK", "Global Banking & Markets", "US / India", "Connect cross-border cash flows (PRJ-01) with credit portfolio risk scoring (PRJ-03).", None),
    ("Bank of America", "WALL_STREET_BANK", "Global Banking & Ops", "US / India", "Showcase controls-first financial reconciliation (PRJ-02) and credit metrics (PRJ-03).", None),
    ("BlackRock", "WALL_STREET_BANK", "Asset Management & Aladdin", "US / Mumbai / Gurgaon", "Emphasize data-driven portfolio risk thinking (PRJ-01 + PRJ-03) and analytical rigor.", None),
    ("Blackstone", "WALL_STREET_BANK", "Private Equity & Alternatives", "US / Mumbai", "Lead with LBO/DCF value creation levers (PRJ-01 margin & working capital cash release).", None),
    ("HSBC", "WALL_STREET_BANK", "Global Banking & GCC", "UK / India", "Focus on commercial lending credit underwriting (PRJ-03) and BvA cost controls (PRJ-02).", None),
    ("Wells Fargo", "WALL_STREET_BANK", "Banking & Financial GCC", "US / Bengaluru / Hyderabad", "Highlight consumer credit NPA modeling (PRJ-03) and clean audit controls (PRJ-02).", None),
    ("Barclays", "WALL_STREET_BANK", "Investment Bank & Tech GCC", "UK / Pune / Noida", "Bridge financial variance reporting (PRJ-02) with operational risk analytics (PRJ-03).", None),
    ("Deutsche Bank", "WALL_STREET_BANK", "Corporate & Investment Bank", "EU / Pune / Bengaluru", "Focus on liquidity ratios, working capital cycles (PRJ-01), and credit risk.", None),
    ("UBS", "WALL_STREET_BANK", "Wealth Management", "Switzerland / India", "Showcase client portfolio analytics and 3-statement valuation fundamentals (PRJ-01).", None),
    ("Standard Chartered", "WALL_STREET_BANK", "Emerging Markets Banking", "UK / Chennai / Bengaluru", "Combine SEA/India cross-border market entry (PRJ-09) with trade credit risk (PRJ-03).", None),
    ("Nomura", "WALL_STREET_BANK", "Investment Banking & Research", "Japan / Mumbai", "Lead with crisp FMCG equity DCF modeling (PRJ-01) and executive memo writing.", None),
    ("State Street", "WALL_STREET_BANK", "Custody & Fund Accounting", "US / Bengaluru / Hyderabad", "Emphasize reconciliation accuracy, NAV controls, and Excel automation (PRJ-01, PRJ-02).", None),

    # Big 4 & Tech/Ops Consulting (12)
    ("Deloitte", "BIG4_CONSULTING", "Advisory, Audit & Consulting", "Global / USI India", "Lead with PRJ-10 ERP Transformation BRD + PRJ-01 Financial Model; emphasize client communication.", ("Analyst (Advisory/USI)", "Business Technology Analyst", "Audit & Assurance Associate")),
    ("EY", "BIG4_CONSULTING", "Assurance, Tax, Strategy & Transactions", "Global / GDS India", "Combine PRJ-01 financial diligence with PRJ-02 variance audits and clean Excel modeling.", None),
    ("KPMG", "BIG4_CONSULTING", "Audit, Tax & Management Consulting", "Global / India", "Show process controls (PRJ-10) + risk analytics (PRJ-03) + financial statement mastery (PRJ-01).", None),
    ("PwC", "BIG4_CONSULTING", "Advisory & Assurance", "Global / Acceleration Center", "Highlight transformation ROI (PRJ-10) and data-backed commercial strategy (PRJ-09).", None),
    ("Accenture", "BIG4_CONSULTING", "Strategy, Tech & Operations", "Global / India", "Pair PRJ-10 Digital Transformation BRD with PRJ-07 Operations bottleneck fixes.", ("Associate Business Analyst", "Operations Associate", "Consulting Analyst")),
    ("Capgemini", "BIG4_CONSULTING", "IT & Business Consulting", "EU / India", "Present PRJ-10 As-Is/To-Be ERP maps and change management rollout clearly.", None),
    ("Cognizant", "BIG4_CONSULTING", "Digital Business & Consulting", "US / India", "Combine business requirements gathering (PRJ-10) with SQL/BI analytics (PRJ-04).", None),
    ("Tata Consultancy Services (TCS)", "BIG4_CONSULTING", "IT Services & Business Process", "India / Global", "Highlight PRJ-10 ERP Business Case + PRJ-11 IT Services Attrition Retention ROI.", ("Management Trainee", "Business Operations Analyst", "HR/BPS Analyst")),
    ("Infosys", "BIG4_CONSULTING", "Consulting, BPM & IT", "India / Bengaluru", "Connect PRJ-10 enterprise transformation with PRJ-11 talent retention analytics.", None),
    ("Wipro", "BIG4_CONSULTING", "IT Services & Consulting", "India / Bengaluru", "Showcase process optimization (PRJ-07, PRJ-10) and people analytics (PRJ-11).", None),
    ("HCLTech", "BIG4_CONSULTING", "Enterprise Tech & Ops", "India / Global", "Combine B2B operational SLAs (PRJ-07) with financial margin variance (PRJ-02).", None),
    ("Tech Mahindra", "BIG4_CONSULTING", "Telecom & Enterprise IT", "India / Global", "Highlight customer retention RFM (PRJ-04) and workforce attrition fixes (PRJ-11).", None),

    # Big Tech & Fortune 500 Tech (15)
    ("Amazon", "BIG_TECH_F500", "E-Commerce & Cloud", "US / India", "Map every story to Amazon's 16 Leadership Principles! PRJ-07 Fulfillment M/M/1 & OTIF + PRJ-04 Customer Obsession.", ("Area / Operations Manager", "Business Analyst", "Vendor / Account Associate")),
    ("Google", "BIG_TECH_F500", "Search, Cloud & Ads", "US / Bengaluru / Hyderabad", "Pair PRJ-05 Multi-Touch ROAS Attribution with structured GCA (General Cognitive Ability) thinking.", ("gTech Ads Strategist", "Account Strategist", "BizOps Analyst")),
    ("Microsoft", "BIG_TECH_F500", "Cloud & Enterprise SaaS", "US / India", "Showcase PRJ-02 SaaS BvA Cloud FinOps + PRJ-10 Enterprise ERP ROI.", ("Business Program Coordinator", "Sales Operations Analyst", "Finance Rotational Analyst")),
    ("Apple", "BIG_TECH_F500", "Consumer Hardware & Ecosystem", "US / Bengaluru", "Highlight PRJ-08 Supply Chain Precision + PRJ-06 VoC Brand Aspect Sentiment.", ("Supply Demand Planner", "Retail Operations Specialist", "Sales Analyst")),
    ("Meta", "BIG_TECH_F500", "Social Platforms & Ads", "US / India", "Lead with PRJ-05 Multi-Channel Attribution & Geo-Lift incrementality experiments.", ("Client Solutions Manager", "Marketing Science Analyst", "Operations Specialist")),
    ("NVIDIA", "BIG_TECH_F500", "AI Compute & Semiconductors", "US / India", "Showcase PRJ-08 high-value component forecasting + PRJ-02 AI capex/opex governance.", None),
    ("Adobe", "BIG_TECH_F500", "Creative & Experience Cloud SaaS", "US / Noida / Bengaluru", "Combine PRJ-04 SaaS LTV:CAC retention with PRJ-02 ARR/BvA analytics.", None),
    ("Salesforce", "BIG_TECH_F500", "Enterprise CRM SaaS", "US / India", "Highlight PRJ-04 CRM RFM segmentation + PRJ-10 enterprise workflow adoption.", None),
    ("Oracle", "BIG_TECH_F500", "Database & Cloud ERP", "US / Bengaluru", "Directly showcase PRJ-10 NetSuite/ERP vendor matrix & financial close acceleration.", None),
    ("SAP", "BIG_TECH_F500", "Enterprise ERP", "EU / Bengaluru", "Lead with PRJ-10 SAP Business One BRD & O2C/P2P cycle-time savings.", None),
    ("Cisco", "BIG_TECH_F500", "Networking & Enterprise Security", "US / Bengaluru", "Highlight PRJ-08 hardware inventory EOQ + PRJ-02 partner/channel BvA.", None),
    ("IBM", "BIG_TECH_F500", "Hybrid Cloud & Consulting", "US / India", "Bring PRJ-10 ERP Transformation + PRJ-11 IBM-style HR Attrition modeling.", None),
    ("Intel", "BIG_TECH_F500", "Semiconductors", "US / Bengaluru", "Focus on PRJ-08 multi-month demand planning and capital equipment variance (PRJ-02).", None),
    ("Qualcomm", "BIG_TECH_F500", "Mobile & Edge Silicon", "US / India", "Connect PRJ-06 smartphone VoC consumer benchmarks to OEM partner strategy.", None),
    ("ServiceNow", "BIG_TECH_F500", "Enterprise Workflow Automation", "US / Hyderabad / Bengaluru", "Showcase PRJ-10 As-Is/To-Be workflow automation & SLA speed gains.", None),

    # Global Analytics, KPO & GCCs (10)
    ("Genpact", "GLOBAL_GCC", "Finance Ops & Analytics", "US / India", "Lead with PRJ-02 BvA financial controls, PRJ-01 3-statement fluency & Lean Six Sigma.", ("Management Trainee (F&A)", "Process Associate", "Business Analyst")),
    ("EXL Service", "GLOBAL_GCC", "Analytics & Insurance/Banking Ops", "US / India", "Showcase PRJ-03 Credit Risk PD/NPA SQL + PRJ-04 RFM segmentation.", None),
    ("Mu Sigma", "GLOBAL_GCC", "Decision Sciences", "Bengaluru", "Demonstrate first-principles problem decomposition across PRJ-05 Attribution & PRJ-07 Ops.", ("Trainee Decision Scientist", "Business Analyst")),
    ("Fractal Analytics", "GLOBAL_GCC", "Enterprise AI & Consumer Analytics", "Mumbai / Bengaluru", "Present PRJ-04 CPG/Retail CLV + PRJ-06 Sentiment analytics cleanly.", None),
    ("ZS Associates", "GLOBAL_GCC", "Sales & Marketing Consulting", "US / Pune / Gurgaon", "Highlight PRJ-05 Marketing Attribution, quantitative guesstimates & Excel rigor.", ("Business Operations Associate", "Decision Analytics Associate")),
    ("Gartner", "GLOBAL_GCC", "Research & Advisory", "US / Gurgaon / Mumbai", "Emphasize structured industry research (PRJ-09 PESTLE/Porter) + executive communication.", ("Research Associate", "Client Success Associate")),
    ("Target India GCC", "GLOBAL_GCC", "Retail Supply Chain & Merchandising", "US / Bengaluru", "Lead with PRJ-08 ABC-XYZ Inventory + PRJ-07 Fulfillment OTIF optimization.", None),
    ("Walmart Global Tech", "GLOBAL_GCC", "Retail & Omnichannel SCM", "US / Bengaluru / Chennai", "Highlight PRJ-08 Inventory Forecasting + PRJ-07 last-mile bottleneck elimination.", None),
    ("Fidelity Investments", "GLOBAL_GCC", "Asset Management & Wealth Tech", "US / Bengaluru / Chennai", "Showcase PRJ-01 DCF/Working Capital + PRJ-02 budget controls.", None),
    ("American Express", "GLOBAL_GCC", "Payments & Credit Risk", "US / Gurgaon / Bengaluru", "Lead with PRJ-03 Credit Risk PD/DTI modeling + PRJ-04 cardholder LTV.", None),

    # Fortune 500 FMCG, Consumer, Industrial & Logistics (16)
    ("Hindustan Unilever (Unilever)", "FMCG_RETAIL_F500", "FMCG", "UK / Mumbai", "Show deep grasp of rural/urban brand insights (PRJ-06), GT vs quick-commerce margins (PRJ-04), and distributor inventory (PRJ-08).", ("Management Trainee (UFLP)", "Customer Development Executive", "Supply Chain Trainee")),
    ("Procter & Gamble (P&G)", "FMCG_RETAIL_F500", "FMCG", "US / Mumbai", "Prepare Peak Performance STAR stories + PRJ-04/PRJ-06 brand/consumer P&L mastery.", ("Brand Associate", "Sales & Marketing Intern/Trainee", "Supply Network Analyst")),
    ("Nestle", "FMCG_RETAIL_F500", "FMCG Food & Beverage", "Switzerland / Gurgaon", "Highlight PRJ-08 perishables demand forecasting & EOQ + distributor fill rates.", None),
    ("ITC Limited", "FMCG_RETAIL_F500", "FMCG, Hotels & Agri", "India / Kolkata / Bengaluru", "Showcase PRJ-01 FMCG 3-Statement DCF + PRJ-08 distributor working capital optimization.", None),
    ("PepsiCo", "FMCG_RETAIL_F500", "Food & Beverages", "US / Gurgaon", "Combine PRJ-05 trade/digital marketing ROI with PRJ-07 bottling/route fulfillment.", None),
    ("The Coca-Cola Company", "FMCG_RETAIL_F500", "Beverages", "US / Gurgaon", "Focus on retail outlet execution, seasonal demand forecasting (PRJ-08), and brand health (PRJ-06).", None),
    ("Mondelez International", "FMCG_RETAIL_F500", "Snacking & FMCG", "US / Mumbai", "Show festive demand spikes (PRJ-08) + impulse brand marketing ROI (PRJ-05).", None),
    ("Reckitt", "FMCG_RETAIL_F500", "Health & Hygiene FMCG", "UK / Gurgaon", "Emphasize P&L ownership, gross margin expansion (PRJ-01), and digital brand insights (PRJ-06).", None),
    ("Colgate-Palmolive", "FMCG_RETAIL_F500", "Oral & Personal Care", "US / Mumbai", "Focus on inventory turns (PRJ-08) and trade spend attribution (PRJ-05).", None),
    ("L'Oreal", "FMCG_RETAIL_F500", "Beauty & D2C", "EU / Mumbai", "Lead with PRJ-05 D2C skincare multi-channel attribution + PRJ-06 social brand health.", None),
    ("Reliance Industries", "FMCG_RETAIL_F500", "Retail, Jio & Energy", "India / Mumbai", "Showcase PRJ-08 omni-retail inventory scale + PRJ-09 market entry expansion.", None),
    ("Tata Consumer Products", "FMCG_RETAIL_F500", "FMCG & Beverages", "India / Mumbai / Bengaluru", "Highlight PRJ-01 FMCG margin bridge + PRJ-04 consumer cohort retention.", None),
    ("Asian Paints", "FMCG_RETAIL_F500", "Paints & Home Decor", "India / Mumbai", "Directly reference PRJ-08 SKU forecasting + depot replenishment turnaround.", None),
    ("Mahindra & Mahindra", "FMCG_RETAIL_F500", "Auto & Farm Equipment", "India / Mumbai", "Combine PRJ-10 manufacturing ERP transformation + PRJ-08 dealer inventory control.", None),
    ("DHL", "FMCG_RETAIL_F500", "Global Logistics", "EU / Global", "Lead with PRJ-07 multi-stage fulfillment bottlenecks, carrier SLAs & customs Pareto.", None),
    ("Maersk", "FMCG_RETAIL_F500", "Maritime & Integrated Logistics", "EU / Global", "Showcase PRJ-07 hub-and-spoke transit variance + PRJ-02 container cost variance.", None),

    # High-Growth Startups & Unicorns (25)
    ("Flipkart", "HIGH_GROWTH_STARTUP", "E-Commerce", "Bengaluru", "Show e-commerce P&L fluency: PRJ-07 Big Billion Day bottleneck RCA + PRJ-04 RFM retention + PRJ-08 inventory.", ("Category Associate", "Business Analyst", "Supply Chain Management Trainee")),
    ("Myntra", "HIGH_GROWTH_STARTUP", "Fashion E-Commerce", "Bengaluru", "Focus on return-rate mitigation, seasonal inventory liquidation (PRJ-08), and customer LTV (PRJ-04).", None),
    ("Meesho", "HIGH_GROWTH_STARTUP", "Value E-Commerce", "Bengaluru", "Emphasize zero-commission unit economics, RTO reduction (PRJ-07), and Tier-2/3 buyer cohorts (PRJ-04).", None),
    ("Razorpay", "HIGH_GROWTH_STARTUP", "FinTech Payments & Neo-Banking", "Bengaluru", "Lead with PRJ-09 SEA FinTech Market Entry + PRJ-03 Merchant Credit Risk + PRJ-12 B2B SaaS GTM.", ("Founder's Office", "Product Ops / APM", "Growth & Risk Analyst")),
    ("PhonePe", "HIGH_GROWTH_STARTUP", "FinTech & UPI", "Bengaluru", "Pair PRJ-09 payments expansion with PRJ-03 lending underwriting & PRJ-04 merchant retention.", None),
    ("Paytm", "HIGH_GROWTH_STARTUP", "Payments & Financial Services", "Noida", "Focus on merchant loan NPA discipline (PRJ-03) and soundbox/subscription retention (PRJ-04).", None),
    ("CRED", "HIGH_GROWTH_STARTUP", "Premium FinTech & Credit", "Bengaluru", "Lead with PRJ-03 prime credit risk segmentation + PRJ-05 brand/performance attribution.", None),
    ("Zerodha", "HIGH_GROWTH_STARTUP", "WealthTech & Brokerage", "Bengaluru", "Respect profitable zero-burn bootstrapping ethos; showcase PRJ-01 finance rigor & PRJ-02 cost discipline.", None),
    ("Groww", "HIGH_GROWTH_STARTUP", "Retail Investing & Wealth", "Bengaluru", "Combine PRJ-04 retail cohort retention with PRJ-05 CAC payback optimization.", None),
    ("Swiggy", "HIGH_GROWTH_STARTUP", "Food Delivery & Instamart", "Bengaluru", "Showcase hyperlocal dark-store inventory (PRJ-08) + delivery rider queueing/OTIF (PRJ-07).", ("City Operations Manager", "Category / Revenue Analyst", "Founder's Office")),
    ("Zomato", "HIGH_GROWTH_STARTUP", "Food Delivery & Blinkit", "Gurgaon", "Lead with contribution-margin-per-order math, dark-store replenishment (PRJ-08) & retention (PRJ-04).", None),
    ("Zepto", "HIGH_GROWTH_STARTUP", "10-Minute Quick Commerce", "Mumbai / Bengaluru", "Highlight sub-3-minute dark-store picking M/M/1 queueing (PRJ-07) and SKU velocity slotting (PRJ-08).", None),
    ("Blinkit", "HIGH_GROWTH_STARTUP", "Quick Commerce", "Gurgaon", "Combine fast-moving SKU forecasting (PRJ-08) with store-level throughput SLA diagnostics (PRJ-07).", None),
    ("Nykaa", "HIGH_GROWTH_STARTUP", "Beauty & Omnichannel Retail", "Mumbai", "Lead with PRJ-05 D2C skincare attribution + PRJ-04 beauty repeat-buyer CLV.", None),
    ("Lenskart", "HIGH_GROWTH_STARTUP", "Omnichannel Eyewear", "Gurgaon", "Connect automated manufacturing ERP (PRJ-10) with store-level unit economics (PRJ-12).", None),
    ("Urban Company", "HIGH_GROWTH_STARTUP", "Managed Home Services", "Gurgaon", "Showcase service-partner supply-demand matching (PRJ-07 queueing) and partner retention (PRJ-11).", None),
    ("Ather Energy", "HIGH_GROWTH_STARTUP", "EV Mobility", "Bengaluru", "Focus on BOM/inventory EOQ (PRJ-08), customer sentiment (PRJ-06) & dealer rollout (PRJ-09).", None),
    ("Freshworks", "HIGH_GROWTH_STARTUP", "Global B2B SaaS", "Chennai / US", "Showcase PRJ-02 SaaS BvA metrics + PRJ-12 LTV:CAC & net dollar retention thinking.", None),
    ("Zoho", "HIGH_GROWTH_STARTUP", "Bootstrapped B2B SaaS Suite", "Chennai", "Directly highlight PRJ-10 Zoho ERP vendor business case + profitable customer-first mindset.", None),
    ("Postman", "HIGH_GROWTH_STARTUP", "Developer Platform SaaS", "Bengaluru / SF", "Connect product-led growth cohorts (PRJ-04) with enterprise SaaS GTM (PRJ-12).", None),
    ("BrowserStack", "HIGH_GROWTH_STARTUP", "Testing Infrastructure SaaS", "Mumbai / Dublin", "Emphasize global inbound attribution (PRJ-05) and enterprise account expansion (PRJ-02).", None),
    ("Chargebee", "HIGH_GROWTH_STARTUP", "Subscription Billing SaaS", "Chennai / US", "Lead with SaaS recurring revenue BvA (PRJ-02) and involuntary churn recovery (PRJ-04).", None),
    ("Darwinbox", "HIGH_GROWTH_STARTUP", "Enterprise HR Tech SaaS", "Hyderabad", "Directly demo PRJ-11 HR Attrition Analytics & CHRO retention ROI!", None),
    ("Delhivery", "HIGH_GROWTH_STARTUP", "Express Logistics Tech", "Gurgaon", "Highlight PRJ-07 hub-linehaul bottleneck math + carrier SLA optimization.", None),
    ("PhysicsWallah", "HIGH_GROWTH_STARTUP", "EdTech Hybrid", "Noida", "Combine PRJ-04 student retention cohorts with PRJ-12 center-level unit economics.", None),
)


_CUSTOM_CRITERIA: Dict[str, Tuple[str, ...]] = {
    "Amazon": ("16 Leadership Principles", "Customer Obsession", "Dive Deep Metrics", "Operational Ownership"),
    "Google": ("General Cognitive Ability (GCA)", "Googleyness & Leadership", "Structured Data Thinking", "Attribution Fluency"),
    "McKinsey & Company": ("MECE Structuring", "Personal Experience Impact (PEI)", "Mental Math Speed", "SCR Pyramid Synthesis"),
    "Goldman Sachs": ("3-Statement Fluency", "Risk & Control Leadership", "Commercial Market Awareness", "Zero-Defect Execution"),
}


def _build_flagship_playbooks() -> Tuple[CompanyCrackingPlaybook, ...]:
    items: List[CompanyCrackingPlaybook] = []
    for idx, (name, tier, sector, region, angle, custom_roles) in enumerate(_FLAGSHIP_COMPANY_SEEDS, start=1):
        tmpl = _TIER_TEMPLATES[tier]
        items.append(
            CompanyCrackingPlaybook(
                rank=idx,
                company_name=name,
                tier=tier,
                sector=sector,
                region=region,
                bba_roles=custom_roles or tmpl["bba_roles"],
                hiring_funnel_rounds=tmpl["rounds"],
                core_evaluation_criteria=_CUSTOM_CRITERIA.get(name, tmpl["criteria"]),
                recommended_projects=tmpl["projects"],
                winning_angle=angle,
                smart_interviewer_questions=tmpl["questions"],
            )
        )
    return tuple(items)


FLAGSHIP_COMPANY_PLAYBOOKS: Tuple[CompanyCrackingPlaybook, ...] = _build_flagship_playbooks()


def list_target_companies(
    *,
    tier: Optional[str] = None,
    query: Optional[str] = None,
    limit: int = 600,
) -> List[Dict[str, Any]]:
    """Return 103 flagship BBA company playbooks enriched seamlessly with Top-1000 Global Companies (500+ total)."""
    # Lazy import avoids pulling megacorp graph on initial module load unless listing 500+ companies
    from omniverse.megacorp.top1000 import TOP_1000_COMPANIES

    tier_norm = tier.strip().upper() if tier else None
    q_norm = query.strip().lower() if query else None

    results: List[Dict[str, Any]] = []
    seen_names: set[str] = set()

    for pb in FLAGSHIP_COMPANY_PLAYBOOKS:
        seen_names.add(pb.company_name.lower())
        if tier_norm and pb.tier != tier_norm:
            continue
        if q_norm and q_norm not in pb.company_name.lower() and q_norm not in pb.sector.lower() and q_norm not in pb.tier.lower():
            continue
        results.append({**pb.to_dict(), "source": "BBA_FLAGSHIP_PLAYBOOK"})

    # Map sector prefixes from Top-1000 cleanly to BBA tier templates without duplicating lists
    sector_tier_map = {
        "FINTECH": "HIGH_GROWTH_STARTUP",
        "BANKING": "WALL_STREET_BANK",
        "AI_COMPUTE": "BIG_TECH_F500",
        "CLOUD": "BIG_TECH_F500",
        "SEMICONDUCTOR": "BIG_TECH_F500",
        "ECOMMERCE": "FMCG_RETAIL_F500",
        "CONSUMER": "FMCG_RETAIL_F500",
        "LOGISTICS": "FMCG_RETAIL_F500",
        "CONSULTING": "BIG4_CONSULTING",
        "ENTERPRISE": "BIG_TECH_F500",
    }

    for comp in TOP_1000_COMPANIES:
        cname = comp.company_name
        if cname.lower() in seen_names:
            continue
        seen_names.add(cname.lower())

        mapped_tier = "BIG_TECH_F500"
        for prefix, t_name in sector_tier_map.items():
            if prefix in comp.sector.upper():
                mapped_tier = t_name
                break
        if comp.region.upper() == "INDIA" and "Present-Future" in comp.era_origin and mapped_tier == "BIG_TECH_F500":
            mapped_tier = "HIGH_GROWTH_STARTUP"

        if tier_norm and mapped_tier != tier_norm:
            continue
        if q_norm and q_norm not in cname.lower() and q_norm not in comp.sector.lower():
            continue

        tmpl = _TIER_TEMPLATES[mapped_tier]
        results.append(
            {
                "rank": len(results) + 1,
                "company_name": cname,
                "tier": mapped_tier,
                "sector": comp.sector,
                "region": comp.region,
                "bba_roles": list(tmpl["bba_roles"]),
                "hiring_funnel_rounds": list(tmpl["rounds"]),
                "core_evaluation_criteria": list(tmpl["criteria"]),
                "recommended_projects": list(tmpl["projects"]),
                "winning_angle": f"Bridge {comp.has_built_past} -> {comp.is_building_present} -> {comp.will_build_future} using {tmpl['projects'][0]}.",
                "smart_interviewer_questions": list(tmpl["questions"]),
                "monetization_model": comp.monetization_mechanism,
                "moat": comp.moat_type,
                "source": "TOP_1000_GLOBAL_HORIZON",
            }
        )
        if len(results) >= limit:
            break

    return results[:limit]


def get_company_battle_brief(company_name: str, role_title: Optional[str] = None) -> Dict[str, Any]:
    """Generate a tailored pre-interview battle brief for any MNC or Startup."""
    norm = company_name.strip().lower()
    matches = list_target_companies(query=norm, limit=20)
    chosen = None
    for m in matches:
        if m["company_name"].lower() == norm or norm in m["company_name"].lower():
            chosen = m
            break

    if chosen is None:
        tmpl = _TIER_TEMPLATES["HIGH_GROWTH_STARTUP"]
        chosen = {
            "rank": 0,
            "company_name": company_name.strip(),
            "tier": "CUSTOM_TARGET",
            "sector": "General Business / Technology",
            "region": "Global",
            "bba_roles": list(tmpl["bba_roles"]),
            "hiring_funnel_rounds": list(tmpl["rounds"]),
            "core_evaluation_criteria": list(tmpl["criteria"]),
            "recommended_projects": list(tmpl["projects"]),
            "winning_angle": f"Lead with Proof-of-Work deliverables ({', '.join(tmpl['projects'])}) and tie every metric to P&L impact.",
            "smart_interviewer_questions": list(tmpl["questions"]),
            "source": "CUSTOM_BATTLE_BRIEF",
        }

    prj_map = {p.code: p for p in BBA_12_PROJECTS}
    linked_projects = [
        {
            "code": code,
            "title": prj_map[code].title,
            "elevator_pitch_30s": prj_map[code].elevator_pitch_30s,
            "deliverables": list(prj_map[code].deliverable_files),
        }
        for code in chosen["recommended_projects"]
        if code in prj_map
    ]

    return {
        **chosen,
        "target_role": role_title or chosen["bba_roles"][0],
        "linked_projects_detail": linked_projects,
        "opening_90s_pitch_script": (
            f"I am a BBA graduate who builds verifiable business analytics and strategy assets rather than stopping at classroom theory. "
            f"For {chosen['company_name']}'s {role_title or chosen['bba_roles'][0]} track, my strongest proof-of-work is {linked_projects[0]['title']} "
            f"({linked_projects[0]['elevator_pitch_30s']})"
            if linked_projects
            else chosen["winning_angle"]
        ),
    }


from omniverse.bba_portfolio.warfare_bank import (  # noqa: E402
    APTITUDE_FORMULAS_25,
    BEHAVIORAL_STAR_BANK_30,
    CASE_AND_GUESSTIMATE_BANK,
    GD_TOPIC_BRIEFS,
    MASTER_AI_PROMPTS_25,
    OUTREACH_TEMPLATES_10,
    TECHNICAL_QA_BANK,
)

__all__ = [
    "APTITUDE_FORMULAS_25",
    "BBA_12_PROJECTS",
    "BBAProjectSpec",
    "BEHAVIORAL_STAR_BANK_30",
    "CASE_AND_GUESSTIMATE_BANK",
    "CompanyCrackingPlaybook",
    "FLAGSHIP_COMPANY_PLAYBOOKS",
    "GD_TOPIC_BRIEFS",
    "MASTER_AI_PROMPTS_25",
    "OUTREACH_TEMPLATES_10",
    "PAST_PRESENT_FUTURE_MATRIX",
    "PastPresentFutureDomain",
    "TECHNICAL_QA_BANK",
    "get_company_battle_brief",
    "list_target_companies",
]
