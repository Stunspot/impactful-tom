# Hesperos v2.0.0 Documentation Evidence Packet — Impactful Tom

- **Run ID:** `HESPEROS-IMPACTFUL-TOM-20261223-V2.0.0-PASS`
- **Date:** 2026-12-23 UTC
- **Product:** Impactful Tom `2.0.0` (`Stunspot/impactful-tom`, base commit `7f3d5710`)
- **Capability:** `hesperos-documentation` (canonical seed `personas/canonical-scribe-hesperos-t4-v1.md` + `personas/scribe-hesperos-clearpath-practitioner.md`)
- **Mode:** `independent-dispatch`
- **Authorship Scope:** `materially-revised`
- **Declared Customer Documents:** 19 files in `documentation-manifest.json` (`cd-customer-documentation/v1`)

## Source-Verified Product Truth Consulted

1. Runtime skill & references (left byte-unchanged):
   - `plugins/impactful-tom/skills/impactful-tom/SKILL.md`
   - `plugins/impactful-tom/skills/impactful-tom/references/bilyeu-playbook-and-methods.md`
   - `plugins/impactful-tom/skills/impactful-tom/references/kpi-decision-system.md`
   - `plugins/impactful-tom/skills/impactful-tom/references/tom-voice-and-sparring.md`
   - `plugins/impactful-tom/skills/impactful-tom/scripts/kpi_engine.py`
   - `plugins/impactful-tom/skills/impactful-tom/assets/founder-case.template.md`
   - `plugins/impactful-tom/skills/impactful-tom/assets/founder-move.template.md`
   - `plugins/impactful-tom/skills/impactful-tom/package-manifest.yaml`
   - `plugins/impactful-tom/skills/impactful-tom/agents/openai.yaml`
   - `plugins/impactful-tom/skills/impactful-tom/ATTRIBUTION.md`, `LICENSE.md`, `NOTICE.md`, `TRADEMARKS.md`
2. Plugin, marketplace, packaging, and release custody:
   - `plugins/impactful-tom/.codex-plugin/plugin.json`
   - `.agents/plugins/marketplace.json`
   - `development/build_release_v2_0_0.py`
   - `release/assets/v2.0.0/SHA256SUMS.txt`
   - `release/stage/impactful-tom-v2.0.0/RELEASE-MANIFEST.json`
   - `release/RELEASE-NOTES-v2.0.0.md`
3. Verification & live publication records:
   - `verification/reviews/final-release-review-v2.0.0.md` (Cycle 2 `REVIEW_PASS`, post-seal extraction and 3/3 unpacked CLI verification)
   - `verification/behavioral-results/v2.0.0/summary.md` (17/28 canonical cases across 14/14 indispensable dimensions + 2 contrastive baselines)
   - `verification/scripts/check_documentation_site.py`, `check_release_exclusions.py`, `check_content_boundaries.py`, `check_distribution_topology.py`
   - `verification/tests/test_kpi_engine.py`, `verification/tests/test_static_checks.py`
   - Live GitHub API readback via `gh release view v2.0.0` (`publishedAt: 2026-12-23T04:43:00Z`, all 5 release assets SHA-256 verified against `release/assets/v2.0.0/SHA256SUMS.txt`) and `gh api repos/Stunspot/impactful-tom/pages` (`status: built`, `source: main:/docs`, `https_enforced: true`).
4. Direct live CLI executions observed during authoring:
   - All 10 documented `scripts/kpi_engine.py` commands across `README.md`, `START-HERE.md`, `docs/getting-started.md`, and `docs/installing-and-maintaining.md` executed live with exit code `0`, confirming every documented output figure (`mrr-bridge`, `experiment-gate`, `runway`, `unit-economics`, `case init`, `case validate`).

## Material Customer-Journey Improvements Made

- **Orientation & immediate value (`README.md`, `docs/index.md`, `docs/_config.yml`):** sharpened 15-second value proposition, updated stale v1.1.x site description in `docs/_config.yml`, added real observed `scripts/kpi_engine.py` outputs, fixed `vivid sparing analogies` ambiguity, replaced bare arrow cues inside links, and aligned release status to published v2.0.0.
- **First success & runnable examples (`START-HERE.md`, `docs/getting-started.md`):** clarified repo-checkout vs. installed-skill working directory for `scripts/kpi_engine.py`, documented all 5 CLI subcommands (including `case init` and `case validate`), added observed expected-output tables and completion checks, documented all 4 operating gears and 5 response classes, and fixed `START-HERE.md` to name both GitHub Release ZIPs, kit-nested `dist/claude-code/impactful-tom.zip`, and repo-clone `dist/claude-code/impactful-tom/`.
- **Install, update, and uninstall across all 4 routes (`docs/installing-and-maintaining.md`, `HOST-MATRIX.md`):** added explicit prerequisites, exact v2.0.0 asset table with sizes and optional checksum verification commands alongside the zero-external-checksum-blocker rule, and added missing Update and Uninstall procedures for Antigravity / Gemini CLI / generic skill hosts and ChatGPT / Claude Projects.
- **Privacy, boundaries, troubleshooting, and policy docs (`DATA-AND-PRIVACY.md`, `SECURITY.md`, `SUPPORT.md`, `TERMS-OF-USE.md`, `docs/privacy-and-boundaries.md`, `docs/troubleshooting.md`):** added scannable H2 structure to `DATA-AND-PRIVACY.md`, replaced raw URLs with accessible descriptive links in `SECURITY.md`, `SUPPORT.md`, and `TERMS-OF-USE.md`, aligned `scripts/kpi_engine.py` local/overwrite/directory guards across all privacy/security/troubleshooting surfaces, and expanded troubleshooting with concrete exit codes (`0`/`1`/`2`) and discriminating checks before reset.
- **Honest v2.0.0 verification & provenance (`docs/provenance-and-verification.md`, `HOST-MATRIX.md`, `CHANGELOG.md`, `documentation-manifest.json`):** updated pre-seal future-tense wording to observed Cycle 2 `REVIEW_PASS`, sealed `SHA256SUMS.txt` extraction parity, live GitHub Release `v2.0.0`, and GitHub Pages build status while keeping unobserved remote third-party hosts, rendered-browser/AT tests, fresh-context accessibility review of post-release edits, and multi-model reliability explicitly separate.
- **Repository root hygiene:** archived stale v1.1.2 root review JSONs (`documentation-review.json`, `documentation-accessibility-review.json`, `visual-asset-review.json`) and historical `documentation-authorship.json` into `verification/documentation/v1.1.2/` so prospective users browsing the root do not encounter contradictory v1.1.2 receipts.
- **Unchanged protected surfaces:** `plugins/impactful-tom/`, `dist/claude-code/`, and `release/assets/v2.0.0/` were left 100% byte-identical.

## Cycle 1 Independent Accessibility Review Remediation (F1–F4 + Precision Polishes)

- **F1 (`docs/troubleshooting.md`):** corrected `mrr-bridge` exit-code boundary to match `scripts/kpi_engine.py` L183–245 directly — moved missing `--start-logos` with `--new-logos`/`--churned-logos` to its own `exit 0` warning bullet (verified live: `exit 0` + warning) and enumerated exact `exit 2` conditions (`--start-mrr <= 0`, negative counts, excess churn/contraction, `--start-logos <= 0` verified live `exit 2`, `--churned-logos > --start-logos`).
- **F2 (`README.md`, `START-HERE.md`, `HOST-MATRIX.md`, `SUPPORT.md`, `docs/getting-started.md`, `docs/installing-and-maintaining.md`):** replaced relative `docs/*.md` links in root documents and Jekyll Liquid `{{ '/...' | relative_url }}` links in `docs/getting-started.md` and `docs/installing-and-maintaining.md` with canonical `https://stunspot.github.io/impactful-tom/...` URLs so links resolve cleanly on GitHub Pages, GitHub repository blob views, and unpacked kit files alike (preserving `docs/assets/images/impactful-tom-header.png` in `README.md`).
- **F3 (`HOST-MATRIX.md`, `docs/provenance-and-verification.md`):** updated non-runnable `check_distribution_topology.py --require-claude` to the exact runnable command `check_distribution_topology.py --claude-root dist/claude-code/impactful-tom --require-claude`.
- **F4 (`docs/installing-and-maintaining.md`, `START-HERE.md`, `docs/troubleshooting.md`):** explicitly documented both `impactful-tom-v2.0.0-standalone-skill.zip` and `impactful-tom-v2.0.0-codex-plugin.zip` archive structures (`impactful-tom/.codex-plugin/plugin.json` + `impactful-tom/skills/impactful-tom/`) and install targets for Codex Option B.
- **Factual precision (`docs/provenance-and-verification.md`):** replaced `"with UTF-8 member flags"` with `"with UTF-8-safe ASCII member paths"` (verified `flag_bits=0` across ASCII members) and added explicit release-lineage disclosure distinguishing immutable tag `v2.0.0` (`7f3d5710`) kit docs from post-release documentation refinements on `main` / GitHub Pages while preserving 100% byte-identical runtime skill files across both.

## Claim Boundaries

This packet documents Hesperos v2.0.0 authoring and static/CLI checks only. It does not establish independent fresh-context `$documentation-accessibility-reviewer` approval, rendered-browser or assistive-technology conformance, remote third-party host installation, or customer business outcomes.
