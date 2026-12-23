---
layout: default
title: Install, update, and uninstall
description: Install Impactful Tom v2.0.0 cleanly on Codex, Claude Code, Antigravity, Gemini CLI, or Chat Projects.
permalink: /install/
eyebrow: Host setup
---

## Choose your package from Release v2.0.0

Download from the [version 2.0.0 release page](https://github.com/Stunspot/impactful-tom/releases/tag/v2.0.0) (or use the shelf download `Impactful Tom v2.0.0.zip`):

- **`impactful-tom-v2.0.0.zip`** — complete customer kit (`START-HERE.md`, `HOST-MATRIX.md`, Codex plugin tree, and nested single-root `dist/claude-code/impactful-tom.zip`).
- **`impactful-tom-v2.0.0-codex-plugin.zip`** — standalone Codex plugin archive.
- **`impactful-tom-v2.0.0-standalone-skill.zip`** — standalone Codex skill directory (`impactful-tom/`, including `agents/openai.yaml`).
- **`impactful-tom-v2.0.0-claude-code-generic-skill.zip`** — single-root `impactful-tom/` skill archive for Claude Code, Antigravity, Gemini CLI, and generic skill hosts.
- **`SHA256SUMS.txt`** — optional checksum ledger for GitHub Release verification.

> **Verification note:** `RELEASE-MANIFEST.json` inside the complete kit binds every packaged file by byte count and SHA-256. If you downloaded from a shelf or Discord without a separate `.sha256` file beside the ZIP, verify against `RELEASE-MANIFEST.json` rather than blocking installation.

## Codex

### Option A — Repository marketplace

Add the public marketplace and install the plugin (pin to the `v2.0.0` release tag for immutable bytes, or track `main` for updates):

```powershell
codex plugin marketplace add Stunspot/impactful-tom --ref v2.0.0
codex plugin add impactful-tom@impactful-tom
```

Start a new Codex session and inspect what Codex registered:

```powershell
codex plugin marketplace list
codex plugin list --marketplace impactful-tom --json
```

### Option B — Local skill copy from release ZIP

Unpack `impactful-tom-v2.0.0-standalone-skill.zip` (or copy `plugins/impactful-tom/skills/impactful-tom/` from the complete kit) into your local Codex skills directory so `SKILL.md` sits directly inside `impactful-tom/`.

### Update & uninstall (Codex)

```powershell
# Update marketplace
codex plugin marketplace upgrade impactful-tom
codex plugin list --marketplace impactful-tom --json

# Uninstall plugin (and optionally the marketplace)
codex plugin remove impactful-tom@impactful-tom
codex plugin marketplace remove impactful-tom
```

Start a fresh session after installing, updating, or removing a plugin.

## Claude Code

Use `impactful-tom-v2.0.0-claude-code-generic-skill.zip` (or extract `dist/claude-code/impactful-tom.zip` from the complete kit). It expands to one top-level `impactful-tom/` directory containing only runtime skill files (no maintainer eval harnesses):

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

1. Copy the complete `impactful-tom/` folder to:
   - **Personal scope:** `~/.claude/skills/impactful-tom/`
   - **Project scope:** `.claude/skills/impactful-tom/`
   Verify there is no double nesting (`impactful-tom/impactful-tom/SKILL.md`).
2. If the skills folder already existed when your session started, Claude Code picks up `SKILL.md` automatically. If you created the skills directory during the session, run `/reload-skills` or start a fresh session.
3. Invoke directly with a real founder decision:
   ```text
   /impactful-tom We ship features every week, but retention is flat. Expose the constraint and give us one owned KPI move.
   ```

To **update**, keep any personal `founder-case.md` outside the skill folder, replace the entire `impactful-tom/` directory cleanly, and start a fresh session. To **uninstall**, delete the `impactful-tom/` directory at the scope you installed.

## Antigravity, Gemini CLI, and generic skill hosts

1. Extract the single-root `impactful-tom/` folder from `impactful-tom-v2.0.0-claude-code-generic-skill.zip` (or `dist/claude-code/impactful-tom.zip` inside the complete kit).
2. Place the complete `impactful-tom/` directory inside your host's configured skills root (for example `~/.gemini/config/skills/impactful-tom/`).
3. Start a new conversation so the skill is discovered, and optionally verify the bundled CLI runs cleanly:
   ```bash
   python -B scripts/kpi_engine.py experiment-gate --baseline-rate 0.05 --target-rate 0.08 --daily-traffic 200 --horizon-days 7
   ```

## ChatGPT Projects and Claude Projects (chat-only)

1. Unzip `dist/claude-code/impactful-tom.zip` (or `impactful-tom-v2.0.0-claude-code-generic-skill.zip`).
2. Upload **only** `SKILL.md`, the three files in `references/`, and the two templates in `assets/` into your Project Knowledge base.
3. Do **not** upload the outer complete-kit ZIP or `RELEASE-MANIFEST.json` directly into Chat knowledge—unpacking the single-root skill archive keeps your context window focused strictly on Impactful Tom.

In chat-only hosts without Python execution, Impactful Tom shows exact formulas and marks estimates provisional instead of invoking `scripts/kpi_engine.py`.

## Verify first success

Start a new conversation and pass one live decision from [Getting started]({{ '/getting-started/' | relative_url }}). Confirm that the response stays on your decision, brings authentic Impactful Tom sparring pressure without unsolicited legal disclaimers, separates reported facts from inferences, and ends with an owned KPI move.

If the skill does not appear or feels generic, see [Troubleshooting and recovery]({{ '/troubleshooting/' | relative_url }}). For detailed test and host-verification boundaries, see [Provenance and verification]({{ '/evidence/' | relative_url }}).
