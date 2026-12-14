"""Global Governments, Sovereign Laws, AI Regulations & Market Regimes Engine."""

from __future__ import annotations

from collections.abc import Iterable
from typing import Any

from omniverse.core.security import SecurityGovernor
from omniverse.megacorp.models import JurisdictionSpec
from omniverse.modules.markets.engine import MultiMarketEngine

GLOBAL_JURISDICTIONS: dict[str, JurisdictionSpec] = {
    "US": JurisdictionSpec(
        code="US",
        name="United States (Federal & Delaware)",
        corporate_tax_pct=21.0,
        regulatory_bodies=("SEC", "FTC", "CFTC", "FinCEN", "IRS", "NIST"),
        data_privacy_law="CCPA/CPRA & HIPAA/GLBA sector privacy controls",
        ai_governance_law="NIST AI RMF & federal procurement safety transparency",
        financial_compliance=("SOX 404 internal controls", "ASC-606 revenue recognition", "AML/BSA monitoring"),
        cross_border_rule="OFAC sanctions screening & >$10k USD FinCEN CTR/travel rule reporting",
    ),
    "INDIA": JurisdictionSpec(
        code="INDIA",
        name="Republic of India (Bengaluru Innovation Hub)",
        corporate_tax_pct=25.17,
        regulatory_bodies=("RBI", "SEBI", "MCA", "NPCI", "GSTN", "MeitY"),
        data_privacy_law="Digital Personal Data Protection (DPDP) Act 2023",
        ai_governance_law="MeitY AI advisory & accountable automated decision logging",
        financial_compliance=("RBI Master Direction Cybersecurity", "18% GST & e-Invoicing", "FEMA cross-border FX", "ASC/IndAS revenue split"),
        cross_border_rule="FEMA LRS/ODI documentation & DTAA Withholding Tax minimization",
    ),
    "EU": JurisdictionSpec(
        code="EU",
        name="European Union Single Market",
        corporate_tax_pct=23.5,
        regulatory_bodies=("European Commission", "ESMA", "EBA", "AI Office"),
        data_privacy_law="GDPR (Art. 5, 22, 44 SCC cross-border adequacy)",
        ai_governance_law="EU AI Act (High-Risk conformity, risk logs & human oversight)",
        financial_compliance=("DORA operational resilience", "MiCA digital asset rules", "CSRD Scope 1-3", "EU CBAM border carbon"),
        cross_border_rule="Standard Contractual Clauses (SCC) & CBAM embedded carbon certificate reconciliation",
    ),
    "UK": JurisdictionSpec(
        code="UK",
        name="United Kingdom",
        corporate_tax_pct=25.0,
        regulatory_bodies=("FCA", "PRA", "ICO", "CMA"),
        data_privacy_law="UK GDPR & Data Protection Act",
        ai_governance_law="UK Pro-Innovation cross-sector AI principles",
        financial_compliance=("FCA Consumer Duty", "SMCR executive accountability", "UK Bribery Act"),
        cross_border_rule="ICO International Data Transfer Agreement & FCA ring-fencing",
    ),
    "SINGAPORE": JurisdictionSpec(
        code="SINGAPORE",
        name="Republic of Singapore",
        corporate_tax_pct=17.0,
        regulatory_bodies=("MAS", "IMDA", "PDPC", "ACRA"),
        data_privacy_law="PDPA (Personal Data Protection Act)",
        ai_governance_law="IMDA Model AI Governance Framework & Agentic AI Guidelines",
        financial_compliance=("MAS Technology Risk Management", "Payment Services Act KYC/AML"),
        cross_border_rule="ASEAN cross-border data flow certifications & 0%-cap treaty WHT routes",
    ),
    "UAE": JurisdictionSpec(
        code="UAE",
        name="United Arab Emirates (ADGM & DIFC)",
        corporate_tax_pct=9.0,
        regulatory_bodies=("ADGM FSRA", "DFSA", "VARA", "CBUAE"),
        data_privacy_law="UAE PDPL & DIFC/ADGM common-law data protection",
        ai_governance_law="UAE National AI Strategy & DIFC autonomous agent liability charter",
        financial_compliance=("CBUAE AML/CFT", "VARA virtual asset licensing", "9% Federal CT / 0% Qualifying Free Zone"),
        cross_border_rule="DIFC-ADGM common-law arbitration & dual-licensing reciprocity",
    ),
    "JAPAN": JurisdictionSpec(
        code="JAPAN",
        name="Japan",
        corporate_tax_pct=23.2,
        regulatory_bodies=("FSA Japan", "METI", "PPC", "BOJ"),
        data_privacy_law="APPI (Act on the Protection of Personal Information)",
        ai_governance_law="METI/MIC AI Guidelines for Business",
        financial_compliance=("J-SOX", "Payment Services Act stablecoin custody"),
        cross_border_rule="APPI adequacy reciprocity & Ministry prior-review export screening",
    ),
    "SWITZERLAND": JurisdictionSpec(
        code="SWITZERLAND",
        name="Swiss Confederation (Zurich & Zug)",
        corporate_tax_pct=14.9,
        regulatory_bodies=("FINMA", "FDPIC", "SECO"),
        data_privacy_law="Swiss revFADP (EU adequacy recognized)",
        ai_governance_law="FINMA algorithmic risk & Swiss Federal AI Convention adherence",
        financial_compliance=("Swiss FinSA/FinIA", "AMLA", "Swiss HoldCo participation exemption"),
        cross_border_rule="Double-taxation treaty holding carveouts & Swiss banking-grade custody",
    ),
}


class RegulatoryMarketEngine:
    """Evaluates multi-jurisdiction government mandates alongside live macro markets."""

    def __init__(self) -> None:
        self._markets = MultiMarketEngine()

    def list_jurisdictions(self) -> list[JurisdictionSpec]:
        """Return all registered global sovereign jurisdictions."""
        return list(GLOBAL_JURISDICTIONS.values())

    def evaluate_compliance(
        self,
        jurisdictions: Iterable[str],
        *,
        handles_personal_data: bool = True,
        deploys_autonomous_ai: bool = True,
        cross_border_transfer_usd: float = 0.0,
        inflation_cpi_pct: float = 4.6,
        repo_rate_pct: float = 6.5,
        gdp_growth_pct: float = 7.1,
    ) -> dict[str, Any]:
        """Compile mandatory legal controls, tax rates, Governor gates & macro allocation."""
        normalized: list[str] = [j.strip().upper() for j in jurisdictions if j and j.strip()]
        selected: list[JurisdictionSpec] = []
        mandatory_controls: list[str] = []

        for code in normalized:
            spec = GLOBAL_JURISDICTIONS.get(code)
            if spec is None:
                raise KeyError(f"Unsupported jurisdiction code={code!r}")
            selected.append(spec)
            if handles_personal_data:
                mandatory_controls.append(f"[{code}] {spec.data_privacy_law}")
            if deploys_autonomous_ai:
                mandatory_controls.append(f"[{code}] {spec.ai_governance_law}")
            for item in spec.financial_compliance:
                mandatory_controls.append(f"[{code}] {item}")
            mandatory_controls.append(f"[{code}] {spec.cross_border_rule}")

        requires_signoff = cross_border_transfer_usd > SecurityGovernor.CAPITAL_THRESHOLD_USD
        if requires_signoff:
            mandatory_controls.append(
                f"[SECURITY_GOVERNOR] Transfer ${cross_border_transfer_usd:,.2f} > "
                f"${SecurityGovernor.CAPITAL_THRESHOLD_USD:,.2f} USD queued in PendingActionsQueue for HMAC-SHA256 sign-off"
            )

        macro = self._markets.assess_macro_environment(
            inflation_cpi_pct=inflation_cpi_pct,
            repo_rate_pct=repo_rate_pct,
            gdp_growth_pct=gdp_growth_pct,
        )
        quotes = self._markets.get_global_overview()
        avg_tax = round(sum(s.corporate_tax_pct for s in selected) / max(1, len(selected)), 2)

        return {
            "jurisdictions_checked": len(selected),
            "jurisdiction_codes": [s.code for s in selected],
            "effective_avg_corporate_tax_pct": avg_tax,
            "mandatory_controls": mandatory_controls,
            "requires_security_governor_signoff": requires_signoff,
            "capital_threshold_usd": SecurityGovernor.CAPITAL_THRESHOLD_USD,
            "macro_environment": macro.model_dump() if hasattr(macro, "model_dump") else dict(macro.__dict__),
            "market_quotes": [q.model_dump() if hasattr(q, "model_dump") else dict(q.__dict__) for q in quotes],
        }


GLOBAL_MARKET_TAXONOMY: tuple[tuple[str, str, str], ...] = (
    ("EQUITIES_PUBLIC", "Global Equity Markets (NYSE, NASDAQ, NSE, LSE, TSE)", "Free cash flow multiples, ROIC vs WACC compounding & index liquidity"),
    ("SOVEREIGN_CREDIT", "Government Bonds & Corporate Fixed Income", "Yield curve carry, duration hedging & central-bank repo arbitrage"),
    ("FX_CROSS_BORDER", "Global Foreign Exchange & RTGS Liquidity", "Covered interest parity, triangular spread compression & multilateral netting"),
    ("PRIVATE_VENTURE_PE", "Seed/VC Power-Law, Growth Equity & LBO Funds", "ARR expansion, NDR > 120%, EBITDA multiple arbitrage & cash conversion"),
    ("COMMODITIES_ENERGY", "Oil/Gas, Critical Minerals, Clean PPA & Carbon CBAM", "Curve backwardation, power storage spreads & border emissions hedging"),
    ("COMPUTE_AI_CAPACITY", "GPU Cluster Reservations, Token Routing & Bandwidth", "Cost/latency/carbon multi-objective arbitrage & quantized utilization"),
)
