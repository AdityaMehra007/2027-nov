"""Supreme V18B & Clean Portable Global Investments, Asset Universes & Fiduciary OS Prompt Compiler (ADR-0024)."""

from __future__ import annotations

import hashlib
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as _xml_escape

from omniverse.investments_v18b.engine import V18B_VERSION_TAG
from omniverse.investments_v18b.universe import list_full_investment_universe

REPO_ROOT = Path(__file__).resolve().parents[3]
_ILLEGAL_XML_CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def _xe(text: str) -> str:
    clean = _ILLEGAL_XML_CTRL_RE.sub("", text)
    return _xml_escape(clean, {'"': "&quot;", "'": "&apos;"})


def _source_root(repo_root: Path | None) -> Path:
    if repo_root is not None and (repo_root / "src" / "omniverse" / "investments_v18b").is_dir():
        return repo_root.resolve()
    return REPO_ROOT


def compile_portable_v18b_investments_prompt(repo_root: Path | None = None) -> dict[str, Any]:
    """Compile a crisp 16KB-220KB portable Fiduciary Global Investments & Capital Allocation System Prompt."""
    _ = _source_root(repo_root)
    uni = list_full_investment_universe()

    lines: list[str] = [
        f"# PROJECT OMEGA V18B — PORTABLE GLOBAL INVESTMENTS & FIDUCIARY CAPITAL PROMPT ({V18B_VERSION_TAG})",
        "",
        "## 0. CONSTITUTIONAL FIDUCIARY, ACCOUNTING & SECURITY INVARIANTS",
        "1. **Educational Quantitative Modeling Only (`not_investment_advice = True`)**: NEVER claim personalized investment advisory authorization or guarantee trading/investment returns (`guaranteed_returns_offered = False`). Present empirical tradeoffs, variance drag ($r - 0.5\\sigma^2$), fees, liquidity, and drawdown risk transparently.",
        "2. **`Reconciled Collected Revenue` & Live Capital Isolation**: Strictly separate bank-settled operating cash (`real_settled_revenue_inr = 0.0` pre-settlement) from `Pipeline Value` and `PAPER_SIMULATION` test portfolios.",
        "3. **`SecurityGovernor` + `PendingActionsQueue` HITL Firewall**: Pause at `GATED_PENDING_APPROVAL` (`live_broker_execution_allowed = False`) before ANY real brokerage trade, wire transfer, or portfolio rebalance.",
        "4. **Capital Priority Order (Anti-Ruin Waterfall)**: Fund `6`-month liquid runway (`INV-07` T-Bills / Overnight Debt) and full statutory tax escrow (`87A`/`44ADA`/`115BAA`/`GST LUT`) FIRST; eliminate >10% APR debt SECOND; deploy long-horizon compounding surpluses THIRD under zero retail margin (`0x` leverage default).",
        "",
        "## 1. COMPLETE PAST / PRESENT / FUTURE ASSET UNIVERSE (`24` ASSET CLASSES `INV-01`..`INV-24`)",
        "| ID | Era | Class | Name | Liquidity | Vol Band | Max Drawdown | Primary Yield Driver |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for a in uni["asset_classes_24"]:
        lines.append(
            f"| {a['asset_id']} | {a['era']} | {a['asset_class']} | {a['name']} | {a['liquidity_horizon']} | {a['historical_vol_band_pct']} | {a['max_drawdown_risk_pct']} | {a['primary_yield_driver']} |"
        )
        lines.append(f"  - *Rails & Tax ({a['asset_id']})*: {a['india_global_rails']} | Tax: {a['tax_treatment_note']}")

    lines.extend(
        [
            "",
            "## 2. 16 GLOBAL PORTFOLIO ALLOCATION STRATEGIES (`STRAT-01`..`STRAT-16`)",
            "| ID | Strategy | School | Horizon | Core Rule | Primary Edge | Key Failure Mode |",
            "|---|---|---|---|---|---|---|",
        ]
    )
    for s in uni["strategies_16"]:
        lines.append(
            f"| {s['strategy_id']} | {s['name']} | {s['school']} | {s['target_horizon_years']} | {s['core_formula_or_rule']} | {s['primary_edge']} | {s['key_failure_mode']} |"
        )

    lines.extend(
        [
            "",
            "## 3. 12 INSTITUTIONAL RISK & VARIANCE-DRAG LAWS (`RISK-01`..`RISK-12`)",
            "| ID | Risk Law | Category | Formula | Hard Guardrail |",
            "|---|---|---|---|---|",
        ]
    )
    for r in uni["risk_models_12"]:
        lines.append(
            f"| {r['risk_id']} | {r['name']} | {r['category']} | `{r['formula']}` | {r['hard_guardrail']} |"
        )

    lines.extend(
        [
            "",
            "## 4. VERIFICATION & CLI DISCIPLINE",
            "Run `python -m omniverse.cli investments --build-everything --export-prompt --verify` to verify all 24 asset modules, WAL hash-chained paper rebalance DB, `/investments` War Room HTML, and SHA-256 manifest.",
        ]
    )

    content = "\n".join(lines)
    raw = content.encode()
    return {
        "version": V18B_VERSION_TAG,
        "format": "markdown",
        "byte_count": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": content,
    }


def _collect_v18b_source_modules(src_root: Path) -> list[tuple[str, str]]:
    rels = [
        "docs/adr/0024-global-investments-portfolio-os-v18b.md",
        "src/omniverse/investments_v18b/__init__.py",
        "src/omniverse/investments_v18b/universe.py",
        "src/omniverse/investments_v18b/engine.py",
        "src/omniverse/investments_v18b/prompt_compiler.py",
        "src/omniverse/api/routes/investments_v18b.py",
        ".agents/skills/global-investments-os/SKILL.md",
        ".agents/skills/global-investments-os/scripts/run_skill.py",
        "src/omniverse/modules/intelligence/models.py",
        "src/omniverse/modules/intelligence/quant_engine.py",
        "src/omniverse/modules/intelligence/derivatives.py",
        "src/omniverse/modules/intelligence/indicators.py",
        "src/omniverse/modules/intelligence/research.py",
        "src/omniverse/global_money/tax_fx.py",
        "src/omniverse/global_money/calculator.py",
        "src/omniverse/university_business/runnable_kernels.py",
        "src/omniverse/daily_treasury_outcomes/catalog.py",
        "src/omniverse/daily_treasury_outcomes/engine.py",
    ]
    out: list[tuple[str, str]] = []
    for rel in rels:
        fp = src_root / rel
        if fp.is_file():
            out.append((rel, fp.read_text(encoding="utf-8", errors="replace")))
    return out


def _load_v17b_lineage_content(*, fmt: str, src_root: Path) -> str:
    prompts_dir = src_root / "prompts"
    if fmt == "xml":
        cached = prompts_dir / "OMNIVERSE_V17B_HACKER_DEV_EVERYTHING_PROMPT.xml"
        min_bytes = 12_800_000
    else:
        cached = prompts_dir / "OMNIVERSE_V17B_HACKER_DEV_EVERYTHING_PROMPT.md"
        min_bytes = 3_800_000

    if cached.is_file() and cached.stat().st_size >= min_bytes:
        text = cached.read_text(encoding="utf-8", errors="replace")
        if (
            "V17,000,000,000.0-SUPREME-HACKER-DEV-EVERYTHING-OMNIVERSE" in text
            and "V16,000,000,000.0-PERPETUAL-247-365-MULTI-LAYER-OMNIVERSE" in text
        ):
            return text

    from omniverse.hacker_dev_ultimate.prompt_compiler import (
        compile_v17b_hacker_dev_prompt,
    )

    return compile_v17b_hacker_dev_prompt(fmt=fmt, repo_root=src_root)["content"]


def _build_markdown(repo_root: Path | None = None) -> str:
    src_root = _source_root(repo_root)
    portable = compile_portable_v18b_investments_prompt(repo_root=src_root)
    v17b_md = _load_v17b_lineage_content(fmt="markdown", src_root=src_root)
    modules = _collect_v18b_source_modules(src_root)

    lines: list[str] = [
        f"# PROJECT OMEGA V18B — SUPREME GLOBAL INVESTMENTS & FIDUCIARY CAPITAL MASTER PROMPT ({V18B_VERSION_TAG})",
        "",
        "Composed atop V1B..V17B (`V17,000,000,000.0-SUPREME-HACKER-DEV-EVERYTHING-OMNIVERSE` & `V16,000,000,000.0-PERPETUAL-247-365-MULTI-LAYER-OMNIVERSE`).",
        "",
        portable["content"],
        "",
        "## V18B COMPLETE INVESTMENTS, QUANT RISK, DERIVATIVES & GLOBAL MONEY SOURCE MODULES",
    ]
    for rel, code in modules:
        lang = "markdown" if rel.endswith(".md") else "python"
        lines.append(f"### MODULE: `{rel}`")
        lines.append(f"```{lang}")
        lines.append(code)
        lines.append("```")
        lines.append("")

    lines.append("---")
    lines.append("## EMBEDDED V17B COMPLETE LINEAGE (V17B -> V16B -> ... -> V1B)")
    lines.append(v17b_md)
    return "\n".join(lines)


def _build_xml(repo_root: Path | None = None) -> str:
    src_root = _source_root(repo_root)
    portable = compile_portable_v18b_investments_prompt(repo_root=src_root)
    uni = list_full_investment_universe()
    v17b_xml = _load_v17b_lineage_content(fmt="xml", src_root=src_root)
    modules = _collect_v18b_source_modules(src_root)

    parts: list[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<omniverse_v18b_investments_prompt version="{_xe(V18B_VERSION_TAG)}">',
        "  <fiduciary_and_security_invariants>",
        '    <invariant name="EducationalModelOnly">not_investment_advice=true; guaranteed_returns_offered=false</invariant>',
        '    <invariant name="Reconciled Collected Revenue">Isolated from Pipeline Value and PAPER_SIMULATION rebalances.</invariant>',
        '    <invariant name="SecurityGovernor">PendingActionsQueue HITL gating mandatory before real brokerage orders or bank transfers.</invariant>',
        "  </fiduciary_and_security_invariants>",
        f"  <portable_v18b_investments_prompt>{_xe(portable['content'])}</portable_v18b_investments_prompt>",
        "  <asset_classes_24>",
    ]
    for a in uni["asset_classes_24"]:
        parts.append(
            f'    <asset id="{_xe(a["asset_id"])}" era="{_xe(a["era"])}" class="{_xe(a["asset_class"])}" vol="{_xe(a["historical_vol_band_pct"])}">{_xe(a["name"])} | {_xe(a["primary_yield_driver"])}</asset>'
        )
    parts.append("  </asset_classes_24>")

    parts.append("  <strategies_16>")
    for s in uni["strategies_16"]:
        parts.append(
            f'    <strategy id="{_xe(s["strategy_id"])}" school="{_xe(s["school"])}">{_xe(s["name"])} :: {_xe(s["core_formula_or_rule"])}</strategy>'
        )
    parts.append("  </strategies_16>")

    parts.append("  <risk_models_12>")
    for r in uni["risk_models_12"]:
        parts.append(
            f'    <risk id="{_xe(r["risk_id"])}" category="{_xe(r["category"])}">{_xe(r["name"])} :: {_xe(r["formula"])}</risk>'
        )
    parts.append("  </risk_models_12>")

    parts.append("  <v18b_modules>")
    for rel, code in modules:
        parts.append(f'    <module path="{_xe(rel)}">{_xe(code)}</module>')
    parts.append("  </v18b_modules>")
    parts.append(f"  <embedded_v17b_complete>{_xe(v17b_xml)}</embedded_v17b_complete>")
    parts.append("</omniverse_v18b_investments_prompt>")

    xml_text = "\n".join(parts)
    ET.fromstring(xml_text)
    return xml_text


def compile_v18b_investments_prompt(
    fmt: str = "markdown",
    repo_root: Path | None = None,
) -> dict[str, Any]:
    """Compile the supreme V18B Global Investments Prompt in Markdown or validated XML."""
    norm = fmt.strip().lower()
    if norm not in {"markdown", "md", "xml"}:
        raise ValueError(f"Unsupported format: {fmt}")
    content = _build_xml(repo_root=repo_root) if norm == "xml" else _build_markdown(repo_root=repo_root)
    raw = content.encode()
    return {
        "version": V18B_VERSION_TAG,
        "format": "xml" if norm == "xml" else "markdown",
        "byte_count": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": content,
    }


def export_v18b_investments_prompt_pack(repo_root: Path | None = None) -> dict[str, Any]:
    """Export all 4 V18B prompt artifacts (MD mega, XML mega, root supreme MD & portable system prompt)."""
    out_root = (repo_root or REPO_ROOT).resolve()
    prompts_dir = out_root / "prompts"
    prompts_dir.mkdir(parents=True, exist_ok=True)

    md = compile_v18b_investments_prompt(fmt="markdown", repo_root=out_root)
    xml_out = compile_v18b_investments_prompt(fmt="xml", repo_root=out_root)
    portable = compile_portable_v18b_investments_prompt(repo_root=out_root)

    md_path = prompts_dir / "OMNIVERSE_V18B_INVESTMENTS_PROMPT.md"
    xml_path = prompts_dir / "OMNIVERSE_V18B_INVESTMENTS_PROMPT.xml"
    root_md = out_root / "THE_SUPREME_V18B_INVESTMENTS_MASTER_PROMPT.md"
    portable_path = prompts_dir / "THE_CLEAN_PORTABLE_V18B_INVESTMENTS_PROMPT.md"

    md_path.write_text(md["content"], encoding="utf-8")
    xml_path.write_text(xml_out["content"], encoding="utf-8")
    root_md.write_text(md["content"], encoding="utf-8")
    portable_path.write_text(portable["content"], encoding="utf-8")

    return {
        "version": V18B_VERSION_TAG,
        "markdown_bytes": md["byte_count"],
        "xml_bytes": xml_out["byte_count"],
        "portable_bytes": portable["byte_count"],
        "markdown_sha256": md["sha256"],
        "xml_sha256": xml_out["sha256"],
        "portable_sha256": portable["sha256"],
        "files": [str(md_path), str(xml_path), str(root_md), str(portable_path)],
    }


__all__ = [
    "V18B_VERSION_TAG",
    "compile_portable_v18b_investments_prompt",
    "compile_v18b_investments_prompt",
    "export_v18b_investments_prompt_pack",
]
