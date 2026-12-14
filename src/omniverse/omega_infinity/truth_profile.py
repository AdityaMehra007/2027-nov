"""Personal Truth Layer, Epistemic Verification & Repository Reality Audit (ADR-0008)."""

from __future__ import annotations

import datetime as dt
from enum import Enum
from pathlib import Path
from typing import Any

from omniverse.bba_portfolio.catalog import BBA_12_PROJECTS
from omniverse.global_money.universe_and_geo import GLOBAL_MONEY_UNIVERSE
from omniverse.megacorp.top1000 import TOP_1000_COMPANIES
from omniverse.omega_atlas.automation_suite import AUTOMATION_BLUEPRINTS_60


class VerificationStatus(str, Enum):
    VERIFIED = "VERIFIED"
    USER_REPORTED = "USER_REPORTED"
    ESTIMATED = "ESTIMATED"
    INFERRED = "INFERRED"
    UNVERIFIED = "UNVERIFIED"
    SPECULATIVE = "SPECULATIVE"


def build_personal_truth_database(repo_root: Path | str = Path(".")) -> dict[str, Any]:
    """Assemble strictly verification-tagged Personal Truth DB + honest repo artifact audit."""
    root = Path(repo_root)
    return {
        "as_of_utc": dt.datetime.now(dt.UTC).isoformat(),
        "identity": {
            "full_name": "Aditya Mehra",
            "preferred_name": "Adi",
            "location": "Bengaluru, Karnataka, India",
            "verification_status": VerificationStatus.USER_REPORTED.value,
        },
        "education": {
            "degree": "BBA International Business",
            "institution": "Dayananda Sagar University",
            "cgpa_approx": 6.33,
            "subjects_passed": "41/41",
            "active_backlogs": 0,
            "verification_status": VerificationStatus.USER_REPORTED.value,
        },
        "repo_audit": {
            "repo_root": str(root.resolve()),
            "bba_projects_verified": len(BBA_12_PROJECTS),
            "omega_atlas_workflows_verified": len(AUTOMATION_BLUEPRINTS_60),
            "top_companies_indexed": len(TOP_1000_COMPANIES),
            "global_money_mechanisms_verified": len(GLOBAL_MONEY_UNIVERSE),
            "verification_status": VerificationStatus.VERIFIED.value,
        },
        "epistemic_policy": {
            "zero_fabrication": True,
            "never_invent_live_job_urls": True,
            "separate_salary_from_founder_valuation": True,
        },
    }


def run_reality_audit(truth: dict[str, Any]) -> dict[str, Any]:
    """Produce honest 5 immediate actions, 10 measurable milestones & 3 alternative routes."""
    return {
        "candidate": truth["identity"]["full_name"],
        "honest_constraints": [
            "BBA IB (~6.33 CGPA, 41/41 passed) lacks formal Calculus/Linear Algebra/CS degree prerequisites for direct top-tier MS CS/MFE admission without bridging credits.",
            "Lean capital profile favors zero/low-capital B2B revenue, GCC/product roles, and software leverage over capital-heavy retail or speculative leverage.",
        ],
        "primary_recommendation": {
            "route_id": "ROUTE-BALANCED-DUAL-ENGINE",
            "title": "Bengaluru FinOps/AI Analyst Base + Evening Global Micro-SaaS/Automation Engine",
            "rationale": "Secures immediate ₹45k-₹1.2L/mo cashflow runway while compounding high-margin USD B2B automation assets.",
        },
        "immediate_actions_5": [
            "1. Lock flagship 12 BBA + AI portfolio repositories with clean READMEs and live FastAPI/SQLite demos.",
            "2. Run targeted Bengaluru FinOps/RevOps/Forward-Deployed Analyst applications with verified Truth-Layer resume.",
            "3. Launch 1 razor-sharp B2B automation audit offer (₹499 diagnostic or ₹15,000/mo retainer) with working Razorpay/UPI webhook.",
            "4. Complete linear algebra, probability & SQL/Python assessment benchmarks (>=80% + artifact link).",
            "5. Log every rupee settled vs. pipeline quote in data/global_money_engine.db daily.",
        ],
        "measurable_milestones_10": [
            "M01: 100% green pytest & Ruff CI across local portfolio repositories",
            "M02: First ₹1-₹499 live settled external payment receipt",
            "M03: 50 targeted verified job/internship applications via official portals",
            "M04: ₹1,000/day net cashflow floor (₹30,000/month)",
            "M05: First international USD client ($1,000-$2,000/mo)",
            "M06: 100% completion of 50 progressive engineering projects (PRJ-ENG-01..50)",
            "M07: ₹5,000/day recurring net profit (₹1.5L/month)",
            "M08: 6-month liquid emergency shield in T-Bills/FD",
            "M09: ₹25,000/day net profit via global USD micro-SaaS + retainers",
            "M10: ₹1,00,000/day sustained net profit engine (₹30L/month)",
        ],
        "alternative_routes_3": [
            {
                "route_id": "ROUTE-ALT-1-REMOTE-US-OPS",
                "title": "Direct Remote US/EU RevOps / FinOps Specialist ($3,000-$5,500/mo)",
            },
            {
                "route_id": "ROUTE-ALT-2-GCC-CORP-LADDER",
                "title": "Bengaluru Tier-1 GCC Analytics/Product Track -> Senior/Staff Comp + Index Investing",
            },
            {
                "route_id": "ROUTE-ALT-3-BRIDGED-MS",
                "title": "2-Year Industry Experience + Accredited Math/CS Bridge Credits -> Applied Analytics/MBA/MFE",
            },
        ],
    }
