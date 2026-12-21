"""Tests for public-apis parser, SQLite FTS5 catalog, and FastAPI routes."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

from omniverse.api.routes.public_apis import get_public_apis_router
from omniverse.public_apis import (
    PublicApisCatalog,
    build_catalog,
    parse_public_apis_readme,
)

SAMPLE_README = """# Public APIs

### APILayer APIs
| API | Description | Call this API |
|:---|:---|:---|
| [IPstack](https://ipstack.com) | IP geolocation | [Get Key](https://ipstack.com) |

## MCP Servers

| Name | Description | Auth | Transport | Install |
|:---|:---|:---|:---|:---|
| [Agent Nexus](https://agentnexus.app) | Find agent-callable APIs | No | `HTTP` | [Glama](https://glama.ai/mcp/servers/agent-nexus) |
| [IPstack MCP](https://ipstack.com/mcp) | IP geolocation and threat lookups | `apiKey` | `stdio`, `HTTP` | [Glama](https://glama.ai/mcp/servers/ipstack) |

## Index
* [Finance](#finance)
* [Security](#security)

### Finance
| API | Description | Auth | HTTPS | CORS |
|:---|:---|:---|:---|:---|
| [Alpha Ledger](https://example.com/alpha) | Stock quotes and forex data | `apiKey` | Yes | Yes |
| [OpenFX](https://example.com/openfx) | Free currency conversion rates | No | Yes | Unknown |

### Security
| API | Description | Auth | HTTPS | CORS |
|:---|:---|:---|:---|:---|
| [URLScan](https://urlscan.io) | Website security scanner | No | Yes | Yes |
"""


def test_parse_public_apis_readme(tmp_path: Path) -> None:
    readme = tmp_path / "README.md"
    readme.write_text(SAMPLE_README, encoding="utf-8")

    parsed = parse_public_apis_readme(readme)
    assert parsed.categories == ("Finance", "Security")
    assert len(parsed.apis) == 3
    assert len(parsed.mcp_servers) == 2
    assert parsed.mcp_servers[0].auth == "No"
    assert parsed.mcp_servers[0].transport == "HTTP"
    assert parsed.mcp_servers[1].auth == "apiKey"
    assert parsed.mcp_servers[1].transport == "stdio, HTTP"


def test_build_and_search_catalog(tmp_path: Path) -> None:
    readme = tmp_path / "README.md"
    db_path = tmp_path / "catalog.db"
    readme.write_text(SAMPLE_README, encoding="utf-8")

    summary = build_catalog(readme_path=readme, db_path=db_path)
    assert summary["total_apis"] == 3
    assert summary["total_categories"] == 2
    assert summary["total_mcp_servers"] == 2

    catalog = PublicApisCatalog(db_path)
    cats = catalog.list_categories()
    assert [c["category"] for c in cats] == ["Finance", "Security"]
    assert cats[0]["no_auth_count"] == 1

    # FTS search
    hits = catalog.search_apis(query="currency")
    assert [h["name"] for h in hits] == ["OpenFX"]

    # Filter search
    free_cors = catalog.search_apis(auth="No", cors="Yes")
    assert [h["name"] for h in free_cors] == ["URLScan"]

    # MCP search
    stdio_mcp = catalog.search_mcp_servers(transport="stdio")
    assert [m["name"] for m in stdio_mcp] == ["IPstack MCP"]

    free_mcp = catalog.search_mcp_servers(query="agent", auth="No")
    assert [m["name"] for m in free_mcp] == ["Agent Nexus"]


def test_public_apis_fastapi_routes(tmp_path: Path) -> None:
    readme = tmp_path / "README.md"
    db_path = tmp_path / "catalog.db"
    readme.write_text(SAMPLE_README, encoding="utf-8")
    build_catalog(readme_path=readme, db_path=db_path)

    app = FastAPI()
    app.include_router(get_public_apis_router(db_path=db_path), prefix="/api/v1")
    client = TestClient(app)

    r_sum = client.get("/api/v1/public-apis/summary")
    assert r_sum.status_code == 200
    assert r_sum.json()["total_apis"] == 3

    r_cats = client.get("/api/v1/public-apis/categories")
    assert r_cats.status_code == 200
    assert len(r_cats.json()["categories"]) == 2

    r_search = client.get("/api/v1/public-apis/search", params={"q": "scanner", "auth": "No"})
    assert r_search.status_code == 200
    assert r_search.json()["count"] == 1
    assert r_search.json()["results"][0]["name"] == "URLScan"

    r_mcp = client.get("/api/v1/public-apis/mcp-servers", params={"transport": "HTTP"})
    assert r_mcp.status_code == 200
    assert r_mcp.json()["count"] == 2
