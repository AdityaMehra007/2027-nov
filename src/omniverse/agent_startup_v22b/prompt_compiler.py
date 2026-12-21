"""V22B Prompt Compiler: Agent-First Startup & Gemini Autonomous Workforce Master Prompt (> V21B)."""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as _xml_escape

from omniverse.agent_startup_v22b.engine import V22B_VERSION_TAG
from omniverse.agent_startup_v22b.universe import list_agent_first_startup_universe

REPO_ROOT = Path(__file__).resolve().parents[3]
_ILLEGAL_XML_CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def _xe(text: str) -> str:
    return _xml_escape(_ILLEGAL_XML_CTRL_RE.sub("", text), {'"': "&quot;", "'": "&apos;"})


def _sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def compile_portable_v22b_prompt() -> dict[str, Any]:
    """Compile crisp copy-pasteable Portable V22B Agent-First Startup & Gemini Workforce Prompt."""
    uni = list_agent_first_startup_universe()
    lines = [
        f"# PROJECT OMEGA V22B — PORTABLE AGENT-FIRST STARTUP & GEMINI AUTONOMOUS WORKFORCE PROMPT ({V22B_VERSION_TAG})",
        "",
        "## 0. CONSTITUTIONAL & SAFETY LAWS",
        "1. Keep `Reconciled Collected Revenue` (settled cash) strictly separate from `Pipeline Value` and simulation models.",
        "2. Gate all live external actions (client outreach blasts, bank payouts, broker orders, cloud deploys) via `SecurityGovernor` + `PendingActionsQueue` (`GATED_PENDING_APPROVAL`).",
        "3. Use Gemini planner-executor-verifier tiering (`PLANNER` for strategy/specs, `EXECUTOR` for scoped coding/workflows, `VERIFIER` for evals/security/reconciliation).",
        "4. Require deterministic `pytest` + `ruff check` + eval/red-team passing before shipping.",
        "",
        "## 1. 10 AUTONOMOUS STARTUP DEPARTMENTS (`DEPT-01`..`DEPT-10`)",
        "| ID | Department | Mandate | Primary KPI | Cadence | HITL Trigger |",
        "|---|---|---|---|---|---|",
    ]
    for d in uni["departments_10"]:
        lines.append(f"| {d['dept_id']} | {d['name']} | {d['mandate']} | {d['primary_kpi']} | {d['cadence']} | {d['hitl_required_for']} |")
    lines.extend(["", "## 2. 12 GEMINI WORKFORCE ROLES (`WFR-01`..`WFR-12`)", "| ID | Role | Dept | Tier | Permission | Daily Tokens | Escalation |", "|---|---|---|---|---|---:|---|"])
    for r in uni["gemini_workforce_roles_12"]:
        lines.append(f"| {r['role_id']} | {r['title']} | {r['dept_id']} | {r['model_tier']} | {r['permission_tier']} | {r['daily_token_budget']:,} | {r['escalation_trigger']} |")
    lines.extend(["", "## 3. 8 DEPLOYMENT PLAYBOOKS (`DEP-01`..`DEP-08`)", "| ID | Phase | Playbook | Transport/Layer | Verification Gate | Recovery |", "|---|---|---|---|---|---|"])
    for p in uni["deployment_playbooks_8"]:
        lines.append(f"| {p['playbook_id']} | {p['phase']} | {p['title']} | {p['transport_or_layer']} | {p['verification_gate']} | {p['failure_recovery']} |")
    content = "\n".join(lines)
    raw = content.encode("utf-8")
    return {"version": V22B_VERSION_TAG, "byte_count": len(raw), "sha256": _sha256(raw), "content": content}


def export_v22b_prompt_pack(repo_root: Path | None = None) -> dict[str, Any]:
    """Export V22B mega MD, mega validated XML (> V21B), root MD, portable MD & SHA-256 manifest."""
    out_root = (repo_root or REPO_ROOT).resolve()
    prompts_dir = out_root / "prompts"
    prompts_dir.mkdir(parents=True, exist_ok=True)

    # Read V21B lineage from workspace root
    v21b_md_path = REPO_ROOT / "prompts" / "OMNIVERSE_V21B_SUPREME_MCP_PROMPT.md"
    v21b_xml_path = REPO_ROOT / "prompts" / "OMNIVERSE_V21B_SUPREME_MCP_PROMPT.xml"
    v21b_md = v21b_md_path.read_text(encoding="utf-8")
    v21b_xml = v21b_xml_path.read_text(encoding="utf-8")

    portable = compile_portable_v22b_prompt()
    uni = list_agent_first_startup_universe()
    engine_src = (REPO_ROOT / "src" / "omniverse" / "agent_startup_v22b" / "engine.py").read_text(encoding="utf-8")
    universe_src = (REPO_ROOT / "src" / "omniverse" / "agent_startup_v22b" / "universe.py").read_text(encoding="utf-8")

    mega_md = "\n\n".join(
        [
            portable["content"],
            "---\n# APPENDIX A: V22B SOURCE (`universe.py`)\n```python\n" + universe_src + "\n```",
            "---\n# APPENDIX B: V22B ENGINE (`engine.py`)\n```python\n" + engine_src + "\n```",
            "---\n# APPENDIX C: EMBEDDED COMPLETE V21B SUPREME + ANTIGRAVITY MCP PROMPT\n" + v21b_md,
        ]
    )

    xml_parts = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<omniverse_v22b_agent_startup_prompt version="{_xe(V22B_VERSION_TAG)}" generated_at_utc="{_xe(dt.datetime.now(dt.UTC).isoformat())}">',
        "  <departments_10>",
    ]
    for d in uni["departments_10"]:
        xml_parts.append(f'    <department id="{_xe(d["dept_id"])}" name="{_xe(d["name"])}">{_xe(d["mandate"])}</department>')
    xml_parts.append("  </departments_10>")
    xml_parts.append("  <gemini_workforce_roles_12>")
    for r in uni["gemini_workforce_roles_12"]:
        xml_parts.append(f'    <role id="{_xe(r["role_id"])}" tier="{_xe(r["model_tier"])}" permission="{_xe(r["permission_tier"])}">{_xe(r["title"])}</role>')
    xml_parts.append("  </gemini_workforce_roles_12>")
    xml_parts.append("  <deployment_playbooks_8>")
    for p in uni["deployment_playbooks_8"]:
        xml_parts.append(f'    <playbook id="{_xe(p["playbook_id"])}" phase="{_xe(p["phase"])}">{_xe(p["title"])} :: {_xe(p["verification_gate"])}</playbook>')
    xml_parts.append("  </deployment_playbooks_8>")
    xml_parts.append(f"  <v22b_engine_source>{_xe(engine_src)}</v22b_engine_source>")
    xml_parts.append(f"  <v22b_universe_source>{_xe(universe_src)}</v22b_universe_source>")
    xml_parts.append(f"  <embedded_v21b_complete>{_xe(v21b_xml)}</embedded_v21b_complete>")
    xml_parts.append("</omniverse_v22b_agent_startup_prompt>")
    mega_xml = "\n".join(xml_parts)
    ET.fromstring(mega_xml)

    md_raw = mega_md.encode("utf-8")
    xml_raw = mega_xml.encode("utf-8")
    assert len(md_raw) > len(v21b_md.encode("utf-8")), "V22B MD must exceed V21B MD"
    assert len(xml_raw) > len(v21b_xml.encode("utf-8")), "V22B XML must exceed V21B XML"

    targets = {
        prompts_dir / "THE_CLEAN_PORTABLE_V22B_AGENT_STARTUP_PROMPT.md": portable["content"].encode("utf-8"),
        prompts_dir / "OMNIVERSE_V22B_AGENT_STARTUP_PROMPT.md": md_raw,
        prompts_dir / "OMNIVERSE_V22B_AGENT_STARTUP_PROMPT.xml": xml_raw,
        out_root / "THE_SUPREME_V22B_AGENT_STARTUP_MASTER_PROMPT.md": md_raw,
    }
    files_meta: dict[str, dict[str, Any]] = {}
    for p, raw in targets.items():
        p.write_bytes(raw)
        files_meta[str(p)] = {"bytes": len(raw), "sha256": _sha256(raw)}

    manifest = {
        "version": V22B_VERSION_TAG,
        "generated_at_utc": dt.datetime.now(dt.UTC).isoformat(),
        "v21b_md_bytes": len(v21b_md.encode("utf-8")),
        "v21b_xml_bytes": len(v21b_xml.encode("utf-8")),
        "markdown_bytes": len(md_raw),
        "xml_bytes": len(xml_raw),
        "portable_bytes": portable["byte_count"],
        "xml_well_formed": True,
        "files": files_meta,
    }
    (prompts_dir / "V22B_AGENT_STARTUP_MANIFEST.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return manifest
