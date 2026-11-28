# OMEGA ATLAS: Canonical Data Dictionary

## 1. Core Governance & Identity Entities
| Entity | Key Fields | Invariant / Constraint |
|---|---|---|
| `TenantContext` | `tenant_id`, `role` (`ADMIN`, `OPERATOR`, `ANALYST`, `FDE_ENGINEER`, `AUDITOR`, `READ_ONLY`), `actor_id`, `rate_limit_rpm` | Every API call and memory read/write is scoped strictly to `tenant_id` and permitted `role`. |
| `ToolSpec` | `tool_name`, `provider`, `description`, `input_schema`, `output_schema`, `auth_method`, `permission_level`, `rate_limit_per_min`, `cost_per_call_usd`, `reliability_status`, `last_verified_at` | Agents can invoke tools ONLY when explicitly whitelisted in `AgentDefinition.authorized_tools`. |
| `AgentDefinition` | `agent_id` (`1..25`), `role_name`, `purpose`, `system_prompt`, `input_schema`, `output_schema`, `authorized_tools`, `permission_tier`, `version`, `escalation_rule`, `max_budget_usd` | No single agent receives wildcard (`*`) permissions across mutating/financial tools. |

## 2. Knowledge Graph & Epistemic Research Entities
| Entity | Key Fields | Invariant / Constraint |
|---|---|---|
| `KGNode` | `node_id`, `entity_type` (19 canonical types), `label`, `source_provenance`, `discovered_at`, `last_verified_at`, `valid_from`, `valid_to`, `confidence_score`, `version`, `tenant_scope`, `attributes` | Temporal queries (`as_of`) filter strictly by `valid_from <= as_of < valid_to`; `0.0 <= confidence_score <= 1.0`. |
| `KGEdge` | `edge_id`, `source_id`, `target_id`, `relation`, `source_provenance`, `discovered_at`, `last_verified_at`, `confidence_score` | Source and target node IDs must exist in graph store before linking. |
| `ResearchBrief` | `query`, `verified_facts[]`, `evidence_interpretations[]`, `hypotheses[]`, `forecasts[]`, `unknowns[]`, `citations[]` (DOI, author, institution, date, methodology, limitations, url) | Strictly forbids fabricating DOIs, paper counts, or citations; separates empirical facts from forecasts & unknowns. |

## 3. Financial Intelligence Entities (Strict Asset Isolation)
| Asset Subsystem | Record & Required Metadata | Critical Guardrail |
|---|---|---|
| `EquityValuation` | `ticker`, `dcf_intrinsic_usd`, `comps_implied_usd`, `precedent_tx_usd`, `wacc_pct`, `source`, `as_of_utc` | Never conflates DCF assumptions with live market guarantees. |
| `FixedIncomeBond` / `MoneyMarket` / `Crypto` | Composed atop `GlobalMacroMarketsEngine` + `FXQuote` (`interest_rate_diff_pct`, `carry_bps`) + `CommoditySpec` (`spot`, `forward`, `inventory_days`, `curve_structure`) | Each asset class exposes dedicated risk metrics (`DV01`, `LCR`, `AMM impact`, `carry`), freshness timestamp & `source`. |
| `QuantBacktestResult` | `strategy_id`, `train_window`, `test_window`, `sharpe`, `max_drawdown_pct`, `lookahead_bias_checked`, `survivorship_bias_checked`, `execution_gate` | Rejects signals overlapping future bar timestamps (`lookahead_bias_checked=True`). |

## 4. Operations, FDE, Venture, Talent & Math Entities
- **`OpsWorkflowTemplate` (15):** `template_id`, `category`, `version`, `steps[]`, `measured_hours_saved` vs `projected_hours_saved`, `qa_score`, `rollback_version`.
- **`FDEWorkspace` (`12` Stages):** `workspace_id`, `customer_name`, `current_stage` (`1..12`), `checklists{}`, `incidents[]`, `measured_roi_pct`.
- **`VentureBlueprint` (`13` Categories):** `tam_usd`, `sam_usd`, `som_realistically_obtainable_usd`, `assumptions[]`, `unit_economics{}`.
- **`CandidateTruthRecord`:** Wraps `CareerOSEngine` with immutable `verification_hash` confirming zero fabricated history.
