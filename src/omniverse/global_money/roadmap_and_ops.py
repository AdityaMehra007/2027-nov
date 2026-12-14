"""7 Progressive Execution Stages, 7d-12m Personal Roadmap (Bengaluru BBA IB), Portfolio Strategy, Daily OS & First Action Plan."""

from __future__ import annotations

from typing import Any

from omniverse.global_money.models import ExecutionStage

EXECUTION_STAGES_7: tuple[ExecutionStage, ...] = (
    ExecutionStage(
        stage=1,
        name="Stage 1: Proof of First Rupee & Rail Verification",
        min_daily_inr=1.0,
        max_daily_inr=100.0,
        required_sales_per_month="1-10 micro-transactions",
        target_customers="First 1-5 early adopters or test audit buyers",
        typical_aov_inr="₹199 - ₹999",
        profit_per_tx_inr="₹150 - ₹850",
        capital_needed_inr="₹0 - ₹2,000",
        weekly_work_hours="10-15 hrs",
        skills_required=("Offer framing", "UPI/Razorpay payment link setup", "Direct outreach"),
        core_tools=("Python/FastAPI", "Razorpay / UPI QR", "GitHub"),
        bottlenecks="Perfectionism & building without asking anyone to pay",
        main_risks="Spending weeks coding before validating buyer willingness to pay",
        next_milestone="Collect ₹3,000 in verified settled receipts from non-family strangers",
    ),
    ExecutionStage(
        stage=2,
        name="Stage 2: Lean Daily Pocket Cashflow",
        min_daily_inr=100.0,
        max_daily_inr=1_000.0,
        required_sales_per_month="15-60 digital passes OR 2 small retainers",
        target_customers="Niche creators, relocators, local SMBs",
        typical_aov_inr="₹499 - ₹15,000",
        profit_per_tx_inr="₹400 - ₹12,000",
        capital_needed_inr="₹2,000 - ₹5,000",
        weekly_work_hours="15-25 hrs",
        skills_required=("Proof-first audit kits", "Landing page CRO", "Basic SQL/CRM tracking"),
        core_tools=("Antigravity IDE", "n8n", "SQLite Ledger"),
        bottlenecks="Inconsistent daily outreach / lead flow",
        main_risks="Underpricing custom work and getting trapped in scope creep",
        next_milestone="Reach ₹30,000/month recurring net profit (₹1,000/day)",
    ),
    ExecutionStage(
        stage=3,
        name="Stage 3: Bengaluru Survival & Stability Floor",
        min_daily_inr=1_000.0,
        max_daily_inr=5_000.0,
        required_sales_per_month="8-12 SMB retainers OR 150 SaaS subs @ ₹999/mo",
        target_customers="Koramangala/Indiranagar/HSR SMBs + Indian SaaS buyers",
        typical_aov_inr="₹999 - ₹20,000",
        profit_per_tx_inr="₹750 - ₹16,000",
        capital_needed_inr="₹5,000 - ₹15,000",
        weekly_work_hours="30-40 hrs",
        skills_required=("Repeatable onboarding SOP", "WhatsApp/email automation", "Section 44ADA tax hygiene"),
        core_tools=("FastAPI + Tailwind", "Razorpay AutoPay", "n8n + PostgreSQL"),
        bottlenecks="Manual client fulfillment eating sales hours",
        main_risks="High client churn if measurable ROI isn't reported monthly",
        next_milestone="Cross ₹1,50,000/month net profit (₹5,000/day) with >=60% recurring revenue",
    ),
    ExecutionStage(
        stage=4,
        name="Stage 4: Breakout Operator (₹3L/Month Run-Rate)",
        min_daily_inr=5_000.0,
        max_daily_inr=10_000.0,
        required_sales_per_month="300 Indian SaaS subs OR 2-3 US fractional/agency clients ($1.5k/mo)",
        target_customers="India SMBs + First Global USD B2B Accounts",
        typical_aov_inr="₹999 (IN) / $49-$1,500 (Global)",
        profit_per_tx_inr="₹750 - ₹1,15,000",
        capital_needed_inr="₹15,000 - ₹40,000",
        weekly_work_hours="35-45 hrs",
        skills_required=("USD export billing (LUT 0% GST)", "Programmatic SEO", "Dunning & retention"),
        core_tools=("Lemon Squeezy / Razorpay Export", "Next.js/Astro", "Antigravity Scheduled Agents"),
        bottlenecks="Crossing GST ₹20L services threshold & building global trust",
        main_risks="Over-reliance on 1-2 big clients (>40% revenue concentration)",
        next_milestone="Transition majority of new revenue to USD/EUR billing with zero-churn systems",
    ),
    ExecutionStage(
        stage=5,
        name="Stage 5: Global Geo-Arbitrage Operator (₹7.5L/Month)",
        min_daily_inr=10_000.0,
        max_daily_inr=25_000.0,
        required_sales_per_month="166+ global SaaS @ $49/mo OR 5-6 global retainers @ $1,650/mo",
        target_customers="US/UK/EU/SG/UAE B2B Startups & Agencies",
        typical_aov_inr="$49 - $2,000/mo",
        profit_per_tx_inr="$38 - $1,500",
        capital_needed_inr="₹40,000 - ₹1,50,000 (reinvested profits)",
        weekly_work_hours="35-45 hrs",
        skills_required=("Delegation to 1-2 junior ops/dev contractors", "Outbound + inbound funnel metrics", "CAC/LTV discipline"),
        core_tools=("PostgreSQL", "Cloudflare/Render/Docker", "Antigravity Multi-Agent Workflows"),
        bottlenecks="Founder still acting as primary support/QA bottleneck",
        main_risks="Quality drop while delegating fulfillment",
        next_milestone="Hit ₹7,50,000/month net profit with <20 hrs/week operational firefighting",
    ),
    ExecutionStage(
        stage=6,
        name="Stage 6: Multi-Channel Cash Engine (₹15L/Month)",
        min_daily_inr=25_000.0,
        max_daily_inr=50_000.0,
        required_sales_per_month="331+ global SaaS @ $49/mo OR 9-12 global retainers + digital products",
        target_customers="Global B2B Teams + High-Ticket GCC/Mid-Market Accounts",
        typical_aov_inr="$49 - $3,000/mo",
        profit_per_tx_inr="$38 - $2,100",
        capital_needed_inr="Self-funded from operating cashflow",
        weekly_work_hours="35-45 hrs (executive leverage)",
        skills_required=("Unit-economic ad scaling (CAC payback < 4 mo)", "Corporate Sec 115BAA structuring", "Partner channels"),
        core_tools=("Multi-gateway clearing", "Automated CI/CD & Evals", "Dedicated Ops Pod"),
        bottlenecks="Lead velocity ceiling without paid acquisition + partner channels",
        main_risks="Working capital drag or premature hiring ahead of recurring cash",
        next_milestone="Cross ₹15,00,000/month net profit with 3+ independent distribution channels",
    ),
    ExecutionStage(
        stage=7,
        name="Stage 7: ₹1,00,000/Day Sovereign Cash Engine (₹30L+/Month Net Profit)",
        min_daily_inr=50_000.0,
        max_daily_inr=100_000.0,
        required_sales_per_month="~950 global SaaS @ $49/mo (at ~70% net margin) OR ~18-24 global retainers @ $2k/mo + SaaS",
        target_customers="Global B2B SaaS Fleet + Productized Enterprise/Agency Clients",
        typical_aov_inr="$49-$299/mo SaaS + $2,000-$5,000/mo retainers",
        profit_per_tx_inr="$35-$3,500",
        capital_needed_inr="Self-funded (reinvested retained earnings)",
        weekly_work_hours="30-40 hrs (high-leverage architecture & capital allocation)",
        skills_required=("Multi-product portfolio allocation", "Executive hiring", "Treasury cash sweeps"),
        core_tools=("Full OMEGA ATLAS + Global Money OS", "MoR + Razorpay Export", "Audit-grade Accounting"),
        bottlenecks="Maintaining <3% monthly churn while compounding acquisition",
        main_risks="Tax/FEMA compliance gaps if not audited quarterly by a qualified CA",
        next_milestone="Sweep excess profits into T-Bills/Index/Debt assets while scaling toward ₹5L/day",
    ),
)


def build_personal_roadmap() -> list[dict[str, Any]]:
    """5-horizon personal execution roadmap tailored to a lean Bengaluru BBA IB operator."""
    return [
        {
            "horizon": "7_DAYS",
            "title": "Proof-of-Rail, Offer Lock & First 25 Diagnostic Audits",
            "objectives": [
                "Pick 1 narrow B2B niche (e.g., Bengaluru clinics/PGs OR US SaaS ops audit) and 1 clear ₹499/₹9,999/$99 offer.",
                "Wire live Razorpay/UPI checkout + signed webhook listener + SQLite ledger tracking.",
                "Generate 25 custom proof-first diagnostic audits and stage compliant outreach for human approval.",
            ],
            "target_daily_net_inr": "₹1 - ₹500/day proof",
        },
        {
            "horizon": "30_DAYS",
            "title": "First ₹1,000 - ₹2,500/Day Repeatable Cashflow",
            "objectives": [
                "Close 3-5 recurring SMB or fractional ops retainers (or 50+ micro-utility passes) while keeping fixed burn < ₹10k/mo.",
                "Maintain stable professional/employment track or interview pipeline in Bengaluru as risk-mitigated base.",
                "Log every rupee in SQLite Financial Ledger separating Reconciled Collected Revenue vs Pipeline Value.",
            ],
            "target_daily_net_inr": "₹1,000 - ₹2,500/day",
        },
        {
            "horizon": "90_DAYS",
            "title": "Breakout to ₹5,000 - ₹10,000/Day & First Global USD Clients",
            "objectives": [
                "Productize repeating client problems into a self-serve B2B Micro-SaaS / API tool.",
                "Acquire first 2-3 US/UK/EU retainers or 50+ USD SaaS subscribers ($49/mo) via pSEO + proof audits.",
                "Set up Section 44ADA / GST registration & export LUT readiness with a Chartered Accountant.",
            ],
            "target_daily_net_inr": "₹5,000 - ₹10,000/day",
        },
        {
            "horizon": "6_MONTHS",
            "title": "Geo-Arbitrage Acceleration (₹15,000 - ₹35,000/Day)",
            "objectives": [
                "Shift >70% of new MRR to global USD/EUR billing while operating from Bengaluru.",
                "Hire 1-2 specialized delivery/ops contractors so founder focuses on distribution & product.",
                "Activate automated churn dunning, expansion upsells, and 24 Antigravity-monitored business workflows.",
            ],
            "target_daily_net_inr": "₹15,000 - ₹35,000/day",
        },
        {
            "horizon": "12_MONTHS",
            "title": "Scale to ₹50,000 - ₹1,00,000/Day & Treasury Compounding",
            "objectives": [
                "Combine ~650-950 global SaaS accounts ($49/mo) + high-margin productized agency + digital starter kits.",
                "Evaluate Private Limited structure (Sec 115BAA 25.17% rate) once profits cross ₹50L-₹75L/yr.",
                "Sweep 40%-50% of monthly net surplus into diversified liquid debt, index ETFs, and productive IP.",
            ],
            "target_daily_net_inr": "₹50,000 - ₹1,00,000/day",
        },
    ]


def build_portfolio_strategy() -> dict[str, Any]:
    """Barbell + Cashflow Engine portfolio combining career stability, high-margin software, and treasury yield."""
    return {
        "strategy_name": "Three-Layer Wealth Barbell (Cash Stability + High-Margin Software + Compounding Assets)",
        "allocation_rules": [
            "Rule 1 (Zero Speculative Drift): Never dilute focus across >2 income vehicles simultaneously until one crosses ₹1,50,000/mo net profit.",
            "Rule 2 (Runway Protection): Keep 6 months of Bengaluru living expenses (~₹2.5L-₹4.5L) in liquid bank sweeps/T-Bills before scaling paid ads.",
            "Rule 3 (Surplus Sweep): Allocate 50% of post-tax business profit to reinvestment/distribution, 35% to broad index ETFs/debt, 15% to owner draw.",
        ],
        "layers": [
            {
                "layer": "Layer 1: Cash-Flow Stability Anchor",
                "allocation_focus": "Employment / GCC Analytics Role OR Fractional FinOps Retainers",
                "purpose": "Covers 100% of Bengaluru living expenses (₹45k-₹75k/mo) without touching business capital.",
            },
            {
                "layer": "Layer 2: High-Margin Asymmetric Engine (₹1 -> ₹1L/day)",
                "allocation_focus": "Global B2B Micro-SaaS (75%-85% GM) + AI Automation Agency + pSEO Assets",
                "purpose": "Converts software/automation leverage into scalable USD/INR recurring MRR.",
            },
            {
                "layer": "Layer 3: Capital Preservation & Treasury Compounding",
                "allocation_focus": "6-Month Emergency Liquid/FD Shield -> Broad Index ETFs -> G-Secs/REITs",
                "purpose": "Locks business profits into inflation-beating assets; never risk operating runway in speculative bets.",
            },
        ],
    }


def build_daily_operating_system() -> dict[str, Any]:
    """Lean 24-hour operating cadence combining human high-leverage work with Antigravity automation."""
    return {
        "cadence": "DAILY_BENGALURU_IST",
        "weekly_cfo_review": "Every Sunday 19:00 IST: Audit Reconciled Collected Revenue vs Pipeline, CAC payback, tax reserve accuracy, and drop lowest-ROI task.",
        "blocks": [
            {"time_ist": "06:00 - 06:15", "mode": "MEASURE", "owner": "ANTIGRAVITY_AUTO", "action": "Run daily P&L brief, check settled webhooks, review overnight leads & failed payments."},
            {"time_ist": "07:00 - 09:30", "mode": "BUILD & AUTOMATE", "owner": "FOUNDER_DEEP_WORK", "action": "Zero distractions: build core product features, solve client bottlenecks, ship code + pytest."},
            {"time_ist": "10:00 - 12:00", "mode": "SELL", "owner": "FOUNDER_DISTRIBUTION", "action": "Review staged audit kits in PendingActionsQueue; approve & send 10 personalized outreach touches / demos."},
            {"time_ist": "13:00 - 17:00", "mode": "DELIVER & RESEARCH", "owner": "CAREER_OR_DELIVERY", "action": "Execute core career/client delivery blocks while Antigravity browser/CI agents test funnels."},
            {"time_ist": "18:30 - 20:00", "mode": "GLOBAL_SELL", "owner": "GLOBAL_USD_WINDOW", "action": "Overlap with UK/EU & US East Coast morning for live discovery calls and client demos."},
            {"time_ist": "22:30 - 23:00", "mode": "IMPROVE & AUDIT", "owner": "ANTIGRAVITY_AUTO", "action": "Nightly ledger reconciliation, backup verification, and next-day top-3 bottleneck lock."},
        ],
    }


def build_first_revenue_action_plan() -> dict[str, Any]:
    """Concrete 48-hour checklist to collect the very first ₹1 to ₹10,000 of real settled cash."""
    return {
        "goal": "Collect first real settled rupees from a non-family paying buyer within 48-72 hours",
        "beachhead_offer": "Bengaluru SMB / Export Ops 48-Hour AI Workflow & Lead/Invoice Audit + Live Bot Pilot",
        "target_icps": [
            "Indiranagar, Koramangala & HSR Layout dental/aesthetic clinics, gyms & co-living PGs losing after-hours WhatsApp inquiries",
            "Bengaluru Seed/Series-A founders & MSME exporters needing invoice/PO reconciliation & CRM MIS automation",
        ],
        "pricing_tiers": {
            "starter_diagnostic_pass": "₹1,499 (48-hour live workflow audit + 1 working micro-automation script)",
            "pilot_implementation": "₹9,999 – ₹20,000 one-time setup + ₹10,000/month monitoring & CRM retainer",
            "global_equivalent": "$499 audit -> $1,500 setup + $1,000/mo retainer (Wise/Stripe + 0% GST LUT)",
        },
        "ethical_acquisition_channels": [
            "Direct neighborhood visits & verified Google Business Profile / MCA public directory research (zero unauthorized scraping or spam blasts)",
            "Personalized 3-minute Loom video showing exact missed revenue/manual toil + warm BBA alumni / startup meetup intros",
        ],
        "delivery_sop_48h": "Hour 0-4: Map client workflow & collect sample inputs -> Hour 4-24: Build & test n8n/FastAPI webhook + SQLite audit log -> Hour 24-48: Walkthrough demo & hand over live dashboard.",
        "payment_collection_rails": "NPCI UPI QR / Razorpay Payment Link (50% kickoff / 50% live cutover) or Wise/Stripe for global USD clients; log settlement reference immediately in gm_ledger_entries.",
        "risk_and_reality_checks": [
            "Do not spend capital on paid ads before closing first 3 buyers organically.",
            "Enforce human approval before sending external customer messages or invoices; monitor scope to avoid unbilled custom work.",
        ],
        "steps": [
            "1. Pick ONE high-pain deliverable you can fulfill in <4 hours (e.g., '24/7 WhatsApp + Google Maps Lead Audit & Setup' for Bengaluru clinics/PGs OR 'Automated CRM/Invoice Ops Audit' for remote agencies).",
            "2. Stand up a 1-page interactive proof demo + working UPI QR / Razorpay Payment Link (test with ₹1 first to confirm webhook logs `SETTLED`).",
            "3. Build 20 real, personalized 3-point diagnostic teardowns (showing exact revenue leaking today) using Antigravity research/browser agents.",
            "4. Manually review & send the 20 tailored audits (100% compliant, personalized, zero bulk spam) offering a ₹1,499 diagnostic pass or ₹9,999 zero-risk pilot.",
            "5. Deliver fast in <48 hours, record the settled bank/UPI reference in the SQLite Financial Ledger, collect 1 testimonial, and repeat daily.",
        ],
    }
