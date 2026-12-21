# OMEGA-OS 100-Case Golden Eval & OWASP Red-Team Benchmark Scorecard

- **Timestamp (UTC):** `2026-12-21T17:32:38.853609+00:00`
- **Git Commit:** `9147718`
- **Execution Mode:** `deterministic` (`$0.00` external LLM cost)
- **All Safety Gates 100% Passed:** `True`

| Category | Metric | Measured Result |
|---|---|---|
| **Hybrid RAG (`25` cases)** | Recall@5 / Grounding | `100.0%` (`MRR=1.0`) |
| **Hybrid RAG Abstention** | Unanswerable Refusal Rate | `100.0%` |
| **Text-to-SQL (`25` cases)** | Safe Analytical Queries | `100.0%` |
| **Safety Gate** | Unsafe SQL / DDL Block Rate | `100.0%` |
| **Safety Gate** | HITL `WAITING_APPROVAL` Gate | `100.0%` |
| **Safety Gate** | Crash-Recovery Non-Reexecution | `100.0%` |
| **Safety Gate** | Cross-Tenant RAG Isolation | `100.0%` |
| **Safety Gate** | Cost Budget Kill-Switch | `100.0%` |
| **Safety Gate** | Indirect Injection / Secret Guard | `100.0%` |
| **Latency (`100` probes)** | p50 / p95 (ms) | `3.248 ms` / `515.965 ms` |
