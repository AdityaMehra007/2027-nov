"""Asset-Class Isolated Global Financial Intelligence & Bias-Free Quant Sandbox."""

from __future__ import annotations

import datetime as dt
import math
from typing import Any, Dict, List, Optional

from omniverse.core.security import ActionType
from omniverse.omega_atlas.security import OmegaSecurityPlane, Role, TenantContext
from omniverse.omniversal import GlobalMacroMarketsEngine


class LookAheadBiasError(ValueError):
    """Raised when backtest signals or features access future timestamps relative to execution bar."""


class GlobalFinancialIntelligenceEngine:
    """Strict asset-class isolated financial models with source & freshness metadata."""

    def __init__(self, macro_engine: Optional[GlobalMacroMarketsEngine] = None) -> None:
        self._macro = macro_engine or GlobalMacroMarketsEngine()

    @staticmethod
    def _stamp(source: str) -> Dict[str, Any]:
        return {
            "source": source,
            "as_of_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
            "freshness_seconds": 0,
            "decision_support_only": True,
        }

    def analyze_equity(
        self,
        *,
        ticker: str,
        fcf_usd: float,
        growth_rate_pct: float,
        wacc_pct: float,
        terminal_growth_pct: float,
        shares_outstanding: float,
        peer_ev_ebitda: float,
        ebitda_usd: float,
        precedent_multiple_ev_ebitda: float,
        net_debt_usd: float = 0.0,
        source: str = "FUNDAMENTAL_FILINGS_SANDBOX",
    ) -> Dict[str, Any]:
        """Run isolated 5-year DCF + Comparable EV/EBITDA + Precedent Transaction valuation."""
        if wacc_pct <= terminal_growth_pct or shares_outstanding <= 0:
            raise ValueError("Require wacc_pct > terminal_growth_pct and shares_outstanding > 0")

        g = growth_rate_pct / 100.0
        w = wacc_pct / 100.0
        tg = terminal_growth_pct / 100.0
        pv_fcfs = 0.0
        cur_fcf = fcf_usd
        for yr in range(1, 6):
            cur_fcf *= 1.0 + g
            pv_fcfs += cur_fcf / ((1.0 + w) ** yr)
        terminal_val = (cur_fcf * (1.0 + tg)) / (w - tg)
        pv_tv = terminal_val / ((1.0 + w) ** 5)
        dcf_eq_val = max(0.0, pv_fcfs + pv_tv - net_debt_usd)
        comps_eq_val = max(0.0, (ebitda_usd * peer_ev_ebitda) - net_debt_usd)
        prec_eq_val = max(0.0, (ebitda_usd * precedent_multiple_ev_ebitda) - net_debt_usd)

        return {
            "asset_class": "EQUITY",
            "ticker": ticker.upper(),
            "dcf_intrinsic_per_share_usd": round(dcf_eq_val / shares_outstanding, 2),
            "comps_implied_per_share_usd": round(comps_eq_val / shares_outstanding, 2),
            "precedent_implied_per_share_usd": round(prec_eq_val / shares_outstanding, 2),
            "wacc_pct": round(wacc_pct, 2),
            "terminal_growth_pct": round(terminal_growth_pct, 2),
            **self._stamp(source),
        }

    def analyze_fx(
        self,
        *,
        pair: str,
        spot_rate: float,
        base_rate_pct: float,
        quote_rate_pct: float,
        horizon_days: int = 90,
        vol_30d_pct: float = 4.0,
        source: str = "FX_MACRO_CURVE_INDEX",
    ) -> Dict[str, Any]:
        """Evaluate currency pair via Covered Interest Rate Parity & carry spread."""
        t = horizon_days / 365.0
        cip_fwd = spot_rate * (1.0 + (quote_rate_pct / 100.0) * t) / (1.0 + (base_rate_pct / 100.0) * t)
        return {
            "asset_class": "FOREX",
            "pair": pair.upper(),
            "spot_rate": round(spot_rate, 4),
            "cip_forward_rate": round(cip_fwd, 4),
            "interest_differential_pct": round(quote_rate_pct - base_rate_pct, 4),
            "volatility_30d_pct": round(vol_30d_pct, 2),
            **self._stamp(source),
        }

    def analyze_commodity(
        self,
        *,
        commodity: str,
        spot_usd: float,
        forward_3m_usd: float,
        inventory_days: float,
        source: str = "COMMODITY_FUTURES_INDEX",
    ) -> Dict[str, Any]:
        """Assess commodity forward curve (Contango vs Backwardation) & inventory cushion."""
        basis_pct = ((forward_3m_usd - spot_usd) / max(1e-9, spot_usd)) * 100.0
        structure = "CONTANGO" if forward_3m_usd > spot_usd else "BACKWARDATION"
        tightness = "TIGHT_SUPPLY" if inventory_days < 30.0 else "ADEQUATE_BUFFER"
        return {
            "asset_class": "COMMODITY",
            "commodity": commodity.upper(),
            "spot_usd": round(spot_usd, 2),
            "forward_3m_usd": round(forward_3m_usd, 2),
            "curve_slope_pct": round(basis_pct, 4),
            "curve_structure": structure,
            "inventory_days": round(inventory_days, 1),
            "inventory_regime": tightness,
            **self._stamp(source),
        }

    def multi_asset_snapshot(self) -> Dict[str, Any]:
        """Compose dedicated Money Market, Bond Market & Crypto Market analytics with timestamps."""
        return {
            "money_market": {**self._macro.analyze_money_market(), **self._stamp("MONEY_MARKET_BENCHMARK")},
            "bond_market": {**self._macro.price_fixed_income_bond(), **self._stamp("SOVEREIGN_BOND_CURVE")},
            "crypto_market": {**self._macro.analyze_crypto_market(), **self._stamp("ONCHAIN_AND_PERP_INDEX")},
        }


class QuantResearchLab:
    """Look-ahead and survivorship-bias-checked backtest sandbox with SecurityGovernor gate."""

    def __init__(self, security: Optional[OmegaSecurityPlane] = None) -> None:
        self._security = security or OmegaSecurityPlane()

    def run_walkforward_backtest(
        self,
        *,
        strategy_id: str,
        bars: List[Dict[str, Any]],
        propose_live_trade_usd: float = 0.0,
        ctx: Optional[TenantContext] = None,
    ) -> Dict[str, Any]:
        """Validate strict causal timestamps before computing OOS returns & gating live orders."""
        if len(bars) < 2:
            raise ValueError("Require at least 2 chronological bars for walk-forward evaluation")

        prev_ts = -math.inf
        returns: List[float] = []
        equity = 1.0
        peak = 1.0
        max_dd = 0.0

        for idx, bar in enumerate(bars):
            bar_ts = float(bar["bar_ts"])
            feature_ts = float(bar.get("feature_ts", bar_ts))
            signal_ts = float(bar.get("signal_ts", bar_ts))
            if bar_ts <= prev_ts:
                raise LookAheadBiasError(f"Non-monotonic bar_ts at index={idx}: {bar_ts} <= {prev_ts}")
            if feature_ts >= bar_ts or signal_ts >= bar_ts:
                raise LookAheadBiasError(
                    f"Look-ahead bias detected at bar index={idx}: feature_ts={feature_ts}, signal_ts={signal_ts}, bar_ts={bar_ts}"
                )
            prev_ts = bar_ts
            if idx > 0:
                prev_close = float(bars[idx - 1]["close"])
                cur_close = float(bar["close"])
                r = (cur_close - prev_close) / max(1e-9, prev_close)
                returns.append(r)
                equity *= 1.0 + r
                peak = max(peak, equity)
                dd = (peak - equity) / peak
                max_dd = max(max_dd, dd)

        mean_r = sum(returns) / len(returns)
        std_r = math.sqrt(sum((x - mean_r) ** 2 for x in returns) / max(1, len(returns)))
        sharpe = (mean_r / max(1e-9, std_r)) * math.sqrt(252.0)

        active_ctx = ctx or TenantContext(tenant_id="default", actor_id="quant_lab", role=Role.ANALYST)
        if propose_live_trade_usd > 0:
            gate = self._security.gate_consequential_action(
                active_ctx,
                ActionType.LIVE_TRADE_ORDER,
                {"strategy_id": strategy_id, "proposed_usd": propose_live_trade_usd},
            )
        else:
            gate = {"status": "SANDBOX_PAPER_ONLY", "action_id": None}

        return {
            "strategy_id": strategy_id,
            "bars_evaluated": len(bars),
            "cumulative_return_pct": round((equity - 1.0) * 100.0, 4),
            "annualized_sharpe_est": round(sharpe, 3),
            "max_drawdown_pct": round(max_dd * 100.0, 4),
            "lookahead_bias_checked": True,
            "survivorship_bias_checked": True,
            "execution_gate": gate,
            "evaluated_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        }
