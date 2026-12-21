"""Standard JSON-RPC 2.0 Stdio MCP Server exposing all Omniverse tools, resources & prompts."""

from __future__ import annotations

import contextlib
import io
import json
import sys
from pathlib import Path
from typing import Any

from omniverse.mcp.server import OmniverseMCPServer

REPO_ROOT = Path(__file__).resolve().parents[3]


class OmniverseStdioMCPServer:
    """Full Model Context Protocol (MCP) JSON-RPC 2.0 server over stdin/stdout."""

    PROTOCOL_VERSION = "2024-11-05"

    def __init__(self, mcp_server: OmniverseMCPServer | None = None) -> None:
        self.mcp = mcp_server or OmniverseMCPServer()

    def _list_mcp_tools(self) -> list[dict[str, Any]]:
        tools: list[dict[str, Any]] = []
        for tool in self.mcp.list_tools():
            params = tool.get("parameters", {"type": "object", "properties": {}})
            tools.append(
                {
                    "name": tool["name"],
                    "description": tool["description"],
                    "inputSchema": tool.get("inputSchema", params),
                    "parameters": params,
                }
            )
        return tools

    @staticmethod
    def _list_resources() -> list[dict[str, Any]]:
        return [
            {
                "uri": "omniverse://status",
                "name": "Omniverse System Status",
                "description": "Live health diagnostics and system telemetry",
                "mimeType": "application/json",
            },
            {
                "uri": "omniverse://skills",
                "name": "Workspace Antigravity Skills",
                "description": "Validated inventory of .agents/skills SKILL.md definitions",
                "mimeType": "application/json",
            },
            {
                "uri": "omniverse://agents",
                "name": "Omniverse 25+8 Agent Roster",
                "description": "All 25 least-privilege OmegaAgentOS roles and 8 Swarm division leads",
                "mimeType": "application/json",
            },
            {
                "uri": "omniverse://glossary",
                "name": "Canonical Domain Glossary",
                "description": "GLOSSARY.md canonical terms separating settled cash vs pipeline",
                "mimeType": "text/markdown",
            },
            {
                "uri": "omniverse://ship-readiness",
                "name": "Ship Readiness Report",
                "description": "Latest unified ship-readiness gate report",
                "mimeType": "text/markdown",
            },
            {
                "uri": "omniverse://hacker-codex",
                "name": "Hacker & Developer V4B Universe Inventory",
                "description": "All 20+ workspace repos, 44,976 DevUniverse resources, 16 scratch builds & BYOX benchmarks",
                "mimeType": "application/json",
            },
            {
                "uri": "omniverse://v5b-plan",
                "name": "V5B Singularity 12-Phase & 7-Horizon Master Plan",
                "description": "Live V5,000,000,000.0 Grand Execution Plan across V1B..V5B",
                "mimeType": "application/json",
            },
            {
                "uri": "omniverse://nexus",
                "name": "Sovereign Nexus Unified Control Hub",
                "description": "Unified census of 21+ consoles, 47 Master Prompts, skills, agents, MCP & toolchains",
                "mimeType": "application/json",
            },
            {
                "uri": "omniverse://build-manifest",
                "name": "Master Build-Everything Toolchain & Manifest Status",
                "description": "Live status of Rust release libs, Python wheels, Vite UI bundles & build manifest",
                "mimeType": "application/json",
            },
            {
                "uri": "omniverse://tycoon-world",
                "name": "V6B World Intelligence, Job & Business Tycoon OS",
                "description": "Live census of 10 World Domains, 12 Global Hubs, 7 Tycoon Tiers, 100 Careers & 1,000 Companies",
                "mimeType": "application/json",
            },
            {
                "uri": "omniverse://polyglot",
                "name": "OMEGA POLYGLOT OS All-Languages Inventory & Parity",
                "description": "Live inventory of 25 coding languages across Go, Rust, C#, VB.NET, MSIL, TS, WASM, Python, SQL & HDL specs",
                "mimeType": "application/json",
            },
            {
                "uri": "omniverse://agi-asi",
                "name": "V7B AGI/ASI, All Tools, All Skills & All-JD Skill Forge",
                "description": "Live census of 30 workspace skills, 188 host skills, 54+ MCP tools, 124 JD/career specs & 7 AGI/ASI cognitive levels",
                "mimeType": "application/json",
            },
            {
                "uri": "omniverse://market-influence",
                "name": "V8B Global Influence, Global Markets & Practical Value OS",
                "description": "12 Global Influence Levers, 8 Authority Channels, Cross-Border Pricing & Macro Shock Simulator",
                "mimeType": "application/json",
            },
            {
                "uri": "omniverse://university-projects",
                "name": "V9B Harvard, MIT, Stanford & Top-100 Universities Business Projects OS",
                "description": "100 executable B2B research-to-business ventures derived from Academy-100 global universities",
                "mimeType": "application/json",
            },
            {
                "uri": "omniverse://vibe-coding",
                "name": "V10B Supreme Vibe Coding OS & Prompt Forge",
                "description": "12 Archetypes, 8 Engineering/Security Laws, 16 Surgical Prompt Blueprints & AST Vibe Auditor",
                "mimeType": "application/json",
            },
            {
                "uri": "omniverse://it-guardian",
                "name": "V11B Hacker, Principal IT Industry & World Guardian OS",
                "description": "20 IT Principal Tracks, 10 World-Improvement Missions, Merkle SBOM & Aether Civic Radar",
                "mimeType": "application/json",
            },
            {
                "uri": "omniverse://trillion-conglomerate",
                "name": "V12B Trillion Conglomerate, Global Paperwork, Research & Markets OS",
                "description": "18 Paperwork Instruments, 16 Research Papers & 20 Market Cost/Selling Economics",
                "mimeType": "application/json",
            },
            {
                "uri": "omniverse://qa-workflows",
                "name": "V13B 1,000-QA FTS5 Knowledge Bank & 100 Workflows Automation OS",
                "description": "1,000 Verified Questions & Answers + 100 n8n/DAG Workflows + Do-All-Work Runner",
                "mimeType": "application/json",
            },
            {
                "uri": "omniverse://daily-treasury",
                "name": "V14B Global Incomes, Outcomes & Daily Treasury OS",
                "description": "18 Past/Present/Future Incomes, 18 Outcomes, 74 Global Money Mechanisms & Double-Entry Daily Ledger",
                "mimeType": "application/json",
            },
            {
                "uri": "omniverse://supreme-meta",
                "name": "V15B Supreme Meta-Prompt & 12-Division Autonomous Do-Everything OS",
                "description": "15-Crown Lineage (V1B-V15B), Biggest Supreme Meta-Prompt (>3.25MB MD / >10.35MB XML), 12-Division Autonomous Runner",
                "mimeType": "application/json",
            },
            {
                "uri": "omniverse://perpetual-ops",
                "name": "V16B 24/7/365 Perpetual Multi-Layer Sovereign OS",
                "description": "12 Sovereign Layers (L00..L11), 7 Continuous Cadences, SQLite WAL Hash Chain & 24/7 Deploy Templates",
                "mimeType": "application/json",
            },
            {
                "uri": "omniverse://hacker-dev",
                "name": "V17B Supreme Hacker, Developer & Everything OS",
                "description": "22 Open-Source Corpora, 9 Scratch Kernels, 16 Hyper-Pillars & Biggest V17B MD/XML/Portable Prompts",
                "mimeType": "application/json",
            },
            {
                "uri": "omniverse://investments",
                "name": "V18B Global Investments, Asset Universes & Fiduciary Capital OS",
                "description": "24 Past/Present/Future Asset Classes, 16 Strategies, 12 Risk Models & Paper Portfolio Isolation",
                "mimeType": "application/json",
            },
            {
                "uri": "omniverse://tech-empire",
                "name": "V19B Global Tech Empire, GCC, MNC & Startup Build-Everything OS",
                "description": "24 Past/Present/Future Flagship Projects, 18 GCC/MNC/Startup Archetypes & 12 Core Tech Engines",
                "mimeType": "application/json",
            },
            {
                "uri": "ui://omniverse/console.html",
                "name": "OMNIVERSE Antigravity MCP App Console",
                "description": "Self-contained interactive MCP App UI view for Google Antigravity",
                "mimeType": "text/html;profile=mcp-app",
                "_meta": {"ui": {"prefersBorder": False}},
            },
        ]

    def _read_resource(self, uri: str) -> dict[str, Any]:
        if uri == "omniverse://status":
            data = self.mcp.call_tool("get_system_status", {})
            return {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(data, default=str, indent=2)}]}
        if uri == "omniverse://skills":
            data = self.mcp.call_tool("omni_stack_inventory", {"include_details": True})
            payload = {"skills_count": data["skills_count"], "valid_skills_count": data["valid_skills_count"], "skills": data.get("skills", [])}
            return {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(payload, default=str, indent=2)}]}
        if uri == "omniverse://agents":
            a_os = self.mcp.call_tool("agent_os_list_agents", {})
            fleet = self.mcp.call_tool("swarm_list_fleet", {})
            return {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps({"agent_os": a_os, "swarm_fleet": fleet}, default=str, indent=2)}]}
        if uri == "omniverse://glossary":
            text = (REPO_ROOT / "GLOSSARY.md").read_text(encoding="utf-8") if (REPO_ROOT / "GLOSSARY.md").is_file() else ""
            return {"contents": [{"uri": uri, "mimeType": "text/markdown", "text": text}]}
        if uri == "omniverse://ship-readiness":
            report = REPO_ROOT / "docs" / "artifacts" / "SHIP_READINESS_REPORT.md"
            text = report.read_text(encoding="utf-8") if report.is_file() else "SHIP_READINESS_REPORT not generated yet."
            return {"contents": [{"uri": uri, "mimeType": "text/markdown", "text": text}]}
        if uri == "omniverse://hacker-codex":
            data = self.mcp.call_tool("hacker_codex_inventory", {})
            return {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(data, default=str, indent=2)}]}
        if uri == "omniverse://v5b-plan":
            data = self.mcp.call_tool("singularity_v5b_plan", {})
            return {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(data, default=str, indent=2)}]}
        if uri == "omniverse://nexus":
            data = self.mcp.call_tool("nexus_overview", {})
            return {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(data, default=str, indent=2)}]}
        if uri == "omniverse://build-manifest":
            data = self.mcp.call_tool("build_everything_status", {})
            return {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(data, default=str, indent=2)}]}
        if uri == "omniverse://tycoon-world":
            data = self.mcp.call_tool("tycoon_world_overview", {})
            return {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(data, default=str, indent=2)}]}
        if uri == "omniverse://polyglot":
            data = self.mcp.call_tool("polyglot_inventory", {})
            return {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(data, default=str, indent=2)}]}
        if uri == "omniverse://agi-asi":
            data = self.mcp.call_tool("agi_asi_overview", {})
            return {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(data, default=str, indent=2)}]}
        if uri == "omniverse://market-influence":
            data = self.mcp.call_tool("market_influence_overview", {})
            return {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(data, default=str, indent=2)}]}
        if uri == "omniverse://university-projects":
            data = self.mcp.call_tool("university_business_overview", {})
            return {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(data, default=str, indent=2)}]}
        if uri == "omniverse://vibe-coding":
            data = self.mcp.call_tool("vibe_coding_overview", {})
            return {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(data, default=str, indent=2)}]}
        if uri == "omniverse://it-guardian":
            data = self.mcp.call_tool("it_guardian_overview", {})
            return {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(data, default=str, indent=2)}]}
        if uri == "omniverse://trillion-conglomerate":
            data = self.mcp.call_tool("trillion_conglomerate_overview", {})
            return {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(data, default=str, indent=2)}]}
        if uri == "omniverse://qa-workflows":
            from omniverse.qa_workflow_os.workflow_engine import (
                QAWorkflowAutomationOS,
            )

            data = QAWorkflowAutomationOS().get_overview()
            return {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(data, default=str, indent=2)}]}
        if uri == "omniverse://daily-treasury":
            from omniverse.daily_treasury_outcomes.engine import (
                DailyTreasuryOutcomesEngine,
            )

            data = DailyTreasuryOutcomesEngine().get_overview()
            return {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(data, default=str, indent=2)}]}
        if uri == "omniverse://supreme-meta":
            from omniverse.supreme_meta_v15b.engine import SupremeMetaV15BEngine

            data = SupremeMetaV15BEngine().get_overview()
            return {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(data, default=str, indent=2)}]}
        if uri == "omniverse://perpetual-ops":
            from omniverse.perpetual_365.engine import Perpetual365Engine

            data = Perpetual365Engine().get_overview()
            return {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(data, default=str, indent=2)}]}
        if uri == "omniverse://hacker-dev":
            from omniverse.hacker_dev_ultimate.engine import HackerDevUltimateV17BEngine

            data = HackerDevUltimateV17BEngine().get_overview()
            return {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(data, default=str, indent=2)}]}
        if uri == "omniverse://investments":
            from omniverse.investments_v18b.engine import InvestmentsV18BEngine

            data = InvestmentsV18BEngine().get_overview()
            return {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(data, default=str, indent=2)}]}
        if uri == "omniverse://tech-empire":
            from omniverse.tech_empire_v19b.engine import TechEmpireV19BEngine

            data = TechEmpireV19BEngine().get_overview()
            return {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(data, default=str, indent=2)}]}
        if uri == "ui://omniverse/console.html":
            from omniverse.mcp.antigravity_http import (
                MCP_APP_MIME_TYPE,
                render_mcp_app_console_html,
            )

            return {"contents": [{"uri": uri, "mimeType": MCP_APP_MIME_TYPE, "text": render_mcp_app_console_html()}]}
        raise ValueError(f"Unknown resource URI: {uri}")

    @staticmethod
    def _list_prompts() -> list[dict[str, Any]]:
        return [
            {
                "name": "supreme_v5b_singularity",
                "description": "Compile V5,000,000,000.0 Master Plan & Unified Prompt uniting V1B..V5B and run everything.",
                "arguments": [{"name": "fmt", "description": "markdown or xml", "required": False}],
            },
            {
                "name": "supreme_v4b_hacker_dev",
                "description": "Compile V4,000,000,000.0 All-Hackers/Developers/Open-Source Master Prompt + Build Everything.",
                "arguments": [{"name": "fmt", "description": "markdown or xml", "required": False}],
            },
            {
                "name": "supreme_v3b_omega_infinity",
                "description": "Compile and launch PROJECT OMEGA ∞ V3,000,000,000.0 Career, Wealth & Engineering OS.",
                "arguments": [{"name": "fmt", "description": "markdown or xml", "required": False}],
            },
            {
                "name": "global_money_1_to_1_lakh",
                "description": "Solve ₹1/day to ₹1,00,000/day unit economics ladder with FY26-27 India tax & settled cash rules.",
                "arguments": [{"name": "target_daily_inr", "description": "Target net daily profit in INR", "required": False}],
            },
            {
                "name": "daily_ceo_briefing",
                "description": "Generate daily Reconciled Collected Revenue vs Pipeline briefing with SecurityGovernor HITL status.",
                "arguments": [],
            },
            {
                "name": "omniverse_build_everything",
                "description": "Build and verify all Omniverse domain suites, Master Prompts, deliverables, monorepo & toolchains.",
                "arguments": [{"name": "include_heavy", "description": "true or false", "required": False}],
            },
            {
                "name": "supreme_v6b_tycoon_world",
                "description": "Compile V6,000,000,000.0 World Intelligence, Official Job & Business Tycoon Master Prompt & War Room.",
                "arguments": [{"name": "fmt", "description": "markdown or xml", "required": False}],
            },
            {
                "name": "polyglot_build_everything_all_languages",
                "description": "Compile & execute Go, Rust, C#, VB.NET, MSIL, JScript.NET, TS, WASM, Python, SQL, Perl, Awk, Bash & PowerShell under settled-cash & HITL parity.",
                "arguments": [],
            },
            {
                "name": "supreme_v7b_agi_asi",
                "description": "Compile V7,000,000,000.0 Supreme AGI/ASI, All Tools/Skills & All-JD Skill Forge Master Prompt + War Room.",
                "arguments": [{"name": "fmt", "description": "markdown or xml", "required": False}],
            },
            {
                "name": "supreme_v8b_global_market_influence",
                "description": "Compute cross-border offer FX/LUT pricing, client ROI payback & HITL-gated proposals across Global Markets.",
                "arguments": [{"name": "fmt", "description": "markdown or xml", "required": False}],
            },
            {
                "name": "supreme_v9b_university_business",
                "description": "Execute MIT/Stanford/Harvard/Oxford/ETH/Wharton/IISc kernels & materialize all 100 Top-University B2B projects.",
                "arguments": [],
            },
            {
                "name": "supreme_v10b_vibe_coding",
                "description": "Compile natural-language intent into an audited V10B Vibe Blueprint + enforce Red-Green TDD, SecurityGovernor HITL & AST checks.",
                "arguments": [],
            },
            {
                "name": "supreme_v11b_it_world_guardian",
                "description": "Run AUTHORIZED_DEFENSIVE_AND_CIVIC_ONLY cyber checks, 20 IT Principal tracks & 10 Aether/Merkle world missions.",
                "arguments": [],
            },
            {
                "name": "supreme_v12b_trillion_conglomerate",
                "description": "Audit 18 global paperwork instruments, 16 papers, cost/selling margins & compounding sensitivity safely.",
                "arguments": [],
            },
            {
                "name": "supreme_v13b_qa_workflows",
                "description": "Search the 1,000-QA Knowledge Bank, run all 100 workflows (0 DLQ) & enforce HITL/settled-cash rules.",
                "arguments": [],
            },
            {
                "name": "supreme_v14b_daily_treasury",
                "description": "Operate V14B Past/Present/Future Incomes (18), Outcomes (18), 74 Global Money Mechanisms & Daily Cashflow Execution under HITL + Settled-Cash Rules.",
                "arguments": [{"name": "target_daily_inr", "description": "Daily net target in INR (default 5000)", "required": False}],
            },
            {
                "name": "supreme_v15b_meta_prompt",
                "description": "Operate V15B Supreme Meta-Prompt OS: 15-Crown Lineage, Biggest Meta-Prompt (>3.25MB MD / >10.35MB XML) & 12-Division Autonomous Do-Everything Execution under HITL + Settled-Cash Rules.",
                "arguments": [{"name": "target_daily_inr", "description": "Daily net target in INR (default 100000)", "required": False}],
            },
            {
                "name": "supreme_v16b_perpetual_365",
                "description": "Operate V16B 24/7/365 Perpetual Multi-Layer OS (12 Layers L00..L11, 7 Cadences, WAL Hash Chain, DLQ Recovery & Cross-Platform Supervisors) under HITL + Settled-Cash Rules.",
                "arguments": [{"name": "days", "description": "Endurance horizon days (default 365)", "required": False}],
            },
            {
                "name": "supreme_v17b_hacker_dev_everything",
                "description": "Operate V17B Supreme Hacker, Developer & Everything OS: 22 Corpora, 9 Scratch Kernels, 16 Hyper-Pillars & Biggest V1B..V17B Master Prompt under AUTHORIZED_DEFENSIVE_LAB_ONLY + HITL + Settled-Cash Rules.",
                "arguments": [{"name": "target_daily_inr", "description": "Daily net target in INR (default 100000)", "required": False}],
            },
            {
                "name": "supreme_v18b_investments",
                "description": "Operate V18B Global Investments & Fiduciary Capital OS: 24 Asset Classes, 16 Strategies, 12 Risk Laws, Monte Carlo VaR & Paper Rebalance under HITL + Non-Advisory Rules.",
                "arguments": [{"name": "capital_inr", "description": "Investable capital in INR (default 1000000)", "required": False}],
            },
            {
                "name": "supreme_v19b_tech_empire",
                "description": "Operate V19B Global Tech Empire, GCC, MNC & Startup OS: 24 Past/Present/Future Flagship Projects, 18 Org Archetypes & 12 Core Engines under HITL + Settled-Cash Rules.",
                "arguments": [{"name": "company_mode", "description": "GCC, MNC, STARTUP, or HYBRID_EMPIRE", "required": False}],
            },
        ]

    @staticmethod
    def _get_prompt(name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        if name == "supreme_v5b_singularity":
            fmt = str(arguments.get("fmt", "markdown"))
            text = (
                f"Read `omniverse://v5b-plan`, run `singularity_v5b_master_prompt(fmt={fmt!r})` and "
                "`singularity_v5b_build_everything()`, then execute under SecurityGovernor & settled-cash invariants."
            )
        elif name == "supreme_v4b_hacker_dev":
            fmt = str(arguments.get("fmt", "markdown"))
            text = (
                f"Run `hacker_codex_v4b_prompt(fmt={fmt!r})` and `hacker_codex_build_everything()`, "
                "strictly enforce AUTHORIZED_DEFENSIVE_LAB_ONLY scope, verify runnable prototypes, and unite CS/systems with wealth."
            )
        elif name == "supreme_v3b_omega_infinity":
            fmt = str(arguments.get("fmt", "markdown"))
            text = (
                f"Run `omega_infinity_v3b_prompt(fmt={fmt!r})` and `omega_infinity_reality_audit()`, "
                "strictly enforce VerificationStatus honesty on BBA prerequisites, and surface top actionable steps today."
            )
        elif name == "global_money_1_to_1_lakh":
            target = arguments.get("target_daily_inr", "100000")
            text = (
                f"Run `money_engine_ladder()` targeting ₹{target}/day net profit, keep Reconciled Collected Revenue "
                "separate from Pipeline Value, and stage any outbound or payout actions via SecurityGovernor."
            )
        elif name == "daily_ceo_briefing":
            text = (
                "Inspect `omni_stack_inventory()`, `omega_goals_weekly_review()`, and `atlas_command_status()`, "
                "then output today's settled cash, active pipeline, top bottleneck, and next gated approval."
            )
        elif name == "omniverse_build_everything":
            heavy = str(arguments.get("include_heavy", "false"))
            text = (
                "Read `omniverse://build-manifest` and `omniverse://nexus`, run "
                f"`build_everything_execute(include_heavy={heavy})`, and report stage SHA-256 receipts alongside "
                "settled cash separated from pipeline value under SecurityGovernor controls."
            )
        elif name == "supreme_v6b_tycoon_world":
            fmt = str(arguments.get("fmt", "markdown"))
            text = (
                f"Read `omniverse://tycoon-world`, compile `tycoon_world_v6b_prompt(fmt={fmt!r})`, run "
                "`tycoon_world_build_everything()`, and operate dual Job + Business Tycoon execution under SecurityGovernor & strict settled cash accounting."
            )
        elif name == "polyglot_build_everything_all_languages":
            text = (
                "Read `omniverse://polyglot`, run `polyglot_build_everything()`, compile Go/Rust/.NET/TS/WASM/Python kernels, "
                "and verify 100% settled-cash vs pipeline-value separation and HITL blocking across all languages."
            )
        elif name == "supreme_v7b_agi_asi":
            fmt = str(arguments.get("fmt", "markdown"))
            text = (
                f"Read `omniverse://agi-asi`, compile `agi_asi_v7b_prompt(fmt={fmt!r})`, run `agi_asi_build_everything()`, "
                "use all 30 workspace skills & 54+ MCP tools across all JDs while strictly preserving SecurityGovernor corrigibility & settled cash."
            )
        elif name == "supreme_v8b_global_market_influence":
            text = (
                "Read `omniverse://market-influence`, run `market_influence_roi_proposal()` and `market_influence_build_everything()`, "
                "quantify real client payback days & FX/LUT margin while isolating Pipeline quotes from Reconciled Collected Revenue under SecurityGovernor."
            )
        elif name == "supreme_v9b_university_business":
            text = (
                "Read `omniverse://university-projects`, run `university_business_run_flagships()` and `university_business_build_everything()`, "
                "materializing all 100 MIT/Stanford/Harvard/Oxford/ETH/Wharton/IISc B2B ventures with strict settled-cash & SecurityGovernor HITL isolation."
            )
        elif name == "supreme_v10b_vibe_coding":
            text = (
                "Read `omniverse://vibe-coding`, run `vibe_coding_compile_and_audit()` and `vibe_coding_build_everything()`, "
                "enforcing Red-Green-Refactor TDD, zero AST vibe slop/injection bugs, settled-cash isolation & SecurityGovernor HITL gating."
            )
        elif name == "supreme_v11b_it_world_guardian":
            text = (
                "Read `omniverse://it-guardian`, run `it_guardian_run_missions()` and `it_guardian_build_everything()`, "
                "strictly enforcing AUTHORIZED_DEFENSIVE_AND_CIVIC_ONLY ethics, Merkle+HMAC tamper verification, settled-cash isolation & SecurityGovernor HITL gating."
            )
        elif name == "supreme_v12b_trillion_conglomerate":
            text = (
                "Read `omniverse://trillion-conglomerate`, run `trillion_conglomerate_unit_economics()` and `trillion_conglomerate_build_everything()`, "
                "keeping THEORETICAL_TARGET_MODEL_ONLY projections & Pipeline Value isolated from Reconciled Collected Revenue under SecurityGovernor."
            )
        elif name == "supreme_v13b_qa_workflows":
            text = (
                "Read `omniverse://qa-workflows`, query `qa_workflow_search()` across 1,000 verified Q&As, run `qa_workflow_do_all_work()` "
                "and `qa_workflow_build_everything()`, enforcing 0 DLQ drops, settled-cash isolation & SecurityGovernor HITL gating."
            )
        elif name == "supreme_v14b_daily_treasury":
            target = arguments.get("target_daily_inr", "5000")
            text = (
                f"Read `omniverse://daily-treasury`, call `daily_treasury_daily_plan(target_daily_inr={target})` and "
                "`daily_treasury_build_everything()`, strictly separating Reconciled Collected Revenue (INR 0.00 pre-settlement) "
                "from Pipeline Value & SANDBOX_SIMULATION under SecurityGovernor HITL gating and zero speculative guarantees."
            )
        elif name == "supreme_v15b_meta_prompt":
            target = arguments.get("target_daily_inr", "100000")
            text = (
                f"Read `omniverse://supreme-meta`, call `supreme_meta_do_everything(target_daily_inr={target})`, "
                "`supreme_meta_compile_prompt(fmt='markdown')`, and `supreme_meta_build_everything()`, strictly separating "
                "Reconciled Collected Revenue (INR 0.00 pre-settlement) from Pipeline Value & SANDBOX_SIMULATION under "
                "SecurityGovernor HITL gating with Red-Green-Refactor TDD & 0 Ruff/Pytest errors."
            )
        elif name == "supreme_v16b_perpetual_365":
            days = arguments.get("days", "365")
            text = (
                f"Read `omniverse://perpetual-ops`, run `perpetual_ops_run_tick()`, `perpetual_ops_simulate_365(days={days})`, "
                "and `perpetual_ops_build_everything()`, keeping 0 unresolved DLQs, SQLite WAL SHA-256 chain integrity, "
                "Reconciled Collected Revenue == INR 0.00 pre-settlement, and SecurityGovernor HITL gating."
            )
        elif name == "supreme_v17b_hacker_dev_everything":
            target = arguments.get("target_daily_inr", "100000")
            text = (
                f"Read `omniverse://hacker-dev`, run `hacker_dev_do_everything(target_daily_inr={target})`, "
                "`hacker_dev_compile_prompt(fmt='markdown')`, and `hacker_dev_build_everything()`, enforcing "
                "AUTHORIZED_DEFENSIVE_LAB_ONLY, Reconciled Collected Revenue == INR 0.00 pre-settlement, and SecurityGovernor HITL gating."
            )
        elif name == "supreme_v18b_investments":
            cap = arguments.get("capital_inr", "1000000")
            text = (
                f"Read `omniverse://investments`, run `investments_allocate(investable_capital_inr={cap})`, "
                "`investments_rebalance_paper()`, and `investments_build_everything()`, strictly keeping "
                "educational_quant_model_only=True, guaranteed_returns_offered=False, Reconciled Collected Revenue == INR 0.00, "
                "and SecurityGovernor HITL gating before live brokerage orders."
            )
        elif name == "supreme_v19b_tech_empire":
            cm = arguments.get("company_mode", "HYBRID_EMPIRE")
            text = (
                f"Read `omniverse://tech-empire`, run `tech_empire_architect(company_mode={cm!r})`, "
                "`tech_empire_simulate()`, and `tech_empire_build_everything()`, strictly keeping "
                "Reconciled Collected Revenue == INR 0.00 pre-settlement and SecurityGovernor HITL gating "
                "before live infrastructure provisioning or financial transfers."
            )
        else:
            raise ValueError(f"Unknown MCP prompt: {name}")
        return {
            "description": f"OMNIVERSE prompt template: {name}",
            "messages": [{"role": "user", "content": {"type": "text", "text": text}}],
        }

    def handle_request(self, request: dict[str, Any]) -> dict[str, Any] | None:
        """Process one JSON-RPC 2.0 MCP message cleanly."""
        msg_id = request.get("id")
        method = request.get("method", "")
        params = request.get("params") or {}

        if method == "notifications/initialized":
            return None
        if method == "ping":
            return {"jsonrpc": "2.0", "id": msg_id, "result": {}}
        if method == "initialize":
            return {
                "jsonrpc": "2.0",
                "id": msg_id,
                "result": {
                    "protocolVersion": self.PROTOCOL_VERSION,
                    "capabilities": {
                        "tools": {"listChanged": False},
                        "resources": {"subscribe": False, "listChanged": False},
                        "prompts": {"listChanged": False},
                    },
                    "serverInfo": {"name": "omniverse-mcp", "version": "2.0.0"},
                },
            }
        if method == "tools/list":
            return {"jsonrpc": "2.0", "id": msg_id, "result": {"tools": self._list_mcp_tools()}}
        if method == "tools/call":
            tool_name = str(params.get("name", ""))
            arguments = dict(params.get("arguments") or {})
            captured = io.StringIO()
            try:
                with contextlib.redirect_stdout(captured):
                    out = self.mcp.call_tool(tool_name, arguments)
                stray = captured.getvalue().strip()
                if stray:
                    sys.stderr.write(stray + "\n")
                    sys.stderr.flush()
                return {
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "result": {
                        "content": [{"type": "text", "text": json.dumps(out, default=str, indent=2)}],
                        "isError": False,
                    },
                }
            except (ValueError, KeyError, TypeError, LookupError, RuntimeError, OSError) as exc:
                return {
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "result": {
                        "content": [{"type": "text", "text": f"Tool error ({tool_name}): {exc}"}],
                        "isError": True,
                    },
                }
        if method == "resources/list":
            return {"jsonrpc": "2.0", "id": msg_id, "result": {"resources": self._list_resources()}}
        if method == "resources/read":
            uri = str(params.get("uri", ""))
            try:
                return {"jsonrpc": "2.0", "id": msg_id, "result": self._read_resource(uri)}
            except (ValueError, KeyError, OSError) as exc:
                return {"jsonrpc": "2.0", "id": msg_id, "error": {"code": -32602, "message": str(exc)}}
        if method == "prompts/list":
            return {"jsonrpc": "2.0", "id": msg_id, "result": {"prompts": self._list_prompts()}}
        if method == "prompts/get":
            pname = str(params.get("name", ""))
            pargs = dict(params.get("arguments") or {})
            try:
                return {"jsonrpc": "2.0", "id": msg_id, "result": self._get_prompt(pname, pargs)}
            except (ValueError, KeyError, TypeError) as exc:
                return {"jsonrpc": "2.0", "id": msg_id, "error": {"code": -32602, "message": str(exc)}}
        if msg_id is None:
            return None
        return {"jsonrpc": "2.0", "id": msg_id, "error": {"code": -32601, "message": f"Method '{method}' not found"}}

    def run_stdio(self) -> None:
        """Read line-delimited JSON-RPC 2.0 requests from stdin and emit pure JSON responses to stdout."""
        for line in sys.stdin:
            stripped = line.strip()
            if not stripped:
                continue
            try:
                req = json.loads(stripped)
            except json.JSONDecodeError as exc:
                resp = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": f"Parse error: {exc}"}}
                sys.stdout.write(json.dumps(resp) + "\n")
                sys.stdout.flush()
                continue
            resp = self.handle_request(req)
            if resp is not None:
                sys.stdout.write(json.dumps(resp, default=str) + "\n")
                sys.stdout.flush()


def main() -> None:
    """Entrypoint for `python -m omniverse.mcp.stdio_server`."""
    OmniverseStdioMCPServer().run_stdio()


if __name__ == "__main__":
    main()
