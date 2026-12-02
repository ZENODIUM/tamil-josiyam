"""Versioned Tamil porutham tables (spec §3.12).

Schema `tamil_10_standard_v1` is the common 10-factor Tamil list.
Schema `extended_12_v1` adds Nadi + Dasa-sandhi flag as extra scored rows
(Nadi is marriage-matching only, not Nadi Jothidam).

Sources compared (≥10):
1. B.V. Raman, Muhurtha / marriage-compatibility chapters
2. Salagram.net synastry compilation of Raman
3. Varahamihira.blogspot marriage compatibility (classical kuta list)
4. Tamilcube Astrology 10 porutham
5. Drik Panchang kuta / naming (Tier 2 computational)
6. Prokerala / FindYourFate 10-porutham counting lists
7. Telugu Panchangam daily jathaka-porutham (South-Indian 10)
8. RVA Rajju / Dina tables
9. Daanyam / Tamil Porutham practitioner guides (Tier 3, cross-check only)
10. Jataka Parijata / later matching commentaries as cited in Raman
"""

from __future__ import annotations

from .nakshatras import NAKSHATRA_BY_EN, VEDHA_PAIRS, VEDHA_TRIPLE, yoni_relation
from .planets import NATURAL_FRIENDS, NATURAL_ENEMIES, NATURAL_NEUTRAL, SIGN_LORDS
from .rasis import RASIS, RASI_BY_EN

PORUTHAM_SCHEMAS = {
    "tamil_10_standard_v1": [
        "dina", "gana", "mahendra", "sthree_deergha", "yoni",
        "rasi", "rasi_adhipathi", "vasya", "rajju", "vedha",
    ],
    "extended_12_v1": [
        "dina", "gana", "mahendra", "sthree_deergha", "yoni",
        "rasi", "rasi_adhipathi", "vasya", "rajju", "vedha",
        "nadi", "shashtashtama_flag",
    ],
}

# Dina: count bride→groom inclusive, remainder after /9 in {2,4,6,8,0} is the
# Raman/Ashtakoota Dina rule. Tamil lists often also accept extra counts
# 11,13,15,18,20,24,26 as the raw count (not remainder). We store both.
DINA_REMAINDERS_GOOD = {2, 4, 6, 8, 0}
DINA_COUNTS_TAMIL_EXTRA = {2, 4, 6, 8, 9, 11, 13, 15, 18, 20, 24, 26}

MAHENDRA_COUNTS = {4, 7, 10, 13, 16, 19, 22, 25}

# Sthree Deergha: count from bride's star to groom's star must EXCEED 13
# ("If the boys star counted from girl star exceeds 13, there is Stree Deergha
# Porutham" — prokerala.com/astrology/porutham/stree-deerga-porutham.htm, 2026-11-30).
# "Beyond the 9th" (count >= 10) is kept as an unverified variant.
STHREE_DEERGHA_MIN_DEFAULT = 14
STHREE_DEERGHA_MIN_VARIANT_BEYOND_9 = 10

# Vasya — two tables. Raman (North/common computational) vs Tamil rasi-vasya.
# Default for tamil_10_standard_v1: RAMAN_VASYA (computational). Tamil rasi-vasya
# tables diverge and are flagged in the rule note — not silently substituted.
RAMAN_VASYA = {
    "Aries": ["Leo", "Scorpio"],
    "Taurus": ["Cancer", "Libra"],
    "Gemini": ["Virgo"],
    "Cancer": ["Scorpio", "Sagittarius"],
    "Leo": ["Libra"],
    "Virgo": ["Pisces", "Gemini"],
    "Libra": ["Capricorn", "Virgo"],
    "Scorpio": ["Cancer"],
    "Sagittarius": ["Pisces"],
    "Capricorn": ["Aries", "Aquarius"],
    "Aquarius": ["Aries"],
    "Pisces": ["Capricorn"],
}

# Tamil rasi-vasya (default). Verified 2026-11-30 against
# prokerala.com/astrology/porutham/vasya-porutham.htm: Libra → Capricorn only,
# Scorpio → Cancer, Virgo. The page lists are not symmetric and do not say which
# side is checked; the engine accepts the pair if either side lists the other.
TAMIL_VASYA = {
    "Aries": ["Leo", "Scorpio"],
    "Taurus": ["Cancer", "Libra"],
    "Gemini": ["Virgo"],
    "Cancer": ["Scorpio", "Sagittarius"],
    "Leo": ["Libra"],
    "Virgo": ["Gemini", "Pisces"],
    "Libra": ["Capricorn"],
    "Scorpio": ["Cancer", "Virgo"],
    "Sagittarius": ["Pisces"],
    "Capricorn": ["Aries", "Aquarius"],
    "Aquarius": ["Aries"],
    "Pisces": ["Capricorn"],
}

# MarriageLife Tamil extra: Libra also lists Virgo (closer to Raman).
TAMIL_VASYA_LIBRA_INCLUDES_VIRGO = True


# Compatibility-beyond-marriage weighting profiles (spec item 19)
WEIGHT_PROFILES = {
    "marriage": {
        "rajju": 2.0, "vedha": 2.0, "gana": 1.5, "yoni": 1.5, "dina": 1.2,
        "rasi": 1.2, "nadi": 1.5, "mahendra": 1.0, "sthree_deergha": 1.0,
        "rasi_adhipathi": 1.3, "vasya": 1.0,
    },
    "business": {
        "rasi_adhipathi": 2.0, "gana": 1.5, "dina": 1.2, "vasya": 1.5,
        "rajju": 0.5, "vedha": 0.8, "yoni": 0.3, "nadi": 0.5,
        "mahendra": 0.5, "sthree_deergha": 0.3, "rasi": 1.2,
    },
    "friend": {
        "gana": 2.0, "dina": 1.5, "vasya": 1.5, "rasi_adhipathi": 1.2,
        "rajju": 0.4, "vedha": 0.6, "yoni": 0.4, "nadi": 0.4,
        "mahendra": 0.5, "sthree_deergha": 0.3, "rasi": 1.0,
    },
    "employer_employee": {
        "rasi_adhipathi": 2.0, "gana": 1.3, "dina": 1.2, "vasya": 1.5,
        "rajju": 0.4, "vedha": 0.5, "yoni": 0.2, "nadi": 0.3,
        "mahendra": 0.4, "sthree_deergha": 0.2, "rasi": 1.0,
    },
}


def count_nakshatras(from_name: str, to_name: str) -> int:
    a = NAKSHATRA_BY_EN[from_name]["index"]
    b = NAKSHATRA_BY_EN[to_name]["index"]
    return (b - a) % 27 + 1


def count_rasis(from_en: str, to_en: str) -> int:
    a = RASI_BY_EN[from_en]["index"]
    b = RASI_BY_EN[to_en]["index"]
    return (b - a) % 12 + 1
