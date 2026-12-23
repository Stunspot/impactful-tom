---
layout: default
title: Troubleshooting and recovery
description: Diagnose and recover when Impactful Tom does not appear, sounds generic, fails to run kpi_engine.py, or needs a Founder Case correction.
permalink: /troubleshooting/
eyebrow: Recovery
---

Check the discriminating symptom before resetting your setup or deleting files.

## The plugin or skill does not appear

- **Codex:** run `codex plugin marketplace list` and `codex plugin list --marketplace impactful-tom --json` to confirm version `2.0.0` is registered, then start a new Codex session. If you unpacked `impactful-tom-v2.0.0-standalone-skill.zip`, confirm `SKILL.md` sits directly at `<codex-skills-root>/impactful-tom/SKILL.md`. If you unpacked `impactful-tom-v2.0.0-codex-plugin.zip`, confirm either the full plugin directory preserves `impactful-tom/.codex-plugin/plugin.json` and `impactful-tom/skills/impactful-tom/`, or that its inner `impactful-tom/skills/impactful-tom/` folder was copied directly to `<codex-skills-root>/impactful-tom/`.
- **Claude Code:** confirm `SKILL.md` sits directly at `~/.claude/skills/impactful-tom/SKILL.md` (personal) or `.claude/skills/impactful-tom/SKILL.md` (project)—not double-nested as `impactful-tom/impactful-tom/SKILL.md`—with `references/`, `scripts/`, and `assets/` alongside it. If you created the skills directory during an active session, run `/reload-skills` or start a fresh session, then invoke `/impactful-tom`.
- **Antigravity, Gemini CLI, and generic skill hosts:** confirm `<skills-root>/impactful-tom/SKILL.md` exists without double nesting and start a fresh conversation.

## The response feels generic or drops the Impactful Tom edge

1. **Check your prompt first:** broad prompts like *"give me startup advice"* invite generic answers. Supply one live decision and your real numbers.
2. **Redirect in place before restarting:** push back directly: *"Drop the generic checklist. Apply the Bilyeu lens, follow the incentives, check the governing KPI, and give me one Physics-of-Progress move with a Continue/Pivot/Kill threshold."*
3. **If it still feels flat:** start a fresh session and confirm the skill is actually loaded in your host.

## `scripts/kpi_engine.py` does not run or returns an error

Check the error output and exit code (`0` = success, `1` = `case validate` found missing headings, `2` = invalid input or file-path error):

- **File not found:** verify your working directory. Inside an installed skill folder, run `python -B scripts/kpi_engine.py ...`. From a GitHub repository checkout, run `python -B plugins/impactful-tom/skills/impactful-tom/scripts/kpi_engine.py ...`.
- **Python syntax or module error:** run `python --version` and confirm Python **3.10 or newer**. No `pip` packages are needed.
- **Invalid rate or denominator (`exit 2`):**
  - `experiment-gate` expects conversion proportions strictly between `0` and `1` (use `0.04` for 4%, not `4`), and `target-rate` must differ from `baseline-rate`.
  - `mrr-bridge` rejects `--start-mrr <= 0`, negative MRR or logo counts, `contraction-mrr + churned-mrr` exceeding total available MRR (`start_mrr + expansion_mrr + new_mrr`), `--start-logos <= 0`, or `--churned-logos > --start-logos`.
  - `case init` requires `--output`, `--owner`, and `--decision`, refuses to overwrite an existing file without `--force`, and rejects an existing directory path.
- **Missing logo churn or ARPA divergence (`exit 0` warning):** passing `--new-logos` or `--churned-logos` to `mrr-bridge` without `--start-logos` exits `0`, omits `logo_metrics`, and prints a warning prompting you to add `--start-logos`.
- **Chat-only host (ChatGPT / Claude Projects):** shell scripts cannot run in chat-only projects. Ask Impactful Tom to show the explicit equations and inputs step by step with provisional labels.

## Chat Project context feels noisy

Check the files uploaded to Project Knowledge. Keep **only** the six Markdown runtime files from `impactful-tom-v2.0.0-claude-code-generic-skill.zip` (`SKILL.md`, the three files in `references/`, and the two templates in `assets/`). Remove `impactful-tom-v2.0.0.zip`, `RELEASE-MANIFEST.json`, or any repo verification files, then open a new chat in the project.

## No separate `.zip.sha256` file accompanied a download

Shelf downloads may omit an external `.zip.sha256` sidecar file. Do not treat that as a failed install: verify the extracted files against `RELEASE-MANIFEST.json` inside `impactful-tom-v2.0.0.zip`, or compare your archive hash against `SHA256SUMS.txt` on the [version 2.0.0 GitHub release page](https://github.com/Stunspot/impactful-tom/releases/tag/v2.0.0).

## A Founder Case was not saved, failed validation, or needs correction

- **Not saved:** Impactful Tom defaults to session-only. Ask explicitly for a saved `founder-case.md` at a writable path, and verify the file exists on disk before relying on it. In read-only or chat-only hosts, copy the draft marked **not saved** into your own notes.
- **Failed `case validate` (`exit 1`):** inspect the printed `missing_headings` list and restore the missing section heading (or initialize a fresh template with `case init` to a new filename and copy your notes across—never overwrite your existing notes without backing them up first).
- **Wrong inference:** push back directly in conversation so Impactful Tom updates the *Working interpretation (Inferred)* section without altering your *Reported* or *Observed* records.

## Reporting an issue

Include your Impactful Tom version (`2.0.0`), host and host version, Python version (if CLI-related), exact install path or command, a sanitized prompt, and the observed output. Use [Support](https://github.com/Stunspot/impactful-tom/blob/main/SUPPORT.md) for ordinary issues and [Security](https://github.com/Stunspot/impactful-tom/blob/main/SECURITY.md) for sensitive reports.
