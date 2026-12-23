# Impactful Tom Data and Privacy

## Package and local CLI boundary

Impactful Tom 2.0.0 is packaged as a local Codex repository plugin and a portable Claude Code, Antigravity, Gemini CLI, and generic skill directory, accompanied by a zero-dependency local Python standard-library CLI (`scripts/kpi_engine.py`). The package includes no account, telemetry, analytics, hosted service, connector, MCP server, hook, or automatic network request. Collaborative Dynamics does not receive founder records, prompts, business data, or generated outputs through Impactful Tom itself.

`scripts/kpi_engine.py` runs strictly locally using Python's standard library for deterministic arithmetic (`runway`, `mrr-bridge`, `unit-economics`, `experiment-gate`) and optional Founder Case management (`case init`, `case validate`). It makes zero network calls, reads only explicit user-specified input paths during `case validate`, and writes to disk only when the user explicitly invokes `case init --output <path>` (refusing to overwrite existing files without `--force` and rejecting existing directory paths).

## What your AI host handles

Data entered while using Impactful Tom is handled by the AI host, model provider, operating system, repository host, and any tools the user chooses to invoke. Their terms, privacy controls, retention rules, and network behavior govern that processing. Users remain responsible for deciding whether those surfaces are appropriate for confidential company, employee, customer, investor, financial, security, or trade-secret information.

## Session-only default and optional Founder Case

Conversation is session-only by default. Impactful Tom creates a portable `founder-case.md` only when the user explicitly asks for continuity and chooses the location. That file remains wherever the user or host places it. The package does not upload, synchronize, enrich, delete, or transmit it by itself.

Users can inspect, correct, export, and delete a Founder Case at any time. If the host cannot write to the chosen location, the honest result is a portable draft marked **not saved**, not an implied durable record.

## Scope of this statement

This statement describes the Impactful Tom 2.0.0 package as built and published. The runtime behavior of any particular AI host remains a separate boundary governed by that host. Any future connector, hosted service, telemetry, analytics, or network-backed edition requires a new privacy review and an updated statement before release.
