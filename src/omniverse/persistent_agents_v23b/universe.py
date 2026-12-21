"""Canonical Catalog for V23B: Patterns for Building Persistent Agents OS (ADR-0028)."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class PersistentAgentPatternSpec:
    pattern_id: str
    category: str
    name: str
    problem_solved: str
    mechanism: str
    failure_mode_prevented: str
    invariant: str


@dataclass(frozen=True)
class MemoryTierSpec:
    tier_id: str
    name: str
    persistence_scope: str
    storage_backend: str
    retrieval_mode: str
    isolation_control: str


@dataclass(frozen=True)
class LifecycleGateSpec:
    gate_id: str
    stage: str
    check: str
    on_failure: str


PERSISTENT_AGENT_PATTERNS_12: tuple[PersistentAgentPatternSpec, ...] = (
    PersistentAgentPatternSpec("PAT-01", "DURABILITY", "Write-Ahead Checkpoint Log (WAL)", "Losing multi-step progress on crashes or restarts", "Commit each step output to SQLite/Postgres WAL before advancing", "Redundant work & lost state", "reexecuted_steps == 0 on resume"),
    PersistentAgentPatternSpec("PAT-02", "RELIABILITY", "Idempotency Key Fencing", "Double-billing, duplicate emails, or duplicate DB writes", "Deterministic `(run_id, step_index)` unique constraint & replay return", "Duplicate side effects", "Same key never executes twice"),
    PersistentAgentPatternSpec("PAT-03", "MEMORY", "Tiered Memory Hierarchy", "Context window bloat and forgetting facts across sessions", "Split ephemeral, checkpoint, episodic, semantic, procedural, and audit tiers", "Lost history & token explosion", "Bounded prompt budget with recall"),
    PersistentAgentPatternSpec("PAT-04", "SAFETY", "HITL Approval Interrupts", "Runaway agents performing irreversible external actions", "Persist `WAITING_APPROVAL` snapshot until human signs off", "Unauthorized sends/transfers", "GATED_PENDING_APPROVAL default"),
    PersistentAgentPatternSpec("PAT-05", "RESILIENCE", "Circuit Breaker & DLQ Replay", "Downstream HTTP 500 storms stalling workers", "Open breaker after N failures; capture payload in DLQ for replay", "Infinite retry loops & lost jobs", "DLQ replay is idempotent"),
    PersistentAgentPatternSpec("PAT-06", "COORDINATION", "Lease & Optimistic Lock Fencing", "Two workers mutating the same agent run concurrently", "Monotonic lease epoch token verified on every state write", "Split-brain state corruption", "Stale lease writes rejected"),
    PersistentAgentPatternSpec("PAT-07", "GROUNDING", "Scoped Hybrid RAG + Abstention", "Hallucinated or cross-tenant leaked context", "Pre-filter by `(tenant_id, department)` before BM25/vector rank", "Cross-tenant leakage & fabrication", "Abstain on insufficient evidence"),
    PersistentAgentPatternSpec("PAT-08", "AUTONOMY", "Heartbeat & Cron Wakeups", "Agents dying after a single turn with no follow-up", "Persist wake schedule and resume cleanly on timer or event", "Missed SLAs & stalled pipelines", "No shell sleep loops"),
    PersistentAgentPatternSpec("PAT-09", "FINOPS", "Token & Step Budget Guardrails", "Runaway reasoning loops burning unbounded cost", "Hard `max_steps` and `max_tokens` ceiling with checkpoint save", "Bill shock & infinite loops", "Status BUDGET_EXCEEDED on cap"),
    PersistentAgentPatternSpec("PAT-10", "TRUTH", "Reconciliation & Fact Ledger", "Drifting beliefs vs real-world DB/bank state", "Re-verify settled cash vs pipeline and disk timestamps before claims", "Stale/fabricated status reports", "Evidence before assertions"),
    PersistentAgentPatternSpec("PAT-11", "AUDIT", "Hash-Chained Event Sourcing", "Tampering or untraceable agent decisions", "SHA-256 chain linking `prev_hash -> entry_hash` per mutation", "Silent corruption & lost forensics", "verify_hash_chain() == True"),
    PersistentAgentPatternSpec("PAT-12", "EVOLUTION", "Procedural Skill Crystallization", "Re-solving identical complex setups from scratch", "Distill verified workflows into versioned `SKILL.md` + scripts", "Repeated regressions across runs", "Skill verified with smoke test"),
)

MEMORY_TIERS_6: tuple[MemoryTierSpec, ...] = (
    MemoryTierSpec("MEM-01", "Ephemeral Turn Context", "Single LLM call", "In-memory prompt window", "Direct injection", "Scoped tool output redaction"),
    MemoryTierSpec("MEM-02", "Working Run Checkpoint", "Active multi-step run", "SQLite/Postgres WAL", "Primary key `(run_id, step)`", "Tenant + lease token"),
    MemoryTierSpec("MEM-03", "Session Episodic Log", "Days–Months", "Relational event table", "Recency + tag filter", "`tenant_id` pre-filter"),
    MemoryTierSpec("MEM-04", "Semantic Knowledge Base", "Long-term", "FTS5 BM25 + pgvector HNSW", "Hybrid reciprocal-rank fusion", "`(tenant_id, department)` RLS"),
    MemoryTierSpec("MEM-05", "Procedural Skill Library", "Permanent", "`.agents/skills/*/SKILL.md`", "Trigger description match", "Versioned git review"),
    MemoryTierSpec("MEM-06", "Immutable Audit Chain", "Permanent", "Append-only SHA-256 ledger", "Sequential chain verification", "Read-only auditor role"),
)

LIFECYCLE_GATES_6: tuple[LifecycleGateSpec, ...] = (
    LifecycleGateSpec("GATE-01", "INGEST", "Validate schema & redact secrets", "Reject with HTTP 400 / quarantine"),
    LifecycleGateSpec("GATE-02", "LEASE", "Acquire fenced worker lease", "Backoff without double execution"),
    LifecycleGateSpec("GATE-03", "BUDGET", "Check step & token ceilings", "Checkpoint & emit BUDGET_EXCEEDED"),
    LifecycleGateSpec("GATE-04", "HITL", "Check external side-effect flag", "Persist WAITING_APPROVAL"),
    LifecycleGateSpec("GATE-05", "COMMIT", "Atomic WAL step + hash-chain append", "Rollback & preserve prior state"),
    LifecycleGateSpec("GATE-06", "VERIFY", "Run eval/test & inspect real output", "Block completion claim"),
)


def list_persistent_agents_universe() -> dict[str, Any]:
    return {
        "patterns_12": [asdict(p) for p in PERSISTENT_AGENT_PATTERNS_12],
        "memory_tiers_6": [asdict(m) for m in MEMORY_TIERS_6],
        "lifecycle_gates_6": [asdict(g) for g in LIFECYCLE_GATES_6],
        "totals": {
            "patterns_count": len(PERSISTENT_AGENT_PATTERNS_12),
            "memory_tiers_count": len(MEMORY_TIERS_6),
            "lifecycle_gates_count": len(LIFECYCLE_GATES_6),
        },
        "invariants": {
            "wal_checkpointing_required": True,
            "idempotency_fencing_required": True,
            "settled_vs_pipeline_enforced": True,
            "security_governor_hitl_required": True,
        },
    }
