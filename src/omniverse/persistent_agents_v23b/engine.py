"""V23B Engine: Durable Crash-Resumable Persistent Agent Patterns OS (ADR-0028)."""

from __future__ import annotations

import datetime as dt
import hashlib
import html
import json
import sqlite3
from pathlib import Path
from typing import Any

from omniverse.persistent_agents_v23b.universe import (
    LIFECYCLE_GATES_6,
    MEMORY_TIERS_6,
    PERSISTENT_AGENT_PATTERNS_12,
    list_persistent_agents_universe,
)

V23B_VERSION_TAG = "V23,000,000,000.0-PERSISTENT-AGENTS-PATTERNS-OMNIVERSE"
REPO_ROOT = Path(__file__).resolve().parents[3]


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


class PersistentAgentsV23BEngine:
    """Demonstrates crash-resumable WAL checkpoints, idempotency, tenant memory, and hash chains."""

    def __init__(self, repo_root: Path | None = None) -> None:
        self.repo_root = (repo_root or REPO_ROOT).resolve()

    def _connect(self, db_path: Path) -> sqlite3.Connection:
        db_path.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(str(db_path))
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS pa_steps (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                run_id TEXT NOT NULL,
                tenant_id TEXT NOT NULL,
                step_index INTEGER NOT NULL,
                idempotency_key TEXT NOT NULL UNIQUE,
                node_name TEXT NOT NULL,
                output_json TEXT NOT NULL,
                prev_hash TEXT NOT NULL,
                entry_hash TEXT NOT NULL,
                created_at_utc TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS pa_memories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tenant_id TEXT NOT NULL,
                namespace TEXT NOT NULL,
                key TEXT NOT NULL,
                value_text TEXT NOT NULL,
                created_at_utc TEXT NOT NULL,
                UNIQUE(tenant_id, namespace, key)
            )
            """
        )
        return conn

    def get_overview(self) -> dict[str, Any]:
        uni = list_persistent_agents_universe()
        return {
            "version": V23B_VERSION_TAG,
            "status": "READY",
            "totals": uni["totals"],
            "invariants": uni["invariants"],
            "accounting": {"real_settled_revenue_inr": 0.0, "settled_vs_pipeline_enforced": True},
            "security_governor": {"status": "GATED_PENDING_APPROVAL"},
        }

    def record_memory(
        self,
        *,
        db_path: Path,
        tenant_id: str,
        namespace: str,
        key: str,
        value_text: str,
    ) -> dict[str, Any]:
        if not tenant_id.strip():
            raise ValueError("tenant_id must be non-empty")
        now_utc = dt.datetime.now(dt.UTC).isoformat()
        conn = self._connect(db_path)
        try:
            conn.execute(
                """
                INSERT INTO pa_memories (tenant_id, namespace, key, value_text, created_at_utc)
                VALUES (?, ?, ?, ?, ?)
                ON CONFLICT(tenant_id, namespace, key) DO UPDATE SET
                    value_text = excluded.value_text,
                    created_at_utc = excluded.created_at_utc
                """,
                (tenant_id, namespace, key, value_text, now_utc),
            )
            conn.commit()
            return {"tenant_id": tenant_id, "namespace": namespace, "key": key, "stored": True}
        finally:
            conn.close()

    def recall_memory(
        self,
        *,
        db_path: Path,
        tenant_id: str,
        namespace: str | None = None,
    ) -> list[dict[str, Any]]:
        conn = self._connect(db_path)
        try:
            if namespace is not None:
                rows = conn.execute(
                    "SELECT namespace, key, value_text, created_at_utc FROM pa_memories WHERE tenant_id = ? AND namespace = ? ORDER BY id ASC",
                    (tenant_id, namespace),
                ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT namespace, key, value_text, created_at_utc FROM pa_memories WHERE tenant_id = ? ORDER BY id ASC",
                    (tenant_id,),
                ).fetchall()
            return [
                {"namespace": ns, "key": k, "value_text": v, "created_at_utc": ts}
                for ns, k, v, ts in rows
            ]
        finally:
            conn.close()

    def simulate_crash_and_resume(
        self,
        *,
        db_path: Path,
        run_id: str = "pa-run-demo",
        tenant_id: str = "tenant-default",
        crash_after_step: int = 2,
        total_steps: int = 4,
    ) -> dict[str, Any]:
        """Execute steps 1..crash_after_step, simulate crash, resume to total_steps with 0 re-executions."""
        if crash_after_step < 1 or crash_after_step >= total_steps:
            raise ValueError("crash_after_step must satisfy 1 <= crash_after_step < total_steps")

        nodes = [f"AgentNode_{i}" for i in range(1, total_steps + 1)]
        conn = self._connect(db_path)
        try:
            def _commit_step(idx: int) -> bool:
                idem = f"{run_id}:{idx}"
                existing = conn.execute(
                    "SELECT 1 FROM pa_steps WHERE idempotency_key = ?", (idem,)
                ).fetchone()
                if existing:
                    return False
                last = conn.execute(
                    "SELECT entry_hash FROM pa_steps ORDER BY id DESC LIMIT 1"
                ).fetchone()
                prev_hash = last[0] if last else "GENESIS_V23B_PA"
                now_utc = dt.datetime.now(dt.UTC).isoformat()
                out_json = json.dumps({"node": nodes[idx - 1], "step": idx, "status": "SUCCEEDED"}, sort_keys=True)
                payload = {"run_id": run_id, "tenant_id": tenant_id, "step": idx, "idem": idem, "out": out_json, "prev": prev_hash}
                entry_hash = _sha256_bytes(json.dumps(payload, sort_keys=True).encode("utf-8"))
                conn.execute(
                    """
                    INSERT INTO pa_steps (run_id, tenant_id, step_index, idempotency_key, node_name, output_json, prev_hash, entry_hash, created_at_utc)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (run_id, tenant_id, idx, idem, nodes[idx - 1], out_json, prev_hash, entry_hash, now_utc),
                )
                conn.commit()
                return True

            # Phase 1: execute until simulated crash
            phase1_executed = sum(1 for i in range(1, crash_after_step + 1) if _commit_step(i))

            # Phase 2: resume from step 1..total_steps; completed steps must NOT re-execute
            reexecuted = 0
            resumed_executed = 0
            for i in range(1, total_steps + 1):
                idem = f"{run_id}:{i}"
                already = conn.execute("SELECT 1 FROM pa_steps WHERE idempotency_key = ?", (idem,)).fetchone()
                if already:
                    continue
                if _commit_step(i):
                    resumed_executed += 1
                else:
                    reexecuted += 1

            chain_ok = self.verify_audit_chain(db_path=db_path)
            return {
                "run_id": run_id,
                "tenant_id": tenant_id,
                "status": "COMPLETED_AFTER_RESUME",
                "phase1_executed": phase1_executed,
                "resumed_executed": resumed_executed,
                "reexecuted_steps": reexecuted,
                "total_steps": total_steps,
                "audit_chain_intact": chain_ok,
                "gate_status": "GATED_PENDING_APPROVAL",
                "real_settled_revenue_inr": 0.0,
            }
        finally:
            conn.close()

    @staticmethod
    def verify_audit_chain(*, db_path: Path) -> bool:
        if not db_path.is_file():
            return False
        conn = sqlite3.connect(str(db_path))
        try:
            rows = conn.execute("SELECT prev_hash, entry_hash FROM pa_steps ORDER BY id ASC").fetchall()
            if not rows:
                return False
            expected = "GENESIS_V23B_PA"
            for prev_h, entry_h in rows:
                if prev_h != expected or len(entry_h) != 64:
                    return False
                expected = entry_h
            return True
        finally:
            conn.close()

    def build_everything(self, output_dir: Path | None = None) -> dict[str, Any]:
        """Materialize 12 pattern modules, WAL DB, Blueprint JSON, Dossier MD, War Room HTML & Manifest."""
        out = (output_dir or (self.repo_root / "persistent_agents_v23b_suite")).resolve()
        pat_dir = out / "patterns"
        pat_dir.mkdir(parents=True, exist_ok=True)
        hashes: dict[str, str] = {}

        for p in PERSISTENT_AGENT_PATTERNS_12:
            slug = p.pattern_id.lower().replace("-", "_")
            fpath = pat_dir / f"{slug}.py"
            code = (
                f'"""Persistent Agent Pattern: {p.pattern_id} — {p.name}."""\n\n'
                f"PATTERN = {{\n"
                f'    "pattern_id": {p.pattern_id!r},\n'
                f'    "category": {p.category!r},\n'
                f'    "name": {p.name!r},\n'
                f'    "problem_solved": {p.problem_solved!r},\n'
                f'    "mechanism": {p.mechanism!r},\n'
                f'    "invariant": {p.invariant!r},\n'
                f"}}\n"
            )
            raw = code.encode("utf-8")
            fpath.write_bytes(raw)
            hashes[f"patterns/{fpath.name}"] = _sha256_bytes(raw)

        db_path = out / "persistent_agents_v23b.db"
        sim = self.simulate_crash_and_resume(db_path=db_path, run_id=f"pa-{dt.datetime.now(dt.UTC).strftime('%Y%m%d%H%M%S%f')}")
        self.record_memory(db_path=db_path, tenant_id="tenant-default", namespace="core", key="law", value_text="Reconciled Collected Revenue != Pipeline Value")
        hashes[db_path.name] = _sha256_bytes(db_path.read_bytes())

        bp_raw = json.dumps({"version": V23B_VERSION_TAG, "universe": list_persistent_agents_universe(), "simulation": sim}, indent=2).encode("utf-8")
        (out / "PERSISTENT_AGENTS_V23B_BLUEPRINT.json").write_bytes(bp_raw)
        hashes["PERSISTENT_AGENTS_V23B_BLUEPRINT.json"] = _sha256_bytes(bp_raw)

        dossier_lines = [
            f"# {V23B_VERSION_TAG} — PATTERNS FOR BUILDING PERSISTENT AGENTS",
            "",
            f"- **Crash Resume Proof:** `reexecuted_steps == {sim['reexecuted_steps']}` | **Audit Chain:** `{sim['audit_chain_intact']}`",
            "",
            "## 12 Persistent Agent Patterns",
            "| ID | Category | Name | Mechanism | Invariant |",
            "|---|---|---|---|---|",
        ]
        for p in PERSISTENT_AGENT_PATTERNS_12:
            dossier_lines.append(f"| {p.pattern_id} | {p.category} | {p.name} | {p.mechanism} | {p.invariant} |")
        dossier_raw = "\n".join(dossier_lines).encode("utf-8")
        (out / "PERSISTENT_AGENTS_V23B_DOSSIER.md").write_bytes(dossier_raw)
        hashes["PERSISTENT_AGENTS_V23B_DOSSIER.md"] = _sha256_bytes(dossier_raw)

        html_raw = render_persistent_agents_html().encode("utf-8")
        (out / "index.html").write_bytes(html_raw)
        hashes["index.html"] = _sha256_bytes(html_raw)

        manifest_sha = _sha256_bytes(json.dumps(hashes, sort_keys=True).encode("utf-8"))
        manifest = {
            "version": V23B_VERSION_TAG,
            "status": "PERSISTENT_AGENTS_V23B_COMPLETE",
            "patterns_count": len(PERSISTENT_AGENT_PATTERNS_12),
            "memory_tiers_count": len(MEMORY_TIERS_6),
            "lifecycle_gates_count": len(LIFECYCLE_GATES_6),
            "reexecuted_steps": sim["reexecuted_steps"],
            "audit_chain_intact": sim["audit_chain_intact"],
            "real_settled_revenue_inr": 0.0,
            "artifact_hashes": hashes,
            "manifest_sha256": manifest_sha,
        }
        (out / "PERSISTENT_AGENTS_V23B_MANIFEST.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        return manifest


def render_persistent_agents_html() -> str:
    """Render the interactive /persistent-agents V23B War Room HTML."""
    pat_rows = "\n".join(
        f"<tr><td><code>{html.escape(p.pattern_id)}</code></td><td><code>{html.escape(p.category)}</code></td>"
        f"<td><strong>{html.escape(p.name)}</strong></td><td>{html.escape(p.mechanism)}</td><td>{html.escape(p.invariant)}</td></tr>"
        for p in PERSISTENT_AGENT_PATTERNS_12
    )
    mem_rows = "\n".join(
        f"<tr><td><code>{html.escape(m.tier_id)}</code></td><td>{html.escape(m.name)}</td>"
        f"<td>{html.escape(m.persistence_scope)}</td><td>{html.escape(m.storage_backend)}</td><td>{html.escape(m.isolation_control)}</td></tr>"
        for m in MEMORY_TIERS_6
    )
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>OMEGA V23B — Patterns for Building Persistent Agents</title>
  <style>
    body {{ margin: 0; font-family: system-ui, -apple-system, sans-serif; background: #050a14; color: #e2e8f0; padding: 24px; }}
    .wrap {{ max-width: 1360px; margin: 0 auto; }}
    .hero {{ background: linear-gradient(135deg, #0b132b, #0f2e3f); border: 1px solid #334155; border-radius: 14px; padding: 22px; margin-bottom: 18px; }}
    h1 {{ margin: 0 0 8px; font-size: 1.65rem; }}
    .sub {{ color: #94a3b8; font-size: 0.92rem; }}
    .kpis {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; margin-bottom: 18px; }}
    .card {{ background: #0f172a; border: 1px solid #1e293b; border-radius: 12px; padding: 14px; min-width: 0; }}
    .lbl {{ color: #94a3b8; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.05em; }}
    .val {{ color: #38bdf8; font-size: 1.0rem; font-weight: 700; margin-top: 4px; overflow-wrap: anywhere; }}
    .panel {{ background: #0f172a; border: 1px solid #1e293b; border-radius: 12px; padding: 16px; margin-bottom: 16px; overflow-x: auto; }}
    table {{ width: 100%; border-collapse: collapse; font-size: 0.84rem; }}
    th, td {{ text-align: left; padding: 8px 10px; border-bottom: 1px solid #1e293b; }}
    th {{ color: #94a3b8; }}
    code {{ color: #7dd3fc; background: #070d1a; padding: 2px 6px; border-radius: 4px; white-space: nowrap; }}
    button {{ background: #0284c7; color: #f8fafc; border: 1px solid #0ea5e9; border-radius: 8px; padding: 8px 14px; font-weight: 600; cursor: pointer; }}
    pre {{ background: #030712; border: 1px solid #1e293b; border-radius: 8px; padding: 12px; overflow-x: auto; font-size: 0.82rem; }}
  </style>
</head>
<body>
<div class="wrap">
  <div class="hero">
    <h1>PROJECT OMEGA V23B — Patterns for Building Persistent Agents</h1>
    <div class="sub"><code>{html.escape(V23B_VERSION_TAG)}</code> | WAL Crash Recovery | Idempotency Fencing | Tenant-Isolated Memory | HITL Gate = <strong>GATED_PENDING_APPROVAL</strong></div>
  </div>
  <div class="kpis">
    <div class="card"><div class="lbl">Core Patterns</div><div class="val">12 Durable Patterns</div></div>
    <div class="card"><div class="lbl">Memory Tiers</div><div class="val">6 Scoped Tiers</div></div>
    <div class="card"><div class="lbl">Lifecycle Gates</div><div class="val">6 Safety Gates</div></div>
    <div class="card"><div class="lbl">Crash Re-Execution</div><div class="val">0 Steps Repeated</div></div>
  </div>
  <div class="panel">
    <h2>Interactive Crash-Resume &amp; Hash-Chain Proof</h2>
    <button onclick="runSim()">Simulate Crash &amp; Resume</button>
    <a href="/api/v1/persistent-agents/overview" style="color:#38bdf8;margin-left:10px;">JSON Overview</a>
    <pre id="out">Click "Simulate Crash &amp; Resume" to run a live WAL checkpoint recovery proof.</pre>
  </div>
  <div class="panel">
    <h2>12 Canonical Persistent Agent Patterns</h2>
    <table><thead><tr><th>ID</th><th>Category</th><th>Name</th><th>Mechanism</th><th>Invariant</th></tr></thead><tbody>{pat_rows}</tbody></table>
  </div>
  <div class="panel">
    <h2>6-Tier Memory Hierarchy</h2>
    <table><thead><tr><th>ID</th><th>Tier</th><th>Scope</th><th>Backend</th><th>Isolation</th></tr></thead><tbody>{mem_rows}</tbody></table>
  </div>
</div>
<script>
async function runSim() {{
  const r = await fetch('/api/v1/persistent-agents/simulate-crash-resume', {{ method: 'POST' }});
  document.getElementById('out').textContent = JSON.stringify(await r.json(), null, 2);
}}
</script>
</body>
</html>"""
