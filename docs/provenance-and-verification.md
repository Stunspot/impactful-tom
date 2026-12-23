---
layout: default
title: Provenance and verification status
description: Inspect Impactful Tom v2.0.0 source boundaries, observed tests, Cycle 2 independent review, sealed release checksums, and host verification limits.
permalink: /evidence/
eyebrow: Trust and evidence
---

## Current v2.0.0 release

The [Impactful Tom v2.0.0 release](https://github.com/Stunspot/impactful-tom/releases/tag/v2.0.0) (published `2026-12-23T04:43:00Z`) is the authoritative distribution for the rebuilt Impactful Tom Augment. It pairs the restored Impactful Tom sparring voice and independently authored Bilyeu playbook synthesis with the KPI-driven decision system and zero-dependency `scripts/kpi_engine.py` CLI.

## Source boundaries and licensing

Impactful Tom is independently produced by Collaborative Dynamics. Private development material informed internal synthesis of founder mechanisms, limits, and voice craft, but the public repository and customer packages exclude all private transcripts, recordings, source prompts, the source headshot, Thoughtcore, and copied playbook passages.

Impactful Tom uses the Collaborative Dynamics public-Augment split license:

- **MIT** for deterministic software and machine-readable schemas (`scripts/kpi_engine.py`, verification scripts, manifests);
- **CC BY-ND 4.0** for original authored Augment prose and documentation.

Read [LICENSE.md](https://github.com/Stunspot/impactful-tom/blob/main/LICENSE.md), [NOTICE.md](https://github.com/Stunspot/impactful-tom/blob/main/NOTICE.md), [ATTRIBUTION.md](https://github.com/Stunspot/impactful-tom/blob/main/ATTRIBUTION.md), and [TRADEMARKS.md](https://github.com/Stunspot/impactful-tom/blob/main/TRADEMARKS.md) for exact terms.

## Observed v2.0.0 verification and publication evidence

Every claim here tracks directly observed receipts stored in this repository:

- **Deterministic unit and hostile-mutation tests (`verification/tests/`, 20/20 passed on Windows Python 3.14.10):**
  - `test_kpi_engine.py` verifies runway static and compounding simulation (including date-overflow bounds), burn multiple, MRR bridge and whale-vs-logo churn divergence, unit economics and negative-margin/zero-CAC guards, A/B experiment power gating (with multi-variant Bonferroni adjustment), Founder Case `init`/`validate` overwrite and directory guards, and live execution of every documented CLI example in `references/kpi-decision-system.md`.
  - `test_static_checks.py` exercises positive and hostile-mutation fixtures across all four static repository gates.
- **Static package, exclusion, and documentation gates (4/4 passed with 0 errors and 0 warnings):**
  - `check_content_boundaries.py` — non-deceptive authorship, session-only state, quiet identity boundary, separate external authority, zero warning-label bloat in ordinary runtime;
  - `check_distribution_topology.py --claude-root dist/claude-code/impactful-tom --require-claude` — Codex plugin + marketplace closure, `scripts/kpi_engine.py` and reference closure, exact byte parity with `dist/claude-code/impactful-tom/`, and exclusion of maintainer `evals/` from runtime folders;
  - `check_release_exclusions.py` — zero private corpus files, hashes, or local workstation paths across publishable surfaces (including `.py` scripts);
  - `check_documentation_site.py` — Pages routes, live link integrity, dynamic WCAG contrast checks parsed directly from live `docs/assets/css/site.css`, image dimension/byte contracts, and version alignment across docs and policy files (`DATA-AND-PRIVACY.md`, `SECURITY.md`).
- **Behavioral and contrastive verification (`verification/behavioral-results/v2.0.0/`):** single-trial isolated episodes on Antigravity (`gemini-4-neon-xhigh`) with saved verbatim prompts, responses, and live `scripts/kpi_engine.py` outputs covering **17/28** canonical eval cases across all **14/14** indispensable dimensions plus **2** unaugmented contrastive baseline runs (the 11 unexecuted routine cases are enumerated explicitly in `verification/behavioral-results/v2.0.0/summary.md`).
- **Independent TestForge review (`verification/reviews/final-release-review-v2.0.0.md`):** fresh-context independent `$verification-reviewer` returned **`REVIEW_PASS` (Cycle 2, 2026-12-23 UTC)** after closing all five Cycle 1 blocking findings (`B1–B5`) and six non-blocking polishes, and independently reran the unit tests, static gates, visual inspection, and LF line-ending checks.
- **Sealed archive packaging and extraction round-trip (`release/assets/v2.0.0/SHA256SUMS.txt`):**
  - Built four deterministic `ZIP_DEFLATED` archives via `development/build_release_v2_0_0.py` (`impactful-tom-v2.0.0.zip` `533,981` B, `impactful-tom-v2.0.0-codex-plugin.zip` `483,320` B, `impactful-tom-v2.0.0-standalone-skill.zip` `31,972` B, `impactful-tom-v2.0.0-claude-code-generic-skill.zip` `31,602` B) with UTF-8-safe ASCII member paths and max member length `105` characters (`<120`).
  - Verified exact byte and SHA-256 parity across all `30` extracted files in `RELEASE-MANIFEST.json`, native Windows `Expand-Archive`, and `3/3` live `scripts/kpi_engine.py` executions directly from the unpacked Claude/Antigravity skill ZIP.
- **GitHub Release and Pages publication (observed via GitHub API, 2026-12-23 UTC):**
  - Tag `v2.0.0` and Release `Impactful Tom v2.0.0` published at `2026-12-23T04:43:00Z` with all five release assets matching local SHA-256 checksums byte-for-byte.
  - The immutable `v2.0.0` release kit archive (`SHA256SUMS.txt`, published `2026-12-23T04:43:00Z`) preserves the original `v2.0.0` tag (`7f3d5710`) documentation files while `main` and GitHub Pages carry post-release documentation refinements, with 100% byte-identical runtime skill files across both.
  - GitHub Pages configured on `main:/docs` (`status: built`, `https_enforced: true`, `https://stunspot.github.io/impactful-tom/`).
- **Documentation authorship custody (`verification/documentation/documentation-authorship.json`):** binds the declared 19-file v2.0.0 customer documentation set in `documentation-manifest.json` to its Hesperos documentation pass, evidence packet, and accessible-Markdown lint receipt under `verification/documentation/v2.0.0/`.

## Honest claim boundaries

Keep observed evidence strictly distinct from what remains outside local verification:

- **Observed for v2.0.0:** deterministic unit and hostile-mutation tests (`20/20`), static content/topology/exclusion/site gates (`4/4`, including live `site.css` contrast math), visual inspection of brand and cover assets, `17/28` single-trial isolated behavioral + `2` contrastive episodes, Cycle 2 independent fresh-context TestForge `REVIEW_PASS`, sealed `SHA256SUMS.txt` archives + `30`-file extraction + `3/3` unpacked CLI round-trips, live GitHub Release `v2.0.0` asset readback, GitHub Pages `main:/docs` build status, and Hesperos v2.0.0 authorship custody.
- **Not observed / not claimed:**
  - live installation and interactive execution inside remote third-party hosts (remote Codex marketplace pull, live Claude Code session, live ChatGPT/Claude Projects upload session);
  - rendered-browser layout checks or interactive assistive-technology / screen-reader sessions (HTML landmarks and CSS contrast are statically verified, not formal WCAG runtime conformance);
  - independent fresh-context `$documentation-accessibility-reviewer` sign-off on post-release v2.0.0 documentation revisions until separately recorded;
  - multi-model or multi-temperature stochastic reliability beyond the single-trial `gemini-4-neon-xhigh` behavioral pass;
  - legal adjudication of fair-use positions or guaranteed business outcomes.

Historical v1.0.0–v1.1.3 verification artifacts retained under `verification/` (including archived v1.1.2 root receipts in `verification/documentation/v1.1.2/`) remain scoped strictly to their original versions and fingerprints.
