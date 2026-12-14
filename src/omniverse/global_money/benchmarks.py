"""Global Income & Compensation Benchmark Database across 16+ Personas and 11+ Geographies."""

from __future__ import annotations

from typing import Any

from omniverse.global_money.models import BenchmarkRecord, DataBasis
from omniverse.global_money.tax_fx import (
    AS_OF_DATE_TAX_FX,
    DEFAULT_FX_RATES_INR,
    calculate_india_new_regime_tax,
)


def _in_record(
    bid: str,
    persona: str,
    role: str,
    city: str,
    industry: str,
    exp: str,
    emp_type: str,
    annual_gross_inr: float,
    source: str,
    confidence: str = "HIGH",
    rev_note: str = "Salaried gross compensation; no business revenue mixing.",
    biz_revenue_inr: float | None = None,
) -> BenchmarkRecord:
    tax = calculate_india_new_regime_tax(annual_gross_inr, is_salaried=(emp_type == "SALARIED"))
    annual_net = float(tax["annual_net_after_tax_inr"])
    return BenchmarkRecord(
        benchmark_id=bid,
        persona_category=persona,
        role_title=role,
        country="India",
        city=city,
        industry=industry,
        experience_band=exp,
        employment_type=emp_type,
        annual_gross_local=annual_gross_inr,
        local_currency="INR",
        annual_ctc_or_gross_inr=annual_gross_inr,
        monthly_gross_inr=round(annual_gross_inr / 12.0, 2),
        estimated_monthly_take_home_inr=round(annual_net / 12.0, 2),
        daily_equivalent_inr=round(annual_net / 365.0, 2),
        business_revenue_inr_if_owner=biz_revenue_inr,
        business_revenue_note=rev_note,
        owner_earnings_separated=True,
        source=source,
        as_of_date=AS_OF_DATE_TAX_FX,
        data_basis=DataBasis.REPORTED_BENCHMARK,
        confidence=confidence,
    )


def _global_record(
    bid: str,
    persona: str,
    role: str,
    country: str,
    city: str,
    industry: str,
    exp: str,
    emp_type: str,
    annual_gross_local: float,
    currency: str,
    est_tax_rate_pct: float,
    source: str,
    confidence: str = "MEDIUM",
    rev_note: str = "Compensation/earnings benchmark; business revenue tracked separately from owner draw.",
    biz_revenue_inr: float | None = None,
) -> BenchmarkRecord:
    fx = float(DEFAULT_FX_RATES_INR.get(currency, {"rate_inr": 92.50})["rate_inr"])
    annual_gross_inr = round(annual_gross_local * fx, 2)
    annual_net_inr = round(annual_gross_inr * (1.0 - est_tax_rate_pct / 100.0), 2)
    return BenchmarkRecord(
        benchmark_id=bid,
        persona_category=persona,
        role_title=role,
        country=country,
        city=city,
        industry=industry,
        experience_band=exp,
        employment_type=emp_type,
        annual_gross_local=annual_gross_local,
        local_currency=currency,
        annual_ctc_or_gross_inr=annual_gross_inr,
        monthly_gross_inr=round(annual_gross_inr / 12.0, 2),
        estimated_monthly_take_home_inr=round(annual_net_inr / 12.0, 2),
        daily_equivalent_inr=round(annual_net_inr / 365.0, 2),
        business_revenue_inr_if_owner=biz_revenue_inr,
        business_revenue_note=rev_note,
        owner_earnings_separated=True,
        source=source,
        as_of_date=AS_OF_DATE_TAX_FX,
        data_basis=DataBasis.REPORTED_BENCHMARK,
        confidence=confidence,
    )


BENCHMARK_RECORDS: tuple[BenchmarkRecord, ...] = (
    _in_record("BM-01", "Fresher", "BBA IB Fresher / Business Ops Analyst", "Bengaluru", "Corporate & SaaS Ops", "0-1 yr", "SALARIED", 450_000.0, "AmbitionBox / Glassdoor India Aggregate 2026"),
    _in_record("BM-02", "Fresher", "IT Services Software Fresher", "Bengaluru", "IT Services", "0-2 yrs", "SALARIED", 450_000.0, "Instahyre / 6figr India 2026"),
    _in_record("BM-03", "Gig / Entry", "Karnataka Min Wage Zone-1 Unskilled", "Bengaluru", "Commercial Establishments", "Entry", "SALARIED", 280_512.0, "Karnataka Govt Minimum Wage Notification 2026-27"),
    _in_record("BM-04", "Gig / Entry", "Urban Delivery / Quick-Commerce Rider", "Bengaluru", "Hyperlocal Logistics", "0-3 yrs", "CONTRACTOR", 360_000.0, "Indeed / Platform Rider Survey 2026", "MEDIUM", "Gross payouts prior to fuel/bike maintenance; not corporate salary."),
    _in_record("BM-05", "Experienced Employee", "Product SDE-2 / Mid-Market Analyst", "Bengaluru", "Product Tech & GCC", "3-5 yrs", "SALARIED", 3_000_000.0, "6figr / Levels.fyi Bengaluru Median 2026"),
    _in_record("BM-06", "Specialist", "Tier-1 GCC Data / AI Scientist", "Bengaluru", "Global Capability Center", "4-6 yrs", "SALARIED", 5_000_000.0, "GCC Compensation Matrix / 6figr 2026"),
    _in_record("BM-07", "Freelancer", "Independent AI Automation Freelancer", "Bengaluru", "B2B Automation", "1-3 yrs", "FREELANCER", 1_800_000.0, "Upwork / Direct B2B Retainer Benchmark 2026", "MEDIUM", "Net receipts after tool stack; distinct from client ad spend."),
    _in_record("BM-08", "Consultant", "Independent Management / FinOps Consultant", "Mumbai", "B2B Advisory", "4-8 yrs", "FREELANCER", 3_600_000.0, "Indian Independent Consulting Survey 2026", "MEDIUM", "Gross consulting receipts; Sec 44ADA 50% presumptive eligible."),
    _in_record("BM-09", "Sales Professional", "B2B SaaS Account Executive (OTE)", "Bengaluru", "Enterprise SaaS", "3-6 yrs", "SALARIED", 2_600_000.0, "SaaSBoomi / RepVue India Aggregate 2026"),
    _in_record("BM-10", "Manager", "Product / Business Operations Manager", "Bengaluru", "Fintech & Consumer Tech", "5-8 yrs", "SALARIED", 3_500_000.0, "Instahyre / 6figr Bengaluru 2026"),
    _in_record("BM-11", "Senior Manager", "Senior Engineering / Strategy Manager", "Bengaluru", "Tier-1 GCC / Unicorn", "8-12 yrs", "SALARIED", 6_800_000.0, "Levels.fyi / 6figr Bengaluru 2026"),
    _in_record("BM-12", "Director", "Director of Product / Finance / Ops", "Bengaluru", "Enterprise Tech", "12-16 yrs", "SALARIED", 9_500_000.0, "Michael Page India Salary Guide 2026"),
    _in_record("BM-13", "Executive", "VP / CXO (Top 1% ITR Bracket)", "Bengaluru", "Enterprise / FinTech", "15+ yrs", "SALARIED", 18_000_000.0, "CBDT Top 1% Filer / Executive Compensation 2026"),
    _in_record("BM-14", "Startup Founder", "Seed-Stage SaaS Founder (Cash Salary Draw)", "Bengaluru", "B2B SaaS", "Founder", "OWNER", 2_400_000.0, "SaaSBoomi Founder Comp Report 2026", "MEDIUM", "Founder cash draw separated from ₹1.5 Cr company ARR.", 15_000_000.0),
    _in_record("BM-15", "Business Owner", "Profitable 25-Client AI Agency Owner", "Bengaluru", "B2B Services", "Owner", "OWNER", 4_200_000.0, "Agency Unit Economics Model", "MEDIUM", "Owner take-home separated from ₹72L gross agency billings.", 7_200_000.0),
    _in_record("BM-16", "Investor", "Fixed-Income & Dividend Portfolio (₹5 Cr Principal)", "India", "Capital Markets", "Asset Owner", "INVESTOR", 4_000_000.0, "8% Blended Debt+Dividend Benchmark 2026", "HIGH", "Capital yield on ₹5 Cr principal; requires accumulated capital."),
    _in_record("BM-17", "Independent Creator", "B2B Technical Newsletter & Affiliate Operator", "India", "Digital Media", "2-5 yrs", "OWNER", 2_100_000.0, "Creator Economy B2B Niche Benchmark 2026", "MEDIUM", "Net creator profit separated from ₹30L gross sponsor revenue.", 3_000_000.0),
    _in_record("BM-18", "High-Income Professional", "Specialist Surgeon / Senior CA Partner", "Bengaluru", "Healthcare / Advisory", "10+ yrs", "SELF_EMPLOYED", 7_500_000.0, "Urban Specialist & CA Practice Benchmark 2026", "MEDIUM", "Partner net profit separated from ₹1.4 Cr clinic/firm turnover.", 14_000_000.0),
    # Global 10+ Countries
    _global_record("BM-19", "Experienced Employee", "Remote Software Engineer (India -> US Firm)", "United States", "Remote (from India)", "Software & Cloud", "3-6 yrs", "CONTRACTOR", 72_000.0, "USD", 24.0, "Global Remote EOR/Contractor Benchmarks 2026", "HIGH"),
    _global_record("BM-20", "Experienced Employee", "Senior Software Engineer (US Domestic)", "United States", "San Francisco / Remote US", "Product Tech", "5-8 yrs", "SALARIED", 165_000.0, "USD", 31.0, "Levels.fyi / BLS US Benchmarks 2026"),
    _global_record("BM-21", "Manager", "Finance / Commercial Ops Lead (UK)", "United Kingdom", "London", "FinTech & Banking", "5-8 yrs", "SALARIED", 85_000.0, "GBP", 30.0, "Hays / Robert Walters UK 2026"),
    _global_record("BM-22", "Specialist", "Enterprise AI Solutions Architect (EU)", "European Union", "Berlin / Amsterdam", "Enterprise AI", "5-8 yrs", "SALARIED", 98_000.0, "EUR", 36.0, "EU Tech Salary Benchmarks 2026"),
    _global_record("BM-23", "Director", "Commercial / Fintech Director (UAE)", "UAE", "Dubai", "FinTech & Trade", "8-12 yrs", "SALARIED", 480_000.0, "AED", 0.0, "Robert Half UAE Guide 2026 (0% personal tax)"),
    _global_record("BM-24", "Experienced Employee", "Regional Tech / FinOps Lead (Singapore)", "Singapore", "Singapore", "APAC FinTech", "5-8 yrs", "SALARIED", 135_000.0, "SGD", 14.0, "MOM / Michael Page Singapore 2026"),
    _global_record("BM-25", "Experienced Employee", "Data & Analytics Lead (Australia)", "Australia", "Sydney", "Enterprise Tech", "5-8 yrs", "SALARIED", 155_000.0, "AUD", 29.0, "Seek / Hays Australia 2026"),
    _global_record("BM-26", "Experienced Employee", "Software & Automation Engineer (Canada)", "Canada", "Toronto", "Tech & Banking", "4-7 yrs", "SALARIED", 135_000.0, "CAD", 29.0, "Levels.fyi Canada 2026"),
    _global_record("BM-27", "Experienced Employee", "Bilingual Tech Systems Engineer (Japan)", "Japan", "Tokyo", "Enterprise Tech", "5-8 yrs", "SALARIED", 10_500_000.0, "JPY", 27.0, "Robert Walters Japan 2026"),
    _global_record("BM-28", "Experienced Employee", "AI / Cloud Platform Engineer (South Korea)", "South Korea", "Seoul", "Enterprise Tech", "5-8 yrs", "SALARIED", 95_000_000.0, "KRW", 24.0, "Korea Tech Compensation Survey 2026"),
    _global_record("BM-29", "Experienced Employee", "Senior Backend / AI Engineer (China)", "China", "Shanghai / Shenzhen", "Tech & Hardware", "5-8 yrs", "SALARIED", 450_000.0, "CNY", 22.0, "China Tier-1 Tech Compensation Guide 2026"),
)


class GlobalBenchmarkDatabase:
    """Query and summarize verifiable global compensation & owner-earnings benchmarks."""

    def list_benchmarks(
        self,
        *,
        country: str | None = None,
        persona_category: str | None = None,
    ) -> list[BenchmarkRecord]:
        res = list(BENCHMARK_RECORDS)
        if country:
            c_low = country.strip().lower()
            res = [r for r in res if c_low in r.country.lower()]
        if persona_category:
            p_low = persona_category.strip().lower()
            res = [r for r in res if p_low in r.persona_category.lower()]
        return res

    def query_benchmarks(
        self,
        *,
        country: str | None = None,
        city: str | None = None,
        query: str | None = None,
    ) -> list[BenchmarkRecord]:
        res = list(BENCHMARK_RECORDS)
        if country:
            cl = country.strip().lower()
            res = [r for r in res if cl in r.country.lower()]
        if city:
            ct = city.strip().lower()
            res = [r for r in res if ct in r.city.lower()]
        if query:
            ql = query.strip().lower()
            res = [
                r
                for r in res
                if ql in r.role_title.lower()
                or ql in r.persona_category.lower()
                or ql in r.industry.lower()
            ]
        return res

    def summary(self) -> dict[str, Any]:
        return {
            "total_records": len(BENCHMARK_RECORDS),
            "countries_covered": sorted({r.country for r in BENCHMARK_RECORDS}),
            "personas_covered": sorted({r.persona_category for r in BENCHMARK_RECORDS}),
            "as_of_date": AS_OF_DATE_TAX_FX,
            "all_owner_earnings_separated": all(r.owner_earnings_separated for r in BENCHMARK_RECORDS),
        }


GlobalIncomeBenchmarkDB = GlobalBenchmarkDatabase
