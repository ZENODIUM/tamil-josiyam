"""Stitch deterministic chart facts into humanized 'what this says' lines.

No new astronomy. Uses stored karakas, house significations, dignity labels,
and rule interpretations only.
"""

from __future__ import annotations

from tamil_josiyam.data.glossary import lookup, localize
from tamil_josiyam.data.nakshatras import NAKSHATRA_BY_EN
from tamil_josiyam.data.planets import HOUSE_SIGNIFICATIONS, KARAKAS, PLANETS
from tamil_josiyam.data.rasis import RASI_BY_EN
from tamil_josiyam.data.rules_catalog import RULES
from tamil_josiyam.engine.dignity import dignity_of
from tamil_josiyam.engine.explainer import explain_firings

_DIG_EASY = {
    "exalted": ("in a very comfortable seat", "மிகவும் வசதியான இருக்கை"),
    "moolatrikona": ("in a strong home base", "வலுவான சொந்த இடம்"),
    "own": ("at home in this sign", "இந்த ராசியில் வீட்டில்"),
    "debilitated": ("working harder than usual here", "இங்கே வழக்கத்தைவிட கடினம்"),
    "neutral": ("in an ordinary seat", "சாதாரண இருக்கை"),
    "node": ("a shadow point, not a physical planet", "நிழல் புள்ளி; கிரகம் அல்ல"),
}

_TOPIC = {
    "Sun": ("being seen, duty, and father-figures", "காட்சி, கடமை, தந்தை"),
    "Moon": ("feelings, home, and mother-figures", "உணர்வு, வீடு, தாய்"),
    "Mars": ("courage, drive, and getting things done", "தைரியம், உந்துதல்"),
    "Mercury": ("talk, study, and clever work", "பேச்சு, படிப்பு"),
    "Jupiter": ("teachers, faith, and good counsel", "குரு, நம்பிக்கை"),
    "Venus": ("love, art, beauty, and comfort", "காதல், கலை, வசதி"),
    "Saturn": ("patience, duty, and long effort", "பொறுமை, கடமை"),
    "Rahu": ("the unusual, foreign, or ambitious", "அசாதாரணம், வெளிநாடு"),
    "Ketu": ("letting go, research, or inner focus", "விடுதல், ஆய்வு"),
}


def planet_label(planet: str, lang: str) -> str:
    rec = PLANETS.get(planet)
    if not rec:
        return planet
    return rec["tamil"] if lang == "ta" else planet


def rasi_label(en: str, lang: str) -> str:
    rec = RASI_BY_EN.get(en)
    if not rec:
        return en
    return rec["tamil"] if lang == "ta" else en


def nak_label(en: str, lang: str) -> str:
    rec = NAKSHATRA_BY_EN.get(en)
    if not rec:
        return en
    return rec["tamil"] if lang == "ta" else en


def _L(key: str, lang: str) -> dict | None:
    rec = lookup(key)
    return localize(rec, lang) if rec else None


def _dig_easy(dignity: str, lang: str) -> str:
    pair = _DIG_EASY.get(dignity) or _DIG_EASY["neutral"]
    return pair[1] if lang == "ta" else pair[0]


def _topic(planet: str, lang: str) -> str:
    pair = _TOPIC.get(planet)
    if not pair:
        return ", ".join(KARAKAS.get(planet, []))
    return pair[1] if lang == "ta" else pair[0]


def placement_says(planet: str, rasi: str, house: int, dignity: str, lang: str) -> str:
    p = planet_label(planet, lang)
    r = rasi_label(rasi, lang)
    h = HOUSE_SIGNIFICATIONS[house]
    htxt = h["ta"] if lang == "ta" else h["en"]
    seat = _dig_easy(dignity, lang)
    topic = _topic(planet, lang)
    if lang == "ta":
        return (
            f"{p} {r}-இல் இருக்கிறது. இது வாழ்க்கையின் «{htxt}» பகுதி "
            f"(பாவம் {house}). இங்கே இந்தக் கிரகம் {seat}. "
            f"பாரம்பரியத்தில் {p} {topic} பற்றிப் பேசும்."
        )
    return (
        f"{p} sits in {r}. That is the life-area of {htxt} (house {house}). "
        f"Here this planet is {seat}. Traditional reading uses {p} to talk about {topic}."
    )


def nakshatra_says(name: str, pada: int, lang: str) -> str:
    n = NAKSHATRA_BY_EN[name]
    label = nak_label(name, lang)
    lord = planet_label(n["lord"], lang)
    if lang == "ta":
        return (
            f"பிறப்பு நட்சத்திரம் {label}, பாதம் {pada} "
            f"(நான்கில் ஒரு கால்). இதன் அதிபதி {lord}. "
            f"கணம் {n['gana']} — மன இயல்புக்கான பழைய குறி. "
            f"குறியீடு: {n['symbol']}."
        )
    return (
        f"Birth star {label}, quarter {pada} of 4. Its period-lord is {lord}. "
        f"Gana {n['gana']} is an old temperament tag used in matching. "
        f"The star’s symbol is {n['symbol']}."
    )


def lagna_says(rasi: str, dms: str, lang: str) -> str:
    if lang == "ta":
        return (
            f"லக்னம் (எழுச்சி ராசி) {rasi_label(rasi, lang)} — "
            f"பிறந்த நேரத்தில் கிழக்கில் உதித்த ராசி ({dms}). "
            f"இது ‘நீங்கள் எப்படித் தெரிகிறீர்கள் / வாழ்க்கை எங்கிருந்து எண்ணப்படுகிறது’."
        )
    return (
        f"Lagna (rising sign) is {rasi_label(rasi, lang)} at {dms}. "
        f"That is the sign that was coming up in the east at birth — "
        f"how you come across, and where house 1 starts."
    )


def dignity_rows(chart: dict, lang: str) -> list[dict]:
    out = []
    for p in chart["planets"]:
        if p["planet"] in PLANETS and p["planet"] not in {"Rahu", "Ketu"}:
            dig = dignity_of(p["planet"], p["rasi"], p["degree_in_sign"])
        else:
            dig = "node"
        out.append({
            "planet": p["planet"],
            "rasi": p["rasi"],
            "house": p["house_whole_sign"],
            "dignity": dig,
            "text": placement_says(p["planet"], p["rasi"], p["house_whole_sign"], dig, lang),
        })
    return out


def yoga_paragraphs(yogas: list, lang: str) -> list[dict]:
    explained = explain_firings(yogas, lang)
    out = []
    for e in explained:
        rule = RULES.get(e["rule_id"])
        g = _L(e["rule_id"], lang)
        out.append({
            **e,
            "what": g["what"] if g else (rule.conditions[0] if rule else ""),
            "tells": g["tells"] if g else (rule.interpretation if rule else e["text"]),
            "conditions": list(rule.conditions) if rule else [],
            "source": rule.source if rule else "",
            "confidence": rule.confidence if rule else e.get("confidence"),
        })
    return out


def house_lord_says(row: dict, lang: str) -> str:
    sig = row["signification_ta"] if lang == "ta" else row["signification_en"]
    if lang == "ta":
        return (
            f"{row['house']}ஆம் பாவம் — {sig}. இந்தப் பகுதி "
            f"{rasi_label(row['rasi'], lang)} ராசியில் நிற்கிறது. "
            f"அதை நடத்தும் கிரகம் {planet_label(row['lord'], lang)}, "
            f"இப்போது {row['lord_house']}ஆம் பாவத்தில்."
        )
    return (
        f"House {row['house']} is the life-area of {sig}. "
        f"That area sits in {rasi_label(row['rasi'], lang)}. "
        f"Its manager is {planet_label(row['lord'], lang)}, currently in house {row['lord_house']}."
    )
