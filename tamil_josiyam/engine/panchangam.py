"""Panchangam + Tamil solar calendar layer (sunrise-anchored)."""

from __future__ import annotations

from datetime import datetime, timedelta

from tamil_josiyam.data.nakshatras import nakshatra_from_longitude, NAKSHATRA_SPAN
from tamil_josiyam.data.rasis import rasi_from_longitude, TAMIL_SOLAR_MONTHS
from tamil_josiyam.data.tamil_calendar import (
    TITHI_NAMES, TITHI_TAMIL, YOGA_NAMES, INAUSPICIOUS_YOGAS, RIKTA_TITHIS,
    RAHU_KALAM_PART, YAMAGANDAM_PART, GULIKA_PART, CULTURAL_MONTH_NOTES,
    samvatsara_for_tamil_year_start, VISHTI_BHADRA, KARANA_SEQUENCE,
    KARANA_FIXED_KRISHNA15, KARANA_FIXED_SHUKLA1, SEASONS,
)
from tamil_josiyam.engine.ephemeris import compute_positions, local_to_utc, sunrise_sunset, lahiri_ayanamsa, julian_tt


def _tithi_index(sun: float, moon: float) -> tuple[int, float, str]:
    """Return 0-29 tithi index, elongation, paksha."""
    elong = (moon - sun) % 360.0
    idx = int(elong / 12.0)
    paksha = "shukla" if idx < 15 else "krishna"
    return idx, elong, paksha


def _tithi_name(idx: int, paksha: str) -> str:
    n = idx % 15
    if n == 14:
        return "Purnima" if paksha == "shukla" else "Amavasya"
    return TITHI_NAMES[n]


def _yoga_index(sun: float, moon: float) -> int:
    return int(((sun + moon) % 360.0) / NAKSHATRA_SPAN) % 27


def _karana(idx: int, elong: float) -> str:
    """Half-tithi karana. 60 karanas in a lunar month."""
    half = int(elong / 6.0)  # 0-59
    if half == 0:
        return KARANA_FIXED_SHUKLA1[0]
    if half >= 57:
        return KARANA_FIXED_KRISHNA15[half - 57]
    return KARANA_SEQUENCE[(half - 1) % 7]


def _eighth_window(sunrise: datetime, sunset: datetime, part_1idx: int) -> tuple[datetime, datetime]:
    span = (sunset - sunrise) / 8
    start = sunrise + span * (part_1idx - 1)
    return start, start + span


def abhijit_muhurta(sunrise: datetime, sunset: datetime) -> tuple[datetime, datetime]:
    """Abhijit is the 8th muhurta of 15 daytime muhurtas, centred on local noon."""
    day = sunset - sunrise
    muh = day / 15
    # 8th muhurta starts after 7 muhurtas
    start = sunrise + muh * 7
    return start, start + muh


def compute_panchangam(
    dt_local: datetime,
    tz_name: str,
    lat: float,
    lon: float,
    ayanamsa_mode: str = "lahiri",
) -> dict:
    ss = sunrise_sunset(dt_local, lat, lon, tz_name)
    sunrise, sunset = ss["sunrise"], ss["sunset"]
    if sunrise is None or sunset is None:
        # polar / failed: fall back to 06:00-18:00 local
        sunrise = dt_local.replace(hour=6, minute=0, second=0, microsecond=0)
        sunset = dt_local.replace(hour=18, minute=0, second=0, microsecond=0)
        note = "Sunrise/sunset lookup failed; 06:00–18:00 civil fallback used."
    else:
        note = None
        sunrise = sunrise.replace(tzinfo=None) if False else sunrise
        # keep tz-aware; convert naive dt_local comparisons carefully

    from datetime import timezone as _tz

    def positions_at(dt):
        utc = dt.astimezone(_tz.utc) if dt.tzinfo else local_to_utc(dt, tz_name)
        return compute_positions(utc, lat, lon, ayanamsa_mode=ayanamsa_mode)

    # Spec §3.10: daily limbs are sunrise-anchored. Query-time snapshot is extra.
    anchor = sunrise if sunrise is not None else dt_local
    q_sun = positions_at(anchor)
    q_now = positions_at(dt_local)
    sun = q_sun["bodies"]["Sun"]["sidereal_lon"]
    moon = q_sun["bodies"]["Moon"]["sidereal_lon"]
    tithi_i, elong, paksha = _tithi_index(sun, moon)
    yoga_i = _yoga_index(sun, moon)
    nak = nakshatra_from_longitude(moon)
    sun_rasi = rasi_from_longitude(sun)
    month = next(m for m in TAMIL_SOLAR_MONTHS if m["rasi"] == sun_rasi["en"])

    # Tamil year = Gregorian year of the last Chithirai (Sun entering Aries).
    if sun_rasi["index"] >= 9:  # Makara–Meena: still the previous Puthandu
        puthandu_year = dt_local.year - 1
    elif dt_local.month < 4:
        puthandu_year = dt_local.year - 1
    else:
        puthandu_year = dt_local.year

    sam = samvatsara_for_tamil_year_start(puthandu_year)
    uttara = sun_rasi["index"] in {9, 10, 11, 0, 1, 2}  # Makara to Mithuna

    wd = (sunrise or dt_local).weekday() if sunrise else dt_local.weekday()
    if sunrise and sunset:
        # use timezone-aware sunrise for weekday
        wd = sunrise.weekday()
        rahu = _eighth_window(sunrise, sunset, RAHU_KALAM_PART[wd])
        yama = _eighth_window(sunrise, sunset, YAMAGANDAM_PART[wd])
        gulika = _eighth_window(sunrise, sunset, GULIKA_PART[wd])
        abhijit = abhijit_muhurta(sunrise, sunset)
    else:
        rahu = yama = gulika = abhijit = (None, None)

    season = next((s for s in SEASONS if month["en"] in s[2]), None)
    cultural = CULTURAL_MONTH_NOTES.get(month["en"])

    karana = _karana(tithi_i, elong)
    yoga_name = YOGA_NAMES[yoga_i]

    def fmt(pair):
        a, b = pair
        if a is None:
            return None
        return {"start": a.isoformat(sep=" "), "end": b.isoformat(sep=" ")}

    return {
        "when": dt_local.isoformat(sep=" "),
        "sunrise": sunrise.isoformat(sep=" ") if sunrise else None,
        "sunset": sunset.isoformat(sep=" ") if sunset else None,
        "tithi": {
            "index": tithi_i + 1,
            "name": _tithi_name(tithi_i, paksha),
            "tamil": TITHI_TAMIL[tithi_i % 15],
            "paksha": paksha,
            "elongation_deg": elong,
            "rikta": (tithi_i % 15) + 1 in RIKTA_TITHIS,
        },
        "vara": {
            "weekday": wd,
            "en": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"][wd],
            "en_full": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][wd],
        },
        "nakshatra": {"en": nak["en"], "tamil": nak["tamil"], "pada": nak["pada"], "lord": nak["lord"]},
        "yoga": {"name": yoga_name, "inauspicious": yoga_name in INAUSPICIOUS_YOGAS},
        "karana": {"name": karana, "vishti": karana == VISHTI_BHADRA},
        "tamil_month": month,
        "tamil_year": sam,
        "puthandu_year": puthandu_year,
        "ayana": "Uttarayana" if uttara else "Dakshinayana",
        "season": {"ta": season[0], "en": season[1]} if season else None,
        "rahu_kalam": fmt(rahu),
        "yamagandam": fmt(yama),
        "gulika": fmt(gulika),
        "abhijit": fmt(abhijit),
        "moon_rasi": rasi_from_longitude(moon),
        "sun_rasi": sun_rasi,
        "moon_lon": moon,
        "sun_lon": sun,
        "cultural_month_note": cultural,
        "ayanamsa_deg": q_sun["meta"].ayanamsa_deg,
        "query_time_tithi_index": _tithi_index(
            q_now["bodies"]["Sun"]["sidereal_lon"], q_now["bodies"]["Moon"]["sidereal_lon"]
        )[0] + 1,
        "anchored_at": "sunrise",
        "note": note,
        "rule_ids": ["PANCHANGA_TITHI_001", "MUHURTHA_RAHUKALAM_001"],
    }
