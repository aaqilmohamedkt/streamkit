# Security Policy

## Supported versions

The latest release on `main` (currently `0.1.x`) gets security fixes.

## Reporting a vulnerability

Please do **not** open a public issue for security problems.

Use GitHub's private vulnerability reporting:
<https://github.com/saftman/streamkit/security/advisories/new>

Include:

- what the problem is and which version or commit you tested,
- steps to reproduce it,
- what an attacker could do.

Do not include real stream keys, passwords or tokens. Mask them like `streamkit mask` does.

You get an answer as soon as possible, usually within a week. If the report is valid, the fix and an advisory are published together.

## Scope and good to know

- `streamkit` is a local tool. `streamkit dashboard` listens on `127.0.0.1` by default. If you pass `--host 0.0.0.0`, anyone who can reach that port can open the dashboard; do not do that on networks you do not trust.
- Stream keys typed into the dashboard are stored only in the browser's `localStorage`. They are not sent to the server.
- `mask_ingest` is a best-effort helper to keep keys out of logs. It is not a security boundary: treat masked URLs as sensitive anyway and never commit real keys.
- Parsing, masking, presets and the watchdog never open a network connection. The only server is the dashboard, which serves the bundled static files and the shutdown endpoint.
