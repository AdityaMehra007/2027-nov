"""
PyControlPlane: The Tri-Epoch Autonomous Enterprise Cognitive Control Plane.

Bridges:
- Epoch 1 (Has Built): Distributed Telemetry, Circuit Breaking, Rate Limiting & Tamper-Evident Merkle Auditing.
- Epoch 2 (Is Building): Semantic AI Gateway, Cascading Model Routing, Exact/Cosine Caching & Guardrail Firewalls.
- Epoch 3 (Will Be Building): Autonomous Cognitive SRE, Anomaly Detection, Root Cause Analysis, Self-Healing & Byzantine Multi-Agent Consensus.
"""

from .ai_gateway.guardrails import GuardrailFirewall, SecurityViolationException
from .ai_gateway.model_provider import MockModelProvider, ModelProvider
from .ai_gateway.router import ModelEndpoint, ModelTier, RouteResult, SmartModelRouter
from .ai_gateway.semantic_cache import SemanticCache
from .cognitive_mesh.anomaly_detector import AnomalyDetector, AnomalyEvent
from .cognitive_mesh.arbitrage import ComputeArbitrageEngine, WorkloadObjective
from .cognitive_mesh.consensus import AgentConsensusGovernor, AgentVote
from .cognitive_mesh.rca_engine import IncidentReport, RootCauseAnalyzer
from .cognitive_mesh.self_healer import (
    RemediationAction,
    RemediationResult,
    SelfHealingSupervisor,
)
from .core.audit import AuditRecord, MerkleAuditLedger
from .core.circuit_breaker import (
    CircuitBreaker,
    CircuitBreakerOpenException,
    CircuitState,
)
from .core.rate_limiter import TokenBucketRateLimiter
from .core.retry import ResilienceExecutor, RetryPolicy
from .core.telemetry import LatencyHistogram, MetricsRegistry, Span, Tracer
from .orchestrator import (
    ControlPlaneOrchestrator,
    ControlPlaneRequest,
    ControlPlaneResponse,
)

__version__ = "1.0.0"

__all__ = [
    "AgentConsensusGovernor",
    "AgentVote",
    "AnomalyDetector",
    "AnomalyEvent",
    "AuditRecord",
    "CircuitBreaker",
    "CircuitBreakerOpenException",
    "CircuitState",
    "ComputeArbitrageEngine",
    "ControlPlaneOrchestrator",
    "ControlPlaneRequest",
    "ControlPlaneResponse",
    "GuardrailFirewall",
    "IncidentReport",
    "LatencyHistogram",
    "MerkleAuditLedger",
    "MetricsRegistry",
    "MockModelProvider",
    "ModelEndpoint",
    "ModelProvider",
    "ModelTier",
    "RemediationAction",
    "RemediationResult",
    "ResilienceExecutor",
    "RetryPolicy",
    "RootCauseAnalyzer",
    "RouteResult",
    "SecurityViolationException",
    "SelfHealingSupervisor",
    "SemanticCache",
    "SmartModelRouter",
    "Span",
    "TokenBucketRateLimiter",
    "Tracer",
    "WorkloadObjective",
]
