"""Hard loop-limit, oscillation, and wall-clock guard for autonomous agents (L05-29)."""

from __future__ import annotations

import hashlib
import json
import time
from collections import Counter
from collections.abc import Callable
from typing import Any


class LoopLimitExceededError(RuntimeError):
    """Raised when an agent exceeds max steps, repeat-call budget, or wall-clock limit."""


class AgentLoopGuard:
    """Enforce hard turn limits, repeated-tool-call detection, and elapsed-time budget."""

    def __init__(
        self,
        *,
        max_steps: int = 25,
        max_repeat_calls: int = 3,
        max_seconds: float = 300.0,
        clock: Callable[[], float] | None = None,
    ) -> None:
        if max_steps <= 0 or max_repeat_calls <= 0 or max_seconds <= 0:
            raise ValueError("All loop-guard limits must be positive")
        self.max_steps = max_steps
        self.max_repeat_calls = max_repeat_calls
        self.max_seconds = max_seconds
        self._clock = clock or time.monotonic
        self._started_at = self._clock()
        self._steps = 0
        self._signatures: Counter[str] = Counter()

    @property
    def steps_taken(self) -> int:
        return self._steps

    def record_step(self, tool_name: str, args: dict[str, Any]) -> None:
        elapsed = self._clock() - self._started_at
        if elapsed > self.max_seconds:
            raise LoopLimitExceededError(
                f"Agent exceeded time budget ({elapsed:.1f}s > {self.max_seconds:.1f}s)"
            )
        if self._steps >= self.max_steps:
            raise LoopLimitExceededError(
                f"Agent exceeded max_steps ({self.max_steps})"
            )
        canonical = json.dumps(args, sort_keys=True, separators=(",", ":"), default=str)
        sig = hashlib.sha256(f"{tool_name}:{canonical}".encode()).hexdigest()
        self._signatures[sig] += 1
        if self._signatures[sig] >= self.max_repeat_calls:
            raise LoopLimitExceededError(
                f"Agent oscillation detected: repeated '{tool_name}' {self._signatures[sig]} times"
            )
        self._steps += 1
