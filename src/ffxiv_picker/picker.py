"""Recommendation logic for picking an FFXIV data center."""

from typing import List, Tuple

from .data import (
    DataCenter,
    LANG_ENGLISH,
    LANG_JAPANESE,
    load_data_centers,
)

POPULATION_HIGH = "High"
POPULATION_MEDIUM = "Medium"
POPULATION_LOW = "Low"

REGION_NA = "North America"
REGION_EU = "Europe"
REGION_OCE = "Oceania"
REGION_JP = "Japan"

VALID_LANGUAGES = {LANG_ENGLISH, LANG_JAPANESE}
VALID_POPULATIONS = {POPULATION_HIGH, POPULATION_MEDIUM, POPULATION_LOW}
VALID_PLAY_STYLES = {
    "casual", "social", "hardcore", "raid", "pvp", "rp", "crafting", "new_player",
}


def validate_language(language: str) -> str:
    for valid in VALID_LANGUAGES:
        if language.lower() == valid.lower():
            return valid
    raise ValueError(f"Unsupported language: {language}. Use English or Japanese.")


def validate_population(population: str) -> str:
    for valid in VALID_POPULATIONS:
        if population.lower() == valid.lower():
            return valid
    raise ValueError(
        f"Unsupported population: {population}. Use High, Medium, or Low."
    )


def validate_play_styles(play_styles: List[str]) -> List[str]:
    cleaned = []
    for style in play_styles:
        key = style.strip().lower()
        if key and key in VALID_PLAY_STYLES and key not in cleaned:
            cleaned.append(key)
    if not cleaned:
        cleaned = ["casual"]
    return cleaned


def recommend(
    language: str,
    population: str,
    play_styles: List[str],
    region: str = None,
) -> List[Tuple[DataCenter, int]]:
    """Return data centers ranked by fit score, best first.

    Each item is (data_center, score). Only data centers with a score > 0 are
    returned, so a poor preference combination honestly returns nothing rather
    than inventing a bad fit.
    """
    language = validate_language(language)
    population = validate_population(population)
    play_styles = validate_play_styles(play_styles)

    results: List[Tuple[DataCenter, int]] = []
    for dc in load_data_centers():
        if region is not None and dc.region.lower() != region.lower():
            continue
        score = dc.score(language, population, play_styles)
        if score > 0:
            results.append((dc, score))

    results.sort(key=lambda item: (-item[1], item[0].name))
    return results
