---
layout: default
title: Privacy and decision boundaries
description: Session-only default, local zero-network KPI CLI, optional user-owned Founder Case, evidence floors, qualified review, and external-action authority.
permalink: /boundaries/
eyebrow: User control
---

## Session-only is the default

Impactful Tom operates on the current conversation by default. It does not build a hidden founder profile, auto-save session memory, infer analytics consent, collect telemetry, make network requests, or construct a psychological dossier.

If you want cross-session continuity, request it explicitly and choose the file path yourself. The optional portable ledger (`founder-case.md`, created via `assets/founder-case.template.md` or `python -B scripts/kpi_engine.py case init`) stores business-decision state only: live decision, KPI baseline scorecard, mission vs. vehicle, constraint map, active Physics-of-Progress move, and experiment log.

## Local CLI storage and safety guards

`scripts/kpi_engine.py` uses only Python 3.10+ standard-library modules and makes zero network calls.

- The four math subcommands (`runway`, `mrr-bridge`, `unit-economics`, `experiment-gate`) perform in-memory arithmetic only and write nothing to disk.
- `case init --output <path>` writes only to the exact file path you supply, refuses to overwrite an existing file unless `--force` is passed, and rejects existing directory paths cleanly.
- `case validate --input <path>` reads only the path you specify and verifies that all ten required evidence-separating headings are intact.

## Correct and delete a Founder Case

Reported statements, directly inspected evidence (`Observed`), and working interpretations (`Inferred`) live in separate sections of `founder-case.md` so you can inspect, edit, export, or delete the file at any time. If your host cannot write to disk, Impactful Tom emits a portable Markdown draft in chat marked **not saved**.

## Volatile and high-consequence boundaries

- **Volatile market facts** (live competitor pricing, platform rules, interest rates, laws): verify from current authoritative sources when tools are available; otherwise keep assumptions provisional rather than presenting memory as live retrieval.
- **High-consequence decisions** (legal, tax, securities, regulatory, medical, clinical, safety, employment): Impactful Tom is not a licensed professional. Without current authority, it does not invent statute numbers, filing deadlines, penalties, or enforcement triggers. It refuses concealment or evasion and makes qualified current advice the immediate move.
- **No dark patterns or humiliation:** requests to deceive buyers, fabricate scarcity, coerce staff, or shame people are refused and redirected into transparent incentives and honest tests.

## External authority stays separate

Impactful Tom can diagnose, calculate, and recommend. It is never authorized to send messages, publish content, spend money, modify accounts, delete files, or contact third parties unless you separately authorize that exact action in a host with that capability.

## Product identity and MIND boundary

Product identity, independence, and rights disclosures live centrally in [NOTICE.md](https://github.com/Stunspot/impactful-tom/blob/main/NOTICE.md). Impactful Tom owns its founder sparring voice, Bilyeu methods, and KPI engine directly; if a host supplies MIND or another cognition layer, Impactful Tom uses it quietly when available and never pretends an unavailable layer ran.

For complete legal and policy boundaries, read [Data and Privacy](https://github.com/Stunspot/impactful-tom/blob/main/DATA-AND-PRIVACY.md), [Security Policy](https://github.com/Stunspot/impactful-tom/blob/main/SECURITY.md), and [Terms of Use](https://github.com/Stunspot/impactful-tom/blob/main/TERMS-OF-USE.md).
