"""Jaimini: Chara Karakas, Arudha, Upapada. Labelled as Jaimini, not Parashari."""

from __future__ import annotations

from tamil_josiyam.data.planets import SIGN_LORDS
from tamil_josiyam.data.rasis import RASIS, RASI_BY_EN
from tamil_josiyam.engine.chart import planet_map

KARAKA_7 = ["Atmakaraka", "Amatyakaraka", "Bhratrikaraka", "Matrikaraka",
            "Putrakaraka", "Gnatikaraka", "Darakaraka"]
KARAKA_8 = KARAKA_7[:5] + ["Pitrikaraka"] + KARAKA_7[5:]  # 8-karaka inserts Pitri before Gnati


def chara_karakas(chart: dict, include_rahu: bool = False) -> dict:
    pm = planet_map(chart)
    names = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
    if include_rahu:
        names = names + ["Rahu"]
    rows = []
    for n in names:
        deg = pm[n]["degree_in_sign"]
        if n == "Rahu":
            deg = 30.0 - deg  # common 8-karaka Rahu exception
        rows.append((deg, n, pm[n]["rasi"]))
    rows.sort(reverse=True)
    labels = KARAKA_8 if include_rahu else KARAKA_7
    mapping = {labels[i]: {"planet": rows[i][1], "degree_in_sign": rows[i][0], "rasi": rows[i][2]}
               for i in range(len(labels))}
    return {
        "system": "Jaimini",
        "scheme": "8-karaka" if include_rahu else "7-karaka",
        "karakas": mapping,
        "note": "Chara karakas from degree-in-sign order, not fixed natural karakas.",
    }


def arudha(house: int, lord_house: int) -> int:
    """Count as many houses from the house as the lord is from the house.

    Exception used here (common Parasara/Jaimini practice): if the arudha falls
    in the house itself or the 7th from it, take the 10th from that computed point.
    """
    dist = (lord_house - house) % 12
    raw = (house - 1 + dist) % 12 + 1
    # wait: lord is `dist` houses ahead of house (0 if same).
    # Arudha = house + dist. If lord in house (dist 0), raw = house.
    raw = (house - 1 + dist) % 12 + 1
    # Actually if lord is in house h_l counted from house h: steps = (h_l - h) % 12
    steps = (lord_house - house) % 12
    raw = (house - 1 + steps) % 12 + 1
    # Standard: from the house, count the same number of signs as from house to lord.
    # If lord is 3rd from house, arudha is 3rd from lord = 5th from house? 
    # Count: house=1, lord in 4 => 4 signs from 1, then 4 more from 4 = 7. 
    # Formula: A = 2*lord_house - house (mod 12, 1-indexed)
    raw = ((2 * lord_house - house) - 1) % 12 + 1
    if raw == house or raw == ((house + 5) % 12 + 1):
        raw = ((raw + 9 - 1) % 12) + 1  # 10th from computed
    return raw


def bhava_arudhas(chart: dict) -> dict:
    lords = {l["house"]: l["lord_house"] for l in chart["lords"]}
    a = {f"A{h}": arudha(h, lords[h]) for h in range(1, 13)}
    # Upapada = arudha of 12th
    return {
        "system": "Jaimini",
        "arudhas": a,
        "arudha_lagna": a["A1"],
        "upapada": a["A12"],
        "note": "Jaimini arudha (A1–A12) and Upapada. Exception when AL falls in 1/7 is applied.",
    }
