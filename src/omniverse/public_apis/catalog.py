"""SQLite WAL + FTS5 searchable catalog for public-apis/public-apis."""

from __future__ import annotations

import json
import sqlite3
import subprocess
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from omniverse.public_apis.parser import ParsedCatalog, parse_public_apis_readme

DEFAULT_SOURCE_README = Path("public-apis/README.md")
DEFAULT_CATALOG_DB = Path("data/public_apis.db")


def _detect_git_commit(readme_path: Path) -> str:
    repo_dir = readme_path.resolve().parent
    if not (repo_dir / ".git").exists():
        return "unknown"
    try:
        proc = subprocess.run(
            ["git", "-C", str(repo_dir), "rev-parse", "--short", "HEAD"],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        return proc.stdout.strip() or "unknown"
    except (OSError, subprocess.SubprocessError):
        return "unknown"


def _fts_query(raw: str) -> str:
    tokens = [tok for tok in raw.strip().split() if tok]
    if not tokens:
        return ""
    escaped = ['"' + tok.replace('"', '""') + '"' for tok in tokens]
    return " AND ".join(escaped)


class PublicApisCatalog:
    """Read/search interface over the indexed public-apis SQLite/FTS5 database."""

    def __init__(self, db_path: Path | str = DEFAULT_CATALOG_DB) -> None:
        self.db_path = Path(db_path)

    def _connect(self) -> sqlite3.Connection:
        if not self.db_path.exists():
            raise FileNotFoundError(
                f"Public APIs catalog DB not found at {self.db_path}. Run build_catalog() first."
            )
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def summary(self) -> dict[str, Any]:
        with self._connect() as conn:
            meta_rows = conn.execute("SELECT key, value FROM catalog_meta").fetchall()
            meta = {row["key"]: row["value"] for row in meta_rows}
            api_count = conn.execute("SELECT COUNT(*) FROM apis").fetchone()[0]
            mcp_count = conn.execute("SELECT COUNT(*) FROM mcp_servers").fetchone()[0]
            cat_count = conn.execute("SELECT COUNT(DISTINCT category) FROM apis").fetchone()[0]
            auth_rows = conn.execute(
                "SELECT auth, COUNT(*) AS cnt FROM apis GROUP BY auth ORDER BY cnt DESC"
            ).fetchall()
            https_rows = conn.execute(
                "SELECT https, COUNT(*) AS cnt FROM apis GROUP BY https ORDER BY cnt DESC"
            ).fetchall()
            cors_rows = conn.execute(
                "SELECT cors, COUNT(*) AS cnt FROM apis GROUP BY cors ORDER BY cnt DESC"
            ).fetchall()
            mcp_auth_rows = conn.execute(
                "SELECT auth, COUNT(*) AS cnt FROM mcp_servers GROUP BY auth ORDER BY cnt DESC"
            ).fetchall()
            mcp_transport_rows = conn.execute(
                "SELECT transport, COUNT(*) AS cnt FROM mcp_servers GROUP BY transport ORDER BY cnt DESC"
            ).fetchall()
        return {
            "db_path": str(self.db_path),
            "source_commit": meta.get("source_commit", "unknown"),
            "source_sha256": meta.get("source_sha256", ""),
            "indexed_at": meta.get("indexed_at", ""),
            "total_apis": api_count,
            "total_categories": cat_count,
            "total_mcp_servers": mcp_count,
            "api_auth_counts": {row["auth"]: row["cnt"] for row in auth_rows},
            "api_https_counts": {row["https"]: row["cnt"] for row in https_rows},
            "api_cors_counts": {row["cors"]: row["cnt"] for row in cors_rows},
            "mcp_auth_counts": {row["auth"]: row["cnt"] for row in mcp_auth_rows},
            "mcp_transport_counts": {row["transport"]: row["cnt"] for row in mcp_transport_rows},
        }

    def list_categories(self) -> list[dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT category,
                       COUNT(*) AS count,
                       SUM(CASE WHEN auth = 'No' THEN 1 ELSE 0 END) AS no_auth_count,
                       SUM(CASE WHEN https = 'Yes' THEN 1 ELSE 0 END) AS https_count
                FROM apis
                GROUP BY category
                ORDER BY category ASC
                """
            ).fetchall()
        return [dict(row) for row in rows]

    def search_apis(
        self,
        query: str = "",
        category: str | None = None,
        auth: str | None = None,
        https: str | None = None,
        cors: str | None = None,
        limit: int = 50,
    ) -> list[dict[str, Any]]:
        bounded_limit = max(1, min(int(limit), 500))
        conditions: list[str] = []
        params: list[Any] = []

        if category:
            conditions.append("LOWER(a.category) = LOWER(?)")
            params.append(category.strip())
        if auth:
            conditions.append("LOWER(a.auth) = LOWER(?)")
            params.append(auth.strip())
        if https:
            conditions.append("LOWER(a.https) = LOWER(?)")
            params.append(https.strip())
        if cors:
            conditions.append("LOWER(a.cors) = LOWER(?)")
            params.append(cors.strip())

        fts = _fts_query(query)
        with self._connect() as conn:
            if fts:
                conditions.append("apis_fts MATCH ?")
                params.append(fts)
                where = " AND ".join(conditions)
                sql = f"""
                    SELECT a.id, a.name, a.url, a.description, a.auth, a.https, a.cors, a.category
                    FROM apis_fts
                    JOIN apis a ON a.id = apis_fts.rowid
                    WHERE {where}
                    ORDER BY bm25(apis_fts), a.name ASC
                    LIMIT ?
                """
            else:
                where = ("WHERE " + " AND ".join(conditions)) if conditions else ""
                sql = f"""
                    SELECT a.id, a.name, a.url, a.description, a.auth, a.https, a.cors, a.category
                    FROM apis a
                    {where}
                    ORDER BY a.category ASC, a.name ASC
                    LIMIT ?
                """
            params.append(bounded_limit)
            rows = conn.execute(sql, params).fetchall()
        return [dict(row) for row in rows]

    def search_mcp_servers(
        self,
        query: str = "",
        transport: str | None = None,
        auth: str | None = None,
        limit: int = 100,
    ) -> list[dict[str, Any]]:
        bounded_limit = max(1, min(int(limit), 500))
        conditions: list[str] = []
        params: list[Any] = []

        if transport:
            conditions.append("LOWER(m.transport) LIKE LOWER(?)")
            params.append(f"%{transport.strip()}%")
        if auth:
            conditions.append("LOWER(m.auth) = LOWER(?)")
            params.append(auth.strip())

        fts = _fts_query(query)
        with self._connect() as conn:
            if fts:
                conditions.append("mcp_servers_fts MATCH ?")
                params.append(fts)
                where = " AND ".join(conditions)
                sql = f"""
                    SELECT m.id, m.name, m.url, m.description, m.auth, m.transport, m.install_markdown
                    FROM mcp_servers_fts
                    JOIN mcp_servers m ON m.id = mcp_servers_fts.rowid
                    WHERE {where}
                    ORDER BY bm25(mcp_servers_fts), m.name ASC
                    LIMIT ?
                """
            else:
                where = ("WHERE " + " AND ".join(conditions)) if conditions else ""
                sql = f"""
                    SELECT m.id, m.name, m.url, m.description, m.auth, m.transport, m.install_markdown
                    FROM mcp_servers m
                    {where}
                    ORDER BY m.name ASC
                    LIMIT ?
                """
            params.append(bounded_limit)
            rows = conn.execute(sql, params).fetchall()
        return [dict(row) for row in rows]


def build_catalog(
    readme_path: Path | str = DEFAULT_SOURCE_README,
    db_path: Path | str = DEFAULT_CATALOG_DB,
) -> dict[str, Any]:
    """Parse README.md and rebuild the SQLite WAL + FTS5 catalog atomically."""
    readme = Path(readme_path)
    target_db = Path(db_path)
    target_db.parent.mkdir(parents=True, exist_ok=True)

    parsed: ParsedCatalog = parse_public_apis_readme(readme)
    source_commit = _detect_git_commit(readme)
    indexed_at = datetime.now(UTC).isoformat()

    tmp_db = target_db.with_suffix(".db.tmp")
    if tmp_db.exists():
        tmp_db.unlink()

    conn = sqlite3.connect(tmp_db)
    try:
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.executescript(
            """
            CREATE TABLE catalog_meta (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            );

            CREATE TABLE apis (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                url TEXT NOT NULL,
                description TEXT NOT NULL,
                auth TEXT NOT NULL,
                https TEXT NOT NULL,
                cors TEXT NOT NULL,
                category TEXT NOT NULL
            );

            CREATE INDEX idx_apis_category ON apis(category);
            CREATE INDEX idx_apis_auth ON apis(auth);

            CREATE VIRTUAL TABLE apis_fts USING fts5(
                name,
                description,
                category,
                content='apis',
                content_rowid='id'
            );

            CREATE TABLE mcp_servers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                url TEXT NOT NULL,
                description TEXT NOT NULL,
                auth TEXT NOT NULL,
                transport TEXT NOT NULL,
                install_markdown TEXT NOT NULL
            );

            CREATE VIRTUAL TABLE mcp_servers_fts USING fts5(
                name,
                description,
                transport,
                content='mcp_servers',
                content_rowid='id'
            );
            """
        )

        conn.executemany(
            """
            INSERT INTO apis (name, url, description, auth, https, cors, category)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            [
                (a.name, a.url, a.description, a.auth, a.https, a.cors, a.category)
                for a in parsed.apis
            ],
        )
        conn.execute("INSERT INTO apis_fts(apis_fts) VALUES('rebuild');")

        conn.executemany(
            """
            INSERT INTO mcp_servers (name, url, description, auth, transport, install_markdown)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            [
                (m.name, m.url, m.description, m.auth, m.transport, m.install_markdown)
                for m in parsed.mcp_servers
            ],
        )
        conn.execute("INSERT INTO mcp_servers_fts(mcp_servers_fts) VALUES('rebuild');")

        conn.executemany(
            "INSERT INTO catalog_meta (key, value) VALUES (?, ?)",
            [
                ("source_readme", str(readme)),
                ("source_commit", source_commit),
                ("source_sha256", parsed.source_sha256),
                ("indexed_at", indexed_at),
                ("categories_json", json.dumps(list(parsed.categories))),
            ],
        )
        conn.commit()
    finally:
        conn.close()

    tmp_db.replace(target_db)
    return PublicApisCatalog(target_db).summary()
