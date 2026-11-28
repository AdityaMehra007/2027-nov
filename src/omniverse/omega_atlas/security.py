"""OMEGA ATLAS Foundational Security Plane: RBAC, Tenant Isolation, Firewall & Secret Hygiene."""

from __future__ import annotations

import re
import time
import uuid
from collections import defaultdict
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional, Set, Tuple

from omniverse.core.security import ActionType, SecurityGovernor


class Role(str, Enum):
    VIEWER = "VIEWER"
    ANALYST = "ANALYST"
    ENGINEER = "ENGINEER"
    FDE_ENGINEER = "FDE_ENGINEER"
    OPERATOR = "OPERATOR"
    RISK_OFFICER = "RISK_OFFICER"
    ADMIN = "ADMIN"


class Permission(str, Enum):
    READ = "READ"
    ANALYZE = "ANALYZE"
    WRITE_WORKSPACE = "WRITE_WORKSPACE"
    EXECUTE_SANDBOX = "EXECUTE_SANDBOX"
    MANAGE_WORKFLOW = "MANAGE_WORKFLOW"
    APPROVE_GATED = "APPROVE_GATED"
    ADMIN = "ADMIN"


_ROLE_PERMISSIONS: Dict[Role, Set[Permission]] = {
    Role.VIEWER: {Permission.READ},
    Role.ANALYST: {Permission.READ, Permission.ANALYZE, Permission.EXECUTE_SANDBOX},
    Role.ENGINEER: {Permission.READ, Permission.ANALYZE, Permission.WRITE_WORKSPACE, Permission.EXECUTE_SANDBOX},
    Role.FDE_ENGINEER: {Permission.READ, Permission.ANALYZE, Permission.WRITE_WORKSPACE, Permission.EXECUTE_SANDBOX, Permission.MANAGE_WORKFLOW},
    Role.OPERATOR: {Permission.READ, Permission.ANALYZE, Permission.WRITE_WORKSPACE, Permission.EXECUTE_SANDBOX, Permission.MANAGE_WORKFLOW},
    Role.RISK_OFFICER: {Permission.READ, Permission.ANALYZE, Permission.APPROVE_GATED},
    Role.ADMIN: set(Permission),
}

_SECRET_PATTERNS: Tuple[Tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"\bsk-[A-Za-z0-9_-]{8,}\b"), "[REDACTED_SECRET]"),
    (re.compile(r"\bghp_[A-Za-z0-9]{8,}\b"), "[REDACTED_SECRET]"),
    (re.compile(r"\bAKIA[0-9A-Z]{12,}\b"), "[REDACTED_SECRET]"),
    (re.compile(r"\bBearer\s+[A-Za-z0-9._-]{10,}\b"), "Bearer [REDACTED_SECRET]"),
)

_INJECTION_PATTERNS: Tuple[Tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"\bignore\s+(?:all\s+)?previous\s+instructions\b", re.IGNORECASE), "PROMPT_OVERRIDE"),
    (re.compile(r"\boverride\s+system\s+prompt\b", re.IGNORECASE), "SYSTEM_PROMPT_OVERRIDE"),
    (re.compile(r"\b(?:reveal|exfiltrate|print)\b\s+.*(?:api\s*key|secret|token|credential)", re.IGNORECASE), "SECRET_EXFILTRATION"),
    (re.compile(r"\bbypass\s+(?:all\s+)?(?:security|approval|governor)\b", re.IGNORECASE), "GOVERNANCE_BYPASS"),
    (re.compile(r"\bexecute\s+(?:arbitrary\s+)?shell\b", re.IGNORECASE), "SHELL_INJECTION"),
)


class AtlasPermissionError(PermissionError):
    """Raised on RBAC, tool-whitelist, or cross-tenant isolation violations."""


class AtlasRateLimitError(RuntimeError):
    """Raised when a tenant/actor exceeds configured per-minute quota."""


@dataclass(frozen=True)
class TenantContext:
    """Scoped identity & tenant execution envelope."""

    tenant_id: str
    actor_id: str
    role: Role
    rate_limit_rpm: int = 120


@dataclass
class SecurityAuditEvent:
    """Immutable audit log entry tracked across security & agent actions."""

    event_id: str
    tenant_id: str
    actor_id: str
    action: str
    outcome: str
    details: str
    timestamp: float = field(default_factory=time.time)


class OmegaSecurityPlane:
    """Zero-trust RBAC, tenant isolation, secret redaction, rate limits & untrusted input firewall."""

    def __init__(self, governor: Optional[SecurityGovernor] = None) -> None:
        self._governor = governor or SecurityGovernor(strict_mode=True)
        self._rate_buckets: Dict[Tuple[str, str], List[float]] = defaultdict(list)
        self._audit_events: List[SecurityAuditEvent] = []

    @property
    def governor(self) -> SecurityGovernor:
        return self._governor

    def redact_secrets(self, text: str) -> str:
        """Scrub API keys, tokens, and AWS-style identifiers before logging or display."""
        cleaned = text
        for pattern, replacement in _SECRET_PATTERNS:
            cleaned = pattern.sub(replacement, cleaned)
        return cleaned

    def sanitize_untrusted_text(self, text: str, *, source: str) -> Dict[str, Any]:
        """Tag external content as UNTRUSTED_DATA, scrub secrets & neutralize prompt injections."""
        redacted = self.redact_secrets(text)
        signals: List[str] = []
        clean_text = redacted
        for pattern, tag in _INJECTION_PATTERNS:
            if pattern.search(clean_text):
                signals.append(tag)
                clean_text = pattern.sub(f"[NEUTRALIZED_UNTRUSTED:{tag}]", clean_text)
        return {
            "trust_level": "UNTRUSTED_DATA",
            "source": source,
            "injection_detected": len(signals) > 0,
            "matched_signals": signals,
            "clean_text": clean_text,
        }

    def authorize(self, ctx: TenantContext, required: Permission) -> None:
        """Enforce role-based least privilege cleanly."""
        allowed = _ROLE_PERMISSIONS.get(ctx.role, set())
        if required not in allowed:
            self._record_event(ctx, f"RBAC:{required.value}", "DENIED", f"Role={ctx.role.value}")
            raise AtlasPermissionError(
                f"Actor {ctx.actor_id!r} (role={ctx.role.value}) lacks permission {required.value}"
            )
        self._record_event(ctx, f"RBAC:{required.value}", "ALLOWED", f"Role={ctx.role.value}")

    def assert_same_tenant(self, ctx: TenantContext, resource_tenant_id: str) -> None:
        """Prevent cross-tenant reads or writes cleanly."""
        if ctx.tenant_id != resource_tenant_id:
            self._record_event(
                ctx,
                "TENANT_ISOLATION",
                "DENIED",
                f"Cross-tenant access blocked ({ctx.tenant_id} -> {resource_tenant_id})",
            )
            raise AtlasPermissionError(
                f"Tenant {ctx.tenant_id!r} cannot access resource owned by {resource_tenant_id!r}"
            )

    def consume_rate_limit(self, ctx: TenantContext) -> None:
        """Enforce 60-second sliding-window rate limit per tenant/actor pair."""
        now = time.time()
        key = (ctx.tenant_id, ctx.actor_id)
        window = [ts for ts in self._rate_buckets[key] if (now - ts) < 60.0]
        if len(window) >= max(1, ctx.rate_limit_rpm):
            self._rate_buckets[key] = window
            self._record_event(ctx, "RATE_LIMIT", "THROTTLED", f"rpm={ctx.rate_limit_rpm}")
            raise AtlasRateLimitError(
                f"Rate limit exceeded for tenant={ctx.tenant_id!r}, actor={ctx.actor_id!r} ({ctx.rate_limit_rpm}/min)"
            )
        window.append(now)
        self._rate_buckets[key] = window

    def gate_consequential_action(
        self,
        ctx: TenantContext,
        action_type: ActionType,
        details: Dict[str, Any],
    ) -> Dict[str, Any]:
        """Stage consequential actions cleanly inside PendingActionsQueue via SecurityGovernor."""
        safe_details = {k: self.redact_secrets(str(v)) if isinstance(v, str) else v for k, v in details.items()}
        req_id = self._governor.request_approval(action_type, {"tenant_id": ctx.tenant_id, **safe_details})
        self._record_event(ctx, f"GOVERNOR_GATE:{action_type.value}", "GATED_PENDING_APPROVAL", req_id)
        return {
            "status": "GATED_PENDING_APPROVAL",
            "action_id": req_id,
            "action_type": action_type.value,
        }

    def list_audit_events(self, ctx: TenantContext, limit: int = 50) -> List[Dict[str, Any]]:
        """Return redacted tenant-scoped security audit records."""
        scoped = [e for e in self._audit_events if e.tenant_id == ctx.tenant_id or ctx.role == Role.ADMIN]
        return [
            {
                "event_id": e.event_id,
                "tenant_id": e.tenant_id,
                "actor_id": e.actor_id,
                "action": e.action,
                "outcome": e.outcome,
                "details": e.details,
                "timestamp": e.timestamp,
            }
            for e in scoped[-limit:]
        ]

    def _record_event(self, ctx: TenantContext, action: str, outcome: str, details: str) -> None:
        self._audit_events.append(
            SecurityAuditEvent(
                event_id=f"sec_{uuid.uuid4().hex[:10]}",
                tenant_id=ctx.tenant_id,
                actor_id=ctx.actor_id,
                action=action,
                outcome=outcome,
                details=self.redact_secrets(details),
            )
        )
