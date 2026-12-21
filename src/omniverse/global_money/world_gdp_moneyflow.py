"""Integrated World GDP, Global Money Flow, Double-Entry Accounting & Macro-Business Engine."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from decimal import ROUND_HALF_UP, Decimal
from typing import Any


def _q2(val: Decimal) -> Decimal:
    return val.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def _q4(val: Decimal) -> Decimal:
    return val.quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP)


@dataclass(frozen=True)
class EconomicBlocGDP:
    """Macroeconomic bloc modeled via the expenditure identity GDP = C + I + G + (X - M)."""

    bloc_id: str
    name: str
    consumption_usd_t: Decimal
    investment_usd_t: Decimal
    government_usd_t: Decimal
    exports_usd_t: Decimal
    imports_usd_t: Decimal
    broad_money_m2_usd_t: Decimal
    real_growth_pct: Decimal

    @property
    def net_exports_usd_t(self) -> Decimal:
        """Net trade balance (X - M) in USD trillions."""
        return _q2(self.exports_usd_t - self.imports_usd_t)

    @property
    def gdp_usd_t(self) -> Decimal:
        """Nominal GDP in USD trillions."""
        return _q2(
            self.consumption_usd_t
            + self.investment_usd_t
            + self.government_usd_t
            + self.net_exports_usd_t
        )


@dataclass(frozen=True)
class MoneyFlowCorridor:
    """Cross-border payment and liquidity corridor connecting two economic blocs."""

    corridor_id: str
    source_bloc: str
    target_bloc: str
    rail: str
    annual_volume_usd_b: Decimal
    avg_fee_bps: Decimal
    settlement_hours: Decimal


@dataclass(frozen=True)
class AccountingEntry:
    """Single debit or credit line item in a double-entry journal."""

    account: str
    account_type: str  # ASSET, LIABILITY, EQUITY, REVENUE, EXPENSE
    amount: Decimal


@dataclass(frozen=True)
class MacroBusinessStressScenario:
    """Scenario linking macro GDP/FX/rate shocks to corporate P&L and working capital."""

    name: str
    base_revenue_usd: Decimal
    cogs_pct: Decimal
    opex_usd: Decimal
    base_dso_days: Decimal
    dso_shock_days: Decimal
    gdp_growth_delta_pct: Decimal
    fx_shock_pct: Decimal


@dataclass
class DoubleEntryLedger:
    """Tamper-evident double-entry ledger enforcing debit/credit parity and cash separation."""

    transactions: list[dict[str, Any]] = field(default_factory=list)
    _reconciled_collected_revenue: Decimal = Decimal("0.00")
    _pipeline_value: Decimal = Decimal("0.00")
    _last_hash: str = "GENESIS"

    def post_balanced_transaction(
        self,
        *,
        txn_id: str,
        description: str,
        debits: list[AccountingEntry],
        credits: list[AccountingEntry],
        is_settled_cash: bool,
    ) -> str:
        """Post a balanced transaction and extend the SHA-256 audit chain."""
        total_debits = _q2(sum((d.amount for d in debits), Decimal("0.00")))
        total_credits = _q2(sum((c.amount for c in credits), Decimal("0.00")))
        if total_debits <= Decimal("0.00") or total_debits != total_credits:
            raise ValueError(
                f"Transaction {txn_id} is unbalanced: debits={total_debits}, credits={total_credits}"
            )

        if is_settled_cash:
            self._reconciled_collected_revenue = _q2(
                self._reconciled_collected_revenue + total_credits
            )
        else:
            self._pipeline_value = _q2(self._pipeline_value + total_credits)

        payload = {
            "prev_hash": self._last_hash,
            "txn_id": txn_id,
            "description": description,
            "total_debits": str(total_debits),
            "total_credits": str(total_credits),
            "is_settled_cash": is_settled_cash,
        }
        entry_hash = hashlib.sha256(
            json.dumps(payload, sort_keys=True).encode("utf-8")
        ).hexdigest()
        self._last_hash = entry_hash
        self.transactions.append({**payload, "sha256": entry_hash})
        return entry_hash

    def trial_balance(self) -> dict[str, Any]:
        """Return trial balance totals with strict settled-cash vs. pipeline isolation."""
        total_debits = _q2(
            sum((Decimal(t["total_debits"]) for t in self.transactions), Decimal("0.00"))
        )
        total_credits = _q2(
            sum((Decimal(t["total_credits"]) for t in self.transactions), Decimal("0.00"))
        )
        return {
            "transaction_count": len(self.transactions),
            "total_debits": total_debits,
            "total_credits": total_credits,
            "balanced": total_debits == total_credits,
            "reconciled_collected_revenue": self._reconciled_collected_revenue,
            "pipeline_value": self._pipeline_value,
            "terminal_sha256": self._last_hash,
        }


_DEFAULT_WORLD_BLOCS: tuple[EconomicBlocGDP, ...] = (
    EconomicBlocGDP(
        bloc_id="NORTH_AMERICA",
        name="North America (US, Canada, Mexico)",
        consumption_usd_t=Decimal("21.40"),
        investment_usd_t=Decimal("7.10"),
        government_usd_t=Decimal("5.60"),
        exports_usd_t=Decimal("3.90"),
        imports_usd_t=Decimal("4.95"),
        broad_money_m2_usd_t=Decimal("24.80"),
        real_growth_pct=Decimal("2.40"),
    ),
    EconomicBlocGDP(
        bloc_id="EUROPE_EU_UK",
        name="Europe (EU-27, UK, EFTA)",
        consumption_usd_t=Decimal("13.20"),
        investment_usd_t=Decimal("5.40"),
        government_usd_t=Decimal("5.10"),
        exports_usd_t=Decimal("8.90"),
        imports_usd_t=Decimal("8.40"),
        broad_money_m2_usd_t=Decimal("21.50"),
        real_growth_pct=Decimal("1.30"),
    ),
    EconomicBlocGDP(
        bloc_id="EAST_ASIA",
        name="East Asia (China, Japan, South Korea, Taiwan)",
        consumption_usd_t=Decimal("12.60"),
        investment_usd_t=Decimal("9.80"),
        government_usd_t=Decimal("4.30"),
        exports_usd_t=Decimal("5.80"),
        imports_usd_t=Decimal("4.70"),
        broad_money_m2_usd_t=Decimal("52.10"),
        real_growth_pct=Decimal("3.80"),
    ),
    EconomicBlocGDP(
        bloc_id="SOUTH_ASIA_INDIA",
        name="South Asia (India & Neighbors)",
        consumption_usd_t=Decimal("2.90"),
        investment_usd_t=Decimal("1.50"),
        government_usd_t=Decimal("0.55"),
        exports_usd_t=Decimal("0.90"),
        imports_usd_t=Decimal("1.00"),
        broad_money_m2_usd_t=Decimal("3.20"),
        real_growth_pct=Decimal("6.50"),
    ),
    EconomicBlocGDP(
        bloc_id="ASEAN_OCEANIA",
        name="ASEAN & Oceania",
        consumption_usd_t=Decimal("3.30"),
        investment_usd_t=Decimal("1.70"),
        government_usd_t=Decimal("0.85"),
        exports_usd_t=Decimal("2.45"),
        imports_usd_t=Decimal("2.20"),
        broad_money_m2_usd_t=Decimal("6.40"),
        real_growth_pct=Decimal("4.40"),
    ),
    EconomicBlocGDP(
        bloc_id="MIDDLE_EAST_GCC",
        name="Middle East & GCC",
        consumption_usd_t=Decimal("1.90"),
        investment_usd_t=Decimal("1.20"),
        government_usd_t=Decimal("0.95"),
        exports_usd_t=Decimal("1.85"),
        imports_usd_t=Decimal("1.25"),
        broad_money_m2_usd_t=Decimal("3.10"),
        real_growth_pct=Decimal("3.20"),
    ),
    EconomicBlocGDP(
        bloc_id="LATIN_AMERICA",
        name="Latin America & Caribbean",
        consumption_usd_t=Decimal("4.20"),
        investment_usd_t=Decimal("1.35"),
        government_usd_t=Decimal("1.05"),
        exports_usd_t=Decimal("1.45"),
        imports_usd_t=Decimal("1.40"),
        broad_money_m2_usd_t=Decimal("4.80"),
        real_growth_pct=Decimal("2.10"),
    ),
    EconomicBlocGDP(
        bloc_id="AFRICA",
        name="Africa Continental Market",
        consumption_usd_t=Decimal("2.10"),
        investment_usd_t=Decimal("0.75"),
        government_usd_t=Decimal("0.45"),
        exports_usd_t=Decimal("0.70"),
        imports_usd_t=Decimal("0.80"),
        broad_money_m2_usd_t=Decimal("1.90"),
        real_growth_pct=Decimal("3.90"),
    ),
)


class WorldGDPMoneyFlowEngine:
    """Unified macroeconomic GDP, cross-border money flow, and corporate stress simulator."""

    def __init__(self, blocs: tuple[EconomicBlocGDP, ...] = _DEFAULT_WORLD_BLOCS) -> None:
        self.blocs = blocs

    def compute_world_gdp_summary(self) -> dict[str, Any]:
        """Aggregate global GDP, broad money M2, and trade totals across all economic blocs."""
        total_gdp = _q2(sum((b.gdp_usd_t for b in self.blocs), Decimal("0.00")))
        total_m2 = _q2(sum((b.broad_money_m2_usd_t for b in self.blocs), Decimal("0.00")))
        global_velocity = _q4(total_gdp / total_m2) if total_m2 > Decimal("0.00") else Decimal("0.0000")
        return {
            "blocs": self.blocs,
            "total_world_gdp_usd_t": total_gdp,
            "total_broad_money_m2_usd_t": total_m2,
            "global_money_velocity": global_velocity,
        }

    def compute_money_velocity(self, bloc: EconomicBlocGDP) -> Decimal:
        """Compute income velocity of broad money (V = GDP / M2)."""
        if bloc.broad_money_m2_usd_t <= Decimal("0.00"):
            raise ValueError("broad_money_m2_usd_t must be positive")
        return _q4(bloc.gdp_usd_t / bloc.broad_money_m2_usd_t)

    def simulate_cross_border_flow(
        self,
        corridor: MoneyFlowCorridor,
        *,
        amount_usd: Decimal,
    ) -> dict[str, Any]:
        """Simulate a cross-border liquidity transfer under SecurityGovernor HITL gating."""
        fee_usd = _q2(amount_usd * corridor.avg_fee_bps / Decimal(10000))
        net_after_fee = _q2(amount_usd - fee_usd)
        return {
            "corridor_id": corridor.corridor_id,
            "rail": corridor.rail,
            "gross_amount_usd": _q2(amount_usd),
            "fee_usd": fee_usd,
            "net_after_fee_usd": net_after_fee,
            "settlement_hours": corridor.settlement_hours,
            "reconciled_collected_revenue_usd": Decimal("0.00"),
            "pipeline_value_usd": _q2(amount_usd),
            "gate_status": "GATED_PENDING_APPROVAL",
        }

    def run_macro_business_stress(self, scenario: MacroBusinessStressScenario) -> dict[str, Any]:
        """Translate macro GDP & FX shocks plus DSO expansion into 3-statement cash impact."""
        demand_multiplier = Decimal("1.00") + (scenario.gdp_growth_delta_pct / Decimal(100))
        fx_multiplier = Decimal("1.00") - (scenario.fx_shock_pct / Decimal(100))
        stressed_revenue = _q2(scenario.base_revenue_usd * demand_multiplier * fx_multiplier)
        stressed_cogs = _q2(stressed_revenue * scenario.cogs_pct)
        stressed_ebitda = _q2(stressed_revenue - stressed_cogs - scenario.opex_usd)
        working_capital_locked = _q2(
            stressed_revenue * (scenario.dso_shock_days / Decimal(365))
        )
        free_cash_flow_est = _q2(stressed_ebitda - working_capital_locked)
        return {
            "scenario": scenario.name,
            "stressed_revenue_usd": stressed_revenue,
            "stressed_cogs_usd": stressed_cogs,
            "stressed_ebitda_usd": stressed_ebitda,
            "working_capital_locked_usd": working_capital_locked,
            "free_cash_flow_est_usd": free_cash_flow_est,
            "reconciled_collected_revenue_usd": Decimal("0.00"),
            "gate_status": "GATED_PENDING_APPROVAL",
        }
