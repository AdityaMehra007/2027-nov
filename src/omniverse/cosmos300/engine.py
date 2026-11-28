"""Cosmos-300 Execution Engine, SecurityGovernor Gate & Cryptographic Hash-Chain Ledger."""

from __future__ import annotations

import hashlib
import json
import time
from typing import Any, Dict, List, Optional

from omniverse.core.security import ActionType, ApprovalStatus, SecurityGovernor
from omniverse.cosmos300.catalog import COSMOS_300_CATALOG, get_project_spec
from omniverse.cosmos300.kernels import execute_domain_kernel
from omniverse.cosmos300.models import GovernanceClass, Project300Spec, ProjectExecutionResult

_GENESIS_SEAL = "COSMOS300_GENESIS_" + ("0" * 46)


class Cosmos300Engine:
    """Executes any or all 300 Cosmos systems under Air-Gapped Security Governor & SHA-256 chain sealing."""

    def __init__(
        self,
        strict_governance: bool = True,
        governor: Optional[SecurityGovernor] = None,
    ) -> None:
        self.strict_governance = strict_governance
        self.governor = governor or SecurityGovernor(strict_mode=strict_governance)
        self.ledger: List[Dict[str, Any]] = []
        self._last_seal: str = _GENESIS_SEAL

    @staticmethod
    def _seal_record(record: Dict[str, Any], prev_seal: str) -> str:
        canonical = json.dumps(
            {
                "seq": record["seq"],
                "project_id": record["project_id"],
                "slug": record["slug"],
                "status": record["status"],
                "metric_name": record["metric_name"],
                "metric_value": record["metric_value"],
                "invariant_held": record["invariant_held"],
                "prev_seal": prev_seal,
            },
            sort_keys=True,
            default=str,
        )
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()

    def _resolve_action_type(self, spec: Project300Spec) -> ActionType:
        if "outreach" in spec.slug:
            return ActionType.OUTBOUND_COMMUNICATION
        if spec.domain_code in ("D07",):
            return ActionType.LIVE_TRADE_ORDER
        return ActionType.FINANCIAL_TRANSFER

    def execute_project(
        self,
        project_id: int,
        params: Optional[Dict[str, Any]] = None,
    ) -> ProjectExecutionResult:
        """Execute system `project_id` (1..300), enforcing SecurityGovernor gates and chain sealing."""
        t0 = time.perf_counter()
        spec = get_project_spec(project_id)
        exec_params = dict(params or {})

        approval_req_id: Optional[str] = None
        amount_usd = float(exec_params.get("amount_usd", 0.0))
        live_external = bool(exec_params.get("live_external", False))
        requires_human_gate = (
            self.strict_governance
            and spec.governance == GovernanceClass.GATED_OPERATION
            and (amount_usd > SecurityGovernor.CAPITAL_THRESHOLD_USD or live_external)
        )

        if requires_human_gate:
            provided_req_id = exec_params.get("approval_request_id")
            provided_sig = exec_params.get("approval_signature")
            governor_secret = str(exec_params.get("governor_secret", "omniverse-governor-secret"))
            approved = False
            if provided_req_id and provided_sig:
                approved = self.governor.verify_and_grant_signature(
                    str(provided_req_id),
                    str(provided_sig),
                    governor_secret,
                )
            if not approved:
                req_id = self.governor.request_approval(
                    self._resolve_action_type(spec),
                    details={
                        "project_id": spec.project_id,
                        "slug": spec.slug,
                        "amount_usd": amount_usd,
                        "live_external": live_external,
                    },
                )
                elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 4)
                return self._append_result(
                    spec=spec,
                    status="GATED_PENDING_APPROVAL",
                    metric_value=amount_usd,
                    invariant_held=True,
                    elapsed_ms=elapsed_ms,
                    approval_request_id=req_id,
                    details={
                        "reason": "Gated Operation requires cryptographic sign-off in PendingActionsQueue",
                        "threshold_usd": SecurityGovernor.CAPITAL_THRESHOLD_USD,
                        "governor_status": ApprovalStatus.REQUIRES_APPROVAL.value,
                    },
                )
            approval_req_id = str(provided_req_id)

        metric_value, invariant_held, details = execute_domain_kernel(spec, exec_params)
        elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 4)
        return self._append_result(
            spec=spec,
            status="EXECUTED",
            metric_value=float(metric_value),
            invariant_held=bool(invariant_held),
            elapsed_ms=elapsed_ms,
            approval_request_id=approval_req_id,
            details=details,
        )

    def _append_result(
        self,
        *,
        spec: Project300Spec,
        status: str,
        metric_value: float,
        invariant_held: bool,
        elapsed_ms: float,
        approval_request_id: Optional[str],
        details: Dict[str, Any],
    ) -> ProjectExecutionResult:
        seq = len(self.ledger) + 1
        prev_seal = self._last_seal
        record = {
            "seq": seq,
            "project_id": spec.project_id,
            "slug": spec.slug,
            "status": status,
            "metric_name": spec.metric_name,
            "metric_value": metric_value,
            "invariant_held": invariant_held,
            "prev_seal": prev_seal,
        }
        seal = self._seal_record(record, prev_seal)
        record["sha256_seal"] = seal
        self.ledger.append(record)
        self._last_seal = seal

        return ProjectExecutionResult(
            project_id=spec.project_id,
            slug=spec.slug,
            name=spec.name,
            level=spec.level.value,
            domain_code=spec.domain_code,
            domain_name=spec.domain_name,
            status=status,
            metric_name=spec.metric_name,
            metric_value=metric_value,
            invariant_name=spec.invariant_name,
            invariant_held=invariant_held,
            sha256_seal=seal,
            execution_ms=elapsed_ms,
            approval_request_id=approval_request_id,
            details=details,
        )

    def verify_chain(self) -> bool:
        """Recompute and verify every sequential SHA-256 link from genesis."""
        prev = _GENESIS_SEAL
        for idx, rec in enumerate(self.ledger, start=1):
            if rec.get("seq") != idx or rec.get("prev_seal") != prev:
                return False
            expected = self._seal_record(rec, prev)
            if rec.get("sha256_seal") != expected:
                return False
            prev = expected
        return prev == self._last_seal

    def execute_all(self, primary: int = 12, secondary: int = 4) -> Dict[str, Any]:
        """Run all 300 Cosmos projects deterministically and return unified verification summary."""
        t0 = time.perf_counter()
        results: List[ProjectExecutionResult] = []
        level_breakdown: Dict[str, int] = {}
        for spec in COSMOS_300_CATALOG:
            res = self.execute_project(
                spec.project_id,
                params={"primary": primary, "secondary": secondary},
            )
            results.append(res)
            level_breakdown[res.level] = level_breakdown.get(res.level, 0) + 1

        invariants_passed = sum(1 for r in results if r.invariant_held)
        chain_intact = self.verify_chain()
        total_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        return {
            "total_projects": len(results),
            "invariants_passed": invariants_passed,
            "chain_intact": chain_intact,
            "terminal_sha256": self._last_seal,
            "execution_ms": total_ms,
            "level_breakdown": level_breakdown,
        }
