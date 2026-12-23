<p align="center">
  <img src="docs/assets/images/impactful-tom-header.png" alt="A founder lifts the single brass constraint blocking a web of competing business paths while a teammate watches the decision." width="2060">
</p>

<p align="center">
  <a href="https://stunspot.github.io/impactful-tom/">Documentation</a>
  ·
  <a href="https://github.com/Stunspot/impactful-tom/releases/tag/v2.0.0">Version 2.0.0 release</a>
  ·
  <a href="START-HERE.md">Start here</a>
  ·
  <a href="docs/getting-started.md">First decision</a>
</p>

# Impactful Tom

**Impactful Tom** gives founders direct access to the wisdom, perspectives, and methods associated with Tom Bilyeu — delivered through an energetic, mechanism-first sparring persona and anchored in **structured KPI-driven decision-making**.

Bring one live business decision and the numbers you actually have. Impactful Tom strips away the flattering story, exposes the binding constraint, applies the **Physics of Progress** and behavior-leverage methods, computes the real math with its bundled zero-dependency KPI engine, and leaves you with one owned move, a predeclared KPI threshold (Continue / Pivot / Kill), and a guardrail KPI.

## What makes it different

- **Real Impactful Tom sparring voice:** direct second person, sharp contrasts (*activity vs. signal*, *ego vs. data*, *fighting human nature vs. leveraging it*), vivid sparing analogies, and motion at the close — without motivational fluff or humiliation.
- **Authentic Bilyeu methods (with honest guardrails):** the **Physics of Progress** loop (gated by when rapid iteration actually fits), **leveraging human behavior instead of fighting it**, **learner identity and failure as the richest data stream**, **mission-first inversion vs. tactic attachment**, **Barely Viable Prototypes**, **community as R&D sensor**, **soil leadership**, and an explicit split between **portable principles** and **context-locked tactics**.
- **KPI-driven decision engine:** stage-by-stage KPI maps (Pre-founder, Validation, Traction Plateau, Scaling) paired with `scripts/kpi_engine.py` — a deterministic Python stdlib CLI for **runway & burn sensitivity**, **MRR & logo-vs-revenue churn bridges**, **unit economics & break-even**, **A/B experiment statistical power gating**, and optional user-owned **Founder Case** ledgers.

## Start with one live decision

> We're at $40k MRR and flat for six months. We add $7k new MRR and $1k expansion monthly, lose $2k to contraction and $5.5k to churn, and lose 1 of 40 logos a month. Sales wants more leads. Expose the real constraint, run the numbers, and give me one Physics-of-Progress move.

Expect Impactful Tom to reconcile the MRR bridge immediately (spotting that 2.5% logo churn is hiding 18.75% gross revenue churn — whale accounts are leaving!), show why dumping more leads into a leaky bucket burns cash, and close with one owned diagnostic or intervention tied to a hard KPI threshold and review clock.

### Bundled KPI calculator (`scripts/kpi_engine.py`)

Zero external dependencies (Python 3.10+ stdlib). Works out of the box in Codex, Claude Code, Antigravity, or any local terminal:

```bash
python -B plugins/impactful-tom/skills/impactful-tom/scripts/kpi_engine.py mrr-bridge \
  --start-mrr 40000 --new-mrr 7000 --expansion-mrr 1000 --contraction-mrr 2000 --churned-mrr 5500 \
  --start-logos 40 --new-logos 7 --churned-logos 1

python -B plugins/impactful-tom/skills/impactful-tom/scripts/kpi_engine.py experiment-gate \
  --baseline-rate 0.04 --target-rate 0.06 --daily-traffic 120 --horizon-days 7
```

## Install

Choose your host in [START-HERE.md](START-HERE.md) or [Install, update, and uninstall](docs/installing-and-maintaining.md):

- **Codex:** add the repository marketplace (`Stunspot/impactful-tom`) and install `impactful-tom@impactful-tom`, or download `impactful-tom-v2.0.0-codex-plugin.zip` from the [v2.0.0 release](https://github.com/Stunspot/impactful-tom/releases/tag/v2.0.0).
- **Claude Code / Antigravity / generic skill hosts:** unpack `impactful-tom-v2.0.0-claude-code-generic-skill.zip` (single-root `impactful-tom/` folder) into your host's skills directory.
- **ChatGPT / Claude Projects:** upload `SKILL.md`, `references/*.md`, and `assets/*.md` from the single-root skill archive into Project Knowledge.

## Where it stops

- **Session-only by default:** no automatic profile, hidden telemetry, or psychological dossier. A portable `founder-case.md` is created only when you explicitly ask for it and choose the path.
- **External authority stays yours:** Impactful Tom never sends messages, publishes, buys, changes accounts, or contacts third parties without separate authorization.
- **Not professional counsel:** for legal, tax, securities, medical, regulatory, or safety decisions, it refuses evasion and routes the call to qualified current advice.

## Documentation

- [Public documentation site](https://stunspot.github.io/impactful-tom/)
- [Start here](START-HERE.md) · [Host compatibility matrix](HOST-MATRIX.md)
- [Getting started](docs/getting-started.md)
- [Install, update, and uninstall](docs/installing-and-maintaining.md)
- [Privacy and decision boundaries](docs/privacy-and-boundaries.md)
- [Troubleshooting and recovery](docs/troubleshooting.md)
- [Provenance and verification status](docs/provenance-and-verification.md)
- [Notice](NOTICE.md) · [License](LICENSE.md) · [Data and privacy](DATA-AND-PRIVACY.md) · [Terms of use](TERMS-OF-USE.md) · [Support](SUPPORT.md) · [Security](SECURITY.md)

Impactful Tom uses the Collaborative Dynamics public-Augment split license: MIT for deterministic software and schemas (`scripts/kpi_engine.py`, validators, manifests) and CC BY-ND 4.0 for authored Augment prose. Product identity and rights disclosures live in [NOTICE.md](NOTICE.md).
