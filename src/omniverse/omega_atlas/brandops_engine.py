"""Engine 5: BrandOps & Enterprise Dispatch Vertical over Verified SQL, Hybrid RAG & Durable Kernel."""

from __future__ import annotations

from typing import Any

from omniverse.omega_atlas.durable_kernel import DurableAgentKernel
from omniverse.omega_atlas.hybrid_rag import HybridRAGEngine
from omniverse.omega_atlas.security import Permission, TenantContext
from omniverse.omega_atlas.verified_sql import VerifiedSQLEngine, open_sqlite

_SEED_CAMPAIGNS: tuple[tuple[Any, ...], ...] = (
    ("CMP-PUMA-BLR", "default", "Puma", "Puma Bengaluru Indiranagar Pop-Up", "Bengaluru", "2026-12-10", 2_500_000.0, 2_890_000.0, "P1", "ACTIVE", 1),
    ("CMP-IPL-FAN", "default", "IPL", "IPL Fan-Zone Chinnaswamy Experience", "Bengaluru", "2026-12-18", 4_200_000.0, 4_100_000.0, "P1", "ACTIVE", 1),
    ("CMP-DYSON-AIR", "default", "Dyson", "Dyson Orion Mall Experiential Booth", "Bengaluru", "2026-12-22", 1_800_000.0, 2_120_000.0, "P2", "ACTIVE", 1),
    ("CMP-RAZOR-PAY", "default", "Razorpay", "Razorpay FinTech FTX Koramangala", "Bengaluru", "2027-01-09", 3_100_000.0, 2_950_000.0, "P1", "ACTIVE", 1),
    ("CMP-TATA-COM", "default", "Tata Communications", "Tata Comm Whitefield Enterprise Summit", "Bengaluru", "2027-01-15", 2_200_000.0, 2_050_000.0, "P2", "ACTIVE", 1),
    ("CMP-VH1-SUP", "default", "VH1 Supersonic", "VH1 Multi-Stage Sound & Booth Ops", "Pune", "2027-02-05", 5_000_000.0, 5_650_000.0, "P1", "ACTIVE", 1),
)

_SEED_VENDORS: tuple[tuple[Any, ...], ...] = (
    ("VND-001", "default", "CMP-PUMA-BLR", "[SEED_TEST_DATA] Apex Fabrication House", "Fabrication", 900_000.0, 1_120_000.0, "2026-11-20", "OVERDUE", 1),
    ("VND-002", "default", "CMP-IPL-FAN", "[SEED_TEST_DATA] StageCraft Acoustics Ltd", "AV Lighting", 1_400_000.0, 1_380_000.0, "2026-12-05", "DELIVERED", 1),
    ("VND-003", "default", "CMP-DYSON-AIR", "[SEED_TEST_DATA] Whitefield Kiosk Systems", "Booth Build", 650_000.0, 810_000.0, "2026-11-22", "OVERDUE", 1),
    ("VND-004", "default", "CMP-VH1-SUP", "[SEED_TEST_DATA] Titan Power & LED Rental", "Stage Rigging", 2_000_000.0, 2_380_000.0, "2026-11-25", "OVERDUE", 1),
)

_SEED_INCIDENTS: tuple[tuple[Any, ...], ...] = (
    ("INC-001", "default", "CMP-PUMA-BLR", "VND-001", "SEV1", "[SEED_TEST_DATA] Trussing SLA delayed 48h + 24.4% cost variance", 0),
    ("INC-002", "default", "CMP-DYSON-AIR", "VND-003", "SEV2", "[SEED_TEST_DATA] Mall fire-clearance cert pending + 24.6% variance", 0),
)


class BrandOpsEngine:
    """Vertical AI Operations pack implementing Campaign SLA Audits, RFQ Normalization & GTM Dossiers."""

    def __init__(
        self,
        *,
        sql_engine: VerifiedSQLEngine | None = None,
        rag_engine: HybridRAGEngine | None = None,
        kernel: DurableAgentKernel | None = None,
    ) -> None:
        self.sql = sql_engine or VerifiedSQLEngine()
        self.rag = rag_engine or HybridRAGEngine()
        self.kernel = kernel or DurableAgentKernel()
        self._seed_brandops()

    def _seed_brandops(self) -> None:
        with open_sqlite(self.sql.db_path) as conn:
            cnt = conn.execute("SELECT COUNT(*) FROM campaigns").fetchone()[0]
            if cnt == 0:
                conn.executemany(
                    """
                    INSERT OR IGNORE INTO campaigns (
                        campaign_id, tenant_id, brand_name, campaign_name, city, launch_date,
                        budget_inr, spent_inr, sla_tier, status, is_seed_data
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    _SEED_CAMPAIGNS,
                )
                conn.executemany(
                    """
                    INSERT OR IGNORE INTO vendors (
                        vendor_id, tenant_id, campaign_id, vendor_name, category,
                        quoted_inr, actual_inr, due_date, deliverable_status, is_seed_data
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    _SEED_VENDORS,
                )
                conn.executemany(
                    """
                    INSERT OR IGNORE INTO sla_incidents (
                        incident_id, tenant_id, campaign_id, vendor_id, severity, summary, resolved
                    ) VALUES (?, ?, ?, ?, ?, ?, ?)
                    """,
                    _SEED_INCIDENTS,
                )
                conn.commit()

    def run_campaign_risk_audit(self, *, ctx: TenantContext, campaign_id: str | None = None) -> dict[str, Any]:
        """Mission 1: Inspect vendor SLAs & >10% budget overruns; stage HITL escalation on Kernel."""
        self.sql.security.authorize(ctx, Permission.EXECUTE_SANDBOX)
        where_camp = f"WHERE campaign_id = '{campaign_id}'" if campaign_id and campaign_id.replace("-", "").isalnum() else ""
        camp_res = self.sql.execute_readonly_sql(
            ctx=ctx,
            sql=f"SELECT campaign_id, brand_name, campaign_name, budget_inr, spent_inr FROM campaigns {where_camp}",
        )
        vend_res = self.sql.execute_readonly_sql(
            ctx=ctx,
            sql="SELECT vendor_id, campaign_id, vendor_name, quoted_inr, actual_inr, deliverable_status FROM vendors",
        )
        overruns = []
        for c in camp_res["rows"]:
            bud = float(c["budget_inr"]) or 1.0
            spent = float(c["spent_inr"])
            var_pct = ((spent - bud) / bud) * 100.0
            if var_pct > 10.0:
                overruns.append({**c, "variance_pct": round(var_pct, 2)})

        overdue = [v for v in vend_res["rows"] if str(v["deliverable_status"]).upper() == "OVERDUE"]
        kernel_run = self.kernel.dispatch_run(
            ctx=ctx,
            mission_type="BRANDOPS_CAMPAIGN_RISK_AUDIT",
            goal=f"Audit {len(camp_res['rows'])} campaigns; escalate {len(overdue)} overdue vendors & {len(overruns)} >10% overruns",
            requires_approval=True,
            payload={
                "overdue_vendor_ids": [v["vendor_id"] for v in overdue],
                "budget_overrun_campaigns": [c["campaign_id"] for c in overruns],
            },
        )
        return {
            "mission": "CAMPAIGN_RISK_AND_BUDGET_VARIANCE_AUDIT",
            "campaigns_audited": len(camp_res["rows"]),
            "overdue_vendors_count": len(overdue),
            "budget_overrun_alerts": len(overruns),
            "overruns": overruns,
            "overdue_vendors": overdue,
            "kernel_run": kernel_run,
        }

    def run_vendor_rfq_comparison(self, *, ctx: TenantContext, department: str = "ops") -> dict[str, Any]:
        """Mission 2: Normalize vendor quotes & cross-reference internal RFQ SOP via Hybrid RAG."""
        self.sql.security.authorize(ctx, Permission.READ)
        vend_res = self.sql.execute_readonly_sql(
            ctx=ctx,
            sql="SELECT vendor_id, vendor_name, category, quoted_inr, actual_inr, deliverable_status FROM vendors ORDER BY quoted_inr ASC",
        )
        rag_res = self.rag.query(ctx=ctx, department=department, question="vendor quote variance policy", top_k=3)
        normalized = [
            {
                **r,
                "overrun_inr": round(float(r["actual_inr"]) - float(r["quoted_inr"]), 2),
            }
            for r in vend_res["rows"]
        ]
        return {
            "mission": "AUTOMATED_VENDOR_RFQ_COMPARISON",
            "vendors_evaluated": len(normalized),
            "normalized_quotes": normalized,
            "rag_policy_grounding": rag_res["status"],
            "citations": rag_res["citations"],
        }

    def run_target_account_gtm_dossier(self, *, ctx: TenantContext, query: str = "FinTech Bengaluru") -> dict[str, Any]:
        """Mission 3: Synthesize target GTM accounts from Hybrid Company Search + Enterprise Kernel."""
        search_res = self.sql.hybrid_company_search(ctx=ctx, query=query, limit=5)
        return {
            "mission": "TARGET_ACCOUNT_GTM_DOSSIER",
            "query": query,
            "accounts_matched": search_res["returned"],
            "accounts": search_res["results"],
            "cache_hit": search_res["cache_hit"],
        }
