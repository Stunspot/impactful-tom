# Impactful Tom v2.0.0

**Impactful Tom v2.0.0** is a full product restoration and KPI-engine rebuild that delivers both halves of the Augment's purpose: real access to the wisdom, perspectives, and methods associated with Tom Bilyeu through an authentic founder-sparring persona, paired with structured KPI-driven founder decision-making and deterministic local math tooling.

## What's new in v2.0.0

- **Restored Impactful Tom voice & Bilyeu playbook synthesis:**
  - Rewrote `SKILL.md` in crisp, kinetic sparring syntax and added `references/bilyeu-playbook-and-methods.md` and `references/tom-voice-and-sparring.md`.
  - Covers the **Physics of Progress** (with its 5-condition admission gate), **leveraging human behavior instead of fighting willpower**, **learner identity & failure as the richest data stream**, **mission-first inversion vs. vehicle attachment**, **Barely Viable Prototypes**, **community as R&D sensor**, **soil leadership**, and **portable principles vs. context-locked tactics**.
- **KPI-driven founder decision system & deterministic CLI (`scripts/kpi_engine.py`):**
  - Added stage-by-stage KPI maps (`references/kpi-decision-system.md` for Pre-founder, Validation, Traction Plateau, and Scaling) and upgraded `assets/founder-case.template.md` and `assets/founder-move.template.md` with KPI baseline scorecards and Continue/Pivot/Kill rules.
  - Bundled `scripts/kpi_engine.py` (Python 3.10+ stdlib, zero external dependencies, zero network calls) for `runway`, `mrr-bridge` (exposing logo-vs-revenue whale-churn divergence), `unit-economics`, `experiment-gate` (statistical power check before running A/B theater), and user-consented `case init|validate`.
- **92% smaller, cleaner packaging (`534 KB` vs. `6.63 MB`):**
  - Moved maintainer `evals/` out of installed runtime skill folders into `verification/evals/`.
  - Switched to `ZIP_DEFLATED`, removed 5+ MB of Jekyll website PNGs from customer install kits, added `START-HERE.md` and `HOST-MATRIX.md`, and nested a clean single-root `dist/claude-code/impactful-tom.zip` so Claude Code, Antigravity, Gemini CLI, and Chat Project users never ingest duplicate files or eval harnesses.
- **Unified visual identity & founder-first docs:**
  - Unified the plugin mark, favicons, brand/theme colors, CSS tokens, and 16:9 shelf cover around the warm dark-walnut, forged-brass, and burnished-copper workbench identity.
  - Rewrote `README.md` and `docs/` for founders across Codex, Claude Code, Antigravity/Gemini CLI, and Chat Projects, and upgraded `check_documentation_site.py` to compute WCAG AA contrast directly from live `docs/assets/css/site.css`.

## Release assets

- `impactful-tom-v2.0.0.zip` — Complete customer kit (`START-HERE.md`, `HOST-MATRIX.md`, Codex plugin tree, and nested single-root `dist/claude-code/impactful-tom.zip`).
- `impactful-tom-v2.0.0-codex-plugin.zip` — Standalone Codex plugin archive.
- `impactful-tom-v2.0.0-standalone-skill.zip` — Standalone Codex skill folder (`impactful-tom/`, including `agents/openai.yaml`).
- `impactful-tom-v2.0.0-claude-code-generic-skill.zip` — Single-root `impactful-tom/` skill archive for Claude Code, Antigravity, Gemini CLI, and Chat Projects.
- `SHA256SUMS.txt` — SHA-256 checksum ledger for all four archives.

## Verification summary

- **Deterministic tests & static gates:** 20/20 unit & hostile-mutation tests (including all 14 documented CLI examples and live `site.css` contrast checks) and all 4 static gates passed.
- **Behavioral & contrastive verification:** 17/28 canonical eval cases across all 14 indispensable dimensions (with verbatim raw transcripts and live `kpi_engine.py` outputs in `verification/behavioral-results/v2.0.0/`) plus 2 unaugmented contrastive baselines.
- **Independent review & round-trip:** Cycle 2 independent fresh-context TestForge review returned `REVIEW_PASS`; post-seal extraction verified all 30 files in `RELEASE-MANIFEST.json`, native Windows `Expand-Archive`, and live `kpi_engine.py` execution straight from the unpacked archive.
- **Boundaries:** Live remote third-party host installation (remote Codex marketplace pull, live Claude Code session) and multi-model stochastic reliability remain separate from local verification.
