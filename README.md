# FFXIV Data Center & Server Picker

A local-first Python CLI that helps new Final Fantasy XIV players pick a data
center and server based on language, population, and play style.

New players often pick a data center blindly, then discover the community
speaks a different language, the market board is quiet, or moving costs a paid
character transfer. This tool asks a few plain-English questions and prints a
personalized recommendation report explaining why each suggested data center
fits — no network, no accounts, no secrets, no personal data.

Built and maintained by **Asdale Dynamics, LLC** (Dylan Asdale, Indiana) —
beginner-friendly AI education, books, and practical tools.

## Features

* **Local-first:** all data center and world data is embedded in the package.
  Nothing phones home.
* **Personalized:** picks language (English/Japanese), population tier
  (High/Medium/Low), and play style (casual, social, hardcore, raid, rp,
  crafting, new_player).
* **Recommendation report:** ranked results with a score, matching worlds, and
  plain-English reasoning.
* **Optional report file:** write the report to disk with `--report`.
* **No dependencies:** Python standard library only.
* **Offline tests:** `python -m pytest` or `python -m unittest discover`.
* **License:** MIT. Copyright (c) 2026 Asdale Dynamics, LLC.

## Usage

Install from source:

```bash
cd ffxiv-server-picker-cli
python -m pip install .
```

Run the interactive picker (recommended for first-time users):

```bash
ffxiv-picker
```

Answer the prompts for language, population, play style, and region. A
recommendation report prints to the terminal.

Run non-interactively with copy-paste commands:

```bash
ffxiv-picker --language English --population High --play-style casual --play-style social
```

Filter by region:

```bash
ffxiv-picker --language English --population High --play-style casual --region "North America"
```

Write the report to a file:

```bash
ffxiv-picker --language English --population Medium --play-style casual --report recommendation.txt
cat recommendation.txt
```

List all embedded data centers and worlds:

```bash
ffxiv-picker --list-dcs
```

Show the version:

```bash
ffxiv-picker --version
```

Run the test suite offline:

```bash
python -m pytest
```

Or with the standard library runner:

```bash
python -m unittest discover -s tests
```

## Example output

```
============================================================
FFXIV Data Center & Server Picker - Recommendation Report
============================================================
Brought to you by Asdale Dynamics, LLC - beginner-friendly, local-first tools.

Your preferences:
  Language:    English
  Population:  High
  Play style:  casual, social
  Region:      North America

How to read this: each score (1-3) shows how many of your preferences a data
center matches. Population tiers are approximate; verify live congestion on
the official Lodestone world status page before creating a character.

Recommended data centers (best fit first):

1. Aether  -  score 3/3
   Region: North America  |  Population: High  |  Language: English
   Play styles: casual, social, hardcore, raid, new_player
   Worlds: Adamantoise, Cactuar, Faerie, Gilgamesh, Jenova, Midgardsormr, Sargatanas, Siren
   Why it fits: The largest North American data center. Very active market boards,
   plenty of English-speaking free companies, and a strong mix of casual and
   hardcore raid groups. A solid default for new US players.

...

============================================================
Local-first. No network, no accounts, no secrets. Asdale Dynamics, LLC.
```

## Data notes

The embedded world list comes from the SQUARE ENIX Lodestone "Worlds on Each
Data Center" and "Server Status" pages. Population tiers are approximate,
community-sourced estimates that can shift after expansions or data center
visits. Verify live congestion on the official Lodestone world status page
before creating a character, since new characters may be restricted on
congested worlds.

FFXIV has no official per-world language restriction: any world can be played
in any client language. The language shown is the dominant community language
players commonly report.

## About

Asdale Dynamics, LLC is Dylan Asdale's Indiana LLC (formed October 2026),
focused on beginner-friendly AI education, books, and practical tools. Dylan
is a registered nurse turned AI author and founder; his book *The Massive AI
Manual* and hub site explain AI "like a friend would": plain English, step by
step, never condescending.

This FFXIV tool is a fun extra — a gaming tool published under the LLC's
open-source apps and templates line.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See the LICENSE file.
