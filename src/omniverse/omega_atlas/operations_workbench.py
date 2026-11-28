"""AI Operations Workforce (15 Templates + n8n Validator + Rollback) & 12-Stage FDE Workbench."""

from __future__ import annotations

import uuid
from dataclasses import asdict, dataclass, field
from typing import Any, Dict, List, Optional, Tuple

from omniverse.omega_atlas.security import OmegaSecurityPlane

_OPS_TEMPLATE_NAMES: Tuple[Tuple[str, str], ...] = (
    ("ops_lead_research", "Lead Research"),
    ("ops_market_research", "Market Research"),
    ("ops_customer_onboarding", "Customer Onboarding"),
    ("ops_customer_support", "Customer Support"),
    ("ops_email_classification", "Email Classification"),
    ("ops_document_processing", "Document Processing"),
    ("ops_invoice_processing", "Invoice Processing"),
    ("ops_procurement_research", "Procurement Research"),
    ("ops_recruitment_coordination", "Recruitment Coordination"),
    ("ops_sales_operations", "Sales Operations"),
    ("ops_crm_updates", "CRM Updates"),
    ("ops_reporting", "Reporting"),
    ("ops_data_validation", "Data Validation"),
    ("ops_knowledge_management", "Knowledge Management"),
    ("ops_business_operations", "Business Operations"),
)

_FDE_STAGES: Tuple[str, ...] = (
    "Customer discovery",
    "Problem identification",
    "Business process mapping",
    "Requirements gathering",
    "Technical architecture",
    "API and data integration",
    "Prototype development",
    "Testing",
    "Production deployment",
    "Monitoring",
    "Outcome measurement",
    "Continuous improvement",
)


@dataclass
class OpsWorkflowTemplate:
    template_id: str
    category: str
    version: int
    steps: List[str]
    history: List[Tuple[int, List[str]]] = field(default_factory=list)
    projected_hours_saved: float = 0.0
    measured_hours_saved: float = 0.0
    executions: int = 0
    qa_pass_count: int = 0


class OperationsWorkforceEngine:
    """AI Operations Workforce with 15 reusable templates, n8n validation, rollback & realized metrics."""

    def __init__(self, security: Optional[OmegaSecurityPlane] = None) -> None:
        self._security = security or OmegaSecurityPlane()
        self._templates: Dict[str, OpsWorkflowTemplate] = {}
        for tid, cat in _OPS_TEMPLATE_NAMES:
            init_steps = [f"Ingest {cat} SOP", "Validate schema & sanitize inputs", f"Execute {cat} agent", "QA gate & audit log"]
            self._templates[tid] = OpsWorkflowTemplate(
                template_id=tid,
                category=cat,
                version=1,
                steps=init_steps,
                history=[(1, list(init_steps))],
            )

    def list_templates(self) -> List[OpsWorkflowTemplate]:
        return list(self._templates.values())

    def get_template(self, template_id: str) -> OpsWorkflowTemplate:
        tpl = self._templates.get(template_id)
        if tpl is None:
            raise KeyError(f"Unknown template_id={template_id!r}")
        return tpl

    def update_workflow_step(self, *, template_id: str, new_note: str) -> OpsWorkflowTemplate:
        tpl = self.get_template(template_id)
        tpl.version += 1
        tpl.steps = [*tpl.steps, new_note]
        tpl.history.append((tpl.version, list(tpl.steps)))
        return tpl

    def rollback_template(self, template_id: str, target_version: int) -> OpsWorkflowTemplate:
        tpl = self.get_template(template_id)
        for ver, steps in tpl.history:
            if ver == target_version:
                tpl.version = ver
                tpl.steps = list(steps)
                return tpl
        raise ValueError(f"Version {target_version} not found for template={template_id!r}")

    def record_execution(
        self,
        *,
        template_id: str,
        projected_hours: float,
        measured_verified_hours: float,
        qa_passed: bool,
    ) -> Dict[str, Any]:
        """Track actual realized savings separately from hypothetical projected hours."""
        tpl = self.get_template(template_id)
        tpl.executions += 1
        tpl.projected_hours_saved += max(0.0, projected_hours)
        tpl.measured_hours_saved += max(0.0, measured_verified_hours)
        if qa_passed:
            tpl.qa_pass_count += 1
        return {
            "template_id": tpl.template_id,
            "version": tpl.version,
            "executions": tpl.executions,
            "projected_hours_saved": round(tpl.projected_hours_saved, 2),
            "measured_hours_saved": round(tpl.measured_hours_saved, 2),
            "qa_pass_rate_pct": round((tpl.qa_pass_count / tpl.executions) * 100.0, 2),
            "realized_vs_projected_segregated": True,
        }

    def validate_n8n_workflow(self, workflow_json: Dict[str, Any]) -> Dict[str, Any]:
        """Audit an n8n JSON workflow for structural completeness and secret/injection hygiene."""
        name = workflow_json.get("name")
        nodes = workflow_json.get("nodes")
        conns = workflow_json.get("connections")
        if not name or not isinstance(nodes, list) or len(nodes) == 0 or not isinstance(conns, dict):
            return {"valid": False, "error": "n8n workflow requires non-empty name, nodes[], and connections{}"}
        sanitized = self._security.sanitize_untrusted_text(str(workflow_json), source=f"n8n:{name}")
        return {
            "valid": True,
            "name": name,
            "node_count": len(nodes),
            "injection_flagged": sanitized["injection_detected"],
        }


@dataclass
class FDEWorkspace:
    workspace_id: str
    tenant_id: str
    customer_name: str
    current_stage: int = 1
    stages: Tuple[str, ...] = _FDE_STAGES
    measured_roi_pct: float = 0.0
    incidents: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


class FDEWorkbench:
    """12-stage Forward Deployed Engineering implementation workbench."""

    def __init__(self) -> None:
        self._workspaces: Dict[str, FDEWorkspace] = {}

    def create_workspace(self, *, tenant_id: str, customer_name: str) -> FDEWorkspace:
        wid = f"fde_{uuid.uuid4().hex[:8]}"
        ws = FDEWorkspace(workspace_id=wid, tenant_id=tenant_id, customer_name=customer_name)
        self._workspaces[wid] = ws
        return ws

    def advance_stage(
        self,
        *,
        tenant_id: str,
        workspace_id: str,
        target_stage: int,
        measured_roi_pct: float = 0.0,
    ) -> FDEWorkspace:
        ws = self._workspaces.get(workspace_id)
        if ws is None or ws.tenant_id != tenant_id:
            raise PermissionError(f"Workspace {workspace_id!r} not accessible for tenant={tenant_id!r}")
        if not 1 <= target_stage <= len(_FDE_STAGES):
            raise ValueError(f"Stage must be in 1..{len(_FDE_STAGES)}")
        ws.current_stage = target_stage
        ws.measured_roi_pct = measured_roi_pct
        return ws

    def list_workspaces(self, tenant_id: str) -> List[FDEWorkspace]:
        return [w for w in self._workspaces.values() if w.tenant_id == tenant_id]
