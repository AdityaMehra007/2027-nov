"""V22B Agent-First Startup & Gemini Autonomous Workforce OS package."""

from omniverse.agent_startup_v22b.engine import (
    V22B_VERSION_TAG,
    AgentFirstStartupV22BEngine,
    render_agent_first_startup_html,
)
from omniverse.agent_startup_v22b.prompt_compiler import (
    compile_portable_v22b_prompt,
    export_v22b_prompt_pack,
)
from omniverse.agent_startup_v22b.universe import (
    DEPLOYMENT_PLAYBOOKS_8,
    GEMINI_WORKFORCE_ROLES_12,
    STARTUP_DEPARTMENTS_10,
    list_agent_first_startup_universe,
)

__all__ = [
    "DEPLOYMENT_PLAYBOOKS_8",
    "GEMINI_WORKFORCE_ROLES_12",
    "STARTUP_DEPARTMENTS_10",
    "V22B_VERSION_TAG",
    "AgentFirstStartupV22BEngine",
    "compile_portable_v22b_prompt",
    "export_v22b_prompt_pack",
    "list_agent_first_startup_universe",
    "render_agent_first_startup_html",
]
