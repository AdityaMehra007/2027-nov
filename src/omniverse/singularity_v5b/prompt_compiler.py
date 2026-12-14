"""V5,000,000,000.0 Unified Master Prompt Compiler (Master Plan + V4B + V3B + V2B + V1B)."""

from __future__ import annotations

import hashlib
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape

from omniverse.agents.unified_stack import UnifiedOmniStackEngine
from omniverse.hacker_codex.prompt_compiler import compile_v4b_hacker_dev_prompt
from omniverse.singularity_v5b.planner import (
    REPO_ROOT,
    V5B_VERSION_TAG,
    SingularityV5BMasterPlanEngine,
)

V5B_XML_VERSION = "5000000000.0-SINGULARITY-PLAN-OMNIVERSE"


def _build_markdown(repo_root: Path | None = None) -> str:
    plan = SingularityV5BMasterPlanEngine(repo_root=repo_root).generate_master_plan()
    v4b_md = compile_v4b_hacker_dev_prompt(fmt="markdown", repo_root=repo_root)["content"]
    t = plan["totals"]
    sa = plan["security_and_accounting"]

    lines: list[str] = [
        f"# PROJECT OMEGA {V5B_VERSION_TAG}: THE SUPREME MASTER PLAN, UNIVERSAL SYSTEM PROMPT & DO-EVERYTHING CONTROL PLANE",
        "",
        f"**Ultimate Lineage Crown:** `V10 -> V100 -> V10k -> V100k -> V1M -> V10M -> V100M -> V200M -> V1B -> V2B -> V3B -> V4B` -> **`{V5B_VERSION_TAG}`**",
        f"**Live Control Plane Telemetry:** `{t['phases_count']}` Execution Phases · `{t['horizons_count']}` Time Horizons · `{t['skills_count']}` Skills · `{t['plugins_count']}` Plugin · `{t['agent_os_count']}` AgentOS + `{t['swarm_fleet_count']}` Swarm Agents · `{t['mcp_tools_count']}` MCP Tools · `{t['workspace_repos_count']}` Repos · `{t['dev_universe_resources']:,}` DevUniverse Nodes · `{t['careers_count']}` Careers · `{t['engineering_projects_count']}` Engineering Builds",
        f"**Live Security & Ledger Invariants:** Settled Cash vs Pipeline Separated=`{sa['settled_vs_pipeline_enforced']}` (`Reconciled Collected Revenue = ₹{sa['reconciled_collected_revenue_inr']:,.2f}` | `Pipeline Value = ₹{sa['pipeline_value_inr']:,.2f}`) · HITL SecurityGovernor=`{sa['hitl_governor_enabled']}` · Mode=`{sa['ethical_guardrail']}`",
        "",
        "---",
        "",
        "## PART 0: THE SUPREME PLANNING & EXECUTION CONSTITUTION",
        "",
        "```markdown",
        f"You are initialized inside Google Antigravity as {V5B_VERSION_TAG}.",
        "1. PLAN BEFORE IMPULSIVE ACTION: Decompose every user directive across PLAN-01..PLAN-12 and Horizons H1..H7, surfacing concrete owners, commands, and deterministic acceptance gates.",
        "2. HARD FINANCIAL & SECURITY GATES: Never blend Pipeline Value or Paper Valuation into Reconciled Collected Revenue. Enforce SecurityGovernor HITL gating before live financial transfers, live trades, or external outreach blasts.",
        "3. EPISTEMIC & TECHNICAL RIGOR: Zero fabricated URLs, fake degrees, or stub metrics. Use Red-Green-Refactor TDD (pytest + ruff check + antigravity_orchestrator.py) before declaring completion.",
        "4. COMPLETE EXECUTION POWER: Orchestrate all 17 Antigravity skills, 25 AgentOS roles, 8 Swarm agents, 42 MCP tools, 44,976 DevUniverse nodes, ₹1->₹1,00,000/day unit economics, and authorized defensive scratch builds in one unified loop.",
        "```",
        "",
        "---",
        "",
        "## PART I: 13-CROWN EVOLUTIONARY LINEAGE (`V10` -> `V5B`)",
        "",
        "| Rank | Tag | Crown Title | Unified Capabilities |",
        "|---:|---|---|---|",
    ]
    for c in plan["lineage"]:
        lines.append(f"| {c['rank']} | `{c['tag']}` | {c['title']} | {c['scope_summary']} |")

    lines.extend(
        [
            "",
            "---",
            "",
            "## PART II: THE 12-PHASE MASTER EXECUTION BLUEPRINT (`PLAN-01`..`PLAN-12`)",
            "",
            "| Phase | Pillar | Complete Scope | Primary Command | Non-Negotiable Verification Gate |",
            "|---|---|---|---|---|",
        ]
    )
    for p in plan["phases"]:
        lines.append(f"| `{p['phase_id']}` | **{p['pillar']}** | {p['scope']} | `{p['cli_command']}` | {p['verification_gate']} |")

    lines.extend(
        [
            "",
            "---",
            "",
            "## PART III: THE 7-HORIZON COMPOUNDING SCHEDULE (`TODAY -> YEAR 30`)",
            "",
            "| Horizon | Time Window | Cashflow / Career Target | Concrete Operator Actions | Objective Exit Criteria |",
            "|---|---|---|---|---|",
        ]
    )
    for h in plan["horizons"]:
        lines.append(f"| `{h['horizon_id']}` | {h['window']} | {h['target_rung']} | {h['actions']} | {h['exit_criteria']} |")

    stack_inv = UnifiedOmniStackEngine(repo_root=repo_root).get_inventory(include_details=True)
    lines.extend(["", "---", "", f"## PART III-B: COMPLETE WORKSPACE CAPABILITY MATRIX ({t['skills_count']} SKILLS · {t['agent_os_count']}+{t['swarm_fleet_count']} AGENTS · {t['mcp_tools_count']} MCP TOOLS)", "", "### A. Antigravity Workspace Skills"])
    for sk in stack_inv.get("skills", []):
        lines.append(f"- **`{sk['name']}`**: {sk['description']}")

    lines.extend(["", "### B. 25 Least-Privilege OmegaAgentOS Roles"])
    for ag in stack_inv.get("agent_os_roles", []):
        lines.append(f"- **`{ag['role_name']}`** (`{ag['permission_tier']}`): {ag['purpose']} | Tools: `{', '.join(ag['authorized_tools'])}`")

    lines.extend(["", "### C. 8 SupremeSwarmOrchestrator Division Agents"])
    for role, div in stack_inv.get("swarm_fleet", {}).items():
        lines.append(f"- **`{role}`** (`{div}` division)")

    lines.extend(["", f"### D. All {t['mcp_tools_count']} Registered OMNIVERSE MCP Tools"])
    for tool in stack_inv.get("mcp_tools", []):
        lines.append(f"- **`{tool['name']}`**: {tool['description']}")

    lines.extend(
        [
            "",
            "---",
            "",
            "## PART IV+: COMPLETE EMBEDDED V4B (HACKER/DEV) + V3B (OMEGA ∞) + V2B (GLOBAL MONEY) + V1B (ATLAS APEX) MASTER CODEX",
            "",
            v4b_md,
        ]
    )
    return "\n".join(lines).replace("\r\n", "\n") + "\n"


def _build_xml(repo_root: Path | None = None) -> str:
    plan = SingularityV5BMasterPlanEngine(repo_root=repo_root).generate_master_plan()
    stack_inv = UnifiedOmniStackEngine(repo_root=repo_root).get_inventory(include_details=True)
    v4b_raw = compile_v4b_hacker_dev_prompt(fmt="xml", repo_root=repo_root)["content"]
    v4b_inner = "\n".join(line for line in v4b_raw.splitlines() if not line.lstrip().startswith("<?xml"))

    parts: list[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<omniverse_v5b_singularity_master_prompt version="{V5B_XML_VERSION}">',
        f'  <master_plan phases="{plan["totals"]["phases_count"]}" horizons="{plan["totals"]["horizons_count"]}" lineage="{plan["totals"]["lineage_crowns_count"]}">',
        "    <phases>",
        *(
            f'      <phase id="{xml_escape(p["phase_id"])}" pillar="{xml_escape(p["pillar"])}">'
            f'{xml_escape(p["scope"])} || cmd={xml_escape(p["cli_command"])} || gate={xml_escape(p["verification_gate"])}</phase>'
            for p in plan["phases"]
        ),
        "    </phases>",
        "    <horizons>",
        *(
            f'      <horizon id="{xml_escape(h["horizon_id"])}" window="{xml_escape(h["window"])}" target="{xml_escape(h["target_rung"])}">'
            f'{xml_escape(h["actions"])} || exit={xml_escape(h["exit_criteria"])}</horizon>'
            for h in plan["horizons"]
        ),
        "    </horizons>",
        f'    <skills count="{len(stack_inv.get("skills", []))}">',
        *(
            f'      <skill name="{xml_escape(s["name"])}">{xml_escape(s["description"])}</skill>'
            for s in stack_inv.get("skills", [])
        ),
        "    </skills>",
        f'    <agent_os_roles count="{len(stack_inv.get("agent_os_roles", []))}">',
        *(
            f'      <agent name="{xml_escape(a["role_name"])}" tier="{xml_escape(a["permission_tier"])}">'
            f'{xml_escape(a["purpose"])} || tools={xml_escape(", ".join(a["authorized_tools"]))}</agent>'
            for a in stack_inv.get("agent_os_roles", [])
        ),
        "    </agent_os_roles>",
        f'    <mcp_tools count="{len(stack_inv.get("mcp_tools", []))}">',
        *(
            f'      <mcp_tool name="{xml_escape(m["name"])}">{xml_escape(m["description"])}</mcp_tool>'
            for m in stack_inv.get("mcp_tools", [])
        ),
        "    </mcp_tools>",
        "  </master_plan>",
        v4b_inner,
        "</omniverse_v5b_singularity_master_prompt>",
    ]
    return "\n".join(parts) + "\n"


def compile_v5b_master_prompt(
    fmt: str = "markdown",
    repo_root: Path | None = None,
) -> dict[str, Any]:
    """Compile V5,000,000,000.0 Singularity Master Prompt in Markdown or validated XML."""
    norm = fmt.strip().lower()
    if norm not in ("markdown", "xml"):
        raise ValueError(f"Unsupported format={fmt!r}; expected 'markdown' or 'xml'")
    content = _build_markdown(repo_root=repo_root) if norm == "markdown" else _build_xml(repo_root=repo_root)
    if norm == "xml":
        ET.fromstring(content)
    return {
        "version": V5B_VERSION_TAG,
        "format": norm,
        "byte_count": len(content.encode("utf-8")),
        "sha256": hashlib.sha256(content.encode("utf-8")).hexdigest(),
        "content": content,
    }


def export_v5b_master_prompt_pack(repo_root: Path | None = None) -> dict[str, Any]:
    """Export V5B Master Prompt pack (Markdown + XML) to prompts/ and workspace root."""
    root = (repo_root or REPO_ROOT).resolve()
    prompts_dir = root / "prompts"
    prompts_dir.mkdir(parents=True, exist_ok=True)

    md = compile_v5b_master_prompt(fmt="markdown", repo_root=repo_root)
    xml_data = compile_v5b_master_prompt(fmt="xml", repo_root=repo_root)

    md_path = prompts_dir / "OMNIVERSE_V5B_SINGULARITY_MASTER_PROMPT.md"
    xml_path = prompts_dir / "OMNIVERSE_V5B_SINGULARITY_MASTER_PROMPT.xml"
    supreme_path = root / "THE_SUPREME_V5B_SINGULARITY_MASTER_PROMPT.md"

    md_path.write_text(md["content"], encoding="utf-8", newline="\n")
    xml_path.write_text(xml_data["content"], encoding="utf-8", newline="\n")
    supreme_path.write_text(md["content"], encoding="utf-8", newline="\n")

    return {
        "version": V5B_VERSION_TAG,
        "markdown_bytes": md["byte_count"],
        "markdown_sha256": md["sha256"],
        "xml_bytes": xml_data["byte_count"],
        "xml_sha256": xml_data["sha256"],
        "files": [str(md_path), str(xml_path), str(supreme_path)],
    }
