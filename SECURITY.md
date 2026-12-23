# Impactful Tom Security Policy

## Report a vulnerability privately

Do not disclose a suspected vulnerability, credential, private business record, personal information, or exploit detail in a public issue.

Use [GitHub private vulnerability reporting](https://github.com/Stunspot/impactful-tom/security/advisories/new) when available.

If that route is unavailable, contact [Collaborative Dynamics](https://collaborative-dynamics.com) and identify the message as an Impactful Tom security report. Include the affected version, host, reproduction conditions, impact, and a safe way to validate the report. Do not include real secrets or unnecessary customer data.

## Supported release

Security corrections are assessed against the latest public release available at the time of the report. Include the exact Impactful Tom version in your report; an older version may be asked to reproduce on the latest public release before a fix is evaluated.

## Package boundary

The Impactful Tom 2.0.0 package contains no hosted service, account, connector, MCP server, hook, telemetry, analytics, or automatic network request. Its bundled local calculator (`scripts/kpi_engine.py`) uses only the Python standard library, performs no network I/O, reads only an explicit `--input` path during `case validate`, and writes to disk solely at an explicitly supplied `--output` file path during `case init` (refusing existing directories and never overwriting existing files without `--force`). The AI host, model provider, operating system, repository host, and user-selected tools remain separate security boundaries with their own policies and update duties.
