"""Panchapakshi Sastra — Tamil five-bird system.

This is a separate tradition from Parashari Jyotisha (spec §3.18).

Birth-bird table: IJAMTES academic PDF + Clickastro grouping (agree).
AstroBhava publishes a conflicting nakshatra→bird map; stored as variant
`panchapakshi_astrobhava_v1` and NOT used as default.

Default schema: `panchapakshi_nakshatra_paksha_v1`
"""

from __future__ import annotations

BIRDS = [
    {"en": "Vulture", "ta": "கழுகு", "id": "vulture"},
    {"en": "Owl", "ta": "ஆந்தை", "id": "owl"},
    {"en": "Crow", "ta": "காகம்", "id": "crow"},
    {"en": "Cock", "ta": "சேவல்", "id": "cock"},
    {"en": "Peacock", "ta": "மயில்", "id": "peacock"},
]

# Nakshatra index 0-26. Shukla vs Krishna paksha.
# Groups of 5,6,5,5,6 (not 5,5,5,5,7). IJAMTES / Clickastro:
_SHUKLA = (
    ["vulture"] * 5 + ["owl"] * 6 + ["crow"] * 5 + ["cock"] * 5 + ["peacock"] * 6
)
# Ashwini-Mrigashira (0-4) vulture; Ardra-Purva Phalguni (5-10) owl;
# Uttara Phalguni-Vishakha (11-15) crow; Anuradha-Uttara Ashadha (16-20) cock;
# Shravana-Revati (21-26) peacock.
assert len(_SHUKLA) == 27

_KRISHNA = (
    ["peacock"] * 5 + ["cock"] * 6 + ["crow"] * 5 + ["owl"] * 5 + ["vulture"] * 6
)

BIRTH_BIRD = {
    "shukla": _SHUKLA,
    "krishna": _KRISHNA,
}

ACTIVITIES = ["ruling", "eating", "walking", "sleeping", "dying"]
ACTIVITY_TA = {
    "ruling": "ஆட்சி",
    "eating": "உண்ணல்",
    "walking": "நடை",
    "sleeping": "தூக்கம்",
    "dying": "சாவு",
}

# Weekday death/ruling days from Clickastro (Tier 2; Tamil palm-leaf recensions
# vary on hour-level sequences). Hour-level 5-yama rotation is generated
# deterministically from weekday + paksha; flagged medium confidence.
DEATH_WEEKDAYS = {
    "vulture": [1],      # Tuesday
    "owl": [0],          # Monday
    "crow": [6],         # Sunday
    "cock": [5],         # Saturday
    "peacock": [4],      # Friday
}

# Daytime ruling weekdays (Clickastro)
DAY_RULING = {
    "vulture": [4],  # Friday
    "owl": [3],      # Thursday
    "crow": [2],     # Wednesday
    "cock": [1],     # Tuesday
    "peacock": [0],  # Monday
}
NIGHT_RULING = {
    "vulture": [6, 1],
    "owl": [2],
    "crow": [3],
    "cock": [4],
    "peacock": [5],
}

# Activity rotation used for the five equal day (or night) yamas.
# Order of birds for daytime yamas, Sunday-start, cycles by weekday.
BIRD_ORDER = ["vulture", "owl", "crow", "cock", "peacock"]
# For each weekday, the bird that holds "ruling" in the first daytime yama.
# This is a reconstructed computational sequence (medium confidence) so that
# every hour is filled; it is NOT claimed as a unique palm-leaf reading.
DAY_FIRST_RULER = {
    6: "peacock",  # Sunday
    0: "vulture",
    1: "owl",
    2: "crow",
    3: "cock",
    4: "peacock",
    5: "vulture",
}
