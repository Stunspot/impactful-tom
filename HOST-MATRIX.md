# Host Compatibility Matrix — Impactful Tom v2.0.0

Impactful Tom ships one canonical skill architecture with host-specific delivery routes. Every host runs the same Impactful Tom sparring voice, Bilyeu playbook synthesis, and KPI decision framework; hosts with local Python 3.10+ shell access also execute `scripts/kpi_engine.py` deterministically.

| Host | Delivery artifact | Invocation & setup cue | Deterministic `kpi_engine.py` | Portable `founder-case.md` writes | Notes |
| --- | --- | --- | --- | --- | --- |
| **Codex** | Marketplace `Stunspot/impactful-tom` (`plugins/impactful-tom/`), `impactful-tom-v2.0.0-codex-plugin.zip`, or `impactful-tom-v2.0.0-standalone-skill.zip` | `$impactful-tom` (implicit invocation also enabled in `agents/openai.yaml`) | Supported (Python 3.10+ stdlib) | Supported on explicit user path | Includes `.codex-plugin/plugin.json` and `agents/openai.yaml` |
| **Claude Code / Claude Desktop** | `impactful-tom-v2.0.0-claude-code-generic-skill.zip` (or `dist/claude-code/impactful-tom.zip` inside complete kit) → `~/.claude/skills/impactful-tom/` or `.claude/skills/impactful-tom/` | `/impactful-tom`; run `/reload-skills` or start a fresh session if the skills folder was newly created | Supported (Python 3.10+ stdlib) | Supported on explicit user path | Single-root 12-file skill directory with zero maintainer evals |
| **Antigravity / Gemini CLI / generic skill host** | `impactful-tom-v2.0.0-claude-code-generic-skill.zip` (or `dist/claude-code/impactful-tom.zip` inside complete kit) → host skills root | Start a new conversation after placing `impactful-tom/SKILL.md` in the skills root | Supported (Python 3.10+ stdlib) | Supported on explicit user path | Self-contained directory using relative `references/`, `scripts/`, and `assets/` paths |
| **ChatGPT / Claude Projects (chat-only)** | Unzipped 6 Markdown files (`SKILL.md`, `references/*.md`, `assets/*.md`) from `impactful-tom-v2.0.0-claude-code-generic-skill.zip` | Upload only the six Markdown runtime files into Project Knowledge | Formula-only fallback (no shell execution) | Draft in chat, marked **not saved** | Never upload the outer `impactful-tom-v2.0.0.zip` kit or `RELEASE-MANIFEST.json` into chat context |

## Evidence boundary

Keep directly observed v2.0.0 verification strictly separate from unobserved third-party host environments:

- **Observed locally (Windows, Python 3.14.10):** `20/20` deterministic unit and hostile-mutation tests (`verification/tests/`), all `4` static gates (`check_content_boundaries.py`, `check_distribution_topology.py --claude-root dist/claude-code/impactful-tom --require-claude`, `check_release_exclusions.py`, `check_documentation_site.py` with live CSS contrast parsing), `17/28` canonical isolated behavioral eval cases across all `14/14` indispensable dimensions plus `2` contrastive baselines (`verification/behavioral-results/v2.0.0/`), and Cycle 2 independent fresh-context TestForge review (`REVIEW_PASS`, `verification/reviews/final-release-review-v2.0.0.md`).
- **Observed archive sealing & publication (2026-12-23 UTC):** deterministic `ZIP_DEFLATED` archive creation (`release/assets/v2.0.0/SHA256SUMS.txt`), `30/30` file byte/SHA-256 parity against `RELEASE-MANIFEST.json`, native Windows `Expand-Archive` and `3/3` live `scripts/kpi_engine.py` executions straight from the unpacked skill ZIP, live [GitHub Release v2.0.0](https://github.com/Stunspot/impactful-tom/releases/tag/v2.0.0) with all five assets matching local SHA-256 digests, and GitHub Pages built from `main:/docs` with HTTPS enforced.
- **Not observed (separate external boundaries):** live third-party remote Codex marketplace pulls, live Claude Code or ChatGPT/Claude Projects sessions, rendered-browser and assistive-technology screen-reader runs, and multi-model stochastic reliability across arbitrary models or temperatures.

See [Provenance and verification status](https://stunspot.github.io/impactful-tom/evidence/) for full test details and claim limits.
