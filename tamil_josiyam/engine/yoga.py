"""Yoga detection with cancellation (spec §3.6). Whole sign Parashari."""

from __future__ import annotations

from tamil_josiyam.data.planets import PLANETS, SIGN_LORDS
from tamil_josiyam.data.rasis import RASIS, RASI_BY_EN
from tamil_josiyam.data.rules_catalog import RULES
from tamil_josiyam.engine.chart import planet_map
from tamil_josiyam.engine.dignity import parashari_aspects, dignity_of, is_combust
from tamil_josiyam.schema import RuleFiring

KENDRA = {1, 4, 7, 10}
TRIKONA = {1, 5, 9}
DUSTHANA = {6, 8, 12}
BENEFICS = {"Jupiter", "Venus", "Mercury"}


def _lord_of(chart, house: int) -> str:
    return next(l["lord"] for l in chart["lords"] if l["house"] == house)


def _pos(chart, planet: str) -> dict:
    return planet_map(chart)[planet]


def _associated(chart, a: str, b: str) -> bool:
    pa, pb = _pos(chart, a), _pos(chart, b)
    if pa["rasi"] == pb["rasi"]:
        return True
    if parashari_aspects(a, pa["house_whole_sign"], pb["house_whole_sign"]) and parashari_aspects(
        b, pb["house_whole_sign"], pa["house_whole_sign"]
    ):
        return True
    # parivartana
    if SIGN_LORDS[pa["rasi"]] == b and SIGN_LORDS[pb["rasi"]] == a:
        return True
    return False


def _relative_house(origin: int, house: int) -> int:
    return (house - origin) % 12 + 1


def _in_kendra(origin: int, house: int) -> bool:
    return _relative_house(origin, house) in KENDRA


def _neecha_bhanga_hits(chart: dict, pm: dict) -> list[dict]:
    nb = []
    moon_h = pm["Moon"]["house_whole_sign"]
    for p in chart["planets"]:
        if p["planet"] in {"Rahu", "Ketu"}:
            continue
        if dignity_of(p["planet"], p["rasi"], p["degree_in_sign"]) != "debilitated":
            continue
        sign_lord = SIGN_LORDS[p["rasi"]]
        exalt_sign = PLANETS[p["planet"]].get("exaltation_sign")
        exalt_lord = SIGN_LORDS[exalt_sign] if exalt_sign else None
        clauses = []
        sl_h = pm[sign_lord]["house_whole_sign"]
        if sl_h in KENDRA:
            clauses.append("debilitation_sign_lord_in_kendra_from_lagna")
        if _in_kendra(moon_h, sl_h):
            clauses.append("debilitation_sign_lord_in_kendra_from_moon")
        if exalt_lord:
            el_h = pm[exalt_lord]["house_whole_sign"]
            if el_h in KENDRA:
                clauses.append("exaltation_lord_in_kendra_from_lagna")
            if _in_kendra(moon_h, el_h):
                clauses.append("exaltation_lord_in_kendra_from_moon")
        if p["rasi"] == pm[sign_lord]["rasi"] or parashari_aspects(
            sign_lord, pm[sign_lord]["house_whole_sign"], p["house_whole_sign"]
        ):
            clauses.append("aspected_or_conjunct_sign_lord")
        if clauses:
            nb.append({"planet": p["planet"], "clauses": clauses})
    return nb


def _combust_neecha_without_bhanga(pm: dict, planet: str, bhanga_planets: set[str]) -> bool:
    if planet in {"Rahu", "Ketu", "Sun"}:
        return False
    pos = pm[planet]
    if dignity_of(planet, pos["rasi"], pos["degree_in_sign"]) != "debilitated":
        return False
    if planet in bhanga_planets:
        return False
    return is_combust(planet, pos["sidereal_lon"], pm["Sun"]["sidereal_lon"], pos["retrograde"])


def detect_yogas(chart: dict) -> list[RuleFiring]:
    out: list[RuleFiring] = []
    pm = planet_map(chart)
    lagna = chart["lagna"]["rasi"]

    # Raja yoga: kendra lord + trikona lord.
    # House 1 is both kendra and trikona — owning only Lagna is not raja yoga.
    # Same planet owning two *different* such houses is yogakaraka (e.g. Mars for Cancer).
    k_by_h = {h: _lord_of(chart, h) for h in KENDRA}
    t_by_h = {h: _lord_of(chart, h) for h in TRIKONA}
    nb_hits = _neecha_bhanga_hits(chart, pm)
    bhanga_planets = {h["planet"] for h in nb_hits}
    raja_hits = []
    seen = set()
    for kh, kl in k_by_h.items():
        for th, tl in t_by_h.items():
            if kh == th:
                continue
            key = (kl, tl) if kl == tl else tuple(sorted((kl, tl)))
            if key in seen:
                continue
            if _combust_neecha_without_bhanga(pm, kl, bhanga_planets) or _combust_neecha_without_bhanga(
                pm, tl, bhanga_planets
            ):
                continue
            if kl == tl or _associated(chart, kl, tl):
                seen.add(key)
                raja_hits.append((kl, tl))
    cancelled = False
    if raja_hits:
        for kl, tl in raja_hits:
            if pm[kl]["house_whole_sign"] in DUSTHANA and pm[tl]["house_whole_sign"] in DUSTHANA:
                cancelled = True
        out.append(RuleFiring(
            "RAJA_YOGA_001", True,
            {
                "pairs": raja_hits,
                "cancelled": cancelled,
                "yogakaraka": [a for a, b in raja_hits if a == b],
            },
            strength="check_shadbala",
            cancelled=cancelled,
            cancellation_rule_id="RAJAYOGA_BHANGA_001" if cancelled else None,
        ))
    else:
        out.append(RuleFiring("RAJA_YOGA_001", False, {}))

    # Dharma-Karmadhipati
    l9, l10 = _lord_of(chart, 9), _lord_of(chart, 10)
    out.append(RuleFiring(
        "DHARMA_KARMADHIPATI_001",
        _associated(chart, l9, l10),
        {"ninth_lord": l9, "tenth_lord": l10},
    ))

    # Dhana
    l2, l11, l5 = _lord_of(chart, 2), _lord_of(chart, 11), _lord_of(chart, 5)
    dhana = _associated(chart, l2, l11) or _associated(chart, l5, l9)
    out.append(RuleFiring("DHANA_YOGA_001", dhana, {"2": l2, "11": l11, "5": l5, "9": l9}))

    # Gaja Kesari
    mh, jh = pm["Moon"]["house_whole_sign"], pm["Jupiter"]["house_whole_sign"]
    gk = ((jh - mh) % 12) in {0, 3, 6, 9}
    out.append(RuleFiring("GAJA_KESARI_001", gk, {"moon_house": mh, "jupiter_house": jh}))

    # Budha Aditya
    ba = pm["Sun"]["rasi"] == pm["Mercury"]["rasi"]
    out.append(RuleFiring("BUDHA_ADITYA_001", ba, {"rasi": pm["Sun"]["rasi"]}))

    # Chandra Mangala
    cm = pm["Moon"]["rasi"] == pm["Mars"]["rasi"]
    out.append(RuleFiring("CHANDRA_MANGALA_001", cm, {"rasi": pm["Moon"]["rasi"]}))

    # Neecha bhanga
    out.append(RuleFiring("NEECHA_BHANGA_001", bool(nb_hits), {"hits": nb_hits}))

    # Viparita
    subtypes = []
    mapping = [(6, "Harsha"), (8, "Sarala"), (12, "Vimala")]
    for h, name in mapping:
        lord = _lord_of(chart, h)
        if pm[lord]["house_whole_sign"] in DUSTHANA:
            subtypes.append({"name": name, "lord": lord, "placed_in": pm[lord]["house_whole_sign"]})
    out.append(RuleFiring("VIPARITA_RAJA_001", bool(subtypes), {"subtypes": subtypes}))

    # Lakshmi
    l1 = _lord_of(chart, 1)
    d9 = dignity_of(l9, pm[l9]["rasi"], pm[l9]["degree_in_sign"])
    d1 = dignity_of(l1, pm[l1]["rasi"], pm[l1]["degree_in_sign"])
    lakshmi = d9 in {"own", "exalted", "moolatrikona"} and (
        d1 in {"own", "exalted", "moolatrikona"} or pm[l1]["house_whole_sign"] in KENDRA | TRIKONA
    )
    out.append(RuleFiring("LAKSHMI_YOGA_001", lakshmi, {"ninth_dignity": d9, "lagna_dignity": d1}))

    # Adhi yoga: benefics in 6,7,8 from Moon
    moon_h = pm["Moon"]["house_whole_sign"]
    occupied = set()
    for b in BENEFICS:
        rel = (pm[b]["house_whole_sign"] - moon_h) % 12 + 1
        if rel in {6, 7, 8}:
            occupied.add(rel)
    adhi_strict = occupied >= {6, 7, 8}
    out.append(RuleFiring(
        "ADHI_YOGA_001", adhi_strict,
        {"houses_from_moon": sorted(occupied), "strict_all_three": adhi_strict,
         "loose_two_incl_7": len(occupied) >= 2 and 7 in occupied},
        caveats=["Some authors allow two of 6/7/8; engine reports strict (all three) as fired."],
    ))

    # Parivartana
    exchanges = []
    names = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            if SIGN_LORDS[pm[a]["rasi"]] == b and SIGN_LORDS[pm[b]["rasi"]] == a:
                exchanges.append({"a": a, "b": b, "houses": [pm[a]["house_whole_sign"], pm[b]["house_whole_sign"]]})
    out.append(RuleFiring("PARIVARTANA_001", bool(exchanges), {"exchanges": exchanges}))

    # 2-7-11 combination
    l7 = _lord_of(chart, 7)
    combo2711 = any(_associated(chart, x, y) for x, y in ((l2, l7), (l7, l11), (l2, l11)))
    out.append(RuleFiring("HOUSECOMBO_MARRIAGE_2711_001", combo2711, {"lords": {"2": l2, "7": l7, "11": l11}}))
    return out
