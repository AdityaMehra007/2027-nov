"""Tests for the interactive /public-apis HTML Explorer UI."""

from __future__ import annotations

from fastapi import FastAPI
from fastapi.testclient import TestClient

from omniverse.public_apis.explorer_ui import render_public_apis_explorer_html


def test_public_apis_explorer_ui_renders_cleanly() -> None:
    app = FastAPI()

    @app.get("/public-apis")
    def explorer():
        return render_public_apis_explorer_html()

    client = TestClient(app)
    res = client.get("/public-apis")
    assert res.status_code == 200
    assert "text/html" in res.headers["content-type"]
    body = res.text
    assert "Public APIs &amp; MCP Explorer" in body
    assert "/api/v1/public-apis" in body
    assert "MCP Servers" in body
    # Self-contained: zero external CDN script tags
    assert "https://cdn." not in body
