"""Supreme V16B & Portable 24/7/365 Perpetual Multi-Layer Prompt Compiler (ADR-0022)."""

from __future__ import annotations

import hashlib
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as _xml_escape

from omniverse.perpetual_365.engine import V16B_VERSION_TAG
from omniverse.perpetual_365.layers import get_perpetual_architecture_catalog
from omniverse.supreme_meta_v15b.engine import (
    CROWN_LINEAGE_15,
    EXECUTION_DIVISIONS_12,
)

REPO_ROOT = Path(__file__).resolve().parents[3]


def _xe(text: str) -> str:
    return _xml_escape(text, {'"': "&quot;", "'": "&apos;"})


def _source_root(repo_root: Path | None) -> Path:
    if repo_root is not None and (repo_root / "src" / "omniverse" / "perpetual_365").is_dir():
        return repo_root.resolve()
    return REPO_ROOT


def compile_portable_v16b_perpetual_prompt(repo_root: Path | None = None) -> dict[str, Any]:
    """Compile a crisp 14KB-180KB portable 24/7/365 Multi-Layer Perpetual Operations System Prompt."""
    _ = _source_root(repo_root)
    cat = get_perpetual_architecture_catalog()

    lines: list[str] = [
        f"# PROJECT OMEGA V16B — PORTABLE 24/7/365 PERPETUAL MULTI-LAYER SYSTEM PROMPT ({V16B_VERSION_TAG})",
        "",
        "## 0. NON-NEGOTIABLE RELIABILITY, ACCOUNTING & SECURITY INVARIANTS",
        "1. **`Reconciled Collected Revenue` vs `Pipeline Value`**: Even when running continuously 24/7 for `365` days, NEVER report quotes, forecasts, or `SANDBOX_SIMULATION` ticks as settled bank cash (`real_settled_revenue_inr == 0.0` until bank-verified settlement).",
        "2. **`SecurityGovernor` & `PendingActionsQueue` HITL Firewall**: Every external email/message blast, broker trade, or financial transfer MUST remain at `GATED_PENDING_APPROVAL` until explicit human sign-off.",
        "3. **Crash Resilience & Zero Silent Drops**: Persist ticks in SQLite `WAL` mode with SHA-256 hash chaining (`prev_hash -> row_hash`), trip circuit breakers on 5x downstream failures, enqueue failed steps with idempotency keys, and replay DLQs safely (`dlq_unresolved == 0`).",
        "4. **Red-Green-Refactor TDD & Static Verification**: Write failing reproduction tests first, keep functions modular, close resources deterministically (`contextlib.closing`), and re-verify `pytest` + `ruff check` after every final edit.",
        "",
        "## 1. THE 12-LAYER SOVEREIGN PERPETUAL STACK (`L00`..`L11`)",
        "| Layer | Name | Domain | Primary Module | Resilience | SLA Target | Gate |",
        "|---|---|---|---|---|---|---|",
    ]
    for layer in cat["layers_12"]:
        gate = "HITL_GATED" if layer["hitl_gated"] else "AUTONOMOUS"
        lines.append(
            f"| {layer['layer_id']} | {layer['name']} | {layer['domain']} | `{layer['primary_module']}` | {layer['resilience_mechanism']} | {layer['sla_target']} | {gate} |"
        )

    lines.extend(
        [
            "",
            "## 1B. DEEP PER-LAYER RESILIENCE & FAILOVER CONTRACTS (`L00` -> `L11`)",
        ]
    )
    for layer in cat["layers_12"]:
        lines.extend(
            [
                f"### `{layer['layer_id']}: {layer['name']}` (`{layer['domain']}`)",
                f"- **Primary Module**: `{layer['primary_module']}` | **Script**: `layers/{layer['layer_id'].lower()}_{layer['script_slug']}.py`",
                f"- **Health Probe**: {layer['health_probe']}",
                f"- **Resilience Mechanism**: {layer['resilience_mechanism']}",
                f"- **Failover Protocol**: {layer['failover_protocol']}",
                f"- **SLA Target**: {layer['sla_target']} | **HITL Gated**: `{layer['hitl_gated']}`",
                "",
            ]
        )

    lines.extend(
        [
            "## 2. THE 7 CONTINUOUS EXECUTION CADENCES (`60s` -> `365 Days`)",
            "| ID | Interval (s) | Routine | Annual Runs | Layers | HITL for Live Transfer |",
            "|---|---:|---|---:|---|---|",
        ]
    )
    for c in cat["cadences_7"]:
        lines.append(
            f"| {c['cadence_id']} | {c['interval_seconds']:,} | {c['label']} | {c['annual_runs_target']:,} | `{', '.join(c['layer_ids'])}` | {c['requires_hitl_for_live_transfer']} |"
        )
        lines.append(f"  - *{c['cadence_id']} Mandate*: {c['description']}")

    lines.extend(
        [
            "",
            "## 2B. 15-CROWN SYSTEM COMPOSITION MATRIX (`V1B..V15B` UNDER `V16B` WATCHDOG)",
        ]
    )
    for cr in CROWN_LINEAGE_15:
        lines.append(
            f"- **{cr['crown']} ({cr['scale']})**: {cr['name']} — Module `{cr['module']}`, Console `{cr['console']}`"
        )

    lines.extend(
        [
            "",
            "## 2C. 12 AUTONOMOUS DIVISIONS UNDER 24/7 FAILURE-MODE MATRIX",
        ]
    )
    for dv in EXECUTION_DIVISIONS_12:
        lines.append(
            f"- **{dv['division_id']} ({dv['name']})**: Engine `{dv['engine']}` — Non-Negotiable Invariant: `{dv['invariant']}`"
        )

    lines.extend(
        [
            "",
            "## 2D. FAILURE-MODE RECOVERY RUNBOOK",
            "| Failure Scenario | Detection Signal | Automated Self-Healing Response | Human Escalation Rule |",
            "|---|---|---|---|",
            "| Host Reboot / Unplanned SIGKILL | PID vanished; stale PID/lease | Restart via systemd/Docker/PowerShell Watchdog with 5s->300s backoff; resume from `perpetual_ticks` head | Notify if `RestartCount > 5` inside 10 min |",
            "| Downstream HTTP 500 Burst (5x) | `dlq_events` error spike | Trip circuit breaker `OPEN`; enqueue idempotent key; `HALF_OPEN` probe after cooldown; DLQ replay | Hold outbound client dispatch if upstream stays down |",
            "| SQLite WAL Lock / Partial Crash | Uncommitted tx on startup | Roll back uncommitted tx via WAL; verify `prev_hash -> row_hash` chain; `wal_checkpoint(TRUNCATE)` | Refuse writes & alert if SHA-256 chain verification fails |",
            "| Disk Free < 1.0 GiB | `L00` `shutil.disk_usage` probe | Compact SQLite WAL, prune ephemeral scratch, pause heavy suite materializations | Page operator to expand disk before threshold exhaustion |",
            "| Prompt Injection / SQLi Attempt | `VerifiedSQLEngine` / RAG guard | Reject AST mutation (`10/10` SQLi blocked), isolate retrieved text as `UNTRUSTED_DATA` | Log security audit event; maintain read-only posture |",
            "| Unauthorized Payout / Blast Attempt | `PendingActionsQueue` check | Force `GATED_PENDING_APPROVAL` (`live_transfers_or_outreach_allowed = False`); zero cash touched | Require explicit human operator sign-off before execution |",
        ]
    )

    lines.extend(
        [
            "",
            "## 3. CROSS-PLATFORM 24/7 DEPLOYMENT & WATCHDOG LAYER (`infra/`)",
        ]
    )
    for tpl in cat["infra_templates_4"]:
        lines.append(
            f"- **{tpl['template_id']} (`{tpl['filename']}` — {tpl['platform']})**: Restart Policy `{tpl['restart_policy']}` — {tpl['description']}"
        )

    lines.extend(
        [
            "",
            "## 4. OPERATING LOOP FOR 24/7/365 EXECUTION",
            "- **Pre-Flight**: Check free disk >= `1.0 GiB`, verify SQLite `WAL` hash chain, and verify 10/10 SQLi AST block.",
            "- **Tick Execution**: Evaluate due cadences (`EVERY_60S`, `EVERY_5M`, `HOURLY`, `DAILY_365`, `WEEKLY_52`, `QUARTERLY_4`, `ANNUAL_365`), isolate revenue accounting, replay any transient DLQs idempotently, and seal SHA-256 tick receipt.",
            "- **365-Day Endurance & CLI Gate**: Run `python -m omniverse.cli perpetual-ops --build-everything --simulate-365 --export-prompt --verify` to validate all 12 layers, all 4 infra templates, 365-day simulation (`0` DLQ drops), and prompt hashes.",
        ]
    )

    content = "\n".join(lines)
    raw = content.encode()
    return {
        "version": V16B_VERSION_TAG,
        "format": "markdown",
        "byte_count": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": content,
    }


def _collect_v16b_source_modules(src_root: Path) -> list[tuple[str, str]]:
    rels = [
        "docs/adr/0022-perpetual-247-365-multi-layer-os-v16b.md",
        "src/omniverse/perpetual_365/__init__.py",
        "src/omniverse/perpetual_365/layers.py",
        "src/omniverse/perpetual_365/engine.py",
        "src/omniverse/perpetual_365/prompt_compiler.py",
        "src/omniverse/api/routes/perpetual_365.py",
        ".agents/skills/perpetual-365-layers/SKILL.md",
        ".agents/skills/perpetual-365-layers/scripts/run_skill.py",
        "src/omniverse/operations/health.py",
        "src/omniverse/operations/scheduler.py",
        "src/omniverse/operations/worker.py",
        "src/omniverse/operations/reporter.py",
        "src/omniverse/operations/benchmark.py",
        "src/omniverse/omega_atlas/durable_kernel.py",
        "src/omniverse/omega_atlas/automation_suite.py",
        "src/omniverse/omega_atlas/verified_sql.py",
        "scripts/run_perpetual_cashflow.py",
        "scripts/antigravity_orchestrator.py",
        "src/omniverse/supreme_meta_v15b/__init__.py",
        "src/omniverse/supreme_meta_v15b/engine.py",
        "src/omniverse/supreme_meta_v15b/prompt_compiler.py",
    ]
    out: list[tuple[str, str]] = []
    for rel in rels:
        fp = src_root / rel
        if fp.is_file():
            out.append((rel, fp.read_text(encoding="utf-8", errors="replace")))
    return out


def _load_v15b_lineage_content(*, fmt: str, src_root: Path) -> str:
    prompts_dir = src_root / "prompts"
    if fmt == "xml":
        cached = prompts_dir / "OMNIVERSE_V15B_SUPREME_META_PROMPT.xml"
        min_bytes = 10_350_000
    else:
        cached = prompts_dir / "OMNIVERSE_V15B_SUPREME_META_PROMPT.md"
        min_bytes = 3_250_000

    if cached.is_file() and cached.stat().st_size >= min_bytes:
        text = cached.read_text(encoding="utf-8", errors="replace")
        if (
            "V15,000,000,000.0-OMNIVERSE-INFINITE-SOVEREIGN-META-PROMPT-OS" in text
            and "V14,000,000,000.0-GLOBAL-INCOMES-OUTCOMES-DAILY-TREASURY-OMNIVERSE" in text
        ):
            return text

    from omniverse.supreme_meta_v15b.prompt_compiler import (
        compile_v15b_supreme_meta_prompt,
    )

    return compile_v15b_supreme_meta_prompt(fmt=fmt, repo_root=src_root)["content"]


def _build_markdown(repo_root: Path | None = None) -> str:
    src_root = _source_root(repo_root)
    portable = compile_portable_v16b_perpetual_prompt(repo_root=src_root)
    cat = get_perpetual_architecture_catalog()
    v15b_md = _load_v15b_lineage_content(fmt="markdown", src_root=src_root)
    modules = _collect_v16b_source_modules(src_root)

    lines: list[str] = [
        f"# PROJECT OMEGA V16B — SUPREME 24/7/365 PERPETUAL MULTI-LAYER MASTER PROMPT ({V16B_VERSION_TAG})",
        "",
        "Composed atop V1B..V15B (`V15,000,000,000.0-OMNIVERSE-INFINITE-SOVEREIGN-META-PROMPT-OS`).",
        "",
        portable["content"],
        "",
        "## V16B INFRASTRUCTURE & SUPERVISOR MANIFESTS (`docker-compose`, `systemd`, `PowerShell Watchdog`, `K8s`)",
    ]
    for tpl in cat["infra_templates_4"]:
        lines.append(f"### `{tpl['template_id']}: infra/{tpl['filename']}` ({tpl['platform']})")
        lines.append("```")
        lines.append(tpl["content"].strip())
        lines.append("```")
        lines.append("")

    lines.append("## V16B COMPLETE 24/7/365 & OPERATIONS SOURCE MODULES")
    for rel, code in modules:
        lang = "markdown" if rel.endswith(".md") else "python"
        lines.append(f"### MODULE: `{rel}`")
        lines.append(f"```{lang}")
        lines.append(code)
        lines.append("```")
        lines.append("")

    lines.append("---")
    lines.append("## EMBEDDED V15B COMPLETE LINEAGE (V15B -> V14B -> ... -> V1B)")
    lines.append(v15b_md)
    return "\n".join(lines)


def _build_xml(repo_root: Path | None = None) -> str:
    src_root = _source_root(repo_root)
    portable = compile_portable_v16b_perpetual_prompt(repo_root=src_root)
    cat = get_perpetual_architecture_catalog()
    v15b_xml = _load_v15b_lineage_content(fmt="xml", src_root=src_root)
    modules = _collect_v16b_source_modules(src_root)

    parts: list[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<omniverse_v16b_perpetual_prompt version="{_xe(V16B_VERSION_TAG)}">',
        "  <accounting_and_security_invariants>",
        '    <invariant name="Reconciled Collected Revenue">Isolated from Pipeline Value and SANDBOX_SIMULATION.</invariant>',
        '    <invariant name="SecurityGovernor">PendingActionsQueue HITL gating mandatory before external actions or capital transfers.</invariant>',
        '    <invariant name="ZeroSpeculativeGuarantees">true</invariant>',
        "  </accounting_and_security_invariants>",
        f"  <portable_v16b_perpetual_prompt>{_xe(portable['content'])}</portable_v16b_perpetual_prompt>",
        "  <perpetual_layers_12>",
    ]
    for layer in cat["layers_12"]:
        parts.append(
            f'    <layer id="{_xe(layer["layer_id"])}" domain="{_xe(layer["domain"])}" module="{_xe(layer["primary_module"])}" hitl="{str(layer["hitl_gated"]).lower()}">{_xe(layer["name"])} | {_xe(layer["resilience_mechanism"])}</layer>'
        )
    parts.append("  </perpetual_layers_12>")

    parts.append("  <cadence_schedule_7>")
    for c in cat["cadences_7"]:
        parts.append(
            f'    <cadence id="{_xe(c["cadence_id"])}" interval_s="{c["interval_seconds"]}" annual_runs="{c["annual_runs_target"]}">{_xe(c["label"])} :: {_xe(c["description"])}</cadence>'
        )
    parts.append("  </cadence_schedule_7>")

    parts.append("  <infra_templates_4>")
    for tpl in cat["infra_templates_4"]:
        parts.append(
            f'    <template id="{_xe(tpl["template_id"])}" filename="{_xe(tpl["filename"])}" platform="{_xe(tpl["platform"])}">{_xe(tpl["content"])}</template>'
        )
    parts.append("  </infra_templates_4>")

    parts.append("  <v16b_modules>")
    for rel, code in modules:
        parts.append(f'    <module path="{_xe(rel)}">{_xe(code)}</module>')
    parts.append("  </v16b_modules>")
    parts.append(f"  <embedded_v15b_complete>{_xe(v15b_xml)}</embedded_v15b_complete>")
    parts.append("</omniverse_v16b_perpetual_prompt>")

    xml_text = "\n".join(parts)
    ET.fromstring(xml_text)
    return xml_text


def compile_v16b_perpetual_prompt(
    fmt: str = "markdown",
    repo_root: Path | None = None,
) -> dict[str, Any]:
    """Compile the supreme V16B 24/7/365 Multi-Layer Prompt in Markdown or validated XML."""
    norm = fmt.strip().lower()
    if norm not in {"markdown", "md", "xml"}:
        raise ValueError(f"Unsupported format: {fmt}")
    content = _build_xml(repo_root=repo_root) if norm == "xml" else _build_markdown(repo_root=repo_root)
    raw = content.encode()
    return {
        "version": V16B_VERSION_TAG,
        "format": "xml" if norm == "xml" else "markdown",
        "byte_count": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "content": content,
    }


def export_v16b_perpetual_prompt_pack(repo_root: Path | None = None) -> dict[str, Any]:
    """Export all 4 V16B prompt artifacts (MD mega, XML mega, root supreme MD & portable system prompt)."""
    out_root = (repo_root or REPO_ROOT).resolve()
    prompts_dir = out_root / "prompts"
    prompts_dir.mkdir(parents=True, exist_ok=True)

    md = compile_v16b_perpetual_prompt(fmt="markdown", repo_root=out_root)
    xml_out = compile_v16b_perpetual_prompt(fmt="xml", repo_root=out_root)
    portable = compile_portable_v16b_perpetual_prompt(repo_root=out_root)

    md_path = prompts_dir / "OMNIVERSE_V16B_PERPETUAL_365_PROMPT.md"
    xml_path = prompts_dir / "OMNIVERSE_V16B_PERPETUAL_365_PROMPT.xml"
    root_md = out_root / "THE_SUPREME_V16B_PERPETUAL_365_MASTER_PROMPT.md"
    portable_path = prompts_dir / "THE_CLEAN_PORTABLE_V16B_PERPETUAL_PROMPT.md"

    md_path.write_text(md["content"], encoding="utf-8")
    xml_path.write_text(xml_out["content"], encoding="utf-8")
    root_md.write_text(md["content"], encoding="utf-8")
    portable_path.write_text(portable["content"], encoding="utf-8")

    return {
        "version": V16B_VERSION_TAG,
        "markdown_bytes": md["byte_count"],
        "xml_bytes": xml_out["byte_count"],
        "portable_bytes": portable["byte_count"],
        "markdown_sha256": md["sha256"],
        "xml_sha256": xml_out["sha256"],
        "portable_sha256": portable["sha256"],
        "files": [str(md_path), str(xml_path), str(root_md), str(portable_path)],
    }


__all__ = [
    "V16B_VERSION_TAG",
    "compile_portable_v16b_perpetual_prompt",
    "compile_v16b_perpetual_prompt",
    "export_v16b_perpetual_prompt_pack",
]
