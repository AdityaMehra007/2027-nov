"""Canonical domain models for the Cosmos-300 six-level sovereign ecosystem."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, Optional


class MasteryLevel(str, Enum):
    """Six progressive architectural tiers of Cosmos-300 (50 projects per level)."""

    LEVEL_1_FOUNDATION = "LEVEL_1_FOUNDATION"
    LEVEL_2_CORE_ALPHA = "LEVEL_2_CORE_ALPHA"
    LEVEL_3_COGNITIVE = "LEVEL_3_COGNITIVE"
    LEVEL_4_CORE_BETA = "LEVEL_4_CORE_BETA"
    LEVEL_5_FRONTIER = "LEVEL_5_FRONTIER"
    LEVEL_6_APEX_COSMOS = "LEVEL_6_APEX_COSMOS"


class CoreAlignment(str, Enum):
    """Alignment with OMNIVERSE planetary dual-core architecture (GLOSSARY.md)."""

    CORE_ALPHA = "CORE_ALPHA"
    CORE_BETA = "CORE_BETA"
    DUAL_CORE = "DUAL_CORE"


class GovernanceClass(str, Enum):
    """Execution boundary distinguishing Autonomous Tasks from Gated Operations."""

    AUTONOMOUS_TASK = "AUTONOMOUS_TASK"
    GATED_OPERATION = "GATED_OPERATION"


@dataclass(frozen=True)
class Project300Spec:
    """Immutable specification of a single Cosmos-300 project/system (#001-#300)."""

    project_id: int
    slug: str
    name: str
    level: MasteryLevel
    domain_code: str
    domain_name: str
    core_alignment: CoreAlignment
    governance: GovernanceClass
    algorithm: str
    metric_name: str
    invariant_name: str
    displaces: str
    sla_ms: float


@dataclass
class ProjectExecutionResult:
    """Verified runtime telemetry and cryptographic seal produced by executing one project."""

    project_id: int
    slug: str
    name: str
    level: str
    domain_code: str
    domain_name: str
    status: str
    metric_name: str
    metric_value: float
    invariant_name: str
    invariant_held: bool
    sha256_seal: str
    execution_ms: float
    approval_request_id: Optional[str] = None
    details: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        """Serialize execution result to plain JSON-compatible dictionary."""
        return {
            "project_id": self.project_id,
            "slug": self.slug,
            "name": self.name,
            "level": self.level,
            "domain_code": self.domain_code,
            "domain_name": self.domain_name,
            "status": self.status,
            "metric_name": self.metric_name,
            "metric_value": self.metric_value,
            "invariant_name": self.invariant_name,
            "invariant_held": self.invariant_held,
            "sha256_seal": self.sha256_seal,
            "execution_ms": self.execution_ms,
            "approval_request_id": self.approval_request_id,
            "details": self.details,
        }
