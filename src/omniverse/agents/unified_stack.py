"""Unified Stack Orchestrator uniting All Skills, 25+8 Agents, Plugins & 36-Tool MCP Bridge."""

from __future__ import annotations

import json
import subprocess
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

from omniverse.agents.swarm_orchestrator import SupremeSwarmOrchestrator
from omniverse.core.security import ActionType
from omniverse.core.telemetry import global_event_bus
from omniverse.mcp.server import OmniverseMCPServer
from omniverse.modules.agency.world_clients import GlobalHub, WorldClientDirectory
from omniverse.omega_atlas.agent_os import OmegaAgentOS
from omniverse.omega_atlas.security import (
    AtlasPermissionError,
    OmegaSecurityPlane,
    Role,
    TenantContext,
)

REPO_ROOT = Path(__file__).resolve().parents[3]


@dataclass(frozen=True)
class SkillSummary:
    """Validated metadata for a workspace Antigravity skill."""

    name: str
    description: str
    path: str
    valid_frontmatter: bool

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _parse_skill_frontmatter(skill_md: Path) -> SkillSummary:
    """Parse YAML frontmatter name and description from a SKILL.md file."""
    raw = skill_md.read_text(encoding="utf-8", errors="replace")
    lines = raw.splitlines()
    name = skill_md.parent.name
    description = ""
    valid = False
    if lines and lines[0].strip() == "---":
        fm_lines: list[str] = []
        for line in lines[1:40]:
            if line.strip() == "---":
                valid = True
                break
            fm_lines.append(line)
        for idx, line in enumerate(fm_lines):
            if line.startswith("name:"):
                name = line.split(":", 1)[1].strip().strip("\"'")
            elif line.startswith("description:"):
                val = line.split(":", 1)[1].strip()
                if val in (">-", ">", "|", "|-"):
                    folded: list[str] = []
                    for cont in fm_lines[idx + 1 :]:
                        if cont.startswith((" ", "\t")) and cont.strip():
                            folded.append(cont.strip())
                        else:
                            break
                    description = " ".join(folded)
                else:
                    description = val.strip("\"'")
    return SkillSummary(
        name=name,
        description=description,
        path=str(skill_md),
        valid_frontmatter=bool(valid and name and description),
    )


def run_hitl_safe_swarm_pipeline(
    *,
    hub: GlobalHub = GlobalHub.BENGALURU,
    contract_value_usd: float = 15000.0,
    build_root: str = "artifacts/world_builds_omni_stack",
    hitl_approved: bool = False,
    tenant_id: str = "omni_stack_verify",
) -> dict[str, Any]:
    """Run 8-agent swarm forge while enforcing SecurityGovernor HITL & settled-cash separation."""
    directory = WorldClientDirectory()
    swarm_runner = SupremeSwarmOrchestrator(directory=directory, build_root=build_root)
    clients = directory.filter_clients(hub=hub) or directory.SEED_CLIENTS

    security = OmegaSecurityPlane()
    ctx = TenantContext(tenant_id=tenant_id, actor_id="swarm_orchestrator", role=Role.OPERATOR)
    reconcile_now = bool(hitl_approved)
    hitl_gate = {"status": "HITL_APPROVED", "action_id": None, "action_type": ActionType.FINANCIAL_TRANSFER.value}
    if not hitl_approved:
        hitl_gate = security.gate_consequential_action(
            ctx,
            ActionType.FINANCIAL_TRANSFER,
            {
                "client": clients[0].name,
                "pipeline_quote_usd": contract_value_usd,
                "reason": "Requires verified settlement webhook & human HITL approval before clearing",
            },
        )
        reconcile_now = False

    swarm_res = swarm_runner.run_pipeline_for_client(
        client=clients[0],
        contract_value_usd=contract_value_usd,
        reconcile=reconcile_now,
    )
    swarm_res["hitl_gate_status"] = hitl_gate["status"]
    swarm_res["hitl_action_id"] = hitl_gate["action_id"]
    swarm_res["pipeline_quote_usd"] = contract_value_usd
    swarm_res["reconciled_settled_usd"] = contract_value_usd if reconcile_now else 0.0
    return swarm_res


class UnifiedOmniStackEngine:
    """Discovers, audits, executes, and verifies all Skills, Agents, Plugins & MCP tools."""

    def __init__(self, repo_root: Path | None = None) -> None:
        self.repo_root = (repo_root or REPO_ROOT).resolve()
        self.skills_root = self.repo_root / ".agents" / "skills"
        self.plugins_root = self.repo_root / ".agents" / "plugins"
        self.agent_os = OmegaAgentOS()
        self.swarm = SupremeSwarmOrchestrator(build_root="artifacts/world_builds")
        self.mcp = OmniverseMCPServer()

    def discover_skills(self) -> dict[str, Any]:
        """Scan workspace skills under .agents/skills/*/SKILL.md."""
        items: list[dict[str, Any]] = []
        if self.skills_root.is_dir():
            for p in sorted(self.skills_root.iterdir(), key=lambda x: x.name):
                skill_md = p / "SKILL.md"
                if p.is_dir() and skill_md.is_file():
                    items.append(_parse_skill_frontmatter(skill_md).to_dict())
        valid_count = sum(1 for item in items if item["valid_frontmatter"])
        return {
            "skills_dir": str(self.skills_root),
            "total": len(items),
            "valid_count": valid_count,
            "skills": items,
        }

    def discover_plugins(self) -> dict[str, Any]:
        """Scan workspace plugins under .agents/plugins/*/plugin.json."""
        items: list[dict[str, Any]] = []
        if self.plugins_root.is_dir():
            for p in sorted(self.plugins_root.iterdir(), key=lambda x: x.name):
                pjson = p / "plugin.json"
                if p.is_dir() and pjson.is_file():
                    meta = json.loads(pjson.read_text(encoding="utf-8"))
                    mcp_cfg = p / "mcp_config.json"
                    rules_md = p / "rules" / "AGENTS.md"
                    items.append(
                        {
                            "name": meta.get("name", p.name),
                            "dir": str(p),
                            "has_mcp_config": mcp_cfg.is_file(),
                            "has_rules": rules_md.is_file(),
                        }
                    )
        return {"plugins_dir": str(self.plugins_root), "total": len(items), "plugins": items}

    def get_inventory(self, include_details: bool = True) -> dict[str, Any]:
        """Return unified census of Skills, Plugins, 25 AgentOS roles, 8 Swarm agents & MCP tools."""
        skills = self.discover_skills()
        plugins = self.discover_plugins()
        agent_os_roles = self.agent_os.list_agents()
        swarm_fleet = self.swarm.list_fleet()
        internal_tools = self.agent_os.tools.list_tools()
        mcp_tools = self.mcp.list_tools()

        summary: dict[str, Any] = {
            "status": "INVENTORY_READY",
            "skills_count": skills["total"],
            "valid_skills_count": skills["valid_count"],
            "plugins_count": plugins["total"],
            "agent_os_count": len(agent_os_roles),
            "swarm_fleet_count": len(swarm_fleet),
            "internal_tools_count": len(internal_tools),
            "mcp_tools_count": len(mcp_tools),
        }
        if include_details:
            summary["skills"] = skills["skills"]
            summary["plugins"] = plugins["plugins"]
            summary["agent_os_roles"] = [a.to_dict() for a in agent_os_roles]
            summary["swarm_fleet"] = swarm_fleet
            summary["internal_tools"] = [
                {"tool_name": t.tool_name, "provider": t.provider, "permission": t.permission_level.value}
                for t in internal_tools
            ]
            summary["mcp_tools"] = [{"name": t["name"], "description": t["description"]} for t in mcp_tools]
        return summary

    def verify_agent_os(self) -> dict[str, Any]:
        """Verify all 25 least-privilege OmegaAgentOS roles plus RBAC boundary enforcement."""
        ctx = TenantContext(tenant_id="omni_stack_verify", actor_id="stack_runner", role=Role.ADMIN, rate_limit_rpm=500)
        agents = self.agent_os.list_agents()
        verified_roles: list[str] = []
        for agent in agents:
            safe_tool = agent.authorized_tools[0] if agent.authorized_tools else None
            res = self.agent_os.execute_agent_task(
                ctx=ctx,
                role_name=agent.role_name,
                prompt=f"Perform read-only readiness check for {agent.role_name}.",
                requested_tool=safe_tool,
                tool_payload={},
            )
            if res["status"] == "COMPLETED":
                verified_roles.append(agent.role_name)

        least_privilege_enforced = False
        try:
            self.agent_os.invoke_tool(ctx, "Bond and Fixed Income Agent", "n8n_deploy_workflow", {})
        except AtlasPermissionError:
            least_privilege_enforced = True

        return {
            "total_agents": len(agents),
            "agents_verified": len(verified_roles),
            "least_privilege_enforced": least_privilege_enforced,
            "verified_roles": verified_roles,
        }

    def verify_stdio_mcp_roundtrip(self) -> dict[str, Any]:
        """Launch omniverse.mcp.stdio_server in a subprocess and verify JSON-RPC 2.0 round-trip."""
        req_lines = "\n".join(
            [
                json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}}),
                json.dumps({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}),
                json.dumps({"jsonrpc": "2.0", "id": 3, "method": "resources/list", "params": {}}),
                json.dumps({"jsonrpc": "2.0", "id": 4, "method": "prompts/list", "params": {}}),
            ]
        ) + "\n"
        proc = subprocess.run(
            [sys.executable, "-m", "omniverse.mcp.stdio_server"],
            input=req_lines,
            text=True,
            capture_output=True,
            cwd=str(self.repo_root),
            timeout=30,
            check=False,
        )
        if proc.returncode != 0:
            return {"ok": False, "error": proc.stderr.strip()}
        msgs = [json.loads(line) for line in proc.stdout.strip().splitlines() if line.strip()]
        tools_listed = len(msgs[1]["result"]["tools"]) if len(msgs) > 1 else 0
        resources_listed = len(msgs[2]["result"]["resources"]) if len(msgs) > 2 else 0
        prompts_listed = len(msgs[3]["result"]["prompts"]) if len(msgs) > 3 else 0
        return {
            "ok": len(msgs) == 4 and tools_listed >= 35 and resources_listed >= 5 and prompts_listed >= 3,
            "tools_listed": tools_listed,
            "resources_listed": resources_listed,
            "prompts_listed": prompts_listed,
        }

    def execute_all(
        self,
        *,
        build_root: str = "artifacts/world_builds_omni_stack",
        report_dir: Path | str = "docs/artifacts",
        hub: GlobalHub = GlobalHub.BENGALURU,
    ) -> dict[str, Any]:
        """Run full verification across Skills, Plugins, 25 AgentOS roles, 8 Swarm agents & MCP stdio."""
        t0 = time.time()
        inventory = self.get_inventory(include_details=True)
        agent_audit = self.verify_agent_os()

        # Execute 8-agent SupremeSwarmOrchestrator sample cycle under SecurityGovernor HITL gate
        swarm_res = run_hitl_safe_swarm_pipeline(
            hub=hub,
            contract_value_usd=15000.0,
            build_root=build_root,
            hitl_approved=False,
        )

        # Verify all 22 internal ToolRegistry tools cleanly + settled-vs-pipeline ledger boundary
        tool_exec_count = 0
        for spec in self.agent_os.tools.list_tools():
            out = self.agent_os.tools.execute(spec.tool_name, {"query": "Bengaluru", "topic": "AI", "ticker": "NVDA"})
            if out.get("tool_name") == spec.tool_name:
                tool_exec_count += 1

        ledger_summary = self.agent_os.tools.execute("omniverse_ledger_read", {}).get("result", {})
        hitl_gate_verified = swarm_res.get("hitl_gate_status") == "GATED_PENDING_APPROVAL"
        settled_vs_pipeline_verified = (
            swarm_res.get("reconciled_settled_usd") == 0.0
            and swarm_res.get("pipeline_quote_usd") == 15000.0
            and "reconciled_collected_revenue_inr" in ledger_summary
            and "pipeline_value_inr" in ledger_summary
        )

        stdio_check = self.verify_stdio_mcp_roundtrip()

        elapsed_ms = round((time.time() - t0) * 1000.0, 2)
        ok = (
            inventory["skills_count"] >= 15
            and inventory["valid_skills_count"] == inventory["skills_count"]
            and inventory["plugins_count"] >= 1
            and agent_audit["agents_verified"] == 25
            and agent_audit["least_privilege_enforced"]
            and hitl_gate_verified
            and settled_vs_pipeline_verified
            and inventory["swarm_fleet_count"] == 8
            and swarm_res["status"] == "SUCCESS"
            and tool_exec_count == inventory["internal_tools_count"]
            and stdio_check["ok"]
        )
        result = {
            "status": "OMNI_STACK_ALL_VERIFIED" if ok else "OMNI_STACK_DEGRADED",
            "generated_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "elapsed_ms": elapsed_ms,
            "inventory": {
                "skills_count": inventory["skills_count"],
                "valid_skills_count": inventory["valid_skills_count"],
                "plugins_count": inventory["plugins_count"],
                "agent_os_count": inventory["agent_os_count"],
                "swarm_fleet_count": inventory["swarm_fleet_count"],
                "internal_tools_count": inventory["internal_tools_count"],
                "mcp_tools_count": inventory["mcp_tools_count"],
            },
            "execution": {
                "agent_os_agents_verified": agent_audit["agents_verified"],
                "least_privilege_enforced": agent_audit["least_privilege_enforced"],
                "hitl_gate_verified": hitl_gate_verified,
                "settled_vs_pipeline_verified": settled_vs_pipeline_verified,
                "swarm_client": swarm_res["client"]["name"],
                "swarm_pipeline_files": swarm_res["forged_package"]["total_files"],
                "internal_tools_executed": tool_exec_count,
                "stdio_mcp_roundtrip_ok": stdio_check["ok"],
                "stdio_mcp_tools": stdio_check.get("tools_listed", 0),
                "stdio_mcp_resources": stdio_check.get("resources_listed", 0),
                "stdio_mcp_prompts": stdio_check.get("prompts_listed", 0),
            },
        }
        report_paths = self._write_report(Path(report_dir), result, inventory)
        result["report_paths"] = report_paths
        global_event_bus.publish("OMNI_STACK_VERIFIED", result["inventory"])
        return result

    def _write_report(
        self,
        report_dir: Path,
        result: dict[str, Any],
        inventory: dict[str, Any],
    ) -> dict[str, str]:
        report_dir.mkdir(parents=True, exist_ok=True)
        json_path = report_dir / "ALL_SKILLS_AGENTS_MCP_REPORT.json"
        md_path = report_dir / "ALL_SKILLS_AGENTS_MCP_REPORT.md"

        json_path.write_text(json.dumps({"summary": result, "inventory": inventory}, indent=2, default=str), encoding="utf-8")

        inv = result["inventory"]
        exe = result["execution"]
        skill_rows = "\n".join(
            f"| `{s['name']}` | {'VALID' if s['valid_frontmatter'] else 'INVALID'} | {s['description']} |"
            for s in inventory.get("skills", [])
        )
        agent_rows = "\n".join(
            f"| {a['agent_id']} | `{a['role_name']}` | `{a['permission_tier']}` | {', '.join(a['authorized_tools'])} |"
            for a in inventory.get("agent_os_roles", [])
        )
        swarm_rows = "\n".join(
            f"| `{role}` | {desc} |" for role, desc in inventory.get("swarm_fleet", {}).items()
        )
        mcp_rows = "\n".join(
            f"| `{t['name']}` | {t['description']} |" for t in inventory.get("mcp_tools", [])
        )
        md_content = (
            "# OMNIVERSE ALL SKILLS, AGENTS, SUBAGENTS & MCP VERIFICATION REPORT\n\n"
            f"- **Status:** `{result['status']}`\n"
            f"- **Generated At (UTC):** `{result['generated_at_utc']}`\n"
            f"- **Execution Time:** `{result['elapsed_ms']} ms`\n"
            f"- **Workspace Skills:** `{inv['skills_count']}` (`{inv['valid_skills_count']}` valid YAML frontmatter)\n"
            f"- **Workspace Plugins:** `{inv['plugins_count']}` (`omniverse-supreme`)\n"
            f"- **OmegaAgentOS Roles:** `{exe['agent_os_agents_verified']}/{inv['agent_os_count']}` executed | Least-Privilege Blocked: `{exe['least_privilege_enforced']}`\n"
            f"- **SupremeSwarmOrchestrator:** `{inv['swarm_fleet_count']}` division agents (`{exe['swarm_pipeline_files']}` files forged for `{exe['swarm_client']}`)\n"
            f"- **Internal ToolRegistry:** `{exe['internal_tools_executed']}/{inv['internal_tools_count']}` tools verified\n"
            f"- **MCP Tools & JSON-RPC Stdio:** `{inv['mcp_tools_count']}` tools | stdio round-trip: `{exe['stdio_mcp_roundtrip_ok']}` (`{exe['stdio_mcp_tools']}` tools, `{exe['stdio_mcp_resources']}` resources, `{exe['stdio_mcp_prompts']}` prompts)\n\n"
            "## Workspace Skills (`.agents/skills/`)\n\n"
            "| Skill Name | Frontmatter | Description |\n|---|---|---|\n"
            f"{skill_rows}\n\n"
            "## 25 Specialized Least-Privilege Agents (`OmegaAgentOS`)\n\n"
            "| ID | Role | Permission Tier | Authorized Tools |\n|---:|---|---|---|\n"
            f"{agent_rows}\n\n"
            "## 8-Agent Autonomous Workforce (`SupremeSwarmOrchestrator`)\n\n"
            "| Agent Key | Role & Division |\n|---|---|\n"
            f"{swarm_rows}\n\n"
            "## Registered MCP Tools (`OmniverseMCPServer` + `omniverse.mcp.stdio_server`)\n\n"
            "| MCP Tool | Description |\n|---|---|\n"
            f"{mcp_rows}\n"
        )
        md_path.write_text(md_content, encoding="utf-8")
        return {"markdown": str(md_path), "json": str(json_path)}
