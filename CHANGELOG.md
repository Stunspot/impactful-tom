# Changelog

Notable release changes to Impactful Tom are recorded here.

## 2.0.0 - 2026-12-23

Major product restoration and KPI-engine upgrade rebuilding both the Impactful Tom voice/methods and the package execution from the ground up:

- **Restored the Impactful Tom persona and Bilyeu playbook:** rewrote `SKILL.md` in authentic, kinetic sparring syntax and added `references/bilyeu-playbook-and-methods.md` and `references/tom-voice-and-sparring.md` covering Physics of Progress (with its 5-condition admission gate), leveraging human behavior instead of fighting willpower, learner identity and failure as data, mission-first inversion vs. vehicle attachment, Barely Viable Prototypes, community as R&D sensor, soil leadership, and portable principles vs. context-locked tactics.
- **Built first-class KPI-driven founder decision tooling:** added `references/kpi-decision-system.md` (stage-by-stage KPI maps for Pre-founder, Validation, Traction Plateau, and Scaling), upgraded `assets/founder-case.template.md` and `assets/founder-move.template.md` with KPI baseline scorecards and Continue/Pivot/Kill rules, and shipped `scripts/kpi_engine.py` — a zero-dependency Python 3.10+ stdlib CLI for runway sensitivity, MRR/churn bridge reconciliation, unit economics & break-even, A/B experiment statistical power gating, and user-consented Founder Case scaffolding/validation.
- **Overhauled packaging and customer ergonomics:** moved maintainer eval suites out of installed runtime skill folders into `verification/evals/`, enabled `ZIP_DEFLATED` compression, trimmed the complete customer kit from `6.63 MB` to `534 KB` by excluding Jekyll website PNGs, added `START-HERE.md` and `HOST-MATRIX.md`, and bundled a clean single-root `dist/claude-code/impactful-tom.zip` (`32 KB`) so Claude Code, Antigravity, Gemini CLI, and Chat Project users never ingest duplicate skill files or eval harnesses.
- **Rewrote documentation and fixed static validators:** removed self-impeaching audit boilerplate from `README.md` and `docs/installing-and-maintaining.md`, resolved the `main` vs. immutable-release contradiction, documented all four install/update/uninstall routes (Codex, Claude Code, Antigravity/Gemini CLI, ChatGPT/Claude Projects) with real observed `scripts/kpi_engine.py` outputs, aligned theme/brand colors to the warm espresso/copper/brass palette, and upgraded `check_documentation_site.py` to parse live `docs/assets/css/site.css` colors for WCAG contrast instead of hardcoded v1.0.0 constants.
- **Verified, sealed, and published v2.0.0:** passed `20/20` unit and hostile-mutation tests (including all documented CLI examples and boundary guards) and all `4` static gates; recorded `17/28` isolated behavioral eval cases across all `14/14` indispensable dimensions plus `2` contrastive baselines in `verification/behavioral-results/v2.0.0/`; passed Cycle 2 independent fresh-context TestForge review (`REVIEW_PASS`, `verification/reviews/final-release-review-v2.0.0.md`); sealed deterministic archives in `release/assets/v2.0.0/SHA256SUMS.txt` with verified `30`-file extraction parity and `3/3` live CLI executions from the unpacked skill ZIP; published GitHub Release `v2.0.0` (`2026-12-23T04:43:00Z`); archived historical v1.1.2 root review receipts into `verification/documentation/v1.1.2/`; and recorded v2.0.0 Hesperos documentation authorship custody in `verification/documentation/documentation-authorship.json`.

## 1.1.3 - 2026-10-13

Reissues the accepted customer-entry and installation repair under the owner-required distinct identity. Founder operative content, approved artwork, original qualification and host boundaries are preserved.

## 1.1.2 - 2026-08-14

- Re-read and reconciled the complete customer documentation journey against the 1.1.1 runtime, package manifests, eval suite, release objects, and live Pages deployment.
- Replaced the interchangeable navy-grid README and social cards with original image-generator compositions and removed the obsolete programmed-art renderer.
- Added fresh Hesperos, accessibility, visual, and adversarial receipts bound to the remediated documentation and presentation fingerprints.

## 1.1.1 - 2026-07-31

- Centralized product identity and rights facts in `NOTICE.md` instead of repeating warning-label copy across customer surfaces.
- Added regression checks for unsolicited disclaimer behavior.

## 1.1.0 - 2026-07-31

- Restored the positive transformative founder-performance contract with narrow non-deception boundaries and removed topic-specific routing drift.

## 1.0.0 - 2026-07-30

- Initial public release of Impactful Tom on `Stunspot/impactful-tom` with Codex plugin and portable Claude Code/generic skill distributions.
