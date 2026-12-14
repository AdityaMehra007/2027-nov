"""20 Departments, 74 Curriculum Subjects, 50 Engineering Projects, 30Y Wealth Math & SQLite Mastery Store."""

from __future__ import annotations

import datetime as dt
from pathlib import Path
from typing import Any

from omniverse.omega_atlas.verified_sql import open_sqlite

DEPARTMENTS_20: tuple[str, ...] = (
    "OMEGA CORE",
    "RISK & AUDIT",
    "PERSONAL TRUTH LAYER",
    "GLOBAL CAREER INTELLIGENCE",
    "FDE & APPLIED AI SYSTEMS",
    "SOFTWARE ENGINEERING FACTORY",
    "QUANTITATIVE FINANCE & VAR",
    "BENGALURU GCC & CORRIDOR OPS",
    "GLOBAL MONEY ENGINE (₹1->₹1L)",
    "REVENUE & B2B MICRO-AGENCY",
    "MICRO-SAAS & PLG LAB",
    "PROGRAMMATIC SEO & GROWTH",
    "PAYMENT CLEARING & SETTLEMENT",
    "TAX, GST & FEMA COMPLIANCE",
    "UNIVERSITY & BRIDGE ACADEMY",
    "SKILL MASTERY & ASSESSMENTS",
    "FUTURE TECH RADAR (2030-2050)",
    "AUTOMATION & N8N ORCHESTRATOR",
    "SECURITY GOVERNOR & HITL",
    "EXECUTIVE WEEKLY COACH",
)

LEARNING_CURRICULUM_74: tuple[dict[str, str], ...] = tuple(
    {"subject_id": f"SUB-{i:02d}", "domain": dom, "title": title}
    for i, (dom, title) in enumerate(
        (
            ("CS", "Python Clean Architecture & Typing"), ("CS", "Data Structures & Algorithms I"), ("CS", "Data Structures & Algorithms II"),
            ("CS", "SQL Relational Modeling & Indexing"), ("CS", "SQLite WAL & ACID Transactions"), ("CS", "PostgreSQL Performance & RLS"),
            ("CS", "FastAPI Async REST & Pydantic"), ("CS", "System Design & Distributed Queues"), ("CS", "Caching, Redis & Rate Limiting"),
            ("CS", "Docker & Compose Packaging"), ("CS", "GitHub Actions CI/CD & Testing"), ("CS", "Pytest Red-Green-Refactor TDD"),
            ("CS", "Playwright Browser QA & E2E"), ("CS", "Ruff, Mypy & AST Code Hygiene"), ("CS", "HTML/CSS/Tailwind Conversion UI"),
            ("CS", "TypeScript & React State Flows"), ("CS", "Next.js App Router & SEO"), ("CS", "Webhooks & HMAC-SHA256 Auth"),
            ("MATH", "Linear Algebra for ML"), ("MATH", "Multivariable Calculus"), ("MATH", "Probability & Bayes Theorem"),
            ("MATH", "Inferential Statistics & A/B Tests"), ("MATH", "Time-Series & Forecasting"), ("MATH", "Optimization & Linear Programming"),
            ("MATH", "Markov Chains & M/M/1 Queueing"), ("MATH", "Stochastic Calculus & GBM"), ("MATH", "Information Theory & Entropy"),
            ("AI", "Prompt Engineering & Structured Outputs"), ("AI", "Hybrid Lexical + Vector RAG"), ("AI", "LLM Evals & Golden Datasets"),
            ("AI", "OWASP LLM Top 10 Red-Teaming"), ("AI", "Multi-Agent Orchestration & DAGs"), ("AI", "Antigravity Subagents & Workflows"),
            ("AI", "Tool Calling & Schema Validation"), ("AI", "Voice & WhatsApp AI Concierges"), ("AI", "Document OCR & Extraction"),
            ("FIN", "3-Statement Accounting & Variance"), ("FIN", "DCF Intrinsic Valuation"), ("FIN", "Working Capital & Cash Conversion Cycle"),
            ("FIN", "Unit Economics: LTV, CAC & Payback"), ("FIN", "SaaS Metrics: MRR, ARR, NRR, Churn"), ("FIN", "Monte Carlo Value-at-Risk (VaR)"),
            ("FIN", "Fixed Income, Duration & Convexity"), ("FIN", "Black-Scholes & Option Greeks"), ("FIN", "Credit Risk Scorecards & PD/LGD"),
            ("FIN", "India FY26-27 New Tax & Sec 87A"), ("FIN", "Section 44ADA & 115BAA Structuring"), ("FIN", "GST Thresholds & 0% Export LUT"),
            ("FIN", "UPI/Razorpay/Stripe/MoR Fees"), ("FIN", "PPP & Global Currency Arbitrage"), ("FIN", "Treasury & Asset Allocation"),
            ("BIZ", "B2B Offer Creation & Value Framing"), ("BIZ", "Proof-First Diagnostic Audits"), ("BIZ", "B2B Cold Outreach & Compliance"),
            ("BIZ", "Enterprise GCC Pilot Contracts"), ("BIZ", "Pricing & Tiered Packaging"), ("BIZ", "Churn Prevention & Smart Dunning"),
            ("BIZ", "Programmatic SEO & Schema Markup"), ("BIZ", "Affiliate & Partner Channels"), ("BIZ", "RFM & Customer Lifetime Value"),
            ("BIZ", "EOQ Inventory & Supply Ops"), ("BIZ", "FEMA & Cross-Border Export Docs"), ("BIZ", "Vendor SLA & BrandOps Audits"),
            ("OPS", "n8n Workflow Automation Design"), ("OPS", "Dead-Letter Queues & Idempotency"), ("OPS", "Crash Checkpointing & Replay"),
            ("OPS", "Zero-Trust RBAC & Tenant Isolation"), ("OPS", "DPDP, GDPR & SOC2 Fundamentals"), ("OPS", "Executive Memos & Storytelling"),
            ("OPS", "STAR Behavioral & Case Interviews"), ("OPS", "Guesstimates & Fermi Math"), ("OPS", "Time Blocking & Deep Work"),
            ("OPS", "Personal Net-Worth & Risk Shield"), ("OPS", "Negotiation & Compensation Math"),
        ),
        start=1,
    )
)

ENGINEERING_PROJECTS_50: tuple[dict[str, str], ...] = tuple(
    {
        "project_id": f"PRJ-ENG-{i:02d}",
        "title": title,
        "tier": "FOUNDATION" if i <= 15 else ("PRODUCTION" if i <= 35 else "FRONTIER"),
    }
    for i, title in enumerate(
        (
            "CLI Financial Calculator", "SQLite Personal Ledger", "FastAPI Health & Auth Service", "UPI QR Deep Link Generator",
            "HMAC Webhook Verifier", "India Tax & 44ADA Engine", "Bengaluru Cluster COL Analyzer", "CSV/Excel Variance Reporter",
            "AST Code Hygiene Scanner", "Rate-Limited API Gateway", "B2B ROI Calculator Micro-App", "Zero-Brokerage Listing Filter",
            "SMB Growth Kit Generator", "Automated Pytest Harness", "Static pSEO Page Compiler", "Dockerized n8n Runner",
            "Hybrid Lexical+Vector RAG", "Read-Only AST Text-to-SQL", "Crash-Resumable Agent Kernel", "Multi-Tenant RBAC Plane",
            "SaaS Subscription & Dunning Engine", "Invoice OCR Extraction API", "Competitor Pricing Diff Monitor", "Playwright Checkout Monitor",
            "Monte Carlo GBM Risk Lab", "M/M/1 Queue Deep-Work Scheduler", "Enterprise GCC Pilot Generator", "DPDP Compliance Scorer",
            "ISO 20022 pacs.008 Parser", "NPCI UPI Mesh Simulator", "RFM Customer Segmentation Engine", "EOQ Working Capital Forecaster",
            "Credit Underwriting Scorecard", "Marketing Attribution Simulator", "Brand Sentiment VoC Pipeline", "Fulfillment Bottleneck Analyzer",
            "Cross-Border Settlement Ledger", "Multi-Currency Arbitrage Scanner", "Satellite SAR Flood Detector", "WGS84 Climate Hazard Indexer",
            "PBFT 4-Phase Consensus Engine", "Semantic Prompt Cache Gateway", "OWASP Red-Team Eval Harness", "Candidate Truth SHA-256 Layer",
            "100-Point Decision Engine", "30-Year Inflation-Adj Wealth Lab", "Antigravity Sidecar Cron Builder", "MCP Tool Server Provider",
            "Full-Stack Financial Cockpit", "Autonomous Revenue & Build OS (PRJ-ENG-50)",
        ),
        start=1,
    )
)

STARTUP_VERTICALS_17: tuple[str, ...] = (
    "Applied AI Agents", "B2B Vertical SaaS", "FinTech & Payments", "RevOps & Sales Tech",
    "FinOps & Tax Automation", "DevTools & Observability", "EdTech & Upskilling", "HealthTech Clinics",
    "Logistics & Supply Chain", "ClimateTech & Resilience", "PropTech Zero-Brokerage", "Cybersecurity & AppSec",
    "LegalTech & Compliance", "E-Commerce Enablement", "Creator Monetization", "HRTech & Talent Truth", "Industrial Robotics",
)

FUTURE_RADAR_2030_2050: tuple[str, ...] = (
    "Autonomous Multi-Agent Enterprise Ops", "Domain-Specific Reasoning Models", "Real-Time Cross-Border Instant Rails",
    "AI-Native Vertical Operating Systems", "Edge & On-Device Private Inference", "Programmable Compliance & RegTech",
    "Synthetic Verification & Digital Provenance", "Orbital Earth Observation & Climate Risk", "Autonomous Micro-Logistics Fleets",
    "Humanoid & Industrial Dexterity", "Solid-State Energy Storage", "Grid-Scale Clean Power Orchestration",
    "Computational Biology & Personalized Care", "Photonic & Custom AI Silicon", "Formal Verification of AI Code",
    "Zero-Knowledge Privacy Identity", "Continuous Autonomous Software Refactoring", "Personal Sovereign AI CFOs",
)

AUXILIARY_SYSTEMS_12: tuple[str, ...] = (
    "Air-Gapped Security Governor", "PendingActionsQueue", "Candidate Truth SHA-256 Verifier",
    "Double-Entry Cash vs Pipeline Ledger", "DLQ & Replay Recovery Engine", "AST Read-Only SQL Firewall",
    "Untrusted Input Sanitizer", "OmniRoute Cost-Aware Model Switcher", "100-Case Deterministic Eval Gate",
    "Antigravity Sidecar Cron Scheduler", "HMAC Signed Trace Replay", "Weekly Brutally Honest Coach",
)

RESUME_VERSIONS_7: tuple[str, ...] = (
    "CV-1: Forward Deployed Analyst / Solutions Associate",
    "CV-2: Business & Revenue Operations (RevOps) Specialist",
    "CV-3: FinOps, FP&A & Commercial Analytics Analyst",
    "CV-4: AI Workflow & Automation Implementation Engineer",
    "CV-5: Product & Growth Operations Analyst",
    "CV-6: Global Remote Ops & Data Specialist",
    "CV-7: Founding Operations & Systems Builder",
)


class WealthArchitectureEngine:
    """30-Year Compounding Wealth Engine (Conservative/Base/Optimistic & Inflation-Adjusted)."""

    def simulate_horizons(
        self,
        *,
        monthly_income_inr: float,
        monthly_expense_inr: float,
        inflation_rate: float = 0.06,
    ) -> dict[str, dict[str, Any]]:
        monthly_surplus = max(0.0, monthly_income_inr - monthly_expense_inr)
        horizons = {"1_year": 1, "3_years": 3, "5_years": 5, "10_years": 10, "20_years": 20, "30_years": 30}
        rates = {"conservative": 0.075, "base": 0.115, "optimistic": 0.155}

        def _fv(pmt: float, annual_r: float, yrs: int) -> float:
            r = annual_r / 12.0
            n = yrs * 12
            if r <= 0:
                return pmt * n
            return pmt * (((1.0 + r) ** n - 1.0) / r)

        out: dict[str, dict[str, Any]] = {}
        for key, yrs in horizons.items():
            cons = _fv(monthly_surplus, rates["conservative"], yrs)
            base = _fv(monthly_surplus, rates["base"], yrs)
            opt = _fv(monthly_surplus, rates["optimistic"], yrs)
            real_base = base / ((1.0 + inflation_rate) ** yrs)
            out[key] = {
                "years": yrs,
                "monthly_invested_surplus_inr": round(monthly_surplus, 2),
                "conservative_nominal_inr": round(cons, 2),
                "base_nominal_inr": round(base, 2),
                "optimistic_nominal_inr": round(opt, 2),
                "base_real_inflation_adj_inr": round(real_base, 2),
                "hypothetical_projection_not_guaranteed": True,
            }
        return out


class OmegaInfinityStore:
    """SQLite persistence enforcing skill mastery gates and zero-fabricated-URL job radar."""

    def __init__(self, db_path: Path | str = Path("data/omega_infinity.db")) -> None:
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()

    def _init_schema(self) -> None:
        with open_sqlite(self.db_path) as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS engineering_projects (
                    project_id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    tier TEXT NOT NULL,
                    status TEXT NOT NULL DEFAULT 'PLANNED'
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS skill_progress (
                    skill_name TEXT PRIMARY KEY,
                    completed_reading INTEGER NOT NULL DEFAULT 0,
                    assessment_score REAL NOT NULL DEFAULT 0.0,
                    project_artifact_url TEXT,
                    status TEXT NOT NULL DEFAULT 'IN_PROGRESS',
                    updated_at_utc TEXT NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS job_radar (
                    job_id TEXT PRIMARY KEY,
                    company TEXT NOT NULL,
                    role_title TEXT NOT NULL,
                    city TEXT NOT NULL,
                    verification_status TEXT NOT NULL,
                    official_url TEXT NOT NULL
                )
                """
            )

    def seed_defaults(self) -> None:
        with open_sqlite(self.db_path) as conn:
            for p in ENGINEERING_PROJECTS_50:
                conn.execute(
                    "INSERT OR IGNORE INTO engineering_projects (project_id, title, tier, status) VALUES (?, ?, ?, ?)",
                    (p["project_id"], p["title"], p["tier"], "READY"),
                )
            sample_jobs = [
                ("JOB-BLR-01", "Bengaluru Tier-1 GCC Cohort", "Business & FinOps Analyst", "Bengaluru", "PENDING_PORTAL_LOOKUP", "REQUIRES_LIVE_OFFICIAL_PORTAL_LOOKUP"),
                ("JOB-BLR-02", "Bengaluru Unicorn Tech Cohort", "Revenue Operations & SQL Analyst", "Bengaluru", "PENDING_PORTAL_LOOKUP", "REQUIRES_LIVE_OFFICIAL_PORTAL_LOOKUP"),
                ("JOB-GLB-01", "Global Remote SaaS Cohort", "Forward Deployed Solutions Associate", "Remote", "PENDING_PORTAL_LOOKUP", "REQUIRES_LIVE_OFFICIAL_PORTAL_LOOKUP"),
            ]
            for j in sample_jobs:
                conn.execute(
                    "INSERT OR IGNORE INTO job_radar (job_id, company, role_title, city, verification_status, official_url) VALUES (?, ?, ?, ?, ?, ?)",
                    j,
                )

    def update_skill_progress(
        self,
        skill_name: str,
        *,
        completed_reading: bool,
        assessment_score: float,
        project_artifact_url: str | None,
    ) -> dict[str, Any]:
        """Strictly require reading + >=80% assessment + real artifact URL before marking MASTERED."""
        mastered = bool(completed_reading and assessment_score >= 80.0 and project_artifact_url and project_artifact_url.strip())
        status = "MASTERED" if mastered else ("ASSESSED_NEEDS_ARTIFACT" if assessment_score >= 80.0 else "IN_PROGRESS")
        now = dt.datetime.now(dt.UTC).isoformat()
        with open_sqlite(self.db_path) as conn:
            conn.execute(
                """
                INSERT INTO skill_progress (skill_name, completed_reading, assessment_score, project_artifact_url, status, updated_at_utc)
                VALUES (?, ?, ?, ?, ?, ?)
                ON CONFLICT(skill_name) DO UPDATE SET
                    completed_reading=excluded.completed_reading,
                    assessment_score=excluded.assessment_score,
                    project_artifact_url=excluded.project_artifact_url,
                    status=excluded.status,
                    updated_at_utc=excluded.updated_at_utc
                """,
                (skill_name, 1 if completed_reading else 0, float(assessment_score), project_artifact_url, status, now),
            )
        return {
            "skill_name": skill_name,
            "completed_reading": completed_reading,
            "assessment_score": assessment_score,
            "project_artifact_url": project_artifact_url,
            "status": status,
        }

    def list_job_radar(self) -> list[dict[str, Any]]:
        self.seed_defaults()
        with open_sqlite(self.db_path) as conn:
            rows = conn.execute("SELECT * FROM job_radar ORDER BY job_id").fetchall()
        return [dict(r) for r in rows]
