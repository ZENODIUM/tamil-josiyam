"""Navagraha constants, dignity, aspects, friendship, combustion.

Primary sources compared (see artifacts/grah_maitri and artifacts/ephemeris):
- Brihat Parashara Hora Shastra (Santhanam/Sharma recensions) Ch. 3 dignity,
  Ch. 3.55 friendship rule, graha drishti
- Brihat Jataka (Varahamihira)
- Phaladeepika (Mantreswara)
- Saravali
- Surya Siddhanta (combustion orbs)
- Indian Astronomical Ephemeris / Calendar Reform Committee (Lahiri)
- Swiss Ephemeris documentation (ayanamsa identifiers)
- B.V. Raman, Hindu Predictive Astrology (compound friendship)
- Jataka Parijata (dignity/moolatrikona ranges)
- Tamil panchangam practice for Chevvai/Sani naming
"""

from __future__ import annotations

PLANET_ORDER = [
    "Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"
]

PLANETS = {
    "Sun": {
        "id": "PLANET_SUN",
        "sanskrit": "Surya",
        "tamil": "சூரியன்",
        "tamil_aliases": ["சூரியன்", "ஞாயிறு"],
        "gem": "Ruby",
        "metal": "Gold",
        "day": 6,  # Sunday, datetime.weekday()
        "natural": "malefic",
        "gender": "male",
        "element": "fire",
        "own_signs": ["Leo"],
        "exaltation_sign": "Aries",
        "exaltation_deg": 10.0,
        "debilitation_sign": "Libra",
        "debilitation_deg": 10.0,
        "moolatrikona": ("Leo", 0.0, 20.0),
        "aspects": [7],
        "naisargika_bala_virupa": 60.0,
        "dig_bala_house": 10,
        "combustion_deg": None,
        "vimshottari_years": 6,
    },
    "Moon": {
        "id": "PLANET_MOON",
        "sanskrit": "Chandra",
        "tamil": "சந்திரன்",
        "tamil_aliases": ["சந்திரன்", "திங்கள்", "நிலா"],
        "gem": "Pearl",
        "metal": "Silver",
        "day": 0,
        "natural": "benefic",  # waxing; waning treated as malefic in dignity layer
        "gender": "female",
        "element": "water",
        "own_signs": ["Cancer"],
        "exaltation_sign": "Taurus",
        "exaltation_deg": 3.0,
        "debilitation_sign": "Scorpio",
        "debilitation_deg": 3.0,
        "moolatrikona": ("Taurus", 3.0, 30.0),  # BPHS ch.3 v.51-54 (Santhanam tr., archive.org): after the first 3° of exaltation, the rest
        "aspects": [7],
        "naisargika_bala_virupa": 51.43,
        "dig_bala_house": 4,
        "combustion_deg": 12.0,
        "vimshottari_years": 10,
    },
    "Mars": {
        "id": "PLANET_MARS",
        "sanskrit": "Mangala",
        "tamil": "செவ்வாய்",
        "tamil_aliases": ["செவ்வாய்", "அங்காரகன்", "குஜன்"],
        "gem": "Red Coral",
        "metal": "Copper",
        "day": 1,
        "natural": "malefic",
        "gender": "male",
        "element": "fire",
        "own_signs": ["Aries", "Scorpio"],
        "exaltation_sign": "Capricorn",
        "exaltation_deg": 28.0,
        "debilitation_sign": "Cancer",
        "debilitation_deg": 28.0,
        "moolatrikona": ("Aries", 0.0, 12.0),
        "aspects": [4, 7, 8],
        "naisargika_bala_virupa": 17.14,
        "dig_bala_house": 10,
        "combustion_deg": 17.0,
        "vimshottari_years": 7,
    },
    "Mercury": {
        "id": "PLANET_MERCURY",
        "sanskrit": "Budha",
        "tamil": "புதன்",
        "tamil_aliases": ["புதன்"],
        "gem": "Emerald",
        "metal": "Bronze",
        "day": 2,
        "natural": "benefic",  # unless conjunct malefics exclusively
        "gender": "neutral",
        "element": "earth",
        "own_signs": ["Gemini", "Virgo"],
        "exaltation_sign": "Virgo",
        "exaltation_deg": 15.0,
        "debilitation_sign": "Pisces",
        "debilitation_deg": 15.0,
        "moolatrikona": ("Virgo", 15.0, 20.0),  # BPHS ch.3 v.51-54 (Santhanam tr., archive.org): 0-15 exaltation, 15-20 MT, 20-30 own
        "aspects": [7],
        "naisargika_bala_virupa": 25.71,
        "dig_bala_house": 1,
        "combustion_deg": 14.0,
        "combustion_deg_retro": 12.0,
        "vimshottari_years": 17,
    },
    "Jupiter": {
        "id": "PLANET_JUPITER",
        "sanskrit": "Guru",
        "tamil": "குரு",
        "tamil_aliases": ["குரு", "வியாழன்", "பிரகஸ்பதி"],
        "gem": "Yellow Sapphire",
        "metal": "Gold",
        "day": 3,
        "natural": "benefic",
        "gender": "male",
        "element": "ether",
        "own_signs": ["Sagittarius", "Pisces"],
        "exaltation_sign": "Cancer",
        "exaltation_deg": 5.0,
        "debilitation_sign": "Capricorn",
        "debilitation_deg": 5.0,
        "moolatrikona": ("Sagittarius", 0.0, 10.0),
        "aspects": [5, 7, 9],
        "naisargika_bala_virupa": 34.29,
        "dig_bala_house": 1,
        "combustion_deg": 11.0,
        "vimshottari_years": 16,
    },
    "Venus": {
        "id": "PLANET_VENUS",
        "sanskrit": "Shukra",
        "tamil": "சுக்கிரன்",
        "tamil_aliases": ["சுக்கிரன்", "சுக்ரன்", "வெள்ளி"],
        "gem": "Diamond",
        "metal": "Silver",
        "day": 4,
        "natural": "benefic",
        "gender": "female",
        "element": "water",
        "own_signs": ["Taurus", "Libra"],
        "exaltation_sign": "Pisces",
        "exaltation_deg": 27.0,
        "debilitation_sign": "Virgo",
        "debilitation_deg": 27.0,
        "moolatrikona": ("Libra", 0.0, 15.0),
        "aspects": [7],
        "naisargika_bala_virupa": 42.86,
        "dig_bala_house": 4,
        "combustion_deg": 10.0,
        "combustion_deg_retro": 8.0,
        "vimshottari_years": 20,
    },
    "Saturn": {
        "id": "PLANET_SATURN",
        "sanskrit": "Shani",
        "tamil": "சனி",
        "tamil_aliases": ["சனி", "சனீஸ்வரன்"],
        "gem": "Blue Sapphire",
        "metal": "Iron",
        "day": 5,
        "natural": "malefic",
        "gender": "neutral",
        "element": "air",
        "own_signs": ["Capricorn", "Aquarius"],
        "exaltation_sign": "Libra",
        "exaltation_deg": 20.0,
        "debilitation_sign": "Aries",
        "debilitation_deg": 20.0,
        "moolatrikona": ("Aquarius", 0.0, 20.0),
        "aspects": [3, 7, 10],
        "naisargika_bala_virupa": 8.57,
        "dig_bala_house": 7,
        "combustion_deg": 15.0,
        "vimshottari_years": 19,
    },
    "Rahu": {
        "id": "PLANET_RAHU",
        "sanskrit": "Rahu",
        "tamil": "ராகு",
        "tamil_aliases": ["ராகு"],
        "gem": "Hessonite",
        "metal": "Lead",
        "day": None,
        "natural": "malefic",
        "gender": "neutral",
        "element": "air",
        "own_signs": ["Aquarius"],  # later-assignment; not BPHS own-sign
        "exaltation_sign": "Taurus",  # contested; stored as variant
        "exaltation_deg": None,
        "debilitation_sign": "Scorpio",
        "debilitation_deg": None,
        "moolatrikona": None,
        "aspects": [5, 7, 9],  # common later practice, not universal in BPHS
        "naisargika_bala_virupa": None,
        "dig_bala_house": None,
        "combustion_deg": None,
        "vimshottari_years": 18,
    },
    "Ketu": {
        "id": "PLANET_KETU",
        "sanskrit": "Ketu",
        "tamil": "கேது",
        "tamil_aliases": ["கேது"],
        "gem": "Cat's Eye",
        "metal": "Lead",
        "day": None,
        "natural": "malefic",
        "gender": "neutral",
        "element": "fire",
        "own_signs": ["Scorpio"],
        "exaltation_sign": "Scorpio",
        "exaltation_deg": None,
        "debilitation_sign": "Taurus",
        "debilitation_deg": None,
        "moolatrikona": None,
        "aspects": [5, 7, 9],
        "naisargika_bala_virupa": None,
        "dig_bala_house": None,
        "combustion_deg": None,
        "vimshottari_years": 7,
    },
}

# BPHS Naisargika Maitri (natural friendship). Rahu/Ketu omitted in classical table.
NATURAL_FRIENDS = {
    "Sun": ["Moon", "Mars", "Jupiter"],
    "Moon": ["Sun", "Mercury"],
    "Mars": ["Sun", "Moon", "Jupiter"],
    "Mercury": ["Sun", "Venus"],
    "Jupiter": ["Sun", "Moon", "Mars"],
    "Venus": ["Mercury", "Saturn"],
    "Saturn": ["Mercury", "Venus"],
}
NATURAL_ENEMIES = {
    "Sun": ["Venus", "Saturn"],
    "Moon": [],
    "Mars": ["Mercury"],
    "Mercury": ["Moon"],
    "Jupiter": ["Mercury", "Venus"],
    "Venus": ["Sun", "Moon"],
    "Saturn": ["Sun", "Moon", "Mars"],
}
NATURAL_NEUTRAL = {
    "Sun": ["Mercury"],
    "Moon": ["Mars", "Jupiter", "Venus", "Saturn"],
    "Mars": ["Venus", "Saturn"],
    "Mercury": ["Mars", "Jupiter", "Saturn"],
    "Jupiter": ["Saturn"],
    "Venus": ["Mars", "Jupiter"],
    "Saturn": ["Jupiter"],
}

# Temporary friendship: 2,3,4,10,11,12 from a planet are temporary friends;
# 1,5,6,7,8,9 temporary enemies (BPHS / Phaladeepika).
TEMP_FRIEND_HOUSES = {2, 3, 4, 10, 11, 12}

VIMSHOTTARI_SEQUENCE = [
    "Ketu", "Venus", "Sun", "Moon", "Mars", "Rahu", "Jupiter", "Saturn", "Mercury"
]
VIMSHOTTARI_YEARS = {
    "Ketu": 7, "Venus": 20, "Sun": 6, "Moon": 10, "Mars": 7,
    "Rahu": 18, "Jupiter": 16, "Saturn": 19, "Mercury": 17,
}
VIMSHOTTARI_TOTAL = 120

# Surya Siddhanta combustion orbs (degrees of longitude from Sun).
# Venus/Mercury retrograde orbs stored separately. Saturn 15° vs 16° diverges;
# we adopt 15° (majority of compared modern computational sources) and log 16°.
COMBUSTION_ORBS = {
    "Moon": (12.0, 12.0),
    "Mars": (17.0, 17.0),
    "Mercury": (14.0, 12.0),
    "Jupiter": (11.0, 11.0),
    "Venus": (10.0, 8.0),
    "Saturn": (15.0, 15.0),
}

HOUSE_SIGNIFICATIONS = {
    1: {"en": "Self, body, personality, overall life", "ta": "தன்மை, உடல், ஆளுமை"},
    2: {"en": "Wealth, family, speech, food", "ta": "செல்வம், குடும்பம், பேச்சு, உணவு"},
    3: {"en": "Courage, siblings, communication, skills", "ta": "தைரியம், சகோதரர், தொடர்பு"},
    4: {"en": "Mother, home, property, education, emotional foundation", "ta": "தாய், வீடு, சொத்து, கல்வி"},
    5: {"en": "Intelligence, children, creativity, romance, past life merit", "ta": "புத்தி, பிள்ளைகள், புண்ணியம்"},
    6: {"en": "Disease, debts, enemies, competition, service", "ta": "நோய், கடன், எதிரி, சேவை"},
    7: {"en": "Marriage, spouse, partnerships", "ta": "திருமணம், துணை, கூட்டாண்மை"},
    8: {"en": "Longevity, transformations, inheritance, hidden matters", "ta": "ஆயுள், மாற்றம், மறைவானவை"},
    9: {"en": "Dharma, fortune, father/guru, higher learning, pilgrimage", "ta": "தர்மம், பாக்கியம், தந்தை/குரு"},
    10: {"en": "Career, profession, status, actions", "ta": "தொழில், பதவி, கர்மா"},
    11: {"en": "Gains, income, networks, fulfillment", "ta": "லாபம், வருமானம், நிறைவேற்றம்"},
    12: {"en": "Expenditure, foreign lands, isolation, moksha", "ta": "செலவு, வெளிநாடு, மோட்சம்"},
}

KARAKAS = {
    "Sun": ["father", "soul", "authority", "government"],
    "Moon": ["mother", "mind", "emotions", "public"],
    "Mars": ["siblings", "courage", "land", "surgery"],
    "Mercury": ["speech", "education", "trade", "intellect"],
    "Jupiter": ["children", "wisdom", "dharma", "wealth"],
    "Venus": ["marriage", "arts", "vehicles", "comforts"],
    "Saturn": ["longevity", "sorrow", "servitude", "old age"],
    "Rahu": ["foreign", "obsession", "unconventional"],
    "Ketu": ["moksha", "detachment", "occult"],
}

SIGN_LORDS = {
    "Aries": "Mars", "Taurus": "Venus", "Gemini": "Mercury", "Cancer": "Moon",
    "Leo": "Sun", "Virgo": "Mercury", "Libra": "Venus", "Scorpio": "Mars",
    "Sagittarius": "Jupiter", "Capricorn": "Saturn", "Aquarius": "Saturn",
    "Pisces": "Jupiter",
}
