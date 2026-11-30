"""Muhurtham: Tarabalam, Chandrabalam, event filters, calendar heatmap data."""

from __future__ import annotations

from datetime import datetime, timedelta

from tamil_josiyam.data.nakshatras import NAKSHATRA_BY_EN
from tamil_josiyam.data.rasis import RASI_BY_EN
from tamil_josiyam.data.muhurtham_tables import (
    TARA_NAMES, CHANDRA_STRONG, AMRITA_SIDDHI, SARVARTHA_SIDDHA,
    EVENT_RULES,
)
from tamil_josiyam.engine.panchangam import compute_panchangam


def tarabalam(janma_nak: str, day_nak: str) -> dict:
    a = NAKSHATRA_BY_EN[janma_nak]["index"]
    b = NAKSHATRA_BY_EN[day_nak]["index"]
    count = (b - a) % 27 + 1
    rem = count % 9
    name, good = TARA_NAMES[rem]
    return {"count": count, "remainder": rem, "tara": name, "favourable": good, "rule_id": "MUHURTHA_TARABALAM_001"}


def chandrabalam(janma_rasi: str, day_moon_rasi: str) -> dict:
    a = RASI_BY_EN[janma_rasi]["index"]
    b = RASI_BY_EN[day_moon_rasi]["index"]
    house = (b - a) % 12 + 1
    return {"house_from_natal_moon": house, "favourable": house in CHANDRA_STRONG, "rule_id": "MUHURTHA_CHANDRABALAM_001"}


def score_event(panch: dict, janma_nak: str, janma_rasi: str, event: str) -> dict:
    day_nak = panch["nakshatra"]["en"]
    moon_r = panch.get("moon_rasi") or {}
    day_rasi = moon_r["en"] if isinstance(moon_r, dict) and moon_r.get("en") else None
    if day_rasi is None:
        from tamil_josiyam.data.nakshatras import NAKSHATRA_BY_EN as N
        from tamil_josiyam.data.rasis import rasi_from_longitude
        day_rasi = rasi_from_longitude(N[day_nak]["start_deg"] + 6.66)["en"]
    tara = tarabalam(janma_nak, day_nak)
    chandra = chandrabalam(janma_rasi, day_rasi)
    rules = EVENT_RULES.get(event, EVENT_RULES["marriage"])
    reasons = []
    score = 0
    if tara["favourable"]:
        score += 2
        reasons.append(f"Tarabalam {tara['tara']}")
    else:
        reasons.append(f"Weak Tarabalam {tara['tara']}")
    if chandra["favourable"]:
        score += 2
        reasons.append("Chandrabalam strong")
    else:
        reasons.append("Chandrabalam weak")
    if panch["tithi"]["rikta"] and rules.get("avoid_rikta"):
        score -= 2
        reasons.append("Rikta tithi")
    if panch["karana"]["vishti"] and rules.get("avoid_vishti"):
        score -= 2
        reasons.append("Vishti/Bhadra karana")
    if panch["yoga"]["inauspicious"]:
        score -= 1
        reasons.append(f"Inauspicious yoga {panch['yoga']['name']}")
    month = panch["tamil_month"]["en"]
    if day_nak in set(rules.get("prefer_nakshatra", [])):
        score += 2
        reasons.append(f"Preferred nakshatra for {event}")
    if day_nak in set(rules.get("avoid_nakshatra", [])):
        score -= 2
        reasons.append(f"Nakshatra generally avoided for {event}")
    if month in rules.get("cultural_avoid_months", []):
        score -= 2
        reasons.append(f"{month} — cultural/convention avoid for {event}")
    if month in rules.get("prefer_months", []):
        score += 1
        reasons.append(f"{month} preferred for {event}")
    if day_nak in SARVARTHA_SIDDHA.get(panch["vara"]["weekday"], set()):
        score += 1
        reasons.append("Sarvartha Siddhi Yoga (Prokerala/Shubh Panchang cluster)")
    if AMRITA_SIDDHI.get(panch["vara"]["weekday"]) == day_nak:
        score += 1
        reasons.append("Amrita Siddhi Yoga (Drik/Prokerala: Mon=Mrigashira)")
    return {
        "score": score,
        "tara": tara,
        "chandra": chandra,
        "reasons": reasons,
        "event": event,
        "rule_id": rules["rule_id"],
        "date": panch["when"],
        "tamil_month": panch["tamil_month"],
        "nakshatra": day_nak,
        "tithi": panch["tithi"]["name"],
        "rahu_kalam": panch["rahu_kalam"],
    }


def search_muhurtham(
    start: datetime,
    days: int,
    tz_name: str,
    lat: float,
    lon: float,
    janma_nak: str,
    janma_rasi: str,
    event: str = "marriage",
) -> list[dict]:
    out = []
    for i in range(days):
        d = start + timedelta(days=i)
        noon = d.replace(hour=12, minute=0, second=0, microsecond=0)
        p = compute_panchangam(noon, tz_name, lat, lon)
        out.append(score_event(p, janma_nak, janma_rasi, event))
    out.sort(key=lambda x: x["score"], reverse=True)
    return out
