"""India FY 2025-26 / 2026-27 Tax Engine (87A 12L Rebate, Marginal Relief, 44ADA, 115BAA, GST) & Global FX/PPP."""

from __future__ import annotations

from typing import Any

AS_OF_DATE_TAX_FX = "2026-12-02"

# FY 2025-26 / 2026-27 New Tax Regime Slabs (Individual Resident)
_NEW_REGIME_SLABS: tuple[tuple[float, float], ...] = (
    (400_000.0, 0.00),
    (400_000.0, 0.05),
    (400_000.0, 0.10),
    (400_000.0, 0.15),
    (400_000.0, 0.20),
    (400_000.0, 0.25),
    (float("inf"), 0.30),
)

_SURCHARGE_TIERS: tuple[tuple[float, float], ...] = (
    (20_000_000.0, 0.25),
    (10_000_000.0, 0.15),
    (5_000_000.0, 0.10),
)

DEFAULT_FX_RATES_INR: dict[str, dict[str, Any]] = {
    "USD": {"rate_inr": 92.50, "ppp_factor": 3.40, "label": "United States Dollar"},
    "GBP": {"rate_inr": 117.00, "ppp_factor": 3.70, "label": "British Pound"},
    "EUR": {"rate_inr": 98.50, "ppp_factor": 3.20, "label": "Eurozone Euro"},
    "AED": {"rate_inr": 25.18, "ppp_factor": 2.40, "label": "UAE Dirham"},
    "SGD": {"rate_inr": 68.80, "ppp_factor": 2.90, "label": "Singapore Dollar"},
    "AUD": {"rate_inr": 60.20, "ppp_factor": 3.10, "label": "Australian Dollar"},
    "CAD": {"rate_inr": 65.80, "ppp_factor": 3.00, "label": "Canadian Dollar"},
    "JPY": {"rate_inr": 0.61, "ppp_factor": 2.60, "label": "Japanese Yen"},
    "KRW": {"rate_inr": 0.066, "ppp_factor": 2.30, "label": "South Korean Won"},
    "CNY": {"rate_inr": 12.75, "ppp_factor": 1.80, "label": "Chinese Yuan"},
}


def _compute_slab_tax(taxable_inr: float) -> float:
    remaining = max(0.0, taxable_inr)
    tax = 0.0
    for width, rate in _NEW_REGIME_SLABS:
        chunk = min(remaining, width)
        tax += chunk * rate
        remaining -= chunk
        if remaining <= 0.0:
            break
    return tax


def _compute_surcharge(taxable_inr: float, base_tax: float) -> float:
    for threshold, rate in _SURCHARGE_TIERS:
        if taxable_inr > threshold:
            return base_tax * rate
    return 0.0


def calculate_india_new_regime_tax(
    annual_income_inr: float,
    *,
    is_salaried: bool = True,
) -> dict[str, Any]:
    """Calculate India FY 2025-26 / 2026-27 New Tax Regime liability with 87A ₹12L rebate & marginal relief."""
    if annual_income_inr < 0.0:
        raise ValueError("annual_income_inr must be non-negative")

    std_deduction = 75_000.0 if is_salaried else 0.0
    taxable = max(0.0, annual_income_inr - std_deduction)

    if taxable <= 1_200_000.0:
        return {
            "regime": "INDIA_NEW_REGIME_FY26_27",
            "gross_income_inr": round(annual_income_inr, 2),
            "standard_deduction_inr": std_deduction,
            "taxable_income_inr": round(taxable, 2),
            "slab_tax_before_rebate_inr": round(_compute_slab_tax(taxable), 2),
            "rebate_87a_applied": True,
            "marginal_relief_applied": False,
            "surcharge_inr": 0.0,
            "cess_inr": 0.0,
            "total_tax_inr": 0.0,
            "effective_tax_rate_pct": 0.0,
            "annual_net_after_tax_inr": round(annual_income_inr, 2),
            "as_of_date": AS_OF_DATE_TAX_FX,
        }

    slab_tax = _compute_slab_tax(taxable)
    excess_over_12l = taxable - 1_200_000.0
    marginal_relief_applied = slab_tax > excess_over_12l
    tax_after_relief = excess_over_12l if marginal_relief_applied else slab_tax
    surcharge = _compute_surcharge(taxable, tax_after_relief)
    cess = (tax_after_relief + surcharge) * 0.04
    total_tax = round(tax_after_relief + surcharge + cess, 2)

    return {
        "regime": "INDIA_NEW_REGIME_FY26_27",
        "gross_income_inr": round(annual_income_inr, 2),
        "standard_deduction_inr": std_deduction,
        "taxable_income_inr": round(taxable, 2),
        "slab_tax_before_rebate_inr": round(slab_tax, 2),
        "rebate_87a_applied": False,
        "marginal_relief_applied": marginal_relief_applied,
        "surcharge_inr": round(surcharge, 2),
        "cess_inr": round(cess, 2),
        "total_tax_inr": total_tax,
        "effective_tax_rate_pct": round((total_tax / max(1.0, annual_income_inr)) * 100.0, 2),
        "annual_net_after_tax_inr": round(max(0.0, annual_income_inr - total_tax), 2),
        "as_of_date": AS_OF_DATE_TAX_FX,
    }


def calculate_section_44ada_tax(
    *,
    gross_receipts_inr: float,
    digital_receipts_pct: float = 100.0,
) -> dict[str, Any]:
    """Evaluate Section 44ADA 50% presumptive taxation eligibility and tax under New Regime."""
    if gross_receipts_inr < 0.0:
        raise ValueError("gross_receipts_inr must be non-negative")

    eligible = gross_receipts_inr <= 5_000_000.0 or (
        gross_receipts_inr <= 7_500_000.0 and digital_receipts_pct >= 95.0
    )
    if not eligible:
        return {
            "section": "44ADA",
            "eligible": False,
            "gross_receipts_inr": round(gross_receipts_inr, 2),
            "digital_receipts_pct": round(digital_receipts_pct, 2),
            "reason": "Exceeds ₹50L ceiling without >=95% digital receipts or exceeds ₹75L ceiling; regular books & audit apply.",
            "deemed_taxable_profit_inr": None,
            "total_tax_inr": None,
            "as_of_date": AS_OF_DATE_TAX_FX,
        }

    deemed_profit = round(gross_receipts_inr * 0.50, 2)
    tax_res = calculate_india_new_regime_tax(deemed_profit, is_salaried=False)
    return {
        "section": "44ADA",
        "eligible": True,
        "gross_receipts_inr": round(gross_receipts_inr, 2),
        "digital_receipts_pct": round(digital_receipts_pct, 2),
        "deemed_taxable_profit_inr": deemed_profit,
        "total_tax_inr": tax_res["total_tax_inr"],
        "effective_tax_on_gross_pct": round((tax_res["total_tax_inr"] / max(1.0, gross_receipts_inr)) * 100.0, 2),
        "net_after_tax_inr": round(gross_receipts_inr - tax_res["total_tax_inr"], 2),
        "as_of_date": AS_OF_DATE_TAX_FX,
    }


def calculate_corporate_tax_115baa(*, profit_before_tax_inr: float) -> dict[str, Any]:
    """Compute Indian domestic company tax under Section 115BAA (22% + 10% surcharge + 4% cess = 25.168%)."""
    pbt = max(0.0, profit_before_tax_inr)
    rate = 0.22 * 1.10 * 1.04  # 0.25168
    tax = round(pbt * rate, 2)
    return {
        "section": "115BAA",
        "profit_before_tax_inr": round(pbt, 2),
        "effective_rate_pct": round(rate * 100.0, 2),
        "exact_rate_pct": round(rate * 100.0, 4),
        "tax_inr": tax,
        "profit_after_tax_inr": round(pbt - tax, 2),
        "as_of_date": AS_OF_DATE_TAX_FX,
    }


def check_gst_requirement(
    *,
    annual_turnover_inr: float,
    supply_type: str = "SERVICES",
    is_export: bool = False,
) -> dict[str, Any]:
    """Evaluate Indian GST registration threshold (₹20L services / ₹40L goods) & export LUT 0% status."""
    norm = supply_type.strip().upper()
    threshold = 4_000_000.0 if norm == "GOODS" else 2_000_000.0
    required = annual_turnover_inr > threshold
    return {
        "supply_type": norm,
        "annual_turnover_inr": round(annual_turnover_inr, 2),
        "threshold_inr": threshold,
        "registration_required": required,
        "lut_zero_rated_eligible": bool(is_export),
        "applicable_gst_rate_pct": 0.0 if is_export else 18.0,
        "note": "Export of services/software is zero-rated under LUT; consult a CA before filing.",
        "as_of_date": AS_OF_DATE_TAX_FX,
    }


def compare_currency_purchasing_power(
    *,
    amount_inr: float,
    fx_rates_inr: dict[str, dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Compare an INR profit target across major global currencies and PPP-adjusted equivalents."""
    table = fx_rates_inr or DEFAULT_FX_RATES_INR
    equivalents: dict[str, dict[str, Any]] = {}
    for code, info in table.items():
        rate = float(info["rate_inr"])
        ppp = float(info["ppp_factor"])
        foreign_amt = amount_inr / max(1e-6, rate)
        equivalents[code] = {
            "label": info["label"],
            "fx_rate_inr": rate,
            "foreign_amount": round(foreign_amt, 2),
            "ppp_adjusted_inr_equivalent": round(amount_inr * ppp, 2),
        }
    return {
        "base_amount_inr": round(amount_inr, 2),
        "as_of_date": AS_OF_DATE_TAX_FX,
        "data_basis": "REPORTED_BENCHMARK",
        "equivalents": equivalents,
    }
