"""V22B Engine: Agent-First Startup & Gemini Autonomous Workforce OS (ADR-0027)."""

from __future__ import annotations

import datetime as dt
import hashlib
import html
import json
import sqlite3
from pathlib import Path
from typing import Any

from omniverse.agent_startup_v22b.universe import (
    DEPLOYMENT_PLAYBOOKS_8,
    GEMINI_WORKFORCE_ROLES_12,
    STARTUP_DEPARTMENTS_10,
    list_agent_first_startup_universe,
)

V22B_VERSION_TAG = "V22,000,000,000.0-AGENT-FIRST-STARTUP-GEMINI-WORKFORCE-OMNIVERSE"
REPO_ROOT = Path(__file__).resolve().parents[3]


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


class AgentFirstStartupV22BEngine:
    """Plans, simulates, audits, and materializes an Agent-First Startup run by a Gemini workforce."""

    def __init__(self, repo_root: Path | None = None) -> None:
        self.repo_root = (repo_root or REPO_ROOT).resolve()

    def get_overview(self) -> dict[str, Any]:
        uni = list_agent_first_startup_universe()
        return {
            "version": V22B_VERSION_TAG,
            "status": "READY",
            "totals": uni["totals"],
            "invariants": uni["invariants"],
            "accounting": {
                "real_settled_revenue_inr": 0.0,
                "pipeline_value_inr": 0.0,
                "settled_vs_pipeline_enforced": True,
            },
            "security_governor": {
                "status": "GATED_PENDING_APPROVAL",
                "live_external_actions_allowed": False,
            },
        }

    def plan_workforce(
        self,
        *,
        startup_name: str = "Apex Agent Labs",
        monthly_token_usd_budget: float = 500.0,
        target_active_clients: int = 5,
        hitl_approved: bool = False,
    ) -> dict[str, Any]:
        """Build a Gemini planner-executor-verifier workforce plan with strict FinOps & HITL gates."""
        if monthly_token_usd_budget <= 0:
            raise ValueError("monthly_token_usd_budget must be > 0")
        if target_active_clients < 0:
            raise ValueError("target_active_clients must be >= 0")

        uni = list_agent_first_startup_universe()
        # Illustrative blended token rate for modeling only (zero guaranteed revenue/margin)
        blended_usd_per_1m_tokens = 0.85
        monthly_tokens_available = round((monthly_token_usd_budget / blended_usd_per_1m_tokens) * 1_000_000)
        tokens_per_client_est = round(monthly_tokens_available / max(target_active_clients, 1))
        avg_retainer_pipeline_inr = 75_000.0
        illustrative_pipeline_inr = round(target_active_clients * avg_retainer_pipeline_inr, 2)

        return {
            "version": V22B_VERSION_TAG,
            "startup_name": startup_name.strip() or "Apex Agent Labs",
            "mode": "SANDBOX_SIMULATION_ONLY",
            "monthly_token_usd_budget": round(monthly_token_usd_budget, 2),
            "estimated_monthly_tokens_at_blended_rate": monthly_tokens_available,
            "tokens_per_client_budget": tokens_per_client_est,
            "target_active_clients": target_active_clients,
            "roles_count": uni["totals"]["roles_count"],
            "departments_count": uni["totals"]["departments_count"],
            "playbooks_count": uni["totals"]["playbooks_count"],
            "model_tier_counts": uni["totals"]["model_tier_counts"],
            "accounting": {
                "real_settled_revenue_inr": 0.0,
                "illustrative_pipeline_value_inr": illustrative_pipeline_inr,
                "settled_vs_pipeline_enforced": True,
                "guaranteed_returns_offered": False,
            },
            "security_governor": {
                "status": "APPROVED_FOR_SIMULATION" if hitl_approved else "GATED_PENDING_APPROVAL",
                "live_external_actions_allowed": False,
                "note": "Live outreach, bank transfers, and cloud deploys always require explicit HITL approval.",
            },
        }

    def simulate_workforce_day(
        self,
        *,
        db_path: Path,
        startup_name: str = "Apex Agent Labs",
        monthly_token_usd_budget: float = 500.0,
    ) -> dict[str, Any]:
        """Run one deterministic hash-chained SQLite WAL autonomous workday simulation."""
        db_path.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(str(db_path))
        try:
            conn.execute("PRAGMA journal_mode=WAL")
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS workforce_runs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    created_at_utc TEXT NOT NULL,
                    startup_name TEXT NOT NULL,
                    departments_count INTEGER NOT NULL,
                    roles_count INTEGER NOT NULL,
                    daily_tokens_budgeted INTEGER NOT NULL,
                    real_settled_revenue_inr REAL NOT NULL,
                    gate_status TEXT NOT NULL,
                    prev_hash TEXT NOT NULL,
                    entry_hash TEXT NOT NULL
                )
                """
            )
            row = conn.execute("SELECT entry_hash FROM workforce_runs ORDER BY id DESC LIMIT 1").fetchone()
            prev_hash = row[0] if row else "GENESIS_V22B_WORKFORCE"
            now_utc = dt.datetime.now(dt.UTC).isoformat()
            daily_tokens = sum(r.daily_token_budget for r in GEMINI_WORKFORCE_ROLES_12)
            payload = {
                "created_at_utc": now_utc,
                "startup_name": startup_name,
                "departments_count": len(STARTUP_DEPARTMENTS_10),
                "roles_count": len(GEMINI_WORKFORCE_ROLES_12),
                "daily_tokens_budgeted": daily_tokens,
                "monthly_token_usd_budget": monthly_token_usd_budget,
                "real_settled_revenue_inr": 0.0,
                "gate_status": "GATED_PENDING_APPROVAL",
                "prev_hash": prev_hash,
            }
            entry_hash = _sha256_bytes(json.dumps(payload, sort_keys=True).encode("utf-8"))
            conn.execute(
                """
                INSERT INTO workforce_runs (
                    created_at_utc, startup_name, departments_count, roles_count,
                    daily_tokens_budgeted, real_settled_revenue_inr, gate_status, prev_hash, entry_hash
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    now_utc,
                    startup_name,
                    len(STARTUP_DEPARTMENTS_10),
                    len(GEMINI_WORKFORCE_ROLES_12),
                    daily_tokens,
                    0.0,
                    "GATED_PENDING_APPROVAL",
                    prev_hash,
                    entry_hash,
                ),
            )
            conn.commit()
            chain_ok = self.verify_hash_chain(db_path=db_path)
            return {
                "mode": "SANDBOX_SIMULATION_ONLY",
                "startup_name": startup_name,
                "roles_executed": len(GEMINI_WORKFORCE_ROLES_12),
                "departments_active": len(STARTUP_DEPARTMENTS_10),
                "daily_tokens_budgeted": daily_tokens,
                "real_settled_revenue_inr": 0.0,
                "live_external_actions_executed": 0,
                "gate_status": "GATED_PENDING_APPROVAL",
                "prev_hash": prev_hash,
                "entry_hash": entry_hash,
                "hash_chain_intact": chain_ok,
            }
        finally:
            conn.close()

    @staticmethod
    def verify_hash_chain(*, db_path: Path) -> bool:
        if not db_path.is_file():
            return False
        conn = sqlite3.connect(str(db_path))
        try:
            rows = conn.execute(
                "SELECT id, prev_hash, entry_hash FROM workforce_runs ORDER BY id ASC"
            ).fetchall()
            if not rows:
                return False
            expected_prev = "GENESIS_V22B_WORKFORCE"
            for _, prev_h, entry_h in rows:
                if prev_h != expected_prev or len(entry_h) != 64:
                    return False
                expected_prev = entry_h
            return True
        finally:
            conn.close()

    def build_everything(self, output_dir: Path | None = None) -> dict[str, Any]:
        """Materialize all 10 department scripts, WAL simulation DB, HTML War Room, Dossier & Manifest."""
        out = (output_dir or (self.repo_root / "agent_startup_v22b_suite")).resolve()
        depts_dir = out / "departments"
        depts_dir.mkdir(parents=True, exist_ok=True)

        artifact_hashes: dict[str, str] = {}
        for d in STARTUP_DEPARTMENTS_10:
            slug = d.dept_id.lower().replace("-", "_")
            script_path = depts_dir / f"{slug}.py"
            code = (
                f'"""Department Blueprint: {d.dept_id} — {d.name}."""\n\n'
                f"DEPARTMENT = {{\n"
                f'    "dept_id": {d.dept_id!r},\n'
                f'    "name": {d.name!r},\n'
                f'    "mandate": {d.mandate!r},\n'
                f'    "primary_kpi": {d.primary_kpi!r},\n'
                f'    "cadence": {d.cadence!r},\n'
                f'    "hitl_required_for": {d.hitl_required_for!r},\n'
                f'    "real_settled_revenue_inr": 0.0,\n'
                f'    "gate_status": "GATED_PENDING_APPROVAL",\n'
                f"}}\n"
            )
            raw = code.encode("utf-8")
            script_path.write_bytes(raw)
            artifact_hashes[f"departments/{script_path.name}"] = _sha256_bytes(raw)

        db_path = out / "agent_startup_v22b.db"
        sim = self.simulate_workforce_day(db_path=db_path)
        artifact_hashes[db_path.name] = _sha256_bytes(db_path.read_bytes())

        bp = self.plan_workforce()
        bp_path = out / "AGENT_STARTUP_V22B_BLUEPRINT.json"
        bp_raw = json.dumps({"blueprint": bp, "universe": list_agent_first_startup_universe(), "simulation": sim}, indent=2).encode("utf-8")
        bp_path.write_bytes(bp_raw)
        artifact_hashes[bp_path.name] = _sha256_bytes(bp_raw)

        dossier_lines = [
            f"# {V22B_VERSION_TAG} — AGENT-FIRST STARTUP & GEMINI WORKFORCE DOSSIER",
            "",
            "- **Mode:** `SANDBOX_SIMULATION_ONLY` | **Settled Cash:** `INR 0.00` | **HITL Gate:** `GATED_PENDING_APPROVAL`",
            "",
            "## 10 Autonomous Startup Departments",
            "| ID | Department | Primary KPI | Cadence | HITL Gate |",
            "|---|---|---|---|---|",
        ]
        for d in STARTUP_DEPARTMENTS_10:
            dossier_lines.append(f"| {d.dept_id} | {d.name} | {d.primary_kpi} | {d.cadence} | {d.hitl_required_for} |")
        dossier_lines.extend(["", "## 12 Gemini Workforce Roles", "| ID | Role | Tier | Permission | Daily Token Budget |", "|---|---|---|---|---:|"])
        for r in GEMINI_WORKFORCE_ROLES_12:
            dossier_lines.append(f"| {r.role_id} | {r.title} | {r.model_tier} | {r.permission_tier} | {r.daily_token_budget:,} |")
        dossier_lines.extend(["", "## 8 Deployment Playbooks", "| ID | Phase | Playbook | Verification Gate |", "|---|---|---|---|"])
        for p in DEPLOYMENT_PLAYBOOKS_8:
            dossier_lines.append(f"| {p.playbook_id} | {p.phase} | {p.title} | {p.verification_gate} |")
        dossier_path = out / "AGENT_STARTUP_V22B_DOSSIER.md"
        dossier_raw = "\n".join(dossier_lines).encode("utf-8")
        dossier_path.write_bytes(dossier_raw)
        artifact_hashes[dossier_path.name] = _sha256_bytes(dossier_raw)

        html_path = out / "index.html"
        html_raw = render_agent_first_startup_html().encode("utf-8")
        html_path.write_bytes(html_raw)
        artifact_hashes[html_path.name] = _sha256_bytes(html_raw)

        manifest_sha = _sha256_bytes(json.dumps(artifact_hashes, sort_keys=True).encode("utf-8"))
        manifest = {
            "version": V22B_VERSION_TAG,
            "status": "AGENT_STARTUP_V22B_COMPLETE",
            "output_dir": str(out),
            "departments_count": len(STARTUP_DEPARTMENTS_10),
            "roles_count": len(GEMINI_WORKFORCE_ROLES_12),
            "playbooks_count": len(DEPLOYMENT_PLAYBOOKS_8),
            "department_scripts_count": len(STARTUP_DEPARTMENTS_10),
            "real_settled_revenue_inr": 0.0,
            "hash_chain_intact": sim["hash_chain_intact"],
            "hitl_gate": "GATED_PENDING_APPROVAL",
            "artifact_hashes": artifact_hashes,
            "manifest_sha256": manifest_sha,
        }
        (out / "AGENT_STARTUP_V22B_MANIFEST.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        return manifest


def render_agent_first_startup_html() -> str:
    """Render the interactive /agent-startup V22B War Room HTML."""
    dept_rows = "\n".join(
        f"<tr><td><code>{html.escape(d.dept_id)}</code></td><td><strong>{html.escape(d.name)}</strong></td>"
        f"<td>{html.escape(d.primary_kpi)}</td><td>{html.escape(d.cadence)}</td><td>{html.escape(d.hitl_required_for)}</td></tr>"
        for d in STARTUP_DEPARTMENTS_10
    )
    role_rows = "\n".join(
        f"<tr><td><code>{html.escape(r.role_id)}</code></td><td>{html.escape(r.title)}</td>"
        f"<td><code>{html.escape(r.model_tier)}</code></td><td><code>{html.escape(r.permission_tier)}</code></td>"
        f"<td>{r.daily_token_budget:,}</td><td>{html.escape(r.escalation_trigger)}</td></tr>"
        for r in GEMINI_WORKFORCE_ROLES_12
    )
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>OMEGA V22B — Agent-First Startup &amp; Gemini Autonomous Workforce</title>
  <style>
    body {{ margin: 0; font-family: system-ui, -apple-system, sans-serif; background: #050a14; color: #e2e8f0; padding: 24px; }}
    .wrap {{ max-width: 1360px; margin: 0 auto; }}
    .hero {{ background: linear-gradient(135deg, #0b132b, #1e1b4b); border: 1px solid #334155; border-radius: 14px; padding: 22px; margin-bottom: 18px; }}
    h1 {{ margin: 0 0 8px; font-size: 1.65rem; }}
    .sub {{ color: #94a3b8; font-size: 0.92rem; }}
    .kpis {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; margin-bottom: 18px; }}
    .card {{ background: #0f172a; border: 1px solid #1e293b; border-radius: 12px; padding: 14px; min-width: 0; }}
    .lbl {{ color: #94a3b8; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.05em; }}
    .val {{ color: #38bdf8; font-size: 1.0rem; font-weight: 700; margin-top: 4px; overflow-wrap: anywhere; }}
    .amber {{ color: #f59e0b; }}
    .panel {{ background: #0f172a; border: 1px solid #1e293b; border-radius: 12px; padding: 16px; margin-bottom: 16px; overflow-x: auto; }}
    table {{ width: 100%; border-collapse: collapse; font-size: 0.84rem; }}
    th, td {{ text-align: left; padding: 8px 10px; border-bottom: 1px solid #1e293b; }}
    th {{ color: #94a3b8; }}
    code {{ color: #7dd3fc; background: #070d1a; padding: 2px 6px; border-radius: 4px; white-space: nowrap; }}
    button, input {{ background: #070d1a; color: #e2e8f0; border: 1px solid #334155; border-radius: 8px; padding: 8px 12px; }}
    button {{ background: #0284c7; border-color: #0ea5e9; font-weight: 600; cursor: pointer; }}
    pre {{ background: #030712; border: 1px solid #1e293b; border-radius: 8px; padding: 12px; overflow-x: auto; font-size: 0.82rem; }}
  </style>
</head>
<body>
<div class="wrap">
  <div class="hero">
    <h1>PROJECT OMEGA V22B — Agent-First Startup &amp; Gemini Autonomous Workforce</h1>
    <div class="sub"><code>{html.escape(V22B_VERSION_TAG)}</code> | Reconciled Collected Revenue = <strong>INR 0.00</strong> (isolated from Pipeline) | SecurityGovernor = <strong>GATED_PENDING_APPROVAL</strong></div>
  </div>
  <div class="kpis">
    <div class="card"><div class="lbl">Departments</div><div class="val">10 Autonomous Units</div></div>
    <div class="card"><div class="lbl">Gemini Workforce</div><div class="val">12 Tiered Roles</div></div>
    <div class="card"><div class="lbl">Deploy Playbooks</div><div class="val">8 Production Gates</div></div>
    <div class="card"><div class="lbl">External Actions</div><div class="val amber">GATED_PENDING_APPROVAL</div></div>
  </div>
  <div class="panel">
    <h2>Workforce Budget &amp; Unit Economics Simulator (Sandbox Only)</h2>
    <input id="sname" value="Apex Agent Labs" />
    <input id="budget" type="number" value="500" />
    <input id="clients" type="number" value="5" />
    <button onclick="runPlan()">Plan Workforce</button>
    <a href="/api/v1/agent-startup/overview" style="color:#38bdf8;margin-left:10px;">JSON Overview</a>
    <pre id="out">Click "Plan Workforce" to simulate token budgets &amp; HITL-gated pipeline.</pre>
  </div>
  <div class="panel">
    <h2>10 Autonomous Startup Departments</h2>
    <table><thead><tr><th>ID</th><th>Name</th><th>Primary KPI</th><th>Cadence</th><th>HITL Gate</th></tr></thead><tbody>{dept_rows}</tbody></table>
  </div>
  <div class="panel">
    <h2>12 Gemini Autonomous Workforce Roles</h2>
    <table><thead><tr><th>ID</th><th>Role</th><th>Model Tier</th><th>Permission</th><th>Daily Tokens</th><th>Escalation</th></tr></thead><tbody>{role_rows}</tbody></table>
  </div>
</div>
<script>
async function runPlan() {{
  const name = encodeURIComponent(document.getElementById('sname').value);
  const budget = encodeURIComponent(document.getElementById('budget').value);
  const clients = encodeURIComponent(document.getElementById('clients').value);
  const r = await fetch(`/api/v1/agent-startup/plan?startup_name=${{name}}&monthly_token_usd_budget=${{budget}}&target_active_clients=${{clients}}`);
  document.getElementById('out').textContent = JSON.stringify(await r.json(), null, 2);
}}
</script>
</body>
</html>"""
