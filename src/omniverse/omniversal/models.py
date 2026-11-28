"""Typed immutable domain models for the Omniversal V100,000,000.0 stack."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any, Dict, Tuple


@dataclass(frozen=True)
class UniversityProfile:
    """Global university / research institute across Past, Present & Future."""

    rank: int
    institution_id: str
    name: str
    country: str
    region: str
    founded_year: int
    flagship_discipline: str
    past_breakthroughs: str
    present_research: str
    future_grand_challenges: str
    signature_paper_title: str
    signature_paper_year: int
    top_faculty_archetype: str
    scholarship_track: str
    linked_cosmos_ids: Tuple[int, ...]

    def to_dict(self) -> Dict[str, Any]:
        """Serialize to JSON-compatible dictionary."""
        return asdict(self)


@dataclass(frozen=True)
class ProblemSolutionSpec:
    """Canonical multi-domain problem paired with mathematical solution & links."""

    problem_id: str
    domain: str
    title: str
    problem_statement: str
    root_cause: str
    governing_equation: str
    verified_solution: str
    verification_metric: str
    linked_university_rank: int
    linked_cosmos_id: int
    linked_omega_id: str

    def to_dict(self) -> Dict[str, Any]:
        """Serialize to JSON-compatible dictionary."""
        return asdict(self)


@dataclass(frozen=True)
class OmegaProjectSpec:
    """Executable next-tier frontier project specification (`OMG-001`..`OMG-100`)."""

    project_id: str
    slug: str
    name: str
    track: str
    core_alignment: str
    governance_mode: str
    kernel_key: str
    algorithm: str
    metric_name: str
    invariant_name: str
    university_rank: int
    problem_id: str
    sla_ms: float

    def to_dict(self) -> Dict[str, Any]:
        """Serialize to JSON-compatible dictionary."""
        return asdict(self)
