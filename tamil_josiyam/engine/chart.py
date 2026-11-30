"""Natal chart construction: D1 whole-sign, Chandra/Surya lagna, Bhava Chalit."""

from __future__ import annotations

from datetime import datetime

from tamil_josiyam.data.nakshatras import nakshatra_from_longitude
from tamil_josiyam.data.planets import PLANET_ORDER, SIGN_LORDS, HOUSE_SIGNIFICATIONS, KARAKAS
from tamil_josiyam.data.rasis import RASIS, rasi_from_longitude, house_from_lagna
from tamil_josiyam.engine.ephemeris import compute_positions, local_to_utc, to_dms


def build_chart(
    name: str,
    dt_local: datetime,
    tz_name: str,
    lat: float,
    lon: float,
    gender: str = "unspecified",
    time_confidence: str = "exact",
    ayanamsa_mode: str = "lahiri",
    node_type: str = "mean",
    place_name: str = "",
) -> dict:
    dt_utc = local_to_utc(dt_local, tz_name)
    raw = compute_positions(dt_utc, lat, lon, ayanamsa_mode=ayanamsa_mode, node_type=node_type)
    bodies = raw["bodies"]
    lagna_lon = raw["asc_sidereal"]
    lagna_rasi = rasi_from_longitude(lagna_lon)
    lagna_nak = nakshatra_from_longitude(lagna_lon)

    planets = []
    for pname in PLANET_ORDER:
        b = bodies[pname]
        lon_s = b["sidereal_lon"]
        rasi = rasi_from_longitude(lon_s)
        nak = nakshatra_from_longitude(lon_s)
        house = house_from_lagna(lagna_rasi["index"], rasi["index"])
        planets.append({
            "planet": pname,
            "sidereal_lon": lon_s,
            "dms": to_dms(lon_s),
            "rasi": rasi["en"],
            "rasi_tamil": rasi["tamil"],
            "degree_in_sign": rasi["degree_in_sign"],
            "nakshatra": nak["en"],
            "nakshatra_tamil": nak["tamil"],
            "pada": nak["pada"],
            "nakshatra_lord": nak["lord"],
            "house_whole_sign": house,
            "retrograde": b["retrograde"],
            "speed_deg_per_day": b["speed_deg_per_day"],
        })

    moon = next(p for p in planets if p["planet"] == "Moon")
    sun = next(p for p in planets if p["planet"] == "Sun")
    chandra_lagna_index = next(r["index"] for r in RASIS if r["en"] == moon["rasi"])
    surya_lagna_index = next(r["index"] for r in RASIS if r["en"] == sun["rasi"])

    lords = []
    for h in range(1, 13):
        rasi_idx = (lagna_rasi["index"] + h - 1) % 12
        rasi = RASIS[rasi_idx]
        lord = SIGN_LORDS[rasi["en"]]
        lord_pos = next(p for p in planets if p["planet"] == lord)
        lords.append({
            "house": h,
            "rasi": rasi["en"],
            "rasi_tamil": rasi["tamil"],
            "lord": lord,
            "lord_house": lord_pos["house_whole_sign"],
            "lord_rasi": lord_pos["rasi"],
            "signification_en": HOUSE_SIGNIFICATIONS[h]["en"],
            "signification_ta": HOUSE_SIGNIFICATIONS[h]["ta"],
        })

    # Bhava chalit: planet house from Placidus cusps (KP-style)
    cusps = raw["placidus_sidereal"]
    for p in planets:
        p["house_placidus"] = _house_from_cusps(p["sidereal_lon"], cusps)

    meta = raw["meta"]
    return {
        "person": {
            "name": name,
            "gender": gender,
            "dt_local": dt_local.isoformat(sep=" "),
            "dt_utc": dt_utc.isoformat(),
            "tz": tz_name,
            "lat": lat,
            "lon": lon,
            "place": place_name,
            "time_confidence": time_confidence,
        },
        "settings": {
            "ayanamsa_mode": ayanamsa_mode,
            "ayanamsa_deg": meta.ayanamsa_deg,
            "house_system_parashari": "whole_sign",
            "house_system_kp": "placidus",
            "node_type": node_type,
            "backend": meta.backend,
            "flags": meta.flags,
        },
        "lagna": {
            "lon": lagna_lon,
            "dms": to_dms(lagna_lon),
            "rasi": lagna_rasi["en"],
            "rasi_tamil": lagna_rasi["tamil"],
            "degree_in_sign": lagna_rasi["degree_in_sign"],
            "nakshatra": lagna_nak["en"],
            "pada": lagna_nak["pada"],
        },
        "mc": {"lon": raw["mc_sidereal"], "dms": to_dms(raw["mc_sidereal"])},
        "moon_rasi": moon["rasi"],
        "moon_nakshatra": moon["nakshatra"],
        "moon_pada": moon["pada"],
        "chandra_lagna": RASIS[chandra_lagna_index]["en"],
        "surya_lagna": RASIS[surya_lagna_index]["en"],
        "planets": planets,
        "lords": lords,
        "karakas": KARAKAS,
        "cusps_placidus": cusps,
        "julian_tt": raw["julian_tt"],
    }


def _house_from_cusps(lon: float, cusps: list[float]) -> int:
    """Planet is in house i if cusp[i-1] ≤ lon < cusp[i] along the zodiac."""
    for i in range(12):
        a = cusps[i]
        b = cusps[(i + 1) % 12]
        if a <= b:
            if a <= lon < b:
                return i + 1
        else:
            if lon >= a or lon < b:
                return i + 1
    return 1


def planet_map(chart: dict) -> dict:
    return {p["planet"]: p for p in chart["planets"]}
