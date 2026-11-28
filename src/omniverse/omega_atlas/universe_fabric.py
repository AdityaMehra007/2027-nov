"""OMEGA ATLAS Universe Hyper-Fabric: Unifies DevUniverse FTS5, SQLite Ledger, Cosmos-300, Megacorp-1000, Omega-100, Core Alpha & Core Beta."""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Optional

from omniverse.core.security import ActionType
from omniverse.cosmos300 import Cosmos300Engine
from omniverse.megacorp import SovereignMegacorpOS
from omniverse.modules.aether.models import HazardType
from omniverse.modules.aether.risk_engine import AetherRiskEngine
from omniverse.modules.evolution.self_healer import SelfHealingEngine
from omniverse.modules.intelligence.derivatives import DerivativesEngine
from omniverse.modules.planetary_mesh.bft_consensus import ByzantineFaultTolerantEngine
from omniverse.omega_atlas.knowledge_graph import EntityType
from omniverse.omega_atlas.security import OmegaSecurityPlane, Permission, TenantContext
from omniverse.omniversal import GlobalMacroMarketsEngine, Omega100Engine
from pycontrolplane.ai_gateway.omniroute_engine import CompressionMode


_REPO_ROOT = Path(__file__).resolve().parents[3]


def _open_ro_sqlite(db_path: Path) -> Optional[sqlite3.Connection]:
    """Open an existing SQLite database strictly in read-only URI mode."""
    if not db_path.exists():
        return None
    uri = f"{db_path.resolve().as_uri()}?mode=ro"
    conn = sqlite3.connect(uri, uri=True, timeout=2.0)
    conn.row_factory = sqlite3.Row
    return conn


class DevUniverseAdapter:
    """Read-only parameterized FTS5 search over data/dev_universe.db with prompt-injection firewall."""

    def __init__(
        self,
        *,
        db_path: Optional[Path] = None,
        security: Optional[OmegaSecurityPlane] = None,
    ) -> None:
        self._db_path = db_path or (_REPO_ROOT / "data" / "dev_universe.db")
        self._security = security or OmegaSecurityPlane()

    def total_indexed(self) -> int:
        conn = _open_ro_sqlite(self._db_path)
        if conn is None:
            return 0
        try:
            row = conn.execute("SELECT COUNT(*) FROM resources").fetchone()
            return int(row[0]) if row else 0
        finally:
            conn.close()

    def search(self, *, query: Optional[str] = None, limit: int = 10) -> Dict[str, Any]:
        """Search indexed books, repos, roadmaps & system designs safely as UNTRUSTED_DATA."""
        conn = _open_ro_sqlite(self._db_path)
        if conn is None:
            return {"available": False, "total_indexed": 0, "returned": 0, "results": []}
        try:
            total = int(conn.execute("SELECT COUNT(*) FROM resources").fetchone()[0])
            cap = max(1, min(100, int(limit)))
            rows: List[sqlite3.Row] = []
            if query:
                terms = "".join(c if c.isalnum() or c.isspace() else " " for c in query).split()
                if terms:
                    fts_expr = " ".join(f"{t}*" for t in terms[:8])
                    rows = conn.execute(
                        """
                        SELECT r.id, r.title, r.url, r.type, r.category, r.description, r.source_repo
                        FROM resources_fts fts
                        JOIN resources r ON r.id = fts.rowid
                        WHERE fts.resources_fts MATCH ?
                        LIMIT ?
                        """,
                        (fts_expr, cap),
                    ).fetchall()
            if not rows and not query:
                rows = conn.execute(
                    "SELECT id, title, url, type, category, description, source_repo FROM resources LIMIT ?",
                    (cap,),
                ).fetchall()

            sanitized_items: List[Dict[str, Any]] = []
            for r in rows:
                desc_clean = self._security.sanitize_untrusted_text(
                    str(r["description"] or ""), source=f"dev_universe:{r['source_repo']}"
                )
                title_clean = self._security.sanitize_untrusted_text(
                    str(r["title"] or ""), source=f"dev_universe:{r['source_repo']}"
                )
                sanitized_items.append(
                    {
                        "id": int(r["id"]),
                        "title": title_clean["clean_text"],
                        "type": r["type"],
                        "category": r["category"],
                        "source_repo": r["source_repo"],
                        "url": r["url"],
                        "description": desc_clean["clean_text"][:280],
                        "trust_level": desc_clean["trust_level"],
                    }
                )
            return {
                "available": True,
                "total_indexed": total,
                "returned": len(sanitized_items),
                "results": sanitized_items,
            }
        finally:
            conn.close()


class OmniverseLedgerAdapter:
    """Read-only SQLite operational ledger adapter enforcing Revenue vs Pipeline segregation."""

    def __init__(
        self,
        *,
        omniverse_db: Optional[Path] = None,
        opportunities_db: Optional[Path] = None,
    ) -> None:
        self._omniverse_db = omniverse_db or (_REPO_ROOT / "data" / "omniverse.db")
        self._opportunities_db = opportunities_db or (_REPO_ROOT / "data" / "opportunities.db")

    def read_summary(self) -> Dict[str, Any]:
        """Return Reconciled Collected Revenue strictly separated from Pipeline Value."""
        summary: Dict[str, Any] = {
            "available": False,
            "leads_count": 0,
            "pipeline_value_inr": 0.0,
            "invoices_total": 0,
            "reconciled_collected_revenue_inr": 0.0,
            "outstanding_receivables_inr": 0.0,
            "security_audit_records_count": 0,
            "bangalore_rental_listings_count": 0,
            "bangalore_bank_offices_count": 0,
            "opportunities_count": 0,
            "reconciled_vs_pipeline_segregated": True,
        }
        conn = _open_ro_sqlite(self._omniverse_db)
        if conn is not None:
            try:
                summary["available"] = True
                lrow = conn.execute("SELECT COUNT(*), COALESCE(SUM(estimated_value_inr), 0.0) FROM leads").fetchone()
                summary["leads_count"] = int(lrow[0])
                summary["pipeline_value_inr"] = round(float(lrow[1]), 2)

                inv_rows = conn.execute(
                    "SELECT UPPER(COALESCE(status, '')), COUNT(*), COALESCE(SUM(amount_inr), 0.0) FROM invoices GROUP BY UPPER(COALESCE(status, ''))"
                ).fetchall()
                inv_total = 0
                paid_inr = 0.0
                recv_inr = 0.0
                for st, cnt, amt in inv_rows:
                    inv_total += int(cnt)
                    if st == "PAID":
                        paid_inr += float(amt)
                    else:
                        recv_inr += float(amt)
                summary["invoices_total"] = inv_total
                summary["reconciled_collected_revenue_inr"] = round(paid_inr, 2)
                summary["outstanding_receivables_inr"] = round(recv_inr, 2)

                summary["security_audit_records_count"] = int(
                    conn.execute("SELECT COUNT(*) FROM security_audit_records").fetchone()[0]
                )
                summary["bangalore_rental_listings_count"] = int(
                    conn.execute("SELECT COUNT(*) FROM bangalore_rental_listings").fetchone()[0]
                )
                summary["bangalore_bank_offices_count"] = int(
                    conn.execute("SELECT COUNT(*) FROM bangalore_bank_offices").fetchone()[0]
                )
            except sqlite3.OperationalError:
                pass
            finally:
                conn.close()

        opp_conn = _open_ro_sqlite(self._opportunities_db)
        if opp_conn is not None:
            try:
                summary["opportunities_count"] = int(opp_conn.execute("SELECT COUNT(*) FROM opportunities").fetchone()[0])
            except sqlite3.OperationalError:
                pass
            finally:
                opp_conn.close()

        return summary


class UniverseHyperFabric:
    """Master OMEGA ATLAS orchestrator connecting DevUniverse, Ledger, Core Alpha/Beta, Cosmos-300, Megacorp & Omega-100."""

    def __init__(self, command_center: Optional[Any] = None) -> None:
        if command_center is None:
            from omniverse.omega_atlas.command_center import OmegaCommandCenter

            command_center = OmegaCommandCenter()
        self.cmd = command_center
        self.dev_universe = DevUniverseAdapter(security=self.cmd.security)
        self.ledger = OmniverseLedgerAdapter()

    def search_dev_universe(self, *, query: Optional[str] = None, limit: int = 10) -> Dict[str, Any]:
        return self.dev_universe.search(query=query, limit=limit)

    def read_ledger_telemetry(self) -> Dict[str, Any]:
        return self.ledger.read_summary()

    def _seed_knowledge_graph(self, *, ctx: TenantContext) -> int:
        now = dt.datetime.now(dt.timezone.utc)
        seeded = (
            ("node_atlas_os", EntityType.PROJECT, "OMEGA ATLAS Operating System", "OMEGA_ATLAS_CORE"),
            ("node_cosmos_300", EntityType.PROJECT, "Cosmos-300 Sovereign Matrix", "COSMOS_300_CATALOG"),
            ("node_omega_100", EntityType.RESEARCH_PAPER, "Omega-100 Frontier Monograph Matrix", "OMEGA_100_CATALOG"),
            ("node_megacorp_1000", EntityType.COMPANY, "Megacorp-1000 Global Universe", "TOP_1000_COMPANIES"),
            ("node_omniroute", EntityType.TECHNOLOGY, "OmniRoute Cost-Aware Model Gateway", "OMNIROUTE_ENGINE"),
            ("node_security_governor", EntityType.REGULATION, "Air-Gapped Security Governor", "SECURITY_PLANE"),
            ("node_aether_fabric", EntityType.EVENT, "Core Beta Aether Resilience Fabric", "AETHER_ENGINE"),
        )
        for nid, etype, label, prov in seeded:
            self.cmd.knowledge_graph.upsert_node(
                node_id=nid,
                entity_type=etype,
                label=label,
                source_provenance=prov,
                confidence_score=0.98,
                valid_from=now - dt.timedelta(days=1),
                tenant_scope=ctx.tenant_id,
            )
        self.cmd.knowledge_graph.add_edge(
            source_id="node_atlas_os",
            target_id="node_omniroute",
            relation="ROUTES_INTELLIGENCE_VIA",
            source_provenance="OMEGA_AGENT_OS",
        )
        self.cmd.knowledge_graph.add_edge(
            source_id="node_atlas_os",
            target_id="node_security_governor",
            relation="GATED_BY",
            source_provenance="SECURITY_PLANE",
        )
        return len(seeded)

    def build_and_use_everything(
        self,
        *,
        ctx: TenantContext,
        materialize_dir: Optional[Path] = None,
        propose_allocation_usd: float = 0.0,
        include_ast_heal: bool = True,
    ) -> Dict[str, Any]:
        """Run unified verification, synthesis & optional artifact build across all repo engines."""
        self.cmd.security.consume_rate_limit(ctx)
        self.cmd.security.authorize(ctx, Permission.EXECUTE_SANDBOX)

        kg_nodes_seeded = self._seed_knowledge_graph(ctx=ctx)
        cosmos_res = Cosmos300Engine(strict_governance=True).execute_all(primary=12, secondary=4)
        megacorp_res = SovereignMegacorpOS().synthesize_megacorp(founder_company_name="OMEGA ATLAS Conglomerate")
        omega_res = Omega100Engine().execute_all(alpha=14, beta=6)
        macro_res = GlobalMacroMarketsEngine().simulate_global_macro_portfolio(rebalance_trade_usd=5_000.0)
        greeks = DerivativesEngine().calculate_black_scholes_greeks(24_500.0, 24_500.0, 0.25, 0.06, 0.18).model_dump()
        aether = AetherRiskEngine().evaluate_location_risk(12.9716, 77.5946, 920.0, HazardType.FLOOD, 2).model_dump()
        pbft = ByzantineFaultTolerantEngine(total_nodes=7).initiate_pbft_consensus(
            {"proposal": "OMEGA_ATLAS_HYPER_FABRIC_SEAL"}, adversarial_nodes=2
        ).model_dump()
        career_truth = self.cmd.career_hub.get_verified_candidate_summary()
        ledger = self.read_ledger_telemetry()
        du_sample = self.search_dev_universe(query="distributed", limit=5)

        quant_clean = self.cmd.quant_lab.run_walkforward_backtest(
            strategy_id="hyper_fabric_baseline",
            bars=[
                {"bar_ts": 100, "feature_ts": 90, "signal_ts": 95, "close": 100.0},
                {"bar_ts": 200, "feature_ts": 190, "signal_ts": 195, "close": 102.4},
                {"bar_ts": 300, "feature_ts": 290, "signal_ts": 295, "close": 104.9},
            ],
            propose_live_trade_usd=0.0,
            ctx=ctx,
        )
        route_summary = self.cmd.agent_os.router.route_and_generate(
            [{"role": "user", "content": "Summarize Core Alpha and Core Beta cross-system health concisely."}],
            compression_mode=CompressionMode.CAVEMAN,
        )
        code_health = (
            SelfHealingEngine(Path(_REPO_ROOT / "src" / "omniverse" / "omega_atlas")).audit_codebase_health().model_dump()
            if include_ast_heal
            else {"skipped": True}
        )

        if propose_allocation_usd > 0.0:
            gate = self.cmd.security.gate_consequential_action(
                ctx,
                ActionType.FINANCIAL_TRANSFER,
                {"source": "UniverseHyperFabric", "proposed_allocation_usd": propose_allocation_usd},
            )
        else:
            gate = {"status": "SANDBOX_PAPER_ONLY", "action_id": None}

        payload: Dict[str, Any] = {
            "status": "BUILD_EVERYTHING_COMPLETE",
            "tenant_id": ctx.tenant_id,
            "generated_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
            "subsystems_executed": 12,
            "agents_count": len(self.cmd.agent_os.list_agents()),
            "tools_count": len(self.cmd.tools.list_tools()),
            "ops_templates_count": len(self.cmd.ops.list_templates()),
            "venture_categories_count": len(self.cmd.venture.list_categories()),
            "academic_sources_count": len(self.cmd.academic_registry.list_sources(limit=200)),
            "kg_nodes_seeded": kg_nodes_seeded,
            "dev_universe_indexed": du_sample["total_indexed"],
            "ledger": ledger,
            "cosmos300": {
                "total_projects": cosmos_res["total_projects"],
                "invariants_passed": cosmos_res["invariants_passed"],
                "chain_intact": cosmos_res["chain_intact"],
                "terminal_sha256": cosmos_res["terminal_sha256"],
            },
            "megacorp": {
                "top1000_indexed": megacorp_res["top1000_indexed"],
                "eva_spread_pct": megacorp_res["wealth_simulation"]["eva_spread_pct"],
                "shark_readiness": megacorp_res["investor_panel_evaluation"]["shark_readiness_score"],
            },
            "omega100": {
                "total_projects": omega_res["total_projects"],
                "invariants_passed": omega_res["invariants_passed"],
                "chain_intact": omega_res["chain_intact"],
            },
            "macro_markets": macro_res["global_reference_pools"],
            "quant_backtest": {
                "cumulative_return_pct": quant_clean["cumulative_return_pct"],
                "lookahead_bias_checked": quant_clean["lookahead_bias_checked"],
            },
            "derivatives_greeks": greeks,
            "aether_risk": {
                "vulnerability_index": aether["vulnerability_index"],
                "risk_level": str(aether["risk_level"]),
            },
            "pbft_consensus": {
                "is_finalized": pbft["is_finalized"],
                "commit_votes": pbft["commit_votes"],
            },
            "career_truth_hash": career_truth["verification_hash"],
            "code_health": code_health,
            "omniroute_model": route_summary.get("model"),
            "execution_gate": gate,
        }

        seal = hashlib.sha256(json.dumps(payload, sort_keys=True, default=str).encode("utf-8")).hexdigest()
        payload["manifest_sha256"] = seal

        if materialize_dir is not None:
            out = Path(materialize_dir)
            out.mkdir(parents=True, exist_ok=True)
            manifest_path = out / "OMEGA_ATLAS_MASTER_MANIFEST.json"
            manifest_path.write_text(json.dumps(payload, indent=2, default=str), encoding="utf-8")

            report_md = "\n".join(
                [
                    "# OMEGA ATLAS — UNIVERSE HYPER-FABRIC MASTER BUILD REPORT",
                    "",
                    f"- **Generated (UTC):** `{payload['generated_at_utc']}`",
                    f"- **Manifest SHA-256:** `{seal}`",
                    f"- **Agents / Tools:** `{payload['agents_count']} / {payload['tools_count']}`",
                    f"- **Cosmos-300 / Omega-100:** `{cosmos_res['invariants_passed']}/300` & `{omega_res['invariants_passed']}/100`",
                    f"- **Megacorp Top-1000:** `{megacorp_res['top1000_indexed']}` (EVA Spread `{megacorp_res['wealth_simulation']['eva_spread_pct']}%`)",
                    f"- **DevUniverse Indexed:** `{du_sample['total_indexed']}` entries",
                    f"- **Ledger Reconciled Revenue (INR):** `₹{ledger['reconciled_collected_revenue_inr']:,.2f}` (Pipeline Value: `₹{ledger['pipeline_value_inr']:,.2f}`)",
                    f"- **Security Execution Gate:** `{gate['status']}`",
                ]
            )
            (out / "UNIVERSE_SYNTHESIS_REPORT.md").write_text(report_md, encoding="utf-8")
            payload["materialized_files"] = [
                str(manifest_path),
                str(out / "UNIVERSE_SYNTHESIS_REPORT.md"),
            ]

        return payload
