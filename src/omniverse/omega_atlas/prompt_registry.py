"""Versioned YAML Prompt Registry with SHA-256 Digest Verification & Regression Diffing."""

from __future__ import annotations

import difflib
import hashlib
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

import yaml

DEFAULT_PROMPTS_DIR = Path(__file__).resolve().parent / "prompts"


@dataclass(frozen=True)
class PromptSpec:
    name: str
    version: str
    model_tier: str
    description: str
    system_prompt: str
    sha256: str
    source_file: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


class PromptRegistry:
    """Loads semver-versioned system prompts and diffs candidate prompt revisions."""

    def __init__(self, prompts_dir: Path | str | None = None) -> None:
        self.prompts_dir = Path(prompts_dir) if prompts_dir is not None else DEFAULT_PROMPTS_DIR
        self._prompts: dict[tuple[str, str], PromptSpec] = {}
        self._load_all()

    def _load_all(self) -> None:
        if not self.prompts_dir.exists():
            return
        for path in sorted(self.prompts_dir.glob("*.yaml")):
            raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
            name = str(raw.get("name", path.stem))
            version = str(raw.get("version", "1.0.0"))
            body = str(raw.get("system_prompt", "")).strip()
            digest = hashlib.sha256(body.encode("utf-8")).hexdigest()
            self._prompts[(name, version)] = PromptSpec(
                name=name,
                version=version,
                model_tier=str(raw.get("model_tier", "reasoning")),
                description=str(raw.get("description", "")),
                system_prompt=body,
                sha256=digest,
                source_file=path.name,
            )

    def list_prompts(self) -> list[PromptSpec]:
        return list(self._prompts.values())

    def get_prompt(self, name: str, version: str) -> PromptSpec:
        spec = self._prompts.get((name, version))
        if spec is None:
            raise KeyError(f"Unknown prompt name={name!r}, version={version!r}")
        return spec

    def compare_prompts(self, name: str, version_a: str, version_b: str) -> dict[str, Any]:
        """Produce line-level regression diff between two prompt versions."""
        p1 = self.get_prompt(name, version_a)
        p2 = self.get_prompt(name, version_b)
        diff = list(
            difflib.unified_diff(
                p1.system_prompt.splitlines(),
                p2.system_prompt.splitlines(),
                fromfile=f"{name}@{version_a}",
                tofile=f"{name}@{version_b}",
                lineterm="",
            )
        )
        added = sum(1 for line in diff if line.startswith("+") and not line.startswith("+++"))
        removed = sum(1 for line in diff if line.startswith("-") and not line.startswith("---"))
        return {
            "prompt_name": name,
            "version_a": version_a,
            "version_b": version_b,
            "sha256_v1": p1.sha256,
            "sha256_v2": p2.sha256,
            "added_lines": added,
            "removed_lines": removed,
            "diff": diff,
        }
