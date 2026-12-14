---
name: qa-workflow-automation
description: Operates PROJECT OMEGA V13B (V13,000,000,000.0): 1,000-QA SQLite-FTS5 Knowledge Bank spanning V1B-V12B, 100 Validated n8n/DAG Workflows (60 Atlas + 40 V6B-V13B), Do-All-Work Cross-Engine Runner, /qa-workflows War Room, and V13B + Portable Master Prompts.
---

# PROJECT OMEGA V13B — 1,000-QA KNOWLEDGE BANK & 100 WORKFLOWS AUTOMATION OS (`qa-workflow-automation`)

## Capabilities
1. **1,000-Question & Verified Answer Knowledge Bank (`question_bank.py` & FTS5):** Sub-millisecond BM25 search (`QAWorkflowAutomationOS.search_qa`) across all Security, Distributed Systems, AI/FlashAttention, Vibe Coding, Finance/Double-Entry, Tax/GST-LUT/FEMA, 20-Market Pricing, Top-100 Universities, Career Interviews, Civic Resilience, and Workflow Automation Q&As.
2. **100-Workflow n8n/DAG Engine & Do-All-Work (`workflow_engine.py`):** Compiles & validates `100` n8n-compatible JSON DAGs (`DLQ = 0`), executes `do_all_work(hitl_approved=False)`, strictly keeps `Reconciled Collected Revenue` (`INR 0.00`) isolated from `Pipeline Value`, and enforces `SecurityGovernor` HITL gating.
3. **Full Suite & Dual Prompt Export:** Exports SQLite `qa_workflow.db`, `QA_BANK_1000.md`, `100` `n8n_workflows/*.json`, `docker-compose.n8n.yml`, `/qa-workflows` HTML War Room, standalone portable prompt (`THE_CLEAN_PORTABLE_QA_WORKFLOW_PROMPT.md`), and `V13B` Master Prompt pack.

## Standard CLI & Script Execution
```bash
python -u .agents/skills/qa-workflow-automation/scripts/run_skill.py
python -u -m omniverse.cli qa-workflows --build-everything --export-prompt --verify
```
