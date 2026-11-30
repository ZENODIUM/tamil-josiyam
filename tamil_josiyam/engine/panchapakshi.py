"""Panchapakshi daily/hourly activity. Separate tradition from Jyotisha."""

from __future__ import annotations

from datetime import datetime, timedelta

from tamil_josiyam.data.nakshatras import NAKSHATRA_BY_EN
from tamil_josiyam.data.panchapakshi import (
    BIRTH_BIRD, BIRDS, ACTIVITIES, ACTIVITY_TA, BIRD_ORDER,
    DAY_FIRST_RULER, DEATH_WEEKDAYS, DAY_RULING, NIGHT_RULING,
)
from tamil_josiyam.engine.panchangam import compute_panchangam


def birth_bird(nakshatra: str, paksha: str) -> dict:
    idx = NAKSHATRA_BY_EN[nakshatra]["index"]
    paksha = "shukla" if paksha.lower().startswith("shuk") else "krishna"
    bird_id = BIRTH_BIRD[paksha][idx]
    meta = next(b for b in BIRDS if b["id"] == bird_id)
    return {**meta, "paksha": paksha, "nakshatra": nakshatra, "schema": "panchapakshi_nakshatra_paksha_v1"}


def _rotate(seq, n):
    n = n % len(seq)
    return seq[n:] + seq[:n]


def daily_table(dt_local: datetime, tz_name: str, lat: float, lon: float, bird_id: str) -> dict:
    p = compute_panchangam(dt_local, tz_name, lat, lon)
    wd = p["vara"]["weekday"]
    sunrise = datetime.fromisoformat(p["sunrise"]) if p["sunrise"] else dt_local.replace(hour=6)
    sunset = datetime.fromisoformat(p["sunset"]) if p["sunset"] else dt_local.replace(hour=18)
    # five equal day yamas + five equal night yamas
    day_span = (sunset - sunrise) / 5
    # next sunrise approx
    next_rise = sunrise + timedelta(days=1)
    night_span = (next_rise - sunset) / 5
    first = DAY_FIRST_RULER[wd]
    order = _rotate(BIRD_ORDER, BIRD_ORDER.index(first))
    # activity for a given bird in slot i: ruling, eating, walking, sleeping, dying cycling
    slots = []
    for i in range(5):
        start = sunrise + day_span * i
        end = start + day_span
        ruler = order[i]
        # relative activity of user's bird vs the slot ruler
        rel = (BIRD_ORDER.index(bird_id) - BIRD_ORDER.index(ruler)) % 5
        act = ACTIVITIES[rel]
        slots.append({
            "period": "day", "slot": i + 1,
            "start": start.isoformat(sep=" "), "end": end.isoformat(sep=" "),
            "ruling_bird": ruler, "your_activity": act, "your_activity_ta": ACTIVITY_TA[act],
        })
    night_first = order[0]  # continue cycle
    night_order = _rotate(order, 1)
    for i in range(5):
        start = sunset + night_span * i
        end = start + night_span
        ruler = night_order[i]
        rel = (BIRD_ORDER.index(bird_id) - BIRD_ORDER.index(ruler)) % 5
        act = ACTIVITIES[rel]
        slots.append({
            "period": "night", "slot": i + 1,
            "start": start.isoformat(sep=" "), "end": end.isoformat(sep=" "),
            "ruling_bird": ruler, "your_activity": act, "your_activity_ta": ACTIVITY_TA[act],
        })
    return {
        "tradition": "Panchapakshi Sastra (Tamil; separate from Parashari)",
        "bird": bird_id,
        "death_day": wd in DEATH_WEEKDAYS[bird_id],
        "day_ruling": wd in DAY_RULING[bird_id],
        "night_ruling": wd in NIGHT_RULING[bird_id],
        "slots": slots,
        "confidence": "medium",
        "caveat": "Birth-bird table matches IJAMTES/Clickastro. Hour-level yama rotation is a reconstructed computational sequence; palm-leaf recensions differ. Do not treat hours as unique sastra.",
    }
