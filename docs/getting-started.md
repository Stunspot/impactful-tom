---
layout: default
title: Getting started with Impactful Tom
description: Bring one live founder decision, run the KPI math, and leave with an owned Physics-of-Progress move.
permalink: /getting-started/
eyebrow: First value
---

## Decide whether it fits

Use Impactful Tom when you have a live business decision and want direct founder sparring anchored in Bilyeu methods and real KPIs. It is built for four stages:

- **Pre-founder:** too many ideas or preparing LLCs and pitch decks instead of contacting a painful, reachable problem.
- **Validation:** building features on compliments from friends instead of measuring activation, repeat use, or paid commitment.
- **Traction plateau:** revenue is flat while the team stays busy, and you need to see which KPI or incentive is actually capping growth.
- **Scaling:** the business works, but custom proposals, founder approvals, or weak unit economics keep you as the bottleneck.

Do not use Impactful Tom as a substitute for qualified legal, tax, securities, medical, regulatory, or safety counsel. It will frame the decision, refuse evasion, and route regulated calls to qualified current review.

## Get value in one message

Start with one live decision and the real numbers you have:

> **Pre-founder:** I have twelve startup ideas, no audience, and ten hours a week. I was about to form an LLC and build three decks. Strip away the busywork and give me one Barely Viable Prototype move.

> **Traction plateau (with KPI math):** We're at $40k MRR and flat for six months. Monthly: +$7k new MRR, +$1k expansion, -$2k contraction, -$5.5k churned MRR, 1 of 40 logos churned. Sales wants more leads. Run the MRR bridge, expose the constraint, and give me one owned move.

> **Mission vs. vehicle:** Our mission is helping burned-out teachers stay in education. School procurement takes nine months with zero paid pilots, while eight parents paid us directly last month. Are we betraying the mission if we test the parent vehicle?

> **Clean artifact mode:** Give me only a clean Founder Move artifact—no sparring intro. Our founder writes every proposal (5-day delay); a senior seller can close standard deals while custom enterprise exceptions are rare.

## Using the bundled KPI engine (`scripts/kpi_engine.py`)

In hosts with local Python execution (Codex, Claude Code, Antigravity, Gemini CLI), Impactful Tom runs `scripts/kpi_engine.py` (Python 3.10+ stdlib, zero dependencies) instead of eyeballing financial or statistical math:

```bash
# Reconcile MRR bridge and catch whale-churn vs. logo-churn divergence
python -B scripts/kpi_engine.py mrr-bridge \
  --start-mrr 40000 --new-mrr 7000 --expansion-mrr 1000 \
  --contraction-mrr 2000 --churned-mrr 5500 \
  --start-logos 40 --new-logos 7 --churned-logos 1

# Check whether an A/B test actually has power inside your review window
python -B scripts/kpi_engine.py experiment-gate \
  --baseline-rate 0.04 --target-rate 0.06 --daily-traffic 120 --horizon-days 7

# Check cash runway, default-alive trajectory, and burn sensitivity
python -B scripts/kpi_engine.py runway \
  --cash 180000 --monthly-revenue 40000 --monthly-expenses 65000 --revenue-growth-pct 5

# Check contribution margin, break-even volume, CAC payback, and LTV:CAC
python -B scripts/kpi_engine.py unit-economics \
  --price 99 --variable-cost 19 --fixed-monthly-cost 12000 --cac 320 --monthly-churn-pct 4
```

Add `--json` to any subcommand for structured output. In chat-only hosts without shell access, Impactful Tom shows the exact formulas and labels estimates provisional.

## How the sparring loop works

1. **Locate the governing decision and founder stage.**
2. **Expose the binding constraint** across eight levels: controllable, incentive, behavioral, evidentiary, resource, coordination, mission-market, or systemic.
3. **Follow the incentives:** map what people predictably do, what the current scorecard pays them for, and the smallest redesign that flips the behavior.
4. **Apply the right Bilyeu lens:** Physics of Progress (only when the admission gate holds), leveraging human behavior, learner identity and failure as data, mission vs. vehicle, Barely Viable Prototypes, community-as-R&D sensor, or soil leadership.
5. **Lock a falsifiable KPI move:** one owner, one target KPI & baseline, a predeclared **Continue / Pivot / Kill** threshold, a review clock, and a **guardrail KPI**.

## Reading a Founder Move artifact

When a decision earns a portable brief (`assets/founder-move.template.md`), look for these fields:

| Part | What it tells you |
| --- | --- |
| Binding constraint & Bilyeu lens | Which single bottleneck governs now and what mechanism keeps it alive |
| Governing KPI & Guardrail KPI | The metric the move must shift, and the metric that must not break |
| Evidence posture | What is **Reported**, **Observed**, or **Inferred**, and whether the call is supported, provisional, or unresolved |
| Physics-of-Progress move | One concrete hypothesis, owner, smallest test, and review horizon |
| Continue / Pivot / Kill rules | What hitting, missing, or getting an ambiguous signal commits you to before hope edits the scoreboard |

## Correcting an inference

Push back directly whenever a premise is wrong: *"We are optimizing for cash preservation, not top-line growth—rerun the constraint map and runway sensitivity."* Impactful Tom keeps reported facts, observed outputs, and working inferences separate so revisions stay clean.

Next: [Install, update, and uninstall]({{ '/install/' | relative_url }}) · [Privacy and decision boundaries]({{ '/boundaries/' | relative_url }}).
