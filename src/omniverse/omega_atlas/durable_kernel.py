"""Engine 2 Level-10 Upgrade: Durable Crash-Resumable Multi-Agent Kernel, Trace Waterfall & Signed Replay."""

from __future__ import annotations

import datetime as dt
import hashlib
import hmac
import json
import uuid
from collections import deque
from pathlib import Path
from typing import Any

from omniverse.omega_atlas.prompt_registry import PromptRegistry
from omniverse.omega_atlas.security import OmegaSecurityPlane, Permission, TenantContext
from omniverse.omega_atlas.verified_sql import open_sqlite

DEFAULT_KERNEL_DB = Path("data/omega_os_kernel.db")

_PIPELINE_NODES: tuple[tuple[str, str, float, int], ...] = (
    ("SupervisorAgent", "supervisor", 0.0012, 180),
    ("ResearcherAgent", "researcher", 0.0018, 260),
    ("OperatorAgent", "operator", 0.0015, 210),
    ("CriticAgent", "critic", 0.0020, 240),
)


class KernelBudgetExceededError(RuntimeError):
    """Raised when per-run max_cost_usd or max_steps circuit breaker trips."""


class DurableAgentKernel:
    """Postgres/SQLite-backed step checkpointing orchestrator with HITL SHA-256 chain & HMAC replay."""

    def __init__(
        self,
        *,
        db_path: Path | str | None = None,
        prompt_registry: PromptRegistry | None = None,
        security: OmegaSecurityPlane | None = None,
        hmac_secret: str = "omega-os-dev-replay-signing-key",
    ) -> None:
        self.db_path = Path(db_path) if db_path is not None else DEFAULT_KERNEL_DB
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.prompt_registry = prompt_registry or PromptRegistry()
        self.security = security or OmegaSecurityPlane()
        self._hmac_secret = hmac_secret.encode("utf-8")
        self._init_schema()

    def _connect(self) -> Any:
        return open_sqlite(self.db_path)

    def _init_schema(self) -> None:
        with self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS agent_runs (
                    run_id TEXT PRIMARY KEY,
                    tenant_id TEXT NOT NULL,
                    trace_id TEXT NOT NULL,
                    mission_type TEXT NOT NULL,
                    goal TEXT NOT NULL,
                    status TEXT NOT NULL,
                    requires_approval INTEGER NOT NULL DEFAULT 1,
                    current_node TEXT,
                    step_count INTEGER NOT NULL DEFAULT 0,
                    max_steps INTEGER NOT NULL DEFAULT 15,
                    total_tokens INTEGER NOT NULL DEFAULT 0,
                    total_cost_usd REAL NOT NULL DEFAULT 0.0,
                    max_cost_usd REAL NOT NULL DEFAULT 0.25,
                    state_snapshot_json TEXT NOT NULL,
                    final_output_json TEXT,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS agent_steps (
                    step_id TEXT PRIMARY KEY,
                    run_id TEXT NOT NULL,
                    step_index INTEGER NOT NULL,
                    node_name TEXT NOT NULL,
                    agent_role TEXT NOT NULL,
                    status TEXT NOT NULL,
                    idempotency_key TEXT UNIQUE NOT NULL,
                    prompt_version TEXT NOT NULL,
                    output_json TEXT NOT NULL,
                    cost_usd REAL NOT NULL,
                    tokens INTEGER NOT NULL,
                    latency_ms INTEGER NOT NULL,
                    created_at TEXT NOT NULL,
                    UNIQUE (run_id, step_index)
                );
                CREATE TABLE IF NOT EXISTS trace_spans (
                    span_id TEXT PRIMARY KEY,
                    run_id TEXT NOT NULL,
                    trace_id TEXT NOT NULL,
                    parent_span_id TEXT,
                    operation TEXT NOT NULL,
                    start_ms INTEGER NOT NULL,
                    duration_ms INTEGER NOT NULL,
                    created_at TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS approval_requests (
                    approval_id TEXT PRIMARY KEY,
                    run_id TEXT NOT NULL,
                    tenant_id TEXT NOT NULL,
                    action_type TEXT NOT NULL,
                    risk_level TEXT NOT NULL,
                    proposed_payload_json TEXT NOT NULL,
                    status TEXT NOT NULL,
                    decided_by TEXT,
                    decision_note TEXT,
                    prev_audit_hash TEXT,
                    audit_hash TEXT,
                    created_at TEXT NOT NULL,
                    decided_at TEXT
                );
                """
            )
            conn.commit()

    @staticmethod
    def validate_dag(dag: dict[str, Any]) -> bool:
        """Verify directed task graph has zero cycles using Kahn's topological sort."""
        nodes = list(dag.get("nodes", []))
        edges = list(dag.get("edges", []))
        indegree: dict[str, int] = {n: 0 for n in nodes}
        adj: dict[str, list[str]] = {n: [] for n in nodes}
        for src, dst in edges:
            if src not in indegree:
                indegree[src] = 0
                adj[src] = []
            if dst not in indegree:
                indegree[dst] = 0
                adj[dst] = []
            adj[src].append(dst)
            indegree[dst] += 1
        q = deque([n for n, d in indegree.items() if d == 0])
        visited = 0
        while q:
            curr = q.popleft()
            visited += 1
            for nxt in adj[curr]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    q.append(nxt)
        return visited == len(indegree)

    def _compute_audit_hash(
        self,
        *,
        prev_hash: str,
        run_id: str,
        action_type: str,
        decided_by: str,
        decided_at: str,
    ) -> str:
        raw = f"{prev_hash}|{run_id}|{action_type}|{decided_by}|{decided_at}"
        return hashlib.sha256(raw.encode("utf-8")).hexdigest()

    def _execute_from_step(
        self,
        *,
        ctx: TenantContext,
        run_id: str,
        start_step: int,
        simulate_crash_after_step: int | None = None,
        payload: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        with self._connect() as conn:
            run_row = conn.execute("SELECT * FROM agent_runs WHERE run_id = ?", (run_id,)).fetchone()
            if run_row is None or run_row["tenant_id"] != ctx.tenant_id:
                raise PermissionError(f"Run {run_id!r} not accessible for tenant={ctx.tenant_id!r}")
            state = json.loads(run_row["state_snapshot_json"])
            step_cost_sum = float(run_row["total_cost_usd"])
            token_sum = int(run_row["total_tokens"])
            max_cost = float(run_row["max_cost_usd"])
            max_steps = int(run_row["max_steps"])
            trace_id = str(run_row["trace_id"])
            req_approval = bool(run_row["requires_approval"])
            existing_steps = {
                int(r["step_index"])
                for r in conn.execute(
                    "SELECT step_index FROM agent_steps WHERE run_id = ? AND status = 'SUCCEEDED'",
                    (run_id,),
                ).fetchall()
            }

        reexecuted = 0
        root_span = f"sp-{run_id[:8]}-root"
        start_ms = 0
        sup_prompt = (
            self.prompt_registry.get_prompt("supervisor", "1.1.0").version
            if any(p.version == "1.1.0" for p in self.prompt_registry.list_prompts())
            else "1.0.0"
        )

        for idx, (node_name, role_tag, cost_usd, tokens) in enumerate(_PIPELINE_NODES, start=1):
            if idx < start_step:
                continue
            if idx in existing_steps:
                continue
            if idx > max_steps or (step_cost_sum + cost_usd) > max_cost:
                now = dt.datetime.now(dt.UTC).isoformat()
                with self._connect() as conn:
                    conn.execute(
                        "UPDATE agent_runs SET status = 'BUDGET_EXCEEDED', updated_at = ? WHERE run_id = ?",
                        (now, run_id),
                    )
                    conn.commit()
                raise KernelBudgetExceededError(
                    f"Circuit breaker tripped before step {idx} (projected ${step_cost_sum + cost_usd:.4f} > max ${max_cost:.4f})"
                )

            now = dt.datetime.now(dt.UTC).isoformat()
            step_cost_sum = round(step_cost_sum + cost_usd, 6)
            token_sum += tokens
            state[node_name] = {
                "step_index": idx,
                "status": "SUCCEEDED",
                "summary": f"{node_name} completed for {run_row['mission_type']}",
                "payload_keys": sorted((payload or {}).keys()),
            }
            step_id = f"stp-{uuid.uuid4().hex[:10]}"
            idem = f"{run_id}:{idx}"
            latency_ms = 8 + idx * 3
            with self._connect() as conn:
                conn.execute(
                    """
                    INSERT INTO agent_steps (
                        step_id, run_id, step_index, node_name, agent_role, status,
                        idempotency_key, prompt_version, output_json, cost_usd, tokens, latency_ms, created_at
                    ) VALUES (?, ?, ?, ?, ?, 'SUCCEEDED', ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        step_id,
                        run_id,
                        idx,
                        node_name,
                        role_tag,
                        idem,
                        sup_prompt if role_tag == "supervisor" else "1.0.0",
                        json.dumps(state[node_name]),
                        cost_usd,
                        tokens,
                        latency_ms,
                        now,
                    ),
                )
                conn.execute(
                    """
                    INSERT INTO trace_spans (span_id, run_id, trace_id, parent_span_id, operation, start_ms, duration_ms, created_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (f"sp-{uuid.uuid4().hex[:8]}", run_id, trace_id, root_span, f"node.{node_name}", start_ms, latency_ms, now),
                )
                conn.execute(
                    """
                    UPDATE agent_runs
                    SET current_node = ?, step_count = ?, total_tokens = ?, total_cost_usd = ?,
                        state_snapshot_json = ?, updated_at = ?
                    WHERE run_id = ?
                    """,
                    (node_name, idx, token_sum, step_cost_sum, json.dumps(state), now, run_id),
                )
                conn.commit()
            start_ms += latency_ms
            if simulate_crash_after_step is not None and idx == simulate_crash_after_step:
                with self._connect() as conn:
                    conn.execute(
                        "UPDATE agent_runs SET status = 'FAILED', updated_at = ? WHERE run_id = ?",
                        (now, run_id),
                    )
                    conn.commit()
                return {
                    "run_id": run_id,
                    "trace_id": trace_id,
                    "status": "CRASHED_CHECKPOINT_SAVED",
                    "completed_steps": idx,
                    "reexecuted_steps": reexecuted,
                    "total_cost_usd": step_cost_sum,
                }

        now = dt.datetime.now(dt.UTC).isoformat()
        approval_id: str | None = None
        final_status = "WAITING_APPROVAL" if req_approval else "COMPLETED"
        with self._connect() as conn:
            conn.execute(
                "UPDATE agent_runs SET status = ?, updated_at = ? WHERE run_id = ?",
                (final_status, now, run_id),
            )
            if req_approval:
                approval_id = f"apr-{uuid.uuid4().hex[:10]}"
                conn.execute(
                    """
                    INSERT INTO approval_requests (
                        approval_id, run_id, tenant_id, action_type, risk_level,
                        proposed_payload_json, status, created_at
                    ) VALUES (?, ?, ?, ?, 'HIGH', ?, 'PENDING', ?)
                    """,
                    (
                        approval_id,
                        run_id,
                        ctx.tenant_id,
                        f"{run_row['mission_type']}_DISPATCH",
                        json.dumps(payload or {"goal": run_row["goal"]}),
                        now,
                    ),
                )
            conn.commit()

        return {
            "run_id": run_id,
            "trace_id": trace_id,
            "status": final_status,
            "approval_id": approval_id,
            "completed_steps": len(_PIPELINE_NODES),
            "reexecuted_steps": reexecuted,
            "total_cost_usd": step_cost_sum,
            "total_tokens": token_sum,
        }

    def dispatch_run(
        self,
        *,
        ctx: TenantContext,
        mission_type: str,
        goal: str,
        requires_approval: bool = True,
        max_steps: int = 15,
        max_cost_usd: float = 0.25,
        simulate_crash_after_step: int | None = None,
        payload: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Start a durable DAG mission with persisted step checkpoints."""
        self.security.authorize(ctx, Permission.EXECUTE_SANDBOX)
        dag_ok = self.validate_dag(
            {
                "nodes": [n[0] for n in _PIPELINE_NODES],
                "edges": [
                    ("SupervisorAgent", "ResearcherAgent"),
                    ("ResearcherAgent", "OperatorAgent"),
                    ("OperatorAgent", "CriticAgent"),
                ],
            }
        )
        if not dag_ok:
            raise ValueError("Invalid cyclic agent DAG")

        run_id = f"run-{uuid.uuid4().hex[:12]}"
        trace_id = f"trc-{uuid.uuid4().hex[:12]}"
        now = dt.datetime.now(dt.UTC).isoformat()
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO agent_runs (
                    run_id, tenant_id, trace_id, mission_type, goal, status, requires_approval,
                    current_node, step_count, max_steps, total_tokens, total_cost_usd, max_cost_usd,
                    state_snapshot_json, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, 'RUNNING', ?, 'SupervisorAgent', 0, ?, 0, 0.0, ?, ?, ?, ?)
                """,
                (run_id, ctx.tenant_id, trace_id, mission_type, goal, 1 if requires_approval else 0, max_steps, max_cost_usd, "{}", now, now),
            )
            conn.commit()

        return self._execute_from_step(
            ctx=ctx,
            run_id=run_id,
            start_step=1,
            simulate_crash_after_step=simulate_crash_after_step,
            payload=payload,
        )

    def resume_run(self, *, ctx: TenantContext, run_id: str) -> dict[str, Any]:
        """Reload last persisted step checkpoint and resume remaining DAG nodes without re-execution."""
        self.security.authorize(ctx, Permission.EXECUTE_SANDBOX)
        with self._connect() as conn:
            row = conn.execute(
                "SELECT MAX(step_index) AS max_step FROM agent_steps WHERE run_id = ? AND status = 'SUCCEEDED'",
                (run_id,),
            ).fetchone()
        last_step = int(row["max_step"] or 0) if row else 0
        return self._execute_from_step(ctx=ctx, run_id=run_id, start_step=last_step + 1)

    def decide_approval(
        self,
        *,
        ctx: TenantContext,
        approval_id: str,
        decision: str,
        note: str = "",
    ) -> dict[str, Any]:
        """Record SHA-256 hash-chained HITL approval or rejection and finalize run state."""
        self.security.authorize(ctx, Permission.EXECUTE_SANDBOX)
        norm_dec = decision.strip().upper()
        if norm_dec not in {"APPROVED", "REJECTED"}:
            raise ValueError("decision must be 'APPROVED' or 'REJECTED'")

        now = dt.datetime.now(dt.UTC).isoformat()
        with self._connect() as conn:
            row = conn.execute("SELECT * FROM approval_requests WHERE approval_id = ?", (approval_id,)).fetchone()
            if row is None or row["tenant_id"] != ctx.tenant_id:
                raise PermissionError(f"Approval {approval_id!r} not accessible")
            prev_row = conn.execute(
                "SELECT audit_hash FROM approval_requests WHERE audit_hash IS NOT NULL ORDER BY decided_at DESC LIMIT 1"
            ).fetchone()
            prev_hash = str(prev_row["audit_hash"]) if prev_row else ("0" * 64)
            audit_hash = self._compute_audit_hash(
                prev_hash=prev_hash,
                run_id=str(row["run_id"]),
                action_type=str(row["action_type"]),
                decided_by=ctx.actor_id,
                decided_at=now,
            )
            run_status = "COMPLETED" if norm_dec == "APPROVED" else "CANCELLED"
            conn.execute(
                """
                UPDATE approval_requests
                SET status = ?, decided_by = ?, decision_note = ?, prev_audit_hash = ?, audit_hash = ?, decided_at = ?
                WHERE approval_id = ?
                """,
                (norm_dec, ctx.actor_id, note, prev_hash, audit_hash, now, approval_id),
            )
            conn.execute(
                "UPDATE agent_runs SET status = ?, updated_at = ? WHERE run_id = ?",
                (run_status, now, str(row["run_id"])),
            )
            conn.commit()
        return {
            "approval_id": approval_id,
            "run_id": str(row["run_id"]),
            "decision": norm_dec,
            "run_status": run_status,
            "prev_audit_hash": prev_hash,
            "audit_hash": audit_hash,
        }

    def verify_audit_chain(self) -> dict[str, Any]:
        """Re-verify every cryptographic SHA-256 link in approval_requests."""
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT approval_id, run_id, action_type, decided_by, decided_at, prev_audit_hash, audit_hash
                FROM approval_requests
                WHERE audit_hash IS NOT NULL
                ORDER BY decided_at ASC, rowid ASC
                """
            ).fetchall()

        expected_prev = "0" * 64
        for idx, r in enumerate(rows):
            if str(r["prev_audit_hash"]) != expected_prev:
                return {"intact": False, "entries_verified": idx, "broken_approval_id": r["approval_id"]}
            recomputed = self._compute_audit_hash(
                prev_hash=expected_prev,
                run_id=str(r["run_id"]),
                action_type=str(r["action_type"]),
                decided_by=str(r["decided_by"]),
                decided_at=str(r["decided_at"]),
            )
            if recomputed != str(r["audit_hash"]):
                return {"intact": False, "entries_verified": idx, "broken_approval_id": r["approval_id"]}
            expected_prev = recomputed
        return {"intact": True, "entries_verified": len(rows), "head_hash": expected_prev}

    def get_replay_timeline(self, *, ctx: TenantContext, run_id: str) -> dict[str, Any]:
        """Return step-by-step state mutations and distributed trace waterfall spans."""
        self.security.authorize(ctx, Permission.READ)
        with self._connect() as conn:
            run_row = conn.execute("SELECT * FROM agent_runs WHERE run_id = ?", (run_id,)).fetchone()
            if run_row is None or run_row["tenant_id"] != ctx.tenant_id:
                raise PermissionError(f"Run {run_id!r} not accessible")
            steps = [dict(r) for r in conn.execute("SELECT * FROM agent_steps WHERE run_id = ? ORDER BY step_index ASC", (run_id,)).fetchall()]
            spans = [dict(r) for r in conn.execute("SELECT * FROM trace_spans WHERE run_id = ? ORDER BY start_ms ASC", (run_id,)).fetchall()]
        return {
            "run_id": run_id,
            "trace_id": run_row["trace_id"],
            "mission_type": run_row["mission_type"],
            "goal": run_row["goal"],
            "status": run_row["status"],
            "steps": steps,
            "spans": spans,
        }

    def export_replay_bundle(self, *, ctx: TenantContext, run_id: str) -> dict[str, Any]:
        """Export an HMAC-SHA256 signed .omega-trace.json replay bundle."""
        payload = self.get_replay_timeline(ctx=ctx, run_id=run_id)
        canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
        sig = hmac.new(self._hmac_secret, canonical, hashlib.sha256).hexdigest()
        return {
            "format": "omega-trace/v1",
            "payload": payload,
            "hmac_sha256": sig,
        }

    def verify_replay_bundle(self, bundle: dict[str, Any]) -> dict[str, Any]:
        """Verify integrity of an exported .omega-trace.json bundle using constant-time digest check."""
        payload = bundle.get("payload", {})
        sig = str(bundle.get("hmac_sha256", ""))
        canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
        expected = hmac.new(self._hmac_secret, canonical, hashlib.sha256).hexdigest()
        valid = hmac.compare_digest(sig, expected)
        return {"valid": valid, "run_id": payload.get("run_id")}
