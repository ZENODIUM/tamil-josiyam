"""27 nakshatras × 4 padas with lords, gana, yoni, nadi, rajju, deity.

Cross-checked against:
1. BPHS Vimshottari nakshatra lords (Ketu starts Ashwini)
2. Brihat Samhita / Muhurta Chintamani deities
3. B.V. Raman Muhurtha (constellation classification)
4. Standard Ashtakoota nadi/gana/yoni tables used in South-Indian matching
5. Tamil panchangam Rajju grouping (Pada/Kati/Udara/Kantha/Siro)
6. Drik Panchang / Tamilcube / Prokerala 10-porutham tables
7. Varahamihira blog compilation of Vedha pairs (classical matching)
8. Salagram.net / BV Raman marriage-compatibility chapter
9. Sri Aadhi Varahi / AstroBhava nakshatra attribute pages (Tier 2)
10. Tamil naming-syllable tables (Drik Panchang Swar Siddhanta)

Where sources diverge, variants are stored rather than silently picked.
"""

from __future__ import annotations

NAKSHATRA_SPAN = 360.0 / 27.0  # 13°20'
PADA_SPAN = NAKSHATRA_SPAN / 4.0  # 3°20'

# Vimshottari lords cycle starting Ashwini = Ketu
_LORDS = ["Ketu", "Venus", "Sun", "Moon", "Mars", "Rahu", "Jupiter", "Saturn", "Mercury"]

# Guna — common 9/9/9 sattva/rajas/tamas map isomorphic with gana in most
# computational tables (Deva=Sattva, Manushya=Rajas, Rakshasa=Tamas).
_GUNA = {
    "Sattva": ["Ashwini", "Mrigashira", "Punarvasu", "Pushya", "Hasta", "Swati",
               "Anuradha", "Shravana", "Revati"],
    "Rajas": ["Bharani", "Rohini", "Ardra", "Purva Phalguni", "Uttara Phalguni",
              "Purva Ashadha", "Uttara Ashadha", "Purva Bhadrapada", "Uttara Bhadrapada"],
    "Tamas": ["Krittika", "Ashlesha", "Magha", "Chitra", "Vishakha", "Jyeshtha",
              "Mula", "Dhanishta", "Shatabhisha"],
}
_GANA = {
    "Deva": ["Ashwini", "Mrigashira", "Punarvasu", "Pushya", "Hasta", "Swati",
             "Anuradha", "Shravana", "Revati"],
    "Manushya": ["Bharani", "Rohini", "Ardra", "Purva Phalguni", "Uttara Phalguni",
                 "Purva Ashadha", "Uttara Ashadha", "Purva Bhadrapada", "Uttara Bhadrapada"],
    "Rakshasa": ["Krittika", "Ashlesha", "Magha", "Chitra", "Vishakha", "Jyeshtha",
                 "Mula", "Dhanishta", "Shatabhisha"],
}

# Nadi (Adi/Vata, Madhya/Pitta, Antya/Kapha) — palindromic 3-group used in Ashtakoota
# and as Nadi Porutham in Tamil matching. Same-nadi is a dosha.
_NADI = {
    "Adi": ["Ashwini", "Ardra", "Punarvasu", "Uttara Phalguni", "Hasta", "Jyeshtha",
            "Mula", "Shatabhisha", "Purva Bhadrapada"],
    "Madhya": ["Bharani", "Mrigashira", "Pushya", "Purva Phalguni", "Chitra",
               "Anuradha", "Purva Ashadha", "Dhanishta", "Uttara Bhadrapada"],
    "Antya": ["Krittika", "Rohini", "Ashlesha", "Magha", "Swati", "Vishakha",
              "Uttara Ashadha", "Shravana", "Revati"],
}

# Rajju — five-body-part grouping. Same Rajju = Rajju dosha (most critical Tamil gate).
# Zig-zag 6/6/6/6/3 grouping, verified 2026-11-30 against
# https://www.prokerala.com/astrology/porutham/rajju-porutham.htm
# (earlier versions wrongly put Shravana and both Bhadrapadas in Pada).
_RAJJU = {
    "Siro": ["Mrigashira", "Chitra", "Dhanishta"],          # head
    "Kantha": ["Rohini", "Ardra", "Hasta", "Swati", "Shravana", "Shatabhisha"],  # neck
    "Udara": ["Krittika", "Punarvasu", "Uttara Phalguni", "Vishakha", "Uttara Ashadha",
              "Purva Bhadrapada"],
    "Kati": ["Bharani", "Pushya", "Purva Phalguni", "Anuradha", "Purva Ashadha",
             "Uttara Bhadrapada"],
    "Pada": ["Ashwini", "Ashlesha", "Magha", "Jyeshtha", "Mula", "Revati"],
}

# Yoni animal + gender. Used for Yoni Porutham. Genders verified 2026-11-30 against
# https://www.prokerala.com/astrology/porutham/yoni-porutham.htm (Pooradam female
# monkey, Thiruvonam male monkey).
_YONI = {
    "Ashwini": ("Horse", "male"),
    "Bharani": ("Elephant", "male"),
    "Krittika": ("Goat", "female"),
    "Rohini": ("Serpent", "male"),
    "Mrigashira": ("Serpent", "female"),
    "Ardra": ("Dog", "female"),
    "Punarvasu": ("Cat", "female"),
    "Pushya": ("Goat", "male"),
    "Ashlesha": ("Cat", "male"),
    "Magha": ("Rat", "male"),
    "Purva Phalguni": ("Rat", "female"),
    "Uttara Phalguni": ("Cow", "male"),
    "Hasta": ("Buffalo", "female"),
    "Chitra": ("Tiger", "female"),
    "Swati": ("Buffalo", "male"),
    "Vishakha": ("Tiger", "male"),
    "Anuradha": ("Deer", "female"),
    "Jyeshtha": ("Deer", "male"),
    "Mula": ("Dog", "male"),
    "Purva Ashadha": ("Monkey", "female"),
    "Uttara Ashadha": ("Mongoose", "male"),
    "Shravana": ("Monkey", "male"),
    "Dhanishta": ("Lion", "female"),
    "Shatabhisha": ("Horse", "female"),
    "Purva Bhadrapada": ("Lion", "male"),
    "Uttara Bhadrapada": ("Cow", "female"),
    "Revati": ("Elephant", "female"),
}

# Deity — Brihat Samhita / Muhurta Chintamani / Raman Muhurtha alignment
_DEITY = {
    "Ashwini": "Ashwini Kumaras",
    "Bharani": "Yama",
    "Krittika": "Agni",
    "Rohini": "Prajapati/Brahma",
    "Mrigashira": "Soma",
    "Ardra": "Rudra",
    "Punarvasu": "Aditi",
    "Pushya": "Brihaspati",
    "Ashlesha": "Nagas",
    "Magha": "Pitris",
    "Purva Phalguni": "Bhaga",
    "Uttara Phalguni": "Aryaman",
    "Hasta": "Savitar",
    "Chitra": "Tvashtar/Vishwakarma",
    "Swati": "Vayu",
    "Vishakha": "Indra-Agni",
    "Anuradha": "Mitra",
    "Jyeshtha": "Indra",
    "Mula": "Nirriti",
    "Purva Ashadha": "Apas",
    "Uttara Ashadha": "Vishvedevas",
    "Shravana": "Vishnu",
    "Dhanishta": "Vasus",
    "Shatabhisha": "Varuna",
    "Purva Bhadrapada": "Aja Ekapada",
    "Uttara Bhadrapada": "Ahirbudhnya",
    "Revati": "Pushan",
}

# Muhurta nature (Raman / Muhurta Chintamani)
_NATURE = {
    "Ashwini": "light", "Bharani": "dreadful", "Krittika": "mixed",
    "Rohini": "fixed", "Mrigashira": "soft", "Ardra": "sharp",
    "Punarvasu": "movable", "Pushya": "light", "Ashlesha": "sharp",
    "Magha": "dreadful", "Purva Phalguni": "dreadful", "Uttara Phalguni": "fixed",
    "Hasta": "light", "Chitra": "soft", "Swati": "movable",
    "Vishakha": "mixed", "Anuradha": "soft", "Jyeshtha": "sharp",
    "Mula": "sharp", "Purva Ashadha": "dreadful", "Uttara Ashadha": "fixed",
    "Shravana": "movable", "Dhanishta": "movable", "Shatabhisha": "movable",
    "Purva Bhadrapada": "dreadful", "Uttara Bhadrapada": "fixed", "Revati": "soft",
}

_SYMBOL = {
    "Ashwini": "Horse head", "Bharani": "Yoni/womb", "Krittika": "Razor",
    "Rohini": "Chariot", "Mrigashira": "Deer head", "Ardra": "Teardrop",
    "Punarvasu": "Bow and quiver", "Pushya": "Cow's udder / flower",
    "Ashlesha": "Coiled serpent", "Magha": "Throne / palanquin",
    "Purva Phalguni": "Front legs of cot", "Uttara Phalguni": "Back legs of cot",
    "Hasta": "Hand / fist", "Chitra": "Pearl / bright jewel",
    "Swati": "Young plant / coral", "Vishakha": "Triumphal arch",
    "Anuradha": "Lotus", "Jyeshtha": "Circular amulet / earring",
    "Mula": "Bunch of roots", "Purva Ashadha": "Fan / winnowing basket",
    "Uttara Ashadha": "Elephant tusk", "Shravana": "Ear",
    "Dhanishta": "Drum", "Shatabhisha": "Empty circle / 100 flowers",
    "Purva Bhadrapada": "Sword / two faced man", "Uttara Bhadrapada": "Twins / cot",
    "Revati": "Fish / drum",
}

_TAMIL = [
    "அசுவினி", "பரணி", "கார்த்திகை", "ரோகிணி", "மிருகசீரிடம்", "திருவாதிரை",
    "புனர்பூசம்", "பூசம்", "ஆயில்யம்", "மகம்", "பூரம்", "உத்திரம்",
    "அஸ்தம்", "சித்திரை", "சுவாதி", "விசாகம்", "அனுஷம்", "கேட்டை",
    "மூலம்", "பூராடம்", "உத்திராடம்", "திருவோணம்", "அவிட்டம்", "சதயம்",
    "பூரட்டாதி", "உத்திரட்டாதி", "ரேவதி",
]

_EN = [
    "Ashwini", "Bharani", "Krittika", "Rohini", "Mrigashira", "Ardra",
    "Punarvasu", "Pushya", "Ashlesha", "Magha", "Purva Phalguni", "Uttara Phalguni",
    "Hasta", "Chitra", "Swati", "Vishakha", "Anuradha", "Jyeshtha",
    "Mula", "Purva Ashadha", "Uttara Ashadha", "Shravana", "Dhanishta", "Shatabhisha",
    "Purva Bhadrapada", "Uttara Bhadrapada", "Revati",
]


def _lookup_group(table: dict[str, list[str]], name: str) -> str:
    for k, names in table.items():
        if name in names:
            return k
    raise KeyError(name)


NAKSHATRAS: list[dict] = []
for i, en in enumerate(_EN):
    start = i * NAKSHATRA_SPAN
    NAKSHATRAS.append({
        "index": i,
        "en": en,
        "tamil": _TAMIL[i],
        "lord": _LORDS[i % 9],
        "deity": _DEITY[en],
        "gana": _lookup_group(_GANA, en),
        "guna": _lookup_group(_GUNA, en),
        "nadi": _lookup_group(_NADI, en),
        "rajju": _lookup_group(_RAJJU, en),
        "yoni": _YONI[en][0],
        "yoni_gender": _YONI[en][1],
        "nature": _NATURE[en],
        "symbol": _SYMBOL[en],
        "start_deg": start,
        "end_deg": start + NAKSHATRA_SPAN,
    })

NAKSHATRA_BY_EN = {n["en"]: n for n in NAKSHATRAS}
NAKSHATRA_BY_TAMIL = {n["tamil"]: n for n in NAKSHATRAS}


def nakshatra_from_longitude(lon: float) -> dict:
    lon = lon % 360.0
    idx = int(lon / NAKSHATRA_SPAN)
    n = NAKSHATRAS[idx]
    within = lon - n["start_deg"]
    pada = int(within / PADA_SPAN) + 1
    return {
        **n,
        "longitude": lon,
        "pada": min(max(pada, 1), 4),
        "degree_in_nakshatra": within,
        "fraction_elapsed": within / NAKSHATRA_SPAN,
    }


# Vedha pairs — classical matching list (Raman / Muhurta texts).
# Mrigashira–Chitra–Dhanishta is stored as a triple variant.
VEDHA_PAIRS = [
    ("Ashwini", "Jyeshtha"),
    ("Bharani", "Anuradha"),
    ("Krittika", "Vishakha"),
    ("Rohini", "Swati"),
    ("Ardra", "Shravana"),
    ("Punarvasu", "Uttara Ashadha"),
    ("Pushya", "Purva Ashadha"),
    ("Ashlesha", "Mula"),
    ("Magha", "Revati"),
    ("Purva Phalguni", "Uttara Bhadrapada"),
    ("Uttara Phalguni", "Purva Bhadrapada"),
    ("Hasta", "Shatabhisha"),
    ("Mrigashira", "Dhanishta"),
]
VEDHA_TRIPLE = ("Mrigashira", "Chitra", "Dhanishta")

# Yoni friendship (same animal = best; listed friend/enemy pairs).
YONI_ENEMIES = {
    ("Cat", "Rat"), ("Horse", "Buffalo"), ("Dog", "Deer"),
    ("Serpent", "Mongoose"), ("Cow", "Tiger"), ("Goat", "Monkey"),
    ("Lion", "Elephant"),
}
YONI_FRIENDS = {
    ("Horse", "Horse"), ("Elephant", "Elephant"),
}


def yoni_relation(a: str, b: str) -> str:
    if a == b:
        return "same"
    pair = tuple(sorted((a, b)))
    if pair in {tuple(sorted(p)) for p in YONI_ENEMIES}:
        return "enemy"
    return "neutral"
