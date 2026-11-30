"""Deterministic intent router. No LLM. Uses terminology aliases."""

from __future__ import annotations

from tamil_josiyam.data.terminology import normalize_query, INTENT_KEYWORDS


DOMAIN_AGENTS = [
    "jathagam", "dasa", "porutham", "muhurtham", "panchangam",
    "gochara", "yoga_dosha", "panchapakshi", "kp_prashna",
    "pariharam", "namakaranam", "nadi_education", "numerology", "vastu",
]


def route(text: str) -> dict:
    hits = normalize_query(text)
    domains = []
    for domain, keys in INTENT_KEYWORDS.items():
        if any(k in hits for k in keys):
            domains.append(domain)
    lowered = text.lower()
    extra = [
        ("porutham", ["porutham", "பொருத்தம்", "match", "marriage matching", "thirumana"]),
        ("jathagam", ["jathagam", "ஜாதகம்", "horoscope", "chart", "lagna", "லக்ன"]),
        ("dasa", ["dasa", "dasha", "thisai", "திசை", "bhukti", "புக்தி"]),
        ("gochara", ["sade sati", "ezharai", "ஏழரை", "peyarchi", "transit", "சனி பெயர்ச்சி"]),
        ("muhurtham", ["muhurth", "nalla neram", "முகூர்த்த", "auspicious"]),
        ("panchangam", ["panchang", "tithi", "rahu kalam", "பஞ்சாங்க"]),
        ("panchapakshi", ["pakshi", "பட்சி", "kazhugu", "mayil"]),
        ("kp_prashna", ["kp ", "sublord", "ruling planet", "prashna", "horary", "will i "]),
        ("nadi_education", ["nadi leaf", "olai", "agastya nadi", "ஓலை"]),
        ("namakaranam", ["name", "பெயர்", "namakaran"]),
        ("pariharam", ["parihar", "remedy", "பரிகார", "temple", "gemstone"]),
        ("numerology", ["numerolog", "எண்"]),
        ("vastu", ["vastu", "வாஸ்து"]),
        ("yoga_dosha", ["yoga", "dosha", "தோஷ", "manglik", "chevvai", "kalasarpa"]),
    ]
    for domain, keys in extra:
        if any(k in lowered or k in text for k in keys):
            if domain not in domains:
                domains.append(domain)
    if not domains:
        domains = ["jathagam"]
    return {
        "query": text,
        "canonical_hits": hits,
        "domains": domains,
        "note": "Intent router is classification only. Domain agents call the calculation engine; they never invent positions.",
    }
