"""Bhinnashtakavarga + Sarvashtakavarga. Totals must be 48/49/39/54/56/52/39 and 337."""

from __future__ import annotations

from tamil_josiyam.data.ashtakavarga import BHINNA, EXPECTED_TOTALS, SAV_TOTAL
from tamil_josiyam.data.rasis import RASIS, RASI_BY_EN
from tamil_josiyam.engine.chart import planet_map


def _idx(rasi: str) -> int:
    return RASI_BY_EN[rasi]["index"]


def compute_ashtakavarga(chart: dict) -> dict:
    pm = planet_map(chart)
    contrib_sign = {
        "Sun": _idx(pm["Sun"]["rasi"]),
        "Moon": _idx(pm["Moon"]["rasi"]),
        "Mars": _idx(pm["Mars"]["rasi"]),
        "Mercury": _idx(pm["Mercury"]["rasi"]),
        "Jupiter": _idx(pm["Jupiter"]["rasi"]),
        "Venus": _idx(pm["Venus"]["rasi"]),
        "Saturn": _idx(pm["Saturn"]["rasi"]),
        "Lagna": _idx(chart["lagna"]["rasi"]),
    }
    bhinna = {}
    for target, table in BHINNA.items():
        bindus = [0] * 12
        for contrib, houses in table.items():
            base = contrib_sign[contrib]
            for h in houses:
                sign = (base + h - 1) % 12
                bindus[sign] += 1
        total = sum(bindus)
        if total != EXPECTED_TOTALS[target]:
            raise AssertionError(f"{target} BAV total {total} != {EXPECTED_TOTALS[target]}")
        bhinna[target] = bindus
    sav = [sum(bhinna[p][i] for p in bhinna) for i in range(12)]
    if sum(sav) != SAV_TOTAL:
        raise AssertionError(f"SAV {sum(sav)} != {SAV_TOTAL}")
    named = {RASIS[i]["en"]: sav[i] for i in range(12)}
    return {
        "bhinna": bhinna,
        "sarva": sav,
        "sarva_named": named,
        "totals": {k: sum(v) for k, v in bhinna.items()},
        "sav_total": sum(sav),
        "average": SAV_TOTAL / 12.0,
        "rule_source": "BPHS / Raman Ashtakavarga tables",
    }


def trikona_reduction(bindus: list[int]) -> list[int]:
    """Trikona sodhana: in each trine group, subtract the minimum from all three."""
    out = bindus[:]
    for start in range(4):
        grp = [start, (start + 4) % 12, (start + 8) % 12]
        m = min(out[i] for i in grp)
        for i in grp:
            out[i] -= m
    return out
