"""Compile & export V21B — the biggest and most powerful OMNIVERSE + Antigravity MCP Master Prompt."""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape as _xml_escape

REPO_ROOT = Path(__file__).resolve().parents[1]
V21B_VERSION_TAG = "V21,000,000,000.0-SUPREME-SINGULARITY-MCP-ANTIGRAVITY-OMNIVERSE"
_ILLEGAL_XML_CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def _xe(text: str) -> str:
    return _xml_escape(_ILLEGAL_XML_CTRL_RE.sub("", text), {'"': "&quot;", "'": "&apos;"})


def _sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def build_v21b_prompts() -> dict[str, dict[str, object]]:
    """Build portable, Markdown mega, and validated XML mega V21B prompts exceeding V20B."""
    from omniverse.mcp.antigravity_http import build_antigravity_mcp_configs
    from omniverse.mcp.stdio_server import OmniverseStdioMCPServer

    stdio = OmniverseStdioMCPServer()
    tools = stdio._list_mcp_tools()
    resources = stdio._list_resources()
    prompts = stdio._list_prompts()
    mcp_cfgs = build_antigravity_mcp_configs(REPO_ROOT)

    v20b_md_path = REPO_ROOT / "prompts" / "OMNIVERSE_V20B_APEX_MASTER_PROMPT.md"
    v20b_xml_path = REPO_ROOT / "prompts" / "OMNIVERSE_V20B_APEX_MASTER_PROMPT.xml"
    v20b_md = v20b_md_path.read_text(encoding="utf-8")
    v20b_xml = v20b_xml_path.read_text(encoding="utf-8")

    antigravity_mcp_py = (REPO_ROOT / "src" / "omniverse" / "mcp" / "antigravity_http.py").read_text(encoding="utf-8")
    mcp_guide_md = (REPO_ROOT / "deploy" / "antigravity_mcp" / "ANTIGRAVITY_MCP_GUIDE.md").read_text(encoding="utf-8")

    portable_lines = [
        f"# PROJECT OMEGA V21B — CLEAN PORTABLE SUPREME + ANTIGRAVITY MCP MASTER PROMPT ({V21B_VERSION_TAG})",
        "",
        "## 0. CONSTITUTIONAL LAWS (NON-NEGOTIABLE)",
        "1. **Accounting Separation**: Always separate `Reconciled Collected Revenue` (bank-settled cash) from `Pipeline Value`, quotes, and paper/sandbox simulations.",
        "2. **SecurityGovernor + PendingActionsQueue HITL Gate**: Pause at `GATED_PENDING_APPROVAL` before live financial transfers, broker executions, cloud infra provisioning, or external client blasts.",
        "3. **Zero Guaranteed Returns / Honest Telemetry**: All investment and business models are strictly educational quant simulations (`not_investment_advice = True`, `guaranteed_returns_offered = False`).",
        "4. **Test-Driven Verification**: Verify every change with `pytest` and `ruff check` before reporting completion. Cite only directly observed command outputs and file paths.",
        "",
        "## 1. UNIFIED OMNIVERSE CENSUS (V1B–V21B)",
        f"- **MCP Server (`omniverse-mcp`):** `{len(tools)}` tools | `{len(resources)}` resources (incl. `ui://omniverse/console.html`) | `{len(prompts)}` prompts | Transports: `stdio` + Streamable HTTP (`/mcp`)",
        "- **Workspace Skills:** `42` validated skills under `.agents/skills/` + plugin `omniverse-supreme`",
        "- **Agents:** `25` least-privilege `OmegaAgentOS` roles + `8` `SupremeSwarmOrchestrator` division agents",
        "- **Control Plane:** `37` live HTTP web consoles, `32` `BuildEverythingOrchestrator` stages, `347+` OpenAPI paths",
        "- **Lineage:** `V1B` Apex → `V2B` Global Money → `V3B` Omega Infinity → `V4B` Hacker Codex → `V5B` Singularity → `V6B` Tycoon World → `V7B` AGI/ASI & 124 JDs → `V8B` Global Influence → `V9B` Top-100 Universities → `V10B` Vibe Coding → `V11B` IT World Guardian → `V12B` Trillion Conglomerate → `V13B` 1,000-QA & 100 Workflows → `V14B` Daily Incomes & Outcomes → `V15B` Supreme Meta → `V16B` 24/7/365 Perpetual → `V17B` Supreme Hacker/Dev → `V18B` Global Investments (24/16/12) → `V19B` Tech Empire (24/18/12) → `V20B` Full Apex → **`V21B` Google Antigravity MCP + Supreme Unification**",
        "",
        "## 2. GOOGLE ANTIGRAVITY MCP SERVER ARCHITECTURE",
        mcp_guide_md.strip(),
        "",
        "## 3. FULL MCP TOOL REGISTRY (" + str(len(tools)) + " TOOLS)",
        "| # | Tool Name | Description |",
        "|---:|---|---|",
    ]
    for idx, t in enumerate(tools, start=1):
        desc = t["description"].replace("\n", " ").replace("|", "\\|")
        portable_lines.append(f"| {idx} | `{t['name']}` | {desc} |")

    portable_lines.extend(
        [
            "",
            "## 4. MCP RESOURCES (" + str(len(resources)) + ")",
            "| URI | MIME | Name |",
            "|---|---|---|",
        ]
    )
    for r in resources:
        portable_lines.append(f"| `{r['uri']}` | `{r['mimeType']}` | {r['name']} |")

    portable_lines.extend(
        [
            "",
            "## 5. `mcp_config.json` (STDIO + STREAMABLE HTTP)",
            "```json",
            json.dumps(mcp_cfgs["stdio"], indent=2),
            "```",
            "```json",
            json.dumps(mcp_cfgs["http"], indent=2),
            "```",
            "",
            "## 6. EXECUTION PROTOCOL",
            "1. Read relevant `SKILL.md` files and `GLOSSARY.md` / `docs/adr/` before modifying architecture.",
            "2. Run `python -u -m omniverse.cli omni-stack --do-everything --verify` and `build-everything --full --verify`.",
            "3. Run `pytest tests/test_antigravity_mcp_servers.py tests/test_mcp.py tests/test_omega_mcp_package.py` and `ruff check`.",
            "4. Run `python -u scripts/antigravity_orchestrator.py` and confirm `FINAL SHIP GATE: GREEN_READY`.",
        ]
    )
    portable_text = "\n".join(portable_lines)

    mega_md = "\n\n".join(
        [
            portable_text,
            "---\n# APPENDIX A: ANTIGRAVITY STREAMABLE HTTP & MCP APP UI SOURCE (`src/omniverse/mcp/antigravity_http.py`)\n```python\n"
            + antigravity_mcp_py
            + "\n```",
            "---\n# APPENDIX B: EMBEDDED COMPLETE V20B APEX MASTER PROMPT\n" + v20b_md,
        ]
    )

    xml_parts = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<omniverse_v21b_supreme_mcp_prompt version="{_xe(V21B_VERSION_TAG)}" generated_at_utc="{_xe(dt.datetime.now(dt.UTC).isoformat())}">',
        "  <constitutional_laws>",
        "    <law id=\"1\">Separate Reconciled Collected Revenue from Pipeline Value and simulations.</law>",
        "    <law id=\"2\">Enforce SecurityGovernor + PendingActionsQueue HITL approvals before live external actions.</law>",
        "    <law id=\"3\">Zero guaranteed investment returns; educational quant models only.</law>",
        "    <law id=\"4\">Verify every change with pytest and ruff check.</law>",
        "  </constitutional_laws>",
        f'  <mcp_tools count="{len(tools)}">',
    ]
    for t in tools:
        xml_parts.append(f'    <tool name="{_xe(t["name"])}">{_xe(t["description"])}</tool>')
    xml_parts.append("  </mcp_tools>")
    xml_parts.append(f'  <mcp_resources count="{len(resources)}">')
    for r in resources:
        xml_parts.append(f'    <resource uri="{_xe(r["uri"])}" mime="{_xe(r["mimeType"])}">{_xe(r["name"])}</resource>')
    xml_parts.append("  </mcp_resources>")
    xml_parts.append(f'  <mcp_prompts count="{len(prompts)}">')
    for p in prompts:
        xml_parts.append(f'    <prompt name="{_xe(p["name"])}">{_xe(p["description"])}</prompt>')
    xml_parts.append("  </mcp_prompts>")
    xml_parts.append(f"  <antigravity_mcp_configs>{_xe(json.dumps(mcp_cfgs))}</antigravity_mcp_configs>")
    xml_parts.append(f"  <antigravity_mcp_http_source>{_xe(antigravity_mcp_py)}</antigravity_mcp_http_source>")
    xml_parts.append(f"  <embedded_v20b_apex_complete>{_xe(v20b_xml)}</embedded_v20b_apex_complete>")
    xml_parts.append("</omniverse_v21b_supreme_mcp_prompt>")
    mega_xml = "\n".join(xml_parts)
    ET.fromstring(mega_xml)

    # Assert strictly exceeds V20B
    assert len(mega_md.encode("utf-8")) > len(v20b_md.encode("utf-8")), "V21B MD must exceed V20B MD"
    assert len(mega_xml.encode("utf-8")) > len(v20b_xml.encode("utf-8")), "V21B XML must exceed V20B XML"

    prompts_dir = REPO_ROOT / "prompts"
    prompts_dir.mkdir(parents=True, exist_ok=True)
    outputs = {
        prompts_dir / "THE_CLEAN_PORTABLE_V21B_SUPREME_MCP_PROMPT.md": portable_text,
        prompts_dir / "OMNIVERSE_V21B_SUPREME_MCP_PROMPT.md": mega_md,
        prompts_dir / "OMNIVERSE_V21B_SUPREME_MCP_PROMPT.xml": mega_xml,
        REPO_ROOT / "THE_SUPREME_V21B_MCP_ANTIGRAVITY_MASTER_PROMPT.md": mega_md,
    }
    manifest_files: dict[str, dict[str, object]] = {}
    for path, content in outputs.items():
        raw = content.encode("utf-8")
        path.write_bytes(raw)
        manifest_files[str(path)] = {"bytes": len(raw), "sha256": _sha256(raw)}

    manifest = {
        "version": V21B_VERSION_TAG,
        "generated_at_utc": dt.datetime.now(dt.UTC).isoformat(),
        "v20b_md_bytes": len(v20b_md.encode("utf-8")),
        "v20b_xml_bytes": len(v20b_xml.encode("utf-8")),
        "mcp_tools_count": len(tools),
        "mcp_resources_count": len(resources),
        "mcp_prompts_count": len(prompts),
        "xml_well_formed": True,
        "files": manifest_files,
    }
    manifest_path = prompts_dir / "V21B_SUPREME_MCP_MANIFEST.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return manifest


if __name__ == "__main__":
    man = build_v21b_prompts()
    print(json.dumps(man, indent=2))
