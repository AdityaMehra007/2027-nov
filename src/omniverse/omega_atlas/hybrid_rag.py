"""Engine 4 Level-10 Upgrade: RBAC-Pre-Filtered Citation-Grounded Hybrid RAG + Abstention."""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import re
import sqlite3
from pathlib import Path
from typing import Any

from omniverse.omega_atlas.security import OmegaSecurityPlane, Permission, TenantContext
from omniverse.omega_atlas.verified_sql import compute_text_embedding, open_sqlite
from pycontrolplane.ai_gateway.semantic_cache import SemanticCache, cosine_similarity

DEFAULT_RAG_DB = Path("data/omega_os_rag.db")
_WORD_RE = re.compile(r"[a-z0-9]{3,}")
_STOPWORDS = frozenset(
    {
        "the", "and", "for", "are", "but", "not", "you", "all", "can", "had",
        "her", "was", "one", "our", "out", "has", "his", "how", "its", "may",
        "say", "she", "too", "use", "who", "why", "did", "get", "into", "more",
        "than", "that", "this", "will", "what", "when", "where", "which", "about",
        "there", "their", "these", "those", "with", "from", "does", "happens",
    }
)


class HybridRAGEngine:
    """BM25(FTS5) + Vector Cosine RRF RAG enforcing SQL tenant/department pre-filter & citations."""

    def __init__(
        self,
        *,
        db_path: Path | str | None = None,
        security: OmegaSecurityPlane | None = None,
    ) -> None:
        self.db_path = Path(db_path) if db_path is not None else DEFAULT_RAG_DB
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.security = security or OmegaSecurityPlane()
        self._caches: dict[tuple[str, str], SemanticCache] = {}
        self._init_schema()

    def _scope_cache(self, tenant_id: str, department: str) -> SemanticCache:
        key = (tenant_id, department)
        cache = self._caches.get(key)
        if cache is None:
            cache = SemanticCache(similarity_threshold=0.96, max_entries=256)
            self._caches[key] = cache
        return cache

    def _connect(self) -> Any:
        return open_sqlite(self.db_path)

    def _init_schema(self) -> None:
        with self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS documents (
                    doc_id TEXT PRIMARY KEY,
                    tenant_id TEXT NOT NULL,
                    department TEXT NOT NULL,
                    filename TEXT NOT NULL,
                    sha256 TEXT NOT NULL,
                    page_count INTEGER NOT NULL DEFAULT 1,
                    created_at TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS document_chunks (
                    rowid_num INTEGER PRIMARY KEY AUTOINCREMENT,
                    chunk_id TEXT UNIQUE NOT NULL,
                    doc_id TEXT NOT NULL,
                    tenant_id TEXT NOT NULL,
                    department TEXT NOT NULL,
                    filename TEXT NOT NULL,
                    page_number INTEGER NOT NULL DEFAULT 1,
                    chunk_index INTEGER NOT NULL,
                    content TEXT NOT NULL,
                    injection_flagged INTEGER NOT NULL DEFAULT 0,
                    embedding_json TEXT NOT NULL,
                    created_at TEXT NOT NULL
                );
                CREATE INDEX IF NOT EXISTS idx_rag_rbac ON document_chunks (tenant_id, department);
                CREATE VIRTUAL TABLE IF NOT EXISTS chunks_fts USING fts5(
                    content, content='document_chunks', content_rowid='rowid_num'
                );
                """
            )
            conn.commit()

    def ingest_document(
        self,
        *,
        ctx: TenantContext,
        department: str,
        filename: str,
        content: str,
        chunk_size: int = 380,
        overlap: int = 60,
    ) -> dict[str, Any]:
        """Sanitize untrusted text, chunk with page metadata, and index deterministically."""
        self.security.authorize(ctx, Permission.EXECUTE_SANDBOX)
        sanitized = self.security.sanitize_untrusted_text(content, source=f"rag:{filename}")
        clean_text = sanitized["clean_text"]
        doc_sha = hashlib.sha256(clean_text.encode("utf-8")).hexdigest()
        doc_id = f"DOC-{doc_sha[:10].upper()}"
        now = dt.datetime.now(dt.UTC).isoformat()

        chunks: list[str] = []
        step = max(80, chunk_size - overlap)
        pos = 0
        while pos < len(clean_text):
            piece = clean_text[pos : pos + chunk_size].strip()
            if piece:
                chunks.append(piece)
            if pos + chunk_size >= len(clean_text):
                break
            pos += step
        if not chunks and clean_text.strip():
            chunks = [clean_text.strip()]

        with self._connect() as conn:
            conn.execute(
                """
                INSERT OR REPLACE INTO documents (doc_id, tenant_id, department, filename, sha256, page_count, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (doc_id, ctx.tenant_id, department.lower(), filename, doc_sha, max(1, len(chunks)), now),
            )
            for idx, ch in enumerate(chunks, start=1):
                cid = f"C-{doc_sha[:6].upper()}-{idx:03d}"
                emb = compute_text_embedding(ch)
                conn.execute(
                    """
                    INSERT OR REPLACE INTO document_chunks (
                        chunk_id, doc_id, tenant_id, department, filename, page_number,
                        chunk_index, content, injection_flagged, embedding_json, created_at
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        cid,
                        doc_id,
                        ctx.tenant_id,
                        department.lower(),
                        filename,
                        idx,
                        idx,
                        ch,
                        1 if sanitized["injection_detected"] else 0,
                        json.dumps(emb),
                        now,
                    ),
                )
            conn.execute("INSERT INTO chunks_fts(chunks_fts) VALUES('rebuild')")
            conn.commit()
        self._caches.pop((ctx.tenant_id, department.lower()), None)
        return {
            "doc_id": doc_id,
            "tenant_id": ctx.tenant_id,
            "department": department.lower(),
            "filename": filename,
            "chunks_indexed": len(chunks),
            "injection_flagged": sanitized["injection_detected"],
            "signals": sanitized["matched_signals"],
        }

    def query(
        self,
        *,
        ctx: TenantContext,
        department: str,
        question: str,
        top_k: int = 5,
    ) -> dict[str, Any]:
        """Pre-filter strictly on (tenant_id, department), rank via RRF, cite chunks or abstain."""
        self.security.authorize(ctx, Permission.READ)
        dept_norm = department.lower()
        q_emb = compute_text_embedding(question)
        cache = self._scope_cache(ctx.tenant_id, dept_norm)
        cache_key = f"{ctx.tenant_id}|{dept_norm}|{top_k}|{question}"
        hit, cached_json, is_sem = cache.get(cache_key, embedding=q_emb)
        if hit and cached_json is not None:
            out = json.loads(cached_json)
            out["cache_hit"] = True
            out["semantic_cache_hit"] = is_sem
            return out

        terms = [t for t in _WORD_RE.findall(question.lower()) if t not in _STOPWORDS]
        fts_expr = " OR ".join(terms[:8]) if terms else "policy"

        with self._connect() as conn:
            lex_rows = conn.execute(
                """
                SELECT d.rowid_num, d.chunk_id, d.filename, d.page_number, d.content, d.embedding_json
                FROM document_chunks d
                JOIN chunks_fts f ON f.rowid = d.rowid_num
                WHERE d.tenant_id = ? AND d.department = ? AND chunks_fts MATCH ?
                LIMIT 20
                """,
                (ctx.tenant_id, dept_norm, fts_expr),
            ).fetchall()
            scoped_rows = conn.execute(
                """
                SELECT rowid_num, chunk_id, filename, page_number, content, embedding_json
                FROM document_chunks
                WHERE tenant_id = ? AND department = ?
                LIMIT 200
                """,
                (ctx.tenant_id, dept_norm),
            ).fetchall()

        if not scoped_rows:
            return {
                "status": "INSUFFICIENT_EVIDENCE",
                "answer": "INSUFFICIENT_EVIDENCE: No authorized documents found for this tenant and department.",
                "citations": [],
                "cache_hit": False,
                "rbac_prefiltered": True,
            }

        rrf: dict[str, float] = {}
        by_cid: dict[str, dict[str, Any]] = {}
        for rank, row in enumerate(lex_rows, start=1):
            cid = str(row["chunk_id"])
            rrf[cid] = rrf.get(cid, 0.0) + 1.0 / (60.0 + rank)
            by_cid[cid] = {
                "chunk_id": cid,
                "filename": row["filename"],
                "page_number": row["page_number"],
                "content": row["content"],
                "lex_hit": True,
            }

        vec_cands: list[tuple[float, sqlite3.Row]] = []
        for row in scoped_rows:
            sim = cosine_similarity(q_emb, json.loads(row["embedding_json"]))
            vec_cands.append((sim, row))
        vec_cands.sort(key=lambda pair: pair[0], reverse=True)
        for rank, (sim, row) in enumerate(vec_cands[:20], start=1):
            cid = str(row["chunk_id"])
            rrf[cid] = rrf.get(cid, 0.0) + 1.0 / (60.0 + rank)
            item = by_cid.setdefault(
                cid,
                {
                    "chunk_id": cid,
                    "filename": row["filename"],
                    "page_number": row["page_number"],
                    "content": row["content"],
                    "lex_hit": False,
                },
            )
            item["cosine"] = round(sim, 4)

        top_cids = sorted(rrf, key=lambda c: rrf[c], reverse=True)[:top_k]
        selected = [{**by_cid[c], "rrf_score": round(rrf[c], 6)} for c in top_cids]

        # Grounding contract check: require lexical/filename stem overlap or strict cosine threshold
        top = selected[0] if selected else {}
        searchable = f"{top.get('filename', '')} {top.get('content', '')}".lower()
        term_hits = sum(
            1
            for t in terms
            if re.search(rf"\b{re.escape(t[:5] if len(t) >= 5 else t)}", searchable)
        )
        top_cos = float(top.get("cosine", 0.0))
        if not selected or (term_hits == 0 and top_cos < 0.72):
            return {
                "status": "INSUFFICIENT_EVIDENCE",
                "answer": "INSUFFICIENT_EVIDENCE: Retrieved chunks do not support a grounded answer.",
                "citations": [],
                "cache_hit": False,
                "rbac_prefiltered": True,
            }

        citations = [
            {
                "chunk_id": ch["chunk_id"],
                "filename": ch["filename"],
                "page_number": ch["page_number"],
                "rrf_score": ch["rrf_score"],
            }
            for ch in selected
        ]
        summary_parts = [
            f"{ch['content'][:220].strip()} [{ch['chunk_id']} | {ch['filename']}:p{ch['page_number']}]"
            for ch in selected[:2]
        ]
        res_payload = {
            "status": "GROUNDED",
            "answer": " ".join(summary_parts),
            "citations": citations,
            "cache_hit": False,
            "rbac_prefiltered": True,
        }
        cache.set(cache_key, json.dumps(res_payload), embedding=q_emb)
        return res_payload
