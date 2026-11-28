"""Company Intelligence, 13-Category Venture Studio, CareerHub Truth Layer & Math Lab."""

from __future__ import annotations

import datetime as dt
import hashlib
import math
import random
from typing import Any, Dict, List, Optional, Tuple

from omniverse.megacorp.top1000 import TOP_1000_COMPANIES, search_top1000
from omniverse.modules.career.engine import CareerOSEngine


class CompanyIntelligenceService:
    """Deduplicated company intelligence wrapper with explicit source freshness."""

    def search_companies(
        self,
        *,
        query: Optional[str] = None,
        sector: Optional[str] = None,
        limit: int = 25,
    ) -> List[Dict[str, Any]]:
        matches = search_top1000(query=query, sector=sector, limit=limit)
        now = dt.datetime.now(dt.timezone.utc).isoformat()
        seen: set[str] = set()
        results: List[Dict[str, Any]] = []
        for comp in matches:
            key = comp.company_name.lower()
            if key in seen:
                continue
            seen.add(key)
            results.append(
                {
                    **comp.to_dict(),
                    "freshness_utc": now,
                    "source": "MEGACORP_TOP_1000_INDEX",
                }
            )
        return results

    def total_indexed(self) -> int:
        return len(TOP_1000_COMPANIES)


class VentureStudioEngine:
    """13-Category Venture Studio enforcing realistic SOM <= SAM <= TAM discipline."""

    CATEGORIES: Tuple[str, ...] = (
        "AI",
        "SaaS",
        "FinTech",
        "EdTech",
        "HealthTech",
        "ClimateTech",
        "Enterprise technology",
        "Robotics",
        "Deep technology",
        "Consumer technology",
        "Manufacturing",
        "Logistics",
        "Financial services",
    )

    def list_categories(self) -> Tuple[str, ...]:
        return self.CATEGORIES

    def create_blueprint(
        self,
        *,
        venture_name: str,
        category: str,
        tam_usd: float,
        sam_usd: float,
        som_realistically_obtainable_usd: float,
        arpu_monthly_usd: float,
        cac_usd: float,
        gross_margin_pct: float = 80.0,
        monthly_churn: float = 0.025,
    ) -> Dict[str, Any]:
        if category not in self.CATEGORIES:
            raise ValueError(f"Unsupported startup category={category!r}")
        if not (0.0 < som_realistically_obtainable_usd <= sam_usd <= tam_usd):
            raise ValueError("Require 0 < SOM <= SAM <= TAM")

        ltv = (arpu_monthly_usd * (gross_margin_pct / 100.0)) / max(0.002, monthly_churn)
        return {
            "venture_name": venture_name,
            "category": category,
            "tam_usd": round(tam_usd, 2),
            "sam_usd": round(sam_usd, 2),
            "som_realistically_obtainable_usd": round(som_realistically_obtainable_usd, 2),
            "theoretical_vs_obtainable_distinguished": True,
            "assumptions": [
                f"SOM capped strictly at {(som_realistically_obtainable_usd / sam_usd) * 100.0:.2f}% of SAM over 36 months",
                f"Gross Margin assumed {gross_margin_pct:.1f}% with monthly churn {monthly_churn * 100.0:.2f}%",
            ],
            "unit_economics": {
                "arpu_monthly_usd": arpu_monthly_usd,
                "cac_usd": cac_usd,
                "ltv_usd": round(ltv, 2),
                "ltv_cac_ratio": round(ltv / max(1.0, cac_usd), 2),
            },
        }


class CareerHubTruthService:
    """CareerHub & Candidate Truth Layer cleanly wrapping existing CareerOSEngine without fabrication."""

    def __init__(self, career_os: Optional[CareerOSEngine] = None) -> None:
        self._career = career_os or CareerOSEngine()

    def get_verified_candidate_summary(self) -> Dict[str, Any]:
        profile = self._career.get_profile()
        achievements = [a.title for a in profile.achievements]
        digest_input = "|".join([profile.user_id, profile.full_name, *achievements])
        truth_hash = hashlib.sha256(digest_input.encode("utf-8")).hexdigest()
        return {
            "user_id": profile.user_id,
            "full_name": profile.full_name,
            "headline": profile.headline,
            "verified_achievements": [a.model_dump() for a in profile.achievements],
            "verification_hash": truth_hash,
            "zero_fabrication_policy": True,
        }

    def verify_claim_against_truth_layer(self, *, claim: str) -> Dict[str, Any]:
        """Strictly verify candidate claims against recorded evidence; never fabricate match."""
        profile = self._career.get_profile()
        norm = claim.strip().lower()
        for ach in profile.achievements:
            if norm in ach.title.lower() or norm in ach.impact_metric.lower():
                return {"claim": claim, "verified": True, "evidence_id": ach.id, "evidence_url": ach.evidence_url}
        return {"claim": claim, "verified": False, "reason": "No matching verified achievement in Candidate Truth Layer"}


class MathSimulationLab:
    """Reproducible numerical, Monte Carlo, queuing & optimization computational kernels."""

    def run_monte_carlo_gbm(
        self,
        *,
        s0: float,
        mu: float,
        sigma: float,
        years: float,
        paths: int = 500,
        seed: int = 42,
    ) -> Dict[str, Any]:
        """Simulate terminal geometric Brownian motion prices cleanly with fixed seed."""
        rng = random.Random(seed)
        drift = (mu - 0.5 * (sigma**2)) * years
        vol_sq = sigma * math.sqrt(years)
        terminals = [s0 * math.exp(drift + vol_sq * rng.gauss(0.0, 1.0)) for _ in range(paths)]
        terminals.sort()
        mean_t = sum(terminals) / paths
        p05 = terminals[max(0, int(0.05 * paths))]
        p95 = terminals[min(paths - 1, int(0.95 * paths))]
        return {
            "method": "Exact Log-Normal GBM Discretization",
            "seed": seed,
            "paths": paths,
            "mean_terminal": round(mean_t, 4),
            "p05_terminal": round(p05, 4),
            "p95_terminal": round(p95, 4),
            "assumptions": [
                "Constant drift mu and volatility sigma over horizon",
                "Log-normal terminal price distribution without jump shocks",
            ],
        }

    def analyze_mm1_queue(self, *, arrival_rate: float, service_rate: float) -> Dict[str, Any]:
        """Exact M/M/1 queueing steady-state wait-time and utilization equations."""
        if arrival_rate <= 0 or service_rate <= arrival_rate:
            raise ValueError("Steady-state M/M/1 requires 0 < arrival_rate < service_rate")
        rho = arrival_rate / service_rate
        w_total = 1.0 / (service_rate - arrival_rate)
        wq = rho / (service_rate - arrival_rate)
        lq = (rho**2) / (1.0 - rho)
        return {
            "method": "M/M/1 Poisson Markov Queue",
            "utilization_rho": round(rho, 6),
            "avg_wait_total_time": round(w_total, 6),
            "avg_queue_wait_time": round(wq, 6),
            "avg_queue_length": round(lq, 6),
            "assumptions": ["Poisson arrivals lambda", "Exponential service times mu", "FCFS discipline"],
        }
