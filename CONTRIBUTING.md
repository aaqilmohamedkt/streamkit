# Contributing to streamkit

Thanks for helping! Contributions of every size are welcome: bug fixes, tests, docs, new ingest formats, OBS helpers and dashboard improvements.

## Good places to start

- [Open `good first issue`s](https://github.com/saftman/streamkit/labels/good%20first%20issue) are small, self-contained and have clear acceptance criteria.
- [Open `help wanted` issues](https://github.com/saftman/streamkit/labels/help%20wanted) are bigger features where maintainer feedback is available.
- Issues labelled **`documentation`** need no Python knowledge.

Comment on an issue before you start so nobody does the same work twice. If an issue is unclear, ask in the issue.

## Development setup

```bash
git clone https://github.com/saftman/streamkit.git
cd streamkit
python -m pip install -e .
python -m unittest discover -s tests -v
```

Requirements: Python 3.9 or newer. The runtime has **no third-party dependencies** (standard library only). Do not add dependencies unless an issue explicitly asks for it.

Run the local dashboard:

```bash
python -m streamkit dashboard --port 8765
# open http://127.0.0.1:8765/
```

## Project layout

| Path | Purpose |
|---|---|
| `streamkit/ingest.py` | Parse and mask RTMP(S)/SRT/SRTLA ingest URLs |
| `streamkit/presets.py` | Bitrate presets and ingest ceiling checks |
| `streamkit/obs.py` | obs-websocket 5 Identify payloads and BRB scene collections |
| `streamkit/watchdog.py` | Stream-drop state machine |
| `streamkit/server.py` | Local stdlib HTTP server for the dashboard |
| `streamkit/web/` | Dashboard HTML, CSS and JavaScript (no build step) |
| `streamkit/cli.py` | `streamkit` command line entry point |
| `tests/` | `unittest` tests |

## Making a change

1. Fork the repository and create a branch: `git checkout -b fix/short-description`.
2. Keep the change small and focused on one issue.
3. Add or update tests for behaviour changes (`tests/test_streamkit.py`). Bug fixes should include a regression test that fails before the fix.
4. Run the checks locally:

```bash
python -m unittest discover -s tests -v
node --check streamkit/web/app.js   # only if you changed JavaScript
```

If you change packaging or add files to `streamkit/web/`, check that a built wheel still contains them:

```bash
python -m pip wheel --no-deps -w dist .
python -m zipfile -l dist/streamkit-*.whl | grep streamkit/web/
```

5. Commit with a clear message, for example `fix: mask URL credentials in mask_ingest` or `feat: add vertical bitrate presets`.
6. Open a pull request against `main`, link the issue (`Fixes #12`) and describe what you changed and how you tested it.

## Style

- Python: PEP 8, type hints where they help, `from __future__ import annotations`, no runtime dependencies.
- Keep error messages useful: raise `ValueError` with the bad value for invalid input.
- Dashboard: plain HTML/CSS/JS, no frameworks, no CDN links, works offline. Escape user text before inserting it into `innerHTML`.
- Do not include secrets or real stream keys in tests, screenshots or issues. Report security problems privately as described in [SECURITY.md](SECURITY.md).

## Reviews and labels

A maintainer usually responds within a few days. Labels:

- `good first issue` – small, well-scoped first contribution
- `help wanted` – larger feature, help welcome
- `bug`, `enhancement`, `documentation`, `testing` – the type of work
- `needs info` – waiting for the reporter

By contributing you agree that your work is released under the MIT License and that you follow the [Code of Conduct](CODE_OF_CONDUCT.md).
