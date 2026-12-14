"""11-Level Daily Net Profit Ladder & 27-Metric CFO Unit Economics Calculator."""

from __future__ import annotations

import math

from omniverse.global_money.models import (
    DataBasis,
    LadderLevelPlan,
    ProfitLadderLevel,
    ScenarioType,
    UnitEconomicsInput,
    UnitEconomicsResult,
)
from omniverse.global_money.tax_fx import (
    calculate_corporate_tax_115baa,
    calculate_india_new_regime_tax,
    calculate_section_44ada_tax,
)

PROFIT_LADDER_LEVELS: tuple[ProfitLadderLevel, ...] = tuple(
    ProfitLadderLevel(
        level=idx,
        label=label,
        daily_net_profit_inr=float(daily),
        monthly_30d_equivalent_inr=float(daily * 30),
        annual_365d_equivalent_inr=float(daily * 365),
        usd_per_day_ref=round(daily / 92.50, 2),
    )
    for idx, (label, daily) in enumerate(
        (
            ("Level 1: First Rupee Proof", 1),
            ("Level 2: Micro Signal", 10),
            ("Level 3: Daily Pocket Cash", 100),
            ("Level 4: Lean Side Income", 500),
            ("Level 5: ₹1,000/Day Milestone", 1_000),
            ("Level 6: Bengaluru Living Floor", 2_500),
            ("Level 7: ₹1.5L/Month Run-Rate", 5_000),
            ("Level 8: ₹3L/Month Breakout", 10_000),
            ("Level 9: High-Margin Operator", 25_000),
            ("Level 10: ₹15L/Month Scale", 50_000),
            ("Level 11: ₹1,00,000/Day Target", 100_000),
        ),
        start=1,
    )
)


def _annual_tax_for_profit(annual_op_profit_inr: float, tax_mode: str, annual_revenue_inr: float) -> float:
    if annual_op_profit_inr <= 0.0:
        return 0.0
    mode = tax_mode.strip().upper()
    if mode == "CORP_115BAA":
        return float(calculate_corporate_tax_115baa(profit_before_tax_inr=annual_op_profit_inr)["tax_inr"])
    if mode == "SEC_44ADA":
        res = calculate_section_44ada_tax(gross_receipts_inr=annual_revenue_inr, digital_receipts_pct=100.0)
        if res["eligible"] and res["total_tax_inr"] is not None:
            return float(res["total_tax_inr"])
    return float(calculate_india_new_regime_tax(annual_op_profit_inr, is_salaried=False)["total_tax_inr"])


class DailyProfitCalculator:
    """CFO-grade financial modeler enforcing exact definitions and positive contribution guardrails."""

    def compute_unit_economics(self, inp: UnitEconomicsInput) -> UnitEconomicsResult:
        """Compute all 27 unit-economics and financial statement fields cleanly."""
        gross_margin_unit = inp.selling_price_inr - inp.variable_cost_per_unit_inr
        net_contrib_unit = gross_margin_unit - inp.cac_inr
        if gross_margin_unit <= 0.0 or net_contrib_unit <= 0.0:
            raise ValueError(
                f"Contribution margin per unit must be positive after variable cost & CAC "
                f"(price={inp.selling_price_inr}, var={inp.variable_cost_per_unit_inr}, cac={inp.cac_inr})."
            )
        if inp.monthly_units_sold < 0:
            raise ValueError("monthly_units_sold must be non-negative")

        units = inp.monthly_units_sold
        monthly_rev = round(inp.selling_price_inr * units, 2)
        cogs_monthly = round(inp.variable_cost_per_unit_inr * units, 2)
        gross_profit_monthly = round(monthly_rev - cogs_monthly, 2)
        gross_margin_pct = round((gross_profit_monthly / max(1e-9, monthly_rev)) * 100.0, 2) if monthly_rev > 0 else 0.0

        cac_spend_monthly = round(inp.cac_inr * units, 2)
        opex_monthly = round(inp.monthly_fixed_expenses_inr + cac_spend_monthly, 2)
        operating_profit_monthly = round(gross_profit_monthly - opex_monthly, 2)

        annual_rev = round(monthly_rev * 12.0, 2)
        annual_op_profit = operating_profit_monthly * 12.0
        annual_tax = _annual_tax_for_profit(annual_op_profit, inp.tax_mode, annual_rev)
        taxes_monthly = round(annual_tax / 12.0, 2)

        net_profit_monthly = round(operating_profit_monthly - taxes_monthly, 2)
        net_profit_annual = round(net_profit_monthly * 12.0, 2)
        daily_net_profit = round(net_profit_monthly / 30.0, 2)
        net_margin_pct = round((net_profit_monthly / max(1e-9, monthly_rev)) * 100.0, 2) if monthly_rev > 0 else 0.0

        owner_take_home_annual = round(max(0.0, net_profit_annual * inp.owner_draw_ratio), 2)
        arr_inr = annual_rev if inp.is_recurring else 0.0
        valuation_multiple = 4.0 if inp.is_recurring else 2.5
        estimated_valuation = round(max(0.0, net_profit_annual * valuation_multiple), 2)

        break_even_units = math.ceil(inp.monthly_fixed_expenses_inr / net_contrib_unit) if inp.monthly_fixed_expenses_inr > 0 else 1
        ccc_days = int(inp.receivable_days - inp.payable_days)
        ar_balance = (monthly_rev / 30.0) * max(0, inp.receivable_days)
        ap_balance = ((cogs_monthly + inp.monthly_fixed_expenses_inr) / 30.0) * max(0, inp.payable_days)
        working_capital = round(max(0.0, ar_balance - ap_balance + inp.startup_costs_inr), 2)

        invested_capital = max(1.0, inp.initial_investment_inr + inp.startup_costs_inr + working_capital)
        roic_pct = round((net_profit_annual / invested_capital) * 100.0, 2)

        ltv = round(gross_margin_unit * max(1.0, inp.avg_customer_lifespan_months), 2)
        ltv_cac_ratio = round(ltv / max(1.0, inp.cac_inr), 2) if inp.cac_inr > 0 else round(ltv, 2)
        payback_months = round(inp.cac_inr / max(1e-9, gross_margin_unit), 2)

        return UnitEconomicsResult(
            model_name=inp.model_name,
            initial_investment_inr=round(inp.initial_investment_inr, 2),
            startup_costs_inr=round(inp.startup_costs_inr, 2),
            monthly_fixed_expenses_inr=round(inp.monthly_fixed_expenses_inr, 2),
            variable_cost_per_unit_inr=round(inp.variable_cost_per_unit_inr, 2),
            selling_price_inr=round(inp.selling_price_inr, 2),
            monthly_units_sold=units,
            daily_transactions=round(units / 30.0, 2),
            monthly_revenue_inr=monthly_rev,
            weekly_revenue_inr=round(monthly_rev / 4.333, 2),
            daily_revenue_inr=round(monthly_rev / 30.0, 2),
            annual_revenue_inr=annual_rev,
            cogs_monthly_inr=cogs_monthly,
            gross_profit_monthly_inr=gross_profit_monthly,
            gross_margin_pct=gross_margin_pct,
            operating_expenses_monthly_inr=opex_monthly,
            operating_profit_monthly_inr=operating_profit_monthly,
            taxes_monthly_inr=taxes_monthly,
            net_profit_monthly_inr=net_profit_monthly,
            net_profit_annual_inr=net_profit_annual,
            daily_net_profit_inr=daily_net_profit,
            net_margin_pct=net_margin_pct,
            owner_take_home_annual_inr=owner_take_home_annual,
            arr_inr=arr_inr,
            estimated_valuation_inr=estimated_valuation,
            break_even_units=break_even_units,
            working_capital_inr=working_capital,
            cash_conversion_cycle_days=ccc_days,
            roic_pct=roic_pct,
            cac_inr=round(inp.cac_inr, 2),
            ltv_inr=ltv,
            ltv_cac_ratio=ltv_cac_ratio,
            payback_months=payback_months,
            data_basis=DataBasis.ESTIMATED.value,
        )

    def run_scenarios(self, base: UnitEconomicsInput) -> dict[ScenarioType, UnitEconomicsResult]:
        """Compute Low, Base, and High sensitivity scenarios with explicit assumptions."""
        low = UnitEconomicsInput(
            model_name=f"{base.model_name} (LOW)",
            initial_investment_inr=base.initial_investment_inr,
            startup_costs_inr=base.startup_costs_inr,
            monthly_fixed_expenses_inr=round(base.monthly_fixed_expenses_inr * 1.05, 2),
            variable_cost_per_unit_inr=base.variable_cost_per_unit_inr,
            selling_price_inr=base.selling_price_inr,
            monthly_units_sold=max(1, round(base.monthly_units_sold * 0.70)),
            cac_inr=round(base.cac_inr * 1.15, 2),
            avg_customer_lifespan_months=max(1.0, base.avg_customer_lifespan_months * 0.80),
            is_recurring=base.is_recurring,
            owner_draw_ratio=base.owner_draw_ratio,
            receivable_days=base.receivable_days,
            payable_days=base.payable_days,
            tax_mode=base.tax_mode,
        )
        high = UnitEconomicsInput(
            model_name=f"{base.model_name} (HIGH)",
            initial_investment_inr=base.initial_investment_inr,
            startup_costs_inr=base.startup_costs_inr,
            monthly_fixed_expenses_inr=base.monthly_fixed_expenses_inr,
            variable_cost_per_unit_inr=round(base.variable_cost_per_unit_inr * 0.92, 2),
            selling_price_inr=round(base.selling_price_inr * 1.05, 2),
            monthly_units_sold=max(base.monthly_units_sold + 1, round(base.monthly_units_sold * 1.40)),
            cac_inr=round(base.cac_inr * 0.85, 2),
            avg_customer_lifespan_months=base.avg_customer_lifespan_months * 1.25,
            is_recurring=base.is_recurring,
            owner_draw_ratio=base.owner_draw_ratio,
            receivable_days=base.receivable_days,
            payable_days=base.payable_days,
            tax_mode=base.tax_mode,
        )
        return {
            ScenarioType.LOW: self.compute_unit_economics(low),
            ScenarioType.BASE: self.compute_unit_economics(base),
            ScenarioType.HIGH: self.compute_unit_economics(high),
        }

    def solve_all_11_levels(
        self,
        *,
        offer_name: str,
        selling_price_inr: float,
        variable_cost_per_unit_inr: float,
        monthly_fixed_expenses_inr: float = 10_000.0,
        cac_inr: float = 1_500.0,
        tax_mode: str = "NEW_REGIME",
    ) -> list[LadderLevelPlan]:
        """Reverse-solve exact monthly units & revenue required across all 11 profit rungs (₹1 to ₹1L/day)."""
        net_unit = selling_price_inr - variable_cost_per_unit_inr - cac_inr
        if net_unit <= 0.0:
            raise ValueError("Contribution margin after variable cost and CAC must be positive")

        plans: list[LadderLevelPlan] = []
        for lvl in PROFIT_LADDER_LEVELS:
            target_monthly_net = lvl.daily_net_profit_inr * 30.0
            low_u = 1
            high_u = max(100, int((target_monthly_net + monthly_fixed_expenses_inr) / net_unit * 3.0) + 50)

            def _eval(u: int) -> UnitEconomicsResult:
                return self.compute_unit_economics(
                    UnitEconomicsInput(
                        model_name=offer_name,
                        monthly_fixed_expenses_inr=monthly_fixed_expenses_inr,
                        variable_cost_per_unit_inr=variable_cost_per_unit_inr,
                        selling_price_inr=selling_price_inr,
                        monthly_units_sold=u,
                        cac_inr=cac_inr,
                        is_recurring=True,
                        tax_mode=tax_mode,
                    )
                )

            while _eval(high_u).daily_net_profit_inr < lvl.daily_net_profit_inr:
                high_u *= 2

            while low_u < high_u:
                mid = (low_u + high_u) // 2
                if _eval(mid).daily_net_profit_inr >= lvl.daily_net_profit_inr:
                    high_u = mid
                else:
                    low_u = mid + 1

            solved = _eval(low_u)
            plans.append(
                LadderLevelPlan(
                    level=lvl.level,
                    offer_name=offer_name,
                    target_daily_net_profit_inr=lvl.daily_net_profit_inr,
                    achieved_daily_net_profit_inr=solved.daily_net_profit_inr,
                    required_monthly_units=low_u,
                    required_daily_transactions=solved.daily_transactions,
                    required_monthly_revenue_inr=solved.monthly_revenue_inr,
                    required_monthly_net_profit_inr=solved.net_profit_monthly_inr,
                    estimated_monthly_tax_inr=solved.taxes_monthly_inr,
                    required_working_capital_inr=solved.working_capital_inr,
                )
            )
        return plans
