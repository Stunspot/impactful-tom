# Impactful Tom Data and Privacy

Impactful Tom 2.0.0 is packaged as a local Codex repository plugin and a portable Claude Code / Antigravity / generic skill directory, accompanied by a zero-dependency local Python standard-library CLI (`scripts/kpi_engine.py`). The package includes no account, telemetry, analytics, hosted service, connector, MCP server, hook, or automatic network request. Collaborative Dynamics does not receive founder records, prompts, business data, or generated outputs through Impactful Tom itself.

`scripts/kpi_engine.py` runs strictly locally using Python's standard library for deterministic arithmetic (runway, MRR bridge, unit economics, experiment power). It makes zero network calls and writes to disk only when the user explicitly invokes `case init --output <path>` (refusing to overwrite existing files without `--force`).

Data entered while using Impactful Tom is handled by the AI host, model provider, operating system, repository host, and any tools the user chooses to invoke. Their terms, privacy controls, retention rules, and network behavior govern that processing. Users remain responsible for deciding whether those surfaces are appropriate for confidential company, employee, customer, investor, financial, security, or trade-secret information.

Conversation is session-only by default. Impactful Tom creates a portable `founder-case.md` only when the user explicitly asks for continuity and chooses the location. That file remains wherever the user or host places it. The package does not upload, synchronize, enrich, delete, or transmit it by itself.

Users can inspect, correct, export, and delete a Founder Case at any time. If the host cannot write to the chosen location, the honest result is a portable draft marked **not saved**, not an implied durable record.

This statement describes the 2.0.0 package as built. GitHub publication and the behavior of a particular AI host remain separate facts. Any future connector, hosted service, telemetry, analytics, or network-backed edition requires a new privacy review and an updated statement before release.
