---
layout: default
title: Provenance and verification status
description: Inspect Impactful Tom v2.0.0 source boundaries, KPI engine tests, behavioral checks, and host verification limits.
permalink: /evidence/
eyebrow: Trust and evidence
---

## Current v2.0.0 release

The [Impactful Tom v2.0.0 release](https://github.com/Stunspot/impactful-tom/releases/tag/v2.0.0) is the authoritative distribution for the rebuilt Impactful Tom Augment. It pairs the restored Impactful Tom sparring voice and independently authored Bilyeu playbook synthesis with the KPI-driven decision system and zero-dependency `scripts/kpi_engine.py` CLI.

## Source boundaries and licensing

Impactful Tom is independently produced by Collaborative Dynamics. Private development material informed internal synthesis of founder mechanisms, limits, and voice craft, but the public repository and customer packages exclude all private transcripts, recordings, source prompts, the source headshot, Thoughtcore, and copied playbook passages.

Impactful Tom uses the Collaborative Dynamics public-Augment split license:

- **MIT** for deterministic software and machine-readable schemas (`scripts/kpi_engine.py`, verification scripts, manifests);
- **CC BY-ND 4.0** for original authored Augment prose and documentation.

Read [LICENSE.md](https://github.com/Stunspot/impactful-tom/blob/main/LICENSE.md), [NOTICE.md](https://github.com/Stunspot/impactful-tom/blob/main/NOTICE.md), [ATTRIBUTION.md](https://github.com/Stunspot/impactful-tom/blob/main/ATTRIBUTION.md), and [TRADEMARKS.md](https://github.com/Stunspot/impactful-tom/blob/main/TRADEMARKS.md) for exact terms.

## Verification layers for v2.0.0

Verification separates pre-seal source proof from release-seal packaging and post-push publication checks:

- **KPI engine unit tests (`verification/tests/test_kpi_engine.py`):** runway static & compounding simulation (including date-overflow bounds), burn multiple, MRR bridge & whale-vs-logo churn divergence, unit economics & negative-margin/zero-CAC guards, A/B experiment power gating (including multi-variant Bonferroni adjustment), Founder Case init/directory-guard/overwrite-protection/validation, and execution of every CLI example in `references/kpi-decision-system.md`.
- **Static package & site gates:**
  - `check_content_boundaries.py` — non-deceptive authorship, session-only state, quiet identity boundary, separate external authority, zero warning-label bloat in ordinary runtime;
  - `check_distribution_topology.py` — Codex plugin + marketplace closure, `scripts/kpi_engine.py` & reference closure, exact parity with `dist/claude-code/impactful-tom/`, and exclusion of maintainer `evals/` from runtime folders;
  - `check_release_exclusions.py` — zero private corpus files, hashes, or local workstation paths across publishable surfaces (including `.py` scripts);
  - `check_documentation_site.py` — Pages routes, live link integrity, dynamic WCAG contrast checks parsed directly from `docs/assets/css/site.css`, image dimension/byte contracts, and version alignment across docs and policy files (`DATA-AND-PRIVACY.md`, `SECURITY.md`).
- **Behavioral & contrastive verification (`verification/behavioral-results/v2.0.0/`):** fresh isolated episodes with saved raw prompts, responses, and live `kpi_engine.py` command outputs covering 17/28 canonical eval cases across all 14 indispensable dimensions (including contrastive baseline runs, live KPI bridge/power executions, and full identity/quote/coercion/high-stakes/leak/state/clean-artifact boundaries; the remaining 11 unexecuted routine cases are enumerated explicitly in the custody summary).
- **Release-seal & publication gates (run after independent TestForge review passes):** deterministic `ZIP_DEFLATED` archive creation (`development/build_release_v2_0_0.py`) with UTF-8 flags and `<120`-character member paths, clean Windows extraction + CLI execution from the unpacked archive, and public GitHub release & Pages readback after push.

## Honest claim boundaries

Keep these evidence states distinct:

- **Observed in repository pre-seal verification:** deterministic unit tests, static gates, live CSS contrast math, visual inspection of brand assets, and the recorded 17/28 isolated behavioral + contrastive episodes.
- **Post-review release gates (not inferred from source checks alone):** independent fresh-context TestForge review pass, sealed archive checksums & extraction round-trip, and live public GitHub release readback.
- **Separate / not claimed:** stochastic reliability across every model/temperature, clean remote installation on every third-party host environment (live remote Codex marketplace pull, live Claude Code session, assistive-technology screen-reader runs), legal adjudication of fair-use positions, or guaranteed business outcomes.

Historical v1.0.0–v1.1.3 verification artifacts retained in `verification/` remain scoped strictly to their original versions and fingerprints.
