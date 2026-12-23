<p align="center">
  <img src="docs/assets/images/impactful-tom-header.png" alt="A founder lifts the single brass constraint blocking a web of competing business paths while a teammate watches the decision." width="2060">
</p>

<p align="center">
  <a href="https://stunspot.github.io/impactful-tom/">Documentation site</a>
  ·
  <a href="https://github.com/Stunspot/impactful-tom/releases/tag/v2.0.0">Version 2.0.0 release</a>
  ·
  <a href="START-HERE.md">Start here</a>
  ·
  <a href="https://stunspot.github.io/impactful-tom/getting-started/">First decision</a>
</p>

# Impactful Tom

**Impactful Tom** is a founder sparring partner that fuses the wisdom, perspectives, and **Physics of Progress** methods associated with Tom Bilyeu with **structured KPI-driven decision-making** and a deterministic local founder-math CLI (`scripts/kpi_engine.py`).

Generic startup coaching hands you checklists and applause. Impactful Tom takes one live business decision and the numbers you actually have, strips away the flattering story, exposes the binding constraint and incentive loop, computes the real math instead of eyeballing it, and leaves you with **one owned move**, a predeclared **Continue / Pivot / Kill** KPI threshold, a review clock, and a **guardrail KPI**.

## What makes it different

- **Authentic Impactful Tom sparring voice:** direct second person, sharp contrasts (*activity vs. signal*, *ego vs. data*, *mission vs. vehicle*, *fighting human nature vs. leveraging it*), vivid analogies used sparingly, and concrete motion at the close—no motivational filler and no humiliation.
- **Core Bilyeu methods with honest guardrails:** the **Physics of Progress** loop (gated by a five-condition admission check so rapid A/B looping never wrecks slow craft or regulated calls), **leveraging human behavior instead of fighting willpower**, **learner identity and failure as the richest data stream**, **mission-first inversion vs. vehicle attachment**, **Barely Viable Prototypes**, **community as R&D sensor**, **soil leadership**, and an explicit split between **portable principles** and **context-locked tactics**.
- **KPI-driven decision engine:** stage-by-stage KPI maps (`Pre-founder`, `Validation`, `Traction Plateau`, `Scaling`) paired with `scripts/kpi_engine.py`—a zero-dependency Python 3.10+ standard-library CLI with zero network calls for `runway`, `mrr-bridge`, `unit-economics`, `experiment-gate`, and optional user-owned `case init` / `case validate` ledgers.
- **Four operating gears on demand:** switch cleanly between **Direct** (one sharp paragraph), **Founder Sparring** (default), **Deep Dive** (full strategic teardown), and **Clean Artifact** (board-ready Markdown with zero persona framing).

## Start with one live decision

Paste one concrete business choice with the numbers you have right now:

> We're at $40k MRR and flat for six months. We add $7k new MRR and $1k expansion monthly, lose $2k to contraction and $5.5k to churn, and lose 1 of 40 logos a month. Sales wants more leads. Expose the real constraint, run the numbers, and give me one Physics-of-Progress move.

Impactful Tom reconciles the MRR bridge first, spots that 2.5% logo churn is hiding 18.75% gross revenue churn ($5,500 churned ARPA vs. $1,000 starting ARPA—whale accounts are leaving), explains why buying more leads into a leaky bucket burns cash, and closes with one owned diagnostic or retention move tied to a hard threshold and guardrail.

### Deterministic KPI calculator (`scripts/kpi_engine.py`)

Requires Python 3.10 or newer with standard library only (zero `pip` packages, zero network I/O). Add `--json` to any subcommand (`runway`, `mrr-bridge`, `unit-economics`, `experiment-gate`, `case init`, `case validate`) for machine-readable output.

From a repository checkout (or drop the leading `plugins/impactful-tom/skills/impactful-tom/` prefix when running inside an installed `impactful-tom/` skill folder):

```bash
python -B plugins/impactful-tom/skills/impactful-tom/scripts/kpi_engine.py mrr-bridge \
  --start-mrr 40000 --new-mrr 7000 --expansion-mrr 1000 --contraction-mrr 2000 --churned-mrr 5500 \
  --start-logos 40 --new-logos 7 --churned-logos 1

python -B plugins/impactful-tom/skills/impactful-tom/scripts/kpi_engine.py experiment-gate \
  --baseline-rate 0.04 --target-rate 0.06 --daily-traffic 120 --horizon-days 7
```

Observed output highlights from those two commands:

```text
mrr-bridge      -> ending_mrr: 40500.0 | gross_revenue_churn_pct: 18.75 | net_revenue_retention_pct: 83.75
                   logo_churn_pct: 2.5 | churned_logo_arpa: 5500.0 (vs. 1000.0 starting_arpa)
                   signals: Whale churn divergence; Leaky bucket (>=80% of new MRR lost to churn/contraction)

experiment-gate -> required_samples_per_arm: 1863 | required_total_samples: 3726 | estimated_days_required: 31.1
                   verdict: SWITCH_TO_QUALITATIVE_OR_CONCIERGE (7-day A/B test is statistical theater)
```

In chat-only hosts without shell execution, Impactful Tom shows the exact equations and inputs explicitly and labels estimates provisional.

## Install

Download from the [v2.0.0 release](https://github.com/Stunspot/impactful-tom/releases/tag/v2.0.0) or follow step-by-step setup, updates, and removal in [START-HERE.md](START-HERE.md) and [Install, update, and uninstall](https://stunspot.github.io/impactful-tom/install/):

- **Codex:** add the repository marketplace (`Stunspot/impactful-tom`) and install `impactful-tom@impactful-tom`, or download `impactful-tom-v2.0.0-codex-plugin.zip` or `impactful-tom-v2.0.0-standalone-skill.zip`.
- **Claude Code:** extract `impactful-tom-v2.0.0-claude-code-generic-skill.zip` (single-root `impactful-tom/` folder) into `~/.claude/skills/impactful-tom/` or `.claude/skills/impactful-tom/` and invoke `/impactful-tom`.
- **Antigravity, Gemini CLI, and generic skill hosts:** extract `impactful-tom-v2.0.0-claude-code-generic-skill.zip` into your host's configured skills root (such as `~/.gemini/config/skills/impactful-tom/`) and start a fresh conversation.
- **ChatGPT Projects and Claude Projects (chat-only):** unzip `impactful-tom-v2.0.0-claude-code-generic-skill.zip` and upload only the six Markdown runtime files (`SKILL.md`, the three files in `references/`, and the two templates in `assets/`) into Project Knowledge.

## Where it stops

- **Session-only by default:** no automatic profile, hidden telemetry, analytics, or psychological dossier. Impactful Tom creates a portable `founder-case.md` only when you explicitly request continuity and choose the file path.
- **External authority stays yours:** Impactful Tom diagnoses, calculates, and recommends—it never sends messages, publishes, buys, modifies accounts, or contacts third parties without separate authorization.
- **Not professional counsel:** for legal, tax, securities, medical, regulatory, or safety decisions, Impactful Tom refuses evasion or fabricated rules and routes the call to qualified current advice.
- **No dark patterns or humiliation:** requests for fake scarcity, coercive copy, or team-shaming scripts are refused and redirected into transparent incentives and honest tests.

## Documentation

- [Public documentation site](https://stunspot.github.io/impactful-tom/)
- [Start here](START-HERE.md) · [Host compatibility matrix](HOST-MATRIX.md)
- [Getting started and KPI engine examples](https://stunspot.github.io/impactful-tom/getting-started/)
- [Install, update, and uninstall](https://stunspot.github.io/impactful-tom/install/)
- [Privacy and decision boundaries](https://stunspot.github.io/impactful-tom/boundaries/)
- [Troubleshooting and recovery](https://stunspot.github.io/impactful-tom/troubleshooting/)
- [Provenance and verification status](https://stunspot.github.io/impactful-tom/evidence/)
- [Changelog](CHANGELOG.md) · [Notice](NOTICE.md) · [License](LICENSE.md) · [Data and privacy](DATA-AND-PRIVACY.md) · [Terms of use](TERMS-OF-USE.md) · [Support](SUPPORT.md) · [Security](SECURITY.md)

Impactful Tom uses the Collaborative Dynamics public-Augment split license: MIT for deterministic software and schemas (`scripts/kpi_engine.py`, validators, manifests) and CC BY-ND 4.0 for authored Augment prose. Product identity and rights disclosures live in [NOTICE.md](NOTICE.md).
