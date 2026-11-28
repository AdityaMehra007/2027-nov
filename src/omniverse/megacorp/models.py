"""Domain models for Sovereign Megacorp-OS (Top-1,000, Governments, Markets & Investors)."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, Tuple


@dataclass(frozen=True)
class CompanyHorizon:
    """Past-Present-Future intelligence profile of a Top-1,000 global company."""

    rank: int
    company_name: str
    sector: str
    region: str
    era_origin: str
    monetization_mechanism: str
    gross_margin_pct: float
    moat_type: str
    has_built_past: str
    is_building_present: str
    will_build_future: str
    megacorp_play: str

    def to_dict(self) -> Dict[str, Any]:
        """Serialize company horizon profile cleanly."""
        return {
            "rank": self.rank,
            "company_name": self.company_name,
            "sector": self.sector,
            "region": self.region,
            "era_origin": self.era_origin,
            "monetization_mechanism": self.monetization_mechanism,
            "gross_margin_pct": self.gross_margin_pct,
            "moat_type": self.moat_type,
            "has_built_past": self.has_built_past,
            "is_building_present": self.is_building_present,
            "will_build_future": self.will_build_future,
            "megacorp_play": self.megacorp_play,
        }


@dataclass(frozen=True)
class JurisdictionSpec:
    """Regulatory, corporate tax, AI governance, and capital rule set per jurisdiction."""

    code: str
    name: str
    corporate_tax_pct: float
    regulatory_bodies: Tuple[str, ...]
    data_privacy_law: str
    ai_governance_law: str
    financial_compliance: Tuple[str, ...]
    cross_border_rule: str


@dataclass(frozen=True)
class WealthArchetype:
    """Global monetization & capital compounding model archetype."""

    code: str
    name: str
    revenue_mechanism: str
    typical_gross_margin_pct: float
    working_capital_cycle: str
    compounding_moat: str
    target_roic_pct: float


@dataclass(frozen=True)
class InvestorProfile:
    """Investor / Shark Tank / Institutional Capital evaluator profile."""

    investor_id: str
    name: str
    archetype: str
    typical_check_usd: str
    target_return_profile: str
    focus_metrics: Tuple[str, ...]
    deal_style: str


@dataclass
class MegacorpSnapshot:
    """Sealed snapshot of Sovereign Megacorp-OS state."""

    company_name: str
    vision: str
    mission: str
    sha256_seal: str
    payload: Dict[str, Any] = field(default_factory=dict)
