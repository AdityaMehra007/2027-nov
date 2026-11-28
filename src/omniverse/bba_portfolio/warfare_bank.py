"""Complete 6-Round BBA Interview Warfare Bank: Aptitude, 50 GDs, 20 Cases, 120 Technical Q&As, 30 STARs & 25 Prompts."""

from __future__ import annotations

from typing import Dict, List, Tuple

# 1. 25 Essential Aptitude & Business Math Formulas / Mental Shortcuts
APTITUDE_FORMULAS_25: Tuple[Tuple[str, str, str], ...] = (
    ("CAGR", "(Ending / Beginning)^(1/n) - 1", "100 -> 144 over 2 yrs = sqrt(1.44) - 1 = 20% CAGR"),
    ("Rule of 72", "Doubling Years ≈ 72 / Annual Growth %", "At 12% CAGR, revenue doubles in 72 / 12 = 6 years"),
    ("Gross Margin vs Markup", "Margin = (Price - Cost) / Price; Markup = (Price - Cost) / Cost", "25% markup (Cost 100 -> Price 125) = 20% gross margin"),
    ("Break-Even Units", "Fixed Costs / (Unit Price - Unit Variable Cost)", "INR 10L fixed / (INR 500 - INR 300) = 5,000 units"),
    ("Degree of Operating Leverage", "Contribution Margin / EBIT = %Change EBIT / %Change Sales", "DOL 3.0 means +10% revenue boosts EBIT +30%"),
    ("WACC", "(E/V)*Ke + (D/V)*Kd*(1 - Tax)", "Debt tax shield lowers effective Kd; watch debt-to-value weights"),
    ("CAPM Cost of Equity", "Ke = Rf + Beta * (Rm - Rf)", "7.0% Rf + 1.1 * 6.0% ERP = 13.6% Cost of Equity"),
    ("Gordon Growth Terminal Value", "TV = FCF_n * (1 + g) / (WACC - g)", "Requires WACC > g strictly; small delta in g moves TV hugely"),
    ("DuPont 3-Factor ROE", "Net Margin x Asset Turnover x Financial Leverage", "Distinguishes profitability vs asset efficiency vs debt risk"),
    ("Cash Conversion Cycle", "CCC = DIO + DSO - DPO", "Lower CCC releases cash; negative CCC means supplier float"),
    ("Economic Order Quantity", "EOQ = sqrt(2 * D * S / H)", "Balances annual ordering cost vs holding cost"),
    ("Safety Stock", "Z * sigma_daily * sqrt(Lead_Time_Days)", "Z=1.65 for 95% service level, Z=2.33 for 99%"),
    ("Reorder Point (ROP)", "(Avg Daily Demand * Lead Time) + Safety Stock", "Triggers purchase order before stock hits zero"),
    ("Customer Lifetime Value", "(ARPU * Gross Margin %) / Monthly Churn", "INR 1,000 * 80% / 4% churn = INR 20,000 LTV"),
    ("CAC Payback Months", "CAC / (ARPU * Gross Margin %)", "Under 12 months signals strong SaaS/D2C capital efficiency"),
    ("ROAS vs Marketing ROI", "ROAS = Ad Revenue / Ad Spend; ROI = (Gross Profit - Spend) / Spend", "4x ROAS at 20% margin loses money after opex!"),
    ("Expected Credit Loss", "EL = PD * LGD * EAD", "5% PD * 60% LGD * INR 1L = INR 3,000 expected loss"),
    ("Net Promoter Score", "NPS = % Promoters (9-10) - % Detractors (0-6)", "Ranges -100 to +100; ignores Passives (7-8)"),
    ("NPV Decision Rule", "sum(CF_t / (1+r)^t) - Initial_CapEx > 0", "Accept projects adding positive intrinsic rupee value above hurdle"),
    ("M/M/1 Queue Wait Time", "Wq = rho / (mu * (1 - rho)) where rho = lambda / mu", "Utilization >90% triggers exponential queue latency"),
    ("Percentage Compounding", "Net % = a + b + (a*b)/100", "+20% price then -20% discount = 20 - 20 - 4 = -4% net"),
    ("Weighted Average", "sum(w_i * x_i) / sum(w_i)", "Use ratio of deviations from assumed mean for 10-sec mental math"),
    ("Time-Speed Average", "Harmonic Mean = 2*v1*v2 / (v1 + v2) for equal distance", "60 km/h out, 40 km/h back = 48 km/h (NOT 50)"),
    ("Bayes Conditional Risk", "P(A|B) = P(B|A)*P(A) / P(B)", "Used in fraud false-positive alerts & credit screening"),
    ("Fraction-to-% Table", "1/6=16.67%, 1/7=14.28%, 1/8=12.5%, 1/9=11.11%, 1/12=8.33%", "Memorize 1/2..1/20 to crush DI tables in 20 seconds"),
)


# 2. 50 Group Discussion (GD) Topic Briefs (4 Categories)
def _build_50_gd_topics() -> Tuple[Dict[str, str], ...]:
    seeds: Tuple[Tuple[str, str, str, str, str], ...] = (
        ("Tech & AI", "AI Replacing Entry-Level Analysts vs Augmenting Them", "Automates repetitive Excel/SQL formatting & slide prep", "Raises bar for judgment, client empathy & prompt validation", "80% of tasks transform; BBA grads using AI + business rigor 3x output", "Synthesize: AI replaces manual copy-paste, not domain-backed problem solvers."),
        ("Tech & AI", "DPDP Act & Data Privacy vs Hyper-Personalization", "Consent compliance builds trust & cuts breach fines", "Restricts third-party retargeting efficiency for D2C brands", "Zero-party loyalty programs grow as cookie tracking fades", "Balanced data governance becomes a competitive moat rather than pure tax."),
        ("Tech & AI", "Deepfake & Brand Safety in Digital Marketing", "Synthetic media slashes video production costs 90%", "Unlabeled clones destroy brand credibility overnight", "Mandate cryptographic provenance & disclosure watermarks", "Adopt AI creative velocity inside strict brand ethics guardrails."),
        ("Tech & AI", "Open-Source AI vs Proprietary Frontier Models in GCCs", "Open-weights run inside zero-egress VPCs for banks", "Closed frontier models lead complex multi-step reasoning", "Hybrid routing cuts token spend 60%+ via task complexity", "Smart enterprises route sensitive workloads locally and complex reasoning selectively."),
        ("Tech & AI", "Autonomous Agents in Customer Support: Efficiency vs Empathy", "Resolves 70% tier-1 queries in <2 seconds 24/7", "Frustrates high-value angry buyers in edge escalations", "Human-in-the-loop escalations preserve NPS & cut cost", "Deploy AI for triage and speed, humans for emotional retention."),
        ("Tech & AI", "India's Sovereign GPU & Semiconductor Push", "Cuts geopolitical compute supply-chain risk", "Multi-billion CapEx requires long gestation vs software", "Focus on design/verification talent + edge chip packaging", "India wins via specialized silicon design & domestic AI compute corridors."),
        ("Tech & AI", "Algorithmic Dynamic Pricing: Fair Profit or Consumer Exploitation?", "Matches surge capacity during peak festive demand", "Triggers viral backlash if perceived as price-gouging", "Cap surge multiples & disclose value clearly", "Transparent dynamic pricing beats opaque algorithmic jumps."),
        ("Tech & AI", "Cybersecurity as a Board-Level Profit Protector", "Prevents multi-million ransom & regulatory SLA penalties", "Often underfunded as an invisible IT cost center", "CERT-In 6-hour mandates force proactive zero-trust budgets", "Cyber resilience directly underpins enterprise customer retention."),
        ("Tech & AI", "Low-Code/No-Code vs Custom Engineering for Startups", "Validates MVP in days for <10% traditional dev cost", "Hits scalability walls & vendor lock-in past Series A", "Use no-code to validate PMF, refactor core bottlenecks later", "Speed to market beats premature architectural perfection."),
        ("Tech & AI", "Cloud Repatriation vs All-In Public Cloud", "Predictable workloads save 40-60% off hyperscaler bills", "Losses elastic auto-scaling during peak sales", "FinOps discipline + reserved capacity balances both", "Workload economics — not dogma — should govern cloud architecture."),
        ("Tech & AI", "Rise of Voice & Vernacular AI in Bharat Commerce", "Unlocks next 400M non-English digital consumers", "Accent/dialect accuracy errors harm transaction trust", "UPI + vernacular voice drives Tier-3 fintech inclusion", "Vernacular interfaces expand India's addressable TAM massively."),
        ("Tech & AI", "Digital Public Infrastructure (ONDC/UPI) vs Walled Gardens", "Democratizes discovery & lowers platform take-rates", "Fragmented customer support & fulfillment accountability", "Standardized SLA protocols elevate network trust", "Open protocols thrive when paired with strict dispute resolution."),
        ("Business & Markets", "Quick Commerce (10-Min Delivery): Sustainable Unit Economics or Cash Burn?", "High order density + dark-store ads boost gross margins", "Rider costs & low AOV baskets hurt small-ticket orders", "Higher AOV bundles & private labels turn dark stores profitable", "Quick commerce succeeds where density, AOV & ad monetization converge."),
        ("Business & Markets", "Startup Valuations: Profitability Over Growth-at-All-Costs", "Forces durable gross margins and healthy LTV:CAC", "Over-caution slows bold category creation", "Public markets reward Rule-of-40 balanced compounders", "Capital discipline weeds out vanity GMV and strengthens real moats."),
        ("Business & Markets", "D2C Brands Moving Offline: Necessity or Margin Trap?", "80%+ of Indian retail still occurs offline; builds trust", "Distributor margins & working capital lockup strain cash", "Omnichannel selectively in top metros after online PMF", "Online builds brand data; selective offline unlocks mass scale."),
        ("Business & Markets", "IPO Boom in India: Retail Wealth Creation vs Overpricing Risk", "Deepens domestic equity markets & startup liquidity", "Loss-making high-multiple listings burn retail investors", "Profitability + clear governance sustain post-listing gains", "Strong unit economics and transparent governance anchor lasting IPOs."),
        ("Business & Markets", "ESG Investing: Value Driver or Greenwashing?", "Reduces regulatory fines, energy cost & talent churn", "Inconsistent ratings enable cosmetic reporting", "Audited Scope 1-3 metrics link directly to WACC spreads", "Verified operational sustainability lowers long-term risk."),
        ("Business & Markets", "Indian Manufacturing vs China+1 Supply Chains", "PLI incentives & young workforce attract electronics assembly", "Logistics bottlenecks & component import dependence persist", "Port/freight automation & scale clusters close the cost gap", "India captures China+1 by pairing incentives with logistics efficiency."),
        ("Business & Markets", "GCCs Evolving from Back-Office Cost Centers to Global R&D Hubs", "Bengaluru/Hyderabad GCCs now own core AI & FinTech IP", "Wage inflation narrows pure labor-arbitrage spread", "Outcome ownership & product leadership sustain premium value", "India GCCs succeed through innovation velocity, not cheap seats."),
        ("Business & Markets", "Consolidation & M&A in Indian Telecom, Cement & Quick Commerce", "Scale lowers unit cost & funds 5G/logistics CapEx", "Duopolies risk higher consumer pricing power", "Strong antitrust & service competition protect buyers", "Capital-intensive sectors naturally consolidate around scale efficiency."),
        ("Business & Markets", "Creator Economy vs Traditional Celebrity Endorsements", "Micro-creators deliver 3x higher niche engagement & trust", "Fragmented attribution & brand-consistency risk", "Performance-linked affiliate tracking proves real ROAS", "Authentic niche creators beat generic reach when tracked rigorously."),
        ("Business & Markets", "B2B SaaS From India for the World: Still Competitive?", "Design + engineering cost arbitrage yields 80%+ margins", "AI lowers US/EU competitor build costs too", "Deep vertical workflows & FDE deployment lock in moats", "Vertical integration & customer workflow ownership trump raw price."),
        ("Business & Markets", "BNPL & Micro-Credit Growth: Financial Inclusion vs Debt Trap", "Expands consumption & merchant conversion rates", "Stacking micro-loans spikes defaults among thin-file youth", "RBI digital lending rules & DTI checks stabilize credit", "Responsible underwriting turns credit into productive inclusion."),
        ("Business & Markets", "Private Labels in E-Commerce: Innovation vs Platform Conflict", "Captures 2x margin & fills underserved price gaps", "Marketplace bias allegations alienate third-party sellers", "Transparent search rules & distinct brand quality win trust", "Private labels work best where genuine consumer value gaps exist."),
        ("Business & Markets", "Subscription Fatigue vs Ownership Economy", "Predictable recurring cash boosts enterprise valuation", "Consumers resent paying forever for basic features", "Hybrid usage + clear continuous value prevents churn", "Subscriptions endure only when ongoing value outpaces monthly fee."),
        ("Economy & Policy", "India's Path to a $5T+ Economy: Services vs Manufacturing Engine", "Services/GCC exports deliver high margins & FX reserves", "Manufacturing creates mass semi-skilled formal jobs", "Both engines must fire simultaneously for balanced growth", "Manufacturing absorbs labor while high-tech services compound GDP."),
        ("Economy & Policy", "UPI Going Global: Soft Power & Cross-Border FX Arbitrage", "Slashes remittance fees & showcases sovereign tech stack", "Local central bank clearing laws require bilateral deals", "Singapore/UAE/France corridors validate scalable exports", "Interoperable bilateral rails turn domestic success into global leverage."),
        ("Economy & Policy", "Gig Economy Regulation: Worker Welfare vs Platform Flexibility", "Social security & insurance stabilize 15M+ gig livelihoods", "Heavy fixed compliance costs shrink part-time onboarding", "Portable micro-benefit pools funded per-order balance both", "Portable per-transaction welfare protects workers without killing flexibility."),
        ("Economy & Policy", "CBDC (Digital Rupee) vs Existing UPI Dominance", "Enables programmable offline & wholesale interbank clearing", "Retail users already love zero-fee instant UPI", "Wholesale settlement & cross-border finality drive true utility", "Wholesale & programmable B2B clearing — not retail replacement — wins."),
        ("Economy & Policy", "EV Transition in India: 2-Wheelers First vs 4-Wheeler Charging Grid", "2W/3W total cost of ownership already beats petrol", "High upfront battery cost & charging anxiety slow 4W", "Battery localization & highway fast-charging accelerate parity", "2-wheeler commercial fleets lead mass EV economics cleanly."),
        ("Economy & Policy", "Credit Growth Outpacing Bank Deposits in India", "Reflects booming retail & infrastructure capex demand", "Forces higher deposit rates compressing NIM spreads", "Digital wealth competition shifts savings to mutual funds", "Banks innovate cash-management & CASA hooks to fund credit."),
        ("Economy & Policy", "GST Rationalization & Formalization of MSMEs", "Unified market cuts interstate freight checkpoints", "Multi-slab compliance friction burdens tiny vendors", "Automated invoice reconciliation frees MSME bandwidth", "Simpler GST slabs plus automated compliance unlock MSME scale."),
        ("Economy & Policy", "Urban Infrastructure & Tier-2 City Tech Hubs", "Lower real-estate & living costs widen talent pools", "Airport connectivity & senior leadership density lag metros", "Hybrid hubs in Pune/Jaipur/Kochi/Ahmedabad bridge cost & quality", "Tier-2 hubs relieve metro congestion while expanding formal jobs."),
        ("Economy & Policy", "Agri-Tech Supply Chains: Reducing Post-Harvest Waste", "Cold-chain IoT & direct FPO sourcing boost farmer income", "Fragmented landholdings slow capital recovery", "Cooperative aggregation + demand forecasting lift margins", "Data-driven logistics directly improves food security & inflation."),
        ("Economy & Policy", "Renewable Grid Storage & Green Hydrogen Economics", "Solar/wind LCOE already undercuts coal generation", "Grid curtailment without battery storage limits reliability", "Grid-scale BESS & green ammonia exports unlock scale", "Storage economics determines the speed of industrial decarbonization."),
        ("Economy & Policy", "Freebies vs Targeted Productive CapEx in Public Budgets", "Direct nutrition/education transfers build human capital", "Unfunded consumption subsidies crowd out highways/power", "Transparent DBT targeting high-multiplier assets wins long run", "Productive physical and human capital capex drives durable prosperity."),
        ("Economy & Policy", "Cross-Border Data Localization Mandates", "Ensures sovereign audit access & citizen privacy", "Increases multi-region cloud compliance costs for startups", "Zero-egress regional architectures satisfy laws cleanly", "Clear tiered classification balances sovereignty with innovation."),
        ("Economy & Policy", "Sovereign Wealth & Pension Capital in Domestic Infrastructure", "Matches 20-year asset cash flows to long-term liabilities", "Requires transparent regulatory tariff protection", "InvITs/REITs attract global patient capital cleanly", "Predictable policy unlocks trillions in domestic infrastructure capital."),
        ("Society & Leadership", "Work-Life Balance vs High-Intensity Startup Hustle", "Sustainable pacing prevents burnout & costly attrition", "0-to-1 launches demand intense focus sprints", "Measure outcomes & ownership rather than performative hours", "Outcome accountability replaces rigid hour-counting in top teams."),
        ("Society & Leadership", "Return-to-Office (RTO) vs Hybrid Flexibility", "In-person mentorship accelerates fresher learning curves", "Rigid 5-day mandates spike commute waste & attrition", "Structured 3-day anchor hybrid delivers collaboration + focus", "Purposeful in-office collaboration beats arbitrary attendance checks."),
        ("Society & Leadership", "Gen-Z in Corporate India: Job Hopping or Value Alignment?", "Seeks rapid learning, transparency & impact over hierarchy", "Frequent switches hurt deep domain compounding", "Clear 18-month growth tracks keep top young talent engaged", "Companies that offer real ownership retain ambitious Gen-Z talent."),
        ("Society & Leadership", "Degrees vs Skills-Based Proof-of-Work Hiring", "Portfolios prove execution immediately across colleges", "Degree filters still screen massive applicant volume lazily", "Verifiable projects + aptitude tests level the playing field", "Proof-of-work portfolios bridge academic gaps across every industry."),
        ("Society & Leadership", "DEI in Corporate Leadership: Mandate vs Merit Ecosystem", "Diverse cognitive perspectives catch blind spots in strategy", "Tokenism without sponsorship fails retention", "Equitable hiring rubrics & mentorship raise overall talent bar", "Inclusive meritocracy widens the high-performance leadership pipeline."),
        ("Society & Leadership", "MBA Still Worth the ROI vs Direct Operational Execution?", "Elite networks & brand access accelerate career pivots", "2 years lost salary + 30L tuition strain payback math", "Strong 2-3 years operational wins before MBA maximizes ROI", "Build real business track record first; use MBA as an intentional multiplier."),
        ("Society & Leadership", "Founder Worship vs Sustainable Institutional Governance", "Bold vision breaks category inertia fast", "Unchecked founder power creates governance blowups", "Independent boards & financial controls protect enterprise value", "Visionary leadership paired with strong governance endures decades."),
        ("Society & Leadership", "Financial Literacy as Mandatory Undergraduate Curriculum", "Prevents consumer debt traps & builds capital literacy", "Academic theory ignores taxes, SIPs & unit economics", "Practical simulations turn graduates into sharper operators", "Financial literacy empowers both personal wealth and sharper business decisions."),
        ("Society & Leadership", "Mental Health & Burnout Prevention in High-Pressure Roles", "Healthy teams sustain peak judgment under pressure", "Stigma hides chronic overload until resignation", "Workload visibility & psychological safety cut regrettable churn", "Sustainable high performance treats mental resilience as operational infrastructure."),
        ("Society & Leadership", "Ethics vs Aggressive Revenue Targets in Sales Cultures", "Long-term client trust drives higher LTV & referrals", "Short-term quota pressure breeds mis-selling scandals", "Clawback-adjusted quality metrics align incentives cleanly", "Sustainable revenue aligns customer outcomes directly with incentives."),
        ("Society & Leadership", "Moonlighting & Side Projects: Threat or Talent Signal?", "Side projects sharpen builder speed & commercial instincts", "IP conflicts & fatigue harm primary employer deliverables", "Clear IP boundaries & open innovation policies harness builders", "Transparent conflict-of-interest policies protect trust without stifling curiosity."),
        ("Society & Leadership", "Continuous Reskilling: The Half-Life of Business Skills", "AI/analytics tools refresh every 18 months", "Static post-college knowledge obsoletes rapidly", "Deliberate weekly learning compounds career equity", "Continuous builders compound across every technological era."),
    )
    return tuple(
        {
            "id": f"GD-{i:02d}",
            "category": cat,
            "topic": topic,
            "for_point": f_pt,
            "against_point": a_pt,
            "data_anchor": d_pt,
            "conclusion_4c": c_pt,
        }
        for i, (cat, topic, f_pt, a_pt, d_pt, c_pt) in enumerate(seeds, start=1)
    )


GD_TOPIC_BRIEFS: Tuple[Dict[str, str], ...] = _build_50_gd_topics()


# 3. 20 Worked Consulting Cases & Guesstimates
CASE_AND_GUESSTIMATE_BANK: Tuple[Dict[str, str], ...] = (
    {"id": "CASE-01", "type": "Profitability", "prompt": "A mid-sized FMCG firm's EBITDA fell 300 bps despite flat revenue. Diagnose.", "mece_structure": "Revenue (Volume x Price x Mix) flat -> Isolate Cost Side: Raw Materials (+inflation), Packaging, Logistics/Freight, SG&A, Working Capital carrying cost.", "answer_summary": "Isolate COGS raw material inflation (+18%) and freight surge; offset via SKU price-pack architecture + vendor diversification (PRJ-01)."},
    {"id": "CASE-02", "type": "Market Entry", "prompt": "Should an Indian FinTech launch B2B merchant payments in Indonesia?", "mece_structure": "1. Bottom-Up TAM/SAM/SOM -> 2. PESTLE/BI Licensing -> 3. Competitive Landscape -> 4. Build vs JV vs Buy -> 5. 36M IRR.", "answer_summary": "Enter via Joint Venture with licensed local telco to bypass 24-month licensing lag; pilot 2 cities first (PRJ-09)."},
    {"id": "CASE-03", "type": "Operations", "prompt": "Festive e-commerce OTIF dropped from 94% to 81%. Fix in 30 days.", "mece_structure": "Order-to-Deliver Stages: Pick -> Pack -> Sort -> Linehaul -> Last-Mile. Measure queue utilization rho & shift handoffs.", "answer_summary": "Pareto proves Pick stage bottleneck during shift change; implement staggered shifts + ABC zone slotting (PRJ-07)."},
    {"id": "CASE-04", "type": "Pricing", "prompt": "How should a new B2B invoice-reconciliation SaaS price its product?", "mece_structure": "Three lenses: Cost-Plus (floor), Competitor Benchmark (ceiling), Value-Based (% of client hours/error cost saved).", "answer_summary": "Anchor on INR 15L annual client savings -> price INR 4,999/mo starter & INR 19,999/mo enterprise (PRJ-12)."},
    {"id": "CASE-05", "type": "Growth", "prompt": "A D2C skincare brand has stagnant ROAS at 2.4x. How do you reach 3.5x?", "mece_structure": "1. Acquisition Attribution Efficiency -> 2. Funnel Conversion (Landing/Checkout) -> 3. Repeat Retention / AOV Bundles.", "answer_summary": "Shift from Last-Click to Time-Decay attribution, cut saturated social spend 25%, launch RFM At-Risk win-back bundles (PRJ-04, PRJ-05)."},
    {"id": "CASE-06", "type": "Credit Risk", "prompt": "NBFC personal loan NPA doubled to 3.8%. Stem losses without killing growth.", "mece_structure": "Segment book by DTI, Tenure, Bureau Band, Ticket Size -> compute PD x LGD x EAD -> simulate cutoff trade-offs.", "answer_summary": "Tighten DTI > 0.42 & Tenure < 2yr underwriting; slashes NPA substantially while keeping >85% approvals (PRJ-03)."},
    {"id": "CASE-07", "type": "M&A", "prompt": "Should a legacy IT services firm acquire a boutique AI analytics firm?", "mece_structure": "1. Standalone DCF Value -> 2. Revenue Synergies (cross-sell to F500 accounts) -> 3. Cost Synergies -> 4. Cultural/Talent Retention.", "answer_summary": "Acquire only with earn-out milestones tied to 24-month senior engineer retention and F500 cross-sell deals."},
    {"id": "CASE-08", "type": "Inventory", "prompt": "Retail distributor has ₹2Cr stockouts AND ₹5Cr dead stock. Solve.", "mece_structure": "9-Box ABC-XYZ Matrix -> EOQ & Service-Level Safety Stock for AX/AY -> Discount/Bundle Liquidation for CZ.", "answer_summary": "Automate AX replenishment using Z*sigma*sqrt(LT) buffers; liquidate CZ SKUs to release working capital (PRJ-08)."},
    {"id": "CASE-09", "type": "HR / Org", "prompt": "IT firm losing 24% of 2-4 yr tenure analysts annually. Design turnaround.", "mece_structure": "Attrition by Tenure/Dept/Compa-Ratio/Overtime/Manager -> Cost of Replacement vs Targeted Retention ROI.", "answer_summary": "Fix overtime hotspots, recalibrate sub-0.85 Compa-Ratios, and institute quarterly Stay Interviews (PRJ-11)."},
    {"id": "CASE-10", "type": "Digital Transf.", "prompt": "Manufacturing CEO wants ERP for ₹1.5 Cr CapEx. Should we approve?", "mece_structure": "As-Is vs To-Be cycle time -> Vendor TCO (5Y) -> Quantified Labor + Error + Inventory Savings -> NPV & Payback.", "answer_summary": "Approve SaaS ERP with <2-year payback and 70% faster month-end close gated by Change Management milestones (PRJ-10)."},
    {"id": "CASE-11", "type": "Guesstimate", "prompt": "Estimate daily coffee cups sold at Bengaluru Airport (BLR).", "mece_structure": "Daily passengers (~100k) x % using cafes (25%) x cups per visitor (0.9) + staff (~15k x 1.2).", "answer_summary": "100,000 * 0.25 * 0.9 = 22,500 + 18,000 staff ≈ 40,000 cups/day; revenue ≈ ₹1.0 Cr/day."},
    {"id": "CASE-12", "type": "Guesstimate", "prompt": "Estimate annual market size of quick-commerce in India's Top 8 cities.", "mece_structure": "Top-8 metro households (~35M) x % smartphone affluent (~40% = 14M) x active monthly adoption (55% = 7.7M) x 4 orders/mo x ₹550 AOV x 12.", "answer_summary": "7.7M * 48 orders * ₹550 ≈ ₹20,300 Cr (~$2.4B+) annual GMV, growing rapidly via dark-store density."},
    {"id": "CASE-13", "type": "Guesstimate", "prompt": "Estimate daily UPI transactions across Bengaluru.", "mece_structure": "Metro pop (~14M) x Smartphone UPI active (~65% = 9.1M) x avg daily txns per active user (2.2) + B2B merchant/auto settlements.", "answer_summary": "9.1M * 2.2 ≈ 20M P2M/P2P consumer txns + merchant flows ≈ 20-25 million daily UPI transactions."},
    {"id": "CASE-14", "type": "Guesstimate", "prompt": "Estimate annual corporate laptop demand across Indian GCCs.", "mece_structure": "Indian GCC headcount (~1.9M) / 3.5-year refresh cycle + ~150k net annual new seats.", "answer_summary": "1.9M / 3.5 (~543k replacement) + 150k new ≈ ~690k-700k laptops/year (~₹5,500 Cr TAM)."},
    {"id": "CASE-15", "type": "Guesstimate", "prompt": "Estimate number of ATMs needed in a Tier-1 Indian city of 10M people.", "mece_structure": "Adult cash-using base (7M) x 2 ATM visits/month = 14M monthly txns / 30 = 467k daily txns. Each ATM handles ~180 txns/day comfortably.", "answer_summary": "467,000 / 180 ≈ ~2,600 ATMs (adjusted upward 20% for spatial clustering ≈ 3,000-3,200 ATMs)."},
    {"id": "CASE-16", "type": "Guesstimate", "prompt": "Estimate annual revenue of a single urban metro Starbucks/specialty cafe.", "mece_structure": "Weekday (22 days) vs Weekend (8 days): Capacity 40 seats, utilization across morning/afternoon/evening peaks + takeaway.", "answer_summary": "Avg ~240 tickets/day x ₹420 avg ticket x 30 days ≈ ₹30L/month = ~₹3.6 Cr annual store revenue."},
    {"id": "CASE-17", "type": "Guesstimate", "prompt": "Estimate annual wearable smartwatch unit sales in India.", "mece_structure": "Urban + Tier-2 youth/working pop (~350M) x smartphone penetration (75% = 260M) x target affordability (35% = 91M) / 2.2-year upgrade cycle.", "answer_summary": "91M / 2.2 ≈ ~41M units/year across budget (Boat/Noise) & premium tiers."},
    {"id": "CASE-18", "type": "Guesstimate", "prompt": "Estimate daily Swiggy/Zomato food delivery orders in Mumbai.", "mece_structure": "Mumbai MMR pop (~22M) -> households (~5M) -> ordering-capable digital households (35% = 1.75M) x 0.35 orders/day avg across cohorts.", "answer_summary": "1.75M * 0.32-0.35 ≈ ~550k-610k food orders per day across MMR."},
    {"id": "CASE-19", "type": "Guesstimate", "prompt": "Estimate annual B2B SaaS TAM for Indian freight invoice auditing.", "mece_structure": "Formal mid/large logistics & manufacturing shippers (~45,000 firms) x target serviceable fit (60% = 27k) x ₹1.2L annual SaaS ACV.", "answer_summary": "27,000 * ₹1.2L ≈ ₹324 Cr initial domestic SAM before international freight forwarders."},
    {"id": "CASE-20", "type": "Guesstimate", "prompt": "Estimate electricity consumed by EV 2-wheelers in India by 2028.", "mece_structure": "Active EV 2W fleet (~10M by 2028) x 35 km/day x 30 Wh/km = ~1.05 kWh/day/scooter x 365 days.", "answer_summary": "10M * 1.05 * 365 ≈ 3.83 Billion kWh (~3.8 TWh) annually — showing exact clean unit conversion."},
)


# 4. 120 Technical Domain Q&As (8 Domains x 15 Q&As = 120!)
def _build_120_technical_qas() -> Tuple[Dict[str, str], ...]:
    raw: Dict[str, Tuple[Tuple[str, str], ...]] = {
        "Finance": (
            ("Walk me through the 3 financial statements.", "IS shows period profitability (Revenue - Expenses = PAT); BS shows point-in-time Assets = Liabilities + Equity; CFS reconciles accrual PAT to actual Cash flow via CFO, CFI, CFF."),
            ("What is Free Cash Flow to Firm (FCFF) formula?", "FCFF = EBIT*(1 - Tax) + D&A - CapEx - Change in Net Working Capital."),
            ("Why subtract Cash when computing Enterprise Value?", "EV = Equity Value + Total Debt + Preferred + Minority Interest - Cash. An acquirer effectively receives target cash to offset debt."),
            ("Why is Debt usually cheaper than Equity?", "Debt has senior repayment priority (lower investor risk) and interest expense is tax-deductible, creating a tax shield."),
            ("Define WACC and when it increases.", "Weighted Average Cost of Capital blends after-tax Kd and Ke by market weights; it rises when risk-free yields, beta, or default spreads rise."),
            ("Difference between IRR and NPV?", "NPV measures absolute rupee value created above discount rate; IRR finds the discount rate making NPV=0 (can mislead on non-conventional cash flows or scale)."),
            ("What does a Negative Working Capital mean?", "Customers pay upfront (e.g., Amazon/SaaS/DMart) before suppliers are paid — turning growth into self-funding cash float."),
            ("Compare EV/EBITDA vs P/E ratio.", "EV/EBITDA is capital-structure and depreciation neutral (ideal for M&A/capital-heavy peers); P/E depends on leverage and accounting taxes."),
            ("What is Beta in CAPM?", "Systematic volatility sensitivity of a stock relative to the market portfolio (Beta > 1 amplifies market swings)."),
            ("How does a $100 inventory write-down affect all 3 statements (25% tax)?", "IS: COGS +100, PAT -75. CFS: PAT -75 + non-cash write-down +100 -> Cash +25. BS: Cash +25, Inv -100 -> Assets -75; Equity -75. Balanced."),
            ("When is Goodwill created and does it amortize?", "Created when Purchase Price exceeds Fair Value of Net Identifiable Assets in M&A; under Ind-AS/IFRS/GAAP it isn't amortized, it's tested annually for impairment."),
            ("Define Interest Coverage Ratio.", "EBIT / Interest Expense — measures debt-servicing safety cushion; below 2.0x signals distress risk."),
            ("Explain Operating Lease capitalization under Ind-AS 116 / IFRS 16.", "Long-term leases appear as Right-of-Use Asset and Lease Liability on Balance Sheet, shifting rent expense into D&A + Interest (boosting EBITDA)."),
            ("What is ROIC vs ROE?", "ROIC = NOPAT / Invested Capital (debt+equity), measuring core operational capital efficiency independent of leverage; ROE can be inflated by debt."),
            ("Explain Terminal Value sensitivity trap.", "Because TV often forms 65-75% of DCF value, altering WACC or terminal growth by 50 bps swings valuation wildly — always pair with sensitivity tables."),
        ),
        "Accounting": (
            ("Difference between Accrual and Cash accounting?", "Accrual recognizes revenue when earned and expenses when incurred (matching principle); Cash records strictly when money moves."),
            ("Why can a profitable company go bankrupt?", "Rapid growth locking cash in slow Receivables and bloated Inventory causes liquidity insolvency despite positive accrual Net Profit."),
            ("FIFO vs Weighted Average inventory valuation during inflation?", "FIFO assigns older cheaper costs to COGS, inflating reported gross profit and ending inventory value; WAC smooths cost spikes."),
            ("Deferred Revenue — Asset or Liability?", "Current/Non-Current Liability because cash was collected upfront before delivering the goods or SaaS months."),
            ("Prepaid Expense — Asset or Expense?", "Current Asset until the covered service period elapses, when it amortizes onto the Income Statement."),
            ("Capital Expenditure (CapEx) vs Operating Expense (OpEx)?", "CapEx acquires multi-year productive assets capitalized on BS and depreciated; OpEx covers current-period running expenses hit directly on IS."),
            ("Allowance for Doubtful Accounts: why create it?", "Matches expected credit losses to the revenue period under conservatism rather than waiting months for write-offs."),
            ("Explain Earnings Quality.", "High earnings quality means Net Income is backed cleanly by recurring Operating Cash Flow (CFO/PAT >= 1.0x), not one-off gains."),
            ("What goes into Financing Cash Flow (CFF)?", "Debt issuance/repayment, equity issuance, share buybacks, and dividends paid."),
            ("Difference between EBITDA and Operating Cash Flow?", "EBITDA ignores taxes, interest, AND Working Capital cash swings; OCF captures real cash taxes paid and NWC inflows/outflows."),
            ("What is Contingent Liability?", "Potential obligation depending on a future event (e.g., pending lawsuit); disclosed in notes unless probable and estimable."),
            ("How do Share Buybacks impact EPS and ROE?", "Cash decreases (Assets down) and Treasury Stock reduces Equity, boosting both EPS (fewer shares) and ROE mathematically."),
            ("Define Accounts Payable Days (DPO).", "(Ending/Avg AP / COGS) * 365 — measures how long the firm takes to pay suppliers."),
            ("What is Straight-Line vs Written-Down Value (WDV) depreciation?", "Straight-line expenses equal annual amounts; WDV accelerates depreciation early, lowering near-term taxable income."),
            ("Explain Trial Balance vs Balance Sheet.", "Trial Balance lists all debit/credit ledger balances to test mathematical equality; Balance Sheet classifies Assets, Liabilities, and Equity for reporting."),
        ),
        "Marketing": (
            ("Define STP (Segmentation, Targeting, Positioning).", "Group distinct buyers (Segmentation), select attractive reachable niches (Targeting), craft differentiated value proposition in their minds (Positioning)."),
            ("Difference between Brand Marketing and Performance Marketing?", "Performance drives measurable near-term conversions (ROAS/CPA); Brand builds long-term mental availability and lowers future CAC."),
            ("Explain AARRR Pirate Metrics Funnel.", "Acquisition -> Activation -> Retention -> Referral -> Revenue — diagnostic funnel used across SaaS & apps."),
            ("Why is Retention the strongest growth multiplier?", "Compounding returning users slashes blended CAC, lifts LTV, and powers organic referrals without rising ad spend."),
            ("Explain Price Elasticity of Demand.", "% Change in Quantity / % Change in Price. Luxury/habit brands exhibit inelastic demand (<1), enabling pricing power."),
            ("Distinguish CPM, CPC, CPA, and CAC.", "CPM: cost per 1,000 impressions; CPC: per click; CPA: per ad conversion action; CAC: fully loaded sales+marketing cost per new paying customer."),
            ("What is Product-Led Growth (PLG)?", "The product itself (freemium, self-serve onboarding, viral sharing) drives acquisition and expansion (e.g., Postman, Canva, Zoom)."),
            ("How do you calculate Market Share (Volume vs Value)?", "Volume share = Brand Units / Total Market Units; Value share = Brand Revenue / Total Market Revenue. Premium brands show higher Value share."),
            ("Explain Cannibalization in product launches.", "New SKU sales stolen from the company's own higher-margin existing product rather than competitors."),
            ("What is A/B Testing statistical significance?", "Confirming observed conversion difference isn't random noise (typically p < 0.05 with sufficient sample size before rolling out)."),
            ("Difference between B2B and B2C buying cycles?", "B2B involves multi-stakeholder committees, 3-9 month ROI scrutiny, and contracts; B2C is faster, emotional/habit-driven, and high volume."),
            ("What is Share of Voice (SoV) vs Share of Market (SoM)?", "When Excess Share of Voice (SoV - SoM > 0) stays positive consistently, brands tend to gain market share over time."),
            ("Explain Omnichannel vs Multichannel retail.", "Multichannel operates separate silos (app, website, store); Omnichannel unifies inventory, loyalty, and returns seamlessly across touchpoints."),
            ("What is Bounce Rate vs Exit Rate?", "Bounce rate = % single-page sessions leaving immediately; Exit rate = % of page views where that page was the last step in a multi-page session."),
            ("How would you handle declining email open rates?", "Clean unengaged cohorts, personalize subject/trigger context (RFM At-Risk), test send-times, and verify DMARC/DKIM deliverability."),
        ),
        "Operations": (
            ("Define Takt Time, Cycle Time, and Lead Time.", "Takt = available time / customer demand rate; Cycle = time to complete one unit at a station; Lead = total time from order placed to customer receipt."),
            ("Explain Little's Law.", "WIP (Work-in-Progress) = Throughput Rate x Lead Time. Cutting WIP directly compresses delivery lead time."),
            ("What is Theory of Constraints (Goldratt)?", "Every system's throughput is strictly governed by its single tightest bottleneck; optimizing non-bottlenecks yields zero net gain."),
            ("Compare JIT (Just-in-Time) vs JIC (Just-in-Case) inventory.", "JIT minimizes holding waste via tight supplier sync; JIC builds resilience buffers against geopolitical/climate disruptions."),
            ("What is Six Sigma DPMO?", "Defects Per Million Opportunities; 6-sigma targets <= 3.4 defects per million via DMAIC (Define-Measure-Analyze-Improve-Control)."),
            ("Explain Cross-Docking in logistics.", "Unloading inbound supplier trucks directly onto outbound delivery trucks with minimal/zero warehouse storage time."),
            ("Difference between First-Mile, Mid-Mile (Linehaul), and Last-Mile?", "First-mile: seller/factory pickup; Linehaul: hub-to-hub long transport; Last-mile: local hub to customer doorstep (costliest % per parcel)."),
            ("How do you reduce e-commerce Reverse Logistics / RTO losses?", "Address verification nudges, prepaid incentives for high-RTO pin codes, accurate sizing guides, and instant OTP delivery confirmation."),
            ("What is SKU Rationalization?", "Eliminating unprofitable long-tail CZ SKUs that clog warehouse slotting and working capital without incremental profit."),
            ("Explain Kaizen and Poka-Yoke.", "Kaizen = continuous incremental frontline improvement; Poka-Yoke = mistake-proofing workflows so errors cannot occur physically/digitally."),
            ("Define Capacity Utilization vs Efficiency.", "Utilization = Actual Output / Design Capacity; Efficiency = Actual Output / Effective (scheduled) Capacity."),
            ("What is Vendor Managed Inventory (VMI)?", "Sharing live POS/stock telemetry so the supplier manages replenishment autonomously within agreed min/max SLAs."),
            ("How do you design an SLA Scorecard for 3PL couriers?", "Weight OTIF (40%), Cost per Kg (25%), Damage/Loss Rate (20%), and RTO Recovery Speed (15%)."),
            ("Explain Dark Stores in Quick Commerce.", "Micro-fulfillment centers placed inside dense residential catchments stocked exclusively for 10-minute pick-pack rider dispatch."),
            ("What is Sales & Operations Planning (S&OP)?", "Monthly cross-functional cadence aligning Finance budget, Sales promo spikes, Marketing campaigns, and Supply Chain capacity."),
        ),
        "Strategy": (
            ("Explain Porter's Three Generic Strategies.", "Cost Leadership (DMart/Ryanair), Differentiation (Apple), or Niche Focus — being 'stuck in the middle' kills margins."),
            ("What are the 5 types of durable competitive moats?", "Network Effects, High Switching Costs, Scale Economies, Proprietary IP/Regulatory Licenses, and Brand Pricing Power."),
            ("Compare Ansoff Growth Matrix options.", "Market Penetration (lowest risk), Product Development, Market Development, and Diversification (highest risk)."),
            ("Explain Blue Ocean vs Red Ocean Strategy.", "Red Ocean fights bloody price wars in existing demand; Blue Ocean unlocks uncontested market value while cutting cost (e.g., Cirque du Soleil/UPI)."),
            ("What is Vertical Integration (Forward vs Backward)?", "Backward owns raw material/suppliers (Zara textile sourcing); Forward owns retail/distribution directly (D2C brand flagship stores)."),
            ("Difference between TAM, SAM, and SOM?", "TAM = total theoretical market demand; SAM = segment your model & geography serve; SOM = realistic 1-3 yr capture given budget & competition."),
            ("Explain Switching Costs with a SaaS example.", "Historical ERP ledger data, user retraining, and API integrations make ripping out NetSuite/Salesforce prohibitively risky."),
            ("What is Two-Way Door vs One-Way Door decision (Bezos)?", "Two-way doors are reversible — delegate and move fast; One-way doors are irreversible (M&A/platform rewrites) — analyze deeply."),
            ("Why do platform marketplaces defend Take-Rate vs Liquidity?", "Raising take-rate too early starves seller/buyer liquidity; dominant network liquidity earns pricing power later."),
            ("Explain First-Mover vs Fast-Follower Advantage.", "First-movers burn cash educating markets; fast-followers copy validated PMF with cleaner tech and superior distribution (e.g., Google vs AltaVista)."),
            ("What is Value Chain Analysis (Porter)?", "Disaggregating firm activities into Primary (Inbound, Ops, Outbound, Marketing, Service) and Support to pinpoint margin leaks."),
            ("Define Cannibalization vs Market Expansion.", "Good cannibalization happens when your new digital channel protects customers who would otherwise defect to rivals."),
            ("Explain Economies of Scale vs Economies of Scope.", "Scale lowers unit cost via higher volume of one product; Scope lowers cost by sharing brand/distribution across multiple products."),
            ("How do you assess Acquisition Synergies rigorously?", "Discount revenue synergies heavily (hard to capture); underwrite concrete cost synergies (headcount/facility/procurement consolidation) minus integration cost."),
            ("What is Scenario Planning vs Single-Point Forecasting?", "Building explicit Best/Base/Worst/Disruption playbooks with trigger metrics so leadership pivots before shocks hit."),
        ),
        "HR": (
            ("How do you calculate Monthly & Annualized Attrition Rate?", "(Exits during period / Average Headcount) * 100; annualize monthly rate cautiously accounting for seasonality."),
            ("Define Employer Branding & Employee Value Proposition (EVP).", "Unique mix of comp, career trajectory, culture & mission attracting top talent organically and lowering cost-per-hire."),
            ("Difference between OKRs and KPIs?", "KPIs monitor steady-state health metrics; OKRs drive ambitious quarterly stretch objectives and measurable Key Results."),
            ("Explain 9-Box Grid in Talent Review.", "Maps Performance (Low/Mod/High) against Future Potential (Low/Mod/High) to focus succession & retention budgets."),
            ("What is Time-to-Fill vs Quality-of-Hire?", "Time-to-Fill measures hiring speed; Quality-of-Hire tracks 12-month retention, ramp speed & manager satisfaction (the metric that actually matters)."),
            ("Explain Total Rewards beyond base salary.", "Base + Performance Bonus + ESOP/RSUs + Health/Learning benefits + Flexibility + Career mobility."),
            ("What causes Silent Quitting / Disengagement?", "Unclear expectations, toxic middle managers, zero recognition, and lack of visible skill progression."),
            ("Difference between Onboarding and Orientation?", "Orientation is Day-1 paperwork/compliance; Onboarding is a 90-day structured ramp to full role productivity."),
            ("How does Span of Control affect org agility?", "Too narrow (<4 reports) creates bloated bureaucracy; too wide (>12) overwhelms managers and triggers attrition."),
            ("Explain Competency-Based Structured Interviewing.", "Scoring every candidate on identical rubric behaviors via STAR evidence to slash interviewer bias and boost predictive validity."),
            ("How do ESOP cliffs and vesting schedules work?", "Typical 4-year vesting with a 1-year cliff: 25% vests after Year 1, then monthly/quarterly, aligning long-term startup ownership."),
            ("What is Internal Mobility and why does it cut attrition?", "Filling mid-level openings via internal talent drops recruitment cost 50%+ and doubles 3-year retention."),
            ("Define Psychological Safety in high-performing teams.", "Shared belief that surfacing risks, mistakes, or dissenting data won't trigger punishment — vital for innovation and audit honesty."),
            ("How to design a fair Sales Incentive Plan?", "Combine capped draw/base with clear quota tiers, accelerators above 100% attainment, and quality/churn clawbacks."),
            ("What metrics belong on a CHRO Board Dashboard?", "Regrettable Attrition %, Offer Acceptance %, Cost & Time to Hire, Internal Fill %, Compa-Ratio distribution, and Engagement eNPS."),
        ),
        "Data_SQL_BI": (
            ("Difference between WHERE and HAVING in SQL?", "WHERE filters raw rows before GROUP BY aggregation; HAVING filters aggregated groups after GROUP BY."),
            ("INNER JOIN vs LEFT JOIN?", "INNER returns matching keys in both tables; LEFT preserves all left-table rows with NULLs where right matches don't exist."),
            ("Why use CTEs (WITH clause) over nested subqueries?", "Common Table Expressions make multi-step transformations modular, readable, and easier to audit in analytics reviews."),
            ("Explain SQL Window Functions (ROW_NUMBER, RANK, DENSE_RANK).", "Compute rankings/running totals across partitions without collapsing rows; ROW_NUMBER gives unique sequence, DENSE_RANK skips no numbers on ties."),
            ("Excel: XLOOKUP vs INDEX-MATCH vs VLOOKUP?", "VLOOKUP breaks on left-lookups and column inserts; INDEX-MATCH handles any direction safely; XLOOKUP adds clean defaults & exact-match safety."),
            ("What makes an Excel financial model audit-proof?", "Color-coded inputs (blue) vs formulas (black) vs cross-sheet links (green), zero hardcoded numbers inside formulas, and explicit balance checks."),
            ("Explain Power BI Star Schema (Fact vs Dimension tables).", "Central quantitative Fact table (transactions) linked 1-to-many with descriptive Dimension tables (customers, dates, SKUs) for fast DAX aggregation."),
            ("Power BI: Calculated Column vs DAX Measure?", "Calculated columns compute row-by-row at refresh (consume RAM); Measures evaluate dynamically at query filter context (fast, scalable)."),
            ("How do you clean dirty business datasets before modeling?", "Check duplicate primary keys, negative quantities/returns, null categories, timezone/date mismatches, and extreme outlier typos."),
            ("Difference between Mean and Median for salary/AOV reporting?", "Mean gets skewed hugely by extreme billionaires/whale orders; Median shows the true typical midpoint."),
            ("Explain Correlation vs Causation with a business example.", "Ice cream sales and drowning correlate via summer heat (confounding variable); causation requires controlled A/B or natural experiments."),
            ("What chart types fit specific business messages?", "Line = time trends; Waterfall = bridge variances; Bar = categorical comparison; Scatter = 2-variable relationship; avoid 3D pies!"),
            ("How does Pivot Table slicing speed up executive exploration?", "Groups millions of tabular rows into instant multi-dimensional cross-tabs and drill-downs without touching source data."),
            ("Explain Data Normalization (1NF-3NF) vs Denormalized Analytics Marts.", "Transactional OLTP databases normalize (3NF) to avoid update anomalies; analytics OLAP tables denormalize for blazing fast BI queries."),
            ("What is Idempotency in automated data pipelines?", "Running a pipeline twice on the same batch yields identical clean state without creating duplicate revenue or double-counted orders."),
        ),
        "Macro_Markets": (
            ("How do RBI Repo Rate hikes affect corporate valuations?", "Higher risk-free yields raise corporate WACC and borrowing costs while compressing DCF multiples (especially long-duration tech)."),
            ("Explain Inflation vs Stagflation.", "Inflation = broad price rise with normal/hot growth; Stagflation = high inflation paired with stagnant GDP growth and high unemployment."),
            ("How does INR depreciation help IT/Pharma vs hurt Oil/Airlines?", "Exporters (TCS/Infosys) earn USD and pay INR costs (margin tailwind); Importers pay costlier USD bills (margin compression)."),
            ("Define Repo Rate, Reverse Repo/SDF, CRR, and SLR.", "Repo = RBI lending rate to banks; SDF/Reverse Repo = liquidity absorption rate; CRR = unremunerated cash reserve; SLR = mandatory G-Sec/liquid asset reserve."),
            ("Explain Bond Duration and DV01.", "Modified Duration estimates % bond price drop per +1% yield move; DV01 gives exact dollar/rupee P&L change per 1 basis point shift."),
            ("What does an Inverted Yield Curve signal?", "Short-term yields exceeding long-term yields indicates tight monetary policy and market expectations of future growth slowdown/rate cuts."),
            ("Difference between Fiscal Policy and Monetary Policy?", "Fiscal = Government taxation & infrastructure/welfare spending; Monetary = Central Bank interest rates & liquidity operations."),
            ("Define Current Account Deficit (CAD) vs Fiscal Deficit.", "CAD = Imports + net outflows > Exports; Fiscal Deficit = Government total expenditure > non-borrowed revenues."),
            ("How does Nominal GDP differ from Real GDP?", "Real GDP adjusts Nominal GDP for inflation via the GDP Deflator, measuring true physical output growth."),
            ("Explain T-Bill Discount Yield vs Bond Equivalent Yield (BEY).", "T-Bills quote on ACT/360 discount basis off face value; BEY converts to ACT/365 return on actual invested purchase price."),
            ("What is Basel III Liquidity Coverage Ratio (LCR)?", "High-Quality Liquid Assets / Net 30-Day Stressed Cash Outflows >= 100%, ensuring banks survive acute deposit runs."),
            ("Explain Constant-Product AMM (x * y = k) slippage.", "Large swaps distort pool ratio exponentially, causing non-linear execution price impact versus spot mid-market."),
            ("What drives Cash-and-Carry Basis in futures/perps?", "Funding rate differentials and cost-of-carry between spot asset price and forward/perpetual contract."),
            ("How does PLI (Production-Linked Incentive) reshape Indian capex?", "Rewards incremental domestic manufacturing revenue/value-add directly, accelerating electronics, EV, and pharma localization."),
            ("Why track Purchasing Managers' Index (PMI > 50)?", "PMI > 50 signals month-over-month manufacturing/services expansion ahead of lagging quarterly GDP releases."),
        ),
    }

    out: List[Dict[str, str]] = []
    idx = 1
    for domain, pairs in raw.items():
        for q, a in pairs:
            out.append({"id": f"TQ-{idx:03d}", "domain": domain, "question": q, "gold_answer": a})
            idx += 1
    return tuple(out)


TECHNICAL_QA_BANK: Tuple[Dict[str, str], ...] = _build_120_technical_qas()


# 5. 30 Behavioral STAR Stories (16 Amazon LPs + 10 Universal HR + 4 Salary Negotiation)
BEHAVIORAL_STAR_BANK_30: Tuple[Dict[str, str], ...] = (
    {"id": "STAR-01", "category": "Amazon LP: Customer Obsession", "prompt": "Tell me about solving a problem from the customer's perspective.", "star_outline": "S: D2C review rating looked flat at 3.8 | T: Uncover true detractor driver | A: Built PRJ-06 aspect sentiment across 1,500 reviews isolating battery/service pain | R: Prioritized concrete product + SLA fixes over vanity promos."},
    {"id": "STAR-02", "category": "Amazon LP: Ownership", "prompt": "Describe owning an ambiguous initiative end-to-end.", "star_outline": "S: Unstructured SMB invoice pain | T: Validate & pitch Pre-Seed startup | A: Surveyed 60 buyers, modeled 36M cohort burn & 10-slide Sequoia deck (PRJ-12) | R: Delivered investor-grade unit economics >4x LTV:CAC."},
    {"id": "STAR-03", "category": "Amazon LP: Invent and Simplify", "prompt": "How did you simplify a complex manual workflow?", "star_outline": "S: 14-day manual Excel close in manufacturing | T: Cut errors & close lag | A: Mapped As-Is/To-Be O2C & 20-req BRD + 5Y ERP ROI (PRJ-10) | R: Modeled 70% faster close & sub-2-yr payback."},
    {"id": "STAR-04", "category": "Amazon LP: Are Right, A Lot", "prompt": "Tell me when data challenged popular team intuition.", "star_outline": "S: Marketing assumed Instagram drove most conversions | T: Verify true channel ROI | A: Built 5-model attribution on 3,000 journeys (PRJ-05) | R: Exposed Last-Click bias & reallocated spend lifting blended ROAS."},
    {"id": "STAR-05", "category": "Amazon LP: Learn and Be Curious", "prompt": "How do you bridge non-technical BBA background with analytics?", "star_outline": "S: Needed real SQL/Excel/Python proof beyond textbooks | T: Build production deliverables | A: Built 12 projects uniting SQLite, OpenPyXL live formulas, PPTX & ML risk models | R: Mastered end-to-end data storytelling."},
    {"id": "STAR-06", "category": "Amazon LP: Hire and Develop the Best", "prompt": "Describe raising standards or coaching peers.", "star_outline": "S: Student club event ops fell behind schedule | T: Align 12 volunteers | A: Built clear checklist + daily 10-min standup & paired weak members | R: Hit 100% sponsorship & attendee targets ahead of deadline."},
    {"id": "STAR-07", "category": "Amazon LP: Insist on Highest Standards", "prompt": "When did you refuse to ship 'good enough'?", "star_outline": "S: Initial financial model had hardcoded cells | T: Make audit-proof | A: Rebuilt PRJ-01 with dynamic Scenario toggle, 5x5 sensitivity & 0.00 balance check | R: Passed rigorous peer review with zero formula errors."},
    {"id": "STAR-08", "category": "Amazon LP: Think Big", "prompt": "Describe pitching an ambitious expansion.", "star_outline": "S: Indian FinTech needed next growth horizon | T: Size & plan SEA launch | A: Built PRJ-09 12-slide McKinsey deck + bottoms-up TAM & Telco JV | R: Projected Month 18 breakeven at disciplined risk."},
    {"id": "STAR-09", "category": "Amazon LP: Bias for Action", "prompt": "Making a sound call without waiting for 100% info.", "star_outline": "S: Urgent Q3 SaaS spend spike needed action | T: Stop cash leak fast | A: Separated Price vs Volume variance in PRJ-02 isolating cloud autoscale | R: Recommended instant spend alerts while preserving Two-Way Door agility."},
    {"id": "STAR-10", "category": "Amazon LP: Frugality", "prompt": "Doing more with limited budget.", "star_outline": "S: E-commerce budget wasted on low-AOV one-time buyers | T: Raise ROI without extra budget | A: Used PRJ-04 RFM cohorts to reallocate 30% spend to retention | R: Lifted blended LTV:CAC cleanly."},
    {"id": "STAR-11", "category": "Amazon LP: Earn Trust", "prompt": "Admitting a mistake openly and fixing it.", "star_outline": "S: Misread a working capital sign in early cash-flow draft | T: Protect accuracy | A: Flagged error proactively, traced DSO/DIO sign convention, updated audit note | R: Strengthened model integrity & peer trust."},
    {"id": "STAR-12", "category": "Amazon LP: Dive Deep", "prompt": "Finding root cause past surface symptoms.", "star_outline": "S: Delivery delays blamed on third-party couriers | T: Verify true bottleneck | A: Audited 3,000 order timestamps & M/M/1 queueUtilization (PRJ-07) | R: Proved internal shift-change picking caused majority of SLA drops."},
    {"id": "STAR-13", "category": "Amazon LP: Have Backbone; Disagree & Commit", "prompt": "Challenging a senior view respectfully with data.", "star_outline": "S: Proposal to tighten ALL credit applications flatly | T: Protect healthy growth | A: Ran PRJ-03 Logistic Regression cutoff simulation | R: Convinced team to target DTI>0.42 & tenure<2yr, saving NPA while retaining >85% approvals."},
    {"id": "STAR-14", "category": "Amazon LP: Deliver Results", "prompt": "Delivering measurable impact under tight deadlines.", "star_outline": "S: Distributor bleeding cash on stockouts & dead inventory | T: Build unified replenishment plan | A: Built PRJ-08 200-SKU ABC-XYZ + EOQ + SES forecast | R: Delivered ready-to-run Excel cash-release roadmap."},
    {"id": "STAR-15", "category": "Amazon LP: Strive to be Earth's Best Employer", "prompt": "Improving team well-being and retention.", "star_outline": "S: High mid-tenure analyst burnout | T: Cut regrettable churn | A: Built PRJ-11 HR attrition dashboard isolating overtime + promo gaps | R: Quantified >3x retention ROI via Stay Interviews & comp calibration."},
    {"id": "STAR-16", "category": "Amazon LP: Success & Scale Bring Broad Responsibility", "prompt": "Thinking about second-order ethical/regulatory risks.", "star_outline": "S: Autonomous financial workflow design | T: Prevent reckless execution | A: Enforced Air-Gapped Security Governor HITL gates & Candidate Truth Layer hashes | R: Zero fabricated claims and strict auditability."},
    {"id": "STAR-17", "category": "Universal HR", "prompt": "Tell me about yourself (90-Second Pitch).", "star_outline": "Past: BBA foundation in Finance/Ops -> Present: Built 12 full-stack Proof-of-Work deliverables (Excel, SQL, PPTX, PDF) -> Future: Ready to drive immediate analytical leverage for [Company]."},
    {"id": "STAR-18", "category": "Universal HR", "prompt": "Why this company specifically?", "star_outline": "Anchor on 3 facts: (1) Current strategic business shift, (2) Specific cultural/operating principle, (3) How your exact projects (PRJ-XX) solve a live need on their desk."},
    {"id": "STAR-19", "category": "Universal HR", "prompt": "Why should we hire you over 500 other BBA applicants?", "star_outline": "Proof over promises: open your laptop/portfolio showing live formula models, SQL databases, and executive decks that most freshers only list as buzzwords."},
    {"id": "STAR-20", "category": "Universal HR", "prompt": "What is your biggest real weakness?", "star_outline": "Example: Over-polishing edge formatting early -> Mitigation: Timebox 80/20 MVP first, gather manager feedback at 30% mark, then polish."},
    {"id": "STAR-21", "category": "Universal HR", "prompt": "Tell me about a genuine failure and recovery.", "star_outline": "Real setback in college fest sponsorship / early project delay -> honest root cause -> implemented structured CRM tracker & check-ins -> never missed subsequent milestone."},
    {"id": "STAR-22", "category": "Universal HR", "prompt": "Handling conflict inside a team.", "star_outline": "Separated personalities from data -> mapped shared goal -> ran objective weighted scoring matrix (like PRJ-09/10) -> team aligned cleanly."},
    {"id": "STAR-23", "category": "Universal HR", "prompt": "Handling multiple competing deadlines.", "star_outline": "Eisenhower Impact x Urgency triage -> communicated revised ETAs early -> automated repetitive formatting -> shipped 100% on time."},
    {"id": "STAR-24", "category": "Universal HR", "prompt": "Where do you see yourself in 3-5 years?", "star_outline": "Master Year-1 execution fast -> own high-impact P&L/analytics modules by Year 2-3 -> mentor junior analysts and scale cross-functional leadership."},
    {"id": "STAR-25", "category": "Universal HR", "prompt": "Are you planning an MBA right now?", "star_outline": "Focused 100% on hands-on corporate execution and delivering measurable ROI in this role for the next 2-4 years; practical impact comes before any future degree."},
    {"id": "STAR-26", "category": "Universal HR", "prompt": "What smart questions do you ask at the end?", "star_outline": "1. What separates an extraordinary 90-day performer in this seat? 2. Biggest data/process bottleneck right now? 3. How does this team define win metrics?"},
    {"id": "STAR-27", "category": "Negotiation", "prompt": "Handling 'What is your expected CTC?' early in screening.", "star_outline": "Defer gracefully first: 'I'd love to understand the full scope first; my priority is strong growth and fair alignment with your Analyst band.'"},
    {"id": "STAR-28", "category": "Negotiation", "prompt": "Negotiating MNC fixed salary bands professionally.", "star_outline": "Cite market median + proof-of-work leverage; if base band is locked, negotiate joining bonus, relocation support, or 6-month fast-track performance review."},
    {"id": "STAR-29", "category": "Negotiation", "prompt": "Evaluating Startup Base + ESOP offers.", "star_outline": "Value ESOPs conservatively (check strike price, 4-yr/1-yr cliff, liquidation preference, and burn runway); ensure base cash covers living costs comfortably."},
    {"id": "STAR-30", "category": "Negotiation", "prompt": "Leveraging competing offers with grace.", "star_outline": "Express clear preference for Target Company ('You are my #1 choice for team/scope'), state competing verified offer politely, ask if gap can be bridged."},
)


# 6. 10 Cold Outreach & LinkedIn DM Templates
OUTREACH_TEMPLATES_10: Tuple[Dict[str, str], ...] = (
    {"id": "OUT-01", "channel": "LinkedIn DM", "target": "MNC Hiring Manager", "template": "Hi [Name], saw your team at [Company] is scaling [Function]. As a BBA grad, I built a live [3-Statement DCF / Fulfillment Bottleneck] model tackling [Specific Problem] (link). Would love 2 mins on how freshers break into your team."},
    {"id": "OUT-02", "channel": "Cold Email", "target": "Startup Founder / Chief of Staff", "template": "Subject: Built a 10-min unit-economics & retention teardown for [Startup]\nHi [Name], huge admirer of [Startup]. Instead of sending a blank CV, I built an RFM/Attribution audit showing how [Company] can trim [Pain] (attached 1-pager). Open to a quick 10-min chat for Founder's Office roles?"},
    {"id": "OUT-03", "channel": "LinkedIn DM", "target": "College Alumni at Big 4 / MBB", "template": "Hi [Name], fellow [College] BBA alumnus here! Congratulations on your journey at [Firm]. I've packaged 12 hands-on consulting/finance deliverables (Excel DCF, McKinsey SCR deck, SQL analytics) and would value 10 mins of honest portfolio critique before applying."},
    {"id": "OUT-04", "channel": "Cold Email", "target": "GCC Talent Acquisition", "template": "Subject: BBA Graduate | Excel + SQL + Power BI Portfolio for [Role ID]\nHi [Name], applied for [Role]. Beyond coursework, I built 12 verifiable analytics/FP&A projects including BvA cloud variance & NPA risk scoring (Portfolio Link). Happy to take any technical case assignment."},
    {"id": "OUT-05", "channel": "LinkedIn DM", "target": "FMCG Brand / Category Manager", "template": "Hi [Name], loved [Brand]'s recent quick-commerce rollout. I just completed an Aspect Sentiment & ABC-XYZ inventory optimization project simulating CPG stockouts (link). Would love your perspective on breaking into [Company]'s MT/Category track."},
    {"id": "OUT-06", "channel": "Email Follow-Up", "target": "Post-Interview Thank You", "template": "Subject: Thank you + Quick note on [Case/Topic Discussed]\nHi [Interviewer], thank you for today's conversation on [Topic]. Reflecting on [Challenge Mentioned], here is the exact [Variance/Attribution] framework note I mentioned. Excited to contribute from Day 1."},
    {"id": "OUT-07", "channel": "Cold Email", "target": "VC / Angel Analyst Roles", "template": "Subject: Thesis + Pre-Seed Unit Economics Model | BBA Analyst Candidate\nHi [Partner/Principal], I built a complete Pre-Seed financial model (36M cohort burn, SOM<=SAM<=TAM, 60 buyer interviews) in [Sector]. Attached 2-min teardown — keen to assist your deal team with sourcing & diligence."},
    {"id": "OUT-08", "channel": "LinkedIn Post", "target": "Public Proof-of-Work Hook", "template": "Stop listing 'MS Excel' on BBA resumes — show the formulas. Over 90 days I built 12 full-stack business projects (3-Statement DCF, Credit Risk ML, 5-Model Attribution, M/M/1 Ops, McKinsey Deck). Walkthrough & templates below 👇"},
    {"id": "OUT-09", "channel": "Cold Email", "target": "7-Day Polite Nudge", "template": "Subject: Re: [Original Subject] — Quick follow-up\nHi [Name], bubbling this up concisely in case your week was packed. Portfolio link: [URL]. Happy to send a custom 1-page analysis on any live priority for [Team]."},
    {"id": "OUT-10", "channel": "Email", "target": "Offer Clarification / Bridge", "template": "Subject: Excited about [Company] Offer — Quick Compensation Alignment\nHi [Recruiter], thrilled to receive the offer for [Role] — [Team] is my top choice. Given my competing offer at [X] and immediate Excel/SQL readiness, is there flexibility on base or signing bonus to bridge to [Y]?"},
)


# 7. 25 Master AI Prompts (Past -> Present -> Future Career Accelerator)
def _build_25_master_prompts() -> Tuple[Dict[str, str], ...]:
    prompts: Tuple[Tuple[str, str, str], ...] = (
        ("PRM-01", "Past-Present-Future Master Mentor", "Act as McKinsey Partner + Goldman MD + YC Founder. Map my BBA skillset across Past (classical finance/ops), Present (Excel/SQL/BI/unit economics), and Future (2027-2050 AI-native workflows) for [Target Role] at [Company], identifying the 3 highest-leverage projects I should showcase tomorrow."),
        ("PRM-02", "3-Statement Financial Model Architect", "Act as Senior Big 4 Valuation VP. Guide me step-by-step to audit an FMCG 10-K, link IS->BS->CFS with zero balance-check error, expose Working Capital Cash Conversion Cycle leaks, build CAPM WACC + 5Y DCF, and stress-test a 5x5 sensitivity grid."),
        ("PRM-03", "FP&A BvA Variance & Cloud FinOps Auditor", "Act as SaaS CFO. Help me decompose Q3 budget overruns across 5 cost centers into Price vs Volume variance, write crisp executive commentary, and propose governance rules that cut burn without stalling product delivery."),
        ("PRM-04", "Credit Risk & NBFC NPA Stress Tester", "Act as Chief Risk Officer. Walk me through SQL cohort audits, Logistic Regression PD scoring, Expected Loss (PD*LGD*EAD), and simulating DTI/tenure policy cutoffs that cut NPA while keeping >85% approvals."),
        ("PRM-05", "RFM Segmentation & CLV:CAC CMO Strategist", "Act as Flipkart/Nykaa Growth VP. Convert raw transaction logs into 1-5 RFM quintiles, compute cohort CLV:CAC and payback months, and draft an 8-slide retention reallocation pitch for the CMO."),
        ("PRM-06", "5-Model Marketing Attribution & Geo-Lift Designer", "Act as Google/Meta Marketing Science Lead. Contrast Last-Click, First-Click, Linear, Time-Decay, and U-Shaped credit on multi-touch journeys, locate diminishing marginal ROAS, and design a causal Geo-Lift holdout test."),
        ("PRM-07", "VoC Aspect Sentiment & Brand Crisis Planner", "Act as HUL/P&G Brand Director. Turn 1,500 unstructured customer reviews into aspect-level Net Sentiment Scores, separate product flaws from service gaps, and craft an executive PR & OTA fix roadmap."),
        ("PRM-08", "Amazon Operations M/M/1 & OTIF Control Tower", "Act as Amazon Senior Operations Manager. Diagnose warehouse Pick/Pack/Linehaul SLA breaches via Pareto charts, M/M/1 queueing equations, Fishbone/5-Whys, and staggered-shift throughput recovery."),
        ("PRM-09", "ABC-XYZ Inventory, EOQ & Demand Forecast Builder", "Act as Supply Chain Director. Classify 200 SKUs across ABC (value) x XYZ (variability), compute EOQ, Safety Stock, Reorder Point, Exponential Smoothing MAPE, and dead-stock cash liquidation."),
        ("PRM-10", "McKinsey SCR Market Entry Case Builder", "Act as McKinsey Partner. Structure a 12-slide SCR Pyramid market entry deck with bottoms-up TAM/SAM/SOM, PESTLE, Porter's 5 Forces, Organic vs JV vs M&A scoring, 36M P&L/IRR, and 10-risk register."),
        ("PRM-11", "Deloitte/Accenture ERP BRD & NPV Modeler", "Act as Enterprise Transformation Lead. Map As-Is vs To-Be O2C/P2P processes, author 20 traceable FR/NFR/Integration requirements, score 4 ERP vendors, and compute 5-year NPV, Payback & Change Management rollout."),
        ("PRM-12", "CHRO People Analytics & Retention ROI Architect", "Act as Chief People Officer. Audit employee attrition across tenure, compa-ratio, overtime, and manager ratings, compute replacement cost, and prove >3x ROI on targeted Stay Interviews & progression tracks."),
        ("PRM-13", "Sequoia Pre-Seed Startup & Founder's Office Builder", "Act as YC Partner. Stress-test my 60-buyer survey validation, enforce SOM<=SAM<=TAM discipline, model 36M cohort burn & runway, and refine a crisp 10-slide Sequoia pitch deck."),
        ("PRM-14", "Live MBB Case Interview Simulator", "Act as strict McKinsey interviewer. Present a profitability/market-entry/pricing case one piece at a time. Grade my MECE tree (1-10), release data only when I ask smartly, test my mental math, and deliver partner-level feedback."),
        ("PRM-15", "Amazon 16 Leadership Principles Oral Griller", "Act as Amazon Bar Raiser. Grill me on one LP at a time using my real portfolio projects. Flag vague 'we' answers, demand exact metrics & dive-deep trade-offs, and rewrite my answer into gold-standard STAR format."),
        ("PRM-16", "Wall Street & Big 4 Technical Rapid-Fire", "Act as Goldman Sachs / EY technical panelist. Fire 15 progressively harder accounting, 3-statement linkage, DCF, working capital, and macro bond/FX questions, refusing surface-level answers until exact."),
        ("PRM-17", "60-Second Guesstimate & Mental Math Coach", "Act as Bain consultant. Give me India/Global market-sizing guesstimates, check my segmentation tree for missing populations, catch unit conversion traps, and drill 10-second percentage shortcuts."),
        ("PRM-18", "SQL & Excel Live Whiteboard Examiner", "Act as Business Analyst hiring lead. Give me realistic business schemas (orders, customers, loans, employees) and test my JOINs, CTEs, Window Functions, XLOOKUP, and DAX Measure debugging."),
        ("PRM-19", "GD 4C Moderator & Counter-Argument Sparring Partner", "Act as Campus Placement GD Moderator. Debate me on [GD Topic], challenge weak claims with economic data, score my Content/Communication/Collaboration/Conclusion, and draft a crisp 45-second summary."),
        ("PRM-20", "ATS Proof-of-Work Resume Optimizer", "Act as Fortune 500 ATS + Human Recruiter. Rewrite my resume bullets strictly from verified project metrics (Candidate Truth Layer — zero fabrication!), front-load action + tool + quantified impact, and pass 10-second skim tests."),
        ("PRM-21", "Hyper-Personalized Cold Outreach & Referral Writer", "Act as B2B Growth Copywriter. Draft 3 concise, zero-fluff LinkedIn DMs / cold emails to [Target Person] at [Company] attaching my exact relevant project deliverable as a value-first hook."),
        ("PRM-22", "24-Hour Pre-Interview Company Battle Brief", "Act as Executive Intelligence Analyst. Compile a 1-page pre-interview battle brief for [Company] ([Role]) covering recent strategic shifts, unit economics, likely grilling questions, and 3 killer questions I should ask."),
        ("PRM-23", "Offer Evaluation & Salary Negotiation Roleplay", "Act as Senior HR Compensation Lead. Roleplay salary & ESOP negotiation for my [MNC/Startup] offer, testing my composure against budget-band pushback and coaching me on non-salary levers."),
        ("PRM-24", "90-Day First-Job Execution Playbook (Day 1 to Day 90)", "Act as Chief of Staff. Build my first-90-days plan in my new [Analyst/MT/Founder's Office] seat: Days 1-30 listen/audit, Days 31-60 ship one quick ROI win, Days 61-90 own recurring executive reporting."),
        ("PRM-25", "10-Year Career Compounding Architect (2026 -> 2036)", "Act as Sovereign Executive Coach. Map my trajectory from BBA Analyst (2026) -> Senior Strategist/PM (2029) -> VP/Founder (2033) -> Capital Allocator (2036), showing compounding skills, moats & asymmetric leverage."),
    )
    return tuple(
        {"id": pid, "title": title, "prompt": prompt}
        for pid, title, prompt in prompts
    )


MASTER_AI_PROMPTS_25: Tuple[Dict[str, str], ...] = _build_25_master_prompts()
