"""FastAPI routes for searching the indexed public-apis SQLite/FTS5 catalog."""

from __future__ import annotations

from pathlib import Path

from fastapi import APIRouter, HTTPException, Query

from omniverse.public_apis.catalog import DEFAULT_CATALOG_DB, PublicApisCatalog


def get_public_apis_router(db_path: Path | str = DEFAULT_CATALOG_DB) -> APIRouter:
    router = APIRouter(prefix="/public-apis", tags=["Public APIs Catalog"])
    catalog = PublicApisCatalog(db_path=db_path)

    def _require_catalog() -> PublicApisCatalog:
        if not catalog.db_path.exists():
            raise HTTPException(
                status_code=503,
                detail=f"Public APIs catalog DB not built yet: {catalog.db_path}",
            )
        return catalog

    @router.get("/summary")
    def public_apis_summary():
        return _require_catalog().summary()

    @router.get("/categories")
    def public_apis_categories():
        cats = _require_catalog().list_categories()
        return {"count": len(cats), "categories": cats}

    @router.get("/search")
    def public_apis_search(
        q: str = Query(default="", description="Full-text search query"),
        category: str | None = Query(default=None),
        auth: str | None = Query(default=None, description="e.g. No, apiKey, OAuth"),
        https: str | None = Query(default=None, description="Yes or No"),
        cors: str | None = Query(default=None, description="Yes, No, or Unknown"),
        limit: int = Query(default=50, ge=1, le=500),
    ):
        results = _require_catalog().search_apis(
            query=q,
            category=category,
            auth=auth,
            https=https,
            cors=cors,
            limit=limit,
        )
        return {"count": len(results), "results": results}

    @router.get("/mcp-servers")
    def public_apis_mcp_servers(
        q: str = Query(default="", description="Full-text search query"),
        transport: str | None = Query(default=None, description="HTTP or stdio"),
        auth: str | None = Query(default=None, description="e.g. No, apiKey, OAuth"),
        limit: int = Query(default=100, ge=1, le=500),
    ):
        results = _require_catalog().search_mcp_servers(
            query=q,
            transport=transport,
            auth=auth,
            limit=limit,
        )
        return {"count": len(results), "results": results}

    return router
