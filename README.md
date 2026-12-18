# FFXIV Data Center & Server Picker

A friendly, local-first Python CLI that helps new Final Fantasy XIV players
pick a data center and server based on language, population, and play style.

Picking your first FFXIV data center can feel overwhelming. Most new players
choose blindly or just follow a friend — and then discover the community speaks
a different language, the market board is quiet, or moving to a better server
costs real money. This tool asks a few plain-English questions and prints a
personalized recommendation report that explains why each suggested data center
fits you.

No network, no accounts, no secrets, no personal data. Everything runs on your
own computer.

Built by **Asdale Dynamics, LLC** (Dylan Asdale, Indiana) — beginner-friendly
AI education, books, and practical tools, written "like a friend would": plain
English, step by step, never condescending.

## What it does

* **Local-first:** all FFXIV data center and world data is embedded in the
  package. Nothing phones home, ever.
* **Personalized:** chooses language (English or Japanese), population tier
  (High, Medium, or Low), and play style (casual, social, hardcore, raid, PvP,
  RP, crafting, or new_player).
* **Recommendation report:** ranks data centers by how well they match your
  preferences, shows the matching worlds, and gives plain-English reasoning for
  each pick.
* **Optional report file:** save the report to disk with `--report` so you can
  read it later.
* **No dependencies:** Python standard library only.
* **Offline tests:** `python -m pytest` or `python -m unittest discover`.
* **License:** MIT. Copyright (c) 2026 Asdale Dynamics, LLC.

## Usage

### Install

```bash
cd ffxiv-server-picker-cli
python3 -m venv .venv --system-site-packages
.venv/bin/python -m pip install -e .
```

### Run the interactive picker (recommended for first-time users)

```bash
.venv/bin/ffxiv-picker
```

Answer the prompts for language, population, play style, and region. A
recommendation report prints to your terminal.

You can also run it as a module:

```bash
.venv/bin/python -m ffxiv_picker
```

### Run non-interactively (copy-paste commands)

Pick an English-speaking, high-population data center good for casual and
social play:

```bash
.venv/bin/ffxiv-picker --language English --population High --play-style casual --play-style social
```

Stay in North America:

```bash
.venv/bin/ffxiv-picker --language English --population High --play-style casual --region "North America"
```

Save the report to a file:

```bash
.venv/bin/ffxiv-picker --language English --population Medium --play-style casual --report recommendation.txt
cat recommendation.txt
```

List every embedded data center and its worlds:

```bash
.venv/bin/ffxiv-picker --list-dcs
```

Show the version:

```bash
.venv/bin/ffxiv-picker --version
```

### Run the tests offline

```bash
.venv/bin/python -m pytest
```

Or with the standard library runner:

```bash
.venv/bin/python -m unittest discover -s tests
```

## What the report looks like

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

The `...` means the report lists every matching data center, not just the first
one.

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
