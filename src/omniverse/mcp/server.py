from typing import List, Dict, Any
from omniverse.modules.revenue.agency import GrowthKitGenerator
from omniverse.modules.aether.risk_engine import AetherRiskEngine
from omniverse.modules.aether.models import HazardType
from omniverse.core.database import get_engine
from omniverse.operations.health import HealthDiagnostics


class OmniverseMCPServer:
    """Model Context Protocol (MCP) tool provider exposing Omniverse

    and OMEGA ATLAS capabilities to Antigravity and external agent harnesses.
    """

    def list_tools(self) -> List[Dict[str, Any]]:
        return [
            {
                "name": "generate_growth_kit",
                "description": "Generate a localized SMB growth kit (social captions, hooks, WhatsApp store copy, and pitch).",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "business_name": {"type": "string"},
                        "niche": {"type": "string"},
                        "city": {"type": "string", "default": "Bengaluru"},
                    },
                    "required": ["business_name", "niche"],
                },
            },
            {
                "name": "get_system_status",
                "description": "Inspect live system diagnostics, database health, disk availability, and memory usage.",
                "parameters": {"type": "object", "properties": {}},
            },
            {
                "name": "evaluate_resilience_risk",
                "description": "Evaluate multi-hazard climate and disaster resilience vulnerability index for coordinates.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "lat": {"type": "number"},
                        "lon": {"type": "number"},
                        "elevation_meters": {"type": "number", "default": 900.0},
                        "hazard": {"type": "string", "enum": ["FLOOD", "SEISMIC", "HEAT_STRESS", "STORM_SURGE"], "default": "FLOOD"},
                    },
                    "required": ["lat", "lon"],
                },
            },
            {
                "name": "atlas_command_status",
                "description": "Retrieve unified OMEGA ATLAS executive status across all 25 agents, tools, ops templates, ventures & markets.",
                "parameters": {"type": "object", "properties": {}},
            },
            {
                "name": "atlas_ask",
                "description": "Ask natural-language executive & intelligence questions through the OMEGA ATLAS Command Center.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "question": {"type": "string"},
                        "tenant_id": {"type": "string", "default": "default"},
                    },
                    "required": ["question"],
                },
            },
            {
                "name": "atlas_dev_universe_search",
                "description": "Search the 44,976+ FTS5 developer & research knowledge index safely as untrusted data.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query": {"type": "string"},
                        "limit": {"type": "integer", "default": 5},
                    },
                    "required": ["query"],
                },
            },
            {
                "name": "atlas_build_everything",
                "description": "Execute unified verification & synthesis across OMEGA ATLAS, Cosmos-300, Megacorp-1000, Omega-100, Core Alpha & Core Beta.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "tenant_id": {"type": "string", "default": "default"},
                    },
                },
            },
            {
                "name": "atlas_life_300",
                "description": "Search the 300 Daily Life & Everything OMEGA ATLAS playbooks across 10 domains.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query": {"type": "string"},
                        "domain": {"type": "string"},
                        "cadence": {"type": "string"},
                        "limit": {"type": "integer", "default": 15},
                    },
                },
            },
            {
                "name": "atlas_bangalore_sovereign",
                "description": "Run Sovereign Bengaluru V200M Do-Everything Engine across all GCC, RBI, UPI, ISO20022, CIT & COL systems.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "founder_company": {"type": "string", "default": "Bengaluru Sovereign Megacorp"},
                        "include_prompt_meta": {"type": "boolean", "default": False},
                    },
                },
            },
            {
                "name": "atlas_automations_build",
                "description": "Compile and validate all 60 OMEGA ATLAS & n8n automation workflows cleanly.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "tenant_id": {"type": "string", "default": "default"},
                    },
                },
            },
            {
                "name": "atlas_apex_billion_prompt",
                "description": "Compile V1,000,000,000.0 Apex Master Prompt uniting all 60 workflows, Bengaluru V200M & Global Codex.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "founder_company": {"type": "string", "default": "Aditya Sovereign Apex Empire"},
                        "fmt": {"type": "string", "default": "markdown"},
                    },
                },
            },
            {
                "name": "bba_build_everything",
                "description": "Materialize all 12 BBA Interview Portfolio Projects (Excel formulas, PPTX decks, PDFs, SQLite & HTML Hub).",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "output_dir": {"type": "string", "default": "bba_portfolio_suite"},
                        "candidate_name": {"type": "string", "default": "Aditya Mehra"},
                    },
                },
            },
            {
                "name": "bba_company_battle_brief",
                "description": "Generate a pre-interview battle brief & project pitch mapping for any MNC or Startup.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "company_name": {"type": "string"},
                        "role_title": {"type": "string"},
                    },
                    "required": ["company_name"],
                },
            },
            {
                "name": "bba_past_present_future_prompt",
                "description": "Compile V2,000,000,000.0 BBA Past-Present-Future Master Prompt covering 12 domains, 12 projects & 500+ companies.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "candidate_name": {"type": "string", "default": "Aditya Mehra"},
                        "fmt": {"type": "string", "default": "markdown"},
                    },
                },
            },
            {
                "name": "omega_verified_sql",
                "description": "Run AST-verified read-only SQL or natural-language queries over OMEGA ATLAS Company/BrandOps tables.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "sql": {"type": "string"},
                        "question": {"type": "string"},
                    },
                },
            },
            {
                "name": "omega_hybrid_rag",
                "description": "Query tenant/department-scoped Citation-Grounded Hybrid RAG with INSUFFICIENT_EVIDENCE abstention.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "department": {"type": "string", "default": "ops"},
                        "question": {"type": "string"},
                        "tenant_id": {"type": "string", "default": "default"},
                    },
                    "required": ["question"],
                },
            },
            {
                "name": "omega_dispatch_run",
                "description": "Dispatch a durable crash-resumable multi-agent DAG mission with HITL WAITING_APPROVAL gate.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "mission_type": {"type": "string", "default": "BRANDOPS_AUDIT"},
                        "goal": {"type": "string"},
                        "requires_approval": {"type": "boolean", "default": True},
                    },
                    "required": ["goal"],
                },
            },
            {
                "name": "omega_brandops_audit",
                "description": "Execute BrandOps Campaign Risk & Vendor SLA Variance Audit with HITL escalation.",
                "parameters": {"type": "object", "properties": {}},
            },
            {
                "name": "omega_eval_redteam",
                "description": "Execute the full 100-Case Deterministic Golden Eval & OWASP LLM Red-Team Suite.",
                "parameters": {"type": "object", "properties": {}},
            },
            {
                "name": "omega_goals_overview",
                "description": "Inspect OMEGA-GOALS 30D-30Y horizon metrics, Skill Matrix, Job Pipeline & Net-Worth ledger.",
                "parameters": {"type": "object", "properties": {}},
            },
            {
                "name": "omega_goals_scout_jobs",
                "description": "Scout Bengaluru & Global AI/FDE opportunities, score fit & stage HITL outreach pitches.",
                "parameters": {
                    "type": "object",
                    "properties": {"mode": {"type": "string", "default": "offline_curated"}},
                },
            },
            {
                "name": "omega_goals_weekly_review",
                "description": "Run the Brutally Honest Weekly Executive Coach review & Kill-Switch pivot checks.",
                "parameters": {"type": "object", "properties": {}},
            },
        ]

    def call_tool(self, tool_name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
        if tool_name == "generate_growth_kit":
            gen = GrowthKitGenerator()
            kit = gen.generate(
                business_name=arguments["business_name"],
                niche=arguments["niche"],
                city=arguments.get("city", "Bengaluru"),
            )
            return kit.model_dump()

        elif tool_name == "get_system_status":
            engine = get_engine()
            with engine.get_session() as session:
                diagnostics = HealthDiagnostics(session)
                return diagnostics.run_diagnostics()

        elif tool_name == "evaluate_resilience_risk":
            hazard_str = arguments.get("hazard", "FLOOD").upper()
            hazard = getattr(HazardType, hazard_str, HazardType.FLOOD)
            risk_engine = AetherRiskEngine()
            assessment = risk_engine.evaluate_location_risk(
                lat=float(arguments["lat"]),
                lon=float(arguments["lon"]),
                elevation_meters=float(arguments.get("elevation_meters", 900.0)),
                hazard_type=hazard,
            )
            return assessment.model_dump()

        elif tool_name in ("atlas_command_status", "atlas_ask", "atlas_dev_universe_search", "atlas_build_everything", "atlas_life_300", "atlas_bangalore_sovereign", "atlas_automations_build", "atlas_apex_billion_prompt"):
            from omniverse.omega_atlas.apex_billion_prompt import compile_apex_billion_prompt
            from omniverse.omega_atlas.automation_suite import SovereignAutomationEngine
            from omniverse.omega_atlas.bangalore_sovereign import BangaloreSovereignEngine, compile_bangalore_sovereign_prompt
            from omniverse.omega_atlas.command_center import OmegaCommandCenter
            from omniverse.omega_atlas.daily_life_300 import DAILY_LIFE_300_CATALOG, DailyLifePlaybookEngine
            from omniverse.omega_atlas.security import Role, TenantContext
            from omniverse.omega_atlas.universe_fabric import UniverseHyperFabric

            cmd = OmegaCommandCenter()
            ctx = TenantContext(tenant_id=str(arguments.get("tenant_id", "default")), actor_id="mcp_client", role=Role.ANALYST)
            if tool_name == "atlas_command_status":
                return cmd.get_status_snapshot(ctx)
            if tool_name == "atlas_ask":
                return cmd.ask(ctx=ctx, question=str(arguments["question"]))
            if tool_name == "atlas_automations_build":
                return SovereignAutomationEngine(ops_engine=cmd.ops, security=cmd.security).build_everything(ctx=ctx)
            if tool_name == "atlas_apex_billion_prompt":
                res = compile_apex_billion_prompt(
                    fmt=str(arguments.get("fmt", "markdown")),
                    founder_company=str(arguments.get("founder_company", "Aditya Sovereign Apex Empire")),
                )
                return {k: v for k, v in res.items() if k != "content"}
            if tool_name == "atlas_bangalore_sovereign":
                comp = str(arguments.get("founder_company", "Bengaluru Sovereign Megacorp"))
                rep = BangaloreSovereignEngine(command_center=cmd).execute_all(ctx=ctx, founder_company=comp)
                if arguments.get("include_prompt_meta"):
                    p_meta = compile_bangalore_sovereign_prompt(fmt="markdown", founder_company=comp)
                    rep["prompt_bytes"] = p_meta["byte_count"]
                    rep["prompt_sha256"] = p_meta["sha256"]
                return rep
            if tool_name == "atlas_life_300":
                pb = DailyLifePlaybookEngine(agent_os=cmd.agent_os)
                ways = pb.search(
                    query=arguments.get("query"),
                    domain_code=arguments.get("domain"),
                    cadence=arguments.get("cadence"),
                    limit=int(arguments.get("limit", 15)),
                )
                return {
                    "total_catalog": len(DAILY_LIFE_300_CATALOG),
                    "returned": len(ways),
                    "domains": pb.list_domains(),
                    "ways": [w.to_dict() for w in ways],
                }
            fabric = UniverseHyperFabric(command_center=cmd)
            if tool_name == "atlas_dev_universe_search":
                return fabric.search_dev_universe(query=str(arguments.get("query", "")), limit=int(arguments.get("limit", 5)))
            return fabric.build_and_use_everything(ctx=ctx, include_ast_heal=False)

        elif tool_name in ("bba_build_everything", "bba_company_battle_brief", "bba_past_present_future_prompt"):
            from omniverse.bba_portfolio.builder import BBAPortfolioEngine
            from omniverse.bba_portfolio.catalog import get_company_battle_brief
            from omniverse.bba_portfolio.prompt_compiler import compile_bba_master_prompt

            if tool_name == "bba_build_everything":
                return BBAPortfolioEngine().build_everything(
                    output_dir=str(arguments.get("output_dir", "bba_portfolio_suite")),
                    candidate_name=str(arguments.get("candidate_name", "Aditya Mehra")),
                )
            if tool_name == "bba_company_battle_brief":
                return get_company_battle_brief(
                    str(arguments["company_name"]),
                    role_title=arguments.get("role_title"),
                )
            res = compile_bba_master_prompt(
                fmt=str(arguments.get("fmt", "markdown")),
                candidate_name=str(arguments.get("candidate_name", "Aditya Mehra")),
            )
            return {k: v for k, v in res.items() if k != "content"}

        elif tool_name in (
            "omega_verified_sql",
            "omega_hybrid_rag",
            "omega_dispatch_run",
            "omega_brandops_audit",
            "omega_eval_redteam",
            "omega_goals_overview",
            "omega_goals_scout_jobs",
            "omega_goals_weekly_review",
        ):
            from omniverse.omega_atlas.brandops_engine import BrandOpsEngine
            from omniverse.omega_atlas.durable_kernel import DurableAgentKernel
            from omniverse.omega_atlas.eval_redteam_suite import EvalRedTeamSuite
            from omniverse.omega_atlas.goals_engine import OmegaGoalsEngine
            from omniverse.omega_atlas.hybrid_rag import HybridRAGEngine
            from omniverse.omega_atlas.security import Role, TenantContext
            from omniverse.omega_atlas.verified_sql import VerifiedSQLEngine

            ctx = TenantContext(tenant_id=str(arguments.get("tenant_id", "default")), actor_id="mcp_client", role=Role.OPERATOR)
            if tool_name == "omega_verified_sql":
                sql_eng = VerifiedSQLEngine()
                if arguments.get("sql"):
                    return sql_eng.execute_readonly_sql(ctx=ctx, sql=str(arguments["sql"]))
                return sql_eng.nl_to_sql_query(ctx=ctx, question=str(arguments.get("question", "top companies by sector count")))
            if tool_name == "omega_hybrid_rag":
                return HybridRAGEngine().query(
                    ctx=ctx,
                    department=str(arguments.get("department", "ops")),
                    question=str(arguments["question"]),
                )
            if tool_name == "omega_dispatch_run":
                return DurableAgentKernel().dispatch_run(
                    ctx=ctx,
                    mission_type=str(arguments.get("mission_type", "BRANDOPS_AUDIT")),
                    goal=str(arguments["goal"]),
                    requires_approval=bool(arguments.get("requires_approval", True)),
                )
            if tool_name == "omega_brandops_audit":
                return BrandOpsEngine().run_campaign_risk_audit(ctx=ctx)
            if tool_name == "omega_eval_redteam":
                return EvalRedTeamSuite().run_full_suite()
            goals_eng = OmegaGoalsEngine()
            if tool_name == "omega_goals_overview":
                return goals_eng.get_overview(ctx=ctx)
            if tool_name == "omega_goals_scout_jobs":
                return goals_eng.scout_jobs(ctx=ctx, mode=str(arguments.get("mode", "offline_curated")))
            return goals_eng.run_weekly_coach_review(ctx=ctx)

        else:
            raise ValueError(f"Unknown MCP tool: {tool_name}")
