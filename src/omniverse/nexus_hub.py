"""Unified Sovereign Nexus Control Hub uniting all 21+ Consoles, 13+ Prompts, Skills, Agents & MCP."""

from __future__ import annotations

import hashlib
import html
import json
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

from omniverse.build_everything import BuildEverythingOrchestrator
from omniverse.singularity_v5b.planner import SingularityV5BMasterPlanEngine

REPO_ROOT = Path(__file__).resolve().parents[2]
_PROMPT_HASH_CACHE: dict[Path, tuple[int, int, str]] = {}


@dataclass(frozen=True)
class ConsoleRouteSpec:
    """Registered web cockpit or API explorer route."""

    path: str
    title: str
    category: str
    description: str


CONSOLE_ROUTES: tuple[ConsoleRouteSpec, ...] = (
    ConsoleRouteSpec("/nexus", "Sovereign Nexus Switchboard", "CONTROL_PLANE", "Interactive unified switchboard across all consoles, prompts, agents & MCP tools"),
    ConsoleRouteSpec("/tech-empire", "V19B Global Tech Empire, GCC, MNC & Startup OS", "TECH_EMPIRE_OS", "24 Past/Present/Future Flagship Projects, 18 GCC/MNC/Startup Archetypes & 12 Core Tech Engines"),
    ConsoleRouteSpec("/investments", "V18B Global Investments & Fiduciary Capital OS", "INVESTMENTS_OS", "24 Past/Present/Future Assets, 16 Strategies, 12 Risk Models, VaR/Greeks & Paper Rebalance"),
    ConsoleRouteSpec("/hacker-dev", "V17B Supreme Hacker, Developer & Everything OS", "ULTIMATE_HACKER_DEV", "Biggest V17B Prompt (>3.8MB MD / >12.8MB XML), 22 Dev Corpora, 9 Scratch Kernels & 16 Hyper-Pillars"),
    ConsoleRouteSpec("/supreme-meta", "V15B Supreme Meta Prompt & Autonomous Do-Everything OS", "META_OS", "Biggest Supreme Meta Prompt (>3.25MB MD / >10.35MB XML), 15-Crown Lineage & 12-Division Autonomous Orchestrator"),
    ConsoleRouteSpec("/perpetual-ops", "V16B 24/7/365 Perpetual Multi-Layer OS", "PERPETUAL_OS", "12 Architecture Layers (L00..L11), 7 Cadences, WAL Hash Chain, DLQ Recovery & 24/7 Deploy Supervisors"),
    ConsoleRouteSpec("/qa-workflows", "V13B 1,000-QA Bank & 100 Workflows OS", "AUTOMATION", "SQLite FTS5 1,000 Q&As, 100 n8n/DAG Workflows & Do-All-Work Runner"),
    ConsoleRouteSpec("/daily-treasury", "V14B Global Incomes, Outcomes & Daily Treasury OS", "TREASURY", "18 Past/Present/Future Incomes, 18 Outcomes, 74 Mechanisms & Double-Entry Daily Ledger"),
    ConsoleRouteSpec("/trillion-conglomerate", "V12B Trillion Conglomerate & Markets", "CONGLOMERATE", "18 Global Paperwork Instruments, 16 Research Papers & 20 Market Cost/Selling Economics"),
    ConsoleRouteSpec("/it-guardian", "V11B Hacker, IT Industry & World Guardian", "WORLD_GUARDIAN", "AUTHORIZED_DEFENSIVE_AND_CIVIC_ONLY: 20 IT Principal Tracks, 10 World Missions, Merkle SBOM & Aether Radar"),
    ConsoleRouteSpec("/vibe-coding", "V10B Supreme Vibe Coding OS", "VIBE_FACTORY", "12 Archetypes, 8 Engineering Laws, 16 Prompt Modules, AST Vibe Code Auditor & Builder"),
    ConsoleRouteSpec("/university-projects", "V9B Top-100 Universities Business OS", "VENTURE_LAB", "Harvard, MIT, Stanford, Oxford, ETH, Wharton & Top-100 Universities B2B Projects"),
    ConsoleRouteSpec("/market-influence", "V8B Global Influence & Markets OS", "MARKETS_VALUE", "12 Global Influence Levers, 8 Channels, FX/LUT Offer Pricer, Client ROI & DSO Stress-Tester"),
    ConsoleRouteSpec("/agi-asi", "V7B AGI/ASI & JD Skill Forge", "FRONTIER_AGI", "32 Workspace Skills, 60+ MCP Tools, 124 JDs Analyzed & Corrigible ASI"),
    ConsoleRouteSpec("/tycoon-world", "V6B World, Job & Business Tycoon OS", "WORLD_TYCOON", "10 World Domains, 12 Global Hubs, 7 Tycoon Tiers, 100 Careers & Dual-Track Simulator"),
    ConsoleRouteSpec("/polyglot", "Omega Polyglot All-Languages OS", "ENGINEERING", "25 Coding Languages: Go, Rust, C#, VB.NET, MSIL, JScript.NET, TS, WASM, Python, SQL, Perl, Awk, Bash & Offline HDL/QASM"),
    ConsoleRouteSpec("/singularity-v5b", "V5B Singularity Plan War Room", "PLANNING", "12 Execution Phases, 7 Horizons & 13-Crown Lineage"),
    ConsoleRouteSpec("/hacker-codex", "V4B Hacker & Dev Codex", "ENGINEERING", "20 Repos, 44,976 DevUniverse Nodes, 16 Scratch Systems & 4 Prototypes"),
    ConsoleRouteSpec("/omni-stack", "Unified Skills, Agents & MCP Cockpit", "AGENT_OS", "41 Skills, 25 AgentOS, 8 Swarm & 91 MCP Tools"),
    ConsoleRouteSpec("/omega-infinity", "PROJECT OMEGA ∞ V3B Terminal", "CAREER_WEALTH", "Truth Layer, BBA Audit, 100 Careers, 50 Projects & 30Y Wealth"),
    ConsoleRouteSpec("/money-engine", "Global Money Engine (₹1->₹1L/day)", "FINANCE", "11-Level Daily Net Profit Ladder, FY26-27 India Tax & 24 n8n Workflows"),
    ConsoleRouteSpec("/bba-portfolio", "BBA Interview Portfolio Hub", "CAREER_WEALTH", "12 Excel/PPTX/PDF/SQL Projects & 500+ Company Battle Briefs"),
    ConsoleRouteSpec("/atlas", "OMEGA ATLAS Command Center", "INTELLIGENCE", "Verified SQL, Citation HybridRAG, BrandOps & Durable Agent Kernel"),
    ConsoleRouteSpec("/goals", "OMEGA-GOALS Executive Coach", "CAREER_WEALTH", "30D-30Y Horizons, Bengaluru Job Scout & Weekly Adherence Review"),
    ConsoleRouteSpec("/evals", "100-Case Eval & OWASP Red-Team", "SECURITY", "Safety gates, SQL injection block rate, HITL & crash-recovery checks"),
    ConsoleRouteSpec("/omega", "Omega V100M Singularity Console", "STRATEGY", "Omega-100, Academy-100, 100 Global Problems & Macro Markets"),
    ConsoleRouteSpec("/megacorp", "Megacorp Top-1000 Governance", "STRATEGY", "Top-1,000 companies, Shark Tank scoring & sovereign wealth gate"),
    ConsoleRouteSpec("/cosmos300", "Cosmos-300 Invariant Grid", "SYSTEMS", "300 Cryptographic & Mathematical Kernel Projects across 6 Mastery Tiers"),
    ConsoleRouteSpec("/apex", "Apex Singularity Crown Jewels", "FINANCE", "8 Sovereign Crown Jewels telemetry & low-latency execution"),
    ConsoleRouteSpec("/career", "GODMODE Career OS", "CAREER_WEALTH", "Role analysis, resume bullet tailoring & application tracking"),
    ConsoleRouteSpec("/saas", "Micro-SaaS Factory & Template Store", "REVENUE", "10 Turnkey vertical SaaS apps & 1-click automation templates"),
    ConsoleRouteSpec("/cockpit", "Autonomous Conglomerate Cockpit", "REVENUE", "Dual-core revenue, agency pipeline & treasury overview"),
    ConsoleRouteSpec("/aether-map", "Aether Geospatial Hazard Map", "RESILIENCE", "WGS84 multi-hazard flood, seismic & Sentinel-1 SAR inundation radar"),
    ConsoleRouteSpec("/mesh-monitor", "Planetary PBFT Mesh Monitor", "DISTRIBUTED", "6-Continent Byzantine Fault Tolerant consensus & gossip telemetry"),
    ConsoleRouteSpec("/omnia", "Omnia Nexus Foundry", "ENGINEERING", "Composable foundry pipelines & telemetry"),
    ConsoleRouteSpec("/infisical", "Infisical Secrets, PKI & KMS Vault", "SECURITY", "Self-hosted Infisical Universal Auth, .env hygiene audit & HITL secret mutation gate"),
    ConsoleRouteSpec("/docs", "Interactive Swagger / OpenAPI Docs", "API_SCHEMA", "Complete OpenAPI 3.1 REST endpoints Explorer"),
)


class NexusControlHubEngine:
    """Discovers all Prompt Packs & Consoles, serves safe read APIs, and builds the static hub."""

    def __init__(self, repo_root: Path | None = None) -> None:
        self.repo_root = (repo_root or REPO_ROOT).resolve()

    def _collect_prompt_files(self) -> list[Path]:
        files: list[Path] = []
        files.extend(sorted(self.repo_root.glob("THE_SUPREME_*.md")))
        prompts_dir = self.repo_root / "prompts"
        if prompts_dir.is_dir():
            files.extend(sorted(prompts_dir.glob("*.md")))
            files.extend(sorted(prompts_dir.glob("*.xml")))
        return [f for f in files if f.is_file()]

    def discover_prompts(self) -> list[dict[str, Any]]:
        """Enumerate all compiled Markdown & XML Master Prompts cleanly."""
        entries: list[dict[str, Any]] = []
        for path in self._collect_prompt_files():
            resolved = path.resolve()
            st = resolved.stat()
            cached = _PROMPT_HASH_CACHE.get(resolved)
            if cached is not None and cached[0] == st.st_mtime_ns and cached[1] == st.st_size:
                digest = cached[2]
            else:
                with resolved.open("rb") as fh:
                    digest = hashlib.file_digest(fh, "sha256").hexdigest()
                _PROMPT_HASH_CACHE[resolved] = (st.st_mtime_ns, st.st_size, digest)
            entries.append(
                {
                    "filename": path.name,
                    "rel_path": path.relative_to(self.repo_root).as_posix(),
                    "format": "xml" if path.suffix.lower() == ".xml" else "markdown",
                    "byte_count": st.st_size,
                    "sha256": digest,
                }
            )
        entries.sort(key=lambda item: (-item["byte_count"], item["filename"]))
        return entries

    def read_prompt_pack(self, filename: str, *, include_body: bool = False) -> dict[str, Any]:
        """Safely inspect or retrieve one whitelisted prompt pack (prevents path traversal)."""
        if "/" in filename or "\\" in filename or ".." in filename:
            raise ValueError("Invalid prompt filename")
        allowed = {f.name: f for f in self._collect_prompt_files()}
        target = allowed.get(filename)
        if target is None:
            raise FileNotFoundError(f"Unknown prompt file: {filename}")
        raw = target.read_text(encoding="utf-8", errors="replace")
        res: dict[str, Any] = {
            "filename": target.name,
            "rel_path": target.relative_to(self.repo_root).as_posix(),
            "format": "xml" if target.suffix.lower() == ".xml" else "markdown",
            "byte_count": len(target.read_bytes()),
            "sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
        }
        if include_body:
            res["content"] = raw
        return res

    def get_overview(self) -> dict[str, Any]:
        """Return unified census across Consoles, Prompts, Skills, Agents, MCP & Settled Cash."""
        plan = SingularityV5BMasterPlanEngine(repo_root=self.repo_root).generate_master_plan()
        prompts = self.discover_prompts()
        totals = dict(plan["totals"])
        totals["consoles_count"] = len(CONSOLE_ROUTES)
        totals["prompt_packs_count"] = len(prompts)
        totals["total_prompt_bytes"] = sum(p["byte_count"] for p in prompts)

        sa = plan["security_and_accounting"]
        toolchains = BuildEverythingOrchestrator(repo_root=self.repo_root).inspect_toolchain_artifacts()
        return {
            "status": "NEXUS_CONTROL_HUB_READY",
            "generated_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "totals": totals,
            "settled_vs_pipeline_enforced": sa["settled_vs_pipeline_enforced"],
            "security_and_accounting": sa,
            "toolchains": toolchains,
            "consoles": [asdict(c) for c in CONSOLE_ROUTES],
            "prompt_packs": prompts,
        }

    def build_everything(self, output_dir: Path | str = "dist/omniverse_unified_hub") -> dict[str, Any]:
        """Materialize static + interactive Sovereign Nexus Hub bundle & SHA-256 manifest."""
        out = Path(output_dir)
        out.mkdir(parents=True, exist_ok=True)
        ov = self.get_overview()

        html_path = out / "index.html"
        html_path.write_text(render_nexus_html(repo_root=self.repo_root, overview=ov), encoding="utf-8")

        cat_path = out / "nexus_catalog.json"
        cat_path.write_text(json.dumps(ov, indent=2), encoding="utf-8")

        t = ov["totals"]
        manifest = {
            "status": "NEXUS_BUILD_EVERYTHING_COMPLETE",
            "generated_at_utc": ov["generated_at_utc"],
            "output_dir": str(out),
            "index_html": str(html_path),
            "catalog_json": str(cat_path),
            "consoles_count": t["consoles_count"],
            "prompt_packs_count": t["prompt_packs_count"],
            "skills_count": t["skills_count"],
            "mcp_tools_count": t["mcp_tools_count"],
            "totals": t,
        }
        manifest["manifest_sha256"] = hashlib.sha256(
            json.dumps(manifest, sort_keys=True).encode("utf-8")
        ).hexdigest()
        man_path = out / "NEXUS_MANIFEST.json"
        man_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        return manifest


def render_nexus_html(
    repo_root: Path | None = None,
    *,
    overview: dict[str, Any] | None = None,
) -> str:
    """Render self-contained interactive Sovereign Nexus HTML Switchboard (CSP-compliant)."""
    ov = overview if overview is not None else NexusControlHubEngine(repo_root=repo_root).get_overview()
    t = ov["totals"]
    sa = ov["security_and_accounting"]

    console_cards = "".join(
        f"<a class='card link-card' href='{html.escape(c['path'])}'>"
        f"<div class='badge'>{html.escape(c['category'])}</div>"
        f"<div class='title'>{html.escape(c['title'])}</div>"
        f"<div class='desc'>{html.escape(c['description'])}</div>"
        f"<div class='path'>{html.escape(c['path'])}</div></a>"
        for c in ov["consoles"]
    )
    prompt_rows = "".join(
        f"<tr><td><code>{html.escape(p['rel_path'])}</code></td>"
        f"<td><code>{html.escape(p['format'].upper())}</code></td>"
        f"<td>{p['byte_count']:,} B</td>"
        f"<td><button class='btn' onclick=\"inspectPrompt('{html.escape(p['filename'])}')\">Preview</button></td></tr>"
        for p in ov["prompt_packs"][:16]
    )

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>OMNIVERSE SOVEREIGN NEXUS // ALL CONSOLES, PROMPTS, AGENTS &amp; MCP</title>
<style>
  body {{ font-family: ui-monospace, Consolas, monospace; background: #05080f; color: #e2e8f0; margin: 0; padding: 24px; }}
  h1, h2 {{ color: #38bdf8; margin-top: 28px; }}
  .kpi-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(175px, 1fr)); gap: 12px; margin: 16px 0; }}
  .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 12px; }}
  .card {{ background: #0d1424; border: 1px solid #1e293b; border-radius: 8px; padding: 14px; text-decoration: none; color: inherit; display: block; }}
  .link-card:hover {{ border-color: #38bdf8; }}
  .val {{ font-size: 24px; font-weight: 700; color: #34d399; margin-top: 6px; }}
  .badge {{ font-size: 11px; color: #facc15; letter-spacing: 0.06em; }}
  .title {{ font-size: 15px; font-weight: 700; color: #f8fafc; margin: 6px 0; }}
  .desc {{ font-size: 12px; color: #94a3b8; line-height: 1.4; }}
  .path {{ font-size: 12px; color: #38bdf8; margin-top: 8px; }}
  .panel {{ background: #0d1424; border: 1px solid #1e293b; border-radius: 8px; padding: 16px; margin-top: 12px; }}
  .row {{ display: flex; flex-wrap: wrap; gap: 10px; align-items: center; margin-bottom: 10px; }}
  input, select {{ background: #060a14; color: #f8fafc; border: 1px solid #334155; padding: 8px; border-radius: 6px; font-family: inherit; }}
  .btn {{ background: #0284c7; color: #fff; border: none; border-radius: 6px; padding: 8px 12px; cursor: pointer; font-family: inherit; font-weight: 700; }}
  .btn:hover {{ background: #0369a1; }}
  pre {{ background: #060a14; border: 1px solid #1e293b; border-radius: 6px; padding: 12px; overflow: auto; max-height: 280px; font-size: 12px; }}
  table {{ width: 100%; border-collapse: collapse; margin-top: 8px; }}
  th, td {{ border: 1px solid #1e293b; padding: 8px; text-align: left; font-size: 12.5px; }}
  th {{ background: #111827; color: #38bdf8; }}
</style>
</head>
<body>
  <h1>CASHFLOW INFINITY: OMNIVERSE SOVEREIGN NEXUS SWITCHBOARD</h1>
  <p>Unified Live Switchboard · Settled Collected Revenue: <strong>INR {sa['reconciled_collected_revenue_inr']:,.2f}</strong> · Open Pipeline: <strong>INR {sa['pipeline_value_inr']:,.2f}</strong> · Guardrail: <strong>{html.escape(sa['ethical_guardrail'])}</strong></p>
  <div class="kpi-grid">
    <div class="card"><div>Web Consoles</div><div class="val">{t['consoles_count']}</div></div>
    <div class="card"><div>Master Prompts</div><div class="val">{t['prompt_packs_count']}</div></div>
    <div class="card"><div>Workspace Skills</div><div class="val">{t['skills_count']}</div></div>
    <div class="card"><div>AgentOS + Swarm</div><div class="val">{t['agent_os_count']}+{t['swarm_fleet_count']}</div></div>
    <div class="card"><div>MCP Tools</div><div class="val">{t['mcp_tools_count']}</div></div>
    <div class="card"><div>DevUniverse Nodes</div><div class="val">{t['dev_universe_resources']:,}</div></div>
  </div>

  <h2>Interactive Live Workbench</h2>
  <div class="grid">
    <div class="panel">
      <div class="title">1. ₹1/day -> ₹1,00,000/day Profit Ladder</div>
      <div class="row">
        <input id="gm-price" type="number" value="15000" placeholder="Price INR"/>
        <input id="gm-cost" type="number" value="2500" placeholder="Var Cost INR"/>
        <button class="btn" onclick="solveLadder()">Solve 11 Rungs</button>
      </div>
      <pre id="gm-out">Click Solve 11 Rungs...</pre>
    </div>
    <div class="panel">
      <div class="title">2. DevUniverse 44,976-Node FTS5 Search</div>
      <div class="row">
        <input id="du-q" type="text" value="compiler" placeholder="Search systems, APIs..."/>
        <button class="btn" onclick="searchDev()">Search Nodes</button>
      </div>
      <pre id="du-out">Click Search Nodes...</pre>
    </div>
    <div class="panel">
      <div class="title">3. Execute Any of 25 OmegaAgentOS Roles</div>
      <div class="row">
        <input id="ag-role" type="text" value="Chief Intelligence Agent"/>
        <input id="ag-prompt" type="text" value="Verify settled revenue vs pipeline invariants"/>
        <button class="btn" onclick="runAgent()">Dispatch Agent</button>
      </div>
      <pre id="ag-out">Click Dispatch Agent...</pre>
    </div>
    <div class="panel">
      <div class="title">4. Execute Any of {t['mcp_tools_count']} MCP Tools</div>
      <div class="row">
        <input id="mcp-name" type="text" value="singularity_v5b_plan"/>
        <button class="btn" onclick="callMcp()">Invoke MCP Tool</button>
      </div>
      <pre id="mcp-out">Click Invoke MCP Tool...</pre>
    </div>
    <div class="panel">
      <div class="title">5. Master Build-Everything &amp; Built Native/Package Toolchains</div>
      <div class="desc">Rust (.rlib/.s) · Go/C#/VB/MSIL/JScript.NET · TS/WASM · Python Wheels (.whl) · Vite Dist · 21-Stage Orchestrator</div>
      <div class="row" style="margin-top:8px;">
        <button class="btn" onclick="triggerBuildAll()">Trigger Master Build-All</button>
      </div>
      <pre id="build-out">Toolchain Summary Loaded...</pre>
    </div>
  </div>

  <h2>Built Native &amp; Package Toolchains</h2>
  <table><thead><tr><th>Layer</th><th>Artifact</th><th>Exists</th><th>Bytes</th></tr></thead><tbody>{"".join(
      f"<tr><td><code>{html.escape(grp)}</code></td><td><code>{html.escape(rel)}</code></td>"
      f"<td>{'YES' if info['exists'] else 'NO'}</td><td>{info['bytes']:,}</td></tr>"
      for grp, items in ov["toolchains"].items()
      for rel, info in items.items()
  )}</tbody></table>

  <h2>All {t['consoles_count']} Mission Control Web Consoles</h2>
  <div class="grid">{console_cards}</div>

  <h2>Compiled Supreme Master Prompts ({t['prompt_packs_count']} Files)</h2>
  <table><thead><tr><th>File</th><th>Format</th><th>Size</th><th>Action</th></tr></thead><tbody>{prompt_rows}</tbody></table>
  <pre id="prompt-preview">Select any prompt row above to inspect its header...</pre>

<script>
async function solveLadder() {{
  const p = document.getElementById('gm-price').value;
  const c = document.getElementById('gm-cost').value;
  const r = await fetch(`/api/v1/money-engine/ladder?selling_price_inr=${{p}}&variable_cost_inr=${{c}}`);
  document.getElementById('gm-out').textContent = JSON.stringify(await r.json(), null, 2);
}}
async function searchDev() {{
  const q = encodeURIComponent(document.getElementById('du-q').value);
  const r = await fetch(`/api/v1/atlas/fabric/dev-universe?query=${{q}}&limit=5`);
  document.getElementById('du-out').textContent = JSON.stringify(await r.json(), null, 2);
}}
async function runAgent() {{
  const role_name = document.getElementById('ag-role').value;
  const prompt = document.getElementById('ag-prompt').value;
  const r = await fetch('/api/v1/omni-stack/agent-execute', {{
    method: 'POST', headers: {{'Content-Type': 'application/json'}},
    body: JSON.stringify({{role_name, prompt, requested_tool: 'omniverse_ledger_read'}})
  }});
  document.getElementById('ag-out').textContent = JSON.stringify(await r.json(), null, 2);
}}
async function callMcp() {{
  const tool_name = document.getElementById('mcp-name').value;
  const r = await fetch('/api/v1/omni-stack/mcp/call', {{
    method: 'POST', headers: {{'Content-Type': 'application/json'}},
    body: JSON.stringify({{tool_name, arguments: {{}}}})
  }});
  document.getElementById('mcp-out').textContent = JSON.stringify(await r.json(), null, 2);
}}
async function inspectPrompt(filename) {{
  const r = await fetch(`/api/v1/nexus/prompts/${{encodeURIComponent(filename)}}?include_body=true`);
  const d = await r.json();
  document.getElementById('prompt-preview').textContent = (d.content || '').slice(0, 4000);
}}
async function triggerBuildAll() {{
  document.getElementById('build-out').textContent = 'Running 12-stage Master Build-All (hermetic safe core)...';
  const r = await fetch('/api/v1/nexus/build-all', {{
    method: 'POST', headers: {{'Content-Type': 'application/json'}},
    body: JSON.stringify({{include_prompts: false, include_heavy: false, include_toolchains: false}})
  }});
  const d = await r.json();
  document.getElementById('build-out').textContent = JSON.stringify({{
    status: d.status,
    stages: `${{d.stages_succeeded}}/${{d.stages_total}}`,
    elapsed_ms: d.elapsed_ms,
    manifest_sha256: d.manifest_sha256,
    accounting: d.accounting
  }}, null, 2);
}}
</script>
</body>
</html>"""
