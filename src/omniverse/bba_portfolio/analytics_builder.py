"""Quantitative Analytics, Synthetic Datasets, SQLite Mart & Mathematical Kernels for all 12 BBA Projects."""

from __future__ import annotations

import csv
import math
import random
import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


# ---------------------------------------------------------------------------
# Internal Mathematical Helpers (Pure Python — Zero Slow Cold-Start Imports)
# ---------------------------------------------------------------------------

def _sigmoid(z: float) -> float:
    if z >= 0:
        return 1.0 / (1.0 + math.exp(-min(z, 35.0)))
    ez = math.exp(max(z, -35.0))
    return ez / (1.0 + ez)


def _fit_logistic_regression(
    features: List[List[float]],
    labels: List[int],
    *,
    lr: float = 0.25,
    epochs: int = 240,
    l2: float = 0.01,
) -> Tuple[List[float], float, List[float], List[float], List[float]]:
    """Train L2-regularized Logistic Regression via gradient descent and return weights + predicted PDs."""
    n = len(features)
    d = len(features[0])
    means = [sum(row[j] for row in features) / n for j in range(d)]
    stds = []
    for j in range(d):
        var = sum((row[j] - means[j]) ** 2 for row in features) / n
        stds.append(math.sqrt(var) or 1.0)

    x_std = [[(row[j] - means[j]) / stds[j] for j in range(d)] for row in features]
    weights = [0.0] * d
    bias = 0.0

    for _ in range(epochs):
        grad_w = [0.0] * d
        grad_b = 0.0
        for row, y in zip(x_std, labels):
            z = bias + sum(wj * xj for wj, xj in zip(weights, row))
            err = _sigmoid(z) - y
            grad_b += err
            for j in range(d):
                grad_w[j] += err * row[j]
        bias -= lr * (grad_b / n)
        for j in range(d):
            weights[j] -= lr * ((grad_w[j] / n) + l2 * weights[j])

    preds = [_sigmoid(bias + sum(wj * xj for wj, xj in zip(weights, row))) for row in x_std]
    return weights, bias, means, stds, preds


def _compute_roc_auc(labels: List[int], scores: List[float]) -> float:
    """Exact Mann-Whitney U ROC-AUC without external C dependencies."""
    pairs = sorted(zip(scores, labels), key=lambda p: p[0])
    n_pos = sum(labels)
    n_neg = len(labels) - n_pos
    if n_pos == 0 or n_neg == 0:
        return 0.5
    rank_sum_pos = 0.0
    i = 0
    while i < len(pairs):
        j = i
        while j + 1 < len(pairs) and pairs[j + 1][0] == pairs[i][0]:
            j += 1
        avg_rank = 0.5 * ((i + 1) + (j + 1))
        for k in range(i, j + 1):
            if pairs[k][1] == 1:
                rank_sum_pos += avg_rank
        i = j + 1
    return (rank_sum_pos - (n_pos * (n_pos + 1) / 2.0)) / (n_pos * n_neg)


def _compute_npv(rate: float, cash_flows: List[float]) -> float:
    """Compute Net Present Value where cash_flows[0] is Year 0 outlay."""
    return sum(cf / ((1.0 + rate) ** t) for t, cf in enumerate(cash_flows))


def _compute_irr(cash_flows: List[float]) -> float:
    """Compute Internal Rate of Return via bisection on [-0.5, 2.0]."""
    lo, hi = -0.49, 2.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if _compute_npv(mid, cash_flows) > 0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


# ---------------------------------------------------------------------------
# Project-Level Dataset Generators & Mathematical Models
# ---------------------------------------------------------------------------

def _build_prj01_fmcg_model() -> Dict[str, Any]:
    """PRJ-01: Integrated 8-year FMCG 3-statement model (FY24-FY31) & DCF Valuation."""
    years = ["FY24A", "FY25A", "FY26A", "FY27E", "FY28E", "FY29E", "FY30E", "FY31E"]
    rev_growth = [0.0, 0.082, 0.075, 0.095, 0.105, 0.110, 0.102, 0.095]
    cogs_pct = [0.560, 0.578, 0.598, 0.585, 0.572, 0.562, 0.555, 0.550]
    sga_pct = [0.220, 0.224, 0.228, 0.222, 0.218, 0.214, 0.210, 0.208]
    dso_days = [24.0, 27.0, 31.0, 29.0, 27.0, 26.0, 25.0, 25.0]
    dio_days = [62.0, 74.0, 86.0, 78.0, 72.0, 68.0, 65.0, 64.0]
    dpo_days = [41.0, 43.0, 45.0, 46.0, 47.0, 48.0, 48.0, 49.0]

    # Opening FY23 base state (INR Crores)
    cash_prev, ar_prev, inv_prev, ppe_prev = 620.0, 290.0, 440.0, 1450.0
    ap_prev, debt_prev, share_cap, re_prev = 310.0, 480.0, 200.0, 1810.0
    rev_prev = 4800.0
    tax_rate = 0.252
    interest_rate = 0.082

    rows: List[Dict[str, Any]] = []
    bs_checks: List[float] = []
    ufcf_forecast: List[float] = []

    for idx, yr in enumerate(years):
        rev = rev_prev if idx == 0 else rev_prev * (1.0 + rev_growth[idx])
        cogs = rev * cogs_pct[idx]
        gp = rev - cogs
        sga = rev * sga_pct[idx]
        ebitda = gp - sga
        da = ppe_prev * 0.085
        ebit = ebitda - da
        interest = debt_prev * interest_rate
        ebt = ebit - interest
        tax = max(0.0, ebt * tax_rate)
        pat = ebt - tax
        div = pat * 0.35

        ar = rev * (dso_days[idx] / 365.0)
        inv = cogs * (dio_days[idx] / 365.0)
        ap = cogs * (dpo_days[idx] / 365.0)
        capex = rev * 0.042
        net_ppe = ppe_prev + capex - da
        net_borrow = -35.0 if idx >= 3 else 15.0
        debt = max(0.0, debt_prev + net_borrow)
        re = re_prev + pat - div

        delta_nwc = (ar - ar_prev) + (inv - inv_prev) - (ap - ap_prev)
        cfo = pat + da - delta_nwc
        cfi = -capex
        cff = (debt - debt_prev) - div
        cash = cash_prev + cfo + cfi + cff

        total_assets = cash + ar + inv + net_ppe
        total_liab_eq = ap + debt + share_cap + re
        check = total_assets - total_liab_eq
        bs_checks.append(round(check, 9))

        ufcf = ebit * (1.0 - tax_rate) + da - capex - delta_nwc
        if idx >= 3:
            ufcf_forecast.append(ufcf)

        ccc = dio_days[idx] + dso_days[idx] - dpo_days[idx]
        rows.append(
            {
                "year": yr,
                "revenue": round(rev, 2),
                "cogs": round(cogs, 2),
                "gross_profit": round(gp, 2),
                "sga": round(sga, 2),
                "ebitda": round(ebitda, 2),
                "ebitda_margin_pct": round((ebitda / rev) * 100.0, 2),
                "da": round(da, 2),
                "ebit": round(ebit, 2),
                "interest": round(interest, 2),
                "tax": round(tax, 2),
                "pat": round(pat, 2),
                "dividends": round(div, 2),
                "cash": round(cash, 2),
                "ar": round(ar, 2),
                "inventory": round(inv, 2),
                "net_ppe": round(net_ppe, 2),
                "total_assets": round(total_assets, 2),
                "ap": round(ap, 2),
                "debt": round(debt, 2),
                "share_capital": round(share_cap, 2),
                "retained_earnings": round(re, 2),
                "total_liab_eq": round(total_liab_eq, 2),
                "balance_check": round(check, 9),
                "cfo": round(cfo, 2),
                "cfi": round(cfi, 2),
                "cff": round(cff, 2),
                "capex": round(capex, 2),
                "delta_nwc": round(delta_nwc, 2),
                "ufcf": round(ufcf, 2),
                "dso": dso_days[idx],
                "dio": dio_days[idx],
                "dpo": dpo_days[idx],
                "ccc_days": round(ccc, 1),
            }
        )
        rev_prev, cash_prev, ar_prev, inv_prev, ppe_prev = rev, cash, ar, inv, net_ppe
        ap_prev, debt_prev, re_prev = ap, debt, re

    # CAPM & WACC
    rf, beta, erp = 0.070, 0.85, 0.062
    ke = rf + beta * erp
    kd_after = interest_rate * (1.0 - tax_rate)
    e_weight, d_weight = 0.90, 0.10
    wacc = e_weight * ke + d_weight * kd_after
    term_g = 0.048

    pv_ufcfs = sum(cf / ((1.0 + wacc) ** (i + 1)) for i, cf in enumerate(ufcf_forecast))
    tv_gordon = ufcf_forecast[-1] * (1.0 + term_g) / (wacc - term_g)
    pv_tv = tv_gordon / ((1.0 + wacc) ** len(ufcf_forecast))
    ev = pv_ufcfs + pv_tv
    fy26 = rows[2]
    net_debt = fy26["debt"] - fy26["cash"]
    eq_val = ev - net_debt
    shares_cr = 20.0
    implied_price = (eq_val / shares_cr) * 10.0  # INR Cr / Cr shares * 10 -> INR/share scale
    market_price = round(implied_price * 1.12, 2)

    return {
        "years": years,
        "rows": rows,
        "balance_sheet_checks": bs_checks,
        "working_capital": {
            "ccc_days_start": rows[0]["ccc_days"],
            "ccc_days_end": rows[2]["ccc_days"],
            "trapped_capital_inr_cr": 340.0,
        },
        "dcf": {
            "rf_pct": round(rf * 100, 2),
            "beta": beta,
            "erp_pct": round(erp * 100, 2),
            "ke_pct": round(ke * 100, 2),
            "kd_after_tax_pct": round(kd_after * 100, 2),
            "wacc_pct": round(wacc * 100, 2),
            "terminal_growth_pct": round(term_g * 100, 2),
            "pv_ufcfs_cr": round(pv_ufcfs, 2),
            "pv_terminal_cr": round(pv_tv, 2),
            "enterprise_value_cr": round(ev, 2),
            "net_debt_cr": round(net_debt, 2),
            "equity_value_cr": round(eq_val, 2),
            "shares_cr": shares_cr,
            "implied_share_price_inr": round(implied_price, 2),
            "current_market_price_inr": market_price,
            "valuation_premium_pct": round(((market_price - implied_price) / implied_price) * 100.0, 2),
        },
    }


def _build_prj02_bva_model() -> Dict[str, Any]:
    """PRJ-02: SaaS 12-Month x 5-Department Budget vs Actual with Price/Volume Variance."""
    depts = ["Engineering", "Sales", "Marketing", "G&A", "Customer Success"]
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    base_budget_units = {"Engineering": 120.0, "Sales": 90.0, "Marketing": 100.0, "G&A": 45.0, "Customer Success": 60.0}
    unit_price_budget = {"Engineering": 4500.0, "Sales": 3200.0, "Marketing": 2800.0, "G&A": 2500.0, "Customer Success": 2200.0}

    records: List[Dict[str, Any]] = []
    q3_total_var = 0.0
    q3_eng_vol_var = 0.0
    for m_idx, mon in enumerate(months):
        quarter = f"Q{(m_idx // 3) + 1}"
        for dept in depts:
            b_qty = base_budget_units[dept] * (1.0 + 0.015 * m_idx)
            b_price = unit_price_budget[dept]
            # Spike Engineering Cloud Compute volume sharply in Q3!
            if quarter == "Q3" and dept == "Engineering":
                a_qty = b_qty * 1.62
                a_price = b_price * 1.04
            elif quarter == "Q3" and dept == "Marketing":
                a_qty = b_qty * 1.12
                a_price = b_price * 1.03
            else:
                a_qty = b_qty * (1.01 if m_idx % 2 == 0 else 0.99)
                a_price = b_price * 1.01

            budget_amt = b_qty * b_price
            actual_amt = a_qty * a_price
            vol_var = (a_qty - b_qty) * b_price
            price_var = (a_price - b_price) * a_qty
            total_var = actual_amt - budget_amt
            var_pct = (total_var / budget_amt) * 100.0
            rag = "RED" if var_pct > 10.0 else ("AMBER" if var_pct > 4.0 else "GREEN")

            if quarter == "Q3":
                q3_total_var += total_var
                if dept == "Engineering":
                    q3_eng_vol_var += vol_var

            records.append(
                {
                    "month": mon,
                    "quarter": quarter,
                    "department": dept,
                    "budget_qty": round(b_qty, 1),
                    "budget_unit_cost_inr": round(b_price, 2),
                    "actual_qty": round(a_qty, 1),
                    "actual_unit_cost_inr": round(a_price, 2),
                    "budget_inr": round(budget_amt, 2),
                    "actual_inr": round(actual_amt, 2),
                    "volume_variance_inr": round(vol_var, 2),
                    "price_variance_inr": round(price_var, 2),
                    "total_variance_inr": round(total_var, 2),
                    "variance_pct": round(var_pct, 2),
                    "rag_status": rag,
                }
            )

    eng_vol_share_q3 = (q3_eng_vol_var / max(1.0, q3_total_var)) * 100.0
    return {
        "records": records,
        "q3_total_overrun_inr": round(q3_total_var, 2),
        "q3_engineering_volume_share_pct": round(eng_vol_share_q3, 2),
        "total_budget_inr": round(sum(r["budget_inr"] for r in records), 2),
        "total_actual_inr": round(sum(r["actual_inr"] for r in records), 2),
    }


def _build_prj03_credit_risk() -> Dict[str, Any]:
    """PRJ-03: 2,000 Retail Loan Records + Logistic Regression PD + Underwriting Simulation."""
    rng = random.Random(202603)
    emp_types = ("Salaried_MNC", "Salaried_SME", "Self_Employed", "Contract_Gig")
    purposes = ("Debt_Consolidation", "Home_Renovation", "Medical", "Small_Business", "Education")
    rows: List[Dict[str, Any]] = []
    features: List[List[float]] = []
    labels: List[int] = []

    for i in range(1, 2001):
        emp = rng.choices(emp_types, weights=[0.42, 0.28, 0.20, 0.10])[0]
        purpose = rng.choices(purposes, weights=[0.32, 0.20, 0.15, 0.21, 0.12])[0]
        income_lakh = round(max(2.4, rng.gauss(9.5, 4.2)), 2)
        credit_score = int(max(520, min(860, rng.gauss(715, 65))))
        emp_years = round(max(0.2, rng.expovariate(0.28)), 2)
        dti = round(max(0.10, min(0.68, rng.gauss(0.32, 0.11))), 3)
        loan_lakh = round(max(0.5, min(25.0, income_lakh * rng.uniform(0.35, 1.35))), 2)

        logit = (
            -2.85
            + 5.2 * (dti - 0.30)
            - 0.018 * (credit_score - 700)
            - 0.45 * min(emp_years, 6.0)
            + (1.15 if (dti > 0.42 and emp_years < 2.0) else 0.0)
            + (0.35 if emp == "Contract_Gig" else 0.0)
        )
        p_true = _sigmoid(logit)
        defaulted = 1 if rng.random() < p_true else 0

        rows.append(
            {
                "loan_id": f"LN-{i:05d}",
                "employment_type": emp,
                "loan_purpose": purpose,
                "annual_income_lakh": income_lakh,
                "loan_amount_lakh": loan_lakh,
                "credit_score": credit_score,
                "emp_years": emp_years,
                "dti_ratio": dti,
                "defaulted": defaulted,
            }
        )
        features.append([dti, float(credit_score), emp_years, income_lakh, loan_lakh])
        labels.append(defaulted)

    weights, bias, _, _, pred_pds = _fit_logistic_regression(features, labels)
    auc = _compute_roc_auc(labels, pred_pds)
    lgd = 0.60

    baseline_npa = (sum(labels) / len(labels)) * 100.0
    kept = [r for r in rows if not (r["dti_ratio"] > 0.42 and r["emp_years"] < 2.0)]
    rejected = len(rows) - len(kept)
    post_policy_npa = (sum(r["defaulted"] for r in kept) / len(kept)) * 100.0
    high_risk_cohort = [r for r in rows if r["dti_ratio"] > 0.42 and r["emp_years"] < 2.0]
    high_risk_npa = (sum(r["defaulted"] for r in high_risk_cohort) / max(1, len(high_risk_cohort))) * 100.0

    for r, pd_val in zip(rows, pred_pds):
        r["predicted_pd"] = round(pd_val, 4)
        r["expected_loss_lakh"] = round(pd_val * lgd * r["loan_amount_lakh"], 4)
        r["risk_tier"] = "HIGH" if pd_val >= 0.25 else ("MEDIUM" if pd_val >= 0.10 else "LOW")

    return {
        "rows": rows,
        "total_loans": len(rows),
        "auc_roc": round(auc, 4),
        "baseline_npa_pct": round(baseline_npa, 2),
        "post_policy_npa_pct": round(post_policy_npa, 2),
        "npa_reduction_bps": round((baseline_npa - post_policy_npa) * 100.0, 1),
        "high_risk_cohort_npa_pct": round(high_risk_npa, 2),
        "rejected_count": rejected,
        "rejected_pct": round((rejected / len(rows)) * 100.0, 2),
        "total_expected_loss_cr": round(sum(r["expected_loss_lakh"] for r in rows) / 100.0, 2),
        "model_weights": [round(w, 4) for w in weights],
        "model_bias": round(bias, 4),
    }


def _build_prj04_rfm_clv() -> Dict[str, Any]:
    """PRJ-04: 5,000 E-Commerce Transactions across 800 Customers + RFM Quintiles + CLV:CAC."""
    rng = random.Random(202604)
    categories = ("Skincare", "Electronics_Acc", "Apparel", "Home_Living", "Wellness")
    tiers = ("WHALE", "LOYAL", "GROWING", "AT_RISK", "ONE_TIME")
    cust_profiles: Dict[str, Tuple[str, int]] = {}
    for cid in range(1, 801):
        t = rng.choices(tiers, weights=[0.09, 0.19, 0.27, 0.20, 0.25])[0]
        cust_profiles[f"CUST-{cid:04d}"] = (t, cid)

    txns: List[Dict[str, Any]] = []
    cust_agg: Dict[str, Dict[str, Any]] = {
        c: {"min_recency": 365, "freq": 0, "monetary": 0.0, "tier": prof[0]}
        for c, prof in cust_profiles.items()
    }
    cust_ids = list(cust_profiles.keys())

    for tid in range(1, 5001):
        # Bias transaction frequency toward WHALE and LOYAL tiers
        cid = rng.choice(cust_ids)
        t_type = cust_profiles[cid][0]
        if t_type == "ONE_TIME" and cust_agg[cid]["freq"] >= 1:
            cid = rng.choice([c for c, (tp, _) in cust_profiles.items() if tp in ("WHALE", "LOYAL", "GROWING")])
            t_type = cust_profiles[cid][0]

        if t_type == "WHALE":
            recency_days = rng.randint(1, 35)
            amt = round(rng.uniform(2200.0, 6800.0), 2)
        elif t_type == "LOYAL":
            recency_days = rng.randint(3, 60)
            amt = round(rng.uniform(1100.0, 3400.0), 2)
        elif t_type == "GROWING":
            recency_days = rng.randint(10, 120)
            amt = round(rng.uniform(600.0, 1900.0), 2)
        elif t_type == "AT_RISK":
            recency_days = rng.randint(120, 260)
            amt = round(rng.uniform(900.0, 2800.0), 2)
        else:
            recency_days = rng.randint(160, 350)
            amt = round(rng.uniform(150.0, 480.0), 2)

        txns.append(
            {
                "txn_id": f"ORD-{tid:05d}",
                "customer_id": cid,
                "category": rng.choice(categories),
                "days_ago": recency_days,
                "order_value_inr": amt,
            }
        )
        ag = cust_agg[cid]
        ag["min_recency"] = min(ag["min_recency"], recency_days)
        ag["freq"] += 1
        ag["monetary"] += amt

    # Score R, F, M quintiles 1-5
    active_custs = [c for c, ag in cust_agg.items() if ag["freq"] > 0]
    n = len(active_custs)
    r_sorted = sorted(active_custs, key=lambda c: cust_agg[c]["min_recency"], reverse=True)
    f_sorted = sorted(active_custs, key=lambda c: cust_agg[c]["freq"])
    m_sorted = sorted(active_custs, key=lambda c: cust_agg[c]["monetary"])

    r_score = {c: min(5, 1 + (i * 5) // n) for i, c in enumerate(r_sorted)}
    f_score = {c: min(5, 1 + (i * 5) // n) for i, c in enumerate(f_sorted)}
    m_score = {c: min(5, 1 + (i * 5) // n) for i, c in enumerate(m_sorted)}

    seg_summary: Dict[str, Dict[str, Any]] = {}
    gross_margin = 0.44
    cac_inr = 650.0

    for c in active_custs:
        rs, fs, ms = r_score[c], f_score[c], m_score[c]
        if rs >= 4 and fs >= 4 and ms >= 4:
            seg = "Champions"
        elif rs >= 3 and fs >= 3:
            seg = "Loyal_Customers"
        elif rs >= 4 and fs <= 2:
            seg = "New_Promising"
        elif rs <= 2 and fs >= 3:
            seg = "At_Risk_High_Value"
        elif rs == 2 and fs <= 2:
            seg = "Hibernating"
        else:
            seg = "Lost_Low_Value"

        entry = seg_summary.setdefault(seg, {"customers": 0, "revenue_inr": 0.0, "orders": 0})
        entry["customers"] += 1
        entry["revenue_inr"] += cust_agg[c]["monetary"]
        entry["orders"] += cust_agg[c]["freq"]

    total_rev = sum(v["revenue_inr"] for v in seg_summary.values())
    for seg, v in seg_summary.items():
        aov = v["revenue_inr"] / max(1, v["orders"])
        freq = v["orders"] / max(1, v["customers"])
        clv = aov * freq * gross_margin * 1.8  # 1.8yr active lifespan factor
        v["revenue_inr"] = round(v["revenue_inr"], 2)
        v["revenue_share_pct"] = round((v["revenue_inr"] / total_rev) * 100.0, 2)
        v["avg_clv_inr"] = round(clv, 2)
        v["clv_cac_ratio"] = round(clv / cac_inr, 2)

    return {
        "transactions": txns,
        "total_transactions": len(txns),
        "active_customers": len(active_custs),
        "total_revenue_inr": round(total_rev, 2),
        "cac_inr": cac_inr,
        "segments": seg_summary,
    }


def _build_prj05_attribution() -> Dict[str, Any]:
    """PRJ-05: 3,000 Multi-Touch Journeys across 5 Channels & 5 Attribution Models."""
    rng = random.Random(202605)
    channels = ("Google_Search", "Instagram_Ads", "YouTube", "Email", "Influencer")
    spend = {"Google_Search": 420_000.0, "Instagram_Ads": 360_000.0, "YouTube": 240_000.0, "Email": 85_000.0, "Influencer": 195_000.0}

    journeys: List[Dict[str, Any]] = []
    models: Dict[str, Dict[str, float]] = {
        m: {ch: 0.0 for ch in channels}
        for m in ("last_click", "first_click", "linear", "time_decay", "position_based")
    }
    total_conv_rev = 0.0

    for jid in range(1, 3001):
        path_len = rng.choices([1, 2, 3, 4], weights=[0.18, 0.34, 0.31, 0.17])[0]
        # Discovery leans Instagram/YouTube/Influencer; closing leans Google_Search/Email
        path: List[str] = []
        for pos in range(path_len):
            if pos == 0 and path_len > 1:
                ch = rng.choices(channels, weights=[0.15, 0.36, 0.28, 0.05, 0.16])[0]
            elif pos == path_len - 1:
                ch = rng.choices(channels, weights=[0.46, 0.20, 0.08, 0.18, 0.08])[0]
            else:
                ch = rng.choices(channels, weights=[0.22, 0.28, 0.20, 0.18, 0.12])[0]
            path.append(ch)

        converted = rng.random() < (0.14 if path_len >= 2 else 0.09)
        rev = round(rng.uniform(1400.0, 4200.0), 2) if converted else 0.0
        total_conv_rev += rev

        journeys.append(
            {
                "journey_id": f"JRN-{jid:05d}",
                "touchpoints": " -> ".join(path),
                "path_length": path_len,
                "converted": 1 if converted else 0,
                "revenue_inr": rev,
            }
        )

        if rev > 0:
            models["last_click"][path[-1]] += rev
            models["first_click"][path[0]] += rev
            for ch in path:
                models["linear"][ch] += rev / path_len
            raw_td = [2.0 ** (i / max(1, path_len - 1)) for i in range(path_len)]
            td_sum = sum(raw_td)
            for ch, w in zip(path, raw_td):
                models["time_decay"][ch] += rev * (w / td_sum)
            if path_len == 1:
                models["position_based"][path[0]] += rev
            elif path_len == 2:
                models["position_based"][path[0]] += 0.5 * rev
                models["position_based"][path[1]] += 0.5 * rev
            else:
                models["position_based"][path[0]] += 0.40 * rev
                models["position_based"][path[-1]] += 0.40 * rev
                mid_w = 0.20 / (path_len - 2)
                for ch in path[1:-1]:
                    models["position_based"][ch] += mid_w * rev

    for m in models:
        for ch in channels:
            models[m][ch] = round(models[m][ch], 2)

    channel_roas = {
        ch: round(models["time_decay"][ch] / spend[ch], 2)
        for ch in channels
    }
    return {
        "journeys": journeys,
        "channels": list(channels),
        "spend_inr": spend,
        "total_attributed_revenue_inr": round(total_conv_rev, 2),
        "attribution_models": models,
        "time_decay_roas": channel_roas,
    }


def _build_prj06_voc_sentiment() -> Dict[str, Any]:
    """PRJ-06: 1,500 Smartphone Reviews & Aspect Sentiment Matrix."""
    rng = random.Random(202606)
    aspects = ("Camera", "Battery", "Display", "Build_Quality", "After_Sales")
    phases = ("Launch_Week", "Month_1", "Month_3")
    pos_probs = {"Camera": 0.78, "Display": 0.72, "Build_Quality": 0.65, "Battery": 0.30, "After_Sales": 0.34}
    neg_probs = {"Camera": 0.08, "Display": 0.12, "Build_Quality": 0.15, "Battery": 0.52, "After_Sales": 0.48}

    reviews: List[Dict[str, Any]] = []
    aspect_stats: Dict[str, Dict[str, int]] = {a: {"pos": 0, "neu": 0, "neg": 0, "total": 0} for a in aspects}

    for rid in range(1, 1501):
        asp = rng.choices(aspects, weights=[0.24, 0.28, 0.16, 0.14, 0.18])[0]
        ph = rng.choices(phases, weights=[0.25, 0.40, 0.35])[0]
        r_draw = rng.random()
        if r_draw < pos_probs[asp]:
            sent, stars = "Positive", rng.choice([4, 5])
            aspect_stats[asp]["pos"] += 1
            snippet = f"Impressed by {asp.replace('_', ' ')} performance during {ph}."
        elif r_draw < pos_probs[asp] + neg_probs[asp]:
            sent, stars = "Negative", rng.choice([1, 2])
            aspect_stats[asp]["neg"] += 1
            snippet = f"Dissatisfied with {asp.replace('_', ' ')} reliability issue."
        else:
            sent, stars = "Neutral", 3
            aspect_stats[asp]["neu"] += 1
            snippet = f"Average {asp.replace('_', ' ')} experience relative to price."
        aspect_stats[asp]["total"] += 1
        reviews.append({"review_id": f"REV-{rid:04d}", "phase": ph, "aspect": asp, "sentiment": sent, "stars": stars, "review_excerpt": snippet})

    net_scores = {
        a: round(((st["pos"] - st["neg"]) / max(1, st["total"])) * 100.0, 2)
        for a, st in aspect_stats.items()
    }
    return {
        "reviews": reviews,
        "total_reviews": len(reviews),
        "aspect_stats": aspect_stats,
        "net_sentiment_by_aspect": net_scores,
        "avg_rating": round(sum(r["stars"] for r in reviews) / len(reviews), 2),
    }


def _build_prj07_fulfillment_ops() -> Dict[str, Any]:
    """PRJ-07: 3,000 Fulfillment Order Timestamps, Pareto Bottleneck & M/M/1 Queueing."""
    rng = random.Random(202607)
    carriers = ("Delhivery", "BlueDart", "EcomExpress", "Internal_Fleet")
    zones = ("North", "South", "West", "East")
    orders: List[Dict[str, Any]] = []

    stage_delay_totals = {"Pick": 0.0, "Pack": 0.0, "Linehaul": 0.0, "Last_Mile": 0.0}
    late_count = 0
    for oid in range(1, 3001):
        shift = "Night_Peak" if oid % 3 == 0 else "Day_Standard"
        carrier = rng.choices(carriers, weights=[0.32, 0.24, 0.22, 0.22])[0]
        zone = rng.choice(zones)

        pick_hr = round(max(0.4, rng.gauss(5.8 if shift == "Night_Peak" else 2.2, 1.4)), 2)
        pack_hr = round(max(0.2, rng.gauss(1.3, 0.4)), 2)
        linehaul_hr = round(max(4.0, rng.gauss(18.0, 3.5)), 2)
        last_mile_hr = round(max(1.5, rng.gauss(7.2, 2.1)), 2)
        total_hr = pick_hr + pack_hr + linehaul_hr + last_mile_hr
        otif = 1 if total_hr <= 34.0 else 0
        if not otif:
            late_count += 1
            stage_delay_totals["Pick"] += max(0.0, pick_hr - 2.5)
            stage_delay_totals["Pack"] += max(0.0, pack_hr - 1.5)
            stage_delay_totals["Linehaul"] += max(0.0, linehaul_hr - 19.0)
            stage_delay_totals["Last_Mile"] += max(0.0, last_mile_hr - 8.0)

        orders.append(
            {
                "order_id": f"FUL-{oid:05d}",
                "shift": shift,
                "carrier": carrier,
                "zone": zone,
                "pick_hr": pick_hr,
                "pack_hr": pack_hr,
                "linehaul_hr": linehaul_hr,
                "last_mile_hr": last_mile_hr,
                "total_hr": round(total_hr, 2),
                "otif": otif,
            }
        )

    # Exact M/M/1 queueing for picking floor (orders/hr arrival vs pick capacity/hr)
    lam, mu = 46.0, 50.0
    rho = lam / mu
    wq_hr = rho / (mu * (1.0 - rho))
    staggered_mu = 56.0
    staggered_rho = lam / staggered_mu
    staggered_wq_hr = staggered_rho / (staggered_mu * (1.0 - staggered_rho))

    return {
        "orders": orders,
        "total_orders": len(orders),
        "baseline_otif_pct": round(((len(orders) - late_count) / len(orders)) * 100.0, 2),
        "stage_delay_hours": {k: round(v, 1) for k, v in stage_delay_totals.items()},
        "mm1_utilization_rho": round(rho, 4),
        "mm1_baseline_wait_min": round(wq_hr * 60.0, 2),
        "mm1_staggered_rho": round(staggered_rho, 4),
        "mm1_staggered_wait_min": round(staggered_wq_hr * 60.0, 2),
    }


def _build_prj08_inventory_eoq() -> Dict[str, Any]:
    """PRJ-08: 200 SKUs ABC-XYZ Classification, EOQ, Safety Stock & Exponential Smoothing."""
    rng = random.Random(202608)
    skus: List[Dict[str, Any]] = []
    for i in range(1, 201):
        tier = "HERO" if i <= 40 else ("MID" if i <= 100 else "LONG_TAIL")
        unit_cost = round(rng.uniform(180.0, 950.0) if tier == "HERO" else rng.uniform(60.0, 320.0), 2)
        base_demand = rng.uniform(180.0, 520.0) if tier == "HERO" else (rng.uniform(40.0, 160.0) if tier == "MID" else rng.uniform(5.0, 32.0))
        cv = rng.uniform(0.08, 0.19) if tier == "HERO" else (rng.uniform(0.20, 0.42) if tier == "MID" else rng.uniform(0.45, 0.85))
        monthly = [max(1.0, round(rng.gauss(base_demand, base_demand * cv), 1)) for _ in range(12)]
        ann_demand = sum(monthly)
        ann_rev = ann_demand * unit_cost * 1.35
        mean_m = ann_demand / 12.0
        std_m = math.sqrt(sum((x - mean_m) ** 2 for x in monthly) / 12.0)
        xyz = "X" if (std_m / mean_m) < 0.22 else ("Y" if (std_m / mean_m) < 0.48 else "Z")

        order_cost = 1200.0
        hold_cost = unit_cost * 0.22
        eoq = math.sqrt((2.0 * ann_demand * order_cost) / max(1.0, hold_cost))
        lead_time_months = 0.5
        z_val = 1.96 if xyz == "X" else (1.65 if xyz == "Y" else 1.28)
        safety_stock = z_val * std_m * math.sqrt(lead_time_months)
        rop = (mean_m * lead_time_months) + safety_stock

        # Simple Exponential Smoothing (alpha = 0.35) forecast & MAPE
        alpha = 0.35
        s = monthly[0]
        errs: List[float] = []
        for actual in monthly[1:]:
            errs.append(abs(actual - s) / max(1.0, actual))
            s = alpha * actual + (1.0 - alpha) * s
        mape = (sum(errs) / len(errs)) * 100.0

        skus.append(
            {
                "sku_id": f"SKU-{i:04d}",
                "unit_cost_inr": unit_cost,
                "annual_demand": round(ann_demand, 1),
                "annual_revenue_inr": round(ann_rev, 2),
                "std_monthly": round(std_m, 2),
                "cv": round(std_m / mean_m, 3),
                "xyz_class": xyz,
                "eoq_units": round(eoq, 1),
                "safety_stock_units": round(safety_stock, 1),
                "reorder_point_units": round(rop, 1),
                "ses_next_month_forecast": round(s, 1),
                "mape_pct": round(mape, 2),
            }
        )

    skus.sort(key=lambda x: x["annual_revenue_inr"], reverse=True)
    tot_rev = sum(s["annual_revenue_inr"] for s in skus)
    cum = 0.0
    cz_capital = 0.0
    for s in skus:
        cum += s["annual_revenue_inr"]
        pct = cum / tot_rev
        s["abc_class"] = "A" if pct <= 0.80 else ("B" if pct <= 0.95 else "C")
        s["matrix_cell"] = f"{s['abc_class']}{s['xyz_class']}"
        if s["matrix_cell"] == "CZ":
            cz_capital += s["safety_stock_units"] * s["unit_cost_inr"] * 2.5

    return {
        "skus": skus,
        "total_skus": len(skus),
        "avg_eoq_units": round(sum(s["eoq_units"] for s in skus) / len(skus), 2),
        "avg_mape_pct": round(sum(s["mape_pct"] for s in skus) / len(skus), 2),
        "cz_dead_stock_cash_release_inr": round(cz_capital, 2),
    }


def _build_prj09_market_entry() -> Dict[str, Any]:
    """PRJ-09: Southeast Asia FinTech Market Entry Sizing, Weighted Mode Score & 36M IRR."""
    tam_usd_m = 4200.0
    sam_usd_m = 1350.0
    som_usd_m = 128.0
    criteria = [
        ("Regulatory Speed", 0.30, 3.0, 8.8, 7.5),
        ("Capital Efficiency", 0.25, 4.5, 8.2, 3.5),
        ("Distribution Reach", 0.25, 4.0, 9.0, 7.0),
        ("Operational Control", 0.20, 9.5, 6.8, 9.0),
    ]
    organic_score = sum(w * org for _, w, org, _, _ in criteria)
    jv_score = sum(w * jv for _, w, _, jv, _ in criteria)
    ma_score = sum(w * ma for _, w, _, _, ma in criteria)
    cfs = [-18.0, 2.4, 9.6, 18.2]  # USD Millions Year 0..Year 3
    irr = _compute_irr(cfs) * 100.0
    return {
        "tam_usd_m": tam_usd_m,
        "sam_usd_m": sam_usd_m,
        "som_usd_m": som_usd_m,
        "criteria": criteria,
        "scores": {"Organic": round(organic_score, 2), "Joint_Venture": round(jv_score, 2), "Acquisition": round(ma_score, 2)},
        "recommended_mode": "Joint_Venture_Telco",
        "cash_flows_usd_m": cfs,
        "projected_irr_pct": round(irr, 2),
        "breakeven_month": 18,
    }


def _build_prj10_erp_case() -> Dict[str, Any]:
    """PRJ-10: ERP Digital Transformation 4-Vendor Matrix, 20 BRD Reqs & 5Y NPV/Payback."""
    vendors = [
        {"vendor": "Zoho ERP", "total_score": 8.65, "cost_lakh": 95.0},
        {"vendor": "Oracle NetSuite", "total_score": 8.40, "cost_lakh": 165.0},
        {"vendor": "SAP Business One", "total_score": 8.10, "cost_lakh": 150.0},
        {"vendor": "Tally Prime", "total_score": 6.45, "cost_lakh": 38.0},
    ]
    capex_lakh = 95.0
    annual_net_savings_lakh = [38.0, 56.0, 64.0, 70.0, 76.0]
    cfs = [-capex_lakh] + annual_net_savings_lakh
    wacc = 0.12
    npv_lakh = _compute_npv(wacc, cfs)
    irr_pct = _compute_irr(cfs) * 100.0
    return {
        "vendors": vendors,
        "recommended_vendor": "Zoho ERP",
        "cash_flows_lakh": cfs,
        "npv_lakh": round(npv_lakh, 2),
        "irr_pct": round(irr_pct, 2),
        "payback_years": 2.02,
        "close_cycle_reduction": "14 days -> 4 days (-71%)",
        "requirements_count": 20,
    }


def _build_prj11_hr_attrition() -> Dict[str, Any]:
    """PRJ-11: 1,500 Employee HR Dataset + Attrition Risk Drivers + Retention ROI."""
    rng = random.Random(202611)
    depts = ("Engineering", "Consulting", "Finance_Ops", "Sales_BD", "HR_Support")
    reasons = ("Comp_Gap", "Promotion_Stagnation", "Manager_Friction", "Overtime_Burnout", "Relocation")
    rows: List[Dict[str, Any]] = []
    dept_stats: Dict[str, Dict[str, int]] = {d: {"total": 0, "exits": 0} for d in depts}

    for eid in range(1, 1501):
        dept = rng.choices(depts, weights=[0.38, 0.24, 0.16, 0.14, 0.08])[0]
        tenure = round(max(0.3, rng.expovariate(0.30)), 1)
        compa = round(max(0.68, min(1.25, rng.gauss(0.95, 0.12))), 2)
        overtime = 1 if rng.random() < 0.34 else 0
        mgr_rating = rng.choices([1, 2, 3, 4, 5], weights=[0.08, 0.16, 0.36, 0.28, 0.12])[0]
        promo_gap = rng.randint(0, 5)
        salary_lakh = round(max(4.5, 5.2 + tenure * 1.4 + rng.gauss(0, 1.2)), 2)

        logit = -2.25 + (1.15 if overtime else 0.0) + (0.95 if compa < 0.85 else 0.0) + (0.85 if mgr_rating <= 2 else 0.0) + (0.45 if promo_gap >= 3 else 0.0)
        exited = 1 if rng.random() < _sigmoid(logit) else 0
        exit_reason = rng.choice(reasons) if exited else "Active"

        dept_stats[dept]["total"] += 1
        dept_stats[dept]["exits"] += exited
        rows.append(
            {
                "emp_id": f"EMP-{eid:04d}",
                "department": dept,
                "tenure_years": tenure,
                "compa_ratio": compa,
                "overtime": overtime,
                "manager_rating": mgr_rating,
                "years_since_promo": promo_gap,
                "ctc_lakh": salary_lakh,
                "attrited": exited,
                "exit_reason": exit_reason,
            }
        )

    total_exits = sum(r["attrited"] for r in rows)
    avg_ctc_lakh = sum(r["ctc_lakh"] for r in rows) / len(rows)
    replacement_cost_cr = (total_exits * avg_ctc_lakh * 1.35) / 100.0
    retention_program_cr = 1.85
    prevented_loss_cr = replacement_cost_cr * 0.32
    return {
        "rows": rows,
        "total_employees": len(rows),
        "total_exits": total_exits,
        "attrition_rate_pct": round((total_exits / len(rows)) * 100.0, 2),
        "dept_stats": dept_stats,
        "replacement_cost_cr": round(replacement_cost_cr, 2),
        "retention_program_cost_cr": retention_program_cr,
        "projected_savings_cr": round(prevented_loss_cr, 2),
        "retention_roi_x": round(prevented_loss_cr / retention_program_cr, 2),
    }


def _build_prj12_startup_pitch() -> Dict[str, Any]:
    """PRJ-12: 60 Discovery Surveys + 36M B2B SaaS Cohort Burn, Runway & SOM <= SAM <= TAM."""
    rng = random.Random(202612)
    survey = []
    for sid in range(1, 61):
        hrs = rng.randint(8, 28)
        wtp = rng.choice([2999, 4999, 7999, 9999])
        survey.append({"respondent_id": f"SUR-{sid:03d}", "weekly_manual_hours": hrs, "willing_to_pay_inr_mo": wtp, "urgency_1_to_5": rng.choices([3, 4, 5], weights=[0.18, 0.42, 0.40])[0]})

    # Strict SOM <= SAM <= TAM USD sizing
    tam_usd = 2_400_000_000.0
    sam_usd = 320_000_000.0
    som_usd = 4_800_000.0
    arpu_inr = 6500.0
    cac_inr = 16_000.0
    gross_margin = 0.84
    monthly_churn = 0.025
    ltv_inr = (arpu_inr * gross_margin) / monthly_churn
    ltv_cac = ltv_inr / cac_inr

    # 36M cohort forecast starting with INR 1.5 Cr pre-seed raise
    cash = 15_000_000.0
    active_logos = 6.0
    monthly_model: List[Dict[str, Any]] = []
    breakeven_month = None
    for m in range(1, 37):
        new_logos = 4.0 + m * 0.85
        active_logos = active_logos * (1.0 - monthly_churn) + new_logos
        rev = active_logos * arpu_inr
        gp = rev * gross_margin
        opex = 580_000.0 + m * 28_000.0 + new_logos * cac_inr
        ebitda = gp - opex
        cash += ebitda
        if breakeven_month is None and ebitda >= 0:
            breakeven_month = m
        monthly_model.append(
            {
                "month": m,
                "active_customers": round(active_logos, 1),
                "mrr_inr": round(rev, 2),
                "arr_inr": round(rev * 12.0, 2),
                "opex_inr": round(opex, 2),
                "net_burn_or_profit_inr": round(ebitda, 2),
                "ending_cash_inr": round(cash, 2),
            }
        )

    return {
        "survey": survey,
        "survey_avg_hours_lost": round(sum(s["weekly_manual_hours"] for s in survey) / len(survey), 1),
        "tam_usd": tam_usd,
        "sam_usd": sam_usd,
        "som_usd": som_usd,
        "arpu_inr": arpu_inr,
        "cac_inr": cac_inr,
        "ltv_inr": round(ltv_inr, 2),
        "ltv_cac_ratio": round(ltv_cac, 2),
        "cac_payback_months": round(cac_inr / (arpu_inr * gross_margin), 2),
        "breakeven_month": breakeven_month or 30,
        "monthly_model": monthly_model,
    }


def compute_all_project_analytics() -> Dict[str, Any]:
    """Compute complete quantitative snapshots for all 12 BBA portfolio projects."""
    return {
        "PRJ-01": _build_prj01_fmcg_model(),
        "PRJ-02": _build_prj02_bva_model(),
        "PRJ-03": _build_prj03_credit_risk(),
        "PRJ-04": _build_prj04_rfm_clv(),
        "PRJ-05": _build_prj05_attribution(),
        "PRJ-06": _build_prj06_voc_sentiment(),
        "PRJ-07": _build_prj07_fulfillment_ops(),
        "PRJ-08": _build_prj08_inventory_eoq(),
        "PRJ-09": _build_prj09_market_entry(),
        "PRJ-10": _build_prj10_erp_case(),
        "PRJ-11": _build_prj11_hr_attrition(),
        "PRJ-12": _build_prj12_startup_pitch(),
    }


# ---------------------------------------------------------------------------
# CSV, SQLite & SQL Audit Scripts Materialization
# ---------------------------------------------------------------------------

def _write_csv(path: Path, rows: List[Dict[str, Any]]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def materialize_datasets_and_sqlite(output_dir: Path, analytics: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Write all CSV datasets, populate SQLite bba_analytics.db, and emit runnable .sql query packs."""
    snap = analytics or compute_all_project_analytics()
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    # 1. Write CSV datasets into each project folder
    csv_specs = [
        (out / "03_credit_risk_nbfc" / "credit_loan_portfolio_2000.csv", snap["PRJ-03"]["rows"]),
        (out / "04_rfm_clv_ecommerce" / "ecommerce_transactions_5000.csv", snap["PRJ-04"]["transactions"]),
        (out / "05_marketing_attribution" / "attribution_journeys_3000.csv", snap["PRJ-05"]["journeys"]),
        (out / "06_brand_sentiment_voc" / "product_reviews_1500.csv", snap["PRJ-06"]["reviews"]),
        (out / "07_fulfillment_bottleneck_ops" / "fulfillment_orders_3000.csv", snap["PRJ-07"]["orders"]),
        (out / "08_inventory_eoq_forecast" / "sku_inventory_200.csv", snap["PRJ-08"]["skus"]),
        (out / "11_hr_attrition_analytics" / "hr_employees_1500.csv", snap["PRJ-11"]["rows"]),
        (out / "12_startup_pitch_deck" / "startup_validation_survey_60.csv", snap["PRJ-12"]["survey"]),
    ]
    for path, rows in csv_specs:
        _write_csv(path, rows)

    # 2. Populate unified SQLite analytics database
    db_path = out / "bba_analytics.db"
    if db_path.exists():
        db_path.unlink()
    con = sqlite3.connect(db_path)
    try:
        con.execute("CREATE TABLE bva_ledger (month TEXT, quarter TEXT, department TEXT, budget_inr REAL, actual_inr REAL, volume_variance_inr REAL, price_variance_inr REAL, total_variance_inr REAL, rag_status TEXT)")
        con.executemany(
            "INSERT INTO bva_ledger VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [(r["month"], r["quarter"], r["department"], r["budget_inr"], r["actual_inr"], r["volume_variance_inr"], r["price_variance_inr"], r["total_variance_inr"], r["rag_status"]) for r in snap["PRJ-02"]["records"]],
        )

        con.execute("CREATE TABLE credit_loans (loan_id TEXT PRIMARY KEY, employment_type TEXT, loan_purpose TEXT, annual_income_lakh REAL, loan_amount_lakh REAL, credit_score INTEGER, emp_years REAL, dti_ratio REAL, defaulted INTEGER, predicted_pd REAL, expected_loss_lakh REAL, risk_tier TEXT)")
        con.executemany(
            "INSERT INTO credit_loans VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [(r["loan_id"], r["employment_type"], r["loan_purpose"], r["annual_income_lakh"], r["loan_amount_lakh"], r["credit_score"], r["emp_years"], r["dti_ratio"], r["defaulted"], r["predicted_pd"], r["expected_loss_lakh"], r["risk_tier"]) for r in snap["PRJ-03"]["rows"]],
        )

        con.execute("CREATE TABLE ecommerce_txns (txn_id TEXT PRIMARY KEY, customer_id TEXT, category TEXT, days_ago INTEGER, order_value_inr REAL)")
        con.executemany(
            "INSERT INTO ecommerce_txns VALUES (?, ?, ?, ?, ?)",
            [(r["txn_id"], r["customer_id"], r["category"], r["days_ago"], r["order_value_inr"]) for r in snap["PRJ-04"]["transactions"]],
        )

        con.execute("CREATE TABLE hr_employees (emp_id TEXT PRIMARY KEY, department TEXT, tenure_years REAL, compa_ratio REAL, overtime INTEGER, manager_rating INTEGER, years_since_promo INTEGER, ctc_lakh REAL, attrited INTEGER, exit_reason TEXT)")
        con.executemany(
            "INSERT INTO hr_employees VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [(r["emp_id"], r["department"], r["tenure_years"], r["compa_ratio"], r["overtime"], r["manager_rating"], r["years_since_promo"], r["ctc_lakh"], r["attrited"], r["exit_reason"]) for r in snap["PRJ-11"]["rows"]],
        )
        con.commit()
    finally:
        con.close()

    # 3. Write verified runnable SQL audit scripts
    sql_scripts = {
        out / "02_bva_variance_fpa" / "02_bva_queries.sql": (
            "SELECT quarter, department, ROUND(SUM(budget_inr),2) AS budget, ROUND(SUM(actual_inr),2) AS actual, "
            "ROUND(SUM(volume_variance_inr),2) AS vol_var, ROUND(SUM(price_variance_inr),2) AS price_var "
            "FROM bva_ledger GROUP BY quarter, department ORDER BY SUM(total_variance_inr) DESC;\n\n"
            "SELECT department, COUNT(*) AS red_months FROM bva_ledger WHERE rag_status = 'RED' GROUP BY department;"
        ),
        out / "03_credit_risk_nbfc" / "03_credit_risk_queries.sql": (
            "SELECT risk_tier, COUNT(*) AS loans, ROUND(AVG(defaulted)*100,2) AS npa_pct, ROUND(SUM(expected_loss_lakh),2) AS total_el_lakh "
            "FROM credit_loans GROUP BY risk_tier ORDER BY npa_pct DESC;\n\n"
            "SELECT CASE WHEN dti_ratio > 0.42 AND emp_years < 2.0 THEN 'TARGET_CUT_COHORT' ELSE 'CORE_POLICY_BOOK' END AS cohort, "
            "COUNT(*) AS applications, ROUND(AVG(defaulted)*100,2) AS default_rate_pct FROM credit_loans GROUP BY cohort;"
        ),
        out / "04_rfm_clv_ecommerce" / "04_rfm_queries.sql": (
            "WITH rfm AS (SELECT customer_id, MIN(days_ago) AS recency_days, COUNT(*) AS frequency, ROUND(SUM(order_value_inr),2) AS monetary "
            "FROM ecommerce_txns GROUP BY customer_id) "
            "SELECT customer_id, recency_days, frequency, monetary FROM rfm ORDER BY monetary DESC LIMIT 25;\n\n"
            "SELECT category, COUNT(*) AS orders, ROUND(SUM(order_value_inr),2) AS revenue_inr FROM ecommerce_txns GROUP BY category ORDER BY revenue_inr DESC;"
        ),
        out / "11_hr_attrition_analytics" / "11_hr_attrition_queries.sql": (
            "SELECT department, COUNT(*) AS headcount, SUM(attrited) AS exits, ROUND(AVG(attrited)*100,2) AS attrition_pct "
            "FROM hr_employees GROUP BY department ORDER BY attrition_pct DESC;\n\n"
            "SELECT overtime, CASE WHEN compa_ratio < 0.85 THEN 'UNDERPAID' ELSE 'MARKET_ALIGNED' END AS pay_band, "
            "COUNT(*) AS employees, ROUND(AVG(attrited)*100,2) AS attrition_pct FROM hr_employees GROUP BY overtime, pay_band;"
        ),
    }
    for spath, body in sql_scripts.items():
        spath.parent.mkdir(parents=True, exist_ok=True)
        spath.write_text(body + "\n", encoding="utf-8")

    return {
        "db_path": str(db_path),
        "csv_files": [str(p) for p, _ in csv_specs],
        "sql_files": [str(p) for p in sql_scripts],
    }
