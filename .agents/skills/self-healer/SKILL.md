---
name: self-healer
description: Diagnoses test regressions, enforces SQLite WAL checkpoint crash recovery, verifies HTTP 500 circuit breakers and DLQ idempotent replay without silent error swallowing.
---

# Autonomous Self-Healer & Crash Recovery

## Capabilities
1. **Deterministic Crash Replay:** Resumes interrupted durable workflows with zero duplicate step execution (`reexecuted_steps == 0`).
2. **Circuit Breaker & DLQ Recovery:** Detects downstream fault cascades, opens circuit breakers safely, and replays idempotent keys.
3. **Executable Runner:** `python .agents/skills/self-healer/scripts/run_skill.py --verify`
