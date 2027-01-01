"""FastAPI routes exposing ECC-compatible harness audit, IOC scan, and memory vault."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import APIRouter, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from omniverse.security.ecc_vault import (
    ECC_MEMORY_INCOMPLETE,
    MEMORY_SCHEMA_VERSION,
    MemoryIncompleteError,
    MemorySecretError,
    MemoryVault,
    MemoryVaultError,
)
from omniverse.security.harness_audit import (
    audit_repository,
    load_ioc_database,
    scan_supply_chain_iocs,
)

ECC_SOURCE_VERSION = "2.2.3"
ECC_SOURCE_COMMIT = "b5aa19e"
DEFAULT_REPO_ROOT = Path(__file__).resolve().parents[4]
DEFAULT_VAULT_ROOT = DEFAULT_REPO_ROOT / ".ecc" / "memory"


class CreateMemoryRequest(BaseModel):
    memory_id: str = Field(..., min_length=1, max_length=96)
    title: str = Field(..., min_length=1, max_length=200)
    body: str = Field(..., min_length=1, max_length=16384)
    tags: list[str] = Field(default_factory=list, max_length=20)
    supersedes: str | None = Field(default=None, max_length=96)


def _serialize_memory(doc: Any) -> dict[str, Any]:
    return {
        "schema": doc.schema,
        "id": doc.memory_id,
        "title": doc.title,
        "body": doc.body,
        "trust": doc.trust,
        "harness": doc.harness,
        "created_at": doc.created_at,
        "tags": list(doc.tags),
        "supersedes": doc.supersedes,
    }


def get_ecc_suite_router(
    *,
    repo_root: Path | None = None,
    vault_root: Path | None = None,
) -> APIRouter:
    """Create the `/api/v1/ecc` router bound to `repo_root` and `vault_root`."""
    effective_repo = (repo_root or DEFAULT_REPO_ROOT).resolve()
    effective_vault = (vault_root or (effective_repo / ".ecc" / "memory")).resolve()

    router = APIRouter(prefix="/ecc", tags=["ECC Harness & Memory Vault"])

    @router.get("/health")
    def ecc_health() -> dict[str, Any]:
        db = load_ioc_database()
        return {
            "status": "operational",
            "ecc_source_version": ECC_SOURCE_VERSION,
            "ecc_source_commit": ECC_SOURCE_COMMIT,
            "memory_schema": MEMORY_SCHEMA_VERSION,
            "ioc_packages": len(db),
            "ioc_versions": sum(len(v) for v in db.values()),
            "vault_trust_policy": "unreviewed-create-only",
        }

    @router.get("/audit")
    def ecc_audit() -> dict[str, Any]:
        report = audit_repository(effective_repo)
        return report.to_dict()

    @router.get("/ioc-scan")
    def ecc_ioc_scan() -> dict[str, Any]:
        result = scan_supply_chain_iocs(effective_repo)
        return result.to_dict()

    @router.get("/memory")
    def ecc_memory_search(q: str = Query(default="", max_length=200)) -> dict[str, Any]:
        vault = MemoryVault(effective_vault, harness="antigravity")
        res = vault.search(q)
        return {
            "schema": MEMORY_SCHEMA_VERSION,
            "query": q,
            "results": [_serialize_memory(d) for d in res.results],
            "scanned_files": res.scanned_files,
            "scanned_bytes": res.scanned_bytes,
            "incomplete": res.incomplete,
            "reason": res.reason,
        }

    @router.post("/memory", status_code=201)
    def ecc_memory_save(body: CreateMemoryRequest) -> Any:
        vault = MemoryVault(effective_vault, harness="antigravity")
        try:
            doc = vault.save(
                body.memory_id,
                body.title,
                body.body,
                tags=body.tags,
                supersedes=body.supersedes,
            )
        except MemorySecretError as exc:
            return JSONResponse(status_code=400, content={"error": "SECRET_REJECTED", "detail": str(exc)})
        except MemoryVaultError as exc:
            msg = str(exc)
            status = 409 if "already exists" in msg else 400
            return JSONResponse(status_code=status, content={"error": "MEMORY_SAVE_FAILED", "detail": msg})
        return _serialize_memory(doc)

    @router.get("/memory/{memory_id}")
    def ecc_memory_read(memory_id: str) -> Any:
        vault = MemoryVault(effective_vault, harness="antigravity")
        try:
            doc = vault.read(memory_id)
        except MemoryIncompleteError as exc:
            return JSONResponse(
                status_code=503,
                content={"error": ECC_MEMORY_INCOMPLETE, "detail": str(exc)},
            )
        except MemoryVaultError as exc:
            msg = str(exc)
            status = 404 if "not found" in msg else 400
            return JSONResponse(status_code=status, content={"error": "MEMORY_READ_FAILED", "detail": msg})
        return _serialize_memory(doc)

    return router
