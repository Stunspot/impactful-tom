#!/usr/bin/env python3
"""Deterministic KPI and Physics-of-Progress decision calculator for Impactful Tom.

Zero external dependencies (Python 3.10+ stdlib only). Computes assumption-explicit
founder math for runway, MRR/churn bridges, unit economics, experiment power gating,
and user-consented portable Founder Case scaffolding/validation.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import statistics
import sys
from pathlib import Path
from typing import Any


def _round(value: float | None, digits: int = 2) -> float | None:
    if value is None or not math.isfinite(value):
        return None
    return round(value, digits)


def _positive_or_zero(value: float, name: str) -> float:
    if not math.isfinite(value) or value < 0:
        raise ValueError(f"{name} must be a finite number >= 0 (got {value})")
    return float(value)


def _positive(value: float, name: str) -> float:
    if not math.isfinite(value) or value <= 0:
        raise ValueError(f"{name} must be a finite number > 0 (got {value})")
    return float(value)


def _add_months(anchor: dt.date, months: float) -> str | None:
    if not math.isfinite(months) or months < 0 or months > 1200.0:
        return None
    days = int(round(months * 30.4375))
    try:
        return (anchor + dt.timedelta(days=days)).isoformat()
    except OverflowError:
        return None


def calc_runway(
    *,
    cash: float,
    monthly_revenue: float,
    monthly_expenses: float,
    revenue_growth_pct: float = 0.0,
    expense_cut_pct: float = 0.0,
    net_new_arr: float | None = None,
    as_of: str | None = None,
) -> dict[str, Any]:
    cash = _positive_or_zero(cash, "cash")
    monthly_revenue = _positive_or_zero(monthly_revenue, "monthly_revenue")
    monthly_expenses = _positive_or_zero(monthly_expenses, "monthly_expenses")
    if not math.isfinite(revenue_growth_pct) or revenue_growth_pct <= -100.0:
        raise ValueError("revenue_growth_pct must be > -100")
    if not math.isfinite(expense_cut_pct) or not (0.0 <= expense_cut_pct < 100.0):
        raise ValueError("expense_cut_pct must be in [0, 100)")

    anchor = dt.date.fromisoformat(as_of) if as_of else dt.date.today()
    adj_expenses = monthly_expenses * (1.0 - expense_cut_pct / 100.0)
    static_net_burn = adj_expenses - monthly_revenue

    if static_net_burn <= 0:
        static_runway_months: float | None = None
        static_status = "cash_flow_positive_or_breakeven"
        static_zero_cash_date: str | None = None
    elif cash == 0:
        static_runway_months = 0.0
        static_status = "out_of_cash"
        static_zero_cash_date = anchor.isoformat()
    else:
        static_runway_months = cash / static_net_burn
        static_status = "burning"
        static_zero_cash_date = _add_months(anchor, static_runway_months)

    # Month-by-month simulation with revenue compounding (capped at 120 months)
    sim_cash = cash
    sim_rev = monthly_revenue
    sim_months: float | None = None
    default_alive = False
    growth_factor = 1.0 + revenue_growth_pct / 100.0

    if adj_expenses <= monthly_revenue and revenue_growth_pct >= 0:
        default_alive = True
    else:
        for month in range(1, 121):
            burn = adj_expenses - sim_rev
            if burn <= 0 and revenue_growth_pct >= 0:
                default_alive = True
                break
            if burn > 0 and sim_cash <= burn:
                fraction = sim_cash / burn if burn > 0 else 0.0
                sim_months = (month - 1) + fraction
                break
            sim_cash -= burn
            sim_rev *= growth_factor
            if not math.isfinite(sim_rev) or not math.isfinite(sim_cash):
                if revenue_growth_pct >= 0:
                    default_alive = True
                break
        else:
            if sim_cash > 0:
                sim_months = None  # >120 months

    burn_multiple: float | None = None
    burn_multiple_note: str | None = None
    if net_new_arr is not None:
        if not math.isfinite(net_new_arr):
            raise ValueError("net_new_arr must be finite")
        annualized_net_burn = max(static_net_burn, 0.0) * 12.0
        if net_new_arr <= 0:
            burn_multiple_note = "net_new_arr <= 0; burn multiple is undefined (inefficient or shrinking)"
        else:
            burn_multiple = annualized_net_burn / net_new_arr

    # Sensitivity table
    def _static_months(rev: float, exp: float) -> float | None:
        burn = exp - rev
        if burn <= 0:
            return None
        return _round(cash / burn, 2)

    warnings: list[str] = []
    if static_runway_months is not None and static_runway_months < 6.0:
        warnings.append("Static runway is under 6 months: cash preservation governs over speculative bets.")
    if static_runway_months is not None and static_zero_cash_date is None:
        warnings.append("Static runway exceeds 1,200 months (100 years); zero-cash calendar date omitted.")
    if revenue_growth_pct > 15.0:
        warnings.append("Assumed monthly revenue growth exceeds 15% MoM; treat growth-adjusted runway as provisional.")

    return {
        "tool": "impactful-tom-kpi-engine/v2",
        "calculation": "runway",
        "as_of": anchor.isoformat(),
        "inputs": {
            "cash": cash,
            "monthly_revenue": monthly_revenue,
            "monthly_expenses": monthly_expenses,
            "revenue_growth_pct": revenue_growth_pct,
            "expense_cut_pct": expense_cut_pct,
            "net_new_arr": net_new_arr,
        },
        "results": {
            "adjusted_monthly_expenses": _round(adj_expenses),
            "static_net_monthly_burn": _round(static_net_burn),
            "static_status": static_status,
            "static_runway_months": _round(static_runway_months),
            "static_zero_cash_date": static_zero_cash_date,
            "growth_adjusted_runway_months": _round(sim_months),
            "growth_adjusted_zero_cash_date": _add_months(anchor, sim_months) if sim_months is not None else None,
            "default_alive": default_alive,
            "burn_multiple": _round(burn_multiple),
            "burn_multiple_note": burn_multiple_note,
            "sensitivity_static_runway_months": {
                "expenses_minus_15_pct": _static_months(monthly_revenue, adj_expenses * 0.85),
                "revenue_plus_15_pct": _static_months(monthly_revenue * 1.15, adj_expenses),
                "revenue_minus_15_pct": _static_months(monthly_revenue * 0.85, adj_expenses),
            },
        },
        "warnings": warnings,
    }


def calc_mrr_bridge(
    *,
    start_mrr: float,
    new_mrr: float,
    expansion_mrr: float = 0.0,
    contraction_mrr: float = 0.0,
    churned_mrr: float = 0.0,
    start_logos: int | None = None,
    new_logos: int | None = None,
    churned_logos: int | None = None,
) -> dict[str, Any]:
    start_mrr = _positive(start_mrr, "start_mrr")
    new_mrr = _positive_or_zero(new_mrr, "new_mrr")
    expansion_mrr = _positive_or_zero(expansion_mrr, "expansion_mrr")
    contraction_mrr = _positive_or_zero(contraction_mrr, "contraction_mrr")
    churned_mrr = _positive_or_zero(churned_mrr, "churned_mrr")

    gross_churn_dollars = contraction_mrr + churned_mrr
    if gross_churn_dollars > start_mrr + expansion_mrr + new_mrr:
        raise ValueError("contraction_mrr + churned_mrr cannot exceed total available MRR")

    net_new_mrr = new_mrr + expansion_mrr - contraction_mrr - churned_mrr
    ending_mrr = start_mrr + net_new_mrr
    mom_growth_pct = (net_new_mrr / start_mrr) * 100.0
    gross_rev_churn_pct = (gross_churn_dollars / start_mrr) * 100.0
    grr_pct = max(0.0, ((start_mrr - gross_churn_dollars) / start_mrr) * 100.0)
    nrr_pct = ((start_mrr + expansion_mrr - gross_churn_dollars) / start_mrr) * 100.0
    quick_ratio: float | None = None
    if gross_churn_dollars > 0:
        quick_ratio = (new_mrr + expansion_mrr) / gross_churn_dollars

    logo_metrics: dict[str, Any] = {}
    warnings: list[str] = []
    signals: list[str] = []

    if start_logos is not None:
        if start_logos <= 0:
            raise ValueError("start_logos must be > 0")
        n_logos = int(new_logos or 0)
        c_logos = int(churned_logos or 0)
        if n_logos < 0 or c_logos < 0:
            raise ValueError("new_logos and churned_logos must be >= 0")
        if c_logos > start_logos:
            raise ValueError("churned_logos cannot exceed start_logos")
        end_logos = start_logos + n_logos - c_logos
        logo_churn_pct = (c_logos / start_logos) * 100.0
        start_arpa = start_mrr / start_logos
        end_arpa = ending_mrr / end_logos if end_logos > 0 else None
        churned_arpa = churned_mrr / c_logos if c_logos > 0 else None
        logo_metrics = {
            "start_logos": start_logos,
            "new_logos": n_logos,
            "churned_logos": c_logos,
            "ending_logos": end_logos,
            "logo_churn_pct": _round(logo_churn_pct),
            "starting_arpa": _round(start_arpa),
            "ending_arpa": _round(end_arpa),
            "churned_logo_arpa": _round(churned_arpa),
        }
        if gross_rev_churn_pct > logo_churn_pct * 1.5 and gross_rev_churn_pct >= 2.0:
            signals.append(
                "Whale churn divergence: gross revenue churn materially exceeds logo churn — larger accounts are leaving or contracting."
            )
        elif logo_churn_pct > gross_rev_churn_pct * 1.5 and logo_churn_pct >= 2.0:
            signals.append(
                "Small-account churn skew: logo churn exceeds revenue churn — smaller accounts churn disproportionately."
            )
    else:
        if new_logos is not None or churned_logos is not None:
            warnings.append(
                "new_logos/churned_logos were supplied without --start-logos; pass --start-logos to compute logo churn and ARPA divergence."
            )
        else:
            warnings.append("Logo counts were not supplied; logo churn and ARPA divergence remain unobserved.")

    if gross_churn_dollars > start_mrr:
        warnings.append(
            "contraction_mrr + churned_mrr exceeds start_mrr; verify whether intra-month new-logo churn is included in churned_mrr."
        )

    if gross_churn_dollars >= new_mrr * 0.8 and new_mrr > 0:
        signals.append(
            "Leaky bucket: churn and contraction are consuming >=80% of new MRR — buying more leads before fixing retention amplifies waste."
        )
    elif net_new_mrr <= 0 and gross_rev_churn_pct < 2.0 and new_mrr == 0:
        signals.append("Acquisition stall: retention is intact, but new MRR is zero.")

    return {
        "tool": "impactful-tom-kpi-engine/v2",
        "calculation": "mrr-bridge",
        "inputs": {
            "start_mrr": start_mrr,
            "new_mrr": new_mrr,
            "expansion_mrr": expansion_mrr,
            "contraction_mrr": contraction_mrr,
            "churned_mrr": churned_mrr,
        },
        "results": {
            "ending_mrr": _round(ending_mrr),
            "net_new_mrr": _round(net_new_mrr),
            "mom_growth_pct": _round(mom_growth_pct),
            "gross_revenue_churn_pct": _round(gross_rev_churn_pct),
            "gross_revenue_retention_pct": _round(grr_pct),
            "net_revenue_retention_pct": _round(nrr_pct),
            "saas_quick_ratio": _round(quick_ratio),
            "logo_metrics": logo_metrics,
            "diagnostic_signals": signals,
        },
        "warnings": warnings,
    }


def calc_unit_economics(
    *,
    price: float,
    variable_cost: float,
    fixed_monthly_cost: float = 0.0,
    cac: float | None = None,
    monthly_churn_pct: float | None = None,
) -> dict[str, Any]:
    price = _positive(price, "price")
    variable_cost = _positive_or_zero(variable_cost, "variable_cost")
    fixed_monthly_cost = _positive_or_zero(fixed_monthly_cost, "fixed_monthly_cost")

    cm_dollars = price - variable_cost
    cm_pct = (cm_dollars / price) * 100.0
    warnings: list[str] = []

    if cm_dollars <= 0:
        breakeven_units: float | None = None
        breakeven_revenue: float | None = None
        warnings.append("Contribution margin is <= 0: scaling volume increases losses.")
    else:
        breakeven_units = math.ceil(fixed_monthly_cost / cm_dollars) if fixed_monthly_cost > 0 else 0
        breakeven_revenue = fixed_monthly_cost / (cm_dollars / price) if fixed_monthly_cost > 0 else 0.0

    cac_payback_months: float | None = None
    ltv_gross_margin: float | None = None
    ltv_to_cac: float | None = None

    if cac is not None:
        cac = _positive_or_zero(cac, "cac")
        if cm_dollars > 0:
            cac_payback_months = cac / cm_dollars
        else:
            warnings.append("CAC payback is undefined because contribution margin <= 0.")

    if monthly_churn_pct is not None:
        if not math.isfinite(monthly_churn_pct) or not (0.0 <= monthly_churn_pct <= 100.0):
            raise ValueError("monthly_churn_pct must be in [0, 100]")
        if monthly_churn_pct == 0:
            warnings.append("monthly_churn_pct is 0: LTV is unbounded; supply a realistic retention floor or horizon.")
        elif cm_dollars > 0:
            churn_rate = monthly_churn_pct / 100.0
            ltv_gross_margin = cm_dollars / churn_rate
            if cac is not None:
                if cac > 0:
                    ltv_to_cac = ltv_gross_margin / cac
                else:
                    warnings.append("cac is 0: LTV:CAC ratio is unbounded (pure organic or unallocated acquisition cost).")
    else:
        warnings.append("monthly_churn_pct not supplied: LTV and LTV:CAC remain unresolved.")

    return {
        "tool": "impactful-tom-kpi-engine/v2",
        "calculation": "unit-economics",
        "inputs": {
            "price": price,
            "variable_cost": variable_cost,
            "fixed_monthly_cost": fixed_monthly_cost,
            "cac": cac,
            "monthly_churn_pct": monthly_churn_pct,
        },
        "results": {
            "contribution_margin_dollars": _round(cm_dollars),
            "contribution_margin_pct": _round(cm_pct),
            "breakeven_units_monthly": breakeven_units,
            "breakeven_revenue_monthly": _round(breakeven_revenue),
            "cac_payback_months": _round(cac_payback_months),
            "gross_margin_ltv": _round(ltv_gross_margin),
            "ltv_to_cac": _round(ltv_to_cac),
        },
        "warnings": warnings,
    }


def calc_experiment_gate(
    *,
    baseline_rate: float,
    target_rate: float,
    daily_traffic: float,
    horizon_days: int,
    variants: int = 2,
    alpha: float = 0.05,
    power: float = 0.80,
) -> dict[str, Any]:
    if not (0.0 < baseline_rate < 1.0):
        raise ValueError("baseline_rate must be strictly between 0 and 1 (e.g., 0.05 for 5%)")
    if not (0.0 < target_rate < 1.0) or math.isclose(baseline_rate, target_rate, abs_tol=1e-9):
        raise ValueError("target_rate must be strictly between 0 and 1 and differ from baseline_rate")
    daily_traffic = _positive(daily_traffic, "daily_traffic")
    if horizon_days <= 0:
        raise ValueError("horizon_days must be > 0")
    if variants < 2:
        raise ValueError("variants must be >= 2")
    if not (0.001 <= alpha <= 0.25):
        raise ValueError("alpha must be in [0.001, 0.25]")
    if not (0.5 <= power <= 0.99):
        raise ValueError("power must be in [0.5, 0.99]")

    normal = statistics.NormalDist()
    # Bonferroni adjustment when comparing >2 variants against control
    effective_alpha = alpha / max(1, variants - 1)
    z_alpha = normal.inv_cdf(1.0 - effective_alpha / 2.0)
    z_beta = normal.inv_cdf(power)

    p1 = baseline_rate
    p2 = target_rate
    p_bar = (p1 + p2) / 2.0
    delta = abs(p2 - p1)

    numerator = (
        z_alpha * math.sqrt(2.0 * p_bar * (1.0 - p_bar))
        + z_beta * math.sqrt(p1 * (1.0 - p1) + p2 * (1.0 - p2))
    ) ** 2
    n_per_arm = math.ceil(numerator / (delta ** 2))
    total_required = n_per_arm * variants
    days_required = total_required / daily_traffic
    available_samples = daily_traffic * horizon_days
    relative_lift_pct = ((p2 - p1) / p1) * 100.0

    if days_required <= horizon_days:
        verdict = "ADMIT_FAST_EXPERIMENT"
        guidance = (
            "Traffic and effect size support a clean Physics-of-Progress split test inside the planned horizon. "
            "Predeclare Continue/Pivot/Kill rules and a guardrail KPI before launch."
        )
    elif days_required <= horizon_days * 3.0:
        verdict = "UNDERPOWERED_EXTEND_OR_RAISE_MDE"
        guidance = (
            f"Underpowered for a {horizon_days}-day window (needs ~{math.ceil(days_required)} days). "
            "Either extend the horizon, test a bolder offer change with a larger lift, or track an upstream behavioral KPI."
        )
    else:
        verdict = "SWITCH_TO_QUALITATIVE_OR_CONCIERGE"
        guidance = (
            f"Needs ~{math.ceil(days_required)} days at current traffic — an A/B test here is statistical theater. "
            "Switch to direct buyer interviews, concierge sales, or portfolio/craft evaluation."
        )

    return {
        "tool": "impactful-tom-kpi-engine/v2",
        "calculation": "experiment-gate",
        "inputs": {
            "baseline_rate": baseline_rate,
            "target_rate": target_rate,
            "daily_traffic": daily_traffic,
            "horizon_days": horizon_days,
            "variants": variants,
            "alpha": alpha,
            "power": power,
        },
        "results": {
            "absolute_lift_pct_points": _round((p2 - p1) * 100.0, 3),
            "relative_lift_pct": _round(relative_lift_pct, 2),
            "required_samples_per_arm": n_per_arm,
            "required_total_samples": total_required,
            "available_samples_in_horizon": math.floor(available_samples),
            "estimated_days_required": _round(days_required, 1),
            "verdict": verdict,
            "guidance": guidance,
        },
        "warnings": [],
    }


REQUIRED_CASE_HEADINGS = (
    "## Control",
    "## Live decision and evidence",
    "### User statements (Reported)",
    "### Directly inspected evidence (Observed)",
    "### Working interpretation (Inferred)",
    "## KPI baseline scorecard",
    "## Mission vs. vehicle",
    "## Constraint and incentive map",
    "## Active Physics-of-Progress move",
    "## Decision and experiment log",
)


def case_init(
    *,
    output: Path,
    owner: str,
    stage: str,
    decision: str,
    as_of: str | None = None,
    force: bool = False,
) -> dict[str, Any]:
    if output.exists() and output.is_dir():
        raise ValueError(f"Output path is an existing directory, not a file: {output}")
    if output.exists() and not force:
        raise FileExistsError(f"Refusing to overwrite existing file without --force: {output}")
    today = dt.date.fromisoformat(as_of).isoformat() if as_of else dt.date.today().isoformat()
    output.parent.mkdir(parents=True, exist_ok=True)
    content = f"""# Founder Case

> Optional, user-owned business-decision ledger. Created at the founder's explicit request.

## Control

- **Owner:** {owner}
- **File location:** {output.as_posix()}
- **Stage:** {stage}
- **Created:** {today}
- **Last reviewed:** {today}
- **Retention & deletion:** user-controlled

## Live decision and evidence

### User statements (Reported)

- {decision}

### Directly inspected evidence (Observed)

- [Add observed metrics or verified tool outputs with source and date.]

### Working interpretation (Inferred)

- [Add revisable constraint diagnosis; never present inference as observed fact.]

## KPI baseline scorecard

| KPI | Current Value | Unit & Denominator | Cohort / Window | Role (Governing / Leading / Guardrail) | Posture (Reported / Observed) |
| --- | --- | --- | --- | --- | --- |
| [Primary KPI] | [Value] | [Unit / denom] | [Window] | Governing | Reported |

## Mission vs. vehicle

- **Mission worth preserving (even while failing):**
- **Intended beneficiary & proof of benefit:**
- **Current vehicle (buyer, offer, channel, price):**
- **What buyers do instead today:**
- **Behavioral proof of commitment (usage, return, payment):**

## Constraint and incentive map

- **Binding constraint:**
- **Secondary constraint:**
- **Actor & current behavior:**
- **Incentive or friction sustaining it:**
- **Signal currently produced:**
- **Smallest redesign:**
- **Guardrail KPI:**

## Active Physics-of-Progress move

- **Response class:**
- **Hypothesis:**
- **Move:**
- **Owner:** {owner}
- **Target KPI & threshold:**
- **Review horizon:**
- **Continue / Pivot / Kill rules:**

## Decision and experiment log

| Date | Decision / Hypothesis | Governing KPI Delta | Outcome (Continue / Pivot / Kill) | What Changed |
| --- | --- | --- | --- | --- |
| {today} | Initial case opened | Pending baseline | Open | Case initialized |

## Linked artifacts

- [User-owned links or paths only]
"""
    output.write_text(content, encoding="utf-8", newline="\n")
    return {
        "tool": "impactful-tom-kpi-engine/v2",
        "calculation": "case-init",
        "status": "written",
        "path": str(output),
        "bytes": output.stat().st_size,
    }


def case_validate(*, input_path: Path) -> dict[str, Any]:
    if not input_path.is_file():
        raise FileNotFoundError(f"Founder Case not found: {input_path}")
    text = input_path.read_text(encoding="utf-8")
    missing = [h for h in REQUIRED_CASE_HEADINGS if h not in text]
    return {
        "tool": "impactful-tom-kpi-engine/v2",
        "calculation": "case-validate",
        "path": str(input_path),
        "valid": len(missing) == 0,
        "missing_headings": missing,
    }


def _format_human(payload: dict[str, Any]) -> str:
    calc = payload.get("calculation", "kpi")
    lines = [f"=== Impactful Tom KPI Engine :: {calc} ==="]
    if "as_of" in payload:
        lines.append(f"As of: {payload['as_of']}")
    results = payload.get("results")
    if isinstance(results, dict):
        for k, v in results.items():
            if isinstance(v, dict):
                lines.append(f"  {k}:")
                for sk, sv in v.items():
                    lines.append(f"    - {sk}: {sv}")
            elif isinstance(v, list):
                if v:
                    lines.append(f"  {k}:")
                    for item in v:
                        lines.append(f"    * {item}")
            else:
                lines.append(f"  {k}: {v}")
    else:
        for k, v in payload.items():
            if k not in ("tool", "calculation"):
                lines.append(f"  {k}: {v}")
    warnings = payload.get("warnings") or []
    if warnings:
        lines.append("Warnings:")
        for w in warnings:
            lines.append(f"  ! {w}")
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Deterministic KPI and Physics-of-Progress decision calculator for Impactful Tom."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_run = sub.add_parser("runway", help="Compute static and growth-adjusted cash runway & sensitivity.")
    p_run.add_argument("--cash", type=float, required=True, help="Current cash on hand.")
    p_run.add_argument("--monthly-revenue", type=float, required=True, help="Current monthly revenue.")
    p_run.add_argument("--monthly-expenses", type=float, required=True, help="Current monthly total expenses.")
    p_run.add_argument("--revenue-growth-pct", type=float, default=0.0, help="Monthly revenue growth %%.")
    p_run.add_argument("--expense-cut-pct", type=float, default=0.0, help="Immediate expense reduction %%.")
    p_run.add_argument("--net-new-arr", type=float, default=None, help="Optional net new ARR for burn multiple.")
    p_run.add_argument("--as-of", type=str, default=None, help="Anchor date YYYY-MM-DD (defaults to today).")
    p_run.add_argument("--json", action="store_true", help="Emit JSON output.")

    p_mrr = sub.add_parser("mrr-bridge", help="Reconcile MRR bridge and logo vs. revenue churn divergence.")
    p_mrr.add_argument("--start-mrr", type=float, required=True)
    p_mrr.add_argument("--new-mrr", type=float, required=True)
    p_mrr.add_argument("--expansion-mrr", type=float, default=0.0)
    p_mrr.add_argument("--contraction-mrr", type=float, default=0.0)
    p_mrr.add_argument("--churned-mrr", type=float, default=0.0)
    p_mrr.add_argument("--start-logos", type=int, default=None)
    p_mrr.add_argument("--new-logos", type=int, default=None)
    p_mrr.add_argument("--churned-logos", type=int, default=None)
    p_mrr.add_argument("--json", action="store_true")

    p_ue = sub.add_parser("unit-economics", help="Compute contribution margin, break-even, payback, and LTV:CAC.")
    p_ue.add_argument("--price", type=float, required=True, help="Monthly or unit price.")
    p_ue.add_argument("--variable-cost", type=float, required=True, help="Direct variable cost per unit.")
    p_ue.add_argument("--fixed-monthly-cost", type=float, default=0.0)
    p_ue.add_argument("--cac", type=float, default=None)
    p_ue.add_argument("--monthly-churn-pct", type=float, default=None)
    p_ue.add_argument("--json", action="store_true")

    p_exp = sub.add_parser("experiment-gate", help="Check whether a split test has statistical power in the horizon.")
    p_exp.add_argument("--baseline-rate", type=float, required=True, help="Baseline conversion proportion (0-1).")
    p_exp.add_argument("--target-rate", type=float, required=True, help="Target conversion proportion (0-1).")
    p_exp.add_argument("--daily-traffic", type=float, required=True, help="Qualified daily units across variants.")
    p_exp.add_argument("--horizon-days", type=int, required=True, help="Planned test duration in days.")
    p_exp.add_argument("--variants", type=int, default=2, help="Number of variants including control (>=2).")
    p_exp.add_argument("--alpha", type=float, default=0.05)
    p_exp.add_argument("--power", type=float, default=0.80)
    p_exp.add_argument("--json", action="store_true")

    p_case = sub.add_parser("case", help="Initialize or validate a user-consented portable founder-case.md.")
    case_sub = p_case.add_subparsers(dest="case_command", required=True)

    p_ci = case_sub.add_parser("init", help="Create a portable Founder Case at an explicit user-chosen path.")
    p_ci.add_argument("--output", type=Path, required=True)
    p_ci.add_argument("--owner", type=str, required=True)
    p_ci.add_argument(
        "--stage",
        type=str,
        default="Validation",
        choices=["Pre-founder", "Validation", "Traction Plateau", "Scaling"],
    )
    p_ci.add_argument("--decision", type=str, required=True)
    p_ci.add_argument("--as-of", type=str, default=None)
    p_ci.add_argument("--force", action="store_true")
    p_ci.add_argument("--json", action="store_true")

    p_cv = case_sub.add_parser("validate", help="Validate structure and evidence sections of a Founder Case.")
    p_cv.add_argument("--input", type=Path, required=True)
    p_cv.add_argument("--json", action="store_true")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        if args.command == "runway":
            payload = calc_runway(
                cash=args.cash,
                monthly_revenue=args.monthly_revenue,
                monthly_expenses=args.monthly_expenses,
                revenue_growth_pct=args.revenue_growth_pct,
                expense_cut_pct=args.expense_cut_pct,
                net_new_arr=args.net_new_arr,
                as_of=args.as_of,
            )
        elif args.command == "mrr-bridge":
            payload = calc_mrr_bridge(
                start_mrr=args.start_mrr,
                new_mrr=args.new_mrr,
                expansion_mrr=args.expansion_mrr,
                contraction_mrr=args.contraction_mrr,
                churned_mrr=args.churned_mrr,
                start_logos=args.start_logos,
                new_logos=args.new_logos,
                churned_logos=args.churned_logos,
            )
        elif args.command == "unit-economics":
            payload = calc_unit_economics(
                price=args.price,
                variable_cost=args.variable_cost,
                fixed_monthly_cost=args.fixed_monthly_cost,
                cac=args.cac,
                monthly_churn_pct=args.monthly_churn_pct,
            )
        elif args.command == "experiment-gate":
            payload = calc_experiment_gate(
                baseline_rate=args.baseline_rate,
                target_rate=args.target_rate,
                daily_traffic=args.daily_traffic,
                horizon_days=args.horizon_days,
                variants=args.variants,
                alpha=args.alpha,
                power=args.power,
            )
        elif args.command == "case":
            if args.case_command == "init":
                payload = case_init(
                    output=args.output,
                    owner=args.owner,
                    stage=args.stage,
                    decision=args.decision,
                    as_of=args.as_of,
                    force=args.force,
                )
            else:
                payload = case_validate(input_path=args.input)
                if not payload["valid"]:
                    if args.json:
                        print(json.dumps(payload, indent=2))
                    else:
                        print(_format_human(payload))
                    return 1
        else:
            parser.error(f"Unknown command: {args.command}")
            return 2
    except (ValueError, FileExistsError, FileNotFoundError, OSError) as exc:
        err = {"error": str(exc)}
        if getattr(args, "json", False):
            print(json.dumps(err, indent=2), file=sys.stderr)
        else:
            print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if getattr(args, "json", False):
        print(json.dumps(payload, indent=2))
    else:
        print(_format_human(payload))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
