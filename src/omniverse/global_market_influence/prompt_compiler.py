"""V8,000,000,000.0 Global Influence, Global Markets & Practical Value Prompt Compiler."""

from __future__ import annotations

import hashlib
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape

from omniverse.agi_asi.prompt_compiler import compile_v7b_agi_asi_prompt
from omniverse.global_market_influence.influence_graph import (
    GLOBAL_INFLUENCE_LEVERS_12,
    INFLUENCE_CHANNELS_8,
    score_global_leverage,
)
from omniverse.global_market_influence.market_value_engine import MarketValueEngine
from omniverse.megacorp.governments_markets import GLOBAL_JURISDICTIONS
from omniverse.modules.opportunities.taxonomy import (
    CustomerTaxonomy,
    RevenueModelCatalogue,
)

REPO_ROOT = Path(__file__).resolve().parents[3]
V8B_VERSION_TAG = "V8,000,000,000.0-GLOBAL-INFLUENCE-MARKET-VALUE-OMNIVERSE"
V8B_XML_VERSION = "8000000000.0-GLOBAL-INFLUENCE-MARKET-VALUE-OMNIVERSE"
_XML_CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def _xe(val: object) -> str:
    return xml_escape(_XML_CTRL_RE.sub("", str(val)))


def _build_markdown(repo_root: Path | None = None) -> str:
    root = (repo_root or REPO_ROOT).resolve()
    eng = MarketValueEngine(repo_root=root)
    ov = eng.get_overview()
    lev = score_global_leverage()
    offers = [eng.price_cross_border_offer(client_currency=c) for c in ("USD", "EUR", "GBP", "SGD", "AED", "INR")]
    prop = eng.build_roi_proposal_pack(hitl_approved=False)
    shock = eng.evaluate_market_regime_and_shocks()
    v7b_md = compile_v7b_agi_asi_prompt(fmt="markdown", repo_root=root)["content"]

    lines: list[str] = [
        f"# PROJECT OMEGA {V8B_VERSION_TAG}: GLOBAL INFLUENCE, GLOBAL MARKETS & PRACTICAL VALUE EXECUTION PROMPT",
        "",
        f"**Sovereign Lineage Crown:** `V10 -> ... -> V6B Tycoon/Polyglot -> V7B AGI/ASI & 124 JDs` -> **`{V8B_VERSION_TAG}`**",
        f"**Practical Market & Influence Telemetry:** `{ov['totals']['influence_levers_count']}` Global Influence Levers · `{ov['totals']['distribution_channels_count']}` Authority Channels · `{ov['totals']['market_quotes_count']}` Multi-Asset Benchmarks · `{ov['totals']['jurisdictions_count']}` Regulatory Regimes · `US Purchasing Leverage={lev['pricing_power_multiplier']}x`",
        f"**Accounting & Security Rule:** `Reconciled Collected Revenue` (settled cash) is NEVER mixed with quoted proposals, invoices, or `Pipeline Value`; outbound client proposals and capital moves gate cleanly via `SecurityGovernor` (`{prop['security_governor']['status']}`).",
        "",
        "---",
        "",
        "## V8B CONSTITUTION: GLOBAL INFLUENCE -> PRACTICAL VALUE CREATION",
        "",
        "```markdown",
        f"You are initialized as {V8B_VERSION_TAG}.",
        "1. NEVER PRODUCE VAGUE HYPE: Translate global influence & market regimes directly into measurable offers, client payback days, FX/GST-LUT compliance, working-capital runway buffers, and proof-of-work assets.",
        "2. VALUE-FIRST OFFER ARCHITECTURE: Always quantify the client bottleneck (hours wasted x hourly rate + error cost), target >=5x annual ROI with <=60-day payback, and price cross-border retainers using verified purchasing power leverage (US/EU/UK/SG/UAE -> BLR).",
        "3. CASH & TRUST HYGIENE: Drafted quotes & invoices sit strictly in Pipeline Value (Reconciled Collected Revenue = 0 until bank/gateway webhook settlement clears). Stage outbound dispatches & money moves through SecurityGovernor HITL.",
        "```",
        "",
        "---",
        "",
        "## PART VIII-A: ALL 12 GLOBAL INFLUENCE & GEOECONOMIC LEVERS",
        "",
        "| ID | Lever | Control Nodes | Economic Mechanism | Practical Operator Edge | Weight |",
        "|---|---|---|---|---|---:|",
    ]
    for lv in GLOBAL_INFLUENCE_LEVERS_12:
        lines.append(f"| `{lv.lever_id}` | **{lv.name}** | {lv.control_nodes} | {lv.mechanism} | {lv.operator_edge} | {lv.weight_pct:.1f}% |")

    lines.extend(["", "## PART VIII-B: 8 HIGH-SIGNAL AUTHORITY & DISTRIBUTION CHANNELS", "", "| ID | Channel | Concrete Proof Artifact | Target Buyer | Horizon |", "|---|---|---|---|---|"])
    for ch in INFLUENCE_CHANNELS_8:
        lines.append(f"| `{ch.channel_id}` | **{ch.name}** | {ch.proof_artifact} | {ch.target_buyer} | {ch.compounding_horizon} |")

    lines.extend(["", "## PART VIII-C: PRACTICAL CROSS-BORDER PRICING, CLIENT ROI & MACRO SHOCK TELEMETRY", "", "| Currency | FX Rate | GST % | Month-1 Quote INR | Est Net INR | Net Margin % | Cash Ledger Category |", "|---|---:|---:|---:|---:|---:|---|"])
    for o in offers:
        lines.append(
            f"| `{o['client_currency']}` | {o['fx_rate_to_inr']:.2f} | {o['gst_rate_pct']:.1f}% | "
            f"INR {o['gross_month1_quote_inr']:,.2f} | INR {o['estimated_month1_net_inr']:,.2f} | {o['net_margin_pct']:.1f}% | `Pipeline Value (Quote Only)` |"
        )

    lines.extend(
        [
            "",
            "### Client ROI & Macro Stress-Test Sample Output",
            "",
            prop["proposal_markdown"],
            "",
            f"- **Macro Stress Test:** Regime=`{shock['macro_regime']}` (`{shock['monetary_stance']}`) | DSO Drag=`INR {shock['dso_working_capital_drag_inr']:,.2f}` | Stressed Runway=`{shock['stressed_runway_months']} months` | Min Cash Buffer=`INR {shock['recommended_min_cash_buffer_inr']:,.2f}`",
            f"- **Playbook:** {shock['action_guidance']}",
            "",
            "### Sovereign Regulatory Regimes & Cross-Border Market Entry Rules (`GLOBAL_JURISDICTIONS`)",
            "",
            "| Code | Jurisdiction | Corp Tax % | Regulators | Privacy & AI Governance | Cross-Border Rule |",
            "|---|---|---:|---|---|---|",
        ]
    )
    for j in GLOBAL_JURISDICTIONS.values():
        lines.append(
            f"| `{j.code}` | {j.name} | {j.corporate_tax_pct:.2f}% | {', '.join(j.regulatory_bodies)} | "
            f"{j.data_privacy_law}; {j.ai_governance_law} | {j.cross_border_rule} |"
        )

    lines.extend(["", "### 8 High-ROI Vertical Client Proposal Packs (Pipeline-Scoped & HITL-Gated)", ""])
    verticals = (
        ("Global FinTech US", "Multi-rail UPI/Stripe webhook reconciliation", 28.0, 75.0, 4_000.0, 2_500.0),
        ("EU Logistics GmbH", "Manual customs & carrier invoice auditing", 32.0, 68.0, 3_500.0, 2_000.0),
        ("UK SaaS Scaleup", "RevOps pipeline vs settled cash CRM hygiene", 20.0, 70.0, 3_200.0, 2_000.0),
        ("Singapore TradeCo", "Cross-border DTAA & working-capital reporting", 24.0, 72.0, 3_800.0, 2_500.0),
        ("Dubai ADGM Fund", "Automated LP portfolio SQL telemetry & DD", 22.0, 85.0, 4_500.0, 3_000.0),
        ("Bengaluru D2C Brand", "Quick-commerce dark-store margin & shrinkage tracking", 30.0, 35.0, 1_500.0, 1_000.0),
        ("GCC Shared Services", "ITSM/n8n ticket triage & SLA escalation", 40.0, 55.0, 3_500.0, 2_500.0),
        ("Regulated Health/Insurance", "DPDP/HIPAA AST SQL firewall & claim extraction", 26.0, 80.0, 4_200.0, 3_000.0),
    )
    for cname, bneck, hrs, rate, ret, setup in verticals:
        vp = eng.build_roi_proposal_pack(
            client_name=cname,
            bottleneck=bneck,
            hours_saved_per_week=hrs,
            loaded_hourly_cost_usd=rate,
            monthly_retainer_usd=ret,
            setup_fee_usd=setup,
            hitl_approved=False,
        )
        lines.extend([vp["proposal_markdown"], ""])

    lines.extend(["### Regional Leverage & Four-Regime Macro Stress Matrix", "", "| Region | Pricing Leverage | Index | Regime | Stressed Runway (mo) | Min Buffer INR |", "|---|---:|---:|---|---:|---:|"])
    for reg in ("US", "EU", "UK", "SINGAPORE", "UAE", "SWITZERLAND"):
        sc = score_global_leverage(target_region=reg)
        sh = eng.evaluate_market_regime_and_shocks(
            inflation_cpi_pct=3.1 if reg in {"US", "UK"} else 4.8,
            gdp_growth_pct=6.8 if reg == "SINGAPORE" else 4.5,
            dso_days=45,
        )
        lines.append(
            f"| `{reg}` | {sc['pricing_power_multiplier']}x | {sc['leverage_index_100']} | "
            f"{sh['macro_regime']} | {sh['stressed_runway_months']} | {sh['recommended_min_cash_buffer_inr']:,.2f} |"
        )

    cust_cats = [str(c.get("name", c) if isinstance(c, dict) else getattr(c, "name", c)) for c in CustomerTaxonomy().list_categories()]
    rev_mods = [str(m.get("name", m) if isinstance(m, dict) else getattr(m, "name", m)) for m in RevenueModelCatalogue().list_models()]
    lines.extend(["", "### Global Buyer Segments & Monetization Catalog", ""])
    lines.append(f"- **Buyer Segments (`{len(cust_cats)}`):** {', '.join(cust_cats)}")
    lines.append(f"- **Revenue Models (`{len(rev_mods)}`):** {', '.join(rev_mods)}")

    lines.extend(["", "### Core Global Market Implementation & Verified Reports", ""])
    for rel_doc in (
        "global_market_influence/influence_graph.py",
        "global_market_influence/market_value_engine.py",
        "global_market_influence/prompt_compiler.py",
        "api/routes/market_influence.py",
        "modules/markets/engine.py",
        "modules/intelligence/quant_engine.py",
        "megacorp/governments_markets.py",
    ):
        fp = root / "src" / "omniverse" / rel_doc
        if fp.is_file():
            lines.extend([f"#### `src/omniverse/{rel_doc}`", "", "```python", fp.read_text(encoding="utf-8", errors="replace").strip(), "```", ""])
    for rep_rel in (
        "docs/artifacts/ALL_SKILLS_AGENTS_MCP_REPORT.md",
        "docs/artifacts/BUILD_EVERYTHING_REPORT.md",
        "docs/artifacts/SHIP_READINESS_REPORT.md",
        "docs/benchmarks/BENCHMARK_REPORT.md",
        "docs/adr/0014-global-influence-market-value-os.md",
    ):
        rp = root / rep_rel
        if rp.is_file():
            lines.extend([f"#### `{rep_rel}`", "", "```markdown", rp.read_text(encoding="utf-8", errors="replace").strip(), "```", ""])

    lines.extend(
        [
            "",
            "---",
            "",
            "## PART VIII-D: COMPLETE V7B AGI/ASI, ALL TOOLS/SKILLS, ALL 124 JDs & V10..V6B MASTER PROMPT LINEAGE",
            "",
            v7b_md,
        ]
    )
    return "\n".join(lines)


def _build_xml(repo_root: Path | None = None) -> str:
    root = (repo_root or REPO_ROOT).resolve()
    eng = MarketValueEngine(repo_root=root)
    offers = [eng.price_cross_border_offer(client_currency=c) for c in ("USD", "EUR", "GBP", "SGD", "AED", "INR")]
    prop = eng.build_roi_proposal_pack(hitl_approved=False)
    shock = eng.evaluate_market_regime_and_shocks()
    v7b_xml = compile_v7b_agi_asi_prompt(fmt="xml", repo_root=root)["content"]

    parts: list[str] = [
        f'<omniverse_v8b_global_influence_market_prompt version="{V8B_XML_VERSION}">',
        "  <accounting_and_security_invariants>Reconciled_Collected_Revenue_Separate_From_Pipeline=True SecurityGovernor_HITL=ENFORCED</accounting_and_security_invariants>",
        "  <global_influence_levers_12>",
    ]
    for lv in GLOBAL_INFLUENCE_LEVERS_12:
        parts.append(f'    <lever id="{_xe(lv.lever_id)}" weight="{lv.weight_pct}">{_xe(lv.name)} :: {_xe(lv.control_nodes)} :: {_xe(lv.operator_edge)}</lever>')
    parts.append("  </global_influence_levers_12>")
    parts.append("  <distribution_channels_8>")
    for ch in INFLUENCE_CHANNELS_8:
        parts.append(f'    <channel id="{_xe(ch.channel_id)}">{_xe(ch.name)} :: {_xe(ch.proof_artifact)} -> {_xe(ch.target_buyer)}</channel>')
    parts.append("  </distribution_channels_8>")
    parts.append("  <cross_border_offers>")
    for o in offers:
        parts.append(f'    <offer currency="{_xe(o["client_currency"])}" gross_inr="{o["gross_month1_quote_inr"]}" net_inr="{o["estimated_month1_net_inr"]}" margin_pct="{o["net_margin_pct"]}" pipeline_only="true" />')
    parts.append("  </cross_border_offers>")
    parts.append(f'  <sample_roi_and_shock roi_x="{prop["client_roi_multiple"]}" payback_days="{prop["payback_days"]}" macro_regime="{_xe(shock["macro_regime"])}" stressed_runway_mo="{shock["stressed_runway_months"]}" />')
    parts.append("  <jurisdictions_matrix>")
    for j in GLOBAL_JURISDICTIONS.values():
        parts.append(f'    <jurisdiction code="{_xe(j.code)}" corp_tax_pct="{j.corporate_tax_pct}">{_xe(j.name)} :: {_xe(j.data_privacy_law)} :: {_xe(j.cross_border_rule)}</jurisdiction>')
    parts.append("  </jurisdictions_matrix>")
    v8b_md = _build_markdown(repo_root=root)
    parts.append(f"  <v8b_markdown_canonical>{_xe(v8b_md)}</v8b_markdown_canonical>")
    parts.append(f"  <embedded_v7b_complete>{_xe(v7b_xml)}</embedded_v7b_complete>")
    parts.append("</omniverse_v8b_global_influence_market_prompt>")

    xml_text = "\n".join(parts)
    ET.fromstring(xml_text)
    return xml_text


def compile_v8b_market_influence_prompt(fmt: str = "markdown", repo_root: Path | None = None) -> dict[str, Any]:
    norm = fmt.strip().lower()
    if norm not in {"markdown", "md", "xml"}:
        raise ValueError(f"Unsupported format: {fmt}")
    content = _build_xml(repo_root=repo_root) if norm == "xml" else _build_markdown(repo_root=repo_root)
    raw = content.encode("utf-8")
    return {
        "version": V8B_VERSION_TAG,
        "format": "xml" if norm == "xml" else "markdown",
        "byte_count": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": content,
    }


def export_v8b_market_influence_prompt_pack(repo_root: Path | None = None) -> dict[str, Any]:
    root = (repo_root or REPO_ROOT).resolve()
    prompts_dir = root / "prompts"
    prompts_dir.mkdir(parents=True, exist_ok=True)
    md = compile_v8b_market_influence_prompt(fmt="markdown", repo_root=root)
    xml_out = compile_v8b_market_influence_prompt(fmt="xml", repo_root=root)

    md_path = prompts_dir / "OMNIVERSE_V8B_GLOBAL_MARKET_INFLUENCE_PROMPT.md"
    xml_path = prompts_dir / "OMNIVERSE_V8B_GLOBAL_MARKET_INFLUENCE_PROMPT.xml"
    crown_path = root / "THE_SUPREME_V8B_GLOBAL_MARKET_INFLUENCE_PROMPT.md"

    md_path.write_text(md["content"], encoding="utf-8")
    xml_path.write_text(xml_out["content"], encoding="utf-8")
    crown_path.write_text(md["content"], encoding="utf-8")

    return {
        "version": V8B_VERSION_TAG,
        "markdown_bytes": md["byte_count"],
        "xml_bytes": xml_out["byte_count"],
        "markdown_sha256": md["sha256"],
        "xml_sha256": xml_out["sha256"],
        "files": [str(md_path), str(xml_path), str(crown_path)],
    }
