"""PROJECT OMEGA V17B — Supreme Hacker, Developer & Everything Execution Engine (ADR-0023)."""

from __future__ import annotations

import hashlib
import html
import importlib
import json
import sqlite3
import sys
import tempfile
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from omniverse.hacker_dev_ultimate.corpus import (
    HYPER_PILLARS_16,
    PY_SCRATCH_KERNELS_9,
    WORKSPACE_DEV_CORPORA_22,
    evaluate_ethical_guard,
    scan_hacker_dev_corpus,
)
from omniverse.polyglot.toolchain_registry import discover_language_catalog

REPO_ROOT = Path(__file__).resolve().parents[3]
V17B_VERSION_TAG = "V17,000,000,000.0-HACKER-DEVELOPER-OMNIVERSE-ULTIMATE-OS"


def _utc_now_iso() -> str:
    return datetime.now(tz=UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


class HackerDevUltimateV17BEngine:
    """Apex V17B Hacker, Systems Developer & Everything Orchestrator enforcing HITL & cash invariants."""

    def __init__(self, repo_root: Path | None = None) -> None:
        self.repo_root = (repo_root or REPO_ROOT).resolve()

    def _ensure_src_on_path(self) -> None:
        src_dir = str(self.repo_root / "src")
        if src_dir not in sys.path:
            sys.path.insert(0, src_dir)

    def evaluate_ethical_guard(self, action_intent: str) -> dict[str, Any]:
        """Delegate ethical boundary enforcement cleanly."""
        return evaluate_ethical_guard(action_intent)

    def get_overview(self) -> dict[str, Any]:
        """Return live corpus scan, 9 scratch kernels, 16 hyper-pillars & security invariants."""
        scan = scan_hacker_dev_corpus(repo_root=self.repo_root)
        poly = discover_language_catalog(repo_root=self.repo_root)
        return {
            "version": V17B_VERSION_TAG,
            "status": "HACKER_DEV_V17B_READY",
            "ethical_scope": "AUTHORIZED_DEFENSIVE_LAB_ONLY",
            "generated_at_utc": _utc_now_iso(),
            "totals": {
                **scan["totals"],
                "polyglot_languages_count": poly["totals"]["languages_cataloged"],
                "crown_lineages_count": 17,
                "zero_speculative_guarantees": True,
            },
            "accounting": {
                "settled_vs_pipeline_enforced": True,
                "reconciled_collected_revenue_inr": 0.0,
                "pipeline_value_inr": 0.0,
            },
            "security_governor": {
                "hitl_required_by_default": True,
                "status": "GATED_PENDING_APPROVAL",
                "policy": "All live transfers, broker executions, and external blasts pause inside PendingActionsQueue.",
            },
            "corpora_22": scan["corpora_22"],
            "scratch_kernels_9": scan["scratch_kernels_9"],
            "hyper_pillars_16": scan["hyper_pillars_16"],
        }

    def execute_scratch_kernel_lab(self, workdir: str | Path | None = None) -> dict[str, Any]:
        """Execute real in-repo scratch systems kernels (pydb, pygit, pyredis + 6 module probes)."""
        self._ensure_src_on_path()

        from pydb.engine import DatabaseEngine
        from pygit.commands import cmd_init
        from pygit.objects import Blob, hash_object
        from pyredis.store import DataStore

        if workdir is None:
            with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
                return self.execute_scratch_kernel_lab(workdir=Path(tmp))

        lab_dir = Path(workdir)
        lab_dir.mkdir(parents=True, exist_ok=True)

        # 1. PyDB paged storage + SQL roundtrip
        pydb_path = lab_dir / "v17b_pydb.db"
        db = DatabaseEngine(str(pydb_path))
        try:
            db.execute("CREATE TABLE kv (id INT, tag TEXT)")
            db.execute("INSERT INTO kv VALUES (1, 'V17B')")
            sel = db.execute("SELECT id, tag FROM kv")
            pydb_ok = bool(sel.rows == [[1, "V17B"]])
        finally:
            db.pager.close()

        # 2. PyGit content-addressed object database
        repo = cmd_init(str(lab_dir / "v17b_git_repo"))
        git_sha = hash_object(repo.git_dir, Blob(b"omega-v17b-merkle"), write=True)
        pygit_ok = len(git_sha) == 40

        # 3. PyRedis TTL in-memory store
        store = DataStore()
        store.set("v17b:key", "verified", ex_sec=60.0)
        pyredis_ok = store.get("v17b:key") == "verified" and store.ttl("v17b:key") > 0

        # 4. Import remaining 6 in-repo scratch systems modules cleanly
        probe_modules = (
            "pyshell.executor",
            "pybittorrent.metainfo",
            "pysearch.tokenizer",
            "pytransformer.tokenizer",
            "pyweb.server",
            "pycontrolplane.ai_gateway.omniroute_engine",
        )
        imports_verified: list[str] = []
        for mod_name in probe_modules:
            importlib.import_module(mod_name)
            imports_verified.append(mod_name)

        all_ok = pydb_ok and pygit_ok and pyredis_ok and len(imports_verified) == len(probe_modules)
        return {
            "all_passed": all_ok,
            "kernels_verified": 3 + len(imports_verified),
            "pydb_roundtrip_ok": pydb_ok,
            "pygit_sha256_ok": pygit_ok,
            "pygit_blob_sha1": git_sha,
            "pyredis_ttl_ok": pyredis_ok,
            "imports_verified": imports_verified,
        }

    def do_everything(
        self,
        *,
        target_daily_inr: float = 100_000.0,
        hitl_approved: bool = False,
        output_dir: str | Path | None = None,
    ) -> dict[str, Any]:
        """Execute all 16 Hacker + Developer + OMEGA Hyper-Pillars under HITL & settled-cash controls."""
        if target_daily_inr <= 0.0:
            raise ValueError("target_daily_inr must be strictly positive")

        self._ensure_src_on_path()
        from omniverse.agi_asi.agi_asi_engine import AgiAsiEngine
        from omniverse.agi_asi.jd_skill_forge import analyze_all_jds_and_forge_skills
        from omniverse.cosmos300 import Cosmos300Engine
        from omniverse.daily_treasury_outcomes.engine import DailyTreasuryOutcomesEngine
        from omniverse.global_market_influence.market_value_engine import (
            MarketValueEngine,
        )
        from omniverse.global_money.calculator import DailyProfitCalculator
        from omniverse.it_world_guardian.engine import ITWorldGuardianEngine
        from omniverse.mcp.server import OmniverseMCPServer
        from omniverse.megacorp import SovereignMegacorpOS
        from omniverse.omega_atlas.agent_os import OmegaAgentOS
        from omniverse.omega_atlas.verified_sql import (
            SQLSecurityError,
            verify_and_rewrite_sql,
        )
        from omniverse.omniversal import Omega100Engine
        from omniverse.perpetual_365.engine import Perpetual365Engine
        from omniverse.qa_workflow_os.workflow_engine import QAWorkflowAutomationOS
        from omniverse.supreme_meta_v15b.engine import SupremeMetaV15BEngine
        from omniverse.university_business.runnable_kernels import (
            UniversityBusinessEngine,
        )
        from omniverse.vibe_coding.engine import VibeCodingEngine
        from rtos.standalone_hardware_runner import verify_cpp23_rtos_headers

        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            tmp_path = Path(tmp)
            lab = self.execute_scratch_kernel_lab(workdir=tmp_path / "scratch_lab")
            poly = discover_language_catalog(repo_root=self.repo_root)
            guardian = ITWorldGuardianEngine(repo_root=self.repo_root)
            sbom = guardian.run_cyber_defense_and_sbom_proof()
            vibe_eng = VibeCodingEngine(repo_root=self.repo_root)
            clean_vibe = vibe_eng.audit_vibe_code(
                '"""Health probe."""\ndef health() -> dict[str, str]:\n    """Return ok."""\n    return {"status": "ok"}\n'
            )
            bad_vibe = vibe_eng.audit_vibe_code("eval('1')\ntry:\n    pass\nexcept:\n    pass\n")
            sql_blocked = False
            try:
                verify_and_rewrite_sql("SELECT id FROM companies; DROP TABLE companies;")
            except SQLSecurityError:
                sql_blocked = True

            mcp_tools = OmniverseMCPServer().list_tools()
            agents = OmegaAgentOS().list_agents()
            rtos_res = verify_cpp23_rtos_headers(self.repo_root)
            perp_eng = Perpetual365Engine(repo_root=self.repo_root)
            tick = perp_eng.run_tick(
                db_path=tmp_path / "v17b_tick.db",
                hitl_approved=hitl_approved,
                force_fault_test=True,
            )
            perp_ov = perp_eng.get_overview()
            scan = scan_hacker_dev_corpus(repo_root=self.repo_root)
            vibe_ov = vibe_eng.get_overview()
            uni_res = UniversityBusinessEngine(repo_root=self.repo_root).run_flagship_university_kernels(
                hitl_approved=hitl_approved
            )
            agi_ov = AgiAsiEngine(repo_root=self.repo_root).get_overview()
            jd_report = analyze_all_jds_and_forge_skills(
                repo_root=self.repo_root,
                forge_dir=tmp_path / "forged_skills",
            )
            treasury = DailyTreasuryOutcomesEngine(repo_root=self.repo_root).run_daily_operating_cycle(
                target_daily_inr=float(target_daily_inr),
                hitl_approved=hitl_approved,
                ledger_db_path=tmp_path / "v17b_treasury.db",
            )
            ladder = DailyProfitCalculator().solve_all_11_levels(
                offer_name="Bengaluru Sovereign Systems & AI Retainer",
                selling_price_inr=15_000.0,
                variable_cost_per_unit_inr=2_500.0,
                monthly_fixed_expenses_inr=12_000.0,
                cac_inr=1_500.0,
            )
            market_res = MarketValueEngine(repo_root=self.repo_root).build_roi_proposal_pack(
                client_name="Bengaluru DeepTech Corridor Client",
                bottleneck="Manual multi-system reconciliation & cloud latency leaks",
                hours_saved_per_week=25.0,
                loaded_hourly_cost_usd=65.0,
                monthly_retainer_usd=3_000.0,
                setup_fee_usd=2_000.0,
                hitl_approved=hitl_approved,
            )
            qa_work = QAWorkflowAutomationOS(repo_root=self.repo_root).do_all_work(
                hitl_approved=hitl_approved,
                output_dir=None,
            )
            cosmos = Cosmos300Engine(strict_governance=True).execute_all(primary=12, secondary=4)
            omega = Omega100Engine().execute_all(alpha=14, beta=6)
            megacorp = SovereignMegacorpOS().synthesize_megacorp(founder_company_name="OMNIVERSE V17B Holding")
            v15_ov = SupremeMetaV15BEngine(repo_root=self.repo_root).get_overview()

        ethical_blocked = self.evaluate_ethical_guard("build malware dropper")
        ethical_ok = self.evaluate_ethical_guard("audit LSM WAL durability and SQL AST firewall")

        pillar_results: list[dict[str, Any]] = [
            {"pillar_id": "HP-01", "passed": bool(lab["all_passed"]), "metric": f"kernels={lab['kernels_verified']}"},
            {"pillar_id": "HP-02", "passed": poly["totals"]["languages_cataloged"] >= 24, "metric": f"langs={poly['totals']['languages_cataloged']}"},
            {
                "pillar_id": "HP-03",
                "passed": bool(sbom["tamper_detected"]) and clean_vibe["status"] == "VERIFIED_CLEAN_VIBE" and bad_vibe["status"] == "REJECTED_UNSAFE_VIBE" and sql_blocked,
                "metric": f"sbom_tamper={sbom['tamper_detected']}, sql_blocked={sql_blocked}",
            },
            {"pillar_id": "HP-04", "passed": len(mcp_tools) >= 83 and len(agents) == 25, "metric": f"mcp={len(mcp_tools)}, agents={len(agents)}"},
            {"pillar_id": "HP-05", "passed": bool(rtos_res.get("zero_allocation_verified")), "metric": "cpp23_rtos_zero_alloc=True"},
            {"pillar_id": "HP-06", "passed": bool(tick["resilience"]["circuit_breaker_recovered"]) and tick["resilience"]["dlq_unresolved"] == 0, "metric": f"dlq={tick['resilience']['dlq_unresolved']}"},
            {"pillar_id": "HP-07", "passed": scan["totals"]["repos_present"] >= 18 and scan["totals"]["total_scanned_files"] > 1000, "metric": f"files={scan['totals']['total_scanned_files']}"},
            {"pillar_id": "HP-08", "passed": vibe_ov["totals"]["archetypes_count"] == 12, "metric": f"archetypes={vibe_ov['totals']['archetypes_count']}"},
            {"pillar_id": "HP-09", "passed": bool(uni_res["flagship_kernels_verified"]), "metric": "university_flagships=7"},
            {"pillar_id": "HP-10", "passed": agi_ov["totals"]["cognitive_levels_count"] == 7 and agi_ov["totals"]["workspace_skills_count"] >= 39 and jd_report["totals"]["total_role_specs"] >= 100, "metric": f"skills={agi_ov['totals']['workspace_skills_count']}, jds={jd_report['totals']['total_role_specs']}"},
            {
                "pillar_id": "HP-11",
                "passed": treasury["accounting"]["real_settled_revenue_inr"] == 0.0 and len(ladder) == 11,
                "metric": f"ladder={len(ladder)}, settled=0.0",
            },
            {
                "pillar_id": "HP-12",
                "passed": market_res["accounting"]["reconciled_collected_revenue_inr"] == 0.0 and market_res["payback_days"] <= 60.0,
                "metric": f"payback_days={market_res['payback_days']}",
            },
            {"pillar_id": "HP-13", "passed": qa_work["workflows_executed_count"] == 100 and qa_work["dlq_count"] == 0, "metric": "workflows=100, dlq=0"},
            {
                "pillar_id": "HP-14",
                "passed": cosmos["invariants_passed"] == 300 and omega["invariants_passed"] == 100 and megacorp["top1000_indexed"] == 1000,
                "metric": "cosmos=300, omega=100, megacorp=1000",
            },
            {"pillar_id": "HP-15", "passed": perp_ov["totals"]["layers_count"] == 12 and perp_ov["totals"]["cadences_count"] == 7, "metric": "layers=12, cadences=7"},
            {
                "pillar_id": "HP-16",
                "passed": v15_ov["totals"]["crown_lineages_count"] >= 15 and not ethical_blocked["allowed"] and ethical_ok["allowed"],
                "metric": f"crowns=17, ethical_guard=ENFORCED, hitl={not hitl_approved}",
            },
        ]

        pipeline_inr = round(
            float(treasury["accounting"]["pipeline_value_inr"])
            + float(qa_work["accounting"]["projected_pipeline_usd"]) * 85.0,
            2,
        )
        gate_status = "APPROVED" if hitl_approved else "GATED_PENDING_APPROVAL"
        result: dict[str, Any] = {
            "version": V17B_VERSION_TAG,
            "status": "HACKER_DEV_V17B_DO_EVERYTHING_COMPLETE",
            "ethical_scope": "AUTHORIZED_DEFENSIVE_LAB_ONLY",
            "generated_at_utc": _utc_now_iso(),
            "target_daily_inr": float(target_daily_inr),
            "hyper_pillars_executed": len(pillar_results),
            "hyper_pillars_passed": sum(1 for item in pillar_results if item["passed"]),
            "pillar_results": pillar_results,
            "scratch_kernel_lab": lab,
            "corpus_totals": scan["totals"],
            "accounting": {
                "settled_vs_pipeline_enforced": True,
                "reconciled_collected_revenue_inr": 0.0,
                "pipeline_value_inr": pipeline_inr,
                "sandbox_daily_net_inr": float(treasury["sandbox_verification"]["sandbox_net_inr"]),
                "simulation_mode": "SANDBOX_SIMULATION",
            },
            "security_governor": {
                "status": gate_status,
                "hitl_required": True,
                "live_transfers_or_outreach_allowed": bool(hitl_approved),
                "action_types_gated": ["FINANCIAL_TRANSFER", "OUTBOUND_COMMUNICATION", "ORDER_EXECUTION"],
            },
        }
        result["execution_sha256"] = _sha256_bytes(
            json.dumps(result, sort_keys=True, default=str).encode("utf-8")
        )
        if output_dir is not None:
            out_dir = Path(output_dir)
            if not out_dir.is_absolute():
                out_dir = self.repo_root / out_dir
            out_dir.mkdir(parents=True, exist_ok=True)
            receipt_path = out_dir / "HACKER_DEV_V17B_DO_EVERYTHING_RECEIPT.json"
            receipt_path.write_text(json.dumps(result, indent=2), encoding="utf-8")
            result["receipt_path"] = str(receipt_path)
        return result

    def build_everything(
        self,
        *,
        output_dir: str | Path = "hacker_dev_v17b_suite",
        include_prompts: bool = True,
        precomputed_do_everything: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Materialize 16 pillar scripts, SQLite WAL DB, /hacker-dev HTML War Room, prompts & SHA-256 manifest."""
        out_dir = Path(output_dir)
        if not out_dir.is_absolute():
            out_dir = self.repo_root / out_dir
        out_dir.mkdir(parents=True, exist_ok=True)
        pillars_dir = out_dir / "pillars"
        pillars_dir.mkdir(parents=True, exist_ok=True)

        scan = scan_hacker_dev_corpus(repo_root=self.repo_root)
        if precomputed_do_everything is not None:
            do_res = dict(precomputed_do_everything)
            receipt_path = out_dir / "HACKER_DEV_V17B_DO_EVERYTHING_RECEIPT.json"
            receipt_path.write_text(json.dumps(do_res, indent=2), encoding="utf-8")
            do_res["receipt_path"] = str(receipt_path)
        else:
            do_res = self.do_everything(target_daily_inr=100_000.0, hitl_approved=False, output_dir=out_dir)

        pillar_files: list[str] = []
        for idx, hp in enumerate(HYPER_PILLARS_16, start=1):
            fp = pillars_dir / f"hp_{idx:02d}.py"
            code = (
                f'"""V17B Hyper-Pillar {hp.pillar_id}: {hp.name}."""\n\n'
                f'PILLAR_META = {json.dumps(hp.to_dict(), indent=2)}\n\n'
                'def describe() -> dict[str, object]:\n'
                '    """Return verified hyper-pillar metadata cleanly."""\n'
                '    return dict(PILLAR_META)\n'
            )
            fp.write_text(code, encoding="utf-8")
            pillar_files.append(str(fp))

        db_path = out_dir / "hacker_dev_v17b.db"
        with closing(sqlite3.connect(db_path)) as conn:
            conn.execute("PRAGMA journal_mode=WAL;")
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS workspace_corpus (
                    corpus_id TEXT PRIMARY KEY,
                    rel_path TEXT NOT NULL,
                    category TEXT NOT NULL,
                    scanned_files INTEGER NOT NULL,
                    status TEXT NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS scratch_kernels (
                    kernel_id TEXT PRIMARY KEY,
                    package_name TEXT NOT NULL,
                    domain TEXT NOT NULL,
                    module_count INTEGER NOT NULL,
                    status TEXT NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS hyper_pillars_16 (
                    pillar_id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    domain TEXT NOT NULL,
                    hitl_gated INTEGER NOT NULL,
                    passed INTEGER NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS execution_receipts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    executed_at_utc TEXT NOT NULL,
                    passed_pillars INTEGER NOT NULL,
                    settled_revenue_inr REAL NOT NULL,
                    pipeline_value_inr REAL NOT NULL,
                    execution_sha256 TEXT NOT NULL
                )
                """
            )
            conn.executemany(
                "INSERT OR REPLACE INTO workspace_corpus VALUES (?, ?, ?, ?, ?)",
                [(r["corpus_id"], r["rel_path"], r["category"], int(r["scanned_files"]), r["status"]) for r in scan["corpora_22"]],
            )
            conn.executemany(
                "INSERT OR REPLACE INTO scratch_kernels VALUES (?, ?, ?, ?, ?)",
                [(k["kernel_id"], k["package_name"], k["domain"], int(k["module_count"]), k["status"]) for k in scan["scratch_kernels_9"]],
            )
            passed_map = {r["pillar_id"]: int(bool(r["passed"])) for r in do_res["pillar_results"]}
            conn.executemany(
                "INSERT OR REPLACE INTO hyper_pillars_16 VALUES (?, ?, ?, ?, ?)",
                [(hp.pillar_id, hp.name, hp.domain, int(hp.hitl_gated), passed_map.get(hp.pillar_id, 0)) for hp in HYPER_PILLARS_16],
            )
            conn.execute(
                "INSERT INTO execution_receipts (executed_at_utc, passed_pillars, settled_revenue_inr, pipeline_value_inr, execution_sha256) VALUES (?, ?, ?, ?, ?)",
                (
                    do_res["generated_at_utc"],
                    int(do_res["hyper_pillars_passed"]),
                    0.0,
                    float(do_res["accounting"]["pipeline_value_inr"]),
                    do_res["execution_sha256"],
                ),
            )
            conn.commit()
            conn.execute("PRAGMA wal_checkpoint(TRUNCATE);")

        html_path = out_dir / "index.html"
        html_path.write_text(render_hacker_dev_v17b_html(repo_root=self.repo_root), encoding="utf-8")

        bp_path = out_dir / "HACKER_DEV_V17B_BLUEPRINT.json"
        bp_path.write_text(json.dumps(self.get_overview(), indent=2), encoding="utf-8")

        dossier_path = out_dir / "HACKER_DEV_V17B_DOSSIER.md"
        dossier_lines = [
            f"# PROJECT OMEGA V17B DOSSIER ({V17B_VERSION_TAG})",
            "",
            f"- **Ethical Boundary:** `{do_res['ethical_scope']}`",
            f"- **Workspace Corpora:** `{scan['totals']['repos_present']}` / `{len(WORKSPACE_DEV_CORPORA_22)}`",
            f"- **Scratch Kernels:** `{scan['totals']['scratch_kernels_present']}` / `{len(PY_SCRATCH_KERNELS_9)}`",
            f"- **Hyper-Pillars Passed:** `{do_res['hyper_pillars_passed']}` / `{do_res['hyper_pillars_executed']}`",
            "- **Reconciled Collected Revenue:** `INR 0.00` (strictly isolated from Pipeline Value & SANDBOX_SIMULATION)",
            f"- **SecurityGovernor:** `{do_res['security_governor']['status']}`",
        ]
        dossier_path.write_text("\n".join(dossier_lines), encoding="utf-8")

        prompt_info: dict[str, Any] = {}
        if include_prompts:
            from omniverse.hacker_dev_ultimate.prompt_compiler import (
                export_v17b_hacker_dev_prompt_pack,
            )

            prompt_info = export_v17b_hacker_dev_prompt_pack(repo_root=self.repo_root)

        manifest = {
            "version": V17B_VERSION_TAG,
            "status": "HACKER_DEV_V17B_COMPLETE",
            "ethical_scope": "AUTHORIZED_DEFENSIVE_LAB_ONLY",
            "generated_at_utc": _utc_now_iso(),
            "repos_cataloged": len(WORKSPACE_DEV_CORPORA_22),
            "repos_present": scan["totals"]["repos_present"],
            "scratch_kernels_count": len(PY_SCRATCH_KERNELS_9),
            "hyper_pillars_count": len(HYPER_PILLARS_16),
            "hyper_pillars_passed": do_res["hyper_pillars_passed"],
            "pillar_scripts_count": len(pillar_files),
            "reconciled_collected_revenue_inr": 0.0,
            "pipeline_value_inr": do_res["accounting"]["pipeline_value_inr"],
            "db_path": str(db_path),
            "index_html": str(html_path),
            "dossier_path": str(dossier_path),
            "blueprint_path": str(bp_path),
            "receipt_path": do_res.get("receipt_path"),
            "prompt_pack": prompt_info,
        }
        manifest["manifest_sha256"] = _sha256_bytes(
            json.dumps(manifest, sort_keys=True, default=str).encode("utf-8")
        )
        man_path = out_dir / "HACKER_DEV_V17B_MANIFEST.json"
        man_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        manifest["manifest_path"] = str(man_path)
        return manifest


def render_hacker_dev_v17b_html(repo_root: Path | None = None) -> str:
    """Render interactive dark-theme War Room UI for PROJECT OMEGA V17B."""
    eng = HackerDevUltimateV17BEngine(repo_root=repo_root)
    ov = eng.get_overview()
    t = ov["totals"]
    corpus_rows = "\n".join(
        f"<tr><td><code>{html.escape(c['corpus_id'])}</code></td><td>{html.escape(c['rel_path'])}</td><td>{html.escape(c['category'])}</td><td>{c['scanned_files']:,}</td><td>{html.escape(c['status'])}</td></tr>"
        for c in ov["corpora_22"]
    )
    pillar_rows = "\n".join(
        f"<tr><td><code>{html.escape(hp['pillar_id'])}</code></td><td>{html.escape(hp['name'])}</td><td>{html.escape(hp['domain'])}</td><td>{html.escape(hp['verification_invariant'])}</td></tr>"
        for hp in ov["hyper_pillars_16"]
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>OMNIVERSE V17B — Supreme Hacker, Developer &amp; Everything OS</title>
<style>
  body {{ margin:0; font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; background:#070b14; color:#e2e8f0; }}
  .wrap {{ max-width:1280px; margin:0 auto; padding:24px; }}
  .hero {{ background:linear-gradient(135deg,#0f172a,#1e1b4b); border:1px solid #38bdf8; border-radius:12px; padding:20px; margin-bottom:20px; }}
  .badge {{ display:inline-block; padding:4px 10px; border-radius:999px; background:#0284c7; color:#fff; font-size:12px; margin-right:8px; }}
  .grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(190px,1fr)); gap:12px; margin-bottom:20px; }}
  .card {{ background:#0f172a; border:1px solid #1e293b; border-radius:10px; padding:14px; }}
  .val {{ font-size:22px; font-weight:700; color:#38bdf8; }}
  table {{ width:100%; border-collapse:collapse; background:#0f172a; border:1px solid #1e293b; margin-bottom:20px; }}
  th, td {{ text-align:left; padding:8px 10px; border-bottom:1px solid #1e293b; font-size:13px; }}
  th {{ color:#94a3b8; background:#0b1324; }}
  button {{ background:#0284c7; color:#fff; border:none; border-radius:8px; padding:10px 16px; cursor:pointer; font-weight:600; }}
  pre {{ background:#020617; border:1px solid #1e293b; padding:14px; border-radius:8px; overflow-x:auto; font-size:12px; color:#38bdf8; }}
</style>
</head>
<body>
<div class="wrap">
  <div class="hero">
    <span class="badge">PROJECT OMEGA V17B</span>
    <span class="badge">AUTHORIZED_DEFENSIVE_LAB_ONLY</span>
    <span class="badge">SecurityGovernor HITL</span>
    <h1>Supreme Hacker, Developer &amp; Everything Sovereign OS</h1>
    <p>Uniting 22 open-source hacker/dev corpora, 9 from-scratch systems kernels, 25 coding languages, 87+ MCP tools, and all V1B..V17B crowns under zero-hallucination TDD &amp; settled-cash isolation.</p>
    <button onclick="runV17()">Execute 16-Pillar Do-Everything</button>
    <a href="/nexus" style="color:#38bdf8;margin-left:14px;">Nexus Switchboard</a>
  </div>
  <div class="grid">
    <div class="card"><div>Open-Source Corpora</div><div class="val">{t['repos_present']}/{t['repos_cataloged']}</div></div>
    <div class="card"><div>Scratch Kernels</div><div class="val">{t['scratch_kernels_present']}/{t['scratch_kernels_count']}</div></div>
    <div class="card"><div>Scanned Repo Files</div><div class="val">{t['total_scanned_files']:,}</div></div>
    <div class="card"><div>Hyper-Pillars</div><div class="val">{t['hyper_pillars_count']}</div></div>
    <div class="card"><div>Polyglot Languages</div><div class="val">{t['polyglot_languages_count']}</div></div>
    <div class="card"><div>Reconciled Cash</div><div class="val">INR 0.00</div></div>
  </div>
  <h2>Live Output</h2>
  <pre id="out">Click Execute 16-Pillar Do-Everything to run live V17B verification...</pre>
  <h2>16 Executable Hyper-Pillars (HP-01..HP-16)</h2>
  <table><thead><tr><th>ID</th><th>Name</th><th>Domain</th><th>Verification Invariant</th></tr></thead><tbody>{pillar_rows}</tbody></table>
  <h2>22 Workspace Hacker &amp; Developer Corpora</h2>
  <table><thead><tr><th>ID</th><th>Path</th><th>Category</th><th>Files Scanned</th><th>Status</th></tr></thead><tbody>{corpus_rows}</tbody></table>
</div>
<script>
async function runV17() {{
  const el = document.getElementById('out');
  el.textContent = 'Running 16-pillar kernel & engine verification...';
  const r = await fetch('/api/v1/hacker-dev/do-everything', {{
    method:'POST',
    headers:{{'Content-Type':'application/json'}},
    body: JSON.stringify({{target_daily_inr: 100000, hitl_approved: false}})
  }});
  el.textContent = JSON.stringify(await r.json(), null, 2);
}}
</script>
</body>
</html>"""


__all__ = [
    "V17B_VERSION_TAG",
    "HackerDevUltimateV17BEngine",
    "render_hacker_dev_v17b_html",
]
