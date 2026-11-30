"""Gochara / Peyarchi house sets — sourced, versioned.

Default: Tamil Sani peyarchi from natal Moon (not Lagna).
"""

from __future__ import annotations

# Saturn from natal Moon
SADE_SATI_HOUSES = {12, 1, 2}
SADE_SATI_PHASE = {12: "first_leg_12th", 1: "peak_janma_rasi", 2: "third_leg_2nd"}
ASHTAMA_SANI_HOUSE = 8
ARDHA_ASHTAMA_SANI_HOUSE = 4
KANDAKA_SANI_DEFAULT = {4, 8}
KANDAKA_SANI_VARIANT_INCLUDES_7TH = {4, 7, 8}

# Vedha / vedhastha from natal Moon (common South-Indian gochara vedha list).
# These are overlays, not substitutes for Sade Sati.
GOCHARA_VEDHA_HOUSES = {
    "Sun": {5},
    "Moon": {8},
    "Mars": {7},
    "Mercury": {7},
    "Jupiter": {3},
    "Venus": {6},
    "Saturn": {1, 12},
    "Rahu": {9},
    "Ketu": {9},
}

# Transit Jupiter from natal Moon considered generally supportive (Guru peyarchi).
GURU_FAVOURABLE_FROM_MOON = {2, 5, 7, 9, 11}

# Transit Rahu/Ketu from natal Moon commonly watched (not a "dosha name" table).
RAHU_WATCH_FROM_MOON = {1, 5, 7, 8, 12}
