"""V9,000,000,000.0 Harvard, MIT, Stanford & Top-100 Universities to Business Projects Prompt Compiler."""

from __future__ import annotations

import hashlib
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape

from omniverse.global_market_influence.prompt_compiler import (
    compile_v8b_market_influence_prompt,
)
from omniverse.university_business.catalog import list_university_business_projects
from omniverse.university_business.runnable_kernels import UniversityBusinessEngine

REPO_ROOT = Path(__file__).resolve().parents[3]
V9B_VERSION_TAG = "V9,000,000,000.0-UNIVERSITY-100-BUSINESS-OMNIVERSE"
V9B_XML_VERSION = "9000000000.0-UNIVERSITY-100-BUSINESS-OMNIVERSE"
_XML_CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def _xe(val: object) -> str:
    return xml_escape(_XML_CTRL_RE.sub("", str(val)))


def _build_markdown(repo_root: Path | None = None) -> str:
    root = (repo_root or REPO_ROOT).resolve()
    eng = UniversityBusinessEngine(repo_root=root)
    projects = list_university_business_projects()
    flagships = eng.run_flagship_university_kernels(hitl_approved=False)
    v8b_md = compile_v8b_market_influence_prompt(fmt="markdown", repo_root=root)["content"]

    lines: list[str] = [
        f"# PROJECT OMEGA {V9B_VERSION_TAG}: HARVARD, MIT, STANFORD & TOP-100 UNIVERSITIES COMMERCIAL BUSINESS PROMPT",
        "",
        f"**Sovereign Lineage Crown:** `V10 -> ... -> V7B AGI/ASI -> V8B Global Influence & Markets` -> **`{V9B_VERSION_TAG}`**",
        f"**University-to-Business Fleet Telemetry:** `{len(projects)} / 100` Global University Business Products (`MIT`, `Stanford`, `Harvard`, `Oxford`, `Cambridge`, `Caltech`, `ETH Zurich`, `Princeton`, `Berkeley`, `CMU`, `Wharton`, `Chicago`, `IISc`, `IITs`..`#100`) | `Flagship Kernels Verified={flagships['flagship_kernels_verified']}`",
        f"**Accounting & Security Firewall:** `Projected Annual Pipeline=USD {flagships['accounting']['projected_pipeline_annual_usd']:,.2f}` (`Pipeline Quote Only`) | `Reconciled Collected Revenue=INR {flagships['accounting']['reconciled_collected_revenue_inr']:,.2f}` | `SecurityGovernor={flagships['security_governor']['status']}`",
        "",
        "---",
        "",
        "## PART IX-A: EXECUTABLE FLAGSHIP UNIVERSITY KERNELS & BUSINESS PRODUCTS (`UBP-001`..`UBP-100`)",
        "",
        f"- **MIT (`UNI-001`):** `rsa_signature_roundtrip_verified={flagships['mit_rsa_and_grid']['rsa_signature_roundtrip_verified']}` | `grid_dispatch_cost_usd={flagships['mit_rsa_and_grid']['grid_dispatch_cost_usd']}`",
        f"- **Stanford University (`UNI-002`):** `exact_attention_match={flagships['stanford_flash_attention_and_router']['exact_attention_match']}` | `max_abs_diff={flagships['stanford_flash_attention_and_router']['max_abs_diff']:.2e}`",
        f"- **Harvard University (`UNI-003`):** `weights={flagships['harvard_black_litterman_and_governance']['weights']}` | `weights_sum_to_one={flagships['harvard_black_litterman_and_governance']['weights_sum_to_one']}`",
        f"- **Oxford (`UNI-004`), ETH (`UNI-007`), Wharton (`UNI-012`), IISc/IITs (`UNI-016`..`018`):** `invariant_proven={flagships['oxford_formal_verifier']['invariant_proven']}` | `byzantine_safe={flagships['eth_bft_quorum']['byzantine_safe']}` | `bsm_call_price={flagships['wharton_black_scholes_roic']['bsm_call_price']}` | `settlement_exact={flagships['iisc_iit_dpi_settlement']['settlement_conservation_exact']}`",
        "",
        "| ID | Rank | University | Country | Commercial B2B Product | Target Buyers | Signature Research | Monthly Quote | Margin % |",
        "|---|---:|---|---|---|---|---|---:|---:|",
    ]
    for p in projects:
        lines.append(
            f"| `{p.project_id}` | {p.rank} | **{p.university_name}** | {p.country} | {p.commercial_product_name} | "
            f"{p.target_b2b_buyers} | {p.signature_paper_title} | USD {p.monthly_b2b_price_usd:,.0f} | {p.gross_margin_pct:.1f}% |"
        )

    lines.extend(["", "## PART IX-A2: TOP-100 UNIVERSITY-TO-B2B EXECUTION STACKS & UNIT ECONOMICS", ""])
    for p in projects:
        lines.append(
            f"- **`{p.project_id}` ({p.institution_id} {p.university_name}) — {p.commercial_product_name}**: "
            f"`slug={p.slug}.py` | `Discipline={p.flagship_discipline}` | `Stack={p.primary_stack}` | "
            f"`EstDeliveryCost=INR {p.estimated_delivery_cost_inr:,.0f}` | "
            f"`AnnualPipelineQuote=USD {p.monthly_b2b_price_usd * 12.0:,.0f}` | "
            f"`LinkedCosmosIDs={list(p.linked_cosmos_ids)}` | `Guard=SecurityGovernor HITL + Settled Cash Separation`"
        )

    lines.extend(["", "## PART IX-B: RUNNABLE IMPLEMENTATION MODULES & SKILL #32", ""])
    for rel_src in (
        "src/omniverse/university_business/catalog.py",
        "src/omniverse/university_business/runnable_kernels.py",
        "src/omniverse/university_business/prompt_compiler.py",
        "src/omniverse/api/routes/university_business.py",
        ".agents/skills/university-business-forge/SKILL.md",
        ".agents/skills/university-business-forge/scripts/run_skill.py",
        "tests/test_university_business_v9b.py",
        "docs/adr/0015-university-100-business-projects-v9b.md",
    ):
        fp = root / rel_src
        if fp.is_file():
            lang = "markdown" if fp.suffix == ".md" else "python"
            lines.extend([f"### `{rel_src}`", "", f"```{lang}", fp.read_text(encoding="utf-8", errors="replace").strip(), "```", ""])

    lines.extend(
        [
            "",
            "---",
            "",
            "## PART IX-C: COMPLETE V8B GLOBAL INFLUENCE, V7B AGI/ASI & V10..V6B MASTER LINEAGE",
            "",
            v8b_md,
        ]
    )
    return "\n".join(lines)


def _build_xml(repo_root: Path | None = None) -> str:
    root = (repo_root or REPO_ROOT).resolve()
    projects = list_university_business_projects()
    flagships = UniversityBusinessEngine(repo_root=root).run_flagship_university_kernels(hitl_approved=False)
    v8b_xml = compile_v8b_market_influence_prompt(fmt="xml", repo_root=root)["content"]

    parts: list[str] = [
        f'<omniverse_v9b_university_business_prompt version="{V9B_XML_VERSION}">',
        (
            "  <flagship_verifications>"
            f"mit_verified={flagships['mit_rsa_and_grid']['rsa_signature_roundtrip_verified']} "
            f"stanford_verified={flagships['stanford_flash_attention_and_router']['exact_attention_match']} "
            f"harvard_verified={flagships['harvard_black_litterman_and_governance']['weights_sum_to_one']} "
            "settled_vs_pipeline_enforced=True security_governor=GATED_PENDING_APPROVAL"
            "</flagship_verifications>"
        ),
        "  <university_business_projects_100>",
    ]
    for p in projects:
        parts.append(
            f'    <project id="{_xe(p.project_id)}" rank="{p.rank}" university="{_xe(p.university_name)}" '
            f'country="{_xe(p.country)}" slug="{_xe(p.slug)}" quote_usd_mo="{p.monthly_b2b_price_usd}" '
            f'annual_pipeline_quote_usd="{p.monthly_b2b_price_usd * 12.0}" est_cost_inr="{p.estimated_delivery_cost_inr}" '
            f'margin_pct="{p.gross_margin_pct}">'
            f'{_xe(p.commercial_product_name)} :: {_xe(p.flagship_discipline)} :: '
            f'{_xe(p.target_b2b_buyers)} :: {_xe(p.primary_stack)} :: {_xe(p.signature_paper_title)}</project>'
        )
    parts.append("  </university_business_projects_100>")
    parts.append("  <v9b_modules>")
    for rel_src in (
        "src/omniverse/university_business/catalog.py",
        "src/omniverse/university_business/runnable_kernels.py",
        "src/omniverse/api/routes/university_business.py",
        ".agents/skills/university-business-forge/SKILL.md",
        ".agents/skills/university-business-forge/scripts/run_skill.py",
    ):
        fp = root / rel_src
        if fp.is_file():
            parts.append(f'    <module path="{_xe(rel_src)}">{_xe(fp.read_text(encoding="utf-8", errors="replace"))}</module>')
    parts.append("  </v9b_modules>")
    parts.append(f"  <embedded_v8b_complete>{_xe(v8b_xml)}</embedded_v8b_complete>")
    parts.append("</omniverse_v9b_university_business_prompt>")

    xml_text = "\n".join(parts)
    ET.fromstring(xml_text)
    return xml_text


def compile_v9b_university_business_prompt(fmt: str = "markdown", repo_root: Path | None = None) -> dict[str, Any]:
    norm = fmt.strip().lower()
    if norm not in {"markdown", "md", "xml"}:
        raise ValueError(f"Unsupported format: {fmt}")
    content = _build_xml(repo_root=repo_root) if norm == "xml" else _build_markdown(repo_root=repo_root)
    raw = content.encode("utf-8")
    return {
        "version": V9B_VERSION_TAG,
        "format": "xml" if norm == "xml" else "markdown",
        "byte_count": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": content,
    }


def export_v9b_university_business_prompt_pack(repo_root: Path | None = None) -> dict[str, Any]:
    root = (repo_root or REPO_ROOT).resolve()
    prompts_dir = root / "prompts"
    prompts_dir.mkdir(parents=True, exist_ok=True)
    md = compile_v9b_university_business_prompt(fmt="markdown", repo_root=root)
    xml_out = compile_v9b_university_business_prompt(fmt="xml", repo_root=root)

    md_path = prompts_dir / "OMNIVERSE_V9B_UNIVERSITY_BUSINESS_PROMPT.md"
    xml_path = prompts_dir / "OMNIVERSE_V9B_UNIVERSITY_BUSINESS_PROMPT.xml"
    crown_path = root / "THE_SUPREME_V9B_TOP100_UNIVERSITIES_BUSINESS_PROMPT.md"

    md_path.write_text(md["content"], encoding="utf-8")
    xml_path.write_text(xml_out["content"], encoding="utf-8")
    crown_path.write_text(md["content"], encoding="utf-8")

    return {
        "version": V9B_VERSION_TAG,
        "markdown_bytes": md["byte_count"],
        "xml_bytes": xml_out["byte_count"],
        "markdown_sha256": md["sha256"],
        "xml_sha256": xml_out["sha256"],
        "files": [str(md_path), str(xml_path), str(crown_path)],
    }
