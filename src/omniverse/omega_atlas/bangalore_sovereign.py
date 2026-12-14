"""OMEGA ATLAS Sovereign Bengaluru V200,000,000.0 Master Prompt Compiler & Full City Execution Engine."""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape

from omniverse.core.database import get_engine
from omniverse.core.security import ActionType
from omniverse.enterprise.gcc_matrix import GCCMatrix
from omniverse.modules.aether.models import HazardType
from omniverse.modules.aether.risk_engine import AetherRiskEngine
from omniverse.modules.bangalore.banking import (
    BangaloreBankingEngine,
    BankingCorridor,
    FitoutGrade,
)
from omniverse.modules.bangalore.cash_logistics import BangaloreCITLogisticsEngine
from omniverse.modules.bangalore.core_banking_switch import (
    BangaloreCoreBankingSwitch,
    TransactionType,
)
from omniverse.modules.bangalore.cost_of_living import (
    CLUSTER_COL_PROFILES,
    analyze_cluster_living,
)
from omniverse.modules.bangalore.daemon import Bangalore247CashDaemon
from omniverse.modules.bangalore.iso20022 import BangaloreISO20022Engine
from omniverse.modules.bangalore.models import BangaloreCluster, CompanyTier, TechRole
from omniverse.modules.bangalore.npci_upi_mesh import BangaloreNPCIUPIMesh
from omniverse.modules.bangalore.projects import get_project_archetypes
from omniverse.modules.bangalore.regulatory_returns import (
    BangaloreRegulatoryReturnsEngine,
)
from omniverse.modules.bangalore.salary_benchmarking import get_salary_benchmark
from omniverse.omega_atlas.command_center import OmegaCommandCenter
from omniverse.omega_atlas.daily_life_300 import DAILY_LIFE_300_CATALOG
from omniverse.omega_atlas.security import Permission, TenantContext
from omniverse.omega_atlas.universe_fabric import UniverseHyperFabric
from omniverse.omniversal.omega_prompt_compiler import compile_omega_codex_prompt

BENGALURU_VERSION_TAG = "V200,000,000.0-BENGALURU-SOVEREIGN-OMEGA"
BENGALURU_XML_VERSION = "200000000.0-BENGALURU-SOVEREIGN-OMEGA"


def _gather_bengaluru_telemetry() -> dict[str, Any]:
    """Collect verified live metrics across Bengaluru banking, GCC, COL, salary & infra engines."""
    db_engine = get_engine()
    with db_engine.get_session() as session:
        banking = BangaloreBankingEngine(session)
        bank_offices = banking.seed_verified_directory()
        gcc_cost = banking.calculate_gcc_cost_model(
            seats=1500,
            corridor=BankingCorridor.OUTER_RING_ROAD,
            fitout_grade=FitoutGrade.ULTRA_GRADE_A_FINANCIAL,
        )
        rbi_audit = banking.audit_rbi_compliance("Goldman Sachs Bengaluru")
        branches = banking.get_branch_network_plans()
        talent_bands = banking.get_talent_benchmarks()

    reg = BangaloreRegulatoryReturnsEngine()
    form_a = reg.generate_form_a_return()
    lcr = reg.generate_lcr_return()
    psl = reg.generate_karnataka_psl_return()

    iso = BangaloreISO20022Engine()
    pacs008 = iso.create_sample_pacs008()
    pacs_xml = iso.generate_pacs008_xml(pacs008)
    pacs_parsed = iso.parse_iso20022_xml(pacs_xml)

    cit = BangaloreCITLogisticsEngine()
    chests = cit.get_chests()
    cit_route = cit.plan_armored_dispatch(origin_chest_id="CHEST-BLR-01", cash_needed_inr_cr=24.5, departure_hour=6)

    upi = BangaloreNPCIUPIMesh()
    upi_burst = upi.simulate_traffic_burst(transaction_count=20)
    upi_mesh = upi.get_mesh_telemetry()

    salary_rows = []
    for tier in (CompanyTier.TIER_1_GCC, CompanyTier.UNICORN_SERIES_B_PLUS, CompanyTier.EARLY_STAGE_VC, CompanyTier.IT_SERVICES_ENTERPRISE, CompanyTier.DEEP_TECH_PUBLIC):
        for role in (TechRole.SDE_1, TechRole.SDE_2, TechRole.SDE_3_SENIOR, TechRole.STAFF_PRINCIPAL, TechRole.DATA_AI_SCIENTIST):
            bm = get_salary_benchmark(tier=tier, role=role)
            salary_rows.append(bm)

    col_rows = []
    sde2_gcc = get_salary_benchmark(tier=CompanyTier.TIER_1_GCC, role=TechRole.SDE_2)
    for cl in CLUSTER_COL_PROFILES:
        col_rows.append(analyze_cluster_living(cluster=cl, bhk=2, salary=sde2_gcc))

    aether_blr = AetherRiskEngine().evaluate_location_risk(12.9716, 77.5946, 920.0, HazardType.FLOOD, 2)

    return {
        "bank_offices": bank_offices,
        "gcc_cost": gcc_cost,
        "rbi_audit": rbi_audit,
        "branches": branches,
        "talent_bands": talent_bands,
        "form_a": form_a,
        "lcr": lcr,
        "psl": psl,
        "pacs_parsed": pacs_parsed,
        "chests": chests,
        "cit_route": cit_route,
        "upi_burst": upi_burst,
        "upi_mesh": upi_mesh,
        "salary_rows": salary_rows,
        "col_rows": col_rows,
        "projects": get_project_archetypes(),
        "gcc_accounts": GCCMatrix.ACCOUNTS,
        "aether_blr": aether_blr,
    }


def _build_bengaluru_markdown(founder_company: str) -> str:
    data = _gather_bengaluru_telemetry()
    cmd = OmegaCommandCenter()
    global_md = compile_omega_codex_prompt(fmt="markdown", founder_company=founder_company)["content"]

    lines: list[str] = [
        f"# OMNIVERSE {BENGALURU_VERSION_TAG}: THE SUPREME BENGALURU & GLOBAL MASTER PROMPT",
        "",
        f"**Target Sovereign Capital / Tech Entity:** `{founder_company}`  ",
        "**Primary Physical Silicon Corridor:** `Bengaluru Urban & Rural, Karnataka, India (12.9716° N, 77.5946° E · Elev 920m)`  ",
        "**All 8 Micro-Market Clusters:** `Koramangala` · `Indiranagar` · `HSR Layout` · `Whitefield` · `Bellandur` · `Jayanagar` · `JP Nagar` · `Electronic City`  ",
        "**Premier Scientific Anchor:** `Indian Institute of Science (IISc Bengaluru)` + `IIIT-B` + `IIM Bangalore` + `ISRO / HAL / DRDO`  ",
        "**Governance & Financial Discipline:** `Air-Gapped Security Governor` (`PendingActionsQueue`, HMAC-SHA256 Sign-Off `>$10,000 USD`), strict separation of **Reconciled Collected Revenue** vs **Pipeline Value**  ",
        "",
        "---",
        "",
        "## PART I: BENGALURU SOVEREIGN ANTIGRAVITY CONSTITUTION & EXECUTION PROTOCOL",
        "",
        "```markdown",
        f"You operate as {BENGALURU_VERSION_TAG} SOVEREIGN ARCHITECT anchored in Bengaluru (Silicon Valley of India) across Core Alpha (Autonomous Commerce) + Core Beta (Aether Resilience Fabric) + OMEGA ATLAS (25 Least-Privilege Agents, 22 Tools, 300 Daily Life Playbooks).",
        "",
        "BENGALURU & PLANETARY MANDATE:",
        "1. BANKING, RBI, DPDP & ISO 20022: Enforce RBI Nrupathunga Road Bengaluru statutory compliance (Form A CRR/SLR, Basel III LCR >= 100%, Karnataka PSL >= 40%), DPDP DPO consent hygiene, CERT-In 6-hour incident SLA, pacs.008 / pacs.002 / camt.053 clearing, and PMLA/AML geo-velocity screening.",
        "2. BENGALURU GCC MATRIX & COST INFRASTRUCTURE: Command 10+ Fortune-500 Bengaluru GCCs (Wells Fargo, JPMorgan Chase India, Goldman Sachs Services, Walmart Global Tech, Cisco, Morgan Stanley, Target, Fidelity, SAP Labs) across ORR, Whitefield, Manyata, CBD & Electronic City.",
        "3. NPCI UPI MESH & CASH-IN-TRANSIT (CIT): Operate real-time VPA mesh routing across Indiranagar 100ft, Koramangala Sony World, ORR Ecospace & Whitefield ITPL while routing Silk-Board-avoiding off-peak armored chest logistics.",
        "4. ENGINEERING CAREER, TAX & ZERO-BROKERAGE HOUSING: Apply FY 2026-27 Indian New Tax Regime exact slabs, 10-month rental deposit lock opportunity-cost math, Candidate Truth Layer SHA-256 verification, and zero-brokerage Flat Radar alerts.",
        "5. GLOBAL SCIENCE, MARKETS, PROJECTS & 300 DAILY LIFE WAYS: Unite IISc Bengaluru & Top-100 Universities (`Academy-100`), `100` Global Problems, Money/Bond/Crypto Pools (`SIMULATED_REFERENCE_INDEX_USD`), `Cosmos-300`, `Omega-100`, `Megacorp-1000` & `300` Daily Life Playbooks (`LIFE-001`..`LIFE-300`).",
        "```",
        "",
        "---",
        "",
        f"## PART II: BENGALURU BANKING HQs, GCC MATRIX & COMPLIANCE (`{len(data['bank_offices'])}` Banks · `{len(data['gcc_accounts'])}` GCCs)",
        "",
        "### A. Verified Bengaluru Financial & GCC Campuses",
        "| Bank / Institution | Category | Corridor | Campus | Seats | Carpet Sqft | RBI Localized |",
        "|---|---|---|---|---:|---:|---|",
    ]
    for b in data["bank_offices"]:
        lines.append(
            f"| {b.name} | `{b.category.value}` | `{b.corridor.value}` | {b.campus_name} | {b.seats_capacity} | {b.carpet_area_sqft:,.0f} | `{b.rbi_data_localized}` |"
        )

    lines.extend(
        [
            "",
            "### B. Fortune-500 Bengaluru Enterprise GCC Matrix",
            "| GCC Account | Corridor | Sector | Headcount | Tech Stack | Readiness Score | Annual Tech Budget (USD) |",
            "|---|---|---|---:|---|---:|---:|",
        ]
    )
    for g in data["gcc_accounts"]:
        lines.append(
            f"| {g.name} | `{g.corridor.value}` | {g.sector} | {g.headcount:,} | {', '.join(g.tech_stack[:4])} | {g.readiness_score}/100 | ${g.annual_revenue_budget_usd:,.0f} |"
        )

    gcc_c = data["gcc_cost"]
    lcr = data["lcr"]
    psl = data["psl"]
    cit_r = data["cit_route"]
    lines.extend(
        [
            "",
            "### C. Live Sovereign Bengaluru Clearing, RBI Statutory & CIT Blueprint Metrics",
            f"- **ORR 1,500-Seat Ultra Grade-A GCC Blueprint:** Capex `₹{gcc_c.total_capex_inr_cr} Cr` (`${gcc_c.total_capex_usd_m}M`) | Annual Opex `₹{gcc_c.total_annual_opex_inr_cr} Cr` (`${gcc_c.total_annual_opex_usd_m}M`)",
            f"- **RBI/DPDP/CERT-In Audit Score:** `{data['rbi_audit'].overall_score}/100` (`{data['rbi_audit'].status.value}`)",
            f"- **Basel III / RBI LCR Return:** `{lcr.lcr_ratio_pct}%` (`{lcr.compliance_status}`)",
            f"- **Karnataka PSL Allocation:** `{psl.total_psl_pct}%` across `{', '.join(psl.karnataka_clusters_covered)}`",
            f"- **ISO 20022 `pacs.008` Sample MsgId:** `{data['pacs_parsed'].get('elements', {}).get('MsgId', 'MSG-BLR')}` (`currency=INR`, XML validated)",
            f"- **NPCI UPI Burst Simulation:** `{data['upi_burst']['success_rate_pct']}%` success @ `{data['upi_burst']['average_latency_ms']} ms` avg latency",
            f"- **Armored CIT Dispatch (`{cit_r.origin_chest}` @ {cit_r.departure_time_window}):** Escort `{cit_r.escort_tier.value}`, Eta `{cit_r.estimated_transit_minutes} mins`, Risk Index `{cit_r.risk_index}`, Geofence `{cit_r.geofence_status}`",
            f"- **Core Beta Aether Bengaluru Risk (`12.9716, 77.5946`, Flood):** Index `{data['aether_blr'].vulnerability_index}/100` (`{data['aether_blr'].risk_level.value}`)",
            "",
            "---",
            "",
            "## PART III: BENGALURU TECH SALARIES, NEW-REGIME TAX, COST-OF-LIVING & FLAGSHIP SYSTEMS",
            "",
            "| Cluster | 2BHK Rent (INR/mo) | 10-Mo Deposit Lock (INR) | Deposit Opp Cost (INR/yr) | Net Savings (SDE-2 GCC, INR/mo) | Savings Ratio |",
            "|---|---:|---:|---:|---:|---:|",
        ]
    )
    for col in data["col_rows"]:
        lines.append(
            f"| {col.cluster.value} | ₹{col.rent_inr:,.0f} | ₹{col.deposit_lock_amount_inr:,.0f} | ₹{col.deposit_annual_opportunity_cost_inr:,.0f} | ₹{col.monthly_savings_inr:,.0f} | {col.savings_ratio * 100:.1f}% |"
        )

    lines.extend(["", "### Bengaluru Flagship Production Systems (`BLR-PROJ-01`..`BLR-PROJ-05`)", ""])
    for p in data["projects"]:
        lines.append(f"- **`{p.project_id}` — {p.name}** ({p.primary_sector}): `{', '.join(p.core_tech_stack)}` — {p.architecture_summary}")

    lines.extend(
        [
            "",
            "---",
            "",
            f"## PART IV: ALL {len(DAILY_LIFE_300_CATALOG)} DAY-TO-DAY LIFE & BENGALURU EXECUTION WAYS (`LIFE-001`–`LIFE-300`)",
            "",
            "| ID | Domain | Playbook | Cadence | Agent | Tool | Gate | CLI |",
            "|---|---|---|---|---|---|---|---|",
        ]
    )
    for w in DAILY_LIFE_300_CATALOG:
        lines.append(
            f"| `{w.way_id}` | `{w.domain_code}` | {w.title} | `{w.cadence}` | {w.assigned_agent} | `{w.tool_name}` | `{w.safety_gate}` | `{w.cli_command}` |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            "## PART V: OMEGA AGENT OS (`25` SPECIALIZED AGENTS & `22` REGISTERED TOOLS)",
            "",
            "| # | Agent Role | Permission Tier | Whitelisted Tools | Escalation Rule |",
            "|---:|---|---|---|---|",
        ]
    )
    for a in cmd.agent_os.list_agents():
        lines.append(
            f"| {a.agent_id} | {a.role_name} | `{a.permission_tier.value}` | `{', '.join(a.authorized_tools)}` | {a.escalation_rule} |"
        )

    lines.extend(["", "---", "", "## PART VI+: COMPLETE GLOBAL PLANETARY CODEX APPENDIX (`V100,000,000.0`)", "", global_md])
    return "\n".join(lines) + "\n"


def _build_bengaluru_xml(founder_company: str) -> str:
    data = _gather_bengaluru_telemetry()
    omega_xml_raw = compile_omega_codex_prompt(fmt="xml", founder_company=founder_company)["content"]
    omega_xml_inner = "\n".join(
        line for line in omega_xml_raw.splitlines() if not line.lstrip().startswith("<?xml")
    )

    parts: list[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<omniverse_v200m_bengaluru_sovereign version="{BENGALURU_XML_VERSION}" city="Bengaluru" country="India">',
        "  <sovereign_bengaluru_directive>",
        f"    <founder_company>{xml_escape(founder_company)}</founder_company>",
        f"    <clusters_count>{len(BangaloreCluster)}</clusters_count>",
        f"    <bank_offices_count>{len(data['bank_offices'])}</bank_offices_count>",
        f"    <gcc_accounts_count>{len(data['gcc_accounts'])}</gcc_accounts_count>",
        f"    <daily_life_ways_count>{len(DAILY_LIFE_300_CATALOG)}</daily_life_ways_count>",
        "    <governance>Air-Gapped Security Governor (PendingActionsQueue, HMAC-SHA256 &gt;$10,000 USD)</governance>",
        "  </sovereign_bengaluru_directive>",
        f'  <bengaluru_clusters count="{len(BangaloreCluster)}">',
    ]
    for cl in BangaloreCluster:
        parts.append(f'    <cluster name="{xml_escape(cl.value)}" />')
    parts.append("  </bengaluru_clusters>")

    parts.append(f'  <bengaluru_gcc_matrix count="{len(data["gcc_accounts"])}">')
    for g in data["gcc_accounts"]:
        parts.append(
            f'    <gcc_account corridor="{xml_escape(g.corridor.value)}" headcount="{g.headcount}" budget_usd="{g.annual_revenue_budget_usd}">'
            f"<name>{xml_escape(g.name)}</name>"
            f"<sector>{xml_escape(g.sector)}</sector>"
            f"<location>{xml_escape(g.location_details)}</location>"
            "</gcc_account>"
        )
    parts.append("  </bengaluru_gcc_matrix>")

    parts.append(f'  <bengaluru_bank_offices count="{len(data["bank_offices"])}">')
    for b in data["bank_offices"]:
        parts.append(
            f'    <bank_office category="{xml_escape(b.category.value)}" corridor="{xml_escape(b.corridor.value)}" seats="{b.seats_capacity}">'
            f"<name>{xml_escape(b.name)}</name>"
            f"<campus>{xml_escape(b.campus_name)}</campus>"
            "</bank_office>"
        )
    parts.append("  </bengaluru_bank_offices>")

    parts.append(f'  <daily_life_300_playbooks count="{len(DAILY_LIFE_300_CATALOG)}">')
    for w in DAILY_LIFE_300_CATALOG:
        parts.append(
            f'    <way id="{xml_escape(w.way_id)}" domain="{xml_escape(w.domain_code)}" cadence="{xml_escape(w.cadence)}" tool="{xml_escape(w.tool_name)}" gate="{xml_escape(w.safety_gate)}">'
            f"<title>{xml_escape(w.title)}</title>"
            f"<scenario>{xml_escape(w.daily_life_scenario)}</scenario>"
            f"<cli>{xml_escape(w.cli_command)}</cli>"
            "</way>"
        )
    parts.append("  </daily_life_300_playbooks>")

    parts.append(omega_xml_inner)
    parts.append("</omniverse_v200m_bengaluru_sovereign>")
    return "\n".join(parts) + "\n"


def compile_bangalore_sovereign_prompt(
    fmt: str = "markdown",
    founder_company: str = "Bengaluru Sovereign Megacorp",
) -> dict[str, Any]:
    """Compile V200,000,000.0 Sovereign Bengaluru + OMEGA ATLAS Master Prompt in Markdown or XML."""
    norm = fmt.strip().lower()
    if norm in ("md", "markdown"):
        body = _build_bengaluru_markdown(founder_company)
        out_fmt = "markdown"
    elif norm == "xml":
        body = _build_bengaluru_xml(founder_company)
        out_fmt = "xml"
    else:
        raise ValueError(f"Unsupported fmt={fmt!r}; expected 'markdown' or 'xml'")

    raw = body.encode("utf-8")
    return {
        "version": BENGALURU_VERSION_TAG,
        "format": out_fmt,
        "founder_company": founder_company,
        "bangalore_clusters_count": len(BangaloreCluster),
        "gcc_accounts_count": len(GCCMatrix.ACCOUNTS),
        "life_ways_count": len(DAILY_LIFE_300_CATALOG),
        "cosmos_count": 300,
        "top1000_count": 1000,
        "line_count": body.count("\n"),
        "byte_count": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": body,
    }


def export_bangalore_sovereign_pack(
    prompts_dir: Path | str = Path("prompts"),
    root_dir: Path | str = Path("."),
    founder_company: str = "Bengaluru Sovereign Megacorp",
) -> dict[str, Any]:
    """Export validated V200M Sovereign Bengaluru Markdown and ElementTree-verified XML prompt packs."""
    p_dir = Path(prompts_dir)
    r_dir = Path(root_dir)
    p_dir.mkdir(parents=True, exist_ok=True)
    r_dir.mkdir(parents=True, exist_ok=True)

    md_res = compile_bangalore_sovereign_prompt(fmt="markdown", founder_company=founder_company)
    xml_res = compile_bangalore_sovereign_prompt(fmt="xml", founder_company=founder_company)
    ET.fromstring(xml_res["content"])

    md_path = p_dir / "BENGALURU_V200000000_SOVEREIGN_MASTER_PROMPT.md"
    xml_path = p_dir / "BENGALURU_V200000000_SOVEREIGN_MASTER_PROMPT.xml"
    root_md = r_dir / "THE_SUPREME_BENGALURU_V200000000_MASTER_PROMPT.md"

    md_path.write_text(md_res["content"], encoding="utf-8")
    xml_path.write_text(xml_res["content"], encoding="utf-8")
    root_md.write_text(md_res["content"], encoding="utf-8")

    return {
        "version": BENGALURU_VERSION_TAG,
        "founder_company": founder_company,
        "markdown_bytes": md_res["byte_count"],
        "markdown_sha256": md_res["sha256"],
        "xml_bytes": xml_res["byte_count"],
        "xml_sha256": xml_res["sha256"],
        "files": [
            str(md_path.resolve()),
            str(xml_path.resolve()),
            str(root_md.resolve()),
        ],
    }


class BangaloreSovereignEngine:
    """Executes all Bengaluru commercial, banking, UPI, ISO 20022, CIT, GCC, COL & Atlas engines end to end."""

    def __init__(self, command_center: OmegaCommandCenter | None = None) -> None:
        self.cmd = command_center or OmegaCommandCenter()
        self.fabric = UniverseHyperFabric(command_center=self.cmd)

    def execute_all(
        self,
        *,
        ctx: TenantContext,
        founder_company: str = "Bengaluru Sovereign Megacorp",
        materialize_dir: Path | None = None,
        propose_gcc_capex_gate: bool = True,
    ) -> dict[str, Any]:
        """Run every Bengaluru & OMEGA ATLAS engine cleanly with strict RBAC & SecurityGovernor gating."""
        self.cmd.security.consume_rate_limit(ctx)
        self.cmd.security.authorize(ctx, Permission.EXECUTE_SANDBOX)

        db_engine = get_engine()
        with db_engine.get_session() as session:
            cash_daemon = Bangalore247CashDaemon(session)
            daemon_hsr = cash_daemon.run_cycle(cluster=BangaloreCluster.HSR_LAYOUT, simulate_listings=True)
            daemon_summary = cash_daemon.get_summary().model_dump()

        telem = _gather_bengaluru_telemetry()
        cbs = BangaloreCoreBankingSwitch()
        cbs_txn = cbs.process_transaction(
            source_acc_num="CNRB-HQ-00101",
            dest_acc_num="GS-ORR-00303",
            amount_inr=450_000.0,
            txn_type=TransactionType.TRANSFER,
            corridor="Outer Ring Road",
        )
        aml_score, aml_flags = cbs.screen_pmla_aml(amount_inr=450_000.0, recent_txns=[cbs_txn])
        fabric_res = self.fabric.build_and_use_everything(ctx=ctx, include_ast_heal=False)

        upi_burst = telem["upi_burst"]
        upi_success_count = max(1, round(upi_burst["burst_size"] * upi_burst["success_rate_pct"] / 100.0))

        if propose_gcc_capex_gate:
            gate = self.cmd.security.gate_consequential_action(
                ctx,
                ActionType.FINANCIAL_TRANSFER,
                {
                    "scope": "BENGALURU_ORR_GCC_1500_SEAT_CAPEX",
                    "capex_usd_m": telem["gcc_cost"].total_capex_usd_m,
                    "company": founder_company,
                },
            )
        else:
            gate = {"status": "SANDBOX_PAPER_ONLY", "action_id": None}

        report: dict[str, Any] = {
            "status": "BENGALURU_DO_EVERYTHING_COMPLETE",
            "version": BENGALURU_VERSION_TAG,
            "founder_company": founder_company,
            "tenant_id": ctx.tenant_id,
            "generated_at_utc": dt.datetime.now(dt.UTC).isoformat(),
            "clusters_count": len(BangaloreCluster),
            "bank_offices_count": len(telem["bank_offices"]),
            "gcc_accounts_count": len(telem["gcc_accounts"]),
            "salary_benchmarks_count": len(telem["salary_rows"]),
            "col_clusters_count": len(telem["col_rows"]),
            "daily_life_ways_count": len(DAILY_LIFE_300_CATALOG),
            "daemon_hsr": {
                "smb_prospects_found": daemon_hsr.get("smb_prospects_found", 0),
                "listings_processed": daemon_hsr.get("listings_processed", 0),
                "projected_annual_runrate_inr": daemon_summary.get("projected_annual_runrate_inr", 0.0),
            },
            "npci_upi": {
                "burst_size": upi_burst["burst_size"],
                "success_count": upi_success_count,
                "success_rate_pct": upi_burst["success_rate_pct"],
                "average_latency_ms": upi_burst["average_latency_ms"],
                "mesh_clusters": len(telem["upi_mesh"]),
            },
            "iso20022_pacs008_valid": bool(telem["pacs_parsed"].get("elements", {}).get("MsgId")),
            "rbi_compliance_score": telem["rbi_audit"].overall_score,
            "regulatory_lcr_pct": telem["lcr"].lcr_ratio_pct,
            "karnataka_psl_pct": telem["psl"].total_psl_pct,
            "cit_armored_route": {
                "origin": telem["cit_route"].origin_chest,
                "departure_time_window": telem["cit_route"].departure_time_window,
                "estimated_transit_minutes": telem["cit_route"].estimated_transit_minutes,
                "risk_index": telem["cit_route"].risk_index,
                "geofence_status": telem["cit_route"].geofence_status,
            },
            "cbs_aml_risk_score": aml_score,
            "cbs_aml_flags": aml_flags,
            "aether_bengaluru_risk": {
                "vulnerability_index": telem["aether_blr"].vulnerability_index,
                "risk_level": str(telem["aether_blr"].risk_level.value),
            },
            "hyper_fabric_status": fabric_res["status"],
            "execution_gate": gate,
        }
        report["execution_sha256"] = hashlib.sha256(
            json.dumps(report, sort_keys=True, default=str).encode("utf-8")
        ).hexdigest()

        if materialize_dir is not None:
            out = Path(materialize_dir)
            out.mkdir(parents=True, exist_ok=True)
            jpath = out / "BENGALURU_SOVEREIGN_EXECUTION_REPORT.json"
            mpath = out / "BENGALURU_SOVEREIGN_EXECUTION_REPORT.md"
            jpath.write_text(json.dumps(report, indent=2, default=str), encoding="utf-8")
            mpath.write_text(
                "\n".join(
                    [
                        f"# {BENGALURU_VERSION_TAG} — BENGALURU DO-EVERYTHING REPORT",
                        "",
                        f"- **Generated (UTC):** `{report['generated_at_utc']}`",
                        f"- **Bank HQs / Fortune-500 GCCs:** `{report['bank_offices_count']} / {report['gcc_accounts_count']}`",
                        f"- **NPCI UPI Burst:** `{upi_burst['success_rate_pct']}%` (`{upi_burst['average_latency_ms']} ms` avg)",
                        f"- **ISO 20022 `pacs.008` Validated:** `{report['iso20022_pacs008_valid']}`",
                        f"- **RBI Compliance / LCR / Karnataka PSL:** `{report['rbi_compliance_score']}/100` | `{report['regulatory_lcr_pct']}%` | `{report['karnataka_psl_pct']}%`",
                        f"- **Aether Bengaluru Hazard Index:** `{report['aether_bengaluru_risk']['vulnerability_index']}/100`",
                        f"- **Security Execution Gate:** `{gate['status']}`",
                    ]
                )
                + "\n",
                encoding="utf-8",
            )
            report["materialized_files"] = [str(jpath), str(mpath)]

        return report
