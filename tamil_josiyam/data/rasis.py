"""Twelve rasis with Tamil names, elements, and modality."""

from __future__ import annotations

RASIS = [
    {
        "index": 0, "en": "Aries", "sanskrit": "Mesha", "tamil": "மேஷம்",
        "lord": "Mars", "element": "fire", "modality": "movable", "gender": "male",
        "odd": True,
    },
    {
        "index": 1, "en": "Taurus", "sanskrit": "Vrishabha", "tamil": "ரிஷபம்",
        "lord": "Venus", "element": "earth", "modality": "fixed", "gender": "female",
        "odd": False,
    },
    {
        "index": 2, "en": "Gemini", "sanskrit": "Mithuna", "tamil": "மிதுனம்",
        "lord": "Mercury", "element": "air", "modality": "dual", "gender": "male",
        "odd": True,
    },
    {
        "index": 3, "en": "Cancer", "sanskrit": "Karka", "tamil": "கடகம்",
        "lord": "Moon", "element": "water", "modality": "movable", "gender": "female",
        "odd": False,
    },
    {
        "index": 4, "en": "Leo", "sanskrit": "Simha", "tamil": "சிம்மம்",
        "lord": "Sun", "element": "fire", "modality": "fixed", "gender": "male",
        "odd": True,
    },
    {
        "index": 5, "en": "Virgo", "sanskrit": "Kanya", "tamil": "கன்னி",
        "lord": "Mercury", "element": "earth", "modality": "dual", "gender": "female",
        "odd": False,
    },
    {
        "index": 6, "en": "Libra", "sanskrit": "Tula", "tamil": "துலாம்",
        "lord": "Venus", "element": "air", "modality": "movable", "gender": "male",
        "odd": True,
    },
    {
        "index": 7, "en": "Scorpio", "sanskrit": "Vrischika", "tamil": "விருச்சிகம்",
        "lord": "Mars", "element": "water", "modality": "fixed", "gender": "female",
        "odd": False,
    },
    {
        "index": 8, "en": "Sagittarius", "sanskrit": "Dhanu", "tamil": "தனுசு",
        "lord": "Jupiter", "element": "fire", "modality": "dual", "gender": "male",
        "odd": True,
    },
    {
        "index": 9, "en": "Capricorn", "sanskrit": "Makara", "tamil": "மகரம்",
        "lord": "Saturn", "element": "earth", "modality": "movable", "gender": "female",
        "odd": False,
    },
    {
        "index": 10, "en": "Aquarius", "sanskrit": "Kumbha", "tamil": "கும்பம்",
        "lord": "Saturn", "element": "air", "modality": "fixed", "gender": "male",
        "odd": True,
    },
    {
        "index": 11, "en": "Pisces", "sanskrit": "Meena", "tamil": "மீனம்",
        "lord": "Jupiter", "element": "water", "modality": "dual", "gender": "female",
        "odd": False,
    },
]

RASI_BY_EN = {r["en"]: r for r in RASIS}
RASI_BY_INDEX = {r["index"]: r for r in RASIS}

# South-Indian chart cell order (row-major 4x4 with corners empty):
#   [Pisces, Aries, Taurus, Gemini]
#   [Aquarius, empty, empty, Cancer]
#   [Capricorn, empty, empty, Leo]
#   [Sagittarius, Scorpio, Libra, Virgo]
SOUTH_INDIAN_CELL_RASI = [
    11, 0, 1, 2,
    10, None, None, 3,
    9, None, None, 4,
    8, 7, 6, 5,
]

TAMIL_SOLAR_MONTHS = [
    {"rasi": "Aries", "ta": "சித்திரை", "en": "Chithirai"},
    {"rasi": "Taurus", "ta": "வைகாசி", "en": "Vaikasi"},
    {"rasi": "Gemini", "ta": "ஆனி", "en": "Aani"},
    {"rasi": "Cancer", "ta": "ஆடி", "en": "Aadi"},
    {"rasi": "Leo", "ta": "ஆவணி", "en": "Avani"},
    {"rasi": "Virgo", "ta": "புரட்டாசி", "en": "Purattasi"},
    {"rasi": "Libra", "ta": "ஐப்பசி", "en": "Aippasi"},
    {"rasi": "Scorpio", "ta": "கார்த்திகை", "en": "Karthigai"},
    {"rasi": "Sagittarius", "ta": "மார்கழி", "en": "Margazhi"},
    {"rasi": "Capricorn", "ta": "தை", "en": "Thai"},
    {"rasi": "Aquarius", "ta": "மாசி", "en": "Maasi"},
    {"rasi": "Pisces", "ta": "பங்குனி", "en": "Panguni"},
]


def rasi_from_longitude(lon: float) -> dict:
    idx = int((lon % 360.0) // 30)
    r = RASIS[idx]
    return {**r, "degree_in_sign": (lon % 360.0) % 30.0}


def house_from_lagna(lagna_index: int, rasi_index: int) -> int:
    return (rasi_index - lagna_index) % 12 + 1
