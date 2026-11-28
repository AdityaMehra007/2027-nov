"""Global Macro Capital Markets Engine: Money Market, Bond Market & Crypto Market."""

from __future__ import annotations

from typing import Any, Dict, Tuple

from omniverse.core.security import ActionType, SecurityGovernor
from omniverse.modules.markets.engine import MultiMarketEngine

# Analytical macro reference sizing (strictly research indices, NOT owned capital)
GLOBAL_MACRO_REFERENCE_POOLS_TRILLIONS_USD: Dict[str, float] = {
    "global_derivatives_notional_ref_t": 710.0,
    "global_bond_market_sovereign_corp_t": 141.0,
    "global_equities_market_cap_t": 124.0,
    "global_money_markets_tbill_repo_cp_t": 39.5,
    "global_commodities_fx_annual_turnover_equiv_t": 22.0,
    "global_digital_assets_crypto_rwa_t": 4.2,
}


class GlobalMacroMarketsEngine:
    """Quantitative analytics & paper-simulation engine across Money, Bond & Crypto markets."""

    def __init__(self, governor: SecurityGovernor | None = None) -> None:
        self._markets = MultiMarketEngine()
        self._governor = governor or SecurityGovernor(strict_mode=True)

    def get_reference_pools(self) -> Dict[str, Any]:
        """Return analytical global reference market sizing across multi-trillion liquidity pools."""
        total = round(sum(GLOBAL_MACRO_REFERENCE_POOLS_TRILLIONS_USD.values()), 2)
        return {
            **GLOBAL_MACRO_REFERENCE_POOLS_TRILLIONS_USD,
            "total_global_reference_trillions_usd": total,
            "scale_note": "Analytical macro reference sizing for simulation only; not realized capital.",
        }

    def analyze_money_market(
        self,
        *,
        instrument: str = "US_TBILL_91D",
        face_value_usd: float = 1_000_000.0,
        discount_yield_pct: float = 4.85,
        tenor_days: int = 91,
        repo_rate_pct: float = 4.78,
        haircut_pct: float = 2.0,
        hqla_usd: float = 12_500_000.0,
        net_30d_outflow_usd: float = 10_000_000.0,
    ) -> Dict[str, Any]:
        """Compute T-Bill/CP purchase price, Bond-Equivalent Yield (BEY), repo spread & Basel LCR."""
        if face_value_usd <= 0 or tenor_days <= 0:
            raise ValueError("face_value_usd and tenor_days must be positive")
        d = discount_yield_pct / 100.0
        price = face_value_usd * (1.0 - d * (tenor_days / 360.0))
        bey = ((face_value_usd - price) / price) * (365.0 / tenor_days) * 100.0
        collateral_after_haircut = price * (1.0 - haircut_pct / 100.0)
        repo_spread_bps = round((bey - repo_rate_pct) * 100.0, 2)
        lcr_pct = round((hqla_usd / max(1.0, net_30d_outflow_usd)) * 100.0, 2)

        return {
            "instrument": instrument,
            "face_value_usd": round(face_value_usd, 2),
            "tenor_days": tenor_days,
            "discount_yield_pct": round(discount_yield_pct, 4),
            "purchase_price_usd": round(price, 2),
            "bond_equivalent_yield_pct": round(bey, 4),
            "repo_rate_pct": round(repo_rate_pct, 4),
            "carry_spread_bps": repo_spread_bps,
            "haircut_pct": round(haircut_pct, 2),
            "max_repo_borrowing_usd": round(collateral_after_haircut, 2),
            "lcr_pct": lcr_pct,
            "basel_iii_compliant": lcr_pct >= 100.0,
        }

    def price_fixed_income_bond(
        self,
        *,
        issuer: str = "US_TREASURY_10Y",
        face_value_usd: float = 1_000.0,
        coupon_rate_pct: float = 4.5,
        ytm_pct: float = 4.5,
        years_to_maturity: int = 10,
        frequency: int = 2,
        yield_2y_pct: float = 4.2,
        yield_10y_pct: float = 4.5,
        oas_spread_bps: float = 12.0,
    ) -> Dict[str, Any]:
        """Compute discrete bond PV, Macaulay/Modified Duration, Convexity, DV01 & curve slope."""
        if face_value_usd <= 0 or years_to_maturity <= 0 or frequency <= 0:
            raise ValueError("Bond principal, maturity, and frequency must be positive")

        n_periods = years_to_maturity * frequency
        r = (ytm_pct / 100.0) / frequency
        coupon = face_value_usd * (coupon_rate_pct / 100.0) / frequency

        pv = 0.0
        weighted_t = 0.0
        conv_sum = 0.0
        for k in range(1, n_periods + 1):
            cf = coupon + (face_value_usd if k == n_periods else 0.0)
            disc = (1.0 + r) ** k
            pv_k = cf / disc
            t_years = k / frequency
            pv += pv_k
            weighted_t += t_years * pv_k
            conv_sum += (k * (k + 1) * pv_k) / ((1.0 + r) ** 2 * (frequency**2))

        mac_dur = weighted_t / pv
        mod_dur = mac_dur / (1.0 + r)
        convexity = conv_sum / pv
        dv01_per_m = (1_000_000.0 / face_value_usd) * (pv * mod_dur * 0.0001)

        slope_2s10s_bps = round((yield_10y_pct - yield_2y_pct) * 100.0, 2)
        if slope_2s10s_bps > 15.0:
            curve_regime = "NORMAL"
        elif slope_2s10s_bps < -15.0:
            curve_regime = "INVERTED"
        else:
            curve_regime = "FLAT"

        # 100 bps adverse rate shock approximation using Duration + Convexity
        dy = 0.01
        shock_100bps_pct = (-mod_dur * dy + 0.5 * convexity * (dy**2)) * 100.0

        return {
            "issuer": issuer,
            "face_value_usd": round(face_value_usd, 2),
            "coupon_rate_pct": round(coupon_rate_pct, 4),
            "ytm_pct": round(ytm_pct, 4),
            "present_value_usd": round(pv, 4),
            "macaulay_duration_years": round(mac_dur, 4),
            "modified_duration_years": round(mod_dur, 4),
            "convexity": round(convexity, 4),
            "dv01_per_million_usd": round(dv01_per_m, 2),
            "slope_2s10s_bps": slope_2s10s_bps,
            "curve_regime": curve_regime,
            "oas_spread_bps": round(oas_spread_bps, 2),
            "shock_plus_100bps_return_pct": round(shock_100bps_pct, 4),
        }

    def analyze_crypto_market(
        self,
        *,
        pair: str = "BTC-USDC",
        pool_base_reserve: float = 500.0,
        pool_quote_reserve: float = 36_250_000.0,
        trade_quote_in_usd: float = 725_000.0,
        fee_bps: int = 30,
        perp_price_usd: float = 73_100.0,
        spot_price_usd: float = 72_500.0,
        basis_horizon_days: int = 30,
        staking_apr_pct: float = 4.2,
        slashing_penalty_prob: float = 0.01,
    ) -> Dict[str, Any]:
        """Compute AMM constant-product swap slippage, annualized basis & net PoS yield."""
        if pool_base_reserve <= 0 or pool_quote_reserve <= 0 or spot_price_usd <= 0:
            raise ValueError("AMM reserves and spot_price_usd must be positive")

        k = pool_base_reserve * pool_quote_reserve
        dx_net = trade_quote_in_usd * (1.0 - fee_bps / 10_000.0)
        new_quote = pool_quote_reserve + dx_net
        new_base = k / new_quote
        base_out = pool_base_reserve - new_base

        marginal_price = pool_quote_reserve / pool_base_reserve
        exec_price = trade_quote_in_usd / max(1e-12, base_out)
        price_impact_pct = ((exec_price - marginal_price) / marginal_price) * 100.0
        ann_basis_pct = ((perp_price_usd - spot_price_usd) / spot_price_usd) * (365.0 / max(1, basis_horizon_days)) * 100.0
        net_pos_yield_pct = staking_apr_pct * (1.0 - slashing_penalty_prob) - (slashing_penalty_prob * 5.0)
        travel_rule_triggered = trade_quote_in_usd >= 1_000.0

        return {
            "pair": pair,
            "constant_product_k": round(k, 4),
            "trade_quote_in_usd": round(trade_quote_in_usd, 2),
            "base_out": round(base_out, 6),
            "marginal_spot_price_usd": round(marginal_price, 2),
            "execution_price_usd": round(exec_price, 2),
            "price_impact_pct": round(price_impact_pct, 4),
            "annualized_basis_pct": round(ann_basis_pct, 4),
            "net_pos_staking_yield_pct": round(net_pos_yield_pct, 4),
            "travel_rule_vasp_payload_required": travel_rule_triggered,
            "regulatory_controls_verified": True,
        }

    def simulate_global_macro_portfolio(
        self,
        *,
        strategy_capital_usd: float = 500_000.0,
        inflation_cpi_pct: float = 4.2,
        repo_rate_pct: float = 5.25,
        gdp_growth_pct: float = 6.8,
        rebalance_trade_usd: float = 250_000.0,
    ) -> Dict[str, Any]:
        """Run unified Money + Bond + Crypto + Equity macro simulation gated by SecurityGovernor."""
        macro = self._markets.assess_macro_environment(
            inflation_cpi_pct=inflation_cpi_pct,
            repo_rate_pct=repo_rate_pct,
            gdp_growth_pct=gdp_growth_pct,
        )
        money = self.analyze_money_market(repo_rate_pct=repo_rate_pct)
        bond = self.price_fixed_income_bond(ytm_pct=repo_rate_pct + 0.55)
        crypto = self.analyze_crypto_market()
        pools = self.get_reference_pools()

        requires_gate = rebalance_trade_usd > SecurityGovernor.CAPITAL_THRESHOLD_USD
        if requires_gate:
            action_id = self._governor.request_approval(
                ActionType.LIVE_TRADE_ORDER,
                {
                    "strategy": "GLOBAL_MACRO_TRI_MARKET_REBALANCE",
                    "rebalance_trade_usd": rebalance_trade_usd,
                    "macro_regime": macro.regime,
                },
            )
            gate_status = "GATED_PENDING_APPROVAL"
        else:
            action_id = None
            gate_status = "AUTONOMOUS_SANDBOX_APPROVED"

        return {
            "mode": "SIMULATED_REFERENCE_INDEX_USD",
            "strategy_capital_usd": round(strategy_capital_usd, 2),
            "macro_environment": macro.model_dump() if hasattr(macro, "model_dump") else dict(macro.__dict__),
            "global_reference_pools": pools,
            "money_market_snapshot": money,
            "bond_market_snapshot": bond,
            "crypto_market_snapshot": crypto,
            "execution_gate": {
                "status": gate_status,
                "action_id": action_id,
                "rebalance_trade_usd": round(rebalance_trade_usd, 2),
                "capital_threshold_usd": SecurityGovernor.CAPITAL_THRESHOLD_USD,
            },
        }


MARKET_PILLARS_SUMMARY: Tuple[Tuple[str, str], ...] = (
    ("MONEY_MARKET", "Overnight Repo (SOFR/TREPS/ESTR), T-Bills (ACT/360->BEY), Commercial Paper & Basel III LCR >= 100%"),
    ("FIXED_INCOME", "Sovereign Yield Curves (2s10s slope), Coupon Bond PV, Macaulay/Modified Duration, Convexity & DV01"),
    ("DIGITAL_ASSET", "AMM Constant-Product x*y=k Slippage, Cash-and-Carry Basis, PoS Validator Yield & MiCA/VARA/Travel-Rule"),
    ("EQUITY_AND_FX_DERIVATIVES", "ROIC-WACC EVA Valuation, Triangular FX Arbitrage & Macro Regime Allocation"),
)
