"""Dosha detection with cancellation. Schools disagree. UI must say so."""

from __future__ import annotations

from tamil_josiyam.data.planets import PLANETS
from tamil_josiyam.data.rules_catalog import KALASARPA_TYPES
from tamil_josiyam.data.rasis import RASI_BY_EN
from tamil_josiyam.engine.chart import planet_map
from tamil_josiyam.engine.dignity import parashari_aspects, dignity_of
from tamil_josiyam.schema import RuleFiring

# Tamil Chevvai dosham: Mars in 1, 2, 4, 7, 8, 12 from lagna, Moon or Venus
# (astrology.tamilcube.com/porutham, 2026-11-30). Prokerala's manglik page lists
# 2, 4, 7, 8, 12 only; North-Indian Manglik lists drop the 2nd.
KUJA_HOUSES_TAMIL = {1, 2, 4, 7, 8, 12}
KUJA_HOUSES_PROKERALA = {2, 4, 7, 8, 12}
KUJA_HOUSES_NORTH = {1, 4, 7, 8, 12}
TRUE_PLANETS = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]


def detect_chevvai(chart: dict, include_2nd: bool = True) -> dict:
    """include_2nd=True: Tamil list {1,2,4,7,8,12}; False: North-Indian {1,4,7,8,12}."""
    pm = planet_map(chart)
    mars = pm["Mars"]
    houses = KUJA_HOUSES_TAMIL if include_2nd else KUJA_HOUSES_NORTH
    from_lagna = mars["house_whole_sign"] in houses
    moon_h = pm["Moon"]["house_whole_sign"]
    from_moon = ((mars["house_whole_sign"] - moon_h) % 12 + 1) in houses
    ven_h = pm["Venus"]["house_whole_sign"]
    from_venus = ((mars["house_whole_sign"] - ven_h) % 12 + 1) in houses

    bhangas = []
    dig = dignity_of("Mars", mars["rasi"], mars["degree_in_sign"])
    if dig in {"own", "exalted", "moolatrikona"}:
        bhangas.append({"id": "BHANGA_KUJA_OWN_EXALT", "text": f"Mars dignity={dig}"})
    # Jupiter aspect / conjunction
    jup = pm["Jupiter"]
    if jup["rasi"] == mars["rasi"] or parashari_aspects("Jupiter", jup["house_whole_sign"], mars["house_whole_sign"]):
        bhangas.append({"id": "BHANGA_KUJA_JUPITER", "text": "Jupiter conjuncts or aspects Mars"})
    if chart["lagna"]["rasi"] in {"Cancer", "Leo"}:
        bhangas.append({"id": "BHANGA_KUJA_YOGAKARAKA", "text": "Mars is yogakaraka for Cancer/Leo Lagna"})
    # Jataka Chandrika house-sign cancellations (partial set, cited)
    jc = {
        1: {"Aries", "Leo", "Aquarius"},
        2: {"Aries", "Scorpio", "Gemini", "Virgo"},
        4: {"Aries", "Scorpio", "Taurus", "Libra"},
        7: {"Cancer", "Capricorn"},
        8: {"Sagittarius", "Pisces"},
        12: {"Taurus", "Libra"},
    }
    if mars["house_whole_sign"] in jc and mars["rasi"] in jc[mars["house_whole_sign"]]:
        bhangas.append({
            "id": "BHANGA_KUJA_JATAKA_CHANDRIKA",
            "text": f"Jataka Chandrika sign house cancel: Mars {mars['rasi']} in house {mars['house_whole_sign']}",
        })

    present = from_lagna
    cancelled = present and bool(bhangas)
    return {
        "present_from_lagna": from_lagna,
        "present_from_moon": from_moon,
        "present_from_venus": from_venus,
        "mars_house": mars["house_whole_sign"],
        "mars_rasi": mars["rasi"],
        "include_2nd_house": include_2nd,
        "bhangas": bhangas,
        "cancelled": cancelled,
        "active": present and not cancelled,
        "disclaimer": "Chevvai/Manglik rules disagree between schools. Cancellation is mandatory to check. Not a universal fact.",
        "rule_id": "CHEVVAI_DOSHA_001",
        "firing": RuleFiring(
            "CHEVVAI_DOSHA_001", present,
            {"from_lagna": from_lagna, "from_moon": from_moon, "from_venus": from_venus, "bhangas": bhangas},
            cancelled=cancelled,
            cancellation_rule_id=bhangas[0]["id"] if bhangas else None,
            caveats=["Age-28 cancellation is folk, not classical: not applied."],
        ),
    }


def detect_kalasarpa(chart: dict) -> dict:
    pm = planet_map(chart)
    rahu_h = pm["Rahu"]["house_whole_sign"]
    ketu_h = pm["Ketu"]["house_whole_sign"]
    # Houses strictly between Rahu and Ketu in zodiacal order from Rahu to Ketu
    # (forward 6 houses) vs the other arc.
    forward = [((rahu_h - 1 + i) % 12) + 1 for i in range(1, 7)]
    # houses on the path Rahu → ... → Ketu exclusive
    path = []
    h = rahu_h
    while True:
        h = h % 12 + 1
        if h == ketu_h:
            break
        path.append(h)
    other = [i for i in range(1, 13) if i not in path and i not in {rahu_h, ketu_h}]
    occupied = {pm[p]["house_whole_sign"] for p in TRUE_PLANETS}
    in_path = occupied <= set(path)
    in_other = occupied <= set(other)
    complete = in_path or in_other
    # partial: exactly one planet outside the occupied arc
    outside = occupied - (set(path) if in_path or len(occupied & set(path)) >= len(occupied & set(other)) else set(other))
    partial = (not complete) and len(occupied - set(path)) == 1 or (not complete) and len(occupied - set(other)) == 1
    ktype = KALASARPA_TYPES.get(rahu_h, ("Unknown", ""))
    ketu_leading = in_other
    type_name = ktype[0] if complete else None
    return {
        "complete": complete,
        "partial": bool(partial and not complete),
        "rahu_house": rahu_h,
        "ketu_house": ketu_h,
        "type": type_name,
        "type_note": ktype[1] if complete else "Type name applies only when the yoga is complete.",
        "kala_amrita_modern_label": ketu_leading and complete,
        "disclaimer": "Kaal Sarpa is post-classical; not in BPHS/Brihat Jataka as a named dosha. Detected because users request it.",
        "rule_id": "KALASARPA_001",
        "firing": RuleFiring(
            "KALASARPA_001", complete,
            {"type": type_name, "partial": bool(partial and not complete), "rahu_house": rahu_h},
            caveats=["Post-classical; house-9 type has two attested names."],
        ),
    }


def detect_pitru(chart: dict) -> dict:
    """Conservative later-practice Pitru flags. Not a BPHS named dosha.

    Traditions disagree widely; this only reports common computational flags
    with low confidence: node in 9th, or Sun conjunct a node.
    """
    pm = planet_map(chart)
    hits = []
    if pm["Rahu"]["house_whole_sign"] == 9 or pm["Ketu"]["house_whole_sign"] == 9:
        hits.append("node_in_9th")
    if pm["Sun"]["rasi"] in {pm["Rahu"]["rasi"], pm["Ketu"]["rasi"]}:
        hits.append("sun_conjunct_node")
    return {
        "present": bool(hits),
        "hits": hits,
        "confidence": "low",
        "disclaimer": "Pitru Dosha definitions vary by school; this is a conservative flag list, not a diagnosis.",
        "rule_id": "PITRU_DOSHA_001",
        "firing": RuleFiring("PITRU_DOSHA_001", bool(hits), {"hits": hits}, caveats=["Low confidence; traditions disagree."]),
    }


def detect_doshas(chart: dict) -> dict:
    return {
        "chevvai": detect_chevvai(chart),
        "kalasarpa": detect_kalasarpa(chart),
        "pitru": detect_pitru(chart),
        "school_disagreement": True,
        "naga_note": "Naga/Sarpa dosha is not encoded as a single ground-truth table; schools disagree. Kaal Sarpa is the related post-classical check.",
    }
