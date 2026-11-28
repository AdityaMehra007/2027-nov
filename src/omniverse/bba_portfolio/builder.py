"""Master Orchestrator building all 12 BBA Portfolio Projects, Excel/PPTX/PDF/SQL, Resume, Site & Master Prompt."""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import sqlite3
from pathlib import Path
from typing import Any, Dict, List

from omniverse.bba_portfolio.analytics_builder import (
    compute_all_project_analytics,
    materialize_datasets_and_sqlite,
)
from omniverse.bba_portfolio.catalog import BBA_12_PROJECTS
from omniverse.bba_portfolio.decks_and_memos import build_all_decks_and_pdfs
from omniverse.bba_portfolio.portfolio_site import (
    render_static_portfolio_html,
    write_project_readmes,
    write_resume_html_and_notion,
)
from omniverse.bba_portfolio.prompt_compiler import compile_bba_master_prompt
from omniverse.bba_portfolio.workbooks import build_all_12_workbooks


class BBAPortfolioEngine:
    """Builds and verifies the complete 12-project BBA Interview Portfolio Suite."""

    def build_everything(
        self,
        *,
        output_dir: Path | str = Path("bba_portfolio_suite"),
        candidate_name: str = "Aditya Mehra",
    ) -> Dict[str, Any]:
        """Materialize all 12 projects, datasets, SQLite DB, SQL audits, XLSX, PPTX, PDFs, HTML & V2B prompt."""
        out = Path(output_dir)
        out.mkdir(parents=True, exist_ok=True)

        analytics = compute_all_project_analytics()
        data_res = materialize_datasets_and_sqlite(out, analytics=analytics)
        xlsx_paths = build_all_12_workbooks(out, analytics)
        docs_res = build_all_decks_and_pdfs(out, analytics, candidate_name=candidate_name)
        readme_paths = write_project_readmes(out, analytics)
        site_res = write_resume_html_and_notion(out, analytics, candidate_name=candidate_name)

        index_path = out / "index.html"
        index_path.write_text(render_static_portfolio_html(analytics, candidate_name=candidate_name), encoding="utf-8")

        md_prompt = compile_bba_master_prompt(fmt="markdown", candidate_name=candidate_name, analytics=analytics)
        xml_prompt = compile_bba_master_prompt(fmt="xml", candidate_name=candidate_name, analytics=analytics)
        (out / "BBA_CAREER_V2B_PAST_PRESENT_FUTURE_MASTER_PROMPT.md").write_text(md_prompt["content"], encoding="utf-8")
        (out / "BBA_CAREER_V2B_PAST_PRESENT_FUTURE_MASTER_PROMPT.xml").write_text(xml_prompt["content"], encoding="utf-8")

        # Execute each generated .sql audit script against SQLite DB to verify zero syntax errors
        sql_verified = 0
        con = sqlite3.connect(data_res["db_path"])
        try:
            for sp in data_res["sql_files"]:
                script = Path(sp).read_text(encoding="utf-8")
                stmts = [s.strip() for s in script.split(";") if s.strip()]
                for st in stmts:
                    rows = con.execute(st).fetchall()
                    if not rows:
                        raise RuntimeError(f"SQL verification returned 0 rows for {sp}")
                sql_verified += 1
        finally:
            con.close()

        all_files: List[str] = sorted(
            [str(p.relative_to(out).as_posix()) for p in out.rglob("*") if p.is_file()]
        )
        summary: Dict[str, Any] = {
            "status": "BBA_BUILD_EVERYTHING_COMPLETE",
            "candidate_name": candidate_name,
            "generated_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
            "output_dir": str(out.resolve()),
            "projects_built": len(BBA_12_PROJECTS),
            "xlsx_count": len(xlsx_paths),
            "pptx_count": len(docs_res["pptx"]),
            "pdf_count": len(docs_res["pdf"]),
            "csv_count": len(data_res["csv_files"]),
            "sql_queries_verified": sql_verified,
            "readmes_count": len(readme_paths),
            "total_files": len(all_files) + 1,  # +1 for manifest written below
            "prompt_md_bytes": md_prompt["byte_count"],
            "prompt_xml_bytes": xml_prompt["byte_count"],
            "index_html": str(index_path.resolve()),
            "resume_html": str(site_res["resume_html"].resolve()),
            "files": all_files,
        }
        seal = hashlib.sha256(json.dumps(summary, sort_keys=True).encode("utf-8")).hexdigest()
        summary["manifest_sha256"] = seal
        (out / "BBA_PORTFOLIO_MANIFEST.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
        return summary
