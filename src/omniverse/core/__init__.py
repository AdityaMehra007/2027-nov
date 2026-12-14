"""Omniverse Core Subsystem: Configuration, Database, Security Governance, and Telemetry."""

from omniverse.core.config import OmniverseSettings, get_settings
from omniverse.core.database import DatabaseEngine, get_session
from omniverse.core.llm_arbitrator import (
    ArbitrationRequest,
    ArbitrationResponse,
    ArbitrationResult,
    HybridLLMArbitrator,
    ModelProvider,
    ModelSpec,
    ModelTier,
    TaskCategory,
)
from omniverse.core.security import (
    ActionType,
    ApprovalStatus,
    SecurityAuditRecord,
    SecurityGovernor,
)
from omniverse.core.telemetry import EventBus


# Deferred dynamic import for Conglomerate to eliminate circular import chains
def __getattr__(name: str):
    if name in ("AutonomousConglomerateKernel", "ConglomerateMetrics", "ConglomerateCycleReport"):
        import omniverse.core.conglomerate as _conglomerate
        return getattr(_conglomerate, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

__all__ = [
    "ActionType",
    "ApprovalStatus",
    "ArbitrationRequest",
    "ArbitrationResponse",
    "ArbitrationResult",
    "AutonomousConglomerateKernel",
    "ConglomerateCycleReport",
    "ConglomerateMetrics",
    "DatabaseEngine",
    "EventBus",
    "HybridLLMArbitrator",
    "ModelProvider",
    "ModelSpec",
    "ModelTier",
    "OmniverseSettings",
    "SecurityAuditRecord",
    "SecurityGovernor",
    "TaskCategory",
    "get_session",
    "get_settings",
]
