---
name: ai-foundry-optimizer
description: Optimizes multi-model LLM routing, token budgets, quantization choices, and inference unit economics across OmniRoute Gateway and local/cloud tiers with strict gross-margin and SecurityGovernor guardrails.
---

# AI Foundry Optimizer

## Capabilities
1. **Multi-Model Latency & Cost Routing:** Selects optimal model tiers (`flash_lite`, `flash`, `pro`, local quantized) against context size, SLA target, and cost-per-million-tokens budget.
2. **Inference Unit Economics:** Separates real collected client fees (`Reconciled Collected Revenue`) from token compute COGS (`Pipeline Value` never counted as settled cash).
3. **Executable Runner:** `python .agents/skills/ai-foundry-optimizer/scripts/run_skill.py --verify`
