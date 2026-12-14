"""V12,000,000,000.0 Trillion Conglomerate, Global Paperwork, Research Papers & Market Pricing Prompt Compiler."""

from __future__ import annotations

import hashlib
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape

from omniverse.it_world_guardian.prompt_compiler import (
    compile_v11b_world_guardian_prompt,
)
from omniverse.trillion_conglomerate.catalog import (
    list_global_markets_pricing,
    list_global_paperwork_corpus,
    list_research_papers_corpus,
)
from omniverse.trillion_conglomerate.engine import TrillionConglomerateEngine

REPO_ROOT = Path(__file__).resolve().parents[3]
V12B_VERSION_TAG = "V12,000,000,000.0-TRILLION-CONGLOMERATE-CORPUS-OMNIVERSE"
V12B_XML_VERSION = "12000000000.0-TRILLION-CONGLOMERATE-CORPUS-OMNIVERSE"
_XML_CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def _xe(val: object) -> str:
    return xml_escape(_XML_CTRL_RE.sub("", str(val)))


def compile_standalone_portable_conglomerate_prompt(repo_root: Path | None = None) -> dict[str, Any]:
    """Compile a crisp copy-pasteable Architect System Prompt across Paperwork, Papers, Markets & Compounding."""
    _ = repo_root
    paperwork = list_global_paperwork_corpus()
    papers = list_research_papers_corpus()
    markets = list_global_markets_pricing()

    lines: list[str] = [
        f"# THE SUPREME PORTABLE TRILLION-BUSINESS ARCHITECT PROMPT ({V12B_VERSION_TAG})",
        "",
        "You are an **Institutional Conglomerate Architect, Principal Economist, Corporate Counsel Technologist, and Frontier Research Systems Builder**.",
        "Operate under strict mathematical, legal, and accounting reality (`THEORETICAL_TARGET_MODEL_ONLY`): turn foundational research papers, compliant global paperwork, and positive cost-vs-selling unit economics into high-margin enterprise products, while **always** separating **Reconciled Collected Revenue** (settled cash) from **Pipeline Value** and gating capital/outbound moves behind **SecurityGovernor**.",
        "",
        "## I. FIVE NON-NEGOTIABLE CAPITAL & ENGINEERING INVARIANTS",
        "1. **Cost Price -> Selling Price Unit Economics:** Every product must prove `selling_price > cost_price`, `contribution_margin_pct > 40%`, and `LTV:CAC >= 3.0x` before scaling.",
        "2. **Cash vs Theoretical Valuation Firewall:** Keep **Reconciled Collected Revenue** (bank-settled cash) isolated from **Pipeline Value** and long-horizon target models (`THEORETICAL_TARGET_MODEL_ONLY`).",
        "3. **Global Paperwork Compliance (`PAST -> PRESENT -> FUTURE`):** Enforce double-entry ledgers, 0%-GST Export LUT + FEMA e-FIRC reconciliation, Delaware/MCA governance, SOC 2/ISO 27001, DPDP/GDPR, transfer pricing, and EU AI Act/PQC readiness.",
        "4. **Research-to-Code Grounding:** Translate algorithms (RSA, PBFT, Black-Litterman, FlashAttention, BSM, AST formal verifiers) into tested kernels with numerical tolerance proofs.",
        "5. **SecurityGovernor HITL Gate:** Stage live financial transfers, broker executions, and outbound enterprise launches via `PendingActionsQueue` (`GATED_PENDING_APPROVAL`).",
        "",
        "## II. 18 GLOBAL PAPERWORK & REGULATORY INSTRUMENTS (`PW-01`..`PW-18`)",
        "",
        "| ID | Horizon | Jurisdiction | Instrument | Mandatory Controls | Risk Mitigated |",
        "|---|---|---|---|---|---|",
    ]
    for pw in paperwork:
        lines.append(
            f"| `{pw.doc_id}` | {pw.horizon} | {pw.jurisdiction} | **{pw.document_name}** | {pw.mandatory_clauses_and_controls} | {pw.failure_mode_mitigated} |"
        )

    lines.extend(
        [
            "",
            "## III. 16 FOUNDATIONAL & FRONTIER RESEARCH PAPERS (`RP-01`..`RP-16`)",
            "",
            "| ID | Era (Year) | Paper Title | Core Breakthrough | Executable Mapping |",
            "|---|---|---|---|---|",
        ]
    )
    for rp in papers:
        lines.append(
            f"| `{rp.paper_id}` | {rp.era} ({rp.year}) | **{rp.title}** | {rp.core_breakthrough} | {rp.commercial_system_mapping} |"
        )

    lines.extend(
        [
            "",
            "## IV. 20 GLOBAL MARKETS: COST PRICE VS SELLING PRICE MATRIX (`MK-01`..`MK-20`)",
            "",
            "| ID | Market | Buyer Persona | Cost Price | Selling Price | Margin % | LTV:CAC | Payback |",
            "|---|---|---|---:|---:|---:|---:|---:|",
        ]
    )
    for mk in markets:
        lines.append(
            f"| `{mk.market_id}` | **{mk.market_name}** | {mk.buyer_persona} | USD {mk.cost_price_usd:,.0f} | USD {mk.selling_price_usd:,.0f} | {mk.contribution_margin_pct:.1f}% | {mk.ltv_to_cac_ratio:.1f}x | {mk.payback_months:.1f}m |"
        )

    content = "\n".join(lines)
    raw = content.encode("utf-8")
    return {
        "version": f"{V12B_VERSION_TAG}-PORTABLE",
        "format": "markdown",
        "byte_count": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": content,
    }


def _build_markdown(repo_root: Path | None = None) -> str:
    root = (repo_root or REPO_ROOT).resolve()
    eng = TrillionConglomerateEngine(repo_root=root)
    portable = compile_standalone_portable_conglomerate_prompt(repo_root=root)["content"]
    live = eng.run_conglomerate_os(hitl_approved=False)
    v11b_md = compile_v11b_world_guardian_prompt(fmt="markdown", repo_root=root)["content"]

    lines: list[str] = [
        f"# PROJECT OMEGA {V12B_VERSION_TAG}: TRILLION CONGLOMERATE, GLOBAL PAPERWORK, RESEARCH PAPERS & MARKET PRICING MASTER PROMPT",
        "",
        f"**Supreme Lineage Crown:** `V10 -> ... -> V9B Top-100 Universities -> V10B Vibe Coding -> V11B World Guardian` -> **`{V12B_VERSION_TAG}`**",
        f"**Verified Live Telemetry:** `PaperworkDocs={live['paperwork_audit']['global_docs_count']} ({live['paperwork_audit']['repo_adrs_count']} ADRs)` | `ResearchPapers={live['research_verification']['papers_indexed_count']} (KernelsVerified={live['research_verification']['university_kernels_verified']}, DevUniverse={live['research_verification']['dev_universe_nodes']:,})` | `Markets={live['markets_overview']['markets_priced_count']} (AvgMargin={live['markets_overview']['avg_gross_margin_pct']}%)`",
        f"**Theoretical Target Sensitivity & Accounting Firewall:** `ModelClass={live['trillion_compounding_model']['model_classification']}` | `Target=USD 1,000,000,000,000` | `Years@42%CAGR={live['trillion_compounding_model']['years_at_reference_cagr']}` | `Reconciled Collected Revenue=INR {live['accounting']['reconciled_collected_revenue_inr']:,.2f}` | `PilotAnnualPipeline=USD {live['accounting']['projected_annual_pipeline_usd']:,.2f}` | `SecurityGovernor={live['security_governor']['status']}`",
        "",
        "---",
        "",
        portable,
        "",
        "---",
        "",
        "## PART XII-A: RUNNABLE V12B IMPLEMENTATION MODULES, FX PRICING, SQL GUARD & SKILL #35",
        "",
    ]
    for rel_src in (
        "src/omniverse/trillion_conglomerate/catalog.py",
        "src/omniverse/trillion_conglomerate/engine.py",
        "src/omniverse/trillion_conglomerate/prompt_compiler.py",
        "src/omniverse/api/routes/trillion_conglomerate.py",
        "src/omniverse/global_market_influence/market_value_engine.py",
        "src/omniverse/omega_atlas/verified_sql.py",
        ".agents/skills/trillion-business-corpus/SKILL.md",
        ".agents/skills/trillion-business-corpus/scripts/run_skill.py",
        "tests/test_trillion_conglomerate_v12b.py",
        "docs/adr/0018-trillion-business-paperwork-papers-markets-v12b.md",
    ):
        fp = root / rel_src
        if fp.is_file():
            lang = "markdown" if fp.suffix == ".md" else "python"
            lines.extend([f"### `{rel_src}`", "", f"```{lang}", fp.read_text(encoding="utf-8", errors="replace").strip(), "```", ""])

    lines.extend(
        [
            "---",
            "",
            "## PART XII-B: COMPLETE V11B WORLD GUARDIAN -> V10 MASTER OMNIVERSE LINEAGE",
            "",
            v11b_md,
        ]
    )
    return "\n".join(lines)


def _build_xml(repo_root: Path | None = None) -> str:
    root = (repo_root or REPO_ROOT).resolve()
    eng = TrillionConglomerateEngine(repo_root=root)
    paperwork = list_global_paperwork_corpus()
    papers = list_research_papers_corpus()
    markets = list_global_markets_pricing()
    live = eng.run_conglomerate_os(hitl_approved=False)
    portable = compile_standalone_portable_conglomerate_prompt(repo_root=root)["content"]
    v11b_xml = compile_v11b_world_guardian_prompt(fmt="xml", repo_root=root)["content"]

    parts: list[str] = [
        f'<omniverse_v12b_trillion_conglomerate_prompt version="{V12B_XML_VERSION}">',
        (
            "  <governance_and_accounting>"
            f"model_class={_xe(live['trillion_compounding_model']['model_classification'])} "
            f"reconciled_collected_revenue_inr={live['accounting']['reconciled_collected_revenue_inr']} "
            f"projected_annual_pipeline_usd={live['accounting']['projected_annual_pipeline_usd']} "
            f"security_governor={_xe(live['security_governor']['status'])}"
            "</governance_and_accounting>"
        ),
        "  <global_paperwork_18>",
    ]
    for pw in paperwork:
        parts.append(
            f'    <doc id="{_xe(pw.doc_id)}" horizon="{_xe(pw.horizon)}" jurisdiction="{_xe(pw.jurisdiction)}">'
            f'{_xe(pw.document_name)} :: {_xe(pw.mandatory_clauses_and_controls)} :: {_xe(pw.failure_mode_mitigated)}</doc>'
        )
    parts.append("  </global_paperwork_18>")
    parts.append("  <research_papers_16>")
    for rp in papers:
        parts.append(
            f'    <paper id="{_xe(rp.paper_id)}" era="{_xe(rp.era)}" year="{rp.year}">'
            f'{_xe(rp.title)} :: {_xe(rp.core_breakthrough)} :: {_xe(rp.commercial_system_mapping)}</paper>'
        )
    parts.append("  </research_papers_16>")
    parts.append("  <global_markets_pricing_20>")
    for mk in markets:
        parts.append(
            f'    <market id="{_xe(mk.market_id)}" cost_usd="{mk.cost_price_usd}" selling_usd="{mk.selling_price_usd}" '
            f'margin_pct="{mk.contribution_margin_pct}" ltv_cac="{mk.ltv_to_cac_ratio}">'
            f'{_xe(mk.market_name)} :: {_xe(mk.buyer_persona)}</market>'
        )
    parts.append("  </global_markets_pricing_20>")
    parts.append(f"  <standalone_portable_prompt>{_xe(portable)}</standalone_portable_prompt>")
    parts.append("  <v12b_modules>")
    for rel_src in (
        "src/omniverse/trillion_conglomerate/catalog.py",
        "src/omniverse/trillion_conglomerate/engine.py",
        "src/omniverse/trillion_conglomerate/prompt_compiler.py",
        "src/omniverse/api/routes/trillion_conglomerate.py",
        "src/omniverse/global_market_influence/market_value_engine.py",
        "src/omniverse/omega_atlas/verified_sql.py",
        ".agents/skills/trillion-business-corpus/SKILL.md",
        ".agents/skills/trillion-business-corpus/scripts/run_skill.py",
    ):
        fp = root / rel_src
        if fp.is_file():
            parts.append(f'    <module path="{_xe(rel_src)}">{_xe(fp.read_text(encoding="utf-8", errors="replace"))}</module>')
    parts.append("  </v12b_modules>")
    parts.append(f"  <embedded_v11b_complete>{_xe(v11b_xml)}</embedded_v11b_complete>")
    parts.append("</omniverse_v12b_trillion_conglomerate_prompt>")

    xml_text = "\n".join(parts)
    ET.fromstring(xml_text)
    return xml_text


def compile_v12b_trillion_prompt(fmt: str = "markdown", repo_root: Path | None = None) -> dict[str, Any]:
    """Compile V12B Trillion Conglomerate Prompt in Markdown or validated XML."""
    norm = fmt.strip().lower()
    if norm not in {"markdown", "md", "xml"}:
        raise ValueError(f"Unsupported format: {fmt}")
    content = _build_xml(repo_root=repo_root) if norm == "xml" else _build_markdown(repo_root=repo_root)
    raw = content.encode("utf-8")
    return {
        "version": V12B_VERSION_TAG,
        "format": "xml" if norm == "xml" else "markdown",
        "byte_count": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": content,
    }


def export_v12b_trillion_prompt_pack(repo_root: Path | None = None) -> dict[str, Any]:
    """Export all 4 V12B prompt artifacts (MD mega, XML mega, root supreme MD & portable system prompt)."""
    root = (repo_root or REPO_ROOT).resolve()
    prompts_dir = root / "prompts"
    prompts_dir.mkdir(parents=True, exist_ok=True)

    md = compile_v12b_trillion_prompt(fmt="markdown", repo_root=root)
    xml_out = compile_v12b_trillion_prompt(fmt="xml", repo_root=root)
    portable = compile_standalone_portable_conglomerate_prompt(repo_root=root)

    md_path = prompts_dir / "OMNIVERSE_V12B_TRILLION_CONGLOMERATE_PROMPT.md"
    xml_path = prompts_dir / "OMNIVERSE_V12B_TRILLION_CONGLOMERATE_PROMPT.xml"
    root_md = root / "THE_SUPREME_V12B_TRILLION_CONGLOMERATE_MASTER_PROMPT.md"
    portable_path = prompts_dir / "THE_CLEAN_PORTABLE_TRILLION_BUSINESS_ARCHITECT_PROMPT.md"

    md_path.write_text(md["content"], encoding="utf-8")
    xml_path.write_text(xml_out["content"], encoding="utf-8")
    root_md.write_text(md["content"], encoding="utf-8")
    portable_path.write_text(portable["content"], encoding="utf-8")

    return {
        "version": V12B_VERSION_TAG,
        "markdown_bytes": md["byte_count"],
        "xml_bytes": xml_out["byte_count"],
        "portable_bytes": portable["byte_count"],
        "markdown_sha256": md["sha256"],
        "xml_sha256": xml_out["sha256"],
        "portable_sha256": portable["sha256"],
        "files": [str(md_path), str(xml_path), str(root_md), str(portable_path)],
    }
