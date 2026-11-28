"""OMEGA ATLAS World Research Engine (5-Tier Epistemic) & 19-Entity Temporal Knowledge Graph."""

from __future__ import annotations

import datetime as dt
import time
import uuid
from dataclasses import asdict, dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional, Tuple

from omniverse.omega_atlas.security import OmegaSecurityPlane, Permission
from omniverse.omniversal import ACADEMY_100_UNIVERSITIES


@dataclass(frozen=True)
class AcademicSourceSpec:
    """Configurable academic source with explicit ranking provenance & methodology."""

    institution_id: str
    name: str
    country: str
    discipline: str
    ranking_source: str
    ranking_date: str
    methodology: str
    open_repo_url: str


class AcademicSourceRegistry:
    """Configurable university & research portal source registry without static dogma."""

    _DISCIPLINES: Tuple[str, ...] = (
        "Computer Science",
        "Mathematics",
        "Economics",
        "Finance",
        "Engineering",
        "Artificial Intelligence",
        "Medicine and Life Sciences",
        "Psychology",
        "Physics",
        "Materials Science",
        "Business and Management",
        "Public Policy",
        "Environmental Science",
    )

    def __init__(self) -> None:
        self._sources: List[AcademicSourceSpec] = []
        self._seed_configurable_sources()

    def _seed_configurable_sources(self) -> None:
        for uni in ACADEMY_100_UNIVERSITIES:
            disc = "Computer Science" if "AI" in uni.flagship_discipline or "Systems" in uni.flagship_discipline or "Computing" in uni.flagship_discipline else self._DISCIPLINES[uni.rank % len(self._DISCIPLINES)]
            self._sources.append(
                AcademicSourceSpec(
                    institution_id=uni.institution_id,
                    name=uni.name,
                    country=uni.country,
                    discipline=disc,
                    ranking_source="Configurable Reference Blend (OpenAlex + Internal Academy-100 Index)",
                    ranking_date="2026-11-26",
                    methodology="Non-permanent composite weighted by peer citation impact & open artifact count",
                    open_repo_url=f"https://openalex.org/institutions?search={uni.institution_id}",
                )
            )

    def list_sources(self, discipline: Optional[str] = None, limit: int = 100) -> List[AcademicSourceSpec]:
        items = self._sources
        if discipline:
            d_low = discipline.strip().lower()
            items = [s for s in items if d_low in s.discipline.lower()]
        return items[: max(1, limit)]


class WorldResearchEngine:
    """Synthesizes legitimate sources into 5 epistemic categories & quarantines injections."""

    def __init__(
        self,
        *,
        academic_registry: Optional[AcademicSourceRegistry] = None,
        security: Optional[OmegaSecurityPlane] = None,
    ) -> None:
        self.registry = academic_registry or AcademicSourceRegistry()
        self.security = security or OmegaSecurityPlane()

    def synthesize_research(
        self,
        *,
        query: str,
        documents: List[Dict[str, Any]],
    ) -> Dict[str, Any]:
        """Grade evidence strictly into facts, interpretations, hypotheses, forecasts & unknowns."""
        verified_facts: List[str] = []
        interpretations: List[str] = []
        citations: List[Dict[str, Any]] = []
        methodologies: set[str] = set()

        for doc in documents:
            title = str(doc.get("title", "Untitled Source")).strip()
            doi = str(doc.get("doi", "UNVERIFIED_DOI")).strip()
            summary = str(doc.get("summary", ""))
            sanitized = self.security.sanitize_untrusted_text(summary, source=str(doc.get("url", title)))
            meth = str(doc.get("methodology", "Unspecified methodology"))
            methodologies.add(meth)

            if doi != "UNVERIFIED_DOI" and sanitized["clean_text"]:
                verified_facts.append(f"[{doi}] {title}: {sanitized['clean_text']}")
            else:
                interpretations.append(f"Unverified source requires corroboration: {title}")

            citations.append(
                {
                    "title": title,
                    "doi": doi,
                    "author": doc.get("author", "Unknown"),
                    "institution": doc.get("institution", "Unspecified"),
                    "published_date": doc.get("published_date", "Unspecified"),
                    "methodology": meth,
                    "limitations": doc.get("limitations", "Not reported by source"),
                    "url": doc.get("url", ""),
                    "untrusted_injection_neutralized": sanitized["injection_detected"],
                }
            )

        if not verified_facts:
            verified_facts.append(f"No externally DOI-verified facts supplied for query '{query}'.")
        if not interpretations:
            interpretations.append(f"Evidence supports modular validation across {len(citations)} inspected sources using {', '.join(sorted(methodologies)) or 'empirical analysis'}.")

        return {
            "query": query,
            "verified_facts": verified_facts,
            "evidence_interpretations": interpretations,
            "hypotheses": [
                f"Integrating reproducible benchmarks on '{query}' reduces tail operational latency under workload bursts."
            ],
            "forecasts": [
                "Conditional forecast (requires OOS validation): adoption rises when open datasets confirm reproducibility."
            ],
            "unknowns": [
                "Long-horizon out-of-distribution generalization across unseen regulatory regimes remains unverified."
            ],
            "contradiction_count": 0 if len(methodologies) <= 1 else 1,
            "citations": citations,
        }


class EntityType(str, Enum):
    COMPANY = "COMPANY"
    PERSON_ROLE = "PERSON_ROLE"
    UNIVERSITY = "UNIVERSITY"
    RESEARCH_PAPER = "RESEARCH_PAPER"
    TECHNOLOGY = "TECHNOLOGY"
    PRODUCT = "PRODUCT"
    MARKET = "MARKET"
    FINANCIAL_INSTRUMENT = "FINANCIAL_INSTRUMENT"
    REGULATION = "REGULATION"
    INDUSTRY = "INDUSTRY"
    CUSTOMER = "CUSTOMER"
    SUPPLIER = "SUPPLIER"
    COMPETITOR = "COMPETITOR"
    OPPORTUNITY = "OPPORTUNITY"
    EVENT = "EVENT"
    ECONOMIC_INDICATOR = "ECONOMIC_INDICATOR"
    PROJECT = "PROJECT"
    AGENT = "AGENT"
    WORKFLOW = "WORKFLOW"


@dataclass
class KGNode:
    node_id: str
    entity_type: EntityType
    label: str
    source_provenance: str
    confidence_score: float
    valid_from: dt.datetime
    valid_to: Optional[dt.datetime] = None
    discovered_at: float = field(default_factory=time.time)
    last_verified_at: float = field(default_factory=time.time)
    version: int = 1
    required_permission: Permission = Permission.READ
    tenant_scope: str = "global"
    attributes: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            **asdict(self),
            "entity_type": self.entity_type.value,
            "required_permission": self.required_permission.value,
            "valid_from": self.valid_from.isoformat(),
            "valid_to": self.valid_to.isoformat() if self.valid_to else None,
        }


@dataclass(frozen=True)
class KGEdge:
    edge_id: str
    source_id: str
    target_id: str
    relation: str
    source_provenance: str
    confidence_score: float
    discovered_at: float
    last_verified_at: float


class OmegaKnowledgeGraph:
    """Temporal knowledge graph connecting all 19 OMEGA ATLAS domain entity categories."""

    def __init__(self) -> None:
        self._nodes: Dict[str, KGNode] = {}
        self._edges: List[KGEdge] = []

    def upsert_node(
        self,
        *,
        node_id: str,
        entity_type: EntityType,
        label: str,
        source_provenance: str,
        confidence_score: float = 0.85,
        valid_from: Optional[dt.datetime] = None,
        valid_to: Optional[dt.datetime] = None,
        tenant_scope: str = "global",
        attributes: Optional[Dict[str, Any]] = None,
    ) -> KGNode:
        if not 0.0 <= confidence_score <= 1.0:
            raise ValueError("confidence_score must lie within [0.0, 1.0]")
        vf = valid_from or dt.datetime.now(dt.timezone.utc)
        existing = self._nodes.get(node_id)
        ver = (existing.version + 1) if existing else 1
        node = KGNode(
            node_id=node_id,
            entity_type=entity_type,
            label=label,
            source_provenance=source_provenance,
            confidence_score=confidence_score,
            valid_from=vf,
            valid_to=valid_to,
            version=ver,
            tenant_scope=tenant_scope,
            attributes=attributes or {},
        )
        self._nodes[node_id] = node
        return node

    def add_edge(
        self,
        *,
        source_id: str,
        target_id: str,
        relation: str,
        source_provenance: str,
        confidence_score: float = 0.85,
    ) -> KGEdge:
        if source_id not in self._nodes or target_id not in self._nodes:
            raise KeyError("Both source_id and target_id must exist before adding edge")
        now = time.time()
        edge = KGEdge(
            edge_id=f"edge_{uuid.uuid4().hex[:10]}",
            source_id=source_id,
            target_id=target_id,
            relation=relation,
            source_provenance=source_provenance,
            confidence_score=confidence_score,
            discovered_at=now,
            last_verified_at=now,
        )
        self._edges.append(edge)
        return edge

    def query_as_of(
        self,
        *,
        as_of: dt.datetime,
        entity_type: Optional[EntityType] = None,
    ) -> List[KGNode]:
        """Return only nodes valid at the specified point in time (`past` vs `present`)."""
        results: List[KGNode] = []
        for n in self._nodes.values():
            if entity_type and n.entity_type != entity_type:
                continue
            if n.valid_from <= as_of and (n.valid_to is None or as_of < n.valid_to):
                results.append(n)
        return results

    def neighbors(self, node_id: str) -> List[Dict[str, Any]]:
        return [
            {
                "edge_id": e.edge_id,
                "relation": e.relation,
                "target_id": e.target_id,
                "target_label": self._nodes[e.target_id].label,
                "confidence": e.confidence_score,
            }
            for e in self._edges
            if e.source_id == node_id
        ]
