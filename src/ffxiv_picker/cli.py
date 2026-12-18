"""Command-line interface for the FFXIV server picker."""

import argparse
import sys
from typing import List, Optional

from . import picker
from . import report
from .data import load_data_centers

AVAILABLE_PLAY_STYLES = [
    "casual", "social", "hardcore", "raid", "pvp", "rp", "crafting", "new_player",
]


def _prompt(prompt: str, options: List[str]) -> str:
    """Prompt the user until they choose one of the options (case-insensitive)."""
    options_display = "/".join(options)
    while True:
        raw = input(f"{prompt} ({options_display}): ").strip()
        if not raw:
            continue
        for option in options:
            if raw.lower() == option.lower():
                return option
        print(f"Please choose one of: {options_display}")


def _prompt_play_styles() -> List[str]:
    print("Play styles (comma-separated). Examples: casual, social, hardcore, raid, rp, crafting, new_player")
    print(f"Available: {', '.join(AVAILABLE_PLAY_STYLES)}")
    while True:
        raw = input("Your play styles: ").strip()
        if not raw:
            print("Please enter at least one play style.")
            continue
        chosen = [s.strip() for s in raw.split(",") if s.strip()]
        valid = [s for s in chosen if s.lower() in AVAILABLE_PLAY_STYLES]
        invalid = [s for s in chosen if s.lower() not in AVAILABLE_PLAY_STYLES]
        if invalid:
            print(f"Unrecognized styles: {', '.join(invalid)}. Try again.")
            continue
        return valid or ["casual"]


def _prompt_region() -> Optional[str]:
    regions = ["North America", "Europe", "Oceania", "Japan", "any"]
    print("Regions: North America, Europe, Oceania, Japan, or any.")
    choice = _prompt("Preferred region", regions)
    return None if choice.lower() == "any" else choice


def run_interactive() -> int:
    print("Welcome to the FFXIV Data Center & Server Picker.")
    print("Brought to you by Asdale Dynamics, LLC - local-first, beginner-friendly tools.")
    print("Answer a few questions and get a personalized recommendation report.")
    print()

    language = _prompt("Preferred community language", ["English", "Japanese"])
    population = _prompt("Preferred population", ["High", "Medium", "Low"])
    play_styles = _prompt_play_styles()
    region = _prompt_region()

    results = picker.recommend(language, population, play_styles, region)
    text = report.format_recommendation(
        language, population, play_styles, results, region
    )
    print(text)
    return 0


def run_list_dcs() -> int:
    print("FFXIV data centers (local data, Asdale Dynamics, LLC):")
    print()
    for dc in load_data_centers():
        print(f"  {dc.name}  ({dc.region}) - {dc.population} population, {dc.language}")
        print(f"      Worlds: {', '.join(dc.worlds)}")
    print()
    return 0


def run_non_interactive(
    language: str,
    population: str,
    play_styles: List[str],
    region: Optional[str],
    report_path: Optional[str],
) -> int:
    try:
        results = picker.recommend(language, population, play_styles, region)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    text = report.format_recommendation(
        language, population, play_styles, results, region
    )
    print(text)
    if report_path:
        report.write_report(report_path, text)
        print(f"\nReport saved to: {report_path}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ffxiv-picker",
        description=(
            "Help new FFXIV players pick a data center and server based on "
            "language, population, and play style. Local-first: no network, "
            "no accounts, no secrets."
        ),
    )
    parser.add_argument(
        "--version", action="version", version="ffxiv-picker 1.0.0"
    )
    parser.add_argument(
        "--list-dcs",
        action="store_true",
        help="List all embedded data centers and their worlds.",
    )
    parser.add_argument(
        "--language",
        choices=["English", "Japanese"],
        help="Preferred community language.",
    )
    parser.add_argument(
        "--population",
        choices=["High", "Medium", "Low"],
        help="Preferred server population tier.",
    )
    parser.add_argument(
        "--play-style",
        action="append",
        choices=AVAILABLE_PLAY_STYLES,
        help="Preferred play style (repeatable).",
    )
    parser.add_argument(
        "--region",
        choices=["North America", "Europe", "Oceania", "Japan"],
        help="Preferred physical region.",
    )
    parser.add_argument(
        "--report",
        metavar="FILE",
        help="Write the recommendation report to this file.",
    )
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.list_dcs:
        return run_list_dcs()

    if any([args.language, args.population, args.play_style, args.region]):
        if not args.language or not args.population or not args.play_style:
            print(
                "Error: non-interactive mode requires --language, --population, and "
                "--play-style.",
                file=sys.stderr,
            )
            return 2
        return run_non_interactive(
            args.language,
            args.population,
            args.play_style,
            args.region,
            args.report,
        )

    return run_interactive()


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
