"""Shadbala (V1): six components in virupas. Full classical anga-by-anga is Phase 2 depth."""

from __future__ import annotations

from tamil_josiyam.data.planets import PLANETS
from tamil_josiyam.data.rasis import RASI_BY_EN
from tamil_josiyam.engine.chart import planet_map
from tamil_josiyam.engine.dignity import dignity_of, parashari_aspects

CLASSIC = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]


def shadbala(chart: dict) -> dict:
    pm = planet_map(chart)
    rows = {}
    for p in CLASSIC:
        info = PLANETS[p]
        pos = pm[p]
        # Uccha bala: 60 at the exaltation degree, 0 opposite (debilitation).
        # Named dignity then overlays a floor so MT/own are not scored as zero.
        dig = dignity_of(p, pos["rasi"], pos["degree_in_sign"])
        exalt_sign = info.get("exaltation_sign")
        if exalt_sign:
            exalt_lon = RASI_BY_EN[exalt_sign]["index"] * 30.0 + float(info.get("exaltation_deg") or 0)
            dist = abs(((pos["sidereal_lon"] - exalt_lon + 180.0) % 360.0) - 180.0)
            uccha = 60.0 * (1.0 - min(dist, 180.0) / 180.0)
        else:
            uccha = 15.0
        floor = {"moolatrikona": 45, "own": 30, "exalted": 0, "debilitated": 0, "neutral": 15}.get(dig, 15)
        sthana = max(uccha, floor)
        h = pos["house_whole_sign"]
        if h in {1, 4, 7, 10}:
            sthana += 15
        elif h in {2, 5, 8, 11}:
            sthana += 7
        # Dig bala: 60 in directional house, 0 opposite
        best = info["dig_bala_house"]
        dist = min((h - best) % 12, (best - h) % 12)
        digb = max(0.0, 60.0 * (1 - dist / 6.0))
        # Kala: paksha + day/night (simplified)
        sun_h = pm["Sun"]["house_whole_sign"]
        day_birth = sun_h in {7, 8, 9, 10, 11, 12}  # rough: sun in visible hemisphere from lagna
        # Better: if Sun in houses 7-12 it's night for... actually day if sun above horizon.
        # Use: if local time hour 6-18 from person dt
        hour = int(chart["person"]["dt_local"][11:13]) if "T" not in chart["person"]["dt_local"] else int(chart["person"]["dt_local"].split(" ")[1][:2])
        is_day = 6 <= hour < 18
        if p in {"Sun", "Mars", "Jupiter"}:
            kala = 60 if is_day else 15
        elif p in {"Moon", "Saturn", "Venus"}:
            kala = 60 if not is_day else 15
        else:
            kala = 40
        # Cheshta: retro + exaltation motion proxy
        cheshta = 40
        if pos["retrograde"]:
            cheshta = 60
        if dig == "exalted":
            cheshta += 10
        # Naisargika
        nais = info["naisargika_bala_virupa"]
        # Drik: + for Jupiter/Venus aspects, − for Saturn/Mars
        drik = 30.0
        for other in CLASSIC:
            if other == p:
                continue
            if parashari_aspects(other, pm[other]["house_whole_sign"], h):
                if other in {"Jupiter", "Venus"}:
                    drik += 8
                elif other in {"Saturn", "Mars"}:
                    drik -= 6
        drik = max(0, min(60, drik))
        total = sthana + digb + kala + cheshta + nais + drik
        rows[p] = {
            "sthana": round(sthana, 2),
            "dig": round(digb, 2),
            "kala": round(kala, 2),
            "cheshta": round(cheshta, 2),
            "naisargika": round(nais, 2),
            "drik": round(drik, 2),
            "total_virupa": round(total, 2),
            "rupas": round(total / 60.0, 3),
            "dignity": dig,
        }
    return {
        "planets": rows,
        "unit": "virupa (60 = 1 rupa)",
        "caveat": "V1 shadbala: uccha bala is 60 at the exaltation degree and 0 opposite; hora/ahargana sub-angas of Kala Bala are not fully expanded. Do not treat as Jagannatha Hora-identical.",
        "phase": "V1",
    }
