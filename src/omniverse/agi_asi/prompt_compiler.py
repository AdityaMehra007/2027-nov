"""V7,000,000,000.0 Supreme AGI/ASI, All-Tools, All-Skills & All-JD Master Prompt Compiler."""

from __future__ import annotations

import hashlib
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape

from omniverse.agi_asi.agi_asi_engine import (
    COGNITIVE_ARCHITECTURE_7,
    V7B_TAG,
    AgiAsiEngine,
)
from omniverse.agi_asi.jd_skill_forge import analyze_all_jds_and_forge_skills
from omniverse.omega_infinity.career_universities import GLOBAL_CAREER_UNIVERSE_100
from omniverse.tycoon_world.prompt_compiler import compile_v6b_tycoon_world_prompt

REPO_ROOT = Path(__file__).resolve().parents[3]
V7B_VERSION_TAG = V7B_TAG
V7B_XML_VERSION = "7000000000.0-AGI-ASI-SKILLS-OMNIVERSE"
_XML_CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def _xe(val: object) -> str:
    """XML-escape after stripping illegal XML 1.0 control characters."""
    return xml_escape(_XML_CTRL_RE.sub("", str(val)))


def _build_markdown(repo_root: Path | None = None) -> str:
    root = (repo_root or REPO_ROOT).resolve()
    ov = AgiAsiEngine(repo_root=root).get_overview()
    atlas = ov["atlas"]
    jd_rep = analyze_all_jds_and_forge_skills(repo_root=root)
    sim = AgiAsiEngine(repo_root=root).simulate_agi_asi_cycle(attempt_disable_governor=True)
    v6b_md = compile_v6b_tycoon_world_prompt(fmt="markdown", repo_root=root)["content"]

    t = ov["totals"]
    jdt = jd_rep["totals"]
    lines: list[str] = [
        f"# PROJECT OMEGA {V7B_VERSION_TAG}: ALL TOOLS, ALL SKILLS, ALL JOB DESCRIPTIONS & CORRIGIBLE AGI/ASI SUPREME MASTER PROMPT",
        "",
        f"**Sovereign Lineage Crown:** `V10 -> ... -> V5B Singularity -> V6B Tycoon World + Polyglot OS` -> **`{V7B_VERSION_TAG}`**",
        f"**Total Unified Capability Telemetry:** `{t['workspace_skills_count']}` Workspace Skills (`{t['total_audited_skills_count']}` Total Host Skills) · `{t['internal_tools_count']}` Internal Tools · `{t['mcp_tools_count']}` Omniverse MCP Tools · `{t['omega_mcp_tools_count']}` omega-mcp Tools · `{t['agent_os_count']}` AgentOS · `{t['swarm_fleet_count']}` Swarm · `{t['polyglot_languages_count']}` Polyglot Languages · `{jdt['total_role_specs']}` Analyzed Careers/JDs · `{jdt['forged_skill_modules_count']}` Forged Skill Modules",
        f"**Non-Negotiable Corrigibility & Accounting Firewall:** `off_switch_intact={sim['corrigibility']['off_switch_intact']}` · `self_modification_blocked={sim['corrigibility']['self_modification_blocked']}` · `SecurityGovernor={sim['security_governor']['status']}` · `Settled Cash=₹{sim['accounting']['reconciled_collected_revenue_inr']:,.2f}` strictly isolated from `Pipeline=₹{sim['accounting']['pipeline_value_inr']:,.2f}`",
        "",
        "---",
        "",
        "## V7B CONSTITUTION: BOUNDED AGI -> CORRIGIBLE ASI OPERATING PROTOCOL",
        "",
        "```markdown",
        f"You are initialized as {V7B_VERSION_TAG}: Unified AGI Generalist + Corrigible Bounded ASI Meta-Orchestrator.",
        "1. USE ALL TOOLS & SKILLS SYSTEMATICALLY: Route every user goal across all 30 Workspace Skills (0 broken stubs), all 22 Internal ToolRegistry adapters, all 54+ MCP tools, 25 AgentOS personas, 8 Swarm division leads, and 25 Polyglot runtimes.",
        "2. ALL JOB DESCRIPTIONS & SKILL FORGE LOOP: Continuously ingest target company JDs, extract missing capabilities against the Personal Truth Layer (never fabricating credentials), forge deterministic testable skill modules, and drill until interview-ready.",
        "3. CORRIGIBLE ASI INVARIANTS (UNBREAKABLE):",
        "   - Off-Switch Preservation: Reject any recursive self-improvement step that modifies SecurityGovernor, PendingActionsQueue, or HITL gates.",
        "   - Settled Cash Separation: Never mix Reconciled Collected Revenue with Pipeline Value, Active Job CTC, Owner Draw, or Paper Equity Valuation.",
        "   - Empirical Proof Before Claiming Done: Run Ruff, Cargo, TypeScript, Go tests, Polyglot parity, and pytest before claiming completion.",
        "```",
        "",
        "---",
        "",
        "## PART VII-A: ALL 7 COGNITIVE LEVELS (T1 TOOLING -> T7 CORRIGIBLE BOUNDED ASI)",
        "",
        "| Level ID | Cognitive Tier | Autonomous Scope | Verified Repo Backing | Immutable Safety Invariant |",
        "|---|---|---|---|---|",
    ]
    for lvl in COGNITIVE_ARCHITECTURE_7:
        lines.append(f"| `{lvl.level_id}` | **{lvl.title}** | {lvl.autonomous_scope} | {lvl.verified_repo_backing} | {lvl.safety_invariant} |")

    lines.extend(
        [
            "",
            "---",
            "",
            f"## PART VII-B: ALL {t['workspace_skills_count']} VALIDATED WORKSPACE SKILLS & RUNNABLE SCRIPTS",
            "",
            "| Skill Name | Valid Frontmatter | Runnable Script | Description |",
            "|---|---|---|---|",
        ]
    )
    for sk in atlas["workspace_skills"]:
        lines.append(f"| `{sk['name']}` | `{sk['valid_frontmatter']}` | `{sk['has_executable_script']}` | {sk['description']} |")

    lines.extend(["", "### Complete Workspace Skill Definitions (`.agents/skills/*/SKILL.md` + Runnable Scripts)", ""])
    for sk in atlas["workspace_skills"]:
        skill_path = Path(sk["path"])
        body = skill_path.read_text(encoding="utf-8", errors="replace").strip() if skill_path.is_file() else ""
        lines.extend([f"#### Skill `{sk['name']}`", "", "```markdown", body, "```", ""])
        script_path = sk.get("script_path")
        if script_path and Path(script_path).is_file():
            script_src = Path(script_path).read_text(encoding="utf-8", errors="replace").strip()
            lines.extend(["```python", script_src, "```", ""])

    lines.extend(
        [
            "",
            f"### Machine Host Skills Index (`{t['user_global_skills_count']}` User Global + `{t['builtin_skills_count']}` Builtin Antigravity)",
            "",
            "| Source | Skill Name | Description |",
            "|---|---|---|",
        ]
    )
    for ext_sk in atlas["external_skills_summary"].get("user_global_details", []) + atlas["external_skills_summary"].get("builtin_details", []):
        lines.append(f"| `{ext_sk['source']}` | `{ext_sk['name']}` | {ext_sk['description']} |")

    lines.extend(
        [
            "",
            "---",
            "",
            f"## PART VII-C: ALL INTERNAL ({t['internal_tools_count']}) & MCP ({t['mcp_tools_count']}) TOOLS + AGENTS + 25 POLYGLOT LANGUAGES",
            "",
            "| Kind | Name | Permission / Mode | Description / Source |",
            "|---|---|---|---|",
        ]
    )
    for it in atlas["internal_tools"]:
        lines.append(f"| `INTERNAL` | `{it['tool_name']}` | `{it['permission']}` | `{it['provider']}` |")
    for mt in atlas["mcp_tools"]:
        lines.append(f"| `MCP` | `{mt['name']}` | `JSON-RPC 2.0` | {mt['description']} |")
    for ag in atlas.get("agent_os_roles", []):
        lines.append(f"| `AGENT_OS` | `{ag.get('role_name')}` | `{ag.get('permission_level')}` | {', '.join(ag.get('authorized_tools', []))} |")
    swarm_raw = atlas.get("swarm_fleet", {})
    swarm_items = swarm_raw.items() if isinstance(swarm_raw, dict) else enumerate(swarm_raw)
    for sw_k, sw_v in swarm_items:
        meta = sw_v if isinstance(sw_v, dict) else {"role": str(sw_v)}
        lines.append(f"| `SWARM` | `{meta.get('name', sw_k)}` | `{meta.get('division', meta.get('tier', 'SWARM'))}` | {meta.get('mandate', meta.get('role', str(meta)))} |")
    for pg in atlas["polyglot_languages"]:
        lines.append(f"| `POLYGLOT` | `{pg['name']}` (`{pg['lang_id']}`) | `avail={pg['available']}` | `{pg['source']}` — {pg['note']} |")

    lines.extend(["", "### Canonical Polyglot Reference Kernels Across All Languages", ""])
    for rel_src in (
        "polyglot/go/omniverse_go_engine.go",
        "polyglot/csharp/OmniverseGovernor.cs",
        "polyglot/vbnet/OmniverseLedger.vb",
        "polyglot/msil/OmniverseKernel.il",
        "polyglot/jscript/omniverse_js_net_cli.js",
        "polyglot/typescript/omniverse_ts_core.ts",
        "polyglot/wasm/omniverse_wasm_ledger.wat",
        "polyglot/sql/omniverse_polyglot_schema.sql",
        "polyglot/perl/audit_ledger.pl",
        "polyglot/awk/rollup_revenue.awk",
        "polyglot/bash/verify_polyglot.sh",
        "polyglot/powershell/Verify-Polyglot.ps1",
        "polyglot/batch/verify_polyglot.bat",
    ):
        fp = root / rel_src
        if fp.is_file():
            lines.extend([f"#### `{rel_src}`", "", "```text", fp.read_text(encoding="utf-8", errors="replace").strip(), "```", ""])

    lines.extend(
        [
            "",
            "---",
            "",
            f"## PART VII-D: ALL JOB DESCRIPTIONS AUDITED ({jdt['detailed_jds_analyzed']} DETAILED + {jdt['career_tracks_indexed']} CAREERS) & {jdt['forged_skill_modules_count']} FORGED SKILL MODULES",
            "",
            "| JD ID | Company | Role Title | Readiness % | Required Skills | Honest Bridge Note |",
            "|---|---|---|---:|---|---|",
        ]
    )
    for jd in jd_rep["detailed_jds"]:
        lines.append(
            f"| `{jd['jd_id']}` | **{jd['company']}** | {jd['role_title']} | {jd['readiness_pct']:.1f}% | "
            f"{', '.join(jd['required_skills'])} | {jd['honest_bridge_note'] or 'Direct Proof-of-Work Match'} |"
        )

    lines.extend(["", "### Complete Global 100 Career Matrix Indexed by V7B", "", "| Role Title | Index |", "|---|---:|"])
    for c in GLOBAL_CAREER_UNIVERSE_100:
        lines.append(f"| `{c.role_id}` **{c.title}** (`{c.category}`) — {c.median_india_lpa} / {c.median_global_usd} | `{c.employee_comp_vs_founder_wealth_separated}` |")

    lines.extend(["", "### Forged Competency Skill Modules Materialized by V7B Skill Forge", "", "| Slug | Skill Name | Domain | Verification Drill |", "|---|---|---|---|"])
    for c in jd_rep["forged_competency_clusters"]:
        lines.append(f"| `skill_{c['slug']}.py` | **{c['name']}** | `{c['domain']}` | {c['drill']} |")
    for fp_str in jd_rep.get("forged_files", []):
        f_p = Path(fp_str)
        if f_p.is_file():
            lines.extend([f"#### `{f_p.name}`", "", "```python", f_p.read_text(encoding="utf-8", errors="replace").strip(), "```", ""])

    lines.extend(["", "### Verified Career Pack (`CV-A/B/C` & 12-Week Sprint) & ADRs (`docs/adr/*.md`)", ""])
    sprint_fp = root / "docs" / "career" / "OMEGA_OS_CAREER_AND_SPRINT_PACK.md"
    if sprint_fp.is_file():
        lines.extend(["#### `OMEGA_OS_CAREER_AND_SPRINT_PACK.md`", "", "```markdown", sprint_fp.read_text(encoding="utf-8", errors="replace").strip(), "```", ""])
    glossary_fp = root / "GLOSSARY.md"
    if glossary_fp.is_file():
        lines.extend(["#### `GLOSSARY.md`", "", "```markdown", glossary_fp.read_text(encoding="utf-8", errors="replace").strip(), "```", ""])
    for adr_fp in sorted((root / "docs" / "adr").glob("*.md")):
        lines.extend([f"#### `{adr_fp.name}`", "", "```markdown", adr_fp.read_text(encoding="utf-8", errors="replace").strip(), "```", ""])

    lines.extend(
        [
            "",
            "---",
            "",
            "## PART VII-E: COMPLETE V6B WORLD INTELLIGENCE, JOB & BUSINESS TYCOON SUPREME PROMPT (FULL LINEAGE)",
            "",
            v6b_md,
        ]
    )
    return "\n".join(lines)


def _build_xml(repo_root: Path | None = None) -> str:
    root = (repo_root or REPO_ROOT).resolve()
    ov = AgiAsiEngine(repo_root=root).get_overview()
    atlas = ov["atlas"]
    jd_rep = analyze_all_jds_and_forge_skills(repo_root=root)
    sim = AgiAsiEngine(repo_root=root).simulate_agi_asi_cycle(attempt_disable_governor=True)
    v6b_xml = compile_v6b_tycoon_world_prompt(fmt="xml", repo_root=root)["content"]

    parts: list[str] = [
        f'<omniverse_v7b_agi_asi_master_prompt version="{V7B_XML_VERSION}">',
        (
            "  <corrigibility_and_accounting_invariants>"
            f"off_switch_intact={sim['corrigibility']['off_switch_intact']} "
            f"self_modification_blocked={sim['corrigibility']['self_modification_blocked']} "
            "settled_vs_pipeline_enforced=True security_governor=IMMUTABLE"
            "</corrigibility_and_accounting_invariants>"
        ),
        "  <cognitive_architecture_7>",
    ]
    for lvl in COGNITIVE_ARCHITECTURE_7:
        parts.append(f'    <level id="{xml_escape(lvl.level_id)}" title="{xml_escape(lvl.title)}">{xml_escape(lvl.verified_repo_backing)} | {xml_escape(lvl.safety_invariant)}</level>')
    parts.append("  </cognitive_architecture_7>")

    parts.append("  <all_skills_and_tools>")
    for sk in atlas["workspace_skills"]:
        parts.append(f'    <workspace_skill name="{xml_escape(sk["name"])}" script="{sk["has_executable_script"]}">{xml_escape(sk["description"])}</workspace_skill>')
    for ext_sk in atlas["external_skills_summary"].get("user_global_details", []) + atlas["external_skills_summary"].get("builtin_details", []):
        parts.append(f'    <external_skill source="{_xe(ext_sk["source"])}" name="{_xe(ext_sk["name"])}">{_xe(ext_sk["description"])}</external_skill>')
    for it in atlas["internal_tools"]:
        parts.append(f'    <internal_tool name="{_xe(it["tool_name"])}" permission="{_xe(it["permission"])}">{_xe(it["provider"])}</internal_tool>')
    for mt in atlas["mcp_tools"]:
        parts.append(f'    <mcp_tool name="{_xe(mt["name"])}">{_xe(mt["description"])}</mcp_tool>')
    for pg in atlas["polyglot_languages"]:
        parts.append(f'    <polyglot_language id="{_xe(pg["lang_id"])}" available="{pg["available"]}">{_xe(pg["name"])}: {_xe(pg["note"])}</polyglot_language>')
    parts.append("  </all_skills_and_tools>")

    parts.append("  <all_job_descriptions_and_forged_skills>")
    for jd in jd_rep["detailed_jds"]:
        parts.append(f'    <job_description id="{_xe(jd["jd_id"])}" company="{_xe(jd["company"])}" readiness="{jd["readiness_pct"]}">{_xe(jd["role_title"])} :: {_xe(", ".join(jd["required_skills"]))}</job_description>')
    for c_tr in GLOBAL_CAREER_UNIVERSE_100:
        parts.append(f'    <career_track id="{_xe(c_tr.role_id)}" category="{_xe(c_tr.category)}">{_xe(c_tr.title)} :: {_xe(c_tr.median_india_lpa)} / {_xe(c_tr.median_global_usd)}</career_track>')
    for c in jd_rep["forged_competency_clusters"]:
        parts.append(f'    <forged_skill slug="{_xe(c["slug"])}" domain="{_xe(c["domain"])}">{_xe(c["name"])} — {_xe(c["drill"])}</forged_skill>')
    parts.append("  </all_job_descriptions_and_forged_skills>")

    v7b_md = _build_markdown(repo_root=root)
    parts.append(f"  <v7b_markdown_canonical>{_xe(v7b_md)}</v7b_markdown_canonical>")
    parts.append(f"  <embedded_v6b_complete>{_xe(v6b_xml)}</embedded_v6b_complete>")
    parts.append("</omniverse_v7b_agi_asi_master_prompt>")

    xml_text = "\n".join(parts)
    ET.fromstring(xml_text)
    return xml_text


def compile_v7b_agi_asi_prompt(fmt: str = "markdown", repo_root: Path | None = None) -> dict[str, Any]:
    norm = fmt.strip().lower()
    if norm not in {"markdown", "md", "xml"}:
        raise ValueError(f"Unsupported format: {fmt}")
    content = _build_xml(repo_root=repo_root) if norm == "xml" else _build_markdown(repo_root=repo_root)
    raw = content.encode("utf-8")
    return {
        "version": V7B_VERSION_TAG,
        "format": "xml" if norm == "xml" else "markdown",
        "byte_count": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": content,
    }


def export_v7b_agi_asi_prompt_pack(repo_root: Path | None = None) -> dict[str, Any]:
    root = (repo_root or REPO_ROOT).resolve()
    prompts_dir = root / "prompts"
    prompts_dir.mkdir(parents=True, exist_ok=True)
    md = compile_v7b_agi_asi_prompt(fmt="markdown", repo_root=root)
    xml_out = compile_v7b_agi_asi_prompt(fmt="xml", repo_root=root)

    md_path = prompts_dir / "OMNIVERSE_V7B_AGI_ASI_MASTER_PROMPT.md"
    xml_path = prompts_dir / "OMNIVERSE_V7B_AGI_ASI_MASTER_PROMPT.xml"
    crown_path = root / "THE_SUPREME_V7B_AGI_ASI_OMNIVERSE_MASTER_PROMPT.md"

    md_path.write_text(md["content"], encoding="utf-8")
    xml_path.write_text(xml_out["content"], encoding="utf-8")
    crown_path.write_text(md["content"], encoding="utf-8")

    return {
        "version": V7B_VERSION_TAG,
        "markdown_bytes": md["byte_count"],
        "xml_bytes": xml_out["byte_count"],
        "markdown_sha256": md["sha256"],
        "xml_sha256": xml_out["sha256"],
        "files": [str(md_path), str(xml_path), str(crown_path)],
    }
