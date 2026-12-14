"""Global Influence & Geoeconomic Power Dynamics Graph + Actionable Distribution Scoring."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class GlobalInfluenceLever:
    """Structural global influence mechanism affecting capital flows, pricing power, or trust."""

    lever_id: str
    name: str
    control_nodes: str
    mechanism: str
    operator_edge: str
    weight_pct: float

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class DistributionChannelSpec:
    """High-signal authority and market distribution channel."""

    channel_id: str
    name: str
    proof_artifact: str
    target_buyer: str
    compounding_horizon: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


GLOBAL_INFLUENCE_LEVERS_12: tuple[GlobalInfluenceLever, ...] = (
    GlobalInfluenceLever("INF-01", "USD Settlement & Treasury Liquidity", "Fed / NY Clearing / CHIPS / Treasuries", "Global trade invoicing & risk-free discount rate", "Price B2B retainers in USD/EUR while fulfilling in INR under LUT", 11.0),
    GlobalInfluenceLever("INF-02", "Brussels Regulatory Effect", "EU Commission / GDPR / EU AI Act / CBAM", "De facto global product compliance standard via market access", "Ship audit logs, RBAC & EU AI readiness out-of-the-box as differentiator", 9.0),
    GlobalInfluenceLever("INF-03", "India DPI & GCC Cost Arbitrage", "UPI 2.0 / ONDC / Account Aggregator / Bengaluru GCCs", "Zero-marginal-cost rail settlement & 3.4x engineering arbitrage", "Deliver enterprise AI/FinOps pilots faster from Bengaluru to global clients", 10.0),
    GlobalInfluenceLever("INF-04", "Semiconductor & EUV Chokepoints", "ASML / TSMC / Nvidia / HBM Memory", "Compute capex & inference token supply floor", "Route workloads smartly with model tiering & token budgets", 9.0),
    GlobalInfluenceLever("INF-05", "Energy & Maritime Transit Corridors", "Hormuz / Malacca / Suez / Grid Base-Load", "Freight insurance & commodity inflation propagation", "Stress-test client supply chains and margin buffers against energy spikes", 8.0),
    GlobalInfluenceLever("INF-06", "Hyperscale Cloud & Model APIs", "AWS / Azure / GCP / Frontier Weights", "Distribution layer for software & enterprise AI budgets", "Build model-agnostic MCP & API orchestration preventing vendor lock-in", 8.0),
    GlobalInfluenceLever("INF-07", "Open-Source & Protocol Standards", "IETF / W3C / MCP / Linux / CNCF", "Zero-cost trust acquisition & ecosystem standardization", "Publish audited open-source CLI/MCP packages that pull inbound buyers", 9.5),
    GlobalInfluenceLever("INF-08", "Sovereign Wealth & Institutional LPs", "GIC / Temasek / ADIA / PIF / CPPIB / Pension Funds", "Patient multi-decade capital allocation & downstream M&A multiples", "Maintain clean double-entry financials worthy of institutional diligence", 7.5),
    GlobalInfluenceLever("INF-09", "Cross-Border FX & Remittance Rails", "FEMA / SWIFT / Wise / RBI LRS / DTAA", "FX spread capture & post-tax capital retention", "Enforce 0% GST LUT export compliance & DTAA tax hygiene", 7.5),
    GlobalInfluenceLever("INF-10", "Enterprise Security & Procurement Trust", "SOC2 / ISO 27001 / OWASP / DPDP", "Unlocks >$25k+ enterprise annual contracts", "Demo AST SQL firewall & OWASP Red-Team scorecard inside discovery calls", 8.5),
    GlobalInfluenceLever("INF-11", "Proof-of-Work & Technical Media", "Loom Demos / Benchmark Reports / Research Code", "Compresses cold-outreach trust cycle from months to minutes", "Attach 2-minute live Loom architecture demos to targeted outreach", 6.5),
    GlobalInfluenceLever("INF-12", "Talent Hub & Visa Corridors", "BLR / NYC / LON / SGP / DXB / ZRH", "Access to tier-1 customers, capital, and specialized operators", "Target global buyers directly without waiting on physical relocation", 6.5),
)

INFLUENCE_CHANNELS_8: tuple[DistributionChannelSpec, ...] = (
    DistributionChannelSpec("CH-01", "Audited GitHub Benchmark Repo", "100-Case Eval + Red-Team + Tests", "VP Engineering / CTO / FDE Hiring", "Compounds 36+ months"),
    DistributionChannelSpec("CH-02", "2-Min Architecture Loom Teardown", "Screen-recorded live API & SQL firewall proof", "Founder / Product / Ops Buyer", "Same-day response lift"),
    DistributionChannelSpec("CH-03", "Interactive CFO ROI & FX Calculator", "Dollar-denominated client payback worksheet", "CFO / FinOps / BizOps", "Direct deal close tool"),
    DistributionChannelSpec("CH-04", "Design-Partner 14-Day Paid Pilot", "Scoped SOW + live telemetry dashboard", "Mid-Market B2B / GCC", "Converts to recurring retainer"),
    DistributionChannelSpec("CH-05", "Open-Source MCP / CLI Package", "`omega-mcp` / PyPI / npm developer utility", "AI Engineers / Platform Teams", "Inbound organic pipeline"),
    DistributionChannelSpec("CH-06", "Compliance & Audit Teardown PDF", "DPDP / RBI / GDPR readiness checklist", "GRC / Fintech Compliance", "High ACV enterprise entry"),
    DistributionChannelSpec("CH-07", "Precision Problem-First Outreach", "Custom Loom + bottleneck ROI estimate (HITL gated)", "Target Decision Maker", "Weekly predictable pipeline"),
    DistributionChannelSpec("CH-08", "Verified Case Study Flywheel", "Measured latency, error & INR/USD savings", "Follow-on Buyers in Same Vertical", "Reduces CAC toward zero"),
)

_REGION_MULTIPLIER = {
    "US": 3.4,
    "SWITZERLAND": 3.2,
    "UK": 2.9,
    "EU": 2.8,
    "SINGAPORE": 2.7,
    "UAE": 2.6,
    "INDIA": 1.0,
}


def score_global_leverage(
    *,
    hub_code: str = "INDIA",
    target_region: str = "US",
    open_source_repos: int = 4,
    verified_case_studies: int = 2,
    hitl_outreach_batches: int = 2,
) -> dict[str, Any]:
    """Compute practical global influence leverage score and next concrete high-ROI actions."""
    base = 28.0
    repo_pts = min(28.0, max(0, open_source_repos) * 5.0)
    case_pts = min(26.0, max(0, verified_case_studies) * 8.0)
    dist_pts = min(18.0, max(0, hitl_outreach_batches) * 6.0)
    total = round(min(100.0, base + repo_pts + case_pts + dist_pts), 2)

    reg_upper = target_region.strip().upper()
    pricing_mult = _REGION_MULTIPLIER.get(reg_upper, 2.2)

    return {
        "jurisdiction": hub_code.strip().upper(),
        "target_region": reg_upper,
        "leverage_index_100": total,
        "pricing_power_multiplier": pricing_mult,
        "breakdown": {
            "base_technical_foundation": base,
            "open_source_proof_score": repo_pts,
            "verified_case_study_score": case_pts,
            "distribution_cadence_score": dist_pts,
        },
        "actionable_moves": [
            f"Publish verified repo benchmark + 2-min Loom tailored to {reg_upper} buyers ({pricing_mult}x purchasing power leverage vs domestic INR baseline).",
            "Generate a client-specific ROI & Payback worksheet BEFORE quoting price; stage outreach strictly through SecurityGovernor HITL.",
            "Enforce GST 0% Export under LUT + SWIFT/wise FX settlement separation so invoiced Pipeline Value never mixes with Reconciled Collected Revenue.",
        ],
    }
