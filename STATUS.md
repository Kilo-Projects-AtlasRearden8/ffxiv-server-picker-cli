# STATUS

## What was built

A local-first Python CLI (`ffxiv-picker`) that helps new Final Fantasy XIV
players pick a data center and server based on language, population, and play
style. It embeds FFXIV data center/world data (sourced from the SQUARE ENIX
Lodestone), asks a few plain-English questions, and prints a ranked
recommendation report with scoring and reasoning.

## Files

- `idea.md` — product idea with VERDICT: BUILD
- `README.md` — usage instructions with copy-paste commands; credits Asdale Dynamics, LLC
- `LICENSE` — MIT License, Copyright (c) 2026 Asdale Dynamics, LLC
- `pyproject.toml` — package metadata, stdlib-only dependencies, console script entry point
- `.gitignore` — excludes venv, caches, build artifacts
- `src/ffxiv_picker/__init__.py` — package marker
- `src/ffxiv_picker/data.py` — embedded data center/world data
- `src/ffxiv_picker/picker.py` — recommendation scoring logic
- `src/ffxiv_picker/report.py` — recommendation report formatting
- `src/ffxiv_picker/cli.py` — argparse CLI (interactive + non-interactive)
- `tests/test_data.py`, `tests/test_picker.py`, `tests/test_cli.py` — 25 tests

## How to run

```bash
cd ffxiv-server-picker-cli
python3 -m venv .venv --system-site-packages
.venv/bin/python -m pip install -e .
```

Interactive picker:

```bash
.venv/bin/ffxiv-picker
```

Non-interactive:

```bash
.venv/bin/ffxiv-picker --language English --population High --play-style casual --play-style social --report recommendation.txt
```

List data centers:

```bash
.venv/bin/ffxiv-picker --list-dcs
```

## Verification results

- `python3 -m pip install -e .` — succeeds (builds and installs)
- `python3 -m pytest` — 25 passed
- `python3 -m unittest discover -s tests` — 25 passed, OK
- `ffxiv-picker --language English --population High --play-style casual` — prints report, exit 0
- `ffxiv-picker --list-dcs` — prints all data centers, exit 0
- `ffxiv-picker --version` — prints `ffxiv-picker 1.0.0`, exit 0

No network calls, no API keys, no secrets, no personal data. All data is local.

## Known gaps

- Population tiers are approximate, static estimates; they can shift after
  expansions or data center visits. Verify live congestion on the official
  Lodestone world status page before creating a character.
- Only English and Japanese community languages are supported (FFXIV has no
  official per-world language restriction).
- Interactive mode requires a TTY; use flags for scripted/non-interactive use.
- Embedded world list may become outdated after FFXIV expansions or data center
  changes; it is not auto-refreshed by design (local-first).
- No `.github/workflows` (CI) by request.
