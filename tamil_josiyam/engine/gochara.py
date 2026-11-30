"""Gochara / Peyarchi including Sade Sati phases vs natal Moon and Lagna."""

from __future__ import annotations

from datetime import datetime

from tamil_josiyam.data.rasis import RASI_BY_EN, rasi_from_longitude
from tamil_josiyam.data.gochara_tables import (
    SADE_SATI_HOUSES, SADE_SATI_PHASE, ASHTAMA_SANI_HOUSE,
    ARDHA_ASHTAMA_SANI_HOUSE, KANDAKA_SANI_DEFAULT, GURU_FAVOURABLE_FROM_MOON,
)
from tamil_josiyam.engine.chart import planet_map
from tamil_josiyam.engine.ephemeris import compute_positions, local_to_utc


def _house(from_rasi: str, to_rasi: str) -> int:
    a = RASI_BY_EN[from_rasi]["index"]
    b = RASI_BY_EN[to_rasi]["index"]
    return (b - a) % 12 + 1


def current_transits(chart: dict, when: datetime | None = None) -> dict:
    person = chart["person"]
    when = when or datetime.now()
    utc = local_to_utc(when, person["tz"])
    raw = compute_positions(utc, person["lat"], person["lon"],
                            ayanamsa_mode=chart["settings"]["ayanamsa_mode"],
                            node_type=chart["settings"]["node_type"])
    natal_moon = planet_map(chart)["Moon"]["rasi"]
    natal_lagna = chart["lagna"]["rasi"]
    trans = {}
    for name, b in raw["bodies"].items():
        rasi = rasi_from_longitude(b["sidereal_lon"])
        trans[name] = {
            "rasi": rasi["en"],
            "rasi_tamil": rasi["tamil"],
            "lon": b["sidereal_lon"],
            "house_from_moon": _house(natal_moon, rasi["en"]),
            "house_from_lagna": _house(natal_lagna, rasi["en"]),
            "retrograde": b["retrograde"],
        }
    sat_h = trans["Saturn"]["house_from_moon"]
    sade = sat_h in SADE_SATI_HOUSES
    phase = SADE_SATI_PHASE.get(sat_h)
    jup_h = trans["Jupiter"]["house_from_moon"]
    return {
        "when": when.isoformat(sep=" "),
        "transits": trans,
        "sade_sati": {
            "active": sade,
            "phase": phase,
            "saturn_from_moon": sat_h,
            "rule_id": "SADE_SATI_001",
        },
        "ashtama_sani": {"active": sat_h == ASHTAMA_SANI_HOUSE, "rule_id": "ASHTAMA_SANI_001"},
        "ardha_ashtama_sani": {"active": sat_h == ARDHA_ASHTAMA_SANI_HOUSE, "rule_id": "ARDHA_ASHTAMA_SANI_001"},
        "kandaka_sani": {
            "active": sat_h in KANDAKA_SANI_DEFAULT,
            "note": "Tamil Kandaka Sani is commonly 4th and 8th from natal Moon; some include 7th — not applied here.",
        },
        "guru_from_moon": jup_h,
        "guru_favourable": jup_h in GURU_FAVOURABLE_FROM_MOON,
        "rahu_from_moon": trans["Rahu"]["house_from_moon"],
    }
