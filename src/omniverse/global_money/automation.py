"""24 Business-Ops Automation Workflows, n8n JSON Exports, Antigravity Sidecar/Workflow Pack & HITL Gates."""

from __future__ import annotations

import json
import uuid
from pathlib import Path
from typing import Any

from omniverse.core.security import ActionType
from omniverse.global_money.models import BusinessWorkflowSpec
from omniverse.omega_atlas.security import OmegaSecurityPlane, Permission, TenantContext

_WORKFLOW_DEFS: tuple[tuple[str, str, str, str, tuple[str, ...], str, float, float, bool, str, tuple[str, ...]], ...] = (
    ("Market Research", "INTELLIGENCE", "CRON", "0 6 * * 1", ("Web Search", "SQLite"), "Exponential backoff + source freshness tag", 500.0, 200.0, False, "", ("collect_market_signals", "deduplicate_sources", "rank_pain_points")),
    ("Competitor Monitoring", "INTELLIGENCE", "CRON", "0 7 * * *", ("HTTP Diff", "Slack"), "Graceful 429 retry + diff threshold filter", 500.0, 200.0, False, "", ("fetch_public_pricing", "diff_feature_matrix", "emit_change_alert")),
    ("Lead Discovery", "PIPELINE", "CRON", "0 8 * * 1-5", ("Google Places", "SQLite"), "Rate-limit jitter + schema validation", 1000.0, 400.0, False, "", ("scan_target_cluster", "validate_public_fields", "upsert_prospect")),
    ("Lead Qualification", "PIPELINE", "EVENT", "*/30 * * * *", ("LLM Router", "CRM DB"), "Fallback to deterministic rule scorer on API timeout", 500.0, 300.0, False, "", ("score_icp_fit", "estimate_roi_gap", "tag_priority_tier")),
    ("CRM Entry", "PIPELINE", "EVENT", "*/15 * * * *", ("CRM DB", "Webhook"), "Idempotent upsert key + dead-letter queue on lock", 500.0, 150.0, False, "", ("sanitize_lead_payload", "deduplicate_domain", "write_crm_record")),
    ("Customer Outreach", "GROWTH", "WEBHOOK", "0 10 * * 1-5", ("WhatsApp API", "SMTP"), "DND/opt-out check + rate cap + DLQ", 1500.0, 500.0, True, "Outbound client messaging requires human compliance review (no unsolicited spam).", ("render_audit_draft", "stage_hitl_approval", "dispatch_approved_touch")),
    ("Appointment Scheduling", "GROWTH", "EVENT", "*/10 * * * *", ("Cal.com", "Google Calendar"), "Conflict double-check + timezone normalization", 500.0, 200.0, False, "", ("check_ist_us_slots", "confirm_booking", "dispatch_calendar_invite")),
    ("Proposal Generation", "SALES", "EVENT", "0 */4 * * *", ("Jinja2/PDF", "CRM DB"), "Schema validation + non-negative pricing guard", 1000.0, 250.0, True, "Binding commercial pricing/contract terms require human approval before sending.", ("pull_roi_metrics", "compile_proposal_pdf", "queue_founder_signoff")),
    ("Invoice Generation", "FINANCE", "EVENT", "0 18 * * *", ("Razorpay", "SQLite"), "Idempotency key + GST/LUT rule check", 1000.0, 300.0, True, "Issuing formal tax/GST invoices requires verified buyer GSTIN/export review.", ("calculate_tax_and_fx", "generate_invoice_id", "stage_invoice_dispatch")),
    ("Payment Reminders", "FINANCE", "CRON", "0 11 * * 1-5", ("Razorpay", "Email/WA"), "Skip if already settled + max 3 polite nudges", 500.0, 200.0, True, "Dunning/payment escalation messages require human approval before dispatch.", ("query_overdue_invoices", "verify_no_recent_txn", "queue_polite_reminder")),
    ("Customer Onboarding", "DELIVERY", "EVENT", "*/15 * * * *", ("Webhook", "Portal DB"), "HMAC signature verify + retry 3x on provisioning failure", 1000.0, 300.0, False, "", ("verify_payment_webhook", "provision_tenant_access", "send_quickstart_checklist")),
    ("Product / Service Delivery", "DELIVERY", "EVENT", "0 */2 * * *", ("FastAPI", "GitHub/Docker"), "Automated pytest smoke + staging fallback", 2000.0, 500.0, False, "", ("initialize_workspace", "run_automated_fulfillment", "attach_qa_proof")),
    ("Customer Support", "DELIVERY", "EVENT", "*/5 * * * *", ("Helpdesk", "RAG KB"), "Abstain to human queue when confidence < 0.75", 1000.0, 400.0, False, "", ("classify_ticket_intent", "retrieve_grounded_kb", "draft_or_escalate")),
    ("Feedback Collection", "RETENTION", "CRON", "0 16 * * 5", ("Forms", "CRM DB"), "14-day cooldown window per customer", 300.0, 100.0, False, "", ("identify_completed_milestones", "send_nps_survey", "log_sentiment_score")),
    ("Renewals", "RETENTION", "CRON", "0 9 * * *", ("Stripe/Razorpay", "CRM DB"), "Alert 14 days pre-expiry + smart card retry", 500.0, 200.0, False, "", ("scan_expiring_subs", "check_usage_health", "trigger_renewal_check")),
    ("Upselling", "GROWTH", "CRON", "0 14 * * 2,5", ("Usage DB", "CRM DB"), "Trigger only when account utilization > 80% & NPS >= 8", 500.0, 200.0, True, "Commercial upgrade offers & custom pricing quotes require founder sign-off.", ("detect_expansion_signal", "model_upgrade_roi", "stage_upsell_offer")),
    ("Bookkeeping", "FINANCE", "CRON", "0 21 * * *", ("Bank CSV", "SQLite"), "Double-entry balance invariant check + alert on mismatch", 1000.0, 300.0, False, "", ("ingest_gateway_settlements", "categorize_cogs_opex", "reconcile_sqlite_ledger")),
    ("Expense Tracking", "FINANCE", "CRON", "0 20 * * *", ("Cloud Billing", "SQLite"), "Budget anomaly alert if token/API cost > 20% of revenue", 500.0, 150.0, False, "", ("pull_api_compute_usage", "tag_fixed_vs_variable", "update_burn_rate")),
    ("Profit Calculations", "FINANCE", "CRON", "0 22 * * *", ("SQLite", "Tax Engine"), "Strict revenue vs net profit separation check", 500.0, 150.0, False, "", ("compute_gross_operating_net", "reserve_fy26_27_tax", "record_daily_profit")),
    ("Daily Performance Reporting", "EXECUTIVE", "CRON", "0 6 * * *", ("Antigravity", "Markdown"), "Guaranteed delivery fallback to local disk report", 500.0, 100.0, False, "", ("aggregate_daily_weekly_monthly", "compare_vs_ladder_target", "publish_morning_brief")),
    ("Tax-Document Organization", "COMPLIANCE", "CRON", "0 19 * * 0", ("Drive/S3", "Ledger DB"), "Missing invoice flag + CA export zip", 500.0, 200.0, True, "Final GST/44ADA/ITR tax submissions require qualified CA & owner sign-off.", ("collect_gst_tds_receipts", "check_44ada_digital_ratio", "prepare_ca_audit_pack")),
    ("Business Intelligence", "EXECUTIVE", "CRON", "0 8 * * 0", ("SQLite", "Analytics"), "Sample-size validity check before cohort conclusions", 1000.0, 300.0, False, "", ("compute_ltv_cac_payback", "analyze_channel_roas", "generate_weekly_scorecard")),
    ("Opportunity Discovery", "INTELLIGENCE", "CRON", "0 9 * * 1", ("Ranker", "Market DB"), "Dynamic weighted scoring + rejected-idea filter", 500.0, 150.0, False, "", ("refresh_margin_benchmarks", "rescore_opportunities", "surface_top_beachhead")),
    ("Workflow Monitoring", "OPS", "CRON", "*/10 * * * *", ("DLQ", "Health Check"), "3x retry -> dead-letter capture -> self-heal alert", 500.0, 200.0, False, "", ("probe_endpoints_and_dlq", "replay_transient_failures", "emit_uptime_status")),
)


class BusinessAutomationArchitect:
    """Manage all 24 business-ops automation workflows, n8n JSONs & Antigravity automation pack."""

    def __init__(self, security: OmegaSecurityPlane | None = None) -> None:
        self.security = security or OmegaSecurityPlane()
        self._workflows: tuple[BusinessWorkflowSpec, ...] = tuple(
            BusinessWorkflowSpec(
                workflow_id=f"GM-WF-{idx:02d}",
                index=idx,
                name=w[0],
                category=w[1],
                trigger_type=w[2],
                cron_schedule=w[3],
                integrations=w[4],
                error_handling=w[5],
                setup_cost_inr=w[6],
                monthly_maintenance_inr=w[7],
                requires_human_approval=w[8],
                human_gate_reason=w[9],
                steps=w[10],
            )
            for idx, w in enumerate(_WORKFLOW_DEFS, start=1)
        )
        self._by_id = {w.workflow_id: w for w in self._workflows}

    def list_workflows(self) -> list[BusinessWorkflowSpec]:
        return list(self._workflows)

    def get_workflow(self, workflow_id: str) -> BusinessWorkflowSpec:
        if workflow_id not in self._by_id:
            raise KeyError(f"Unknown workflow_id={workflow_id!r}")
        return self._by_id[workflow_id]

    def build_n8n_json(self, workflow_id: str) -> dict[str, Any]:
        wf = self.get_workflow(workflow_id)
        nodes: list[dict[str, Any]] = [
            {
                "id": "trigger",
                "name": "ScheduleOrWebhookTrigger",
                "type": "n8n-nodes-base.cron" if wf.trigger_type == "CRON" else "n8n-nodes-base.webhook",
                "typeVersion": 1,
                "position": [220, 280],
                "parameters": {"cronExpression": wf.cron_schedule} if wf.trigger_type == "CRON" else {"path": f"global-money/{wf.workflow_id.lower()}"},
            },
            {
                "id": "exec",
                "name": f"Execute_{wf.name.replace(' ', '_')}",
                "type": "n8n-nodes-base.httpRequest",
                "typeVersion": 4,
                "position": [500, 280],
                "parameters": {"url": f"http://localhost:8000/api/v1/money-engine/workflows/{wf.workflow_id}/run", "method": "POST"},
            },
            {
                "id": "hitl",
                "name": "SecurityGovernorGate",
                "type": "n8n-nodes-base.if",
                "typeVersion": 2,
                "position": [760, 280],
                "parameters": {"requiresHumanApproval": wf.requires_human_approval, "gateReason": wf.human_gate_reason},
            },
        ]
        return {
            "name": f"{wf.workflow_id}: {wf.name}",
            "active": False,
            "nodes": nodes,
            "connections": {
                "ScheduleOrWebhookTrigger": {"main": [[{"node": nodes[1]["name"], "type": "main", "index": 0}]]},
                nodes[1]["name"]: {"main": [[{"node": "SecurityGovernorGate", "type": "main", "index": 0}]]},
            },
            "meta": {
                "workflowId": wf.workflow_id,
                "errorHandling": wf.error_handling,
                "requiresHumanApproval": wf.requires_human_approval,
                "steps": list(wf.steps),
            },
        }

    def export_n8n_workflows(self, output_dir: Path | str) -> list[Path]:
        out = Path(output_dir)
        out.mkdir(parents=True, exist_ok=True)
        paths: list[Path] = []
        for wf in self._workflows:
            slug = wf.name.lower().replace(" / ", "_").replace(" ", "_").replace("-", "_")
            fpath = out / f"{wf.workflow_id}_{slug}.json"
            fpath.write_text(json.dumps(self.build_n8n_json(wf.workflow_id), indent=2), encoding="utf-8")
            paths.append(fpath)
        return paths

    def execute_workflow(self, *, ctx: TenantContext, workflow_id: str) -> dict[str, Any]:
        self.security.consume_rate_limit(ctx)
        self.security.authorize(ctx, Permission.EXECUTE_SANDBOX)
        wf = self.get_workflow(workflow_id)
        if wf.requires_human_approval:
            gate = self.security.gate_consequential_action(
                ctx,
                ActionType.OUTBOUND_COMMUNICATION,
                {"workflow_id": wf.workflow_id, "name": wf.name, "reason": wf.human_gate_reason},
            )
        else:
            gate = {"status": "AUTONOMOUS_SANDBOX_COMPLETED", "action_id": None}
        return {
            "execution_id": f"gm_run_{uuid.uuid4().hex[:10]}",
            "workflow_id": wf.workflow_id,
            "name": wf.name,
            "steps_executed": list(wf.steps),
            "execution_gate": gate,
            "error_handling": wf.error_handling,
        }

    def compile_antigravity_automation_pack(self) -> dict[str, Any]:
        """Generate Antigravity-native sidecar.json crons (Asia/Kolkata) & run_workflow orchestration script."""
        sidecars = [
            {
                "builtin": "schedule",
                "args": [
                    "CRON_TZ=Asia/Kolkata 0 6 * * *",
                    "agentapi",
                    "new-conversation",
                    "--",
                    "Run `python -m omniverse.cli global-money --dashboard` and `python -m omniverse.cli daily-brief`. Report Reconciled Collected Revenue vs Pipeline Value, Net Daily Profit after fees and FY26-27 tax reserve, and top 1 action to move toward ₹1,00,000/day.",
                ],
                "restart_policy": "always",
                "display_name": "Global Money Morning CEO Brief (IST)",
                "agent_permissions": {
                    "access_grants": [
                        "command(python -m omniverse.cli global-money)",
                        "command(python -m omniverse.cli daily-brief)",
                    ]
                },
            },
            {
                "builtin": "schedule",
                "args": [
                    "CRON_TZ=Asia/Kolkata 0 8 * * 1-5",
                    "agentapi",
                    "new-conversation",
                    "--",
                    "Scan public Bengaluru SMB and Global B2B pain-point directories, build 10 diagnostic audit kits, and stage all outreach drafts in PendingActionsQueue for human review.",
                ],
                "restart_policy": "always",
                "display_name": "Weekday Compliant Lead & Audit Prep",
                "agent_permissions": {
                    "access_grants": ["command(python -m omniverse.cli scan-prospects)"]
                },
            },
            {
                "builtin": "schedule",
                "args": [
                    "CRON_TZ=Asia/Kolkata 0 22 * * *",
                    "agentapi",
                    "new-conversation",
                    "--",
                    "Reconcile daily gateway settlements, run `python -m pytest -q tests/test_global_money_engine.py`, and compute net profit across Daily/Weekly/Monthly/Annual cadences.",
                ],
                "restart_policy": "always",
                "display_name": "Nightly P&L Ledger & Test Integrity Check",
                "agent_permissions": {
                    "access_grants": ["command(python -m pytest -q tests/test_global_money_engine.py)"]
                },
            },
        ]

        run_workflow_script = '''phase("Global Money 3-Market Unit-Economics Fan-Out")
targets = [
    ("Bengaluru SMBs", "Select top 3 SMB niches in Koramangala/Indiranagar/HSR and solve unit economics to ₹10,000/day."),
    ("India Micro-SaaS", "Design 1 GST/Ops SaaS priced ₹999/mo via UPI AutoPay and solve path to ₹50,000/day."),
    ("Global USD SaaS", "Design 1 global AI workflow utility at $49/mo and solve path to ₹1,00,000/day net profit."),
]
results = await parallel(
    targets,
    lambda t: agent(f"Market: {t[0]}\\nObjective: {t[1]}", schema={"type": "string"}, role=t[0], type_name="research", model="flash"),
)
phase("Executive Synthesis")
summary = await agent(f"Rank these 3 paths by speed to first ₹1,000/day and ₹1,00,000/day:\\n{results}", schema={"type": "string"}, role="Chief Financial Strategist")
print(summary)
'''
        return {"sidecars": sidecars, "run_workflow_script": run_workflow_script}
