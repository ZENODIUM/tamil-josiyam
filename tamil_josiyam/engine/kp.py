"""Krishnamurti Paddhati: Placidus cusps, star/sub lords, Ruling Planets.

Do not blend KP claims with Parashari output without labels.
"""

from __future__ import annotations

from datetime import datetime

from tamil_josiyam.data.nakshatras import NAKSHATRA_SPAN, nakshatra_from_longitude
from tamil_josiyam.data.planets import VIMSHOTTARI_SEQUENCE, VIMSHOTTARI_YEARS, VIMSHOTTARI_TOTAL
from tamil_josiyam.data.planets import SIGN_LORDS
from tamil_josiyam.data.rasis import rasi_from_longitude
from tamil_josiyam.engine.ephemeris import compute_positions, local_to_utc


def _sub_lord(lon: float) -> dict:
    nak = nakshatra_from_longitude(lon)
    star_lord = nak["lord"]
    # Position within nakshatra in minutes of arc (800' total)
    within_deg = nak["degree_in_nakshatra"]
    within_min = within_deg * 60.0
    # Subs in vimshottari order starting at star lord
    t = 0.0
    for i in range(9):
        lord = VIMSHOTTARI_SEQUENCE[(VIMSHOTTARI_SEQUENCE.index(star_lord) + i) % 9]
        span = VIMSHOTTARI_YEARS[lord] / VIMSHOTTARI_TOTAL * 800.0
        if within_min < t + span or i == 8:
            return {
                "nakshatra": nak["en"],
                "star_lord": star_lord,
                "sub_lord": lord,
                "pada": nak["pada"],
            }
        t += span
    return {"nakshatra": nak["en"], "star_lord": star_lord, "sub_lord": star_lord, "pada": nak["pada"]}


def kp_chart(dt_local: datetime, tz_name: str, lat: float, lon: float, ayanamsa_mode: str = "kp") -> dict:
    utc = local_to_utc(dt_local, tz_name)
    raw = compute_positions(utc, lat, lon, ayanamsa_mode=ayanamsa_mode, node_type="mean")
    planets = []
    for name, b in raw["bodies"].items():
        sub = _sub_lord(b["sidereal_lon"])
        rasi = rasi_from_longitude(b["sidereal_lon"])
        planets.append({
            "planet": name,
            "lon": b["sidereal_lon"],
            "rasi": rasi["en"],
            "sign_lord": SIGN_LORDS[rasi["en"]],
            **sub,
            "retrograde": b["retrograde"],
        })
    cusps = []
    for i, cl in enumerate(raw["placidus_sidereal"], start=1):
        sub = _sub_lord(cl)
        rasi = rasi_from_longitude(cl)
        cusps.append({
            "cusp": i,
            "lon": cl,
            "rasi": rasi["en"],
            "sign_lord": SIGN_LORDS[rasi["en"]],
            **sub,
        })
    # Ruling planets
    lagna_sub = _sub_lord(raw["asc_sidereal"])
    moon = next(p for p in planets if p["planet"] == "Moon")
    day_lord = ["Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Sun"][dt_local.weekday()]
    rp = {
        "day_lord": day_lord,
        "lagna_star_lord": lagna_sub["star_lord"],
        "lagna_sub_lord": lagna_sub["sub_lord"],
        "moon_star_lord": moon["star_lord"],
        "moon_sub_lord": moon["sub_lord"],
        "lagna_sign_lord": SIGN_LORDS[rasi_from_longitude(raw["asc_sidereal"])["en"]],
    }
    rp_set = list(dict.fromkeys([
        rp["day_lord"], rp["lagna_star_lord"], rp["moon_star_lord"],
        rp["lagna_sign_lord"], rp["lagna_sub_lord"], rp["moon_sub_lord"],
    ]))
    return {
        "system": "KP",
        "label": "Krishnamurti Paddhati — not Parashari",
        "ayanamsa_mode": ayanamsa_mode,
        "planets": planets,
        "cusps": cusps,
        "ruling_planets": rp,
        "rp_set": rp_set,
        "rule_ids": ["KP_SUBLORD_001", "KP_RP_001"],
        "ayanamsa_flag": raw["meta"].flags,
    }


def prashna_kp(dt_local: datetime, tz_name: str, lat: float, lon: float, question: str = "") -> dict:
    k = kp_chart(dt_local, tz_name, lat, lon, ayanamsa_mode="kp")
    k["question"] = question
    k["note"] = "Horary chart for the moment of judgment. Number-Prashna (1–249) is not simulated unless a number is supplied."
    return k
