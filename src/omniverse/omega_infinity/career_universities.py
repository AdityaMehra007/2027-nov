"""100 Global Career Tracks, 16-Role FDE/SDE Matrix, 16 Universities, BBA Eligibility Audit & 100-Pt Decision Engine."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any, ClassVar


@dataclass(frozen=True)
class CareerTrack:
    role_id: str
    category: str
    title: str
    median_india_lpa: str
    median_global_usd: str
    employee_comp_vs_founder_wealth_separated: bool = True

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class FdeSdeRoleSpec:
    role_id: str
    role: str
    core_focus: str
    primary_stack: str
    client_facing_pct: int
    compensation_band: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class UniversitySpec:
    program_code: str
    university: str
    country: str
    program_name: str
    requires_quant_cs_prereqs: bool
    min_cgpa_norm_10: float
    missing_for_bba_ib: tuple[str, ...]
    bridging_pathways: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


_CAREER_CATEGORIES: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("A_SOFTWARE_AND_SYSTEMS", (
        "Software Development Engineer", "Backend Distributed Systems Engineer", "Frontend Product Engineer",
        "Full-Stack TypeScript/Python Engineer", "Platform & DevOps SRE", "Cloud Infrastructure Architect",
        "Database & Storage Internals Engineer", "API & Developer Tooling Engineer", "Mobile Systems Engineer",
        "Embedded & Edge Firmware Engineer", "Compiler & Runtime Engineer", "Security & AppSec Engineer",
        "Network & Protocol Engineer", "Quality & Automation Systems Engineer", "Solutions Architect",
    )),
    ("B_AI_DATA_AND_FDE", (
        "Forward Deployed Engineer", "AI Engineer", "Applied LLM Systems Architect",
        "MLOps & Inference Infrastructure Engineer", "Data Engineer (Lakehouse/Iceberg)",
        "Analytics Engineer (dbt/SQL)", "Machine Learning Research Scientist", "Computer Vision / SAR Engineer",
        "RAG & Retrieval Systems Engineer", "AI Safety & Red-Team Evaluator", "Decision Scientist",
        "Business Intelligence Lead", "Agentic Workflow Architect", "Synthetic Data & Eval Engineer",
    )),
    ("C_QUANT_FINANCE_AND_IB", (
        "Quantitative Researcher", "Quantitative Developer (C++/Python)", "Financial Modeling & FP&A Analyst",
        "Corporate Finance & Treasury Manager", "Investment Banking Analyst", "Private Equity / VC Associate",
        "Risk & Basel III / VaR Analyst", "Derivatives Pricing Specialist", "Credit Underwriting Quant",
        "Algorithmic Execution Engineer", "FinOps & Cloud Unit-Economics Lead", "Revenue Operations (RevOps) Strategist",
        "M&A Integration Specialist", "Transfer Pricing & International Tax Analyst",
    )),
    ("D_PRODUCT_GROWTH_AND_OPS", (
        "Product Manager (B2B SaaS)", "Technical Product Manager (AI/API)", "Growth Product Manager",
        "Business Operations & Chief-of-Staff", "Supply Chain & Logistics Optimizer", "Program & Delivery Lead",
        "Pricing & Monetization Strategist", "Conversion Rate Optimization (CRO) Lead", "Customer Success Engineer",
        "Enterprise Technical Account Manager", "Partnership & Channel BD Manager", "GTM Systems Engineer",
        "Procurement & Vendor Intelligence Lead", "Marketplace Liquidity Analyst",
    )),
    ("E_CONSULTING_AND_ADVISORY", (
        "Management Consultant (Strategy)", "Tech & AI Transformation Consultant", "Supply Chain Advisory Specialist",
        "Financial Due Diligence Consultant", "GTM & Market Entry Strategist", "GCC Setup & Operations Advisor",
        "Fractional CFO / Unit Economics Advisor", "Compliance & DPDP/GDPR Privacy Lead", "Risk & Internal Audit Manager",
        "Pricing & Packaging Consultant", "Commercial Excellence Manager", "Turnaround & Working-Capital Advisor",
        "Cross-Border Trade & Export Advisor", "Operations Research Consultant",
    )),
    ("F_FOUNDER_AND_SOLO_OPERATOR", (
        "Micro-SaaS Solo Founder", "AI Automation Micro-Agency Founder", "Vertical B2B SaaS Founder",
        "Developer Tooling & Boilerplate Creator", "Programmatic SEO & Affiliate Publisher",
        "Productized Analytics Consultancy Owner", "Hyperlocal Digital Utility Operator", "B2B Newsletter & Media Founder",
        "API-as-a-Service Founder", "White-Label AI SaaS Wholesaler", "Technical EdTech Cohort Founder",
        "B2B Marketplace Founder", "Niche E-Commerce / Subscription Brand Owner", "Micro-Private-Equity Rollup Operator",
        "Enterprise AI Solutions Founder",
    )),
    ("G_FRONTIER_DEEPTECH_AND_POLICY", (
        "Geospatial & Earth Observation Analyst", "Robotics & Autonomous Systems Engineer", "Climate & Energy Grid Modeler",
        "Defense & Aerospace Telemetry Engineer", "Bioinformatics & Computational Sci Engineer",
        "Semiconductor Design & Verification Engineer", "Distributed Consensus & Cryptography Engineer",
        "Digital Public Infrastructure (DPI) Architect", "Sovereign Cloud & GovTech Strategist",
        "Space Operations & Orbital Analytics Lead", "Quantum Error-Correction Researcher",
        "Industrial Digital Twin Engineer", "Autonomous Supply-Chain Architect", "Global Macro Policy Researcher",
    )),
)

GLOBAL_CAREER_UNIVERSE_100: tuple[CareerTrack, ...] = tuple(
    CareerTrack(
        role_id=f"CAR-{idx:03d}",
        category=cat,
        title=title,
        median_india_lpa="₹12L – ₹65L+" if "Founder" not in title else "₹0 – ₹3 Cr+ (Founder draw separate from equity)",
        median_global_usd="$85k – $240k+" if "Founder" not in title else "Variable cash draw vs valuation",
        employee_comp_vs_founder_wealth_separated=True,
    )
    for idx, (cat, title) in enumerate(
        ((cat, t) for cat, titles in _CAREER_CATEGORIES for t in titles),
        start=1,
    )
)

FDE_VS_SDE_MATRIX_16: tuple[FdeSdeRoleSpec, ...] = (
    FdeSdeRoleSpec("R-01", "Forward Deployed Engineer", "Embedded customer problem-solving + production integration", "Python, SQL, APIs, React", 75, "₹28L–₹85L IN / $140k–$240k US"),
    FdeSdeRoleSpec("R-02", "Software Development Engineer", "Scalable core product & distributed backend/frontend code", "Python, Go, TS, Postgres", 15, "₹18L–₹75L IN / $120k–$210k US"),
    FdeSdeRoleSpec("R-03", "AI Engineer", "Agent workflows, RAG, eval harnesses & latency tuning", "Python, LLMs, Vector DBs", 35, "₹24L–₹80L IN / $135k–$230k US"),
    FdeSdeRoleSpec("R-04", "Quantitative Researcher", "Statistical alpha, backtesting & stochastic risk models", "Python, C++, Stats, Stochastic Calc", 10, "₹35L–₹1.5Cr IN / $180k–$450k US"),
    FdeSdeRoleSpec("R-05", "Solutions Architect", "Enterprise architecture, security & cloud integration blueprints", "AWS/GCP, K8s, IAM, VPC", 65, "₹30L–₹75L IN / $140k–$210k US"),
    FdeSdeRoleSpec("R-06", "Analytics Engineer", "Clean SQL transformations, semantic metrics & warehouse modeling", "SQL, dbt, Snowflake/BigQuery", 30, "₹16L–₹45L IN / $110k–$165k US"),
    FdeSdeRoleSpec("R-07", "Revenue Operations Analyst", "CRM pipelines, unit economics, attribution & pricing ops", "SQL, HubSpot/SFDC, Python", 50, "₹12L–₹36L IN / $95k–$155k US"),
    FdeSdeRoleSpec("R-08", "FP&A & FinOps Engineer", "3-statement variance, cloud spend optimization & cash forecasting", "Excel, SQL, Python, ERP", 40, "₹12L–₹40L IN / $100k–$160k US"),
    FdeSdeRoleSpec("R-09", "Platform / SRE Engineer", "Reliability, CI/CD, observability & incident automation", "Terraform, K8s, Prometheus", 15, "₹22L–₹65L IN / $130k–$200k US"),
    FdeSdeRoleSpec("R-10", "Technical Product Manager", "PRDs, roadmap trade-offs, developer DX & GTM monetization", "SQL, APIs, UX, Metrics", 60, "₹25L–₹70L IN / $140k–$215k US"),
    FdeSdeRoleSpec("R-11", "Security & AppSec Engineer", "RBAC, threat modeling, OWASP LLM hardening & audit compliance", "Python, IAM, SAST/DAST", 25, "₹22L–₹68L IN / $135k–$210k US"),
    FdeSdeRoleSpec("R-12", "Data / Lakehouse Engineer", "High-throughput ETL, Iceberg/Spark & streaming pipelines", "Spark, Kafka, Iceberg, SQL", 15, "₹20L–₹60L IN / $125k–$195k US"),
    FdeSdeRoleSpec("R-13", "MLOps Engineer", "Model serving, GPU routing, quantization & monitoring", "PyTorch, vLLM, Docker, K8s", 20, "₹24L–₹70L IN / $140k–$215k US"),
    FdeSdeRoleSpec("R-14", "Growth & Experimentation Eng", "A/B tests, SEO infrastructure & PLG activation funnels", "Next.js, SQL, Analytics", 30, "₹18L–₹55L IN / $120k–$185k US"),
    FdeSdeRoleSpec("R-15", "Enterprise Delivery Lead", "Multi-stakeholder POC execution & SLA accountability", "APIs, Project Ops, Contracts", 80, "₹22L–₹60L IN / $130k–$190k US"),
    FdeSdeRoleSpec("R-16", "Solo Founder / Tech Operator", "End-to-end offer, code, distribution, payment & support", "Full-Stack, AI, Sales, CFO", 70, "₹0 to ₹3.65Cr+/yr net profit"),
)

GLOBAL_UNIVERSITIES_16: tuple[UniversitySpec, ...] = (
    UniversitySpec("MS_CS", "Georgia Tech / UT Austin / Top Global CS", "USA / Global", "MS in Computer Science", True, 7.5, ("Linear Algebra", "Multivariable Calculus", "Data Structures & Algorithms", "Operating Systems"), ("Complete accredited math/CS bridge courses (e.g., Oakton/Harvard Ext/NPTEL)", "Build verifiable open-source systems & apply after 2+ yrs engineering work")),
    UniversitySpec("MS_CF", "Carnegie Mellon / NYU / Baruch", "USA", "MS Computational Finance / MFE", True, 8.2, ("Linear Algebra", "Stochastic Calculus", "Differential Equations", "C++ Programming"), ("Complete quantitative math certificate + CFA/FRM + strong GRE Quant >=168")),
    UniversitySpec("MS_BA", "MIT Sloan / UT Austin / NUS / Warwick", "USA / SG / UK", "MS Business Analytics (MSBA)", False, 6.8, ("Applied Statistics refresher",), ("Strong GMAT/GRE + verified SQL/Python/Excel portfolio (directly accessible for BBA)")),
    UniversitySpec("MBA_TOP", "IIM Bangalore / ISB / INSEAD / LBS", "India / EU / UK", "MBA / PGP (Post-Experience)", False, 7.0, ("CAT >=99% or GMAT >=700", "2-4 yrs work experience"), ("Accumulate 24-36 months high-impact GCC/founder metrics + GMAT Focus")),
    UniversitySpec("MFIN_UK", "LSE / Imperial / Oxford / HEC Paris", "UK / EU", "MSc Finance / Quantitative Management", True, 7.8, ("Econometrics", "Linear Algebra"), ("GMAT Focus >=685 + CFA Level I/II + audited financial modeling portfolio")),
    UniversitySpec("MS_AI", "Stanford / ETH Zurich / EPFL / IISc", "USA / CH / India", "MS Artificial Intelligence", True, 8.5, ("Linear Algebra", "Probability Theory", "Algorithms & Theory of Computation"), ("Formal CS bridge + peer-reviewed applied ML research")),
    UniversitySpec("PGP_IIMB_BA", "IIM Bangalore", "India", "MBA in Business Analytics", False, 7.0, ("CAT percentile",), ("Strong CAT score + 12-project analytics portfolio")),
    UniversitySpec("NUS_MTECH", "National University of Singapore (ISS)", "Singapore", "MTech Enterprise Business Analytics", False, 6.8, ("Coding aptitude test",), ("Pass NUS entrance technical test + 2 yrs analytics work")),
    UniversitySpec("TUM_MMT", "Technical University of Munich (TUM)", "Germany", "MSc Management & Technology", True, 7.2, ("Formal ECTS quantitative credits",), ("Verified quantitative coursework + German/English proof")),
    UniversitySpec("DELFT_MOT", "TU Delft", "Netherlands", "MSc Management of Technology", False, 7.0, ("Engineering/Tech system essay",), ("Strong BBA IB + documented software/tech systems portfolio")),
    UniversitySpec("MELB_BA", "University of Melbourne", "Australia", "Master of Business Analytics", False, 6.8, ("Intro Calculus & Stats",), ("Strong portfolio + analytical interview")),
    UniversitySpec("ROTMAN_MMA", "Rotman (University of Toronto)", "Canada", "Master of Management Analytics", False, 7.0, ("GMAT/GRE + Stats",), ("High quantitative test score + business analytics case work")),
    UniversitySpec("BITS_WILP", "BITS Pilani (WILP)", "India", "MTech Data Science & Engineering (Working)", True, 6.0, ("1 yr tech employment",), ("Join tech/analytics role in Bengaluru first, then enroll part-time")),
    UniversitySpec("IIITB_PGD", "IIIT Bangalore", "India", "Executive Post-Grad in ML & AI / Data Science", False, 5.5, (), ("Direct admission pathway for working grads seeking technical credibility")),
    UniversitySpec("IITM_BS", "IIT Madras", "India", "BS in Data Science & Applications (Online)", False, 5.5, ("Qualifier exam",), ("Open qualifier track granting rigorous IIT math + CS + ML credentials")),
    UniversitySpec("NUS_FIN", "NTU / SMU Singapore", "Singapore", "MSc Quantitative Finance / Applied Finance", True, 7.2, ("Linear Algebra", "Probability"), ("CFA Level I + GMAT + quant portfolio")),
)

EDUCATION_ALTERNATIVES_14: tuple[dict[str, str], ...] = (
    {"id": "EDU-01", "pathway": "IIT Madras BS in Data Science (Online)", "focus": "Accredited rigorous Math + Stats + CS + ML degree", "cost_band": "₹1L–₹3.5L total"},
    {"id": "EDU-02", "pathway": "IIIT Bangalore Executive PGD in AI/DS", "focus": "Bengaluru employer-recognized applied ML credential", "cost_band": "₹2L–₹3L"},
    {"id": "EDU-03", "pathway": "CFA Program (Level I -> III)", "focus": "Global Institutional Finance & Valuation Gold Standard", "cost_band": "₹1L–₹3L"},
    {"id": "EDU-04", "pathway": "FRM (GARP)", "focus": "Quantitative Risk, VaR, Basel III & Treasury Mastery", "cost_band": "₹80k–₹1.5L"},
    {"id": "EDU-05", "pathway": "Georgia Tech OMSCS (Post-Bridge)", "focus": "Top-10 US CS Master's at ~$7,000 total tuition", "cost_band": "₹6L total"},
    {"id": "EDU-06", "pathway": "MITx MicroMasters in Statistics & Data Science", "focus": "Probability, Stats & ML mathematical rigor", "cost_band": "₹1L"},
    {"id": "EDU-07", "pathway": "NPTEL / IISc Credit Certificates", "focus": "Linear Algebra, Optimization & Algorithms proctored exams", "cost_band": "₹1,000/exam"},
    {"id": "EDU-08", "pathway": "DeepLearning.AI + Full-Stack Production Labs", "focus": "LLM Evals, RAG, FastAPI, Docker deployed systems", "cost_band": "₹5k–₹30k"},
    {"id": "EDU-09", "pathway": "AWS / GCP Solutions Architect Associate", "focus": "Enterprise Cloud & GCC Infrastructure Certification", "cost_band": "₹12k–₹15k"},
    {"id": "EDU-10", "pathway": "Open-Source Maintainer Track (GitHub Proof)", "focus": "Real PRs, benchmarks & reproducible toolkits", "cost_band": "₹0"},
    {"id": "EDU-11", "pathway": "BBA -> Bengaluru GCC FinOps/RevOps Apprenticeship", "focus": "Paid domain mastery inside Fortune-500 teams", "cost_band": "Paid salary"},
    {"id": "EDU-12", "pathway": "Y Combinator Startup School / Buildspace Labs", "focus": "Customer discovery & rapid MVP shipping cadence", "cost_band": "₹0"},
    {"id": "EDU-13", "pathway": "NISM Series Certifications (Research/Derivatives)", "focus": "SEBI-compliant Indian financial markets knowledge", "cost_band": "₹1,500–₹5,000"},
    {"id": "EDU-14", "pathway": "Self-Directed 50-Project Systems Engineering Gauntlet", "focus": "PRJ-ENG-01..50 production systems with pytest proofs", "cost_band": "₹0"},
)


def audit_bba_university_eligibility(
    *,
    cgpa: float = 6.33,
    background: str = "BBA International Business",
) -> list[dict[str, Any]]:
    """Honest prerequisite & CGPA eligibility audit for BBA International Business graduates."""
    results: list[dict[str, Any]] = []
    for uni in GLOBAL_UNIVERSITIES_16:
        cgpa_ok = cgpa >= uni.min_cgpa_norm_10
        prereq_ok = not uni.requires_quant_cs_prereqs
        direct_eligible = cgpa_ok and prereq_ok
        results.append(
            {
                "program_code": uni.program_code,
                "university": uni.university,
                "country": uni.country,
                "program_name": uni.program_name,
                "applicant_background": background,
                "applicant_cgpa": cgpa,
                "min_cgpa_norm_10": uni.min_cgpa_norm_10,
                "direct_eligibility": direct_eligible,
                "missing_prerequisites": list(uni.missing_for_bba_ib),
                "bridging_pathways": list(uni.bridging_pathways),
            }
        )
    return results


class DecisionEngine100:
    """100-Point Weighted Career & Wealth Route Decision Engine (no arbitrary magic weights)."""

    WEIGHTS: ClassVar[dict[str, int]] = {
        "speed_to_cash": 20,
        "income_upside": 25,
        "capital_efficiency": 20,
        "downside_safety": 20,
        "skill_compounding": 15,
    }

    def evaluate_standard_routes(self) -> list[dict[str, Any]]:
        raw_routes = [
            ("ROUTE-1-DUAL-ENGINE", "Bengaluru FinOps/AI Role + Evening Global Micro-SaaS", {"speed_to_cash": 90, "income_upside": 92, "capital_efficiency": 95, "downside_safety": 92, "skill_compounding": 94}),
            ("ROUTE-2-GLOBAL-AGENCY", "Solo AI Automation Micro-Agency (USD Retainers)", {"speed_to_cash": 85, "income_upside": 94, "capital_efficiency": 94, "downside_safety": 72, "skill_compounding": 86}),
            ("ROUTE-3-REMOTE-US-OPS", "Direct Remote US/EU RevOps & Analytics Role", {"speed_to_cash": 78, "income_upside": 88, "capital_efficiency": 96, "downside_safety": 84, "skill_compounding": 85}),
            ("ROUTE-4-GCC-LADDER", "Bengaluru Tier-1 GCC Corporate Ladder + Index SIP", {"speed_to_cash": 88, "income_upside": 76, "capital_efficiency": 98, "downside_safety": 96, "skill_compounding": 82}),
            ("ROUTE-5-BRIDGED-MS", "Work 2 Yrs + Math/CS Bridge -> Global MSBA/OMSCS", {"speed_to_cash": 60, "income_upside": 86, "capital_efficiency": 64, "downside_safety": 80, "skill_compounding": 92}),
        ]
        scored: list[dict[str, Any]] = []
        for rid, title, dims in raw_routes:
            total = sum((dims[k] * self.WEIGHTS[k]) / 100.0 for k in self.WEIGHTS)
            scored.append(
                {
                    "route_id": rid,
                    "title": title,
                    "weights_used": dict(self.WEIGHTS),
                    "dimension_scores": dims,
                    "total_score_100": round(total, 2),
                }
            )
        scored.sort(key=lambda x: x["total_score_100"], reverse=True)
        return scored

    def summarize_recommendations(self, routes: list[dict[str, Any]]) -> dict[str, Any]:
        safest = max(routes, key=lambda r: r["dimension_scores"]["downside_safety"])
        upside = max(routes, key=lambda r: r["dimension_scores"]["income_upside"])
        balanced = max(routes, key=lambda r: r["total_score_100"])
        return {
            "safest_route": safest,
            "highest_upside_route": upside,
            "balanced_route": balanced,
        }
