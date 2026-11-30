"""Related Tamil systems — kept in a separate namespace from Jyotisha rules."""

from __future__ import annotations

# Tamil/English numerology letter values (Chaldean-like for Latin; Tamil uyir-mei groups).
# Clearly labelled as NOT Jyotisha.

LATIN_CHALDEAN = {
    **dict.fromkeys(list("AIJQY"), 1),
    **dict.fromkeys(list("BKR"), 2),
    **dict.fromkeys(list("CGLS"), 3),
    **dict.fromkeys(list("DMT"), 4),
    **dict.fromkeys(list("EHNX"), 5),
    **dict.fromkeys(list("UVW"), 6),
    **dict.fromkeys(list("OZ"), 7),
    **dict.fromkeys(list("FP"), 8),
}

TAMIL_UYIR = {
    "அ": 1, "ஆ": 2, "இ": 3, "ஈ": 4, "உ": 5, "ஊ": 6, "எ": 7, "ஏ": 8, "ஐ": 9,
    "ஒ": 1, "ஓ": 2, "ஔ": 3,
}


def _digit_root(n: int) -> int:
    while n > 9:
        n = sum(int(c) for c in str(n))
    return n


def name_number(name: str) -> dict:
    latin = 0
    tamil = 0
    for ch in name.upper():
        if ch in LATIN_CHALDEAN:
            latin += LATIN_CHALDEAN[ch]
    for ch in name:
        if ch in TAMIL_UYIR:
            tamil += TAMIL_UYIR[ch]
    return {
        "system": "Related Tamil/Hindu systems — Numerology (not Jyotisha)",
        "latin_chaldean_sum": latin,
        "latin_root": _digit_root(latin) if latin else 0,
        "tamil_uyir_sum": tamil,
        "tamil_root": _digit_root(tamil) if tamil else 0,
        "caveat": "Numerology is a separate tradition from Jathagam. Do not blend into dasa/yoga results.",
    }


def birth_number(day: int) -> dict:
    return {
        "system": "Related — Numerology",
        "day": day,
        "root": _digit_root(day),
        "caveat": "Birth-number from calendar day only; not a graha calculation.",
    }


VASTU_ROOMS = {
    "northeast": {"ta": "ஈசான்யம்", "prefer": "Pooja / water", "avoid": "Toilet, kitchen"},
    "east": {"ta": "கிழக்கு", "prefer": "Entrance, bathroom (optional)", "avoid": "Heavy storage"},
    "southeast": {"ta": "அக்னி", "prefer": "Kitchen", "avoid": "Bedroom, pooja"},
    "south": {"ta": "தெற்கு", "prefer": "Bedroom", "avoid": "Main kitchen"},
    "southwest": {"ta": "நிருதி", "prefer": "Master bedroom, heavy items", "avoid": "Entrance, toilet"},
    "west": {"ta": "மேற்கு", "prefer": "Dining / study", "avoid": "Open drain"},
    "northwest": {"ta": "வாயு", "prefer": "Guest / garage", "avoid": "Master bedroom as only option"},
    "north": {"ta": "வடக்கு", "prefer": "Cash / living, entrance", "avoid": "Toilet in exact north-east corner"},
}


def vastu_guidance() -> dict:
    return {
        "system": "Related Tamil/Hindu systems — Vastu (not Jyotisha)",
        "rooms": VASTU_ROOMS,
        "caveat": "Vastu is a separate spatial tradition. Never retrieve these rules for a Jathagam yoga question.",
    }


NADI_EDUCATION = {
    "system": "Tamil Nadi Tradition — educational/reference only",
    "never": "This software will never generate or fabricate a Nadi leaf reading.",
    "distinction": {
        "nadi_porutham": "A marriage-matching factor inside Jyotisha porutham.",
        "nadi_jothidam": "Palm-leaf manuscript lookup at a Nadi centre, traditionally via thumb impression. Not computable.",
    },
    "traditions": ["Agastya Nadi", "Siva Nadi", "Bhrigu Nadi (related North/manuscript tradition)"],
    "how_it_differs": "Jathagam is calculated from birth data. Nadi Jothidam is individualized manuscript identification. There is no legitimate computational substitute.",
}
