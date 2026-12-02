"""Vimshottari dasa: Mahadasha → Antardasha → Pratyantardasha → Sookshma."""

from __future__ import annotations

from datetime import datetime, timedelta

from tamil_josiyam.data.nakshatras import nakshatra_from_longitude
from tamil_josiyam.data.planets import VIMSHOTTARI_SEQUENCE, VIMSHOTTARI_YEARS, VIMSHOTTARI_TOTAL
from tamil_josiyam.engine.chart import planet_map

# Dasa year = mean tropical (Gregorian-like) year. Software differs here:
# 365.25 (Julian) and 360 (savana) are also used; the spread is under a day per century.
DASA_YEAR_DAYS = 365.2422


def _offset(lord: str, n: int) -> str:
    i = VIMSHOTTARI_SEQUENCE.index(lord)
    return VIMSHOTTARI_SEQUENCE[(i + n) % 9]


def _days(years: float) -> float:
    return years * DASA_YEAR_DAYS


def vimshottari_balance(moon_lon: float) -> dict:
    nak = nakshatra_from_longitude(moon_lon)
    lord = nak["lord"]
    remaining_frac = 1.0 - nak["fraction_elapsed"]
    total_years = VIMSHOTTARI_YEARS[lord]
    remaining_years = total_years * remaining_frac
    elapsed_years = total_years - remaining_years
    return {
        "nakshatra": nak["en"],
        "pada": nak["pada"],
        "lord": lord,
        "fraction_elapsed": nak["fraction_elapsed"],
        "mahadasha_years": total_years,
        "balance_years": remaining_years,
        "elapsed_years": elapsed_years,
    }


def _level_periods(start: datetime, parent_lord: str, parent_years: float, depth: int, max_depth: int):
    """Generate sub periods in Vimshottari order starting from parent_lord."""
    items = []
    t = start
    for i in range(9):
        lord = _offset(parent_lord, i)
        years = parent_years * VIMSHOTTARI_YEARS[lord] / VIMSHOTTARI_TOTAL
        end = t + timedelta(days=_days(years))
        node = {
            "lord": lord,
            "start": t,
            "end": end,
            "years": years,
            "level": depth,
        }
        if depth < max_depth:
            node["children"] = _level_periods(t, lord, years, depth + 1, max_depth)
        items.append(node)
        t = end
    return items


def _clip_tree(node: dict, t0: datetime) -> dict | None:
    """Drop periods that ended before t0; truncate the one that contains t0.

    Required so the birth-balance mahadasha keeps classical antardasha lengths
    (from the full mahadasha), instead of rescaling all nine into the remainder.
    """
    if node["end"] <= t0:
        return None
    n = {k: v for k, v in node.items() if k != "children"}
    if n["start"] < t0:
        n["start"] = t0
        n["years"] = (n["end"] - n["start"]).total_seconds() / (86400.0 * DASA_YEAR_DAYS)
    if "children" in node:
        kids = []
        for ch in node["children"]:
            clipped = _clip_tree(ch, t0)
            if clipped:
                kids.append(clipped)
        n["children"] = kids
    return n


def build_dasa(chart: dict, levels: int = 4, until_year: int | None = None) -> dict:
    moon = planet_map(chart)["Moon"]
    bal = vimshottari_balance(moon["sidereal_lon"])
    birth = datetime.fromisoformat(chart["person"]["dt_local"])
    # First mahadasha is the *remaining* portion of the birth-nakshatra lord,
    # but its antardashas must be taken from the full mahadasha timeline.
    first_lord = bal["lord"]
    first_years = bal["balance_years"]
    elapsed = bal["elapsed_years"]
    full_years = float(VIMSHOTTARI_YEARS[first_lord])
    periods = []
    full_start = birth - timedelta(days=_days(elapsed))
    full_first = {
        "lord": first_lord,
        "start": full_start,
        "end": full_start + timedelta(days=_days(full_years)),
        "years": full_years,
        "level": 1,
        "is_balance": True,
    }
    full_first["children"] = _level_periods(full_start, first_lord, full_years, 2, levels)
    first = _clip_tree(full_first, birth)
    if first is None:
        raise RuntimeError("Vimshottari balance clip produced an empty first mahadasha")
    first["is_balance"] = True
    if abs(first["years"] - first_years) > 1e-4:
        first["years"] = first_years
    periods.append(first)
    t = first["end"]
    lord = _offset(first_lord, 1)
    horizon = datetime(until_year, 12, 31) if until_year else birth.replace(year=birth.year + 120)
    while t < horizon:
        years = float(VIMSHOTTARI_YEARS[lord])
        end = t + timedelta(days=_days(years))
        node = {
            "lord": lord,
            "start": t,
            "end": end,
            "years": years,
            "level": 1,
            "is_balance": False,
        }
        node["children"] = _level_periods(t, lord, years, 2, levels)
        periods.append(node)
        t = end
        lord = _offset(lord, 1)
    return {
        "system": "Vimshottari",
        "balance": bal,
        "periods": periods,
        "year_length_days": DASA_YEAR_DAYS,
        "rule_id": "DASA_VIMSHOTTARI_001",
    }


def flatten_current(dasa: dict, at: datetime, depth: int = 4) -> list[dict]:
    """Return the nested lords active at `at`."""
    chain = []

    def walk(nodes, level):
        for n in nodes:
            if n["start"] <= at < n["end"] or (at == n["end"] and n is nodes[-1]):
                chain.append({
                    "level": n["level"],
                    "lord": n["lord"],
                    "start": n["start"].isoformat(sep=" "),
                    "end": n["end"].isoformat(sep=" "),
                    "years": n["years"],
                })
                if "children" in n and level < depth:
                    walk(n["children"], level + 1)
                return True
        return False

    walk(dasa["periods"], 1)
    return chain
