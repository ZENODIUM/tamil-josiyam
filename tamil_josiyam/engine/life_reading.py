"""Life areas, read house by house (bhava phala), with timing from the dasa periods.

Rules follow Phaladeepika ch. 15 "Method of studying the effects of the Bhavas"
(tr. V. Subrahmanya Sastri, 1950; wisdomlib):
  15.1  a house does well when occupied or aspected by benefics or its own lord,
        and its lord is not debilitated, combust or in an enemy's sign
  15.3  lord combust, debilitated or in an enemy sign, with no benefic help: the house suffers
  15.5  lord in the 6th, 8th or 12th: the house suffers; a benefic aspect on the house rescues it
  15.9  the Lagna lord sitting in a house makes that house prosper
  15.11 a planet gives the results of the houses it owns in its own dasa
  15.18 benefics in a house help it and malefics harm it; reversed for houses 6, 8, 12
  15.19 the 6/8/12 reversal is worded two ways in translation, so it is shown, not scored
  15.25 the house, its lord and its karaka all strong: good results
Aspects are BPHS graha drishti (all planets 7th; Mars 4, 8; Jupiter 5, 9; Saturn 3, 10).
Natural benefics and malefics are BPHS ch. 3 (Moon by its paksha).

The 8th house (length of life) is deliberately not read.
"""

from __future__ import annotations

from datetime import datetime, timedelta

from tamil_josiyam.engine.dignity import natural_relation, parashari_aspects

RULE_ID = "BHAVA_JUDGEMENT_001"
TIMING_RULE_ID = "BHAVA_TIMING_001"
SOURCES = ["PHALA", "BPHS"]

KENDRA_TRIKONA = {1, 4, 5, 7, 9, 10}
DUSTHANA = {6, 8, 12}
STRONG = {"exalted", "moolatrikona", "own"}
HARD = {"Sun", "Mars", "Saturn", "Rahu", "Ketu"}
SOFT = {"Jupiter", "Venus", "Mercury"}

# key: (houses, karakas). Karakas follow BPHS / Phaladeepika house significators.
AREAS: dict[str, dict] = {
    "self": {"houses": [1], "karakas": ["Sun"]},
    "money": {"houses": [2, 11], "karakas": ["Jupiter"]},
    "courage": {"houses": [3], "karakas": ["Mars"]},
    "home": {"houses": [4], "karakas": ["Moon"]},
    "children": {"houses": [5], "karakas": ["Jupiter"]},
    "work_health": {"houses": [6], "karakas": ["Mars", "Saturn"]},
    "marriage": {"houses": [7], "karakas": ["Venus"]},
    "fortune": {"houses": [9], "karakas": ["Jupiter", "Sun"]},
    "career": {"houses": [10], "karakas": ["Sun", "Saturn"]},
    "abroad": {"houses": [12], "karakas": ["Saturn"]},
}
TIMING_YEARS = 15


def _waxing(chart: dict) -> bool:
    pos = {p["planet"]: p for p in chart["planets"]}
    return (pos["Moon"]["sidereal_lon"] - pos["Sun"]["sidereal_lon"]) % 360 < 180


def nature(planet: str, chart: dict) -> str:
    """'soft' (natural benefic) or 'hard' (natural malefic)."""
    if planet == "Moon":
        return "soft" if _waxing(chart) else "hard"
    return "soft" if planet in SOFT else "hard"


def _strength(planet: str, chart: dict, digs: dict) -> tuple[int, list[str]]:
    """+1 strong sign, -1 weak (debilitated, combust or in an enemy's sign), with the reasons."""
    d = digs[planet]
    if d["dignity"] in STRONG:
        return 1, [d["dignity"]]
    why = []
    if d["dignity"] == "debilitated":
        why.append("debilitated")
    if d.get("combust"):
        why.append("combust")
    host = d.get("own_sign_lord")
    if host and host != planet and natural_relation(planet, host) == "enemy":
        why.append("enemy_sign")
    return (-1 if why else 0), why


def _house_factors(h: int, chart: dict, digs: dict, karakas: list[str]) -> list[dict]:
    pos = {p["planet"]: p for p in chart["planets"]}
    lords = {r["house"]: r for r in chart["lords"]}
    lord = lords[h]["lord"]
    lh = lords[h]["lord_house"]
    lagna_lord = lords[1]["lord"]
    occupants = [p for p, v in pos.items() if v["house_whole_sign"] == h]
    aspecting = [p for p, v in pos.items() if p not in {"Rahu", "Ketu"} and v["house_whole_sign"] != h
                 and parashari_aspects(p, v["house_whole_sign"], h)]
    soft_aspect = [p for p in aspecting if nature(p, chart) == "soft"]
    hard_aspect = [p for p in aspecting if nature(p, chart) == "hard"]
    out: list[dict] = []

    def add(code, sign, verse, **kw):
        out.append({"code": code, "sign": sign, "house": h, "verse": verse, **kw})

    # the house lord's seat (15.5, 15.9 note on 6/8/12)
    if lh == h:
        add("LORD_OWN_HOUSE", 1, "15.1", lord=lord, lord_house=lh)
    elif lh in DUSTHANA:
        if soft_aspect:
            add("LORD_DUSTHANA_RESCUED", 0, "15.5", lord=lord, lord_house=lh, planets=soft_aspect)
        else:
            add("LORD_DUSTHANA", -1, "15.5", lord=lord, lord_house=lh)
    elif lh in KENDRA_TRIKONA:
        add("LORD_GOOD_SEAT", 1, "15.2", lord=lord, lord_house=lh)
    else:
        add("LORD_PLAIN_SEAT", 0, "15.2", lord=lord, lord_house=lh)

    # the lord's own condition (15.1, 15.3)
    s, why = _strength(lord, chart, digs)
    if s > 0:
        add("LORD_STRONG", 1, "15.1", lord=lord, why=why)
    elif s < 0:
        add("LORD_WEAK", -1, "15.3", lord=lord, why=why)

    # Lagna lord here (15.9)
    if h != 1 and h not in DUSTHANA and pos[lagna_lord]["house_whole_sign"] == h:
        add("LAGNA_LORD_HERE", 1, "15.9", lord=lagna_lord)

    # planets in the house (15.18; the 6/8/12 reversal is disputed, 15.19)
    counted = {lord, lagna_lord}  # already read through 15.1 (own lord) and 15.9 (Lagna lord)
    soft_in = [p for p in occupants if p not in counted and nature(p, chart) == "soft"]
    hard_in = [p for p in occupants if p not in counted and nature(p, chart) == "hard"]
    if h in DUSTHANA and (soft_in or hard_in):
        add("OCCUPANTS_DISPUTED", 0, "15.18-19", planets=soft_in + hard_in)
    else:
        if soft_in:
            add("SOFT_IN", 1, "15.18", planets=soft_in)
        if hard_in:
            add("HARD_IN", -1, "15.18", planets=hard_in)

    # aspects on the house (15.1)
    if soft_aspect:
        add("SOFT_ASPECT", 1, "15.1", planets=soft_aspect)
    if hard_aspect and h not in DUSTHANA:
        add("HARD_ASPECT", -1, "15.1", planets=hard_aspect)

    # karaka (15.25, 15.6)
    for k in karakas:
        ks, kwhy = _strength(k, chart, digs)
        if ks > 0:
            add("KARAKA_STRONG", 1, "15.25", planet=k, why=kwhy)
        elif ks < 0:
            add("KARAKA_WEAK", -1, "15.6", planet=k, why=kwhy)
    return out


def verdict(score: float) -> str:
    if score >= 3:
        return "strong"
    if score >= 1:
        return "good"
    if score >= -1:
        return "mixed"
    return "effort"


def _windows(periods: list[dict], planets: set[str], start: datetime, years: int) -> list[dict]:
    """Main periods (mahadasha) and sub periods (antardasha) of the area's planets inside the window."""
    end = start + timedelta(days=365.25 * years)
    out = []
    for md in periods:
        if md["end"] <= start or md["start"] >= end:
            continue
        if md["lord"] in planets:
            out.append({"level": 1, "md": md["lord"], "ad": None, "start": md["start"], "end": md["end"]})
        for ad in md.get("children") or []:
            if ad["end"] <= start or ad["start"] >= end:
                continue
            if ad["lord"] in planets and ad["lord"] != md["lord"]:
                out.append({"level": 2, "md": md["lord"], "ad": ad["lord"], "start": ad["start"], "end": ad["end"],
                            "both": md["lord"] in planets})
    for w in out:
        w["active"] = w["start"] <= start < w["end"]
    out.sort(key=lambda w: (w["start"], w["level"]))
    return out


def area_planets(key: str, report: dict) -> dict:
    """The planets whose periods bring an area's results: house lords (15.11), occupants and karakas."""
    ch = report["chart"]
    spec = AREAS[key]
    lords = {r["house"]: r["lord"] for r in ch["lords"]}
    occ = [p["planet"] for p in ch["planets"] if p["house_whole_sign"] in spec["houses"]]
    karakas = list(spec["karakas"])
    if key == "marriage" and ch["person"].get("gender") == "female":
        karakas.append("Jupiter")  # traditional reading of a woman's chart; shown as such
    return {"lords": [lords[h] for h in spec["houses"]], "occupants": occ, "karakas": karakas}


def read_area(key: str, report: dict, now: datetime | None = None) -> dict:
    ch = report["chart"]
    digs = {d["planet"]: d for d in report["dignity"]["dignities"]}
    spec = AREAS[key]
    who = area_planets(key, report)
    factors = []
    for h in spec["houses"]:
        factors += _house_factors(h, ch, digs, who["karakas"] if h == spec["houses"][0] else [])
    score = sum(f["sign"] for f in factors) / len(spec["houses"])
    now = now or datetime.now()
    birth = datetime.fromisoformat(str(ch["person"]["dt_local"]))
    start = max(now, birth)
    timing = _windows(report["dasa"]["periods"], set(who["lords"] + who["occupants"] + who["karakas"]), start, TIMING_YEARS)
    return {
        "key": key, "houses": spec["houses"], "planets": who, "factors": factors,
        "score": round(score, 2), "verdict": verdict(score),
        "timing": timing, "timing_from": start, "timing_years": TIMING_YEARS,
        "rule_id": RULE_ID, "timing_rule_id": TIMING_RULE_ID, "sources": SOURCES, "confidence": "medium",
        "female_jupiter": key == "marriage" and "Jupiter" in who["karakas"] and ch["person"].get("gender") == "female",
    }


def read_life(report: dict, now: datetime | None = None) -> list[dict]:
    return [read_area(k, report, now) for k in AREAS]
