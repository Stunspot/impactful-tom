# Host Compatibility Matrix — Impactful Tom v2.0.0

Impactful Tom ships one canonical skill architecture with host-specific delivery routes. Every host runs the same Impactful Tom sparring method, Bilyeu playbook synthesis, and KPI decision framework; hosts with Python shell access also run `scripts/kpi_engine.py` deterministically.

| Host | Delivery object | Deterministic `kpi_engine.py` | Portable `founder-case.md` writes | Notes |
| --- | --- | --- | --- | --- |
| **Codex** | `.agents/plugins/marketplace.json` + `plugins/impactful-tom/` (or standalone `impactful-tom` skill folder) | Supported (Python 3.10+ stdlib) | Supported on explicit user path | Includes `agents/openai.yaml` metadata and Codex plugin manifest |
| **Claude Code** | `dist/claude-code/impactful-tom.zip` → `~/.claude/skills/impactful-tom/` or `.claude/skills/impactful-tom/` | Supported (Python 3.10+ stdlib) | Supported on explicit user path | Invoke via `/impactful-tom`; run `/reload-skills` or start a fresh session if the skills directory was newly created |
| **Antigravity / Gemini CLI** | `dist/claude-code/impactful-tom.zip` → host skills directory | Supported (Python 3.10+ stdlib) | Supported on explicit user path | Self-contained directory with relative `references/`, `scripts/`, and `assets/` paths |
| **ChatGPT / Claude Projects** | `SKILL.md` + `references/*.md` + `assets/*.md` from `dist/claude-code/impactful-tom.zip` | Formula-only fallback (no shell execution) | Draft in chat, marked **not saved** | Do not drop the outer complete kit ZIP into chat context; upload only the unpacked skill files |

## Evidence boundary

- **Pre-seal verification (observed on Windows Python 3.14):** unit tests for `scripts/kpi_engine.py`, static content/topology/exclusion/documentation gates (including live `site.css` WCAG contrast checks), and isolated behavioral/contrastive evaluations recorded in `verification/behavioral-results/v2.0.0/`.
- **Release-seal & post-push gates (separate from source checks):** deterministic archive packaging (`development/build_release_v2_0_0.py`), extracted-archive round-trip execution, and public GitHub release/Pages readback are completed only after independent review passes.
- **Unobserved external host layers:** live third-party remote Codex marketplace pulls, live Claude Code sessions, and assistive-technology screen-reader runs remain separate until directly observed on those hosts.
