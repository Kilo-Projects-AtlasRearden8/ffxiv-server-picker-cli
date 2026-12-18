"""Report formatting for FFXIV server picker recommendations."""

from typing import List, Tuple

from .data import DataCenter


def header(title: str) -> str:
    line = "=" * len(title)
    return f"\n{line}\n{title}\n{line}\n"


def format_recommendation(
    language: str,
    population: str,
    play_styles: List[str],
    results: List[Tuple[DataCenter, int]],
    region: str = None,
) -> str:
    """Build the plain-text recommendation report."""
    region_filter = f" (region: {region})" if region else ""
    lines: List[str] = []
    lines.append(header("FFXIV Data Center & Server Picker - Recommendation Report"))
    lines.append("Brought to you by Asdale Dynamics, LLC - beginner-friendly, local-first tools.")
    lines.append("")
    lines.append("Your preferences:")
    lines.append(f"  Language:    {language}")
    lines.append(f"  Population:  {population}")
    lines.append(f"  Play style:  {', '.join(play_styles)}")
    lines.append(f"  Region:      {region or 'any'}")
    lines.append("")
    lines.append("How to read this: each score (1-3) shows how many of your preferences a data")
    lines.append("center matches. Population tiers are approximate; verify live congestion on")
    lines.append("the official Lodestone world status page before creating a character.")
    lines.append("")
    if not results:
        lines.append("No data centers matched all of your preferences.")
        lines.append("")
        lines.append("Try broadening your selection (for example, accept a different region or")
        lines.append("a different population tier) and run the picker again.")
        lines.append("")
        lines.append("=" * 56)
        lines.append("Local-first. No network, no accounts, no secrets. Asdale Dynamics, LLC.")
        return "\n".join(lines)

    lines.append("Recommended data centers (best fit first):")
    lines.append("")
    for rank, (dc, score) in enumerate(results, start=1):
        lines.append(f"{rank}. {dc.name}  -  score {score}/3")
        lines.append(f"   Region: {dc.region}  |  Population: {dc.population}  |  Language: {dc.language}")
        styles = ", ".join(dc.play_styles)
        lines.append(f"   Play styles: {styles}")
        lines.append(f"   Worlds: {', '.join(dc.worlds)}")
        lines.append(f"   Why it fits: {dc.description}")
        lines.append("")
    lines.append("Next steps:")
    lines.append("  1. Pick a data center from the list above.")
    lines.append("  2. Choose one of its worlds when you create your character.")
    lines.append("  3. Check the official Lodestone world status page for live congestion")
    lines.append("     before creating your character (new characters may be restricted on")
    lines.append("     congested worlds).")
    lines.append("  4. Remember: you can visit other worlds in the same data center with the")
    lines.append("     in-game World Visit system, so your first pick is not permanent.")
    lines.append("")
    lines.append("=" * 56)
    lines.append("Local-first. No network, no accounts, no secrets. Asdale Dynamics, LLC.")
    return "\n".join(lines)


def write_report(path: str, content: str) -> None:
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(content)
