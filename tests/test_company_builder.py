"""Tests for the Full Company Operating System Builder."""

from __future__ import annotations

from decimal import Decimal

import pytest

from omniverse.enterprise.company_builder import (
    CompanyBlueprintRequest,
    FullCompanyBuilder,
)


def test_build_full_company_blueprint() -> None:
    builder = FullCompanyBuilder()
    req = CompanyBlueprintRequest(
        company_name="Aether Sovereign Labs",
        jurisdiction="US_DELAWARE_AND_INDIA_GCC",
        industry_id="IND-02",
        initial_authorized_shares=10_000_000,
        seed_capital_usd=Decimal("250000.00"),
    )
    company = builder.build_company(req)

    assert company["company_name"] == "Aether Sovereign Labs"
    assert company["industry"]["industry_id"] == "IND-02"
    assert len(company["departments"]) == 10
    assert company["cap_table"]["total_shares"] == 10_000_000
    assert company["cap_table"]["founders_pct"] == Decimal("70.00")
    assert company["cap_table"]["esop_pool_pct"] == Decimal("15.00")
    assert company["cap_table"]["investor_reserve_pct"] == Decimal("15.00")
    assert len(company["compliance_instruments"]) >= 6
    assert company["ledger"]["balanced"] is True
    assert company["ledger"]["reconciled_collected_revenue"] == Decimal("0.00")
    assert company["gate_status"] == "GATED_PENDING_APPROVAL"


def test_reject_invalid_share_count() -> None:
    builder = FullCompanyBuilder()
    with pytest.raises(ValueError, match="initial_authorized_shares"):
        builder.build_company(
            CompanyBlueprintRequest(
                company_name="Zero Shares Co",
                jurisdiction="INDIA_PVT_LTD",
                industry_id="IND-01",
                initial_authorized_shares=0,
                seed_capital_usd=Decimal("1000.00"),
            )
        )
