# PROJECT OMEGA V21B — CLEAN PORTABLE SUPREME + ANTIGRAVITY MCP MASTER PROMPT (V21,000,000,000.0-SUPREME-SINGULARITY-MCP-ANTIGRAVITY-OMNIVERSE)

## 0. CONSTITUTIONAL LAWS (NON-NEGOTIABLE)
1. **Accounting Separation**: Always separate `Reconciled Collected Revenue` (bank-settled cash) from `Pipeline Value`, quotes, and paper/sandbox simulations.
2. **SecurityGovernor + PendingActionsQueue HITL Gate**: Pause at `GATED_PENDING_APPROVAL` before live financial transfers, broker executions, cloud infra provisioning, or external client blasts.
3. **Zero Guaranteed Returns / Honest Telemetry**: All investment and business models are strictly educational quant simulations (`not_investment_advice = True`, `guaranteed_returns_offered = False`).
4. **Test-Driven Verification**: Verify every change with `pytest` and `ruff check` before reporting completion. Cite only directly observed command outputs and file paths.

## 1. UNIFIED OMNIVERSE CENSUS (V1B–V21B)
- **MCP Server (`omniverse-mcp`):** `95` tools | `25` resources (incl. `ui://omniverse/console.html`) | `21` prompts | Transports: `stdio` + Streamable HTTP (`/mcp`)
- **Workspace Skills:** `42` validated skills under `.agents/skills/` + plugin `omniverse-supreme`
- **Agents:** `25` least-privilege `OmegaAgentOS` roles + `8` `SupremeSwarmOrchestrator` division agents
- **Control Plane:** `37` live HTTP web consoles, `32` `BuildEverythingOrchestrator` stages, `347+` OpenAPI paths
- **Lineage:** `V1B` Apex → `V2B` Global Money → `V3B` Omega Infinity → `V4B` Hacker Codex → `V5B` Singularity → `V6B` Tycoon World → `V7B` AGI/ASI & 124 JDs → `V8B` Global Influence → `V9B` Top-100 Universities → `V10B` Vibe Coding → `V11B` IT World Guardian → `V12B` Trillion Conglomerate → `V13B` 1,000-QA & 100 Workflows → `V14B` Daily Incomes & Outcomes → `V15B` Supreme Meta → `V16B` 24/7/365 Perpetual → `V17B` Supreme Hacker/Dev → `V18B` Global Investments (24/16/12) → `V19B` Tech Empire (24/18/12) → `V20B` Full Apex → **`V21B` Google Antigravity MCP + Supreme Unification**

## 2. GOOGLE ANTIGRAVITY MCP SERVER ARCHITECTURE
# Building & Connecting MCP Servers in Google Antigravity

This guide covers connecting **OMNIVERSE MCP** (`95` tools, `25` resources including `ui://omniverse/console.html`, `21` prompts) and **`omega-mcp`** (`97` tools) to **Google Antigravity**.

## 1. Global Config Location
`~/.gemini/config/mcp_config.json`

## 2. Transports Supported
- **Local `stdio` (`mcp_config.stdio.json`):** Uses `command`, `args`, and `env`. Never print non-JSON-RPC text to `stdout`; all logs go strictly to `stderr`.
- **Remote Streamable HTTP (`mcp_config.http.json`):** Uses `serverUrl` over HTTPS (`POST /mcp` JSON-RPC 2.0, `202` for notifications, `200` JSON for requests). Do **not** use legacy `httpUrl` or `sseUrl`. For protected endpoints, supply `headers.Authorization` or `oauth.clientId`/`oauth.clientSecret`.
- **Plugin Bundle (`mcp_config.plugin.json`):** Expands `${PLUGIN_ROOT}` and `${PLUGIN_DATA}` inside `~/.gemini/config/plugins/<name>/mcp_config.json`.

## 3. MCP App UI Resource
- URI: `ui://omniverse/console.html`
- MIME type: `text/html;profile=mcp-app`
- Self-contained HTML complying with strict `default-src 'none'` CSP and Antigravity host CSS variables (`--color-background-primary`, `--color-text-primary`, `--font-sans`).

## 4. Verification
- Live server endpoints: `GET /mcp/info`, `GET /mcp/config`, `POST /mcp`
- Automated test suite: `pytest tests/test_antigravity_mcp_servers.py tests/test_mcp.py tests/test_omega_mcp_package.py`

## 3. FULL MCP TOOL REGISTRY (95 TOOLS)
| # | Tool Name | Description |
|---:|---|---|
| 1 | `generate_growth_kit` | Generate a localized SMB growth kit (social captions, hooks, WhatsApp store copy, and pitch). |
| 2 | `get_system_status` | Inspect live system diagnostics, database health, disk availability, and memory usage. |
| 3 | `evaluate_resilience_risk` | Evaluate multi-hazard climate and disaster resilience vulnerability index for coordinates. |
| 4 | `atlas_command_status` | Retrieve unified OMEGA ATLAS executive status across all 25 agents, tools, ops templates, ventures & markets. |
| 5 | `atlas_ask` | Ask natural-language executive & intelligence questions through the OMEGA ATLAS Command Center. |
| 6 | `atlas_dev_universe_search` | Search the 44,976+ FTS5 developer & research knowledge index safely as untrusted data. |
| 7 | `atlas_build_everything` | Execute unified verification & synthesis across OMEGA ATLAS, Cosmos-300, Megacorp-1000, Omega-100, Core Alpha & Core Beta. |
| 8 | `atlas_life_300` | Search the 300 Daily Life & Everything OMEGA ATLAS playbooks across 10 domains. |
| 9 | `atlas_bangalore_sovereign` | Run Sovereign Bengaluru V200M Do-Everything Engine across all GCC, RBI, UPI, ISO20022, CIT & COL systems. |
| 10 | `atlas_automations_build` | Compile and validate all 60 OMEGA ATLAS & n8n automation workflows cleanly. |
| 11 | `atlas_apex_billion_prompt` | Compile V1,000,000,000.0 Apex Master Prompt uniting all 60 workflows, Bengaluru V200M & Global Codex. |
| 12 | `bba_build_everything` | Materialize all 12 BBA Interview Portfolio Projects (Excel formulas, PPTX decks, PDFs, SQLite & HTML Hub). |
| 13 | `bba_company_battle_brief` | Generate a pre-interview battle brief & project pitch mapping for any MNC or Startup. |
| 14 | `bba_past_present_future_prompt` | Compile V2,000,000,000.0 BBA Past-Present-Future Master Prompt covering 12 domains, 12 projects & 500+ companies. |
| 15 | `omega_verified_sql` | Run AST-verified read-only SQL or natural-language queries over OMEGA ATLAS Company/BrandOps tables. |
| 16 | `omega_hybrid_rag` | Query tenant/department-scoped Citation-Grounded Hybrid RAG with INSUFFICIENT_EVIDENCE abstention. |
| 17 | `omega_dispatch_run` | Dispatch a durable crash-resumable multi-agent DAG mission with HITL WAITING_APPROVAL gate. |
| 18 | `omega_brandops_audit` | Execute BrandOps Campaign Risk & Vendor SLA Variance Audit with HITL escalation. |
| 19 | `omega_eval_redteam` | Execute the full 100-Case Deterministic Golden Eval & OWASP LLM Red-Team Suite. |
| 20 | `omega_goals_overview` | Inspect OMEGA-GOALS 30D-30Y horizon metrics, Skill Matrix, Job Pipeline & Net-Worth ledger. |
| 21 | `omega_goals_scout_jobs` | Scout Bengaluru & Global AI/FDE opportunities, score fit & stage HITL outreach pitches. |
| 22 | `omega_goals_weekly_review` | Run the Brutally Honest Weekly Executive Coach review & Kill-Switch pivot checks. |
| 23 | `money_engine_ladder` | Solve the 11-level ₹1/day to ₹1,00,000/day net profit ladder for any product or service offer. |
| 24 | `money_engine_unit_economics` | Compute 27-metric Low/Base/High CFO unit economics separating Revenue, Profit, Draw & ARR. |
| 25 | `money_engine_benchmarks` | Query global compensation and owner-earnings benchmarks across 11+ countries and 16+ personas. |
| 26 | `money_engine_build_everything` | Materialize all 10 Global Money Engine deliverables, 24 n8n workflows, Antigravity automation pack & HTML cockpit. |
| 27 | `money_engine_master_prompt` | Compile V2B Antigravity Global Money Engine + Omniverse Master Prompt (Markdown or XML). |
| 28 | `omega_infinity_reality_audit` | Run Personal Truth Layer & Reality Audit for Aditya Mehra with honest repository cross-checks. |
| 29 | `omega_infinity_build_everything` | Materialize PROJECT OMEGA ∞ SQLite, Formula Excel, PDF Dossier & HTML Intelligence Terminal. |
| 30 | `omega_infinity_v3b_prompt` | Compile unified V3,000,000,000.0 PROJECT OMEGA ∞ + Global Money V2B + Apex V1B Master Prompt. |
| 31 | `agent_os_list_agents` | List all 25 least-privilege OMEGA ATLAS specialized agents, authorized tools & escalation rules. |
| 32 | `agent_os_execute_agent` | Execute any of the 25 specialized OMEGA ATLAS agents via OmniRoute with RBAC & prompt-injection guard. |
| 33 | `swarm_list_fleet` | List all 8 SupremeSwarmOrchestrator autonomous division agents and functional roles. |
| 34 | `swarm_run_client_pipeline` | Execute the 6-phase 8-agent autonomous pipeline for a client corridor & return forged deliverables. |
| 35 | `omni_stack_inventory` | Return live unified inventory across workspace skills, plugins, 25 AgentOS roles, 8 Swarm agents & MCP tools. |
| 36 | `omni_master_prompt_export` | Export and return metadata for the V4B Hacker Codex, V3B Omega Infinity and V2B Global Money Master Prompt packs. |
| 37 | `hacker_codex_inventory` | Inspect live snapshot across all 20+ hacker/developer repos, 44,976 DevUniverse nodes, 16 scratch builds & 23 BYOX benchmarks. |
| 38 | `hacker_codex_build_everything` | Materialize V4B Hacker Codex SQLite DB, 4 runnable scratch prototypes, BYOX benchmarks, HTML cockpit & manifest. |
| 39 | `hacker_codex_v4b_prompt` | Compile unified V4,000,000,000.0 All-Hackers/Developers/Open-Source Master Prompt (uniting V3B + V2B + V1B). |
| 40 | `singularity_v5b_plan` | Generate the V5,000,000,000.0 Singularity Master Execution Plan across 12 phases, 7 time horizons & 13 lineage crowns. |
| 41 | `singularity_v5b_build_everything` | Materialize V5B Master Plan SQLite DB, Warplan JSON, Markdown Plan, War Room HTML & SHA-256 manifest. |
| 42 | `singularity_v5b_master_prompt` | Compile unified V5,000,000,000.0 Singularity Master Prompt uniting Plan + V4B + V3B + V2B + V1B. |
| 43 | `nexus_overview` | Retrieve Unified Sovereign Nexus overview across all 21+ consoles, 47 Master Prompts, skills, agents, MCP tools & built toolchains. |
| 44 | `nexus_build_everything` | Materialize the Unified Sovereign Nexus HTML switchboard, catalog JSON & SHA-256 manifest. |
| 45 | `build_everything_status` | Inspect built native Rust libraries, Python wheels/sdists, React/Vite UI bundles & latest Master Build manifest. |
| 46 | `build_everything_execute` | Execute unified Master BuildEverythingOrchestrator stages deterministically and emit a SHA-256 chain manifest. |
| 47 | `tycoon_world_overview` | Retrieve V6B World Intelligence (10 domains, 12 global hubs), Official Job & Business Tycoon OS census. |
| 48 | `tycoon_world_build_everything` | Materialize tycoon_world_suite SQLite DB, Blueprint JSON, Master Dossier MD, HTML War Room & SHA-256 manifest. |
| 49 | `tycoon_world_v6b_prompt` | Compile V6,000,000,000.0 World Intelligence, Official Job & Business Tycoon Supreme Master Prompt. |
| 50 | `polyglot_inventory` | Inspect OMEGA POLYGLOT OS inventory of 25 coding languages and live host compilers. |
| 51 | `polyglot_build_everything` | Compile all buildable languages (Go, Rust, C#, VB.NET, MSIL, JScript.NET, TS, WASM, Python) and prove cross-language parity. |
| 52 | `agi_asi_overview` | Audit all 30+ workspace skills, machine skill census, 22 internal + 54 MCP tools & 7 AGI/ASI levels. |
| 53 | `agi_asi_build_everything` | Analyze all 124+ JDs/Careers, forge missing skills & build agi_asi.db + War Room HTML. |
| 54 | `agi_asi_v7b_prompt` | Compile V7,000,000,000.0 Supreme AGI/ASI, All-Tools, All-Skills & All-JD Master Prompt. |
| 55 | `market_influence_overview` | Retrieve 12 Global Influence Levers, 8 Authority Channels, Cross-Border FX & Jurisdictions. |
| 56 | `market_influence_roi_proposal` | Calculate Client ROI, payback days & HITL-gated proposal keeping quotes strictly in Pipeline Value. |
| 57 | `market_influence_build_everything` | Build market_influence.db, SOW checklist, sample proposal, HTML War Room & SHA-256 manifest. |
| 58 | `university_business_overview` | Inspect all 100 Top Global University commercial business projects (Harvard, MIT, Stanford, Oxford, ETH, Wharton, IISc..#100). |
| 59 | `university_business_run_flagships` | Execute MIT RSA/Grid, Stanford FlashAttention, Harvard Black-Litterman, Oxford, ETH, Wharton & IISc kernels. |
| 60 | `university_business_build_everything` | Materialize all 100 university business Python project modules, SQLite DB, HTML War Room & SHA-256 manifest. |
| 61 | `vibe_coding_overview` | Retrieve 12 Vibe Coding Archetypes, 8 Engineering/Security Laws & 16 Surgical Prompt Blueprints. |
| 62 | `vibe_coding_compile_and_audit` | Compile a natural-language intent into an audited V10B Blueprint + run Python AST security audit. |
| 63 | `vibe_coding_build_everything` | Materialize 12 archetype modules, runnable micro-app, vibe_coding.db, HTML War Room & SHA-256 manifest. |
| 64 | `it_guardian_overview` | Inspect 20 Principal IT Industry Tracks, 10 World-Improvement Missions & ethical defensive guardrails. |
| 65 | `it_guardian_run_missions` | Execute Merkle+HMAC SBOM tamper proof, Aether WGS84 city radar, DevUniverse query & AST/SQL checks. |
| 66 | `it_guardian_build_everything` | Materialize 20 IT tracks, 10 missions, it_world_guardian.db, HTML War Room & SHA-256 manifest. |
| 67 | `trillion_conglomerate_overview` | Inspect 18 global paperwork instruments, 16 landmark papers & 20 market cost/selling schedules. |
| 68 | `trillion_conglomerate_unit_economics` | Compute COGS vs selling price, GST-LUT net margin & run research/paperwork/compounding model. |
| 69 | `trillion_conglomerate_build_everything` | Materialize 20 market pricing engines, trillion_conglomerate.db, HTML War Room & SHA-256 manifest. |
| 70 | `qa_workflow_search` | Search all 1,000 verified Questions & Answers via SQLite FTS5 BM25 ranking. |
| 71 | `qa_workflow_do_all_work` | Execute all 100 workflows (0 DLQ) & cross-engine checks under cash isolation and HITL gates. |
| 72 | `qa_workflow_build_everything` | Materialize 1,000-QA FTS5 DB, 100 n8n JSON graphs, War Room HTML & SHA-256 manifest. |
| 73 | `daily_treasury_overview` | Return V14B Past/Present/Future Incomes (18), Outcomes (18), Global Money Mechanisms (74) & Cash-vs-Pipeline Overview. |
| 74 | `daily_treasury_daily_plan` | Generate reality-grounded daily cashflow playbook (INR 1/day to 1L/day) with 44ADA/GST-LUT & SecurityGovernor HITL gate. |
| 75 | `daily_treasury_build_everything` | Materialize 18 income modules, double-entry daily_treasury.db, /daily-treasury HTML & SHA-256 manifest. |
| 76 | `supreme_meta_overview` | Return PROJECT OMEGA V15B 15-Crown Supreme Meta-Prompt OS overview and telemetry. |
| 77 | `supreme_meta_do_everything` | Execute V15B 12-division autonomous do_everything cycle with settled-cash vs pipeline separation and SecurityGovernor HITL gating. |
| 78 | `supreme_meta_compile_prompt` | Compile or export PROJECT OMEGA V15B Supreme Meta-Prompt pack (Markdown >3.25MB, XML >10.35MB, Clean Portable prompt). |
| 79 | `supreme_meta_build_everything` | Materialize 12-division V15B artifacts, SQLite meta_state.db, /supreme-meta HTML & SHA-256 manifest. |
| 80 | `perpetual_ops_overview` | Return V16B 24/7/365 12-layer architecture stack (L00..L11), 7 continuous cadences & 4 infra templates. |
| 81 | `perpetual_ops_run_tick` | Execute one durable SQLite WAL hash-chained 24/7 tick with fault/DLQ recovery & HITL gate check. |
| 82 | `perpetual_ops_simulate_365` | Run a 365-day continuous endurance simulation verifying 52 weekly evals, 4 tax audits, 0 DLQs & hash-chain integrity. |
| 83 | `perpetual_ops_build_everything` | Materialize 12 layer probes, 4 deploy/watchdog configs, perpetual_state.db, /perpetual-ops HTML & SHA-256 manifest. |
| 84 | `hacker_dev_overview` | Return V17B Supreme Hacker/Dev overview across 22 corpora, 9 scratch kernels & 16 Hyper-Pillars. |
| 85 | `hacker_dev_do_everything` | Execute all 16 V17B Hacker, Systems Developer & OMEGA Hyper-Pillars under SecurityGovernor & cash isolation. |
| 86 | `hacker_dev_compile_prompt` | Compile V17B Biggest Hacker, Developer & Everything Prompt (markdown, xml, or portable). |
| 87 | `hacker_dev_build_everything` | Materialize 16 V17B pillar modules, hacker_dev_v17b.db, /hacker-dev HTML, prompts & SHA-256 manifest. |
| 88 | `investments_overview` | Return V18B 24 Asset Classes, 16 Portfolio Strategies, 12 Risk Models & Fiduciary Guardrails. |
| 89 | `investments_allocate` | Compute risk-targeted educational asset allocation, geometric variance-drag compounding & Monte Carlo VaR under HITL. |
| 90 | `investments_rebalance_paper` | Execute hash-chained SQLite WAL PAPER_SIMULATION portfolio rebalance with 0 live broker orders. |
| 91 | `investments_build_everything` | Materialize 24 asset simulators, investments_v18b.db, /investments HTML & SHA-256 manifest. |
| 92 | `tech_empire_overview` | Return V19B 24 Past/Present/Future Flagship Projects, 18 GCC/MNC/Startup Archetypes & 12 Core Tech Engines. |
| 93 | `tech_empire_architect` | Synthesize a deterministic GCC, MNC, STARTUP, or HYBRID_EMPIRE tech-company blueprint under HITL gating. |
| 94 | `tech_empire_simulate` | Run hash-chained SQLite WAL SANDBOX_SIMULATION_ONLY tech-empire simulation with 0 live deployments. |
| 95 | `tech_empire_build_everything` | Materialize 24 project blueprint scripts, tech_empire_v19b.db, /tech-empire HTML & SHA-256 manifest. |

## 4. MCP RESOURCES (25)
| URI | MIME | Name |
|---|---|---|
| `omniverse://status` | `application/json` | Omniverse System Status |
| `omniverse://skills` | `application/json` | Workspace Antigravity Skills |
| `omniverse://agents` | `application/json` | Omniverse 25+8 Agent Roster |
| `omniverse://glossary` | `text/markdown` | Canonical Domain Glossary |
| `omniverse://ship-readiness` | `text/markdown` | Ship Readiness Report |
| `omniverse://hacker-codex` | `application/json` | Hacker & Developer V4B Universe Inventory |
| `omniverse://v5b-plan` | `application/json` | V5B Singularity 12-Phase & 7-Horizon Master Plan |
| `omniverse://nexus` | `application/json` | Sovereign Nexus Unified Control Hub |
| `omniverse://build-manifest` | `application/json` | Master Build-Everything Toolchain & Manifest Status |
| `omniverse://tycoon-world` | `application/json` | V6B World Intelligence, Job & Business Tycoon OS |
| `omniverse://polyglot` | `application/json` | OMEGA POLYGLOT OS All-Languages Inventory & Parity |
| `omniverse://agi-asi` | `application/json` | V7B AGI/ASI, All Tools, All Skills & All-JD Skill Forge |
| `omniverse://market-influence` | `application/json` | V8B Global Influence, Global Markets & Practical Value OS |
| `omniverse://university-projects` | `application/json` | V9B Harvard, MIT, Stanford & Top-100 Universities Business Projects OS |
| `omniverse://vibe-coding` | `application/json` | V10B Supreme Vibe Coding OS & Prompt Forge |
| `omniverse://it-guardian` | `application/json` | V11B Hacker, Principal IT Industry & World Guardian OS |
| `omniverse://trillion-conglomerate` | `application/json` | V12B Trillion Conglomerate, Global Paperwork, Research & Markets OS |
| `omniverse://qa-workflows` | `application/json` | V13B 1,000-QA FTS5 Knowledge Bank & 100 Workflows Automation OS |
| `omniverse://daily-treasury` | `application/json` | V14B Global Incomes, Outcomes & Daily Treasury OS |
| `omniverse://supreme-meta` | `application/json` | V15B Supreme Meta-Prompt & 12-Division Autonomous Do-Everything OS |
| `omniverse://perpetual-ops` | `application/json` | V16B 24/7/365 Perpetual Multi-Layer Sovereign OS |
| `omniverse://hacker-dev` | `application/json` | V17B Supreme Hacker, Developer & Everything OS |
| `omniverse://investments` | `application/json` | V18B Global Investments, Asset Universes & Fiduciary Capital OS |
| `omniverse://tech-empire` | `application/json` | V19B Global Tech Empire, GCC, MNC & Startup Build-Everything OS |
| `ui://omniverse/console.html` | `text/html;profile=mcp-app` | OMNIVERSE Antigravity MCP App Console |

## 5. `mcp_config.json` (STDIO + STREAMABLE HTTP)
```json
{
  "mcpServers": {
    "omniverse-mcp": {
      "command": "python",
      "args": [
        "-u",
        "-m",
        "omniverse.mcp.stdio_server"
      ],
      "env": {
        "PYTHONPATH": "E:\\2027 nov/src",
        "PYTHONIOENCODING": "utf-8"
      }
    },
    "omega-mcp": {
      "command": "python",
      "args": [
        "-u",
        "-m",
        "omega_mcp.cli",
        "serve"
      ],
      "env": {
        "PYTHONPATH": "E:\\2027 nov/src;E:\\2027 nov/packages/omega-mcp/src",
        "PYTHONIOENCODING": "utf-8"
      }
    }
  }
}
```
```json
{
  "mcpServers": {
    "omniverse-remote": {
      "serverUrl": "https://your-omniverse-host.example/mcp",
      "headers": {
        "Authorization": "Bearer ${OMNIVERSE_MCP_TOKEN}"
      }
    }
  }
}
```

## 6. EXECUTION PROTOCOL
1. Read relevant `SKILL.md` files and `GLOSSARY.md` / `docs/adr/` before modifying architecture.
2. Run `python -u -m omniverse.cli omni-stack --do-everything --verify` and `build-everything --full --verify`.
3. Run `pytest tests/test_antigravity_mcp_servers.py tests/test_mcp.py tests/test_omega_mcp_package.py` and `ruff check`.
4. Run `python -u scripts/antigravity_orchestrator.py` and confirm `FINAL SHIP GATE: GREEN_READY`.