---
layout: default
title: Install, update, and uninstall
description: Install, verify, update, and uninstall Impactful Tom v2.0.0 across Codex, Claude Code, Antigravity, Gemini CLI, and Chat Projects.
permalink: /install/
eyebrow: Host setup
---

## Prerequisites

- **Supported AI host:** Codex, Claude Code (or Claude Desktop), Antigravity, Gemini CLI, ChatGPT Projects, Claude Projects, or a generic Markdown skill host.
- **Optional for local deterministic KPI math:** Python 3.10 or newer (standard library only; zero `pip` installs, zero accounts, zero network calls). Chat-only hosts run without Python in formula-only mode.

## Choose your package from Release v2.0.0

Download from the [version 2.0.0 release page](https://github.com/Stunspot/impactful-tom/releases/tag/v2.0.0) (or use the shelf download `Impactful Tom v2.0.0.zip`):

| Release asset | Size | Best for |
| --- | --- | --- |
| `impactful-tom-v2.0.0.zip` | 534 KB | Complete customer kit (`START-HERE.md`, `HOST-MATRIX.md`, `RELEASE-MANIFEST.json`, Codex plugin tree, and nested `dist/claude-code/impactful-tom.zip`) |
| `impactful-tom-v2.0.0-codex-plugin.zip` | 483 KB | Standalone Codex plugin archive (`.codex-plugin/plugin.json`, `assets/`, and `skills/impactful-tom/`) |
| `impactful-tom-v2.0.0-standalone-skill.zip` | 32 KB | Standalone Codex skill folder (`impactful-tom/`, including `agents/openai.yaml`) |
| `impactful-tom-v2.0.0-claude-code-generic-skill.zip` | 32 KB | Single-root `impactful-tom/` skill folder for Claude Code, Antigravity, Gemini CLI, generic skill hosts, and Chat Projects |
| `SHA256SUMS.txt` | 420 B | Optional SHA-256 checksum ledger for GitHub Release archive verification |

> **Verification note:** `RELEASE-MANIFEST.json` inside `impactful-tom-v2.0.0.zip` lists the byte count and SHA-256 of all 30 packaged files. If you downloaded from a shelf without a separate `.zip.sha256` sidecar file, verify files against `RELEASE-MANIFEST.json` rather than blocking installation.

If you also downloaded `SHA256SUMS.txt` from GitHub Releases, you can optionally verify an archive before unpacking:

```powershell
# PowerShell (Windows) — compare the printed hash against SHA256SUMS.txt
Get-FileHash .\impactful-tom-v2.0.0-claude-code-generic-skill.zip -Algorithm SHA256
```

```bash
# macOS / Linux — verify downloaded files listed in SHA256SUMS.txt
sha256sum --ignore-missing -c SHA256SUMS.txt
```

## Codex

### Option A — Repository marketplace

1. Add the public marketplace and install the plugin. Pin `--ref v2.0.0` for immutable release bytes, or omit `--ref v2.0.0` to track `main`:

   ```powershell
   codex plugin marketplace add Stunspot/impactful-tom --ref v2.0.0
   codex plugin add impactful-tom@impactful-tom
   ```

2. Start a new Codex session and verify registration:

   ```powershell
   codex plugin marketplace list
   codex plugin list --marketplace impactful-tom --json
   ```

   **Expected result:** `impactful-tom` appears in the marketplace list and reports version `2.0.0`.
3. Invoke `$impactful-tom` with a live founder decision (implicit invocation is also enabled in `agents/openai.yaml`).

### Option B — Local plugin or skill ZIP

Choose the ZIP that matches how you load local extensions in Codex, then start a fresh Codex session:

- **Standalone skill ZIP (`impactful-tom-v2.0.0-standalone-skill.zip`):** unpack into your local Codex skills root so `SKILL.md` sits directly at `<codex-skills-root>/impactful-tom/SKILL.md` (with `agents/openai.yaml`, `references/`, `scripts/`, and `assets/` alongside it). You can also copy `plugins/impactful-tom/skills/impactful-tom/` from `impactful-tom-v2.0.0.zip`.
- **Standalone plugin ZIP (`impactful-tom-v2.0.0-codex-plugin.zip`):** unpack as a local Codex plugin directory preserving `impactful-tom/.codex-plugin/plugin.json`, `impactful-tom/assets/`, and `impactful-tom/skills/impactful-tom/`, **or** copy its inner `impactful-tom/skills/impactful-tom/` folder into your local Codex skills root so `SKILL.md` sits directly at `<codex-skills-root>/impactful-tom/SKILL.md`.

### Update and uninstall (Codex)

Keep any user-created `founder-case.md` outside the plugin or skill folder before updating or removing.

```powershell
# Update marketplace plugin
codex plugin marketplace upgrade impactful-tom
codex plugin list --marketplace impactful-tom --json

# Uninstall plugin (and optionally remove the marketplace)
codex plugin remove impactful-tom@impactful-tom
codex plugin marketplace remove impactful-tom
```

Start a fresh session after installing, updating, or removing the plugin.

## Claude Code

Use `impactful-tom-v2.0.0-claude-code-generic-skill.zip` from GitHub Releases (or extract `dist/claude-code/impactful-tom.zip` from `impactful-tom-v2.0.0.zip`). It expands to one 12-file `impactful-tom/` directory containing only runtime skill files (zero maintainer eval harnesses):

```text
impactful-tom/
├── SKILL.md
├── package-manifest.yaml
├── ATTRIBUTION.md
├── LICENSE.md
├── NOTICE.md
├── TRADEMARKS.md
├── assets/
│   ├── founder-case.template.md
│   └── founder-move.template.md
├── references/
│   ├── bilyeu-playbook-and-methods.md
│   ├── kpi-decision-system.md
│   └── tom-voice-and-sparring.md
└── scripts/
    └── kpi_engine.py
```

1. Extract the complete `impactful-tom/` folder to your chosen scope:
   - **Personal scope:** `~/.claude/skills/impactful-tom/`
   - **Project scope:** `.claude/skills/impactful-tom/`
2. Confirm `SKILL.md` sits directly at `impactful-tom/SKILL.md` (no double nesting such as `impactful-tom/impactful-tom/SKILL.md`).
3. If the skills folder already existed when your session started, Claude Code discovers `SKILL.md` automatically. If you created the skills directory during the session, run `/reload-skills` or start a fresh session.
4. Confirm invocation with one real founder decision:

   ```text
   /impactful-tom We ship features every week, but retention is flat. Expose the constraint and give us one owned KPI move.
   ```

### Update and uninstall (Claude Code)

- **Update:** confirm any personal `founder-case.md` lives outside the skill directory, replace the entire `impactful-tom/` folder with the new release's single-root folder, and run `/reload-skills` or start a fresh session.
- **Uninstall:** delete `~/.claude/skills/impactful-tom/` or `.claude/skills/impactful-tom/` and start a fresh session.

## Antigravity, Gemini CLI, and generic skill hosts

1. Extract the single-root `impactful-tom/` folder from `impactful-tom-v2.0.0-claude-code-generic-skill.zip` (or `dist/claude-code/impactful-tom.zip` inside `impactful-tom-v2.0.0.zip`, or copy `dist/claude-code/impactful-tom/` from a repo clone).
2. Place the complete 12-file `impactful-tom/` directory inside your host's configured skills root (for example `~/.gemini/config/skills/impactful-tom/`). Confirm `SKILL.md` sits directly inside `impactful-tom/` without double nesting.
3. Start a new conversation so your host indexes the skill.
4. Optionally verify the bundled KPI engine from inside `impactful-tom/`:

   ```bash
   python -B scripts/kpi_engine.py experiment-gate \
     --baseline-rate 0.05 --target-rate 0.08 --daily-traffic 200 --horizon-days 7
   ```

   **Expected result:** exit code `0`, `required_samples_per_arm: 1059`, `required_total_samples: 2118`, `estimated_days_required: 10.6`, and `verdict: UNDERPOWERED_EXTEND_OR_RAISE_MDE`.

### Update and uninstall (Antigravity, Gemini CLI, generic hosts)

- **Update:** store any personal `founder-case.md` outside the skill folder, delete the old `impactful-tom/` skill folder, extract the new release's `impactful-tom/` folder into the same skills root, and start a fresh conversation.
- **Uninstall:** delete the `impactful-tom/` directory from your host's skills root and start a fresh conversation.

## ChatGPT Projects and Claude Projects (chat-only)

1. Unzip `impactful-tom-v2.0.0-claude-code-generic-skill.zip` (or `dist/claude-code/impactful-tom.zip` from the complete kit).
2. Upload **only** these six Markdown runtime files into Project Knowledge:
   - `SKILL.md`
   - `references/bilyeu-playbook-and-methods.md`
   - `references/kpi-decision-system.md`
   - `references/tom-voice-and-sparring.md`
   - `assets/founder-case.template.md`
   - `assets/founder-move.template.md`
3. Do **not** upload `impactful-tom-v2.0.0.zip` directly or include `RELEASE-MANIFEST.json`—keeping only the six runtime Markdown files prevents noisy context.

In chat-only hosts without Python shell execution, Impactful Tom shows exact equations and inputs and labels estimates provisional; optional `founder-case.md` drafts appear in chat marked **not saved**.

### Update and uninstall (ChatGPT Projects and Claude Projects)

- **Update:** remove the six previous Impactful Tom files from Project Knowledge, upload the six files from the new release, and start a fresh chat inside the project.
- **Uninstall:** delete the six Impactful Tom files from Project Knowledge (or delete the Project).

## Verify first success

Start a new conversation and pass one live decision from [Getting started](https://stunspot.github.io/impactful-tom/getting-started/). Confirm that the response:

1. stays locked on your live decision with zero unsolicited legal disclaimers;
2. applies the Impactful Tom sparring lens and separates reported facts, observed calculations, and inferences; and
3. closes with one owned move, a predeclared Continue / Pivot / Kill KPI threshold, a review horizon, and a guardrail KPI.

If the skill does not appear or feels generic, see [Troubleshooting and recovery](https://stunspot.github.io/impactful-tom/troubleshooting/). For detailed test and host-verification boundaries, see [Provenance and verification](https://stunspot.github.io/impactful-tom/evidence/).
