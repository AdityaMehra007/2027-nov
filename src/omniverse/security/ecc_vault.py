"""ECC v1-compatible local-first, create-only Markdown memory vault.

Implements the core trust and safety contract from `affaan-m/ECC`
`docs/design/ecc-memory-vault.md`:
- Markdown documents with structured header metadata are the source of truth.
- Every document carries `trust: "unreviewed"` (context, never executable policy).
- Writes are strictly create-only (`O_CREAT | O_EXCL`); supersession links replace old notes.
- Known credential and private-key shapes are rejected before write (best-effort backstop).
- Symbolic links and path traversal outside the vault root are rejected.
- Scans obey a shared byte budget (default 16 MiB); direct reads fail closed with
  `ECC_MEMORY_INCOMPLETE` when a scan is truncated or contains invalid/unreadable files.
"""

from __future__ import annotations

import json
import os
import re
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

MEMORY_SCHEMA_VERSION = "ecc.memory.v1"
ECC_MEMORY_INCOMPLETE = "ECC_MEMORY_INCOMPLETE"
DEFAULT_MAX_SCAN_BYTES = 16 * 1024 * 1024

_ID_RE = re.compile(r"^[a-z0-9][a-z0-9_-]{0,95}$")
_HARNESS_RE = re.compile(r"^[a-z0-9][a-z0-9_-]{0,63}$")
_FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n?(.*)\Z", re.DOTALL)

# Best-effort credential/private-key backstop patterns (not a complete secret classifier).
_SECRET_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("private_key_block", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
    ("openai_or_anthropic_key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("github_classic_token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("github_fine_grained_pat", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("aws_access_key_id", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("google_api_key", re.compile(r"\bAIza[0-9A-Za-z_-]{30,}\b")),
    ("slack_token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{16,}\b")),
)


class MemoryVaultError(ValueError):
    """Base error raised by the ECC-compatible memory vault."""


class MemorySecretError(MemoryVaultError):
    """Raised when a document appears to contain a credential or private key."""


class MemoryIncompleteError(MemoryVaultError):
    """Raised when a direct read cannot prove completeness over the vault scan."""

    def __init__(self, message: str, code: str = ECC_MEMORY_INCOMPLETE) -> None:
        super().__init__(message)
        self.code = code


@dataclass(frozen=True)
class MemoryDocument:
    """Validated `ecc.memory.v1` Markdown document."""

    schema: str
    memory_id: str
    title: str
    body: str
    trust: str
    harness: str
    created_at: str
    tags: tuple[str, ...]
    supersedes: str | None
    path: Path


@dataclass(frozen=True)
class MemorySearchResult:
    """Bounded lexical search output with completeness diagnostics."""

    results: tuple[MemoryDocument, ...]
    scanned_files: int
    scanned_bytes: int
    incomplete: bool
    reason: str = ""


def _detect_secret_shape(text: str) -> str | None:
    for label, pattern in _SECRET_PATTERNS:
        if pattern.search(text):
            return label
    return None


def _validate_id(memory_id: str) -> str:
    if not isinstance(memory_id, str) or not _ID_RE.fullmatch(memory_id):
        raise MemoryVaultError(
            "Invalid memory_id: must match ^[a-z0-9][a-z0-9_-]{0,95}$"
        )
    return memory_id


def _validate_harness(harness: str) -> str:
    if not isinstance(harness, str) or not _HARNESS_RE.fullmatch(harness):
        raise MemoryVaultError(
            "Invalid harness identity: must be lowercase alphanumeric/hyphen/underscore"
        )
    return harness


def _format_document(
    *,
    memory_id: str,
    title: str,
    body: str,
    harness: str,
    created_at: str,
    tags: tuple[str, ...],
    supersedes: str | None,
) -> str:
    # Store frontmatter values as JSON strings so round-trip parsing needs zero YAML deps.
    lines = [
        "---",
        f"schema: {json.dumps(MEMORY_SCHEMA_VERSION)}",
        f"id: {json.dumps(memory_id)}",
        f"title: {json.dumps(title)}",
        'trust: "unreviewed"',
        f"harness: {json.dumps(harness)}",
        f"created_at: {json.dumps(created_at)}",
        f"tags: {json.dumps(list(tags))}",
    ]
    if supersedes is not None:
        lines.append(f"supersedes: {json.dumps(supersedes)}")
    lines.append("---")
    lines.append(body.rstrip("\n") + "\n")
    return "\n".join(lines)


def _parse_document(raw: str, path: Path) -> MemoryDocument:
    match = _FRONTMATTER_RE.match(raw)
    if not match:
        raise MemoryVaultError(f"Missing frontmatter in {path.name}")
    header_raw, body = match.group(1), match.group(2).rstrip("\n")
    meta: dict[str, object] = {}
    for line in header_raw.splitlines():
        if not line.strip():
            continue
        if ":" not in line:
            raise MemoryVaultError(f"Malformed frontmatter line in {path.name}")
        key, val = line.split(":", 1)
        try:
            meta[key.strip()] = json.loads(val.strip())
        except json.JSONDecodeError as exc:
            raise MemoryVaultError(f"Invalid frontmatter value for {key.strip()} in {path.name}") from exc

    if meta.get("schema") != MEMORY_SCHEMA_VERSION:
        raise MemoryVaultError(f"Unsupported schema in {path.name}")
    if meta.get("trust") != "unreviewed":
        raise MemoryVaultError(f"Unexpected trust value in {path.name}")

    memory_id = str(meta.get("id") or "")
    _validate_id(memory_id)
    title = str(meta.get("title") or "")
    harness = _validate_harness(str(meta.get("harness") or ""))
    created_at = str(meta.get("created_at") or "")
    raw_tags = meta.get("tags", [])
    if not isinstance(raw_tags, list) or not all(isinstance(t, str) for t in raw_tags):
        raise MemoryVaultError(f"Invalid tags in {path.name}")
    supersedes_val = meta.get("supersedes")
    if supersedes_val is not None:
        supersedes_val = _validate_id(str(supersedes_val))

    return MemoryDocument(
        schema=MEMORY_SCHEMA_VERSION,
        memory_id=memory_id,
        title=title,
        body=body,
        trust="unreviewed",
        harness=harness,
        created_at=created_at,
        tags=tuple(raw_tags),
        supersedes=supersedes_val,
        path=path,
    )


class MemoryVault:
    """Create-only, symlink-safe Markdown memory vault implementing `ecc.memory.v1`."""

    def __init__(
        self,
        root: Path,
        *,
        harness: str = "antigravity",
        max_scan_bytes: int = DEFAULT_MAX_SCAN_BYTES,
    ) -> None:
        if max_scan_bytes <= 0:
            raise MemoryVaultError("max_scan_bytes must be positive")
        self.root = Path(root)
        self.harness = _validate_harness(harness)
        self.max_scan_bytes = max_scan_bytes

    def _safe_target(self, memory_id: str) -> Path:
        valid_id = _validate_id(memory_id)
        root_resolved = self.root.resolve()
        target = (root_resolved / f"{valid_id}.md").resolve()
        if target.parent != root_resolved:
            raise MemoryVaultError("Path traversal rejected")
        return target

    def save(
        self,
        memory_id: str,
        title: str,
        body: str,
        *,
        tags: list[str] | tuple[str, ...] = (),
        supersedes: str | None = None,
    ) -> MemoryDocument:
        """Create a new memory document. Never overwrites existing IDs."""
        valid_id = _validate_id(memory_id)
        if not title or not title.strip():
            raise MemoryVaultError("title must be non-empty")
        if supersedes is not None:
            supersedes = _validate_id(supersedes)

        combined = "\n".join((title, body, *tags))
        secret_hit = _detect_secret_shape(combined)
        if secret_hit is not None:
            raise MemorySecretError(
                f"Refused to save memory containing suspected secret ({secret_hit})"
            )

        self.root.mkdir(parents=True, exist_ok=True)
        if self.root.is_symlink():
            raise MemoryVaultError("Vault root must not be a symbolic link")

        target = self._safe_target(valid_id)
        created_at = datetime.now(UTC).isoformat()
        clean_tags = tuple(t.strip() for t in tags if t.strip())
        rendered = _format_document(
            memory_id=valid_id,
            title=title.strip(),
            body=body,
            harness=self.harness,
            created_at=created_at,
            tags=clean_tags,
            supersedes=supersedes,
        )
        encoded = rendered.encode("utf-8")

        flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
        if hasattr(os, "O_NOFOLLOW"):
            flags |= os.O_NOFOLLOW
        try:
            fd = os.open(target, flags, 0o600)
        except FileExistsError as exc:
            raise MemoryVaultError(f"Memory '{valid_id}' already exists (create-only)") from exc
        with os.fdopen(fd, "wb") as handle:
            handle.write(encoded)

        return MemoryDocument(
            schema=MEMORY_SCHEMA_VERSION,
            memory_id=valid_id,
            title=title.strip(),
            body=body.rstrip("\n"),
            trust="unreviewed",
            harness=self.harness,
            created_at=created_at,
            tags=clean_tags,
            supersedes=supersedes,
            path=target,
        )

    def _scan_all(self) -> tuple[list[MemoryDocument], int, int, bool, str]:
        if not self.root.exists():
            return [], 0, 0, False, ""
        if self.root.is_symlink():
            return [], 0, 0, True, "vault root is a symbolic link"

        docs: list[MemoryDocument] = []
        scanned_files = 0
        scanned_bytes = 0
        incomplete = False
        reasons: list[str] = []

        for entry in sorted(self.root.iterdir(), key=lambda p: p.name):
            if not entry.name.endswith(".md"):
                continue
            if entry.is_symlink():
                incomplete = True
                reasons.append(f"symlink rejected: {entry.name}")
                continue
            try:
                size = entry.stat().st_size
            except OSError as exc:
                incomplete = True
                reasons.append(f"unreadable stat: {entry.name} ({exc})")
                continue

            if scanned_bytes + size > self.max_scan_bytes:
                incomplete = True
                reasons.append(
                    f"scan budget exceeded ({self.max_scan_bytes} bytes) at {entry.name}"
                )
                break

            try:
                raw_bytes = entry.read_bytes()
            except OSError as exc:
                incomplete = True
                reasons.append(f"unreadable file: {entry.name} ({exc})")
                continue

            scanned_bytes += len(raw_bytes)
            scanned_files += 1
            try:
                raw_text = raw_bytes.decode("utf-8")
                docs.append(_parse_document(raw_text, entry))
            except (UnicodeDecodeError, MemoryVaultError) as exc:
                incomplete = True
                reasons.append(f"invalid document: {entry.name} ({exc})")

        return docs, scanned_files, scanned_bytes, incomplete, "; ".join(reasons)

    def read(self, memory_id: str) -> MemoryDocument:
        """Read one document by ID after proving a complete, clean vault scan."""
        valid_id = _validate_id(memory_id)
        docs, _count, _bytes, incomplete, reason = self._scan_all()
        if incomplete:
            raise MemoryIncompleteError(
                f"{ECC_MEMORY_INCOMPLETE}: {reason}",
                code=ECC_MEMORY_INCOMPLETE,
            )
        matches = [d for d in docs if d.memory_id == valid_id]
        if not matches:
            raise MemoryVaultError(f"Memory '{valid_id}' not found")
        if len(matches) > 1:
            raise MemoryIncompleteError(
                f"{ECC_MEMORY_INCOMPLETE}: duplicate memory id '{valid_id}'",
                code=ECC_MEMORY_INCOMPLETE,
            )
        return matches[0]

    def search(self, query: str) -> MemorySearchResult:
        """Bounded case-insensitive lexical search over title, body, tags, and ID."""
        tokens = [t.lower() for t in re.split(r"\s+", query.strip()) if t]
        docs, scanned_files, scanned_bytes, incomplete, reason = self._scan_all()
        if not tokens:
            return MemorySearchResult(tuple(docs), scanned_files, scanned_bytes, incomplete, reason)

        scored: list[tuple[int, MemoryDocument]] = []
        for doc in docs:
            haystack = " ".join((doc.memory_id, doc.title, doc.body, " ".join(doc.tags))).lower()
            hits = sum(1 for tok in tokens if tok in haystack)
            if hits == len(tokens):
                scored.append((hits, doc))

        scored.sort(key=lambda item: item[1].memory_id)
        return MemorySearchResult(
            results=tuple(doc for _score, doc in scored),
            scanned_files=scanned_files,
            scanned_bytes=scanned_bytes,
            incomplete=incomplete,
            reason=reason,
        )
