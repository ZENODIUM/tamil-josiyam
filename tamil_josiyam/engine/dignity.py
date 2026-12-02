"""Dignity, combustion, Grah Maitri (natural + temporal + compound), aspects."""

from __future__ import annotations

from tamil_josiyam.data.planets import (
    PLANETS, NATURAL_FRIENDS, NATURAL_ENEMIES, NATURAL_NEUTRAL,
    TEMP_FRIEND_HOUSES, COMBUSTION_ORBS, SIGN_LORDS,
)
from tamil_josiyam.data.rasis import RASIS, RASI_BY_EN
from tamil_josiyam.engine.chart import planet_map


def _ang(a: float, b: float) -> float:
    return abs(((a - b + 180) % 360) - 180)


def dignity_of(planet: str, rasi: str, deg_in_sign: float) -> str:
    """BPHS degree bands: moolatrikona first, then exaltation sign, then own.

    Checking exaltation-sign before the MT band made the whole sign 'exalted'
    (Moon in Taurus never returned moolatrikona). Own-sign remainder after MT
    in an exaltation sign (Mercury Virgo 20 to 30°) is own, not exalted.
    """
    info = PLANETS[planet]
    mt = info.get("moolatrikona")
    if mt and mt[0] == rasi and mt[1] <= deg_in_sign < mt[2]:
        return "moolatrikona"
    if info.get("exaltation_sign") == rasi:
        if mt and mt[0] == rasi and deg_in_sign >= mt[2] and rasi in info.get("own_signs", []):
            return "own"
        return "exalted"
    if info.get("debilitation_sign") == rasi:
        return "debilitated"
    if rasi in info.get("own_signs", []):
        return "own"
    return "neutral"


def is_combust(planet: str, planet_lon: float, sun_lon: float, retrograde: bool) -> bool:
    if planet in {"Sun", "Rahu", "Ketu"}:
        return False
    orbs = COMBUSTION_ORBS.get(planet)
    if not orbs:
        return False
    orb = orbs[1] if retrograde else orbs[0]
    return _ang(planet_lon, sun_lon) <= orb


def natural_relation(a: str, b: str) -> str:
    if a in {"Rahu", "Ketu"} or b in {"Rahu", "Ketu"}:
        return "undefined_classical"
    if b in NATURAL_FRIENDS.get(a, []):
        return "friend"
    if b in NATURAL_ENEMIES.get(a, []):
        return "enemy"
    if b in NATURAL_NEUTRAL.get(a, []):
        return "neutral"
    return "undefined"


def temporal_relation(from_rasi_idx: int, other_rasi_idx: int) -> str:
    house = (other_rasi_idx - from_rasi_idx) % 12 + 1
    return "friend" if house in TEMP_FRIEND_HOUSES else "enemy"


def compound_relation(nat: str, tmp: str) -> str:
    if nat == "undefined_classical":
        return "undefined_classical"
    pair = {nat, tmp}
    if nat == "friend" and tmp == "friend":
        return "great_friend"
    if nat == "enemy" and tmp == "enemy":
        return "great_enemy"
    if pair == {"friend", "neutral"}:
        return "friend"
    if pair == {"enemy", "neutral"}:
        return "enemy"
    if pair == {"friend", "enemy"}:
        return "neutral"
    if nat == tmp == "neutral":
        return "neutral"
    return "neutral"


def parashari_aspects(from_planet: str, from_house: int, to_house: int) -> bool:
    """Whole sign house aspect. Special drishti: Mars 4/8, Jupiter 5/9, Saturn 3/10, all 7."""
    diff = (to_house - from_house) % 12
    if diff == 0:
        return False
    # house counted: 7th aspect is +6 houses (diff==6)
    special = PLANETS[from_planet]["aspects"]
    # convert aspect house number to diff: aspect 7 => diff 6
    diffs = {(a - 1) % 12 for a in special}
    return diff in diffs


def analyze_dignity(chart: dict) -> dict:
    pm = planet_map(chart)
    sun_lon = pm["Sun"]["sidereal_lon"]
    rows = []
    rasi_idx = {p["planet"]: RASI_BY_EN[p["rasi"]]["index"] for p in chart["planets"]}
    for p in chart["planets"]:
        name = p["planet"]
        dig = dignity_of(name, p["rasi"], p["degree_in_sign"])
        comb = is_combust(name, p["sidereal_lon"], sun_lon, p["retrograde"])
        rows.append({
            "planet": name,
            "rasi": p["rasi"],
            "house": p["house_whole_sign"],
            "dignity": dig,
            "combust": comb,
            "retrograde": p["retrograde"],
            "own_sign_lord": SIGN_LORDS[p["rasi"]],
        })

    maitri = []
    classic = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
    for a in classic:
        for b in classic:
            if a == b:
                continue
            nat = natural_relation(a, b)
            tmp = temporal_relation(rasi_idx[a], rasi_idx[b])
            maitri.append({
                "from": a, "to": b,
                "natural": nat, "temporary": tmp,
                "compound": compound_relation(nat, tmp),
            })

    aspects = []
    for a in chart["planets"]:
        for b in chart["planets"]:
            if a["planet"] == b["planet"]:
                continue
            if parashari_aspects(a["planet"], a["house_whole_sign"], b["house_whole_sign"]):
                aspects.append({"from": a["planet"], "to": b["planet"],
                                "from_house": a["house_whole_sign"], "to_house": b["house_whole_sign"]})

    return {"dignities": rows, "grah_maitri": maitri, "aspects": aspects}
