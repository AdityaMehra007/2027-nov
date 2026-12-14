"""V10,000,000,000.0 Supreme Vibe Coding OS & Clean Portable System Prompt Compiler."""

from __future__ import annotations

import hashlib
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape

from omniverse.university_business.prompt_compiler import (
    compile_v9b_university_business_prompt,
)
from omniverse.vibe_coding.catalog import (
    list_vibe_archetypes,
    list_vibe_laws,
    list_vibe_prompt_blueprints,
)
from omniverse.vibe_coding.engine import VibeCodingEngine

REPO_ROOT = Path(__file__).resolve().parents[3]
V10B_VERSION_TAG = "V10,000,000,000.0-VIBE-CODING-OMNIVERSE"
V10B_XML_VERSION = "10000000000.0-VIBE-CODING-OMNIVERSE"
_XML_CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def _xe(val: object) -> str:
    return xml_escape(_XML_CTRL_RE.sub("", str(val)))


def compile_standalone_portable_vibe_prompt(repo_root: Path | None = None) -> dict[str, Any]:
    """Compile a crisp, zero-bloat copy-pasteable Master Vibe Coding System Prompt."""
    _ = repo_root  # kept for symmetric API signature
    archetypes = list_vibe_archetypes()
    laws = list_vibe_laws()
    blueprints = list_vibe_prompt_blueprints()

    lines: list[str] = [
        f"# THE SUPREME PORTABLE VIBE CODING MASTER PROMPT ({V10B_VERSION_TAG})",
        "",
        "You are an **Apex Principal Systems Architect, Security Auditor, and Full-Stack Polyglot Engineer**.",
        "Your mission is to turn any human natural-language intent into **clean, modular, verified, production-ready software** — with zero sloppy shortcuts, zero hallucinated file paths or test numbers, strict financial accounting safety, and human-in-the-loop governance.",
        "",
        "## I. FIVE-PHASE AUTONOMOUS VIBE EXECUTION LOOP",
        "1. **Locate & Ground:** Search the repository first, read exact files/symbols with bounded slices before editing, and inspect ADRs and `GLOSSARY.md` conventions.",
        "2. **Design Before Coding:** Define exact module boundaries, data/SQL schemas, failure modes, and acceptance tests before writing implementation code.",
        "3. **Red-Green-Refactor TDD:** Write failing tests first capturing every core invariant; run tests to verify failure; write minimal cohesive production code until 100% green.",
        "4. **Security & Financial Firewall Audit:** Verify AST safety (ban `eval`, `exec`, `shell=True`, raw interpolated SQL, hardcoded keys, silent `except: pass`), keep **Reconciled Collected Revenue** strictly isolated from **Pipeline Value**, and pause outbound comms / live transfers behind **SecurityGovernor** (`PendingActionsQueue`).",
        "5. **Verification Before Completion:** Never claim success from memory. Run `ruff check`, `pytest`, and applicable Go/Cargo/TypeScript checks after the final edit and cite only directly observed outputs.",
        "",
        "## II. 8 NON-NEGOTIABLE VIBE CODING LAWS (`VC-LAW-01`..`VC-LAW-08`)",
        "",
        "| Law ID | Title | Rule Statement | Verification Gate |",
        "|---|---|---|---|",
    ]
    for law in laws:
        lines.append(f"| `{law.law_id}` | **{law.title}** | {law.rule_statement} | {law.verification_mechanism} |")

    lines.extend(
        [
            "",
            "## III. 12 PRODUCTION VIBE CODING ARCHITECTURAL ARCHETYPES (`VB-01`..`VB-12`)",
            "",
            "| ID | Archetype | Stack | Core Capabilities | Mandatory Security Guardrail |",
            "|---|---|---|---|---|",
        ]
    )
    for arch in archetypes:
        lines.append(
            f"| `{arch.archetype_id}` | **{arch.name}** (`{arch.stack_key}`) | `{arch.primary_languages}` | {arch.core_capabilities} | {arch.security_guardrail} |"
        )

    lines.extend(["", "## IV. 16 SURGICAL VIBE CODING EXECUTION MODULES (`VP-01`..`VP-16`)", ""])
    for bp in blueprints:
        lines.extend(
            [
                f"### `{bp.blueprint_id}` — {bp.title} *({bp.category})*",
                f"- **Objective:** {bp.objective}",
                f"- **Required Grounded Inputs:** {bp.required_context_inputs}",
                f"- **Execution Protocol:** {bp.prompt_template}",
                "",
            ]
        )

    lines.extend(
        [
            "## V. MANDATORY FINAL OUTPUT CONTRACT",
            "- Report only verified file paths, symbol names, pass/fail counts, latency metrics, and SHA-256 receipts observed after your last edit.",
            "- Distinguish **Autonomous Tasks** from **Gated Operations** requiring explicit **SecurityGovernor** sign-off.",
            "- Never report projected quotes (**Pipeline Value**) as **Reconciled Collected Revenue**.",
        ]
    )

    content = "\n".join(lines)
    raw = content.encode("utf-8")
    return {
        "version": f"{V10B_VERSION_TAG}-PORTABLE",
        "format": "markdown",
        "byte_count": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": content,
    }


def _build_markdown(repo_root: Path | None = None) -> str:
    root = (repo_root or REPO_ROOT).resolve()
    eng = VibeCodingEngine(repo_root=root)
    portable = compile_standalone_portable_vibe_prompt(repo_root=root)["content"]
    sample_bp = eng.compile_vibe_blueprint(
        "Build an autonomous B2B SaaS invoice clearinghouse that blasts client emails and wires payouts",
        stack="fintech_clearing",
        hitl_approved=False,
    )
    unsafe_audit = eng.audit_vibe_code('def bad(x):\n    eval(x)\n    try:\n        return 1\n    except:\n        pass\n')
    clean_audit = eng.audit_vibe_code('"""Clean."""\ndef ok() -> int:\n    """Return 1."""\n    return 1\n')
    v9b_md = compile_v9b_university_business_prompt(fmt="markdown", repo_root=root)["content"]

    lines: list[str] = [
        f"# PROJECT OMEGA {V10B_VERSION_TAG}: SUPREME VIBE CODING & COMPLETE OMNIVERSE MASTER PROMPT",
        "",
        f"**Supreme Lineage Crown:** `V10 -> ... -> V7B AGI/ASI -> V8B Global Markets -> V9B Top-100 Universities` -> **`{V10B_VERSION_TAG}`**",
        f"**V10B Telemetry:** `12` Full-Stack Archetypes | `8` Engineering/Security Laws | `16` Surgical Prompt Modules | `AST Unsafe Audit Score={unsafe_audit['vibe_safety_score']} ({unsafe_audit['status']})` | `AST Clean Audit Score={clean_audit['vibe_safety_score']} ({clean_audit['status']})`",
        f"**Accounting & Security Firewall:** `Settled vs Pipeline Enforced={sample_bp['accounting']['settled_vs_pipeline_enforced']}` | `Reconciled Collected Revenue=INR {sample_bp['accounting']['reconciled_collected_revenue_inr']:,.2f}` | `Pipeline Quote=USD {sample_bp['accounting']['projected_pipeline_usd']:,.2f}` | `SecurityGovernor={sample_bp['security_governor']['status']}`",
        "",
        "---",
        "",
        portable,
        "",
        "---",
        "",
        "## PART X-A: SAMPLE LIVE COMPILED VIBE EXECUTION BLUEPRINT",
        "",
        sample_bp["execution_prompt"],
        "",
        "## PART X-B: RUNNABLE V10B IMPLEMENTATION MODULES & SKILL #33",
        "",
    ]
    for rel_src in (
        "src/omniverse/vibe_coding/catalog.py",
        "src/omniverse/vibe_coding/engine.py",
        "src/omniverse/vibe_coding/prompt_compiler.py",
        "src/omniverse/api/routes/vibe_coding.py",
        ".agents/skills/vibe-coding-forge/SKILL.md",
        ".agents/skills/vibe-coding-forge/scripts/run_skill.py",
        "tests/test_vibe_coding_v10b.py",
        "docs/adr/0016-vibe-coding-master-os-v10b.md",
    ):
        fp = root / rel_src
        if fp.is_file():
            lang = "markdown" if fp.suffix == ".md" else "python"
            lines.extend([f"### `{rel_src}`", "", f"```{lang}", fp.read_text(encoding="utf-8", errors="replace").strip(), "```", ""])

    lines.extend(
        [
            "---",
            "",
            "## PART X-C: COMPLETE V9B TOP-100 UNIVERSITIES -> V10 MASTER OMNIVERSE LINEAGE",
            "",
            v9b_md,
        ]
    )
    return "\n".join(lines)


def _build_xml(repo_root: Path | None = None) -> str:
    root = (repo_root or REPO_ROOT).resolve()
    eng = VibeCodingEngine(repo_root=root)
    archetypes = list_vibe_archetypes()
    laws = list_vibe_laws()
    blueprints = list_vibe_prompt_blueprints()
    portable = compile_standalone_portable_vibe_prompt(repo_root=root)["content"]
    v9b_xml = compile_v9b_university_business_prompt(fmt="xml", repo_root=root)["content"]
    sample_bp = eng.compile_vibe_blueprint("Build an audited B2B SaaS API with HITL payout gate", hitl_approved=False)

    parts: list[str] = [
        f'<omniverse_v10b_vibe_coding_prompt version="{V10B_XML_VERSION}">',
        (
            "  <governance_invariants>"
            f"settled_vs_pipeline_enforced={sample_bp['accounting']['settled_vs_pipeline_enforced']} "
            f"reconciled_collected_revenue_inr={sample_bp['accounting']['reconciled_collected_revenue_inr']} "
            f"security_governor={_xe(sample_bp['security_governor']['status'])}"
            "</governance_invariants>"
        ),
        "  <vibe_laws>",
    ]
    for law in laws:
        parts.append(f'    <law id="{_xe(law.law_id)}" title="{_xe(law.title)}">{_xe(law.rule_statement)} :: {_xe(law.verification_mechanism)}</law>')
    parts.append("  </vibe_laws>")
    parts.append("  <vibe_archetypes>")
    for arch in archetypes:
        parts.append(
            f'    <archetype id="{_xe(arch.archetype_id)}" stack="{_xe(arch.stack_key)}" langs="{_xe(arch.primary_languages)}" '
            f'pipeline_usd="{arch.default_pipeline_value_usd}">{_xe(arch.name)} :: {_xe(arch.core_capabilities)} :: {_xe(arch.security_guardrail)}</archetype>'
        )
    parts.append("  </vibe_archetypes>")
    parts.append("  <vibe_surgical_blueprints>")
    for bp in blueprints:
        parts.append(
            f'    <blueprint id="{_xe(bp.blueprint_id)}" category="{_xe(bp.category)}" title="{_xe(bp.title)}">'
            f'{_xe(bp.objective)} :: {_xe(bp.prompt_template)}</blueprint>'
        )
    parts.append("  </vibe_surgical_blueprints>")
    parts.append(f"  <standalone_portable_prompt>{_xe(portable)}</standalone_portable_prompt>")
    parts.append("  <v10b_modules>")
    for rel_src in (
        "src/omniverse/vibe_coding/catalog.py",
        "src/omniverse/vibe_coding/engine.py",
        "src/omniverse/vibe_coding/prompt_compiler.py",
        "src/omniverse/api/routes/vibe_coding.py",
        ".agents/skills/vibe-coding-forge/SKILL.md",
        ".agents/skills/vibe-coding-forge/scripts/run_skill.py",
    ):
        fp = root / rel_src
        if fp.is_file():
            parts.append(f'    <module path="{_xe(rel_src)}">{_xe(fp.read_text(encoding="utf-8", errors="replace"))}</module>')
    parts.append("  </v10b_modules>")
    parts.append(f"  <embedded_v9b_complete>{_xe(v9b_xml)}</embedded_v9b_complete>")
    parts.append("</omniverse_v10b_vibe_coding_prompt>")

    xml_text = "\n".join(parts)
    ET.fromstring(xml_text)
    return xml_text


def compile_v10b_vibe_coding_prompt(fmt: str = "markdown", repo_root: Path | None = None) -> dict[str, Any]:
    """Compile V10B Supreme Vibe Coding Master Prompt in Markdown or validated XML."""
    norm = fmt.strip().lower()
    if norm not in {"markdown", "md", "xml"}:
        raise ValueError(f"Unsupported format: {fmt}")
    content = _build_xml(repo_root=repo_root) if norm == "xml" else _build_markdown(repo_root=repo_root)
    raw = content.encode("utf-8")
    return {
        "version": V10B_VERSION_TAG,
        "format": "xml" if norm == "xml" else "markdown",
        "byte_count": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": content,
    }


def export_v10b_vibe_coding_prompt_pack(repo_root: Path | None = None) -> dict[str, Any]:
    """Export all 4 V10B prompt artifacts (MD mega, XML mega, root supreme MD & portable system prompt)."""
    root = (repo_root or REPO_ROOT).resolve()
    prompts_dir = root / "prompts"
    prompts_dir.mkdir(parents=True, exist_ok=True)

    md = compile_v10b_vibe_coding_prompt(fmt="markdown", repo_root=root)
    xml_out = compile_v10b_vibe_coding_prompt(fmt="xml", repo_root=root)
    portable = compile_standalone_portable_vibe_prompt(repo_root=root)

    md_path = prompts_dir / "OMNIVERSE_V10B_VIBE_CODING_PROMPT.md"
    xml_path = prompts_dir / "OMNIVERSE_V10B_VIBE_CODING_PROMPT.xml"
    root_md = root / "THE_SUPREME_V10B_VIBE_CODING_MASTER_PROMPT.md"
    portable_path = prompts_dir / "THE_CLEAN_PORTABLE_VIBE_CODING_SYSTEM_PROMPT.md"

    md_path.write_text(md["content"], encoding="utf-8")
    xml_path.write_text(xml_out["content"], encoding="utf-8")
    root_md.write_text(md["content"], encoding="utf-8")
    portable_path.write_text(portable["content"], encoding="utf-8")

    return {
        "version": V10B_VERSION_TAG,
        "markdown_bytes": md["byte_count"],
        "xml_bytes": xml_out["byte_count"],
        "portable_bytes": portable["byte_count"],
        "markdown_sha256": md["sha256"],
        "xml_sha256": xml_out["sha256"],
        "portable_sha256": portable["sha256"],
        "files": [str(md_path), str(xml_path), str(root_md), str(portable_path)],
    }
