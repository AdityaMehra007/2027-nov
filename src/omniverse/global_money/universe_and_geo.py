"""All 6 Global Income Universes (74 Mechanisms) & 3 Geographical Market Profiles (Bengaluru, India, Global)."""

from __future__ import annotations

from typing import Any

from omniverse.global_money.models import (
    GeographyMarketProfile,
    GeoMarket,
    IncomeUniverse,
    MoneyMechanism,
)


def _m(
    mid: str,
    univ: IncomeUniverse,
    name: str,
    who_pays: str,
    what: str,
    value: str,
    rail: str,
    cap: str,
    margin: str,
    auto: int,
) -> MoneyMechanism:
    return MoneyMechanism(
        mechanism_id=mid,
        universe=univ,
        name=name,
        who_pays=who_pays,
        what_is_sold=what,
        value_created=value,
        how_money_reaches_owner=rail,
        startup_capital_band_inr=cap,
        gross_margin_band_pct=margin,
        automation_potential_pct=auto,
        is_speculative_guaranteed=False,
    )


_UNIVERSE_SPECS: tuple[tuple[IncomeUniverse, str, str, str, str, str, str, str, int], ...] = (
    # A. Employment & Professional Income (10)
    (IncomeUniverse.A_EMPLOYMENT, "Entry-Level Corporate Analyst (BBA/Ops)", "Indian Corporates / MNCs", "Monthly analytical & ops output", "Structured reporting & execution", "Monthly payroll NEFT/IMPS", "₹0", "100% salary", 15),
    (IncomeUniverse.A_EMPLOYMENT, "MNC & Global Capability Center (GCC) Role", "Fortune-500 GCCs (Bengaluru)", "Engineering / Product / FinOps capacity", "Global platform reliability & speed", "Monthly payroll + RSU/bonus", "₹0", "100% salary", 20),
    (IncomeUniverse.A_EMPLOYMENT, "Investment Banking / Corporate Finance / FP&A", "Banks, PE/VC, Corporates", "Financial modeling & M&A execution", "Capital allocation accuracy", "Salary + annual bonus", "₹0", "100% salary", 25),
    (IncomeUniverse.A_EMPLOYMENT, "Software, Data & Applied AI Engineering", "Tech Companies & Startups", "Production software & AI pipelines", "Scalable product velocity", "Payroll + equity", "₹0", "100% salary", 35),
    (IncomeUniverse.A_EMPLOYMENT, "Business Operations & Revenue Ops Management", "Scaleups & SaaS Firms", "CRM/pipeline & SOP optimization", "Conversion & retention lift", "Payroll + KPI bonus", "₹0", "100% salary", 30),
    (IncomeUniverse.A_EMPLOYMENT, "B2B Enterprise Sales / Business Development", "SaaS & Services Firms", "Closed B2B contracts", "Net-new ARR acquisition", "Base + commission %", "₹0", "100% comp", 20),
    (IncomeUniverse.A_EMPLOYMENT, "Remote International Full-Time Employment", "US/UK/EU/SG Employers via EOR", "Remote product/ops/eng work", "40–60% talent cost arbitrage", "Monthly USD/EUR EOR wire", "₹0–₹15,000", "95% net", 30),
    (IncomeUniverse.A_EMPLOYMENT, "Management Consulting & Strategy Specialist", "Consulting Firms & Enterprises", "Market entry & turnaround advisory", "Executive decision certainty", "Salary + performance bonus", "₹0", "100% salary", 20),
    (IncomeUniverse.A_EMPLOYMENT, "Executive & VP Leadership Roles", "Mid-Market & Enterprise Firms", "P&L ownership & org scaling", "Compounded EBITDA & ARR", "Salary + bonus + ESOP", "₹0", "100% comp", 10),
    (IncomeUniverse.A_EMPLOYMENT, "Independent Fixed-Term Contractor", "Global & Domestic Tech Teams", "Sprint deliverables / daily rate", "Zero-overhead specialist speed", "Bi-weekly SWIFT/ACH/NEFT", "₹0–₹10,000", "90–95%", 35),
    # B. Freelancing & Services (12)
    (IncomeUniverse.B_FREELANCING, "Fractional Business & Operations Consulting", "SMB & D2C Founders", "SOPs, unit economics & margin audits", "Lower burn & faster payback", "Retainer invoice (UPI/Wire)", "₹0–₹5,000", "85–95%", 45),
    (IncomeUniverse.B_FREELANCING, "AI Workflow & Agent Automation Services", "Agencies, Clinics, Logistics, SaaS", "n8n/Python/API lead & ops bots", "10–40 hrs/week labor saved", "Setup + monthly retainer", "₹0–₹10,000", "75–90%", 80),
    (IncomeUniverse.B_FREELANCING, "Full-Stack Software & Web App Development", "Startups & Local Businesses", "FastAPI/Next.js MVPs & portals", "Time-to-market acceleration", "Milestone escrow / Stripe", "₹0–₹10,000", "75–90%", 55),
    (IncomeUniverse.B_FREELANCING, "Performance Digital Marketing & CRO", "D2C Brands & Clinics", "Paid ads, funnels & landing pages", "Lower CAC & higher ROAS", "Retainer + % ad spend", "₹0–₹5,000", "70–85%", 50),
    (IncomeUniverse.B_FREELANCING, "Short-Form Video Editing & Content Systems", "Creators & B2B Founders", "Reels, YouTube edits & distribution", "Organic attention & leads", "Monthly content retainer", "₹0–₹15,000", "65–85%", 45),
    (IncomeUniverse.B_FREELANCING, "Brand Identity, UI/UX & Conversion Design", "SaaS & Consumer Brands", "Figma systems & pitch decks", "Higher perceived trust & conversion", "Project fee / retainer", "₹0–₹5,000", "80–90%", 40),
    (IncomeUniverse.B_FREELANCING, "Market Research, Financial & Data Analytics", "Consultancies, VCs, Founders", "SQL/Excel models & competitive briefs", "Grounded strategic clarity", "Per-report / retainer", "₹0–₹5,000", "85–95%", 70),
    (IncomeUniverse.B_FREELANCING, "Bookkeeping, Reconciliation & FinOps Support", "US/India SMBs & E-commerce", "Clean P&L, GST prep, invoice chase", "Audit readiness & cash visibility", "Monthly subscription fee", "₹0–₹5,000", "75–90%", 75),
    (IncomeUniverse.B_FREELANCING, "Executive Virtual Assistance & Inbox Ops", "Founders & VPs", "Calendar, travel, CRM & research ops", "Executive hours reclaimed", "Monthly retainer", "₹0–₹3,000", "80–90%", 50),
    (IncomeUniverse.B_FREELANCING, "Managed BPO / Back-Office SLA Desk", "Logistics, Insurance, Ecom", "Ticket triage, KYC & catalog ops", "Lower unit support cost", "Per-seat / SLA contract", "₹15,000–₹1L", "45–65%", 65),
    (IncomeUniverse.B_FREELANCING, "Specialized Tech & GTM Recruitment", "Startups & GCCs", "Pre-vetted candidate placements", "Faster key hires", "8%–15% annual CTC fee", "₹0–₹10,000", "80–95%", 55),
    (IncomeUniverse.B_FREELANCING, "Proof-First B2B Lead Generation & Outbound", "B2B Agencies & SaaS", "Enriched leads & booked qualified calls", "Predictable pipeline flow", "Retainer + per-meeting fee", "₹5,000–₹20,000", "70–85%", 80),
    # C. Businesses & Entrepreneurship (18)
    (IncomeUniverse.C_BUSINESSES, "B2B Vertical Micro-SaaS", "Niche SMBs & Teams", "Cloud workflow subscription", "Recurring time/cost reduction", "Razorpay AutoPay / Stripe / MoR", "₹5,000–₹50,000", "75–85%", 90),
    (IncomeUniverse.C_BUSINESSES, "AI Agents & Vertical Copilot Products", "Support, Sales & Finance Teams", "Autonomous ticket/doc/lead agents", "24/7 sub-minute SLA resolution", "Seat + usage credit billing", "₹10,000–₹1L", "65–78%", 88),
    (IncomeUniverse.C_BUSINESSES, "Productized AI Automation Agency", "High-LTV SMBs & Mid-Market", "Turnkey automation deployment", "Immediate labor ROI", "Upfront setup + MRR", "₹10,000–₹30,000", "65–80%", 75),
    (IncomeUniverse.C_BUSINESSES, "Specialized IT & Cloud Engineering Firm", "Mid-Market & GCCs", "Data, cloud migration & API builds", "Modernized reliable systems", "T&M / fixed-scope SOW", "₹25,000–₹2L", "45–65%", 50),
    (IncomeUniverse.C_BUSINESSES, "B2B Managed Services & Compliance Ops", "Enterprises & Healthcare/FinTech", "Audit, SOC2/DPDP & SLA management", "Regulatory safety", "Annual SLA retainers", "₹25,000–₹2L", "55–70%", 60),
    (IncomeUniverse.C_BUSINESSES, "Niche E-Commerce Storefront", "Targeted Online Consumers", "Curated high-margin physical SKUs", "Convenience & curation", "UPI / COD / Card settlement", "₹50,000–₹3L", "35–55%", 70),
    (IncomeUniverse.C_BUSINESSES, "Consumer D2C Brand", "Repeat Urban Buyers", "Consumable / high-LTV branded goods", "Brand trust & repeat replenishment", "Razorpay / Shopify / Marketplace", "₹2L–₹15L", "45–65%", 65),
    (IncomeUniverse.C_BUSINESSES, "Contract / Niche Manufacturing", "B2B Buyers & Distributors", "Custom physical components / packaging", "Supply chain reliability", "B2B PO + bank RTGS/NEFT", "₹5L–₹50L", "20–38%", 40),
    (IncomeUniverse.C_BUSINESSES, "B2B Distribution & Wholesale Trade", "Retailers & Kiranas", "Fast-moving bulk inventory", "Working capital & delivery speed", "Invoice RTGS / credit terms", "₹3L–₹25L", "8–18%", 45),
    (IncomeUniverse.C_BUSINESSES, "Specialty Retail & Cloud Kitchen / Cafe", "Urban Footfall & Delivery Apps", "High-frequency F&B / convenience", "Taste, speed & location density", "UPI QR / POS / Swiggy/Zomato", "₹5L–₹25L", "45–65%", 35),
    (IncomeUniverse.C_BUSINESSES, "Vocational & Corporate Upskilling Academy", "Professionals & Enterprises", "Cohort & certification programs", "Measurable skill & salary uplift", "UPI / EMI / Corporate PO", "₹15,000–₹1L", "70–85%", 65),
    (IncomeUniverse.C_BUSINESSES, "Diagnostic / Specialty Healthcare Clinic", "Urban Patients", "High-trust medical / dental / skin care", "Clinical outcomes & convenience", "UPI / Card / Insurance TPA", "₹10L–₹50L", "45–65%", 30),
    (IncomeUniverse.C_BUSINESSES, "Hyperlocal B2B Logistics & Fleet Ops", "E-commerce & Cloud Kitchens", "Last-mile scheduled delivery SLA", "On-time fulfillment", "Per-parcel / monthly contract", "₹3L–₹20L", "15–30%", 55),
    (IncomeUniverse.C_BUSINESSES, "Boutique Accounting / Legal / Advisory Practice", "Founders & MSMEs", "Tax, FEMA, GST & corporate structuring", "Compliance peace of mind", "Annual retainer + filing fees", "₹25,000–₹2L", "60–80%", 55),
    (IncomeUniverse.C_BUSINESSES, "Two-Sided Niche B2B Marketplace", "Buyers & Verified Vendors", "Matched transaction liquidity", "Lower search & trust friction", "1%–12% transaction take-rate", "₹50,000–₹5L", "65–85%", 80),
    (IncomeUniverse.C_BUSINESSES, "Hyperlocal Digital Utility & Radar Passes", "Urban Relocators & Job Seekers", "Verified zero-brokerage alerts / passes", "Saves ₹30k–₹80k brokerage", "Instant UPI QR micro-passes", "₹5,000–₹25,000", "85–95%", 92),
    (IncomeUniverse.C_BUSINESSES, "Subscription Box / Consumable Replenishment", "Urban Households & Pet/Coffee Owners", "Monthly curated auto-ship boxes", "Habitual predictability", "AutoPay / Card subscriptions", "₹50,000–₹3L", "40–60%", 70),
    (IncomeUniverse.C_BUSINESSES, "Software IP & Commercial Dataset Licensing", "Enterprises & AI Labs", "Licensed datasets, SDKs & models", "Proprietary accuracy edge", "Annual enterprise license wire", "₹25,000–₹3L", "85–95%", 90),
    # D. Internet & Digital Income (12)
    (IncomeUniverse.D_INTERNET_DIGITAL, "High-Intent B2B YouTube & Media Channel", "Brands & Direct SaaS Buyers", "Tutorials, teardowns & product demos", "Trust at infinite zero-marginal scale", "AdSense + sponsors + product funnel", "₹0–₹25,000", "80–95%", 65),
    (IncomeUniverse.D_INTERNET_DIGITAL, "Programmatic SEO & SaaS Affiliate Hubs", "SaaS Vendors & Search Users", "Comparison pages & interactive tools", "Qualified high-intent referrals", "20%–40% recurring affiliate payouts", "₹2,000–₹15,000", "85–95%", 92),
    (IncomeUniverse.D_INTERNET_DIGITAL, "B2B Newsletter & Sponsored Intelligence", "Tech/Finance Vendors", "Targeted weekly executive briefings", "Curated high-LTV reader attention", "Sponsorship bookings + paid tier", "₹0–₹10,000", "85–95%", 75),
    (IncomeUniverse.D_INTERNET_DIGITAL, "Paid Niche Operator Community", "Founders, Engineers & Analysts", "Peer network, playbooks & job boards", "Compounded career/deal access", "Monthly/annual membership", "₹5,000–₹20,000", "80–92%", 75),
    (IncomeUniverse.D_INTERNET_DIGITAL, "Self-Paced Cohort & Technical Courses", "Students & Mid-Career Pros", "Structured video + project labs", "Faster skill mastery", "Stripe / Razorpay / Gumroad", "₹5,000–₹30,000", "85–95%", 85),
    (IncomeUniverse.D_INTERNET_DIGITAL, "Developer Boilerplates, n8n Packs & Notion Systems", "Indie Hackers & Agencies", "Ready-to-deploy code & workflow kits", "Saves 40–100 engineering hours", "Lemon Squeezy / Gumroad / Stripe", "₹0–₹5,000", "92–98%", 95),
    (IncomeUniverse.D_INTERNET_DIGITAL, "API-as-a-Service & Metered Micro-Endpoints", "Developers & Apps", "PDF/OCR/Enrichment/Tax API calls", "Drop-in reliability", "Stripe metered billing / credits", "₹5,000–₹30,000", "70–85%", 95),
    (IncomeUniverse.D_INTERNET_DIGITAL, "Sponsorship & Creator Partnership Agency", "B2B DevTools & Fintechs", "Matched creator campaigns", "Authentic customer acquisition", "15%–25% campaign fee", "₹0–₹10,000", "75–90%", 60),
    (IncomeUniverse.D_INTERNET_DIGITAL, "High-RPM Niche Content & Calculator Sites", "Ad Networks & Lead Buyers", "Financial/tax/career web calculators", "Instant utility answers", "Display ads + lead referrals", "₹2,000–₹15,000", "85–95%", 90),
    (IncomeUniverse.D_INTERNET_DIGITAL, "Digital Plugin & Marketplace Extensions", "Platform Ecosystems", "Native paid workflow plugins", "Built-in marketplace discovery", "Platform app-store payouts", "₹5,000–₹25,000", "75–85%", 90),
    (IncomeUniverse.D_INTERNET_DIGITAL, "B2B Lead Magnet -> Paid Audit Funnel", "Global SMBs", "Free diagnostic grading -> paid fix", "Zero-friction proof of value", "Automated checkout conversion", "₹2,000–₹15,000", "80–90%", 88),
    (IncomeUniverse.D_INTERNET_DIGITAL, "Paid Research Dossiers & Industry Benchmarks", "Executives & Investors", "Deep structured market reports", "Boardroom-grade intelligence", "Direct invoice / checkout", "₹0–₹10,000", "90–95%", 80),
    # E. Asset-Based & Investment Income (10)
    (IncomeUniverse.E_ASSET_INVESTMENTS, "Sovereign T-Bills, G-Secs & Liquid Mutual Funds", "RBI / Sovereign Issuers", "Short-term risk-free liquidity", "Capital preservation + ~6.5–7.2% yield", "Quarterly/maturity bank credit", "₹1L–₹50 Cr+", "95%+", 98),
    (IncomeUniverse.E_ASSET_INVESTMENTS, "Investment-Grade Corporate Bonds & Debt Funds", "AAA/AA Corporate Borrowers", "Fixed coupon debt capital", "Predictable 7.5%–9.5% coupon", "Coupon credit to bank", "₹1L–₹25 Cr+", "95%+", 95),
    (IncomeUniverse.E_ASSET_INVESTMENTS, "High-Yield Bank FDs & Treasury Sweeps", "Scheduled Commercial Banks", "Term cash deposits", "Safety + ~6.5%–8.0% interest", "Monthly/quarterly bank payout", "₹50,000–₹50 Cr+", "98%+", 99),
    (IncomeUniverse.E_ASSET_INVESTMENTS, "Dividend-Paying Blue-Chip Equity Portfolio", "Cash-Rich Public Corporates", "Long-term equity capital", "1.5%–4% dividend + appreciation", "Direct bank dividend credit", "₹5L–₹50 Cr+", "98%+", 95),
    (IncomeUniverse.E_ASSET_INVESTMENTS, "Residential Rental Property (Bengaluru Clusters)", "Urban Tech Tenants", "Furnished 1/2/3 BHK housing", "3%–4.5% rental yield + appreciation", "Monthly UPI/NEFT rent", "₹50L–₹3 Cr+", "70–80%", 75),
    (IncomeUniverse.E_ASSET_INVESTMENTS, "Commercial Grade-A Office / Warehouse Leasing", "GCCs, Logistics & Retail", "Long-lease commercial carpet area", "7%–9.5% gross yield + escalations", "Monthly commercial lease wire", "₹1 Cr–₹25 Cr+", "75–85%", 80),
    (IncomeUniverse.E_ASSET_INVESTMENTS, "Listed REITs & InvITs (Fractional Commercial)", "SEBI-Regulated Trust Portfolios", "Liquid fractional real-estate units", "6%–8.5% quarterly distributions", "Demat linked bank credit", "₹10,000–₹10 Cr+", "95%+", 98),
    (IncomeUniverse.E_ASSET_INVESTMENTS, "Broad-Market Index Funds & ETFs (Nifty 50 / S&P 500)", "Global Equity Markets", "Diversified long-horizon capital", "Historical 10%–13% nominal CAGR", "Long-term compounding / SWP", "₹5,000–₹50 Cr+", "98%+", 98),
    (IncomeUniverse.E_ASSET_INVESTMENTS, "Intellectual Property, Patent & Book Royalties", "Publishers & Commercial Licensees", "Reusable creative/technical IP", "Long-tail passive licensing", "Quarterly royalty wire", "₹0–₹50,000", "95%+", 95),
    (IncomeUniverse.E_ASSET_INVESTMENTS, "Minority Cash-Flow Equity Stakes in Private Businesses", "Profitable Operating Founders", "Capital + growth advisory", "Profit-share distributions", "Quarterly dividend distributions", "₹5L–₹5 Cr+", "90%+", 85),
    # F. Advanced Business Models (12)
    (IncomeUniverse.F_ADVANCED_MODELS, "SaaS / IP Revenue-Sharing Partnerships", "Distribution Partners & Platforms", "Joint software + audience distribution", "Zero upfront CAC expansion", "Automated split settlement", "₹10,000–₹50,000", "70–85%", 85),
    (IncomeUniverse.F_ADVANCED_MODELS, "Enterprise Software & Brand Licensing", "Regional Operators & Corporates", "Turnkey tech stack rights", "Rapid scaling without ops headcount", "Annual license + royalty", "₹25,000–₹2L", "85–95%", 85),
    (IncomeUniverse.F_ADVANCED_MODELS, "Standardized SOP Business Franchising", "Local Franchise Owners", "Proven brand, supply & playbook", "Capital-light footprint growth", "Franchise fee + % royalty", "₹2L–₹10L", "60–80%", 70),
    (IncomeUniverse.F_ADVANCED_MODELS, "White-Label AI & SaaS Agencies", "Marketing & Dev Agencies", "Invisible fulfillment engine", "Sell once to 1 agency = 20 end clients", "Wholesale monthly billing", "₹15,000–₹50,000", "65–80%", 82),
    (IncomeUniverse.F_ADVANCED_MODELS, "Private-Label High-Repeat B2B/D2C Goods", "Contract Manufacturers -> Market", "Branded vetted physical formulas", "Higher margin than generic retail", "Marketplace & direct D2C", "₹1L–₹10L", "45–65%", 65),
    (IncomeUniverse.F_ADVANCED_MODELS, "Exclusive Regional Distribution Agreements", "Global SaaS/Hardware Vendors", "India/APAC sales & localized support", "Guaranteed territory margin", "Margin spread / channel commission", "₹50,000–₹5L", "25–45%", 55),
    (IncomeUniverse.F_ADVANCED_MODELS, "Strategic Channel & Embedded Fintech Partnerships", "Banks, ERPs & POS Networks", "Embedded workflow add-ons", "Instant access to 10k–100k merchants", "Per-active-merchant rev share", "₹25,000–₹2L", "75–88%", 85),
    (IncomeUniverse.F_ADVANCED_MODELS, "Multi-Year B2B Enterprise Procurement Contracts", "Fortune-500 GCCs & Corporates", "Mission-critical SLA software", "High NRR (>110%) & predictable cash", "Quarterly/annual corporate PO", "₹50,000–₹5L", "70–82%", 65),
    (IncomeUniverse.F_ADVANCED_MODELS, "Developer Platform & Ecosystem App-Store Economics", "Third-Party Builders & Merchants", "Core APIs + extension marketplace", "Compounding network effects", "15%–30% platform rev share", "₹1L–₹10L", "75–85%", 88),
    (IncomeUniverse.F_ADVANCED_MODELS, "Managed B2B Clearing & Escrow Take-Rate Network", "Cross-Border Buyers & Suppliers", "Verified milestone & compliance rail", "Trust + faster settlement", "0.5%–2.5% transaction fee", "₹1L–₹10L", "65–80%", 85),
    (IncomeUniverse.F_ADVANCED_MODELS, "Portfolio Roll-Up of Micro-SaaS Assets", "Acquiring Sub-Scale Founders", "Fix distribution & churn on proven apps", "Immediate cashflow + multiple expansion", "Existing Stripe/MoR MRR streams", "₹5L–₹1 Cr+", "75–85%", 85),
    (IncomeUniverse.F_ADVANCED_MODELS, "Cash-Flow-Positive SMB Acquisition & AI Modernization", "Retiring Traditional Owners", "Inject AI ops & digital booking into steady SMBs", "20%–40% EBITDA expansion post-AI", "Monthly operating cash distributions", "₹10L–₹2 Cr+", "30–55%", 65),
)

GLOBAL_MONEY_UNIVERSE: tuple[MoneyMechanism, ...] = tuple(
    _m(f"MECH-{idx:02d}", *spec) for idx, spec in enumerate(_UNIVERSE_SPECS, start=1)
)


GEOGRAPHY_PROFILES: dict[GeoMarket, GeographyMarketProfile] = {
    GeoMarket.BENGALURU: GeographyMarketProfile(
        market=GeoMarket.BENGALURU,
        title="Level A: Bengaluru, Karnataka (Silicon Valley of India)",
        currency="INR",
        countries=("India",),
        neighborhood_or_hub_clusters=(
            "Indiranagar",
            "Koramangala",
            "HSR Layout",
            "Whitefield",
            "Outer Ring Road",
            "Electronic City",
            "Manyata Tech Park",
            "CBD / MG Road",
        ),
        demand_drivers=(
            "57 unicorns & 200+ soonicorns driving fast B2B tooling adoption",
            "Fortune-500 GCCs across ORR, Whitefield & Manyata buying FinOps & AI pilots",
            "Dense commercial SMB clusters (clinics, gyms, salons, cafes, PGs) needing lead capture",
            "2.5M+ urban tech workforce paying for zero-brokerage housing, upskilling & productivity tools",
        ),
        typical_b2b_ticket_range="₹7,999–₹25,000/mo (SMBs) · ₹5L–₹35L/pilot (GCC Enterprise)",
        solo_daily_profit_ceiling_inr="₹25,000–₹2,00,000/day",
        payment_rails=("NPCI UPI / AutoPay", "Razorpay Domestic", "NEFT / IMPS / RTGS"),
        notes="Highest domestic SaaS/tech purchasing power in India alongside 10-month rental deposit locks.",
    ),
    GeoMarket.INDIA: GeographyMarketProfile(
        market=GeoMarket.INDIA,
        title="Level B: Pan-India Digital & MSME Economy",
        currency="INR",
        countries=("India",),
        neighborhood_or_hub_clusters=(
            "Bengaluru",
            "Mumbai / Navi Mumbai",
            "Delhi NCR",
            "Hyderabad",
            "Pune",
            "Chennai",
            "Ahmedabad / Surat / Jaipur",
        ),
        demand_drivers=(
            "NPCI UPI clearing ~820M+ txns/day (~₹1.02–1.04 lakh Cr/day) with zero-MDR band <= ₹2,000",
            "6.3 crore+ MSMEs adopting GST billing, WhatsApp commerce & automated ops",
            "Digital economy (~10% of GDP targeting 20%) favoring high-volume SaaS & vertical tooling",
        ),
        typical_b2b_ticket_range="₹199–₹1,499/mo (Micro-SaaS) · ₹5,000–₹50,000/mo (MSME B2B)",
        solo_daily_profit_ceiling_inr="₹10,000–₹5,00,000/day",
        payment_rails=("NPCI UPI / UPI AutoPay", "Razorpay", "Cashfree", "NEFT/RTGS"),
        notes="Domestic pricing requires either high volume or tight vertical B2B ROI.",
    ),
    GeoMarket.GLOBAL: GeographyMarketProfile(
        market=GeoMarket.GLOBAL,
        title="Level C: Global Export & Multi-Currency Markets (11 Countries)",
        currency="USD / EUR / GBP / AED / SGD",
        countries=(
            "United States",
            "United Kingdom",
            "European Union",
            "UAE",
            "Singapore",
            "Australia",
            "Canada",
            "Japan",
            "South Korea",
            "China",
            "India",
        ),
        neighborhood_or_hub_clusters=(
            "US (SF / NYC / Austin / Remote)",
            "London / UK",
            "EU (Berlin / Amsterdam / Dublin)",
            "Dubai / Abu Dhabi (UAE)",
            "Singapore",
            "Sydney / Toronto / Tokyo / Seoul / Shanghai",
        ),
        demand_drivers=(
            "USD/EUR/GBP buyers pay 5x–15x Indian rates ($49–$499/mo SaaS; $1,500–$5,000/mo retainers)",
            "Indian software/service exports qualify for 0% GST under LUT + Sec 44ADA / 115BAA",
            "Living in Bengaluru while billing USD creates 75%–85% personal savings leverage",
        ),
        typical_b2b_ticket_range="$29–$299/mo (SaaS) · $1,500–$10,000/mo (AI/Ops Retainers)",
        solo_daily_profit_ceiling_inr="₹1,00,000–₹10,00,000+/day",
        payment_rails=("Lemon Squeezy / Paddle (MoR)", "Stripe Export", "Razorpay Export", "SWIFT/ACH"),
        notes="Fastest mathematical path to ₹1,00,000/day ($1,081/day) net profit from a Bengaluru laptop.",
    ),
}

GLOBAL_COUNTRY_COMPARISONS: tuple[dict[str, Any], ...] = (
    {"country": "United States", "currency": "USD", "fx_inr": 92.50, "avg_b2b_saas_arpu_usd": 79, "remote_eng_daily_usd": 450, "ppp_multiplier_vs_india": 3.4},
    {"country": "United Kingdom", "currency": "GBP", "fx_inr": 117.00, "avg_b2b_saas_arpu_usd": 69, "remote_eng_daily_usd": 380, "ppp_multiplier_vs_india": 3.7},
    {"country": "European Union", "currency": "EUR", "fx_inr": 98.50, "avg_b2b_saas_arpu_usd": 59, "remote_eng_daily_usd": 350, "ppp_multiplier_vs_india": 3.2},
    {"country": "UAE", "currency": "AED", "fx_inr": 25.18, "avg_b2b_saas_arpu_usd": 99, "remote_eng_daily_usd": 400, "ppp_multiplier_vs_india": 2.4},
    {"country": "Singapore", "currency": "SGD", "fx_inr": 68.80, "avg_b2b_saas_arpu_usd": 89, "remote_eng_daily_usd": 420, "ppp_multiplier_vs_india": 2.9},
    {"country": "Australia", "currency": "AUD", "fx_inr": 60.20, "avg_b2b_saas_arpu_usd": 69, "remote_eng_daily_usd": 380, "ppp_multiplier_vs_india": 3.1},
    {"country": "Canada", "currency": "CAD", "fx_inr": 65.80, "avg_b2b_saas_arpu_usd": 59, "remote_eng_daily_usd": 360, "ppp_multiplier_vs_india": 3.0},
    {"country": "Japan", "currency": "JPY", "fx_inr": 0.61, "avg_b2b_saas_arpu_usd": 49, "remote_eng_daily_usd": 320, "ppp_multiplier_vs_india": 2.6},
    {"country": "South Korea", "currency": "KRW", "fx_inr": 0.066, "avg_b2b_saas_arpu_usd": 45, "remote_eng_daily_usd": 310, "ppp_multiplier_vs_india": 2.3},
    {"country": "China", "currency": "CNY", "fx_inr": 12.75, "avg_b2b_saas_arpu_usd": 29, "remote_eng_daily_usd": 280, "ppp_multiplier_vs_india": 1.8},
    {"country": "India", "currency": "INR", "fx_inr": 1.00, "avg_b2b_saas_arpu_usd": 12, "remote_eng_daily_usd": 85, "ppp_multiplier_vs_india": 1.0},
)


class GlobalMoneyMapEngine:
    """Explore all 6 global income universes, 74 mechanisms, 3 geo markets & 11 country comparisons."""

    def list_mechanisms(self, universe: IncomeUniverse | None = None) -> list[MoneyMechanism]:
        if universe is None:
            return list(GLOBAL_MONEY_UNIVERSE)
        return [m for m in GLOBAL_MONEY_UNIVERSE if m.universe == universe]

    def list_geographies(self) -> list[GeographyMarketProfile]:
        return list(GEOGRAPHY_PROFILES.values())

    def get_geography(self, market: GeoMarket) -> GeographyMarketProfile:
        return GEOGRAPHY_PROFILES[market]

    def list_global_country_comparisons(self) -> list[dict[str, Any]]:
        return [dict(c) for c in GLOBAL_COUNTRY_COMPARISONS]


def get_universe_summary() -> dict[str, Any]:
    """Return mechanism counts grouped across all 6 Income Universes."""
    by_universe: dict[str, int] = {}
    for m in GLOBAL_MONEY_UNIVERSE:
        by_universe[m.universe.value] = by_universe.get(m.universe.value, 0) + 1
    return {
        "total_mechanisms": len(GLOBAL_MONEY_UNIVERSE),
        "universes_count": len(by_universe),
        "by_universe": by_universe,
        "geographies": [g.value for g in GeoMarket],
    }
