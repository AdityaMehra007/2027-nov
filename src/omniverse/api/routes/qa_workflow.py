"""FastAPI routes & Interactive War Room HTML for PROJECT OMEGA V13B 1,000-QA Bank & 100 Workflows OS."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from omniverse.qa_workflow_os.prompt_compiler import (
    compile_standalone_portable_qa_workflow_prompt,
    compile_v13b_qa_workflow_prompt,
)
from omniverse.qa_workflow_os.workflow_engine import (
    QAWorkflowAutomationOS,
    render_qa_workflow_html,
)


class QAWorkflowBuildRequest(BaseModel):
    output_dir: str = "qa_workflow_suite"


def get_qa_workflow_router() -> APIRouter:
    """Create FastAPI router exposing /api/v1/qa-workflows/* endpoints."""
    router = APIRouter(prefix="/qa-workflows", tags=["Project Omega V13B 1,000-QA Bank & 100 Workflows OS"])
    eng = QAWorkflowAutomationOS()

    @router.get("/overview")
    def get_overview() -> dict[str, Any]:
        return eng.get_overview()

    @router.get("/search")
    def search_qa(
        query: str = Query(default="SecurityGovernor"),
        category: str | None = Query(default=None),
        limit: int = Query(default=10, ge=1, le=100),
    ) -> dict[str, Any]:
        results = eng.search_qa(query=query, category=category, limit=limit)
        return {"query": query, "count": len(results), "results": results}

    @router.get("/do-all-work")
    def do_all_work(hitl_approved: bool = Query(default=False)) -> dict[str, Any]:
        return eng.do_all_work(hitl_approved=hitl_approved, output_dir=None)

    @router.get("/portable-prompt")
    def get_portable_prompt(include_body: bool = Query(default=False)) -> dict[str, Any]:
        res = compile_standalone_portable_qa_workflow_prompt(repo_root=eng.repo_root)
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    @router.get("/prompt")
    def get_prompt(fmt: str = Query(default="markdown"), include_body: bool = Query(default=False)) -> dict[str, Any]:
        try:
            res = compile_v13b_qa_workflow_prompt(fmt=fmt, repo_root=eng.repo_root)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        return res if include_body else {k: v for k, v in res.items() if k != "content"}

    @router.post("/build-everything")
    def build_everything(req: QAWorkflowBuildRequest) -> dict[str, Any]:
        return eng.build_everything(output_dir=req.output_dir)

    return router


def render_qa_workflow_html_response() -> HTMLResponse:
    """Serve interactive V13B 1,000-QA FTS5 Explorer & 100-Workflow Automation War Room HTML."""
    return HTMLResponse(content=render_qa_workflow_html())
