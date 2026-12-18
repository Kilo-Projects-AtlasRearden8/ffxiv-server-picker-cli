# STATUS

## What was built

A local-first Python CLI (`ffxiv-picker`) that helps new Final Fantasy XIV
players pick a data center and server based on language, population, and play
style. It embeds FFXIV data center/world data (sourced from the SQUARE ENIX
Lodestone), asks a few plain-English questions, and prints a ranked
recommendation report with scoring and plain-English reasoning. New players who
would otherwise pick blindly or follow a friend get a personalized, explained
recommendation instead.

Built by **Asdale Dynamics, LLC** (Dylan Asdale, Indiana) — beginner-friendly,
written "like a friend would": plain English, step by step, never condescending.

## Files

- `idea.md` — product idea with VERDICT: BUILD
- `README.md` — warm, beginner-friendly usage guide with copy-paste commands;
  credits Asdale Dynamics, LLC
- `LICENSE` — MIT License, Copyright (c) 2026 Asdale Dynamics, LLC
- `pyproject.toml` — package metadata, stdlib-only dependencies, console script
  entry point (`ffxiv-picker`)
- `.gitignore` — excludes venv, caches, build artifacts
- `src/ffxiv_picker/__init__.py` — package marker
- `src/ffxiv_picker/__main__.py` — `python -m ffxiv_picker` entry point
- `src/ffxiv_picker/cli.py` — argparse CLI (interactive + non-interactive)
- `src/ffxiv_picker/data.py` — embedded data center/world data
- `src/ffxiv_picker/picker.py` — recommendation scoring logic
- `src/ffxiv_picker/report.py` — recommendation report formatting
- `tests/test_data.py`, `tests/test_picker.py`, `tests/test_cli.py`,
  `tests/test_report.py` — 29 tests
- `STATUS.md` — this file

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

Or as a module:

```bash
.venv/bin/python -m ffxiv_picker
```

Non-interactive:

```bash
.venv/bin/ffxiv-picker --language English --population High --play-style casual --play-style social --report recommendation.txt
cat recommendation.txt
```

List data centers:

```bash
.venv/bin/ffxiv-picker --list-dcs
```

## Verification results

- `python3 -m pip install -e .` — builds and installs successfully
- `python3 -m pytest` — 29 passed
- `python3 -m unittest discover -s tests` — 29 passed, OK
- `.venv/bin/ffxiv-picker --language English --population High --play-style casual` — prints report, exit 0
- `.venv/bin/ffxiv-picker --list-dcs` — prints all data centers, exit 0
- `.venv/bin/ffxiv-picker --version` — prints `ffxiv-picker 1.0.0`, exit 0
- `.venv/bin/python -m ffxiv_picker --list-dcs` — module entry point works

No network calls, no API keys, no secrets, no personal data. All data is local.
No stubs, TODOs, or placeholder content. No `.github/workflows` files.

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
