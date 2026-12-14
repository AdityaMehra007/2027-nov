"""Complete census across all Workspace Skills, Machine Skills, Internal Tools, MCP Tools, Agents & Polyglot Languages."""

from __future__ import annotations

import datetime as dt
import sys
from pathlib import Path
from typing import Any

from omniverse.agents.unified_stack import (
    UnifiedOmniStackEngine,
    _parse_skill_frontmatter,
)
from omniverse.polyglot.toolchain_registry import discover_language_catalog

REPO_ROOT = Path(__file__).resolve().parents[3]


def _scan_external_skill_dir(root: Path, source_label: str) -> list[dict[str, Any]]:
    if not root.is_dir():
        return []
    out: list[dict[str, Any]] = []
    for p in sorted(root.iterdir(), key=lambda x: x.name):
        skill_md = p / "SKILL.md"
        if p.is_dir() and skill_md.is_file():
            meta = _parse_skill_frontmatter(skill_md)
            out.append(
                {
                    "name": meta.name,
                    "description": meta.description,
                    "source": source_label,
                    "valid_frontmatter": meta.valid_frontmatter,
                }
            )
    return out


def audit_all_tools_and_skills(*, repo_root: Path | None = None) -> dict[str, Any]:
    """Audit every workspace skill, runnable skill script, host skill, internal tool, MCP tool, agent & language."""
    root = (repo_root or REPO_ROOT).resolve()
    stack = UnifiedOmniStackEngine(repo_root=root)
    inv = stack.get_inventory(include_details=True)

    skills_with_scripts = []
    for s in inv["skills"]:
        skill_dir = Path(s["path"]).parent
        run_py = skill_dir / "scripts" / "run_skill.py"
        skills_with_scripts.append(
            {
                **s,
                "has_executable_script": run_py.is_file(),
                "script_path": str(run_py) if run_py.is_file() else None,
            }
        )

    home = Path.home()
    user_skills = _scan_external_skill_dir(home / ".gemini" / "config" / "skills", "user_global_skills")
    builtin_skills = _scan_external_skill_dir(home / ".gemini" / "antigravity" / "builtin" / "skills", "antigravity_builtin")

    omega_mcp_src = root / "packages" / "omega-mcp" / "src"
    if omega_mcp_src.is_dir() and str(omega_mcp_src) not in sys.path:
        sys.path.insert(0, str(omega_mcp_src))
    omega_mcp_tools: list[dict[str, Any]] = []
    try:
        from omega_mcp.tools import get_registered_tools

        omega_mcp_tools = get_registered_tools()
    except ImportError:
        omega_mcp_tools = []

    polyglot = discover_language_catalog(repo_root=root)

    return {
        "status": "ALL_TOOLS_AND_SKILLS_AUDITED",
        "generated_at_utc": dt.datetime.now(dt.UTC).isoformat(),
        "totals": {
            "workspace_skills_count": inv["skills_count"],
            "valid_workspace_skills_count": inv["valid_skills_count"],
            "runnable_skill_scripts_count": sum(1 for s in skills_with_scripts if s["has_executable_script"]),
            "user_global_skills_count": len(user_skills),
            "builtin_skills_count": len(builtin_skills),
            "total_audited_skills_count": inv["skills_count"] + len(user_skills) + len(builtin_skills),
            "plugins_count": inv["plugins_count"],
            "internal_tools_count": inv["internal_tools_count"],
            "mcp_tools_count": inv["mcp_tools_count"],
            "omega_mcp_tools_count": len(omega_mcp_tools) or inv["mcp_tools_count"],
            "agent_os_count": inv["agent_os_count"],
            "swarm_fleet_count": inv["swarm_fleet_count"],
            "polyglot_languages_count": polyglot["totals"]["languages_cataloged"],
        },
        "workspace_skills": skills_with_scripts,
        "external_skills_summary": {
            "user_global": [s["name"] for s in user_skills],
            "builtin": [s["name"] for s in builtin_skills],
            "user_global_details": user_skills,
            "builtin_details": builtin_skills,
        },
        "internal_tools": inv["internal_tools"],
        "mcp_tools": inv["mcp_tools"],
        "agent_os_roles": inv["agent_os_roles"],
        "swarm_fleet": inv["swarm_fleet"],
        "polyglot_languages": polyglot["languages"],
    }
