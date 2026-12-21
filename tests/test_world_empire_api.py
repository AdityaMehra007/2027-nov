"""Tests for the unified World GDP, Money Flow & Global Industries FastAPI endpoints."""

from __future__ import annotations

from fastapi.testclient import TestClient

from omniverse.api.app import create_app


def test_world_empire_gdp_and_industries_endpoints() -> None:
    client = TestClient(create_app())

    gdp_resp = client.get("/api/v1/world-empire/gdp")
    assert gdp_resp.status_code == 200
    gdp_data = gdp_resp.json()
    assert len(gdp_data["blocs"]) == 8
    assert float(gdp_data["total_world_gdp_usd_t"]) > 100.0

    ind_resp = client.get("/api/v1/world-empire/industries")
    assert ind_resp.status_code == 200
    ind_data = ind_resp.json()
    assert ind_data["industry_count"] == 12
    assert ind_data["reconciled_collected_revenue_usd"] == "0.00"
    assert ind_data["gate_status"] == "GATED_PENDING_APPROVAL"

    bp_resp = client.get("/api/v1/world-empire/industries/IND-01")
    assert bp_resp.status_code == 200
    assert bp_resp.json()["industry_id"] == "IND-01"

    not_found = client.get("/api/v1/world-empire/industries/IND-999")
    assert not_found.status_code == 404


def test_world_empire_stress_test_and_console_html() -> None:
    client = TestClient(create_app())

    stress_resp = client.post(
        "/api/v1/world-empire/stress-test",
        json={
            "name": "FX + DSO Shock",
            "base_revenue_usd": "1000000.00",
            "cogs_pct": "0.20",
            "opex_usd": "400000.00",
            "base_dso_days": "30",
            "dso_shock_days": "15",
            "gdp_growth_delta_pct": "-1.50",
            "fx_shock_pct": "2.00",
        },
    )
    assert stress_resp.status_code == 200
    body = stress_resp.json()
    assert float(body["stressed_revenue_usd"]) < 1000000.0
    assert body["gate_status"] == "GATED_PENDING_APPROVAL"
    assert body["reconciled_collected_revenue_usd"] == "0.00"

    html_resp = client.get("/world-empire")
    assert html_resp.status_code == 200
    assert "WORLD EMPIRE" in html_resp.text
    assert "runStressTest" in html_resp.text
    assert "inspectIndustry" in html_resp.text


def test_world_empire_ledger_simulate_endpoint() -> None:
    client = TestClient(create_app())
    resp = client.post(
        "/api/v1/world-empire/ledger/simulate",
        json={
            "pipeline_amount_usd": "12500.00",
            "settled_cash_usd": "3500.00",
        },
    )
    assert resp.status_code == 200
    data = resp.json()
    assert data["balanced"] is True
    assert data["total_debits"] == "16000.00"
    assert data["total_credits"] == "16000.00"
    assert data["reconciled_collected_revenue"] == "3500.00"
    assert data["pipeline_value"] == "12500.00"


def test_world_empire_company_build_endpoint() -> None:
    client = TestClient(create_app())
    resp = client.post(
        "/api/v1/world-empire/company/build",
        json={
            "company_name": "Omniverse Sovereign Corp",
            "jurisdiction": "US_DELAWARE_AND_INDIA_GCC",
            "industry_id": "IND-01",
            "initial_authorized_shares": 10000000,
            "seed_capital_usd": "500000.00",
        },
    )
    assert resp.status_code == 200
    body = resp.json()
    assert body["company_name"] == "Omniverse Sovereign Corp"
    assert len(body["departments"]) == 10
    assert body["ledger"]["balanced"] is True
    assert body["ledger"]["reconciled_collected_revenue"] == "0.00"
    assert body["gate_status"] == "GATED_PENDING_APPROVAL"
