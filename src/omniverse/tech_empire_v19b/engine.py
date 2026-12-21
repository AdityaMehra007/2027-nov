"""PROJECT OMEGA V19B — Global Tech Empire, GCC, MNC & Startup Blueprint, Simulation & Build Engine (ADR-0026)."""

from __future__ import annotations

import hashlib
import html
import json
import sqlite3
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from omniverse.tech_empire_v19b.universe import (
    CORE_COMPANY_ENGINES_12,
    FLAGSHIP_PROJECTS_24,
    GCC_MNC_STARTUP_ARCHETYPES_18,
    list_full_tech_empire_universe,
)

REPO_ROOT = Path(__file__).resolve().parents[3]
V19B_VERSION_TAG = "V19,000,000,000.0-GLOBAL-TECH-EMPIRE-GCC-MNC-STARTUP-OS-OMNIVERSE"

_VALID_COMPANY_MODES = frozenset({"GCC", "MNC", "STARTUP", "HYBRID_EMPIRE"})
_VALID_SCALE_TIERS = frozenset({"SEED", "GROWTH", "HYPERSCALE", "GLOBAL_CONGLOMERATE"})

_SCALE_PROFILES: dict[str, dict[str, Any]] = {
    "SEED": {
        "target_headcount": 12,
        "regions": 1,
        "monthly_burn_pct": 0.08,
        "target_slo_pct": 99.5,
        "recommended_engines": 6,
    },
    "GROWTH": {
        "target_headcount": 120,
        "regions": 2,
        "monthly_burn_pct": 0.06,
        "target_slo_pct": 99.9,
        "recommended_engines": 9,
    },
    "HYPERSCALE": {
        "target_headcount": 2500,
        "regions": 6,
        "monthly_burn_pct": 0.045,
        "target_slo_pct": 99.99,
        "recommended_engines": 12,
    },
    "GLOBAL_CONGLOMERATE": {
        "target_headcount": 25000,
        "regions": 18,
        "monthly_burn_pct": 0.035,
        "target_slo_pct": 99.995,
        "recommended_engines": 12,
    },
}

_MODE_BUDGET_ALLOCATION: dict[str, dict[str, float]] = {
    "GCC": {
        "PLATFORM_AND_CLOUD": 30.0,
        "AI_AND_DATA_HUB": 25.0,
        "CYBER_SOC_COMPLIANCE": 20.0,
        "RELIABILITY_FINOPS": 15.0,
        "TALENT_DEVEX": 10.0,
    },
    "MNC": {
        "CORE_INFRA_AND_SILICON": 28.0,
        "PRODUCT_AND_ECOSYSTEM": 24.0,
        "FRONTIER_AI_RND": 20.0,
        "GLOBAL_SECURITY_TRUST": 14.0,
        "GLOBAL_GTM_PARTNERS": 14.0,
    },
    "STARTUP": {
        "CORE_PRODUCT_WEDGE": 38.0,
        "AI_AUTOMATION_LEVER": 22.0,
        "GTM_DISTRIBUTION": 22.0,
        "SECURITY_COMPLIANCE": 10.0,
        "RUNWAY_RESERVE": 8.0,
    },
    "HYBRID_EMPIRE": {
        "FOUNDATIONAL_SYSTEMS_PAST": 18.0,
        "HYPERSCALE_CLOUD_PRESENT": 30.0,
        "FRONTIER_AI_FUTURE": 24.0,
        "SECURITY_AND_COMPLIANCE": 14.0,
        "GLOBAL_GTM_AND_RUNWAY": 14.0,
    },
}


def _utc_now_iso() -> str:
    return datetime.now(tz=UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_file(path: Path) -> str:
    return _sha256_bytes(path.read_bytes())


def _ensure_tech_empire_schema(conn: sqlite3.Connection) -> None:
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA synchronous=NORMAL;")
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS flagship_projects_24 (
            project_id TEXT PRIMARY KEY,
            era TEXT NOT NULL,
            domain TEXT NOT NULL,
            name TEXT NOT NULL,
            primary_language_stack TEXT NOT NULL,
            architecture_pattern TEXT NOT NULL,
            key_invariant TEXT NOT NULL,
            enterprise_moat TEXT NOT NULL,
            complexity_tier TEXT NOT NULL
        );
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS org_archetypes_18 (
            org_id TEXT PRIMARY KEY,
            org_type TEXT NOT NULL,
            name TEXT NOT NULL,
            primary_mandate TEXT NOT NULL,
            core_teams TEXT NOT NULL,
            north_star_kpi TEXT NOT NULL,
            revenue_or_value_model TEXT NOT NULL,
            automation_lever TEXT NOT NULL
        );
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS company_engines_12 (
            engine_id TEXT PRIMARY KEY,
            layer TEXT NOT NULL,
            name TEXT NOT NULL,
            responsibility TEXT NOT NULL,
            reliability_target TEXT NOT NULL,
            security_control TEXT NOT NULL
        );
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS empire_simulations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            created_at TEXT NOT NULL,
            company_mode TEXT NOT NULL,
            target_scale TEXT NOT NULL,
            budget_usd REAL NOT NULL,
            selected_projects_count INTEGER NOT NULL,
            selected_orgs_count INTEGER NOT NULL,
            hitl_status TEXT NOT NULL,
            real_settled_revenue_inr REAL NOT NULL,
            prev_hash TEXT NOT NULL,
            entry_hash TEXT NOT NULL
        );
        """
    )


def _seed_catalog_tables(conn: sqlite3.Connection) -> None:
    conn.executemany(
        """
        INSERT OR REPLACE INTO flagship_projects_24
        (project_id, era, domain, name, primary_language_stack, architecture_pattern, key_invariant, enterprise_moat, complexity_tier)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        [
            (
                p.project_id, p.era, p.domain, p.name, p.primary_language_stack,
                p.architecture_pattern, p.key_invariant, p.enterprise_moat, p.complexity_tier,
            )
            for p in FLAGSHIP_PROJECTS_24
        ],
    )
    conn.executemany(
        """
        INSERT OR REPLACE INTO org_archetypes_18
        (org_id, org_type, name, primary_mandate, core_teams, north_star_kpi, revenue_or_value_model, automation_lever)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        [
            (
                o.org_id, o.org_type, o.name, o.primary_mandate, o.core_teams,
                o.north_star_kpi, o.revenue_or_value_model, o.automation_lever,
            )
            for o in GCC_MNC_STARTUP_ARCHETYPES_18
        ],
    )
    conn.executemany(
        """
        INSERT OR REPLACE INTO company_engines_12
        (engine_id, layer, name, responsibility, reliability_target, security_control)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        [
            (e.engine_id, e.layer, e.name, e.responsibility, e.reliability_target, e.security_control)
            for e in CORE_COMPANY_ENGINES_12
        ],
    )


def _verify_simulation_hash_chain(conn: sqlite3.Connection) -> bool:
    rows = conn.execute(
        """
        SELECT created_at, company_mode, target_scale, budget_usd,
               selected_projects_count, selected_orgs_count, hitl_status,
               real_settled_revenue_inr, prev_hash, entry_hash
        FROM empire_simulations
        ORDER BY id ASC
        """
    ).fetchall()
    prev = "GENESIS"
    for row in rows:
        created_at, mode, scale, budget, n_proj, n_orgs, hitl, settled, row_prev, row_hash = row
        if row_prev != prev:
            return False
        payload = f"{created_at}|{mode}|{scale}|{budget:.2f}|{n_proj}|{n_orgs}|{hitl}|{settled:.2f}|{row_prev}"
        expected = _sha256_bytes(payload.encode("utf-8"))
        if expected != row_hash:
            return False
        prev = row_hash
    return True


def _render_project_blueprint_script(project_id: str) -> str:
    proj = next(p for p in FLAGSHIP_PROJECTS_24 if p.project_id == project_id)
    return f'''"""Runnable Blueprint Spec: {proj.project_id} — {proj.name} (PROJECT OMEGA V19B)."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class BlueprintSpec:
    project_id: str
    era: str
    domain: str
    name: str
    primary_language_stack: str
    architecture_pattern: str
    key_invariant: str
    enterprise_moat: str
    complexity_tier: str
    execution_mode: str = "SANDBOX_BLUEPRINT_ONLY"
    real_settled_revenue_inr: float = 0.0
    hitl_gate_status: str = "GATED_PENDING_APPROVAL"


def build_spec() -> dict[str, object]:
    spec = BlueprintSpec(
        project_id={proj.project_id!r},
        era={proj.era!r},
        domain={proj.domain!r},
        name={proj.name!r},
        primary_language_stack={proj.primary_language_stack!r},
        architecture_pattern={proj.architecture_pattern!r},
        key_invariant={proj.key_invariant!r},
        enterprise_moat={proj.enterprise_moat!r},
        complexity_tier={proj.complexity_tier!r},
    )
    return asdict(spec)


if __name__ == "__main__":
    print(json.dumps(build_spec(), indent=2))
'''


class TechEmpireV19BEngine:
    """Orchestrates V19B Tech Empire blueprints, hash-chained simulations & full suite builds."""

    def __init__(self, repo_root: Path | None = None) -> None:
        self.repo_root = (repo_root or REPO_ROOT).resolve()

    def get_overview(self) -> dict[str, Any]:
        uni = list_full_tech_empire_universe()
        return {
            "version": V19B_VERSION_TAG,
            "status": "READY",
            "totals": uni["totals"],
            "invariants": uni["invariants"],
            "supported_company_modes": sorted(_VALID_COMPANY_MODES),
            "supported_scale_tiers": sorted(_VALID_SCALE_TIERS),
            "flagship_projects_24": uni["flagship_projects_24"],
            "org_archetypes_18": uni["org_archetypes_18"],
            "company_engines_12": uni["company_engines_12"],
        }

    def architect_company_blueprint(
        self,
        *,
        company_mode: str = "HYBRID_EMPIRE",
        target_scale: str = "HYPERSCALE",
        budget_usd: float = 10_000_000.0,
        hitl_approved: bool = False,
    ) -> dict[str, Any]:
        """Deterministically synthesize a GCC/MNC/Startup or Hybrid Global Tech Empire blueprint."""
        mode = company_mode.strip().upper()
        scale = target_scale.strip().upper()
        if mode not in _VALID_COMPANY_MODES:
            raise ValueError(f"Unsupported company_mode '{company_mode}'. Valid: {sorted(_VALID_COMPANY_MODES)}")
        if scale not in _VALID_SCALE_TIERS:
            raise ValueError(f"Unsupported target_scale '{target_scale}'. Valid: {sorted(_VALID_SCALE_TIERS)}")
        if budget_usd <= 0.0:
            raise ValueError("budget_usd must be strictly positive.")

        profile = _SCALE_PROFILES[scale]
        alloc_pct = _MODE_BUDGET_ALLOCATION[mode]
        budget_breakdown_usd = {k: round(budget_usd * (v / 100.0), 2) for k, v in alloc_pct.items()}

        if mode == "HYBRID_EMPIRE":
            selected_orgs = list(GCC_MNC_STARTUP_ARCHETYPES_18)
            selected_projects = list(FLAGSHIP_PROJECTS_24)
        else:
            selected_orgs = [o for o in GCC_MNC_STARTUP_ARCHETYPES_18 if o.org_type == mode]
            if mode == "GCC":
                selected_projects = [p for p in FLAGSHIP_PROJECTS_24 if p.era in {"PAST", "PRESENT"}]
            elif mode == "STARTUP":
                selected_projects = [p for p in FLAGSHIP_PROJECTS_24 if p.era in {"PRESENT", "FUTURE"}]
            else:
                selected_projects = list(FLAGSHIP_PROJECTS_24)

        selected_engines = list(CORE_COMPANY_ENGINES_12[: profile["recommended_engines"]])
        est_monthly_burn_usd = round(budget_usd * profile["monthly_burn_pct"], 2)
        est_runway_months = round(budget_usd / est_monthly_burn_usd, 1)

        return {
            "version": V19B_VERSION_TAG,
            "mode": "SANDBOX_SIMULATION_ONLY",
            "company_mode": mode,
            "target_scale": scale,
            "budget_usd": round(budget_usd, 2),
            "budget_allocation_pct": alloc_pct,
            "budget_breakdown_usd": budget_breakdown_usd,
            "estimated_monthly_burn_usd": est_monthly_burn_usd,
            "estimated_runway_months": est_runway_months,
            "target_headcount": profile["target_headcount"],
            "global_regions": profile["regions"],
            "target_slo_pct": profile["target_slo_pct"],
            "selected_projects_count": len(selected_projects),
            "selected_projects": [p.project_id for p in selected_projects],
            "selected_orgs_count": len(selected_orgs),
            "selected_orgs": [o.org_id for o in selected_orgs],
            "selected_engines_count": len(selected_engines),
            "selected_engines": [e.engine_id for e in selected_engines],
            "accounting": {
                "settled_vs_pipeline_enforced": True,
                "real_settled_revenue_inr": 0.0,
                "simulated_pipeline_value_usd": round(budget_usd * 2.4, 2),
            },
            "security_governor": {
                "status": "APPROVED" if hitl_approved else "GATED_PENDING_APPROVAL",
                "hitl_approved": bool(hitl_approved),
                "live_infra_provisioning_allowed": bool(hitl_approved),
                "pending_actions_queue_enforced": True,
            },
        }

    def run_empire_simulation(
        self,
        *,
        company_mode: str = "HYBRID_EMPIRE",
        target_scale: str = "HYPERSCALE",
        budget_usd: float = 10_000_000.0,
        db_path: Path | str | None = None,
        hitl_approved: bool = False,
    ) -> dict[str, Any]:
        """Record a deterministic, hash-chained SQLite WAL simulation entry."""
        bp = self.architect_company_blueprint(
            company_mode=company_mode,
            target_scale=target_scale,
            budget_usd=budget_usd,
            hitl_approved=hitl_approved,
        )
        target_db = Path(db_path) if db_path is not None else (self.repo_root / "tech_empire_v19b_suite" / "tech_empire_v19b.db")
        target_db.parent.mkdir(parents=True, exist_ok=True)

        created_at = _utc_now_iso()
        with closing(sqlite3.connect(target_db)) as conn:
            _ensure_tech_empire_schema(conn)
            _seed_catalog_tables(conn)
            last = conn.execute("SELECT entry_hash FROM empire_simulations ORDER BY id DESC LIMIT 1").fetchone()
            prev_hash = last[0] if last else "GENESIS"
            hitl_status = bp["security_governor"]["status"]
            real_settled = 0.0
            payload = (
                f"{created_at}|{bp['company_mode']}|{bp['target_scale']}|{bp['budget_usd']:.2f}|"
                f"{bp['selected_projects_count']}|{bp['selected_orgs_count']}|{hitl_status}|{real_settled:.2f}|{prev_hash}"
            )
            entry_hash = _sha256_bytes(payload.encode("utf-8"))
            conn.execute(
                """
                INSERT INTO empire_simulations
                (created_at, company_mode, target_scale, budget_usd, selected_projects_count,
                 selected_orgs_count, hitl_status, real_settled_revenue_inr, prev_hash, entry_hash)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    created_at,
                    bp["company_mode"],
                    bp["target_scale"],
                    bp["budget_usd"],
                    bp["selected_projects_count"],
                    bp["selected_orgs_count"],
                    hitl_status,
                    real_settled,
                    prev_hash,
                    entry_hash,
                ),
            )
            conn.commit()
            chain_ok = _verify_simulation_hash_chain(conn)

        return {
            **bp,
            "simulation_db_path": str(target_db),
            "live_infra_deployments_executed": 0,
            "entry_hash": entry_hash,
            "prev_hash": prev_hash,
            "hash_chain_intact": chain_ok,
        }

    def build_everything(self, output_dir: Path | str = "tech_empire_v19b_suite") -> dict[str, Any]:
        """Materialize DB, 24 runnable project blueprints, HTML War Room, JSON/MD dossier & SHA-256 manifest."""
        out_dir = Path(output_dir)
        if not out_dir.is_absolute():
            out_dir = self.repo_root / out_dir
        out_dir.mkdir(parents=True, exist_ok=True)

        projects_dir = out_dir / "projects"
        projects_dir.mkdir(parents=True, exist_ok=True)
        for p in FLAGSHIP_PROJECTS_24:
            slug = p.project_id.lower().replace("-", "_")
            (projects_dir / f"{slug}.py").write_text(_render_project_blueprint_script(p.project_id), encoding="utf-8")

        db_path = out_dir / "tech_empire_v19b.db"
        sim = self.run_empire_simulation(
            company_mode="HYBRID_EMPIRE",
            target_scale="GLOBAL_CONGLOMERATE",
            budget_usd=100_000_000.0,
            db_path=db_path,
            hitl_approved=False,
        )

        blueprint_path = out_dir / "TECH_EMPIRE_V19B_BLUEPRINT.json"
        blueprint_path.write_text(json.dumps(sim, indent=2), encoding="utf-8")

        dossier_lines = [
            f"# PROJECT OMEGA V19B — GLOBAL TECH EMPIRE DOSSIER ({V19B_VERSION_TAG})",
            "",
            f"- **Flagship Projects (PAST/PRESENT/FUTURE):** {len(FLAGSHIP_PROJECTS_24)}",
            f"- **GCC / MNC / Startup Archetypes:** {len(GCC_MNC_STARTUP_ARCHETYPES_18)}",
            f"- **Core Company Engines:** {len(CORE_COMPANY_ENGINES_12)}",
            f"- **Hash-Chain Integrity:** `{sim['hash_chain_intact']}`",
            "- **Reconciled Collected Revenue:** `INR 0.00` (simulation isolated)",
            "- **SecurityGovernor HITL Gate:** `GATED_PENDING_APPROVAL`",
            "",
            "## 24 Flagship Projects",
        ]
        for p in FLAGSHIP_PROJECTS_24:
            dossier_lines.append(f"- **{p.project_id} [{p.era}]** {p.name} — `{p.primary_language_stack}` | *{p.architecture_pattern}*")
        dossier_lines.append("")
        dossier_lines.append("## 18 GCC / MNC / Startup Archetypes")
        for o in GCC_MNC_STARTUP_ARCHETYPES_18:
            dossier_lines.append(f"- **{o.org_id} [{o.org_type}]** {o.name} — KPI: {o.north_star_kpi}")
        dossier_path = out_dir / "TECH_EMPIRE_V19B_DOSSIER.md"
        dossier_path.write_text("\n".join(dossier_lines), encoding="utf-8")

        html_path = out_dir / "index.html"
        html_path.write_text(render_tech_empire_v19b_html(), encoding="utf-8")

        file_hashes: dict[str, str] = {}
        for fp in sorted(out_dir.rglob("*")):
            if fp.is_file() and fp.name != "TECH_EMPIRE_V19B_MANIFEST.json":
                file_hashes[str(fp.relative_to(out_dir)).replace("\\", "/")] = _sha256_file(fp)

        manifest_sha = _sha256_bytes(json.dumps(file_hashes, sort_keys=True).encode("utf-8"))
        manifest: dict[str, Any] = {
            "version": V19B_VERSION_TAG,
            "status": "TECH_EMPIRE_V19B_COMPLETE",
            "generated_at": _utc_now_iso(),
            "output_dir": str(out_dir),
            "flagship_projects_count": len(FLAGSHIP_PROJECTS_24),
            "org_archetypes_count": len(GCC_MNC_STARTUP_ARCHETYPES_18),
            "company_engines_count": len(CORE_COMPANY_ENGINES_12),
            "project_scripts_count": len(FLAGSHIP_PROJECTS_24),
            "real_settled_revenue_inr": 0.0,
            "hash_chain_intact": sim["hash_chain_intact"],
            "file_count": len(file_hashes),
            "manifest_sha256": manifest_sha,
            "files": file_hashes,
        }
        (out_dir / "TECH_EMPIRE_V19B_MANIFEST.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        return manifest


def render_tech_empire_v19b_html() -> str:
    """Render the interactive V19B Global Tech Empire, GCC, MNC & Startup War Room HTML."""
    proj_rows = "".join(
        f"<tr><td><code>{html.escape(p.project_id)}</code></td>"
        f"<td><span class='tag'>{html.escape(p.era)}</span></td>"
        f"<td>{html.escape(p.name)}</td>"
        f"<td>{html.escape(p.primary_language_stack)}</td>"
        f"<td>{html.escape(p.architecture_pattern)}</td></tr>"
        for p in FLAGSHIP_PROJECTS_24
    )
    org_rows = "".join(
        f"<tr><td><code>{html.escape(o.org_id)}</code></td>"
        f"<td><span class='tag'>{html.escape(o.org_type)}</span></td>"
        f"<td>{html.escape(o.name)}</td>"
        f"<td>{html.escape(o.north_star_kpi)}</td>"
        f"<td>{html.escape(o.automation_lever)}</td></tr>"
        for o in GCC_MNC_STARTUP_ARCHETYPES_18
    )
    eng_rows = "".join(
        f"<tr><td><code>{html.escape(e.engine_id)}</code></td>"
        f"<td>{html.escape(e.layer)}</td>"
        f"<td>{html.escape(e.name)}</td>"
        f"<td>{html.escape(e.reliability_target)}</td>"
        f"<td>{html.escape(e.security_control)}</td></tr>"
        for e in CORE_COMPANY_ENGINES_12
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>PROJECT OMEGA V19B — Global Tech Empire, GCC, MNC &amp; Startup OS</title>
  <style>
    body {{ font-family: system-ui, -apple-system, sans-serif; background:#0b1020; color:#e5ecff; margin:0; padding:24px; }}
    .banner {{ background:#141d38; border:1px solid #2b3d70; border-radius:10px; padding:20px; margin-bottom:20px; }}
    .kpi-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(180px,1fr)); gap:12px; margin-bottom:20px; }}
    .kpi {{ background:#111931; border:1px solid #253463; border-radius:8px; padding:14px; }}
    .kpi .v {{ font-size:24px; font-weight:700; color:#7dd3fc; }}
    table {{ width:100%; border-collapse:collapse; margin-bottom:24px; background:#0f162b; border:1px solid #24335e; }}
    th, td {{ padding:10px 12px; border-bottom:1px solid #1f2b4f; text-align:left; font-size:13px; }}
    th {{ background:#162142; color:#93c5fd; }}
    .tag {{ background:#1e3a8a; color:#dbeafe; padding:2px 8px; border-radius:999px; font-size:11px; }}
    h2 {{ color:#bfdbfe; margin-top:24px; }}
    code {{ color:#6ee7b7; }}
  </style>
</head>
<body>
  <div class="banner">
    <h1>PROJECT OMEGA V19B — Global Tech Empire, GCC, MNC &amp; Startup OS</h1>
    <p>{html.escape(V19B_VERSION_TAG)} | <strong>Mode:</strong> SANDBOX_SIMULATION_ONLY | <strong>HITL:</strong> GATED_PENDING_APPROVAL | <strong>Reconciled Collected Revenue:</strong> INR 0.00</p>
  </div>
  <div class="kpi-grid">
    <div class="kpi"><div>Flagship Projects</div><div class="v">24</div><div>8 Past · 8 Present · 8 Future</div></div>
    <div class="kpi"><div>Org Archetypes</div><div class="v">18</div><div>6 GCC · 6 MNC · 6 Startup</div></div>
    <div class="kpi"><div>Core Engines</div><div class="v">12</div><div>L0 Trust → L11 HITL Gov</div></div>
    <div class="kpi"><div>Ledger Isolation</div><div class="v">INR 0.00</div><div>Settled ≠ Pipeline</div></div>
  </div>
  <h2>24 Past / Present / Future Flagship Projects</h2>
  <table><thead><tr><th>ID</th><th>Era</th><th>Project</th><th>Stack</th><th>Pattern</th></tr></thead><tbody>{proj_rows}</tbody></table>
  <h2>18 GCC / MNC / Startup Archetypes</h2>
  <table><thead><tr><th>ID</th><th>Type</th><th>Archetype</th><th>North-Star KPI</th><th>Automation Lever</th></tr></thead><tbody>{org_rows}</tbody></table>
  <h2>12 Core Tech-Company Engines</h2>
  <table><thead><tr><th>ID</th><th>Layer</th><th>Engine</th><th>SLO</th><th>Security Control</th></tr></thead><tbody>{eng_rows}</tbody></table>
</body>
</html>"""


__all__ = [
    "V19B_VERSION_TAG",
    "TechEmpireV19BEngine",
    "render_tech_empire_v19b_html",
]
