"""FastAPI routes exposing NOCA-inspired security primitives."""

from __future__ import annotations

import sys
from typing import Any

from fastapi import APIRouter
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from omniverse.security import (
    GuardrailsConfig,
    is_valid_reference,
    preflight_input_guardrail,
    validate_guardrails_endpoint,
)


class ValidateReferenceRequest(BaseModel):
    reference: str = Field(..., min_length=1, max_length=256)


class ValidateEndpointRequest(BaseModel):
    guardrails_url: str = Field(..., min_length=1, max_length=512)
    router_url: str = Field(..., min_length=1, max_length=512)


class GuardrailPreflightRequest(BaseModel):
    path: str = Field(default="/v1/chat/completions")
    payload: dict[str, Any] = Field(default_factory=dict)
    enabled: bool = Field(default=False)
    guardrails_url: str = Field(default="http://127.0.0.1:8000")
    model: str = Field(default="nvidia/nemotron-3-ultra-550b-a55b")
    config_id: str = Field(default="noca-input")
    timeout_seconds: float = Field(default=10.0, gt=0, le=60)


def get_security_noca_router() -> APIRouter:
    router = APIRouter(prefix="/security", tags=["NOCA Security Primitives"])

    @router.get("/health")
    def security_health():
        return {
            "status": "operational",
            "reference_schema": "ocu1",
            "dpapi_supported": sys.platform == "win32",
            "guardrails_mode": "fail-closed",
        }

    @router.post("/credentials/validate-reference")
    def validate_reference(body: ValidateReferenceRequest):
        valid = is_valid_reference(body.reference)
        return {
            "valid": valid,
            "schema": "ocu1" if valid else None,
        }

    @router.post("/guardrails/validate-endpoint")
    def validate_endpoint(body: ValidateEndpointRequest):
        try:
            validate_guardrails_endpoint(body.guardrails_url, body.router_url)
        except ValueError as exc:
            return JSONResponse(
                status_code=400,
                content={"valid": False, "error": str(exc)},
            )
        return {"valid": True}

    @router.post("/guardrails/preflight")
    def guardrails_preflight(body: GuardrailPreflightRequest):
        cfg = GuardrailsConfig(
            enabled=body.enabled,
            url=body.guardrails_url,
            model=body.model,
            config_id=body.config_id,
            timeout_seconds=body.timeout_seconds,
        )
        decision = preflight_input_guardrail(body.path, body.payload, cfg)
        return JSONResponse(
            status_code=decision.status_code,
            content={
                "allowed": decision.allowed,
                "verdict": decision.verdict,
                "error_code": decision.error_code,
                "message": decision.message,
            },
        )

    return router
