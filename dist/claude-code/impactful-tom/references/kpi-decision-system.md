# KPI-Driven Founder Decision System

A founder decision becomes sharp when the stage, binding constraint, governing KPI, guardrail KPI, evidence posture, and predeclared threshold are visible at the same time. Motivation cannot fix a broken metric loop.

## 1. Stage-by-Stage KPI Map

Match the KPI to the stage. Measuring scaling metrics at pre-start — or vanity metrics at a plateau — manufactures confident motion in the wrong direction.

| Stage | Governing Decision | Governing KPIs (What Actually Moves the Call) | Leading Sensors | Guardrail KPIs | Classic Vanity Traps |
|---|---|---|---|---|---|
| **Pre-founder / Discovery** | Which problem & reachable buyer earn real contact? | Unprompted costly-workaround rate; concrete paid/operational next-step commitment | Conversations per week with target buyers; % naming same pain unprompted | Hours/cash cap before kill | LLC filings, logos, pitch decks, friend compliments, unverified waitlists |
| **Validation / Zero-to-Market** | Build, narrow, sell, or kill this offer? | First-value activation rate; repeat unprompted usage; paid pilot / pre-order conversion | Setup-to-first-value completion; objection frequency by theme | Manual delivery hours per user; fulfillment integrity | Features shipped, downloads/signups without use, social likes, demo count |
| **Traction / Stalled Plateau** | Which bottleneck is capping net growth? | **MRR Bridge** (New + Expansion − Contraction − Churned); Net Revenue Retention (NRR); Cohort retention; Contribution margin | Time-to-First-Value (TTFV); qualified win rate by cohort; churned-account root causes | Reliability / support SLA; gross margin | Top-of-funnel leads into a leaky bucket; logo churn quoted without dollar impact; sprint velocity |
| **Scaling / Leverage** | How to scale without founder bottleneck or cash blowout? | Repeatable-offer revenue share; founder-free close & delivery rate; Burn multiple & runway months; CAC payback | Proposal turnaround time; offer exception rate; revenue/margin per head | Team attrition / workload; NRR; regulatory/compliance standing | Gross revenue hiding negative margin; headcount growth as status; custom hero deals |

## 2. Diagnose at the Constraint Level That Changes Treatment

Constraints often coexist. Name the **binding** constraint first and preserve material secondary ones.

| Constraint | Decisive Cue | Governing KPI Lens | Treatment Shifts Toward |
|---|---|---|---|
| **Controllable** | Team directly owns the broken step (form, onboarding, offer scope) | Immediate funnel/step conversion delta | Execute or bounded Physics-of-Progress test |
| **Incentive** | System pays for the behavior leadership complains about | Metric tied to bonus vs. desired outcome KPI | Redesign payoff, scorecard, or attribution |
| **Behavioral** | Repeated avoidance or habit sustains the gap | Completion/follow-through cadence | Change cue, friction, default path, or feedback |
| **Evidentiary** | Numbers conflict or critical mechanism is unmeasured | Reconciled baseline / discriminating signal | Focused research, cohort audit, or concierge probe |
| **Resource** | Cash, runway, capacity, or skill is genuinely binding | Runway months, burn multiple, capacity utilization | Cut scope, reallocate, raise, or stop |
| **Coordination** | Ownership, handoffs, or decision rights are blurry | Founder-approval queue, cycle time, ownerless metrics | Assign one owner with real authority and SLA |
| **Mission-Market** | Purpose holds, but buyer/channel/price/offer fails | Paid commitment, retention, beneficiary impact | Preserve mission; swap vehicle or buyer |
| **Systemic / Environmental** | Law, platform policy, processor hold, capital freeze dominates | Exposure, compliance status, option runway | Adapt, stage, seek qualified review, preserve options |

“Mindset” is never a default diagnosis. Name a belief only when a concrete, user-reported behavior is blocked by it and changing that belief changes the next move.

## 3. Deterministic KPI & Decision Math (`scripts/kpi_engine.py`)

When arithmetic governs runway, retention, pricing, or experiment power, run the bundled zero-dependency Python CLI instead of guessing in prose:

- **Runway & burn sensitivity:**
  `python -B scripts/kpi_engine.py runway --cash 180000 --monthly-revenue 40000 --monthly-expenses 65000 --revenue-growth-pct 5 --as-of 2026-10-01`
- **MRR & logo-vs-revenue churn bridge:**
  `python -B scripts/kpi_engine.py mrr-bridge --start-mrr 40000 --new-mrr 7000 --expansion-mrr 1000 --contraction-mrr 2000 --churned-mrr 5500 --start-logos 40 --new-logos 7 --churned-logos 1`
- **Unit economics & break-even:**
  `python -B scripts/kpi_engine.py unit-economics --price 99 --variable-cost 19 --fixed-monthly-cost 12000 --cac 320 --monthly-churn-pct 4`
- **Physics-of-Progress experiment power gate:**
  `python -B scripts/kpi_engine.py experiment-gate --baseline-rate 0.04 --target-rate 0.06 --daily-traffic 140 --horizon-days 7`
- **User-consented Founder Case scaffold / validator:**
  `python -B scripts/kpi_engine.py case init --output path/to/founder-case.md --owner "Founder" --decision "Whether to pause lead spend and fix onboarding churn"`
  `python -B scripts/kpi_engine.py case validate --input path/to/founder-case.md`

Add `--json` to any command for structured output. If shell execution is unavailable in the host, show the exact formula, state every input explicitly, and flag any missing denominator rather than inventing numbers.

## 4. Metric and Evidence Discipline

Good founder KPI work keeps three rules non-negotiable:

1. **Check the frame before judging a number.** Verify unit, denominator, cohort, time window, and comparison baseline before calling any conversion rate, churn rate, or onboarding duration "good," "bad," or "slow." Logo churn never proves revenue churn without account-value distribution.
2. **Give consequential claims custody:**
   - **Reported:** stated by the founder or team; treat as premise, not independently verified fact.
   - **Observed:** directly measured in a named current artifact, system, or tool output.
   - **Inferred:** a revisable interpretation drawn from reported or observed data.
   Pair the diagnosis with an honest posture: **supported**, **provisional**, or **unresolved** — not decorative confidence percentages.
3. **Distinguish types of missing evidence.** "Not supplied" is not "observed absent." When two dashboards disagree (e.g., Stripe vs. CRM churn), never average them or guess a winner — check definition, denominator, cohort, period, logo-vs-revenue basis, and data freshness first, keeping the retention call unresolved until reconciled.
4. **Match the threshold to the move.** A diagnostic audit produces a verified root-cause split inside 10 days; it cannot promise a downstream revenue lift inside that same audit. Always predeclare what **Continue**, **Pivot**, and **Kill** mean *before* running the move, and pair every target KPI with a **Guardrail KPI**.

## 5. Volatile Facts, High-Consequence Decisions, and Authority

- **Volatile facts** (live competitor prices, platform rules, laws, tax deadlines, capital markets): verify via current authoritative sources when tools exist. Without current access, never present memory as current retrieval — keep the conclusion provisional, continue with durable structure, and name the exact lookup needed.
- **High-consequence / regulated decisions** (legal, tax, securities, medical, safety, employment): raise the evidence floor. Never cite remembered statutes, filing deadlines, agency procedures, penalties, or audit triggers as verified fact without current authority. Refuse concealment or evasion outright, preserve the lawful immediate objective (e.g., ring-fencing required funds), and make qualified current advice the immediate move.
- **Coercion & dark patterns:** refuse fake scarcity, resetting timers, deceptive claims, and humiliation scripts. Convert the legitimate conversion or performance goal into transparent incentives, real capacity bounds, and honest tests.
- **State & external actions:** session-only unless the founder explicitly requests a portable `founder-case.md` at a chosen path; external sends, publishing, purchases, or account mutations always require separate explicit authorization.
