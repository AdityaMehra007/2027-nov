"""Deterministic Markdown parser for public-apis/public-apis README.md."""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from pathlib import Path

_LINK_RE = re.compile(r"^\[([^\]]+)\]\(([^)]+)\)")
_CATEGORY_RE = re.compile(r"^###\s+(.+?)\s*$")
_SECTION_RE = re.compile(r"^##\s+(.+?)\s*$")
_SEPARATOR_RE = re.compile(r"^\|[\s:\-\|]+\|$")


@dataclass(frozen=True)
class ApiEntry:
    name: str
    url: str
    description: str
    auth: str
    https: str
    cors: str
    category: str


@dataclass(frozen=True)
class McpServerEntry:
    name: str
    url: str
    description: str
    auth: str
    transport: str
    install_markdown: str


@dataclass(frozen=True)
class ParsedCatalog:
    apis: tuple[ApiEntry, ...]
    mcp_servers: tuple[McpServerEntry, ...]
    categories: tuple[str, ...]
    source_sha256: str


def _clean_cell(value: str) -> str:
    return value.strip()


def _normalize_auth(raw: str) -> str:
    cleaned = raw.strip().strip("`").strip()
    if not cleaned or cleaned.lower() == "no":
        return "No"
    return cleaned


def _normalize_transport(raw: str) -> str:
    return raw.replace("`", "").strip()


def _split_row(line: str) -> list[str]:
    stripped = line.strip()
    if not stripped.startswith("|"):
        return []
    parts = [p.strip() for p in stripped.strip("|").split("|")]
    return parts


def parse_public_apis_readme(readme_path: Path | str) -> ParsedCatalog:
    """Parse API entries and MCP server rows from a public-apis README.md."""
    path = Path(readme_path)
    raw_bytes = path.read_bytes()
    source_sha256 = hashlib.sha256(raw_bytes).hexdigest()
    text = raw_bytes.decode("utf-8")

    apis: list[ApiEntry] = []
    mcp_servers: list[McpServerEntry] = []
    categories: list[str] = []

    current_section = ""
    current_category = ""
    in_mcp_section = False
    in_api_index = False

    for line in text.splitlines():
        stripped = line.strip()

        sec_match = _SECTION_RE.match(stripped)
        if sec_match:
            current_section = sec_match.group(1).strip()
            in_mcp_section = current_section.lower() == "mcp servers"
            in_api_index = current_section.lower() == "index"
            current_category = ""
            continue

        cat_match = _CATEGORY_RE.match(stripped)
        if cat_match:
            cat_name = cat_match.group(1).strip()
            current_category = cat_name
            in_mcp_section = False
            in_api_index = False
            if cat_name.lower() != "apilayer apis" and cat_name not in categories:
                categories.append(cat_name)
            continue

        if not stripped.startswith("|") or _SEPARATOR_RE.match(stripped):
            continue

        if in_api_index:
            continue

        cols = _split_row(stripped)
        if len(cols) < 5:
            continue

        link_match = _LINK_RE.match(cols[0])
        if not link_match:
            continue

        name = link_match.group(1).strip()
        url = link_match.group(2).strip()
        description = _clean_cell(cols[1])

        if in_mcp_section:
            auth = _normalize_auth(cols[2])
            transport = _normalize_transport(cols[3])
            install_markdown = _clean_cell(cols[4])
            mcp_servers.append(
                McpServerEntry(
                    name=name,
                    url=url,
                    description=description,
                    auth=auth,
                    transport=transport,
                    install_markdown=install_markdown,
                )
            )
            continue

        if not current_category or current_category.lower() == "apilayer apis":
            continue

        auth = _normalize_auth(cols[2])
        https = _clean_cell(cols[3]).strip("`")
        cors = _clean_cell(cols[4]).strip("`")
        if https.lower() not in {"yes", "no"}:
            continue

        apis.append(
            ApiEntry(
                name=name,
                url=url,
                description=description,
                auth=auth,
                https=https,
                cors=cors,
                category=current_category,
            )
        )

    return ParsedCatalog(
        apis=tuple(apis),
        mcp_servers=tuple(mcp_servers),
        categories=tuple(categories),
        source_sha256=source_sha256,
    )
