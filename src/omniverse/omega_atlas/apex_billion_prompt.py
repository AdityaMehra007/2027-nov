"""OMNIVERSE V1,000,000,000.0 ATLAS-APEX Master Prompt Compiler & Complete Workflow Synthesizer."""

from __future__ import annotations

import hashlib
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape

from omniverse.omega_atlas.automation_suite import (
    AUTOMATION_BLUEPRINTS_60,
    SovereignAutomationEngine,
)
from omniverse.omega_atlas.bangalore_sovereign import compile_bangalore_sovereign_prompt
from omniverse.omega_atlas.daily_life_300 import DAILY_LIFE_300_CATALOG
from omniverse.omega_atlas.operations_workbench import (
    _FDE_STAGES,
    OperationsWorkforceEngine,
)
from omniverse.omega_atlas.security import Permission, TenantContext
from omniverse.omega_atlas.universe_fabric import (
    DevUniverseAdapter,
    OmniverseLedgerAdapter,
)
from omniverse.omega_atlas.venture_talent_math import VentureStudioEngine

APEX_BILLION_VERSION_TAG = "V1,000,000,000.0-ATLAS-APEX-OMNIVERSE"
APEX_BILLION_XML_VERSION = "1000000000.0-ATLAS-APEX-OMNIVERSE"


def _build_apex_markdown(founder_company: str) -> str:
    blr_md = compile_bangalore_sovereign_prompt(fmt="markdown", founder_company=founder_company)["content"]
    ops = OperationsWorkforceEngine()
    du_total = DevUniverseAdapter().total_indexed()
    ledger = OmniverseLedgerAdapter().read_summary()

    lines: list[str] = [
        f"# OMNIVERSE {APEX_BILLION_VERSION_TAG}: THE UNIFIED ONE-BILLION APEX MASTER PROMPT & WORKFLOW OPERATING SYSTEM",
        "",
        f"**Lineage Crown:** `V10` -> `V100` -> `V10k` -> `V100k` -> `V1M` -> `V10M` -> `V100M` -> `V200M (Bengaluru)` -> **`{APEX_BILLION_VERSION_TAG}`**  ",
        f"**Sovereign Entity:** `{founder_company}`  ",
        f"**Complete Unified Stack:** `{len(AUTOMATION_BLUEPRINTS_60)}` Runnable n8n/CI Workflows (`AUTO-001`..`AUTO-060`) · `300` Daily Life Playbooks (`LIFE-001`..`LIFE-300`) · `25` Least-Privilege OMEGA Agents · `22` Tools · `15` AI Ops Templates · `12` FDE Implementation Stages · `13` Venture Verticals · `{du_total:,}` DevUniverse FTS5 Knowledge Nodes · `8` Bengaluru Corridors + `10` Banks + `10` GCCs · `100` Universities · `100` Global Problems · `300` Cosmos Systems · `100` Omega Projects · `1,000` Global Companies  ",
        f"**Verified Live Ledger Snapshot:** Reconciled Collected Revenue `₹{ledger['reconciled_collected_revenue_inr']:,.2f}` (`{ledger['invoices_total']}` invoices) | Pipeline Value `₹{ledger['pipeline_value_inr']:,.2f}` (`{ledger['leads_count']}` leads)  ",
        "",
        "---",
        "",
        "## PART 0: V1,000,000,000.0 APEX CONSTITUTIONAL DIRECTIVE & REALITY GUARANTEES",
        "",
        "```markdown",
        f"You are initialized as OMEGA ATLAS {APEX_BILLION_VERSION_TAG} for {founder_company}.",
        "",
        "EXECUTION CONSTITUTION:",
        "1. DUAL-CORE SOVEREIGN ARCHITECTURE (GLOSSARY.md): Coordinate Core Alpha (Autonomous Commerce) + Core Beta (Aether Resilience Fabric) atop OMEGA ATLAS zero-trust RBAC, tenant isolation & OmniRoute cost-aware failover.",
        "2. COMPLETE 60-WORKFLOW AUTOMATION ENGINE (AUTO-001..AUTO-060): Never stop at prose specs. Compile, validate against untrusted prompt injection, gate risky webhooks via Air-Gapped Security Governor, monitor DLQ recovery, and track Measured Realized Hours separately from Projected Hours.",
        "3. EPISTEMIC RIGOR & ZERO FABRICATION: Grade research strictly across Facts, Interpretations, Hypotheses, Forecasts & Unknowns. Enforce causal feature_ts < bar_ts < exec_ts backtests. Enforce SHA-256 Candidate Truth hashes cleanly.",
        "4. ENGINEERING DISCIPLINE: Strict Red-Green-Refactor TDD, clean helpers without duplication, Ruff zero-unused lint hygiene, and 100% honest reporting of observed command/test telemetry.",
        "```",
        "",
        "---",
        "",
        f"## PART I: COMPLETE 60-WORKFLOW AUTOMATION & CI/CD MATRIX (`AUTO-001`–`AUTO-{len(AUTOMATION_BLUEPRINTS_60):03d}`)",
        "",
        "| ID | Category | Workflow Name | Trigger | Cron | Steps | Gate | API Path |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for bp in AUTOMATION_BLUEPRINTS_60:
        lines.append(
            f"| `{bp.automation_id}` | `{bp.category}` | {bp.name} | `{bp.trigger_type}` | `{bp.cron_schedule}` | "
            f"{' -> '.join(bp.steps[:3])} | `{bp.safety_gate}` | `{bp.api_action_path}` |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            "## PART II: FDE 12-STAGE DELIVERY MATRIX, VENTURE STUDIO 13 VERTICALS & OPS 15 TEMPLATES",
            "",
            "### A. Forward-Deployed Engineering (`12` Lifecycle Stages)",
        ]
    )
    for idx, st in enumerate(_FDE_STAGES, start=1):
        lines.append(f"{idx}. **{st}** — linked workflow `AUTO-{30 + idx:03d}`")

    lines.extend(["", "### B. Venture Studio (`13` Categories with `SOM <= SAM <= TAM` Discipline)"])
    for idx, vc in enumerate(VentureStudioEngine.CATEGORIES, start=1):
        lines.append(f"{idx}. **{vc}** — linked workflow `AUTO-{42 + idx:03d}`")

    lines.extend(["", "### C. AI Operations Workforce (`15` Versioned Templates with Rollback)"])
    for tpl in ops.list_templates():
        lines.append(f"- **`{tpl.template_id}` ({tpl.category})**: v{tpl.version} — `{' -> '.join(tpl.steps)}`")

    lines.extend(
        [
            "",
            "---",
            "",
            "## PART III: COMPLETE 300-WAY DAY-TO-DAY LIFE OPERATING PLAYBOOK (`LIFE-001`–`LIFE-300`)",
            "",
            "| ID | Domain | Cadence | Title | Daily Scenario | Agent | Tool | Gate | CLI Invocation |",
            "|---|---|---|---|---|---|---|---|---|",
        ]
    )
    for w in DAILY_LIFE_300_CATALOG:
        lines.append(
            f"| `{w.way_id}` | `{w.domain_code}` ({w.domain_name}) | `{w.cadence}` | {w.title} | "
            f"{w.daily_life_scenario} | `{w.assigned_agent}` | `{w.tool_name}` | `{w.safety_gate}` | `{w.cli_command}` |"
        )

    lines.extend(["", "---", "", "## PART IV+: FULL BENGALURU V200M & PLANETARY V100M CODEX", "", blr_md])
    return "\n".join(lines) + "\n"


def _build_apex_xml(founder_company: str) -> str:
    blr_xml_raw = compile_bangalore_sovereign_prompt(fmt="xml", founder_company=founder_company)["content"]
    blr_xml_inner = "\n".join(
        line for line in blr_xml_raw.splitlines() if not line.lstrip().startswith("<?xml")
    )
    du_total = DevUniverseAdapter().total_indexed()

    parts: list[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<omniverse_v1b_atlas_apex version="{APEX_BILLION_XML_VERSION}">',
        "  <apex_billion_directive>",
        f"    <founder_company>{xml_escape(founder_company)}</founder_company>",
        f"    <workflows_count>{len(AUTOMATION_BLUEPRINTS_60)}</workflows_count>",
        f"    <dev_universe_indexed>{du_total}</dev_universe_indexed>",
        f"    <fde_stages_count>{len(_FDE_STAGES)}</fde_stages_count>",
        f"    <venture_categories_count>{len(VentureStudioEngine.CATEGORIES)}</venture_categories_count>",
        "    <governance>Air-Gapped Security Governor (PendingActionsQueue, HMAC-SHA256 &gt;$10,000 USD)</governance>",
        "  </apex_billion_directive>",
        f'  <automation_workflows_60 count="{len(AUTOMATION_BLUEPRINTS_60)}">',
    ]
    for bp in AUTOMATION_BLUEPRINTS_60:
        parts.append(
            f'    <workflow id="{xml_escape(bp.automation_id)}" slug="{xml_escape(bp.slug)}" category="{xml_escape(bp.category)}" '
            f'trigger="{xml_escape(bp.trigger_type)}" cron="{xml_escape(bp.cron_schedule)}" gate="{xml_escape(bp.safety_gate)}">'
            f"<name>{xml_escape(bp.name)}</name>"
            f"<api_path>{xml_escape(bp.api_action_path)}</api_path>"
            f"<steps>{xml_escape(' -> '.join(bp.steps))}</steps>"
            "</workflow>"
        )
    parts.append("  </automation_workflows_60>")
    parts.append(f'  <fde_stages_12 count="{len(_FDE_STAGES)}">')
    for st_idx, st_name in enumerate(_FDE_STAGES, start=1):
        parts.append(f'    <stage index="{st_idx}" workflow="AUTO-{30 + st_idx:03d}">{xml_escape(st_name)}</stage>')
    parts.append("  </fde_stages_12>")
    parts.append(f'  <venture_verticals_13 count="{len(VentureStudioEngine.CATEGORIES)}">')
    for vc_idx, vc_name in enumerate(VentureStudioEngine.CATEGORIES, start=1):
        parts.append(f'    <vertical index="{vc_idx}" workflow="AUTO-{42 + vc_idx:03d}">{xml_escape(vc_name)}</vertical>')
    parts.append("  </venture_verticals_13>")
    parts.append(f'  <daily_life_ways_300 count="{len(DAILY_LIFE_300_CATALOG)}">')
    attr_q = {'"': "&quot;"}
    for w in DAILY_LIFE_300_CATALOG:
        parts.append(
            f'    <way id="{xml_escape(w.way_id, attr_q)}" domain="{xml_escape(w.domain_code, attr_q)}" '
            f'cadence="{xml_escape(w.cadence, attr_q)}" agent="{xml_escape(w.assigned_agent, attr_q)}" '
            f'tool="{xml_escape(w.tool_name, attr_q)}" gate="{xml_escape(w.safety_gate, attr_q)}">'
            f"<title>{xml_escape(w.title)}</title>"
            f"<scenario>{xml_escape(w.daily_life_scenario)}</scenario>"
            f"<cli>{xml_escape(w.cli_command)}</cli>"
            "</way>"
        )
    parts.append("  </daily_life_ways_300>")
    parts.append(blr_xml_inner)
    parts.append("</omniverse_v1b_atlas_apex>")
    return "\n".join(parts) + "\n"


def compile_apex_billion_prompt(
    fmt: str = "markdown",
    founder_company: str = "Aditya Sovereign Apex Empire",
) -> dict[str, Any]:
    """Compile V1,000,000,000.0 Unified Apex Master Prompt uniting 60 workflows, Bengaluru V200M & Global V100M."""
    norm = fmt.strip().lower()
    if norm in ("md", "markdown"):
        body = _build_apex_markdown(founder_company)
        out_fmt = "markdown"
    elif norm == "xml":
        body = _build_apex_xml(founder_company)
        out_fmt = "xml"
    else:
        raise ValueError(f"Unsupported fmt={fmt!r}; expected 'markdown' or 'xml'")

    raw = body.encode("utf-8")
    return {
        "version": APEX_BILLION_VERSION_TAG,
        "format": out_fmt,
        "founder_company": founder_company,
        "workflows_count": len(AUTOMATION_BLUEPRINTS_60),
        "daily_ways_count": 300,
        "cosmos_count": 300,
        "top1000_count": 1000,
        "line_count": body.count("\n"),
        "byte_count": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": body,
    }


def export_apex_billion_pack(
    prompts_dir: Path | str = Path("prompts"),
    root_dir: Path | str = Path("."),
    founder_company: str = "Aditya Sovereign Apex Empire",
) -> dict[str, Any]:
    """Export validated V1B Apex Markdown and ElementTree-verified XML master prompts."""
    p_dir = Path(prompts_dir)
    r_dir = Path(root_dir)
    p_dir.mkdir(parents=True, exist_ok=True)
    r_dir.mkdir(parents=True, exist_ok=True)

    md_res = compile_apex_billion_prompt(fmt="markdown", founder_company=founder_company)
    xml_res = compile_apex_billion_prompt(fmt="xml", founder_company=founder_company)
    ET.fromstring(xml_res["content"])

    md_path = p_dir / "OMNIVERSE_V1000000000_APEX_MASTER_PROMPT.md"
    xml_path = p_dir / "OMNIVERSE_V1000000000_APEX_MASTER_PROMPT.xml"
    root_md = r_dir / "THE_SUPREME_V1000000000_APEX_MASTER_PROMPT.md"

    md_path.write_text(md_res["content"], encoding="utf-8")
    xml_path.write_text(xml_res["content"], encoding="utf-8")
    root_md.write_text(md_res["content"], encoding="utf-8")

    return {
        "version": APEX_BILLION_VERSION_TAG,
        "founder_company": founder_company,
        "markdown_bytes": md_res["byte_count"],
        "markdown_sha256": md_res["sha256"],
        "xml_bytes": xml_res["byte_count"],
        "xml_sha256": xml_res["sha256"],
        "workflows_count": md_res["workflows_count"],
        "files": [
            str(md_path.resolve()),
            str(xml_path.resolve()),
            str(root_md.resolve()),
        ],
    }


def make_everything_apex(
    *,
    ctx: TenantContext,
    founder_company: str = "Aditya Sovereign Apex Empire",
    automations_out: Path | None = None,
) -> dict[str, Any]:
    """Compile V1B prompt metadata + build & validate all 60 workflows cleanly under RBAC."""
    auto_eng = SovereignAutomationEngine()
    auto_eng.security.authorize(ctx, Permission.EXECUTE_SANDBOX)
    auto_res = auto_eng.build_everything(ctx=ctx, output_dir=automations_out)
    md_meta = compile_apex_billion_prompt(fmt="markdown", founder_company=founder_company)
    return {
        "status": "APEX_BILLION_AND_ALL_WORKFLOWS_COMPLETE",
        "version": APEX_BILLION_VERSION_TAG,
        "founder_company": founder_company,
        "workflows_count": auto_res["total_workflows_compiled"],
        "n8n_validated_count": auto_res["n8n_validated_count"],
        "prompt_markdown_bytes": md_meta["byte_count"],
        "prompt_sha256": md_meta["sha256"],
        "automations_manifest_sha256": auto_res["manifest_sha256"],
    }
