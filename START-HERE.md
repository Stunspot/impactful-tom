# Start Here — Impactful Tom v2.0.0

Choose the route for your AI host and start with one live founder decision.

## 1. Choose your install path

| Host | Exact artifact inside this package | Install target |
| --- | --- | --- |
| **Codex (plugin marketplace)** | `.agents/plugins/marketplace.json` + `plugins/impactful-tom/` | Add marketplace `Stunspot/impactful-tom` and install `impactful-tom@impactful-tom`, or copy `plugins/impactful-tom/skills/impactful-tom/` into your skills folder |
| **Claude Code / Claude Desktop** | `dist/claude-code/impactful-tom.zip` (single-root `impactful-tom/` skill archive) | Extract the `impactful-tom/` folder into `~/.claude/skills/impactful-tom/` (personal) or `.claude/skills/impactful-tom/` (project), preserving `SKILL.md`, `references/`, `scripts/`, `assets/`, and legal files |
| **Antigravity / Gemini CLI / generic skill host** | `dist/claude-code/impactful-tom.zip` | Extract `impactful-tom/` into your host's configured skills directory (e.g., `~/.gemini/config/skills/impactful-tom/`) |
| **ChatGPT / Claude Projects (chat-only)** | `dist/claude-code/impactful-tom.zip` (unzipped `SKILL.md` + `references/` + `assets/`) | Upload `SKILL.md`, the three files in `references/`, and the two templates in `assets/` into Project Knowledge — do not upload `RELEASE-MANIFEST.json` or repo packaging files |

> **Package verification note:** `RELEASE-MANIFEST.json` inside this archive lists the SHA-256 hash and byte count of every packaged file. Do **not** halt installation because no external `.zip.sha256` file is present beside your download; check any separately supplied checksum only if one was provided.

## 2. Check the bundled KPI engine (optional, local-tool hosts)

From inside the installed `impactful-tom/` skill folder (Python 3.10+, zero external dependencies):

```bash
python -B scripts/kpi_engine.py mrr-bridge --start-mrr 40000 --new-mrr 7000 --expansion-mrr 1000 --contraction-mrr 2000 --churned-mrr 5500 --start-logos 40 --new-logos 7 --churned-logos 1
```

## 3. Run your first sparring prompt

Bring one real business decision and the numbers you actually have:

> We're at $40k MRR and flat for six months. We add ~$7k new MRR and $1k expansion each month, lose $2k to contraction and $5.5k to churn, and lose 1 of 40 logos monthly. Sales wants more leads. Spar with me on the real constraint, run the numbers, and give me one Physics-of-Progress move.

See [HOST-MATRIX.md](HOST-MATRIX.md) for host capability differences and [README.md](README.md) for the full method overview.
