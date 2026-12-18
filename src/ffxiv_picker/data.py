"""Embedded FFXIV data center and world data.

All data is local-first and static: no network calls, no API keys, no secrets.
Population tiers are approximate community-sourced estimates and may shift after
expansions or data center visits. Players should verify live congestion on the
official Lodestone world status page before creating a character.

Language reflects the dominant community language players commonly report for a
data center; FFXIV has no official per-world language restriction and any world
can be played in any client language.

Source of structure: SQUARE ENIX Lodestone "Worlds on Each Data Center" and
"Server Status" pages (na.finalfantasyxiv.com / eu.finalfantasyxiv.com).
"""

from typing import List

# Play style tags a data center may suit.
PLAY_STYLE_CASUAL = "casual"
PLAY_STYLE_SOCIAL = "social"
PLAY_STYLE_HARDCORE = "hardcore"
PLAY_STYLE_RAID = "raid"
PLAY_STYLE_PVP = "pvp"
PLAY_STYLE_RP = "rp"
PLAY_STYLE_CRAFTING = "crafting"
PLAY_STYLE_NEW_PLAYER = "new_player"

# Language tags.
LANG_ENGLISH = "English"
LANG_JAPANESE = "Japanese"
LANG_GERMAN = "German"
LANG_FRENCH = "French"


class DataCenter:
    """A single FFXIV data center with its worlds and traits."""

    def __init__(
        self,
        name: str,
        region: str,
        location: str,
        worlds: List[str],
        language: str,
        population: str,
        play_styles: List[str],
        description: str,
    ) -> None:
        self.name = name
        self.region = region
        self.location = location
        self.worlds = list(worlds)
        self.language = language
        self.population = population  # "High", "Medium", "Low"
        self.play_styles = list(play_styles)
        self.description = description

    def matches_play_style(self, style: str) -> bool:
        return style.lower() in [s.lower() for s in self.play_styles]

    def score(self, language: str, population: str, play_styles: List[str]) -> int:
        """Score 0-3: how well this DC fits the user's stated preferences."""
        points = 0
        if self.language.lower() == language.lower():
            points += 1
        if self.population.lower() == population.lower():
            points += 1
        for style in play_styles:
            if self.matches_play_style(style):
                points += 1
                break
        return points

    def __repr__(self) -> str:  # pragma: no cover - debugging aid
        return f"DataCenter(name={self.name!r}, region={self.region!r})"


def load_data_centers() -> List[DataCenter]:
    """Return the full embedded list of FFXIV data centers."""
    return [
        # ---------------- North America ----------------
        DataCenter(
            name="Aether",
            region="North America",
            location="North America",
            worlds=[
                "Adamantoise", "Cactuar", "Faerie", "Gilgamesh",
                "Jenova", "Midgardsormr", "Sargatanas", "Siren",
            ],
            language=LANG_ENGLISH,
            population="High",
            play_styles=[
                PLAY_STYLE_CASUAL, PLAY_STYLE_SOCIAL, PLAY_STYLE_HARDCORE,
                PLAY_STYLE_RAID, PLAY_STYLE_NEW_PLAYER,
            ],
            description=(
                "The largest North American data center. Very active market boards, "
                "plenty of English-speaking free companies, and a strong mix of casual "
                "and hardcore raid groups. A solid default for new US players."
            ),
        ),
        DataCenter(
            name="Crystal",
            region="North America",
            location="North America",
            worlds=[
                "Balmung", "Brynhildr", "Coeurl", "Diabolos", "Goblin",
                "Malboro", "Mateus", "Zalera",
            ],
            language=LANG_ENGLISH,
            population="High",
            play_styles=[PLAY_STYLE_SOCIAL, PLAY_STYLE_RP, PLAY_STYLE_CASUAL],
            description=(
                "Known for a lively social and roleplay scene (especially Balmung and "
                "Mateus), active market boards, and a welcoming English-speaking "
                "community. Good for social players."
            ),
        ),
        DataCenter(
            name="Primal",
            region="North America",
            location="North America",
            worlds=[
                "Behemoth", "Excalibur", "Exodus", "Famfrit", "Hyperion",
                "Lamia", "Leviathan", "Ultros",
            ],
            language=LANG_ENGLISH,
            population="High",
            play_styles=[PLAY_STYLE_HARDCORE, PLAY_STYLE_RAID, PLAY_STYLE_PVP],
            description=(
                "A high-population NA data center with a strong hardcore and raid "
                "presence. Good if you want endgame progression groups, though the "
                "pace can feel intense for a first character."
            ),
        ),
        DataCenter(
            name="Dynamis",
            region="North America",
            location="North America",
            worlds=[
                "Cuchulainn", "Golem", "Halicarnassus", "Kraken", "Maduin",
                "Marilith", "Rafflesia", "Seraph",
            ],
            language=LANG_ENGLISH,
            population="Medium",
            play_styles=[PLAY_STYLE_CASUAL, PLAY_STYLE_NEW_PLAYER, PLAY_STYLE_SOCIAL],
            description=(
                "A newer, lower-population NA data center. Quieter market boards and "
                "fewer full parties, but less congestion and a relaxed feel that suits "
                "casual and new players."
            ),
        ),
        # ---------------- Europe ----------------
        DataCenter(
            name="Chaos",
            region="Europe",
            location="Europe",
            worlds=[
                "Cerberus", "Louisoix", "Moogle", "Omega", "Phantom",
                "Ragnarok", "Sagittarius", "Spriggan",
            ],
            language=LANG_ENGLISH,
            population="High",
            play_styles=[PLAY_STYLE_CASUAL, PLAY_STYLE_SOCIAL, PLAY_STYLE_HARDCORE],
            description=(
                "A busy European data center with an active English-speaking community "
                "and strong market boards. Good for EU-based players who want English."
            ),
        ),
        DataCenter(
            name="Light",
            region="Europe",
            location="Europe",
            worlds=[
                "Alpha", "Lich", "Odin", "Phoenix", "Raiden", "Shiva",
                "Twintania", "Zodiark",
            ],
            language=LANG_ENGLISH,
            population="Medium",
            play_styles=[PLAY_STYLE_CASUAL, PLAY_STYLE_SOCIAL, PLAY_STYLE_NEW_PLAYER],
            description=(
                "A mid-sized European data center with English-speaking players and a "
                "relaxed pace. A good EU option if you want a quieter community than Chaos."
            ),
        ),
        # ---------------- Oceania ----------------
        DataCenter(
            name="Materia",
            region="Oceania",
            location="Oceania",
            worlds=["Bismarck", "Ravana", "Sephirot", "Sophia", "Zurvan"],
            language=LANG_ENGLISH,
            population="Low",
            play_styles=[PLAY_STYLE_CASUAL, PLAY_STYLE_SOCIAL, PLAY_STYLE_NEW_PLAYER],
            description=(
                "The Oceania data center, best for players in Australia and New Zealand "
                "to minimize lag. Smallest market boards and community, but friendly and "
                "approachable for new players."
            ),
        ),
        # ---------------- Japan ----------------
        DataCenter(
            name="Elemental",
            region="Japan",
            location="Japan",
            worlds=[
                "Aegis", "Atomos", "Carbuncle", "Garuda", "Gungnir",
                "Kujata", "Tonberry", "Typhon",
            ],
            language=LANG_JAPANESE,
            population="High",
            play_styles=[PLAY_STYLE_CASUAL, PLAY_STYLE_SOCIAL, PLAY_STYLE_HARDCORE],
            description=(
                "Japanese data center with a predominantly Japanese-speaking community. "
                "Best if you live near Japan (low latency) and speak Japanese."
            ),
        ),
        DataCenter(
            name="Gaia",
            region="Japan",
            location="Japan",
            worlds=[
                "Alexander", "Bahamut", "Durandal", "Fenrir", "Ifrit",
                "Ridill", "Tiamat", "Ultima",
            ],
            language=LANG_JAPANESE,
            population="High",
            play_styles=[PLAY_STYLE_CASUAL, PLAY_STYLE_SOCIAL, PLAY_STYLE_HARDCORE],
            description=(
                "Japanese data center with a predominantly Japanese-speaking community."
            ),
        ),
        DataCenter(
            name="Mana",
            region="Japan",
            location="Japan",
            worlds=[
                "Anima", "Asura", "Chocobo", "Hades", "Ixion",
                "Masamune", "Pandaemonium", "Titan",
            ],
            language=LANG_JAPANESE,
            population="High",
            play_styles=[PLAY_STYLE_CASUAL, PLAY_STYLE_SOCIAL, PLAY_STYLE_HARDCORE],
            description=(
                "Japanese data center with a predominantly Japanese-speaking community."
            ),
        ),
        DataCenter(
            name="Meteor",
            region="Japan",
            location="Japan",
            worlds=[
                "Belias", "Mandragora", "Ramuh", "Shinryu", "Unicorn",
                "Valefor", "Yojimbo", "Zeromus",
            ],
            language=LANG_JAPANESE,
            population="Medium",
            play_styles=[PLAY_STYLE_CASUAL, PLAY_STYLE_SOCIAL, PLAY_STYLE_HARDCORE],
            description=(
                "Japanese data center with a predominantly Japanese-speaking community."
            ),
        ),
    ]


def find_data_center(name: str) -> DataCenter:
    """Find a data center by name (case-insensitive). Raises ValueError if missing."""
    for dc in load_data_centers():
        if dc.name.lower() == name.lower():
            return dc
    raise ValueError(f"Unknown data center: {name}")
