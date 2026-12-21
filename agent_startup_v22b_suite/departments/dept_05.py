"""Department Blueprint: DEPT-05 — Security & Governance."""

DEPARTMENT = {
    "dept_id": 'DEPT-05',
    "name": 'Security & Governance',
    "mandate": 'Enforce RBAC, tenant isolation, secret redaction, and HITL queues',
    "primary_kpi": '0 Leaked Secrets / 0 Cross-Tenant Reads',
    "cadence": 'CONTINUOUS',
    "hitl_required_for": 'Any policy override',
    "real_settled_revenue_inr": 0.0,
    "gate_status": "GATED_PENDING_APPROVAL",
}
