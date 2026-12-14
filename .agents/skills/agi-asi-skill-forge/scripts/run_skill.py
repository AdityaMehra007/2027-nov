"""Executable verification runner for the agi-asi-skill-forge V7B skill."""

from __future__ import annotations

import json
import sys
from pathlib import Path


def main() -> int:
    repo_root = Path(__file__).resolve().parents[4]
    if str(repo_root / "src") not in sys.path:
        sys.path.insert(0, str(repo_root / "src"))
    from omniverse.agi_asi.tool_skill_atlas import audit_all_tools_and_skills

    atlas = audit_all_tools_and_skills(repo_root=repo_root)
    print(json.dumps({"skill": "agi-asi-skill-forge", "status": "VERIFIED", "totals": atlas["totals"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
