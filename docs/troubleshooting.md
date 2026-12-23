---
layout: default
title: Troubleshooting and recovery
description: Recover when Impactful Tom does not appear, sounds generic, fails to run kpi_engine.py, or needs a Founder Case correction.
permalink: /troubleshooting/
eyebrow: Recovery
---

## The plugin or skill does not appear

- **Codex:** run `codex plugin marketplace list` and `codex plugin list --marketplace impactful-tom --json`, then start a new session.
- **Claude Code / Antigravity / generic hosts:** verify that `SKILL.md` sits directly at `<skills-root>/impactful-tom/SKILL.md` (not double-nested as `impactful-tom/impactful-tom/SKILL.md`) and that `references/`, `scripts/`, and `assets/` were copied alongside it. In Claude Code, run `/reload-skills` or start a fresh session if you created the skills directory after the session began.

## The response feels generic or drops the Impactful Tom edge

Start a fresh session and bring **one concrete decision with real numbers** (rather than "give me startup advice"). If the model slips into generic coaching, push back directly: *"Drop the generic checklist. Apply the Bilyeu lens, follow the incentives, check the governing KPI, and give me one Physics-of-Progress move with a Continue/Pivot/Kill threshold."*

## `scripts/kpi_engine.py` does not run

- Check Python version (`python --version`; requires Python 3.10+ stdlib, zero pip packages).
- Make sure you pass a valid subcommand (`runway`, `mrr-bridge`, `unit-economics`, `experiment-gate`, or `case init|validate`) and positive rates/denominators where required (proportions for `experiment-gate` are decimals between `0` and `1`, e.g., `0.05` for 5%).
- In chat-only hosts (ChatGPT / Claude Projects) without shell execution, `kpi_engine.py` cannot execute—ask Impactful Tom to show the explicit equations and inputs step by step instead.

## Chat Project context feels noisy

Confirm you uploaded only `SKILL.md`, `references/*.md`, and `assets/*.md` from `dist/claude-code/impactful-tom.zip`—not the outer complete-kit ZIP or `RELEASE-MANIFEST.json`.

## A Founder Case was not saved or needs correction

Impactful Tom defaults to session-only. A file is written only after you explicitly ask for persistence and specify a writable path. Verify the file was actually written before relying on it, and ask directly to revise any working inference you disagree with.

## Reporting an issue

Include your host and version, exact install path or command, Python version (if CLI-related), a sanitized prompt, and the observed output. Use [Support](https://github.com/Stunspot/impactful-tom/blob/main/SUPPORT.md) for ordinary issues and [Security](https://github.com/Stunspot/impactful-tom/blob/main/SECURITY.md) for sensitive reports.
