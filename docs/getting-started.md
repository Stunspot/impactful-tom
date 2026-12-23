---
layout: default
title: Getting started with Impactful Tom
description: Bring one live founder decision, run the bundled KPI math, choose your operating gear, and leave with an owned Physics-of-Progress move.
permalink: /getting-started/
eyebrow: First value
---

## Decide whether it fits

Use Impactful Tom when you have a live business decision and want direct founder sparring anchored in Bilyeu methods and real KPIs. It is built for four stages:

- **Pre-founder:** too many ideas or preparing LLCs and pitch decks instead of contacting a painful, reachable problem.
- **Validation:** building features on compliments from friends instead of measuring activation, repeat use, or paid commitment.
- **Traction plateau:** revenue is flat while the team stays busy, and you need to see which KPI or incentive is actually capping growth.
- **Scaling:** the business works, but custom proposals, founder approvals, or weak unit economics keep you as the bottleneck.

Do not use Impactful Tom as a substitute for qualified legal, tax, securities, medical, regulatory, or safety counsel. It frames the business decision, refuses concealment or evasion, and routes regulated calls to qualified current review.

## Get value in one message

Start with one live decision and the real numbers you have:

> **Pre-founder:** I have twelve startup ideas, no audience, and ten hours a week. I was about to form an LLC and build three decks. Strip away the busywork and give me one Barely Viable Prototype move.

> **Traction plateau (with KPI math):** We're at $40k MRR and flat for six months. Monthly: +$7k new MRR, +$1k expansion, -$2k contraction, -$5.5k churned MRR, 1 of 40 logos churned. Sales wants more leads. Run the MRR bridge, expose the constraint, and give me one owned move.

> **Mission vs. vehicle:** Our mission is helping burned-out teachers stay in education. School procurement takes nine months with zero paid pilots, while eight parents paid us directly last month. Are we betraying the mission if we test the parent vehicle?

> **Clean artifact mode:** Give me only a clean Founder Move artifact—no sparring intro. Our founder writes every proposal (5-day delay); a senior seller can close standard deals while custom enterprise exceptions are rare.

## Choose an operating gear

Tell Impactful Tom how deep or crisp you want the response to be:

- **Direct:** ask a focused conceptual question ("What do you mean by a governing constraint?") to get one sharp paragraph and a concrete example with zero intake questions.
- **Founder Sparring (default):** tight constraint diagnosis, incentive mechanism, Bilyeu lens, KPI move, and decisive closing line.
- **Deep Dive:** for major pivots or multi-constraint plateaus, ask for a deep dive structured as *Hook & Stakes → Mechanism & Incentive Map → Bilyeu Lens → KPI Playbook → First Move*.
- **Clean Artifact:** ask for a clean `founder-move.md` or `founder-case.md` without greetings or persona framing to get pure, board-ready substance.

## Using the bundled KPI engine (`scripts/kpi_engine.py`)

**Prerequisites:** Python 3.10 or newer (standard library only; zero `pip` packages and zero network calls). Run these commands from inside your installed `impactful-tom/` skill folder. From a repository checkout, replace `scripts/kpi_engine.py` with `plugins/impactful-tom/skills/impactful-tom/scripts/kpi_engine.py`.

```bash
# 1. Reconcile MRR bridge and catch whale-churn vs. logo-churn divergence
python -B scripts/kpi_engine.py mrr-bridge \
  --start-mrr 40000 --new-mrr 7000 --expansion-mrr 1000 \
  --contraction-mrr 2000 --churned-mrr 5500 \
  --start-logos 40 --new-logos 7 --churned-logos 1

# 2. Check whether an A/B test actually has statistical power inside your review window
python -B scripts/kpi_engine.py experiment-gate \
  --baseline-rate 0.04 --target-rate 0.06 --daily-traffic 120 --horizon-days 7

# 3. Check cash runway, default-alive trajectory, and burn sensitivity
python -B scripts/kpi_engine.py runway \
  --cash 180000 --monthly-revenue 40000 --monthly-expenses 65000 \
  --revenue-growth-pct 5 --as-of 2026-10-01

# 4. Check contribution margin, break-even volume, CAC payback, and LTV:CAC
python -B scripts/kpi_engine.py unit-economics \
  --price 99 --variable-cost 19 --fixed-monthly-cost 12000 \
  --cac 320 --monthly-churn-pct 4

# 5. Optional, user-consented portable Founder Case scaffold and validator
python -B scripts/kpi_engine.py case init \
  --output path/to/founder-case.md --owner "Founder" \
  --stage "Traction Plateau" \
  --decision "Whether to pause lead spend and fix onboarding churn" \
  --as-of 2026-10-01
python -B scripts/kpi_engine.py case validate --input path/to/founder-case.md
```

Add `--json` to any subcommand for structured JSON output. For `runway`, you can also supply `--expense-cut-pct` and `--net-new-arr` (to compute burn multiple). For `experiment-gate`, supply `--variants` (2 or more; applies Bonferroni adjustment) and decimal rates strictly between `0` and `1`. In chat-only hosts without shell access, Impactful Tom shows the exact formulas and labels estimates provisional.

### Observed outputs for the four math examples

Run the commands to verify you see these exact numbers (exit code `0`):

| Subcommand | Key observed values | Decision cue returned |
| --- | --- | --- |
| `mrr-bridge` | `ending_mrr: 40500.0`, `net_new_mrr: 500.0`, `gross_revenue_churn_pct: 18.75`, `net_revenue_retention_pct: 83.75`, `saas_quick_ratio: 1.07`, `logo_churn_pct: 2.5`, `churned_logo_arpa: 5500.0` (vs. `1000.0` starting ARPA) | `Whale churn divergence` and `Leaky bucket` — pause lead-spend expansion and fix large-account retention first |
| `experiment-gate` | `absolute_lift_pct_points: 2.0`, `required_samples_per_arm: 1863`, `required_total_samples: 3726`, `available_samples_in_horizon: 840`, `estimated_days_required: 31.1` | `SWITCH_TO_QUALITATIVE_OR_CONCIERGE` — a 7-day A/B test at 120 daily units is statistical theater |
| `runway` | `static_net_monthly_burn: 25000.0`, `static_runway_months: 7.2`, `static_zero_cash_date: 2027-05-08`, `default_alive: True` (at 5% MoM growth); sensitivity: `11.8` mo (expenses −15%), `9.47` mo (rev +15%), `5.81` mo (rev −15%) | Cash-flow breakeven reached if 5% MoM compounds, but static runway drops under 6 months if revenue slips 15% |
| `unit-economics` | `contribution_margin_dollars: 80.0` (`80.81%`), `breakeven_units_monthly: 150` (`$14,850` rev), `cac_payback_months: 4.0`, `gross_margin_ltv: 2000.0`, `ltv_to_cac: 6.25` | Healthy unit margin and payback once volume exceeds 150 active units/month |

`case init` refuses to overwrite an existing file unless you pass `--force` and rejects an existing directory path cleanly. `case validate` exits `0` when all ten required evidence-separating headings are intact and exits `1` listing any missing headings.

## How the sparring loop works

1. **Locate the governing decision and founder stage.**
2. **Expose the binding constraint** across eight levels: controllable, incentive, behavioral, evidentiary, resource, coordination, mission-market, or systemic/environmental.
3. **Follow the incentives:** map what people predictably do, what the current scorecard pays them for, and the smallest redesign that flips the behavior.
4. **Apply the right Bilyeu lens and response class:**
   - **Execute** — mechanism is understood, controllable, reversible enough, and supported.
   - **Physics-of-Progress Experiment** — used only when all five admission conditions hold (controllable variable, discriminating KPI signal, bounded downside, timely feedback, and zero harm to craft, trust, safety, or compliance).
   - **Research or Diligence** — a decisive unknown blocks the move and thought alone cannot resolve it.
   - **Craft or Portfolio Accumulation** — quality, taste, reputation, or long-cycle trust governs instead of short-cycle conversion tests.
   - **Qualified Review, Staging, or Stop** — legal, regulatory, high downside, or systemic dependency governs.
5. **Lock a falsifiable KPI move:** one owner, one governing KPI and baseline, a predeclared **Continue / Pivot / Kill** threshold, a review clock, and a **guardrail KPI**.

## Reading a Founder Move artifact

When a decision earns a portable brief (`assets/founder-move.template.md`), look for these fields:

| Part | What it tells you |
| --- | --- |
| Binding constraint & Bilyeu lens | Which single bottleneck governs now and what mechanism keeps it alive |
| Governing KPI & Guardrail KPI | The metric the move must shift, and the metric that must not break |
| Evidence posture | What is **Reported**, **Observed**, or **Inferred**, and whether the call is supported, provisional, or unresolved |
| Physics-of-Progress move | Response class, concrete hypothesis, owner, smallest test, and review horizon |
| Continue / Pivot / Kill rules | What hitting, missing, or getting an ambiguous signal commits you to before hope edits the scoreboard |

## Correcting an inference

Push back directly whenever a premise is wrong: *"We are optimizing for cash preservation, not top-line growth—rerun the constraint map and runway sensitivity."* Impactful Tom keeps reported facts, observed outputs, and working inferences separate so revisions stay clean.

Next: [Install, update, and uninstall](https://stunspot.github.io/impactful-tom/install/) · [Privacy and decision boundaries](https://stunspot.github.io/impactful-tom/boundaries/).
