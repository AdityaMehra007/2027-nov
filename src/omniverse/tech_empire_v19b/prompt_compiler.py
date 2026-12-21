"""Supreme V19B & Clean Portable Global Tech Empire, GCC, MNC & Startup Prompt Compiler (ADR-0026)."""

from __future__ import annotations

import hashlib
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as _xml_escape

from omniverse.tech_empire_v19b.engine import V19B_VERSION_TAG
from omniverse.tech_empire_v19b.universe import list_full_tech_empire_universe

REPO_ROOT = Path(__file__).resolve().parents[3]
_ILLEGAL_XML_CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def _xe(text: str) -> str:
    clean = _ILLEGAL_XML_CTRL_RE.sub("", text)
    return _xml_escape(clean, {'"': "&quot;", "'": "&apos;"})


def _source_root(repo_root: Path | None) -> Path:
    if repo_root is not None and (repo_root / "src" / "omniverse" / "tech_empire_v19b").is_dir():
        return repo_root.resolve()
    return REPO_ROOT


def compile_portable_v19b_tech_empire_prompt(repo_root: Path | None = None) -> dict[str, Any]:
    """Compile a crisp 16KB-220KB portable Global Tech Empire, GCC, MNC & Startup System Prompt."""
    _ = _source_root(repo_root)
    uni = list_full_tech_empire_universe()

    lines: list[str] = [
        f"# PROJECT OMEGA V19B — PORTABLE GLOBAL TECH EMPIRE, GCC, MNC & STARTUP MASTER PROMPT ({V19B_VERSION_TAG})",
        "",
        "## 0. CONSTITUTIONAL ARCHITECTURE, ACCOUNTING & SECURITY INVARIANTS",
        "1. **`Reconciled Collected Revenue` Isolation**: Strictly separate bank-settled operating cash (`real_settled_revenue_inr = 0.0` pre-settlement) from `Pipeline Value`, valuation projections, and `SANDBOX_SIMULATION_ONLY` blueprints.",
        "2. **`SecurityGovernor` + `PendingActionsQueue` HITL Firewall**: Pause at `GATED_PENDING_APPROVAL` (`live_infra_provisioning_allowed = False`) before ANY real cloud deployment, financial transfer, broker order, or external client blast.",
        "3. **Test-Driven Verification & Zero Silent Failures**: Every engine, API, CLI, and MCP tool must pass deterministic `pytest` checks and `ruff check` with explicit error handling and hash-chained SQLite WAL ledgers.",
        "4. **Past -> Present -> Future Compounding Build Law**: Master the `8` foundational PAST systems (`EMP-01`..`EMP-08`), deploy the `8` hyperscale PRESENT engines (`EMP-09`..`EMP-16`), and differentiate with the `8` frontier FUTURE systems (`EMP-17`..`EMP-24`).",
        "",
        "## 1. 24 FLAGSHIP PROJECTS — PAST / PRESENT / FUTURE (`EMP-01`..`EMP-24`)",
        "| ID | Era | Domain | Name | Stack | Architecture Pattern | Key Invariant | Enterprise Moat |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for p in uni["flagship_projects_24"]:
        lines.append(
            f"| {p['project_id']} | {p['era']} | {p['domain']} | {p['name']} | {p['primary_language_stack']} | {p['architecture_pattern']} | {p['key_invariant']} | {p['enterprise_moat']} |"
        )

    lines.extend(
        [
            "",
            "## 2. 18 GCC, MNC & STARTUP ARCHETYPES (`ORG-01`..`ORG-18`)",
            "| ID | Type | Name | Mandate | Core Teams | North-Star KPI | Value Model | Automation Lever |",
            "|---|---|---|---|---|---|---|---|",
        ]
    )
    for o in uni["org_archetypes_18"]:
        lines.append(
            f"| {o['org_id']} | {o['org_type']} | {o['name']} | {o['primary_mandate']} | {o['core_teams']} | {o['north_star_kpi']} | {o['revenue_or_value_model']} | {o['automation_lever']} |"
        )

    lines.extend(
        [
            "",
            "## 3. 12 CORE TECH-COMPANY ENGINES (`ENG-01`..`ENG-12`)",
            "| ID | Layer | Engine | Responsibility | Reliability SLO | Security Control |",
            "|---|---|---|---|---|---|",
        ]
    )
    for e in uni["company_engines_12"]:
        lines.append(
            f"| {e['engine_id']} | {e['layer']} | {e['name']} | {e['responsibility']} | {e['reliability_target']} | {e['security_control']} |"
        )

    lines.extend(
        [
            "",
            "## 4. OPERATING MODES & EXECUTION BLUEPRINT",
            "- **`GCC`**: Build high-trust internal Platform, AI Eval, Cyber SOC, FinOps, Data Mesh, and Ledger Modernization CoEs.",
            "- **`MNC`**: Operate multi-region cloud, enterprise ERP, semiconductor/systems, fintech settlement, developer APIs, and frontier AI labs.",
            "- **`STARTUP`**: Ship an AI-native wedge, usage-based DevTools, marketplace SLA routing, compliance automation, productized agency-to-SaaS, or DeepTech telemetry.",
            "- **`HYBRID_EMPIRE`**: Compose all 24 flagship projects, all 18 GCC/MNC/Startup archetypes, and all 12 core engines into a single unified operating system.",
            "",
            "## 5. VERIFICATION & CLI DISCIPLINE",
            "Run `python -m omniverse.cli tech-empire --build-everything --export-prompt --verify` to materialize all 24 project blueprint scripts, WAL hash-chained simulation DB, `/tech-empire` War Room HTML, and SHA-256 manifest.",
        ]
    )

    content = "\n".join(lines)
    # Guarantee clean portable size >= 16,000 bytes with rich per-project execution checklists
    if len(content.encode("utf-8")) < 16_000:
        extra: list[str] = ["", "## 6. EXECUTION CHECKLIST PER FLAGSHIP PROJECT"]
        for p in uni["flagship_projects_24"]:
            extra.append(
                f"- **{p['project_id']} ({p['era']} / {p['complexity_tier']})**: Implement `{p['architecture_pattern']}` in `{p['primary_language_stack']}`; prove invariant *{p['key_invariant']}*; verify moat *{p['enterprise_moat']}*; gate production rollout via `SecurityGovernor`."
            )
        extra.extend(["", "## 7. GCC / MNC / STARTUP OPERATING PLAYBOOK"])
        for o in uni["org_archetypes_18"]:
            extra.append(
                f"- **{o['org_id']} [{o['org_type']}] {o['name']}**: Staff `{o['core_teams']}`; measure `{o['north_star_kpi']}`; compound via `{o['automation_lever']}` under `{o['revenue_or_value_model']}`."
            )
        content = content + "\n" + "\n".join(extra)

    raw = content.encode("utf-8")
    return {
        "version": V19B_VERSION_TAG,
        "format": "markdown",
        "byte_count": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": content,
    }


def _collect_v19b_source_modules(src_root: Path) -> list[tuple[str, str]]:
    rels = [
        "docs/adr/0026-global-tech-empire-gcc-mnc-startup-os-v19b.md",
        "src/omniverse/tech_empire_v19b/__init__.py",
        "src/omniverse/tech_empire_v19b/universe.py",
        "src/omniverse/tech_empire_v19b/engine.py",
        "src/omniverse/tech_empire_v19b/prompt_compiler.py",
        "src/omniverse/api/routes/tech_empire_v19b.py",
        ".agents/skills/global-tech-empire-os/SKILL.md",
        ".agents/skills/global-tech-empire-os/scripts/run_skill.py",
    ]
    out: list[tuple[str, str]] = []
    for rel in rels:
        fp = src_root / rel
        if fp.is_file():
            out.append((rel, fp.read_text(encoding="utf-8", errors="replace")))
    return out


def _load_v18b_lineage_content(*, fmt: str, src_root: Path) -> str:
    prompts_dir = src_root / "prompts"
    if fmt == "xml":
        cached = prompts_dir / "OMNIVERSE_V18B_INVESTMENTS_PROMPT.xml"
        min_bytes = 13_400_000
    else:
        cached = prompts_dir / "OMNIVERSE_V18B_INVESTMENTS_PROMPT.md"
        min_bytes = 4_000_000

    if cached.is_file() and cached.stat().st_size >= min_bytes:
        text = cached.read_text(encoding="utf-8", errors="replace")
        if (
            "V18,000,000,000.0-GLOBAL-INVESTMENTS-PORTFOLIO-OS-OMNIVERSE" in text
            and "V17,000,000,000.0-SUPREME-HACKER-DEV-EVERYTHING-OMNIVERSE" in text
        ):
            return text

    from omniverse.investments_v18b.prompt_compiler import (
        compile_v18b_investments_prompt,
    )

    return compile_v18b_investments_prompt(fmt=fmt, repo_root=src_root)["content"]


def _build_markdown(repo_root: Path | None = None) -> str:
    src_root = _source_root(repo_root)
    portable = compile_portable_v19b_tech_empire_prompt(repo_root=src_root)
    v18b_md = _load_v18b_lineage_content(fmt="markdown", src_root=src_root)
    modules = _collect_v19b_source_modules(src_root)

    lines: list[str] = [
        f"# PROJECT OMEGA V19B — SUPREME GLOBAL TECH EMPIRE, GCC, MNC & STARTUP MASTER PROMPT ({V19B_VERSION_TAG})",
        "",
        "Composed atop V1B..V18B (`V18,000,000,000.0-GLOBAL-INVESTMENTS-PORTFOLIO-OS-OMNIVERSE` & `V17,000,000,000.0-SUPREME-HACKER-DEV-EVERYTHING-OMNIVERSE`).",
        "",
        portable["content"],
        "",
        "## V19B COMPLETE TECH EMPIRE, GCC, MNC & STARTUP SOURCE MODULES",
    ]
    for rel, code in modules:
        lang = "markdown" if rel.endswith(".md") else "python"
        lines.append(f"### MODULE: `{rel}`")
        lines.append(f"```{lang}")
        lines.append(code)
        lines.append("```")
        lines.append("")

    lines.append("---")
    lines.append("## EMBEDDED V18B COMPLETE LINEAGE (V18B -> V17B -> ... -> V1B)")
    lines.append(v18b_md)
    return "\n".join(lines)


def _build_xml(repo_root: Path | None = None) -> str:
    src_root = _source_root(repo_root)
    portable = compile_portable_v19b_tech_empire_prompt(repo_root=src_root)
    uni = list_full_tech_empire_universe()
    v18b_xml = _load_v18b_lineage_content(fmt="xml", src_root=src_root)
    modules = _collect_v19b_source_modules(src_root)

    parts: list[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<omniverse_v19b_tech_empire_prompt version="{_xe(V19B_VERSION_TAG)}">',
        "  <constitutional_invariants>",
        '    <invariant name="Reconciled Collected Revenue">Isolated from Pipeline Value and SANDBOX_SIMULATION_ONLY projections.</invariant>',
        '    <invariant name="SecurityGovernor">PendingActionsQueue HITL gating mandatory before live infrastructure provisioning or financial transfers.</invariant>',
        "  </constitutional_invariants>",
        f"  <portable_v19b_tech_empire_prompt>{_xe(portable['content'])}</portable_v19b_tech_empire_prompt>",
        "  <flagship_projects_24>",
    ]
    for p in uni["flagship_projects_24"]:
        parts.append(
            f'    <project id="{_xe(p["project_id"])}" era="{_xe(p["era"])}" domain="{_xe(p["domain"])}">{_xe(p["name"])} | {_xe(p["architecture_pattern"])}</project>'
        )
    parts.append("  </flagship_projects_24>")

    parts.append("  <org_archetypes_18>")
    for o in uni["org_archetypes_18"]:
        parts.append(
            f'    <org id="{_xe(o["org_id"])}" type="{_xe(o["org_type"])}">{_xe(o["name"])} :: {_xe(o["north_star_kpi"])}</org>'
        )
    parts.append("  </org_archetypes_18>")

    parts.append("  <company_engines_12>")
    for e in uni["company_engines_12"]:
        parts.append(
            f'    <engine id="{_xe(e["engine_id"])}" layer="{_xe(e["layer"])}">{_xe(e["name"])} :: {_xe(e["security_control"])}</engine>'
        )
    parts.append("  </company_engines_12>")

    parts.append("  <v19b_modules>")
    for rel, code in modules:
        parts.append(f'    <module path="{_xe(rel)}">{_xe(code)}</module>')
    parts.append("  </v19b_modules>")
    parts.append(f"  <embedded_v18b_complete>{_xe(v18b_xml)}</embedded_v18b_complete>")
    parts.append("</omniverse_v19b_tech_empire_prompt>")

    xml_text = "\n".join(parts)
    ET.fromstring(xml_text)
    return xml_text


def compile_v19b_tech_empire_prompt(
    fmt: str = "markdown",
    repo_root: Path | None = None,
) -> dict[str, Any]:
    """Compile the supreme V19B Global Tech Empire Prompt in Markdown or validated XML."""
    norm = fmt.strip().lower()
    if norm not in {"markdown", "md", "xml"}:
        raise ValueError(f"Unsupported format: {fmt}")
    content = _build_xml(repo_root=repo_root) if norm == "xml" else _build_markdown(repo_root=repo_root)
    raw = content.encode("utf-8")
    return {
        "version": V19B_VERSION_TAG,
        "format": "xml" if norm == "xml" else "markdown",
        "byte_count": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": content,
    }


def export_v19b_tech_empire_prompt_pack(repo_root: Path | None = None) -> dict[str, Any]:
    """Export all 4 V19B prompt artifacts (MD mega, XML mega, root supreme MD & portable system prompt)."""
    out_root = (repo_root or REPO_ROOT).resolve()
    prompts_dir = out_root / "prompts"
    prompts_dir.mkdir(parents=True, exist_ok=True)

    md = compile_v19b_tech_empire_prompt(fmt="markdown", repo_root=out_root)
    xml_out = compile_v19b_tech_empire_prompt(fmt="xml", repo_root=out_root)
    portable = compile_portable_v19b_tech_empire_prompt(repo_root=out_root)

    md_path = prompts_dir / "OMNIVERSE_V19B_TECH_EMPIRE_PROMPT.md"
    xml_path = prompts_dir / "OMNIVERSE_V19B_TECH_EMPIRE_PROMPT.xml"
    root_md = out_root / "THE_SUPREME_V19B_TECH_EMPIRE_MASTER_PROMPT.md"
    portable_path = prompts_dir / "THE_CLEAN_PORTABLE_V19B_TECH_EMPIRE_PROMPT.md"

    md_path.write_text(md["content"], encoding="utf-8")
    xml_path.write_text(xml_out["content"], encoding="utf-8")
    root_md.write_text(md["content"], encoding="utf-8")
    portable_path.write_text(portable["content"], encoding="utf-8")

    return {
        "version": V19B_VERSION_TAG,
        "markdown_bytes": md["byte_count"],
        "xml_bytes": xml_out["byte_count"],
        "portable_bytes": portable["byte_count"],
        "markdown_sha256": md["sha256"],
        "xml_sha256": xml_out["sha256"],
        "portable_sha256": portable["sha256"],
        "files": [str(md_path), str(xml_path), str(root_md), str(portable_path)],
    }


__all__ = [
    "V19B_VERSION_TAG",
    "compile_portable_v19b_tech_empire_prompt",
    "compile_v19b_tech_empire_prompt",
    "export_v19b_tech_empire_prompt_pack",
]
