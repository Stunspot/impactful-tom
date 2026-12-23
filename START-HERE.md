# Start Here — Impactful Tom v2.0.0

Choose the route for your AI host, confirm installation, and start with one live founder decision.

## Prerequisites

- A supported AI host: Codex, Claude Code, Antigravity, Gemini CLI, ChatGPT Projects, Claude Projects, or a generic Markdown skill host.
- **Optional for local deterministic math:** Python 3.10 or newer (standard library only; zero `pip` packages and zero network calls). Chat-only hosts work without Python by using formula-only output.

## 1. Choose your install path

| Host | Exact v2.0.0 artifact | Install target |
| --- | --- | --- |
| **Codex (plugin marketplace or ZIP)** | Marketplace `Stunspot/impactful-tom` (`plugins/impactful-tom/`), or `impactful-tom-v2.0.0-codex-plugin.zip` / `impactful-tom-v2.0.0-standalone-skill.zip` | Add marketplace `Stunspot/impactful-tom` and install `impactful-tom@impactful-tom`; or unpack `impactful-tom-v2.0.0-standalone-skill.zip` directly to `<codex-skills-root>/impactful-tom/`; or unpack `impactful-tom-v2.0.0-codex-plugin.zip` as a local plugin preserving `impactful-tom/.codex-plugin/plugin.json` and `impactful-tom/skills/impactful-tom/` (or copy its inner `impactful-tom/skills/impactful-tom/` folder into `<codex-skills-root>/impactful-tom/`) |
| **Claude Code / Claude Desktop** | `impactful-tom-v2.0.0-claude-code-generic-skill.zip` from GitHub Releases, `dist/claude-code/impactful-tom.zip` inside `impactful-tom-v2.0.0.zip`, or `dist/claude-code/impactful-tom/` in a repo clone | Place one top-level `impactful-tom/` directory at `~/.claude/skills/impactful-tom/` (personal) or `.claude/skills/impactful-tom/` (project), preserving `SKILL.md`, `references/`, `scripts/`, `assets/`, and legal files |
| **Antigravity / Gemini CLI / generic skill host** | `impactful-tom-v2.0.0-claude-code-generic-skill.zip` (or `dist/claude-code/impactful-tom.zip` inside the complete kit) | Extract one top-level `impactful-tom/` folder into your host's configured skills directory (for example `~/.gemini/config/skills/impactful-tom/`) and start a new conversation |
| **ChatGPT / Claude Projects (chat-only)** | Unzipped `impactful-tom-v2.0.0-claude-code-generic-skill.zip` (or `dist/claude-code/impactful-tom.zip` inside the complete kit) | Upload **only** `SKILL.md`, the three files in `references/`, and the two templates in `assets/` into Project Knowledge—do not upload the outer kit ZIP or `RELEASE-MANIFEST.json` |

> **Package verification note:** Inside the complete kit (`impactful-tom-v2.0.0.zip`), `RELEASE-MANIFEST.json` lists the SHA-256 hash and byte count of all 30 packaged files. On the [GitHub v2.0.0 release page](https://github.com/Stunspot/impactful-tom/releases/tag/v2.0.0), `SHA256SUMS.txt` lists archive checksums. Do **not** halt installation solely because no separate `.zip.sha256` sidecar file accompanied a shelf download.

## 2. Check the bundled KPI engine (optional, local-tool hosts)

From inside your installed `impactful-tom/` skill folder (or from a repository checkout, prefix the script path with `plugins/impactful-tom/skills/impactful-tom/`):

```bash
python -B scripts/kpi_engine.py mrr-bridge \
  --start-mrr 40000 --new-mrr 7000 --expansion-mrr 1000 \
  --contraction-mrr 2000 --churned-mrr 5500 \
  --start-logos 40 --new-logos 7 --churned-logos 1
```

**Expected result:** exit code `0`, `ending_mrr: 40500.0`, `gross_revenue_churn_pct: 18.75`, `net_revenue_retention_pct: 83.75`, `logo_churn_pct: 2.5`, `churned_logo_arpa: 5500.0`, plus two diagnostic signals (`Whale churn divergence` and `Leaky bucket`). Add `--json` for structured output.

## 3. Run your first sparring prompt

Start a fresh session and bring one real decision with the numbers you actually have:

> We're at $40k MRR and flat for six months. We add ~$7k new MRR and $1k expansion each month, lose $2k to contraction and $5.5k to churn, and lose 1 of 40 logos monthly. Sales wants more leads. Spar with me on the real constraint, run the numbers, and give me one Physics-of-Progress move.

**How to tell it worked:** the response stays locked on your decision with zero unsolicited legal disclaimers, reconciles logo churn against revenue churn (catching whale-account loss), separates reported inputs from inferences, and ends with one owned move, a predeclared Continue / Pivot / Kill KPI threshold, a review clock, and a guardrail KPI.

## Next guides

- [Host compatibility matrix](HOST-MATRIX.md) — capability differences and verified evidence boundaries by host
- [Full README](README.md) — method overview and quick CLI reference
- [Install, update, and uninstall](https://stunspot.github.io/impactful-tom/install/) — full step-by-step procedures for all four routes
- [Troubleshooting and recovery](https://stunspot.github.io/impactful-tom/troubleshooting/) — fix missing skills, CLI errors, noisy chat projects, or case edits
- [Public documentation site](https://stunspot.github.io/impactful-tom/) — browsable guide set
