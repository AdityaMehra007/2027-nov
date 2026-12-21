"""V23B Prompt Compiler: Patterns for Building Persistent Agents (> V22B)."""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as _xml_escape

from omniverse.persistent_agents_v23b.engine import V23B_VERSION_TAG
from omniverse.persistent_agents_v23b.universe import list_persistent_agents_universe

REPO_ROOT = Path(__file__).resolve().parents[3]
_ILLEGAL_XML_CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def _xe(text: str) -> str:
    return _xml_escape(_ILLEGAL_XML_CTRL_RE.sub("", text), {'"': "&quot;", "'": "&apos;"})


def _sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def compile_portable_v23b_prompt() -> dict[str, Any]:
    uni = list_persistent_agents_universe()
    lines = [
        f"# PROJECT OMEGA V23B — PORTABLE PATTERNS FOR BUILDING PERSISTENT AGENTS ({V23B_VERSION_TAG})",
        "",
        "## 0. CORE PERSISTENCE LAWS",
        "1. Checkpoint every step to durable WAL storage (`reexecuted_steps == 0` on resume).",
        "2. Fence every side effect with deterministic idempotency keys `(run_id, step_index)`.",
        "3. Pre-filter memory/RAG strictly by `(tenant_id, namespace/department)` before ranking.",
        "4. Pause at `GATED_PENDING_APPROVAL` before external sends, payouts, broker orders, or live deploys.",
        "5. Keep `Reconciled Collected Revenue` separate from `Pipeline Value` and simulation models.",
        "",
        "## 1. 12 PERSISTENT AGENT PATTERNS (`PAT-01`..`PAT-12`)",
        "| ID | Category | Pattern | Mechanism | Invariant |",
        "|---|---|---|---|---|",
    ]
    for p in uni["patterns_12"]:
        lines.append(f"| {p['pattern_id']} | {p['category']} | {p['name']} | {p['mechanism']} | {p['invariant']} |")
    lines.extend(["", "## 2. 6-TIER MEMORY HIERARCHY (`MEM-01`..`MEM-06`)", "| ID | Tier | Scope | Backend | Isolation |", "|---|---|---|---|---|"])
    for m in uni["memory_tiers_6"]:
        lines.append(f"| {m['tier_id']} | {m['name']} | {m['persistence_scope']} | {m['storage_backend']} | {m['isolation_control']} |")
    lines.extend(["", "## 3. 6 LIFECYCLE GATES (`GATE-01`..`GATE-06`)", "| ID | Stage | Check | On Failure |", "|---|---|---|---|"])
    for g in uni["lifecycle_gates_6"]:
        lines.append(f"| {g['gate_id']} | {g['stage']} | {g['check']} | {g['on_failure']} |")
    content = "\n".join(lines)
    raw = content.encode("utf-8")
    return {"version": V23B_VERSION_TAG, "byte_count": len(raw), "sha256": _sha256(raw), "content": content}


def export_v23b_prompt_pack(repo_root: Path | None = None) -> dict[str, Any]:
    out_root = (repo_root or REPO_ROOT).resolve()
    prompts_dir = out_root / "prompts"
    prompts_dir.mkdir(parents=True, exist_ok=True)

    v22b_md = (REPO_ROOT / "prompts" / "OMNIVERSE_V22B_AGENT_STARTUP_PROMPT.md").read_text(encoding="utf-8")
    v22b_xml = (REPO_ROOT / "prompts" / "OMNIVERSE_V22B_AGENT_STARTUP_PROMPT.xml").read_text(encoding="utf-8")

    portable = compile_portable_v23b_prompt()
    uni = list_persistent_agents_universe()
    engine_src = (REPO_ROOT / "src" / "omniverse" / "persistent_agents_v23b" / "engine.py").read_text(encoding="utf-8")
    universe_src = (REPO_ROOT / "src" / "omniverse" / "persistent_agents_v23b" / "universe.py").read_text(encoding="utf-8")

    mega_md = "\n\n".join(
        [
            portable["content"],
            "---\n# APPENDIX A: V23B UNIVERSE (`universe.py`)\n```python\n" + universe_src + "\n```",
            "---\n# APPENDIX B: V23B ENGINE (`engine.py`)\n```python\n" + engine_src + "\n```",
            "---\n# APPENDIX C: EMBEDDED COMPLETE V22B AGENT-FIRST STARTUP PROMPT\n" + v22b_md,
        ]
    )

    xml_parts = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<omniverse_v23b_persistent_agents_prompt version="{_xe(V23B_VERSION_TAG)}" generated_at_utc="{_xe(dt.datetime.now(dt.UTC).isoformat())}">',
        "  <patterns_12>",
    ]
    for p in uni["patterns_12"]:
        xml_parts.append(f'    <pattern id="{_xe(p["pattern_id"])}" category="{_xe(p["category"])}">{_xe(p["name"])} :: {_xe(p["invariant"])}</pattern>')
    xml_parts.append("  </patterns_12>")
    xml_parts.append("  <memory_tiers_6>")
    for m in uni["memory_tiers_6"]:
        xml_parts.append(f'    <tier id="{_xe(m["tier_id"])}" backend="{_xe(m["storage_backend"])}">{_xe(m["name"])}</tier>')
    xml_parts.append("  </memory_tiers_6>")
    xml_parts.append("  <lifecycle_gates_6>")
    for g in uni["lifecycle_gates_6"]:
        xml_parts.append(f'    <gate id="{_xe(g["gate_id"])}" stage="{_xe(g["stage"])}">{_xe(g["check"])}</gate>')
    xml_parts.append("  </lifecycle_gates_6>")
    xml_parts.append(f"  <v23b_universe_source>{_xe(universe_src)}</v23b_universe_source>")
    xml_parts.append(f"  <v23b_engine_source>{_xe(engine_src)}</v23b_engine_source>")
    xml_parts.append(f"  <embedded_v22b_complete>{_xe(v22b_xml)}</embedded_v22b_complete>")
    xml_parts.append("</omniverse_v23b_persistent_agents_prompt>")
    mega_xml = "\n".join(xml_parts)
    ET.fromstring(mega_xml)

    md_raw = mega_md.encode("utf-8")
    xml_raw = mega_xml.encode("utf-8")
    assert len(md_raw) > len(v22b_md.encode("utf-8")), "V23B MD must exceed V22B MD"
    assert len(xml_raw) > len(v22b_xml.encode("utf-8")), "V23B XML must exceed V22B XML"

    targets = {
        prompts_dir / "THE_CLEAN_PORTABLE_V23B_PERSISTENT_AGENTS_PROMPT.md": portable["content"].encode("utf-8"),
        prompts_dir / "OMNIVERSE_V23B_PERSISTENT_AGENTS_PROMPT.md": md_raw,
        prompts_dir / "OMNIVERSE_V23B_PERSISTENT_AGENTS_PROMPT.xml": xml_raw,
        out_root / "THE_SUPREME_V23B_PERSISTENT_AGENTS_MASTER_PROMPT.md": md_raw,
    }
    files_meta: dict[str, dict[str, Any]] = {}
    for path, raw in targets.items():
        path.write_bytes(raw)
        files_meta[str(path)] = {"bytes": len(raw), "sha256": _sha256(raw)}

    manifest = {
        "version": V23B_VERSION_TAG,
        "generated_at_utc": dt.datetime.now(dt.UTC).isoformat(),
        "v22b_md_bytes": len(v22b_md.encode("utf-8")),
        "v22b_xml_bytes": len(v22b_xml.encode("utf-8")),
        "markdown_bytes": len(md_raw),
        "xml_bytes": len(xml_raw),
        "portable_bytes": portable["byte_count"],
        "xml_well_formed": True,
        "files": files_meta,
    }
    (prompts_dir / "V23B_PERSISTENT_AGENTS_MANIFEST.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return manifest
