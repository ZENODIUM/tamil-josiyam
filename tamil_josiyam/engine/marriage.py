"""Full horoscope marriage matching (jathaga porutham), beyond the ten star checks.

The ten star checks (porutham.py) only look at the two birth stars and Moon
signs. This module reads both whole charts. Every check returns:

* the evidence: which planet, which house, counted from what, which dates;
* the rule it applies (rule_id in rules_catalog) and the sources behind it;
* how much the sources agree (confidence) and what they disagree on;
* every cancellation it looked at, whether it was met, and whether the engine
  counts it (only cancellations backed by at least medium confidence do).

Sources read for these rules on 2026-11-30 (ids used in `sources` below):
  TAMILCUBE    astrology.tamilcube.com/porutham, calculator page and FAQ
  VASUKI       vasukimahal.blogspot.com (2009), "Papasamyam and marriage compatibility"
  ASTROMAG     astrologymag.com (2017), "Papa samyam in horoscope matching"
  DAILYMIRROR  dailymirror.lk (2019), "Comparison of horoscopes: conjugal blemishes", part 1
  LIFEHORO     lifehoroscope.in sample Tamil matching report: 1-1-1 papa scoring (seen via search summary)
  ONLINEJYOTISH onlinejyotish.com Tamil marriage matching (summary only; lists lagna, 7th, 7th lord,
               Venus, Jupiter and navamsa as things astrologers read, with no scoring rule)
Rules that only a single source gives, or that no readable source confirmed,
are marked confidence "low" and never change a verdict on their own.
"""

from __future__ import annotations

from datetime import datetime, timedelta

from tamil_josiyam.data.planets import SIGN_LORDS
from tamil_josiyam.engine.chart import planet_map
from tamil_josiyam.engine.dignity import dignity_of, is_combust, natural_relation, parashari_aspects

KUJA_HOUSES = {1, 2, 4, 7, 8, 12}         # TAMILCUBE (with 2nd)
KUJA_HOUSES_NO_2ND = {1, 4, 7, 8, 12}     # DAILYMIRROR (omits 2nd)
NAGA_HOUSES = {7, 8}                       # Tamil matching sites: Rahu or Ketu in 7 or 8 from Lagna or Moon
NAGA_HOUSES_WIDE = {1, 2, 7, 8}            # wider list some families use; no readable source confirmed it
PAPA_PLANETS = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]   # VASUKI, TAMILCUBE (ASTROMAG omits Ketu)
PAPA_HOUSES = {1, 2, 4, 7, 8, 12}          # VASUKI, ASTROMAG
REFS = ("lagna", "moon", "venus")
SANDHI_YEARS = 12                          # TAMILCUBE: "in the next 12 years"
SANDHI_WINDOW_DAYS = 365                   # engine choice: no readable source gave a window
DUSTHANA = {6, 8, 12}


def _count(from_house: int, to_house: int) -> int:
    """House number of `to_house` counted from `from_house` (both whole-sign, 1 based)."""
    return (to_house - from_house) % 12 + 1


def _ref_houses(chart: dict) -> dict[str, int]:
    pm = planet_map(chart)
    return {"lagna": 1, "moon": pm["Moon"]["house_whole_sign"], "venus": pm["Venus"]["house_whole_sign"]}


def _sign_dignity(planet: str, rasi: str, deg: float | None = None) -> str:
    if planet in {"Rahu", "Ketu"}:
        return "n/a"
    d = dignity_of(planet, rasi, deg if deg is not None else 15.0)
    return "own" if d == "moolatrikona" else d


def _cancel(cid: str, met: bool, confidence: str, sources: list[str], evidence: dict, note: str = "") -> dict:
    return {"id": cid, "met": bool(met), "counts": confidence in {"high", "medium"},
            "confidence": confidence, "sources": sources, "evidence": evidence, "note": note}


# ---------------------------------------------------------------- Chevvai (Mars)
def chevvai_person(chart: dict, include_2nd: bool = True) -> dict:
    pm = planet_map(chart)
    mars, jup, sat = pm["Mars"], pm["Jupiter"], pm["Saturn"]
    mh = mars["house_whole_sign"]
    houses = KUJA_HOUSES if include_2nd else KUJA_HOUSES_NO_2ND
    rh = _ref_houses(chart)
    counted = {r: _count(rh[r], mh) for r in REFS}
    present_refs = [r for r in REFS if counted[r] in houses]
    dig = _sign_dignity("Mars", mars["rasi"], mars["degree_in_sign"])
    jup_with = jup["rasi"] == mars["rasi"]
    jup_asp = parashari_aspects("Jupiter", jup["house_whole_sign"], mh)
    jup_on_7 = parashari_aspects("Jupiter", jup["house_whole_sign"], 7)
    sat_with = sat["rasi"] == mars["rasi"]
    sat_asp = parashari_aspects("Saturn", sat["house_whole_sign"], mh)
    lagna = chart["lagna"]["rasi"]
    # Sign by house exceptions often attributed to Jataka Chandrika. Kept for reference only:
    # no readable source confirmed this list in the 2026-11-30 check.
    jc = {1: {"Aries", "Leo", "Aquarius"}, 2: {"Gemini", "Virgo"}, 4: {"Aries", "Scorpio"},
          7: {"Cancer", "Capricorn"}, 8: {"Sagittarius", "Pisces"}, 12: {"Taurus", "Libra"}}
    cancellations = [
        _cancel("KUJA_OWN_EXALT", dig in {"own", "exalted"}, "medium", ["TAMILCUBE"],
                {"mars_sign": mars["rasi"], "dignity": dig}),
        _cancel("KUJA_JUPITER", jup_with or jup_asp, "medium", ["TAMILCUBE", "DAILYMIRROR"],
                {"jupiter_sign": jup["rasi"], "jupiter_house": jup["house_whole_sign"],
                 "with_mars": jup_with, "aspects_mars": jup_asp}),
        _cancel("KUJA_JUPITER_7TH", jup_on_7, "low", ["DAILYMIRROR"],
                {"jupiter_house": jup["house_whole_sign"]}),
        _cancel("KUJA_SATURN", sat_with or sat_asp, "low", ["TAMILCUBE"],
                {"saturn_sign": sat["rasi"], "with_mars": sat_with, "aspects_mars": sat_asp},
                note="The source says 'Saturn's association' without defining it; read here as conjunction or Saturn's aspect."),
        _cancel("KUJA_CANCER_LEO_LAGNA", lagna in {"Cancer", "Leo"}, "low", [],
                {"lagna": lagna}, note="Widely repeated (Mars rules good houses for these lagnas); no readable source confirmed it."),
        _cancel("KUJA_SIGN_HOUSE", mars["rasi"] in jc.get(mh, set()), "low", ["JC"],
                {"mars_sign": mars["rasi"], "mars_house": mh},
                note="Sign and house exceptions attributed to Jataka Chandrika; the list was not confirmed from a readable copy."),
    ]
    counted_cancels = [c for c in cancellations if c["met"] and c["counts"]]
    present = bool(present_refs)
    return {
        "mars_sign": mars["rasi"], "mars_house": mh, "counted": counted,
        "houses_used": sorted(houses), "present_refs": present_refs, "present": present,
        "strength": len(present_refs), "cancellations": cancellations,
        "cancelled_by": [c["id"] for c in counted_cancels],
        "active": present and not counted_cancels,
    }


def chevvai_pair(bride_chart: dict, groom_chart: dict, include_2nd: bool = True) -> dict:
    b, g = chevvai_person(bride_chart, include_2nd), chevvai_person(groom_chart, include_2nd)
    cross: list[dict] = []
    if b["active"] == g["active"]:
        status = "clear"
        reason = "both_active" if b["active"] else "neither_active"
        one_sided = None
    else:
        one_sided = "bride" if b["active"] else "groom"
        dosha_chart, other_chart = (bride_chart, groom_chart) if b["active"] else (groom_chart, bride_chart)
        dm, om = planet_map(dosha_chart)["Mars"], planet_map(other_chart)
        mh = dm["house_whole_sign"]
        rahu = om["Rahu"]
        cross = [
            _cancel("CROSS_RAHU_MATCHES_MARS", rahu["house_whole_sign"] == mh or rahu["rasi"] == dm["rasi"], "low",
                    ["DAILYMIRROR"], {"mars_house": mh, "mars_sign": dm["rasi"],
                                      "partner_rahu_house": rahu["house_whole_sign"], "partner_rahu_sign": rahu["rasi"]},
                    note="Source: Rahu in the corresponding sign of the other chart. Read here as the same house or the same sign."),
            _cancel("CROSS_MARS_SAME_SIGN", om["Mars"]["rasi"] == dm["rasi"], "low", ["DAILYMIRROR"],
                    {"mars_sign": dm["rasi"], "partner_mars_sign": om["Mars"]["rasi"]}),
            _cancel("CROSS_HARD_PLANET_SAME_HOUSE",
                    any(om[p]["house_whole_sign"] == mh for p in ("Saturn", "Rahu", "Ketu")), "low", ["ASTROMAG"],
                    {"mars_house": mh, "partner": {p: om[p]["house_whole_sign"] for p in ("Saturn", "Rahu", "Ketu")}}),
        ]
        status = "caution" if any(c["met"] for c in cross) else "concern"
        reason = "one_sided_balanced" if status == "caution" else "one_sided"
    return {
        "id": "chevvai", "rule_id": "MATCH_CHEVVAI_SAMYAM_001", "status": status, "reason": reason,
        "one_sided": one_sided, "bride": b, "groom": g, "cross": cross,
        "sources": ["TAMILCUBE", "DAILYMIRROR"], "confidence": "medium",
        "caveats": [
            "Schools disagree on the houses: some leave out the 2nd house.",
            "Schools disagree on the reference: Lagna only, or Lagna, Moon and Venus. The engine counts all three, as Tamilcube does.",
            "A single active Chevvai dosham is not an automatic rejection (Tamilcube); families usually look at the whole chart.",
        ],
    }


# ---------------------------------------------------------------- Rahu Ketu
def naga_person(chart: dict) -> dict:
    pm = planet_map(chart)
    rh = {"lagna": 1, "moon": pm["Moon"]["house_whole_sign"]}
    rows = []
    for node in ("Rahu", "Ketu"):
        h = pm[node]["house_whole_sign"]
        for ref in ("lagna", "moon"):
            c = _count(rh[ref], h)
            rows.append({"node": node, "ref": ref, "house": c,
                         "hit": c in NAGA_HOUSES, "hit_wide": c in NAGA_HOUSES_WIDE})
    return {"rows": rows, "present": any(r["hit"] for r in rows),
            "present_wide": any(r["hit_wide"] for r in rows)}


def naga_pair(bride_chart: dict, groom_chart: dict) -> dict:
    b, g = naga_person(bride_chart), naga_person(groom_chart)
    same = b["present"] == g["present"]
    return {
        "id": "naga", "rule_id": "MATCH_NAGA_001", "status": "clear" if same else "caution",
        "reason": ("both_present" if b["present"] else "neither_present") if same else "one_sided",
        "bride": b, "groom": g, "sources": ["Tamil matching sites (secondary)"], "confidence": "low",
        "caveats": [
            "Rahu Ketu dosham is not in the classical books; it is a later Tamil matching practice.",
            "Houses differ by family: 7 and 8 (used here), or 1, 2, 7 and 8. The wider list is shown for reference.",
            "Because the sources are thin, this check never decides the match on its own.",
        ],
    }


# ---------------------------------------------------------------- Papa samyam
def papa_person(chart: dict, include_ketu: bool = True) -> dict:
    pm = planet_map(chart)
    rh = _ref_houses(chart)
    planets = PAPA_PLANETS if include_ketu else [p for p in PAPA_PLANETS if p != "Ketu"]
    rows, total = [], 0
    for p in planets:
        row = {"planet": p}
        for ref in REFS:
            c = _count(rh[ref], pm[p]["house_whole_sign"])
            hit = c in PAPA_HOUSES
            row[ref] = {"house": c, "point": 1 if hit else 0}
            total += 1 if hit else 0
        rows.append(row)
    return {"rows": rows, "total": total}


def papa_pair(bride_chart: dict, groom_chart: dict, include_ketu: bool = True) -> dict:
    b, g = papa_person(bride_chart, include_ketu), papa_person(groom_chart, include_ketu)
    ok = b["total"] <= g["total"]
    return {
        "id": "papa", "rule_id": "MATCH_PAPA_SAMYAM_001", "status": "clear" if ok else "concern",
        "reason": "groom_equal_or_more" if ok else "bride_more",
        "bride": b, "groom": g, "difference": g["total"] - b["total"],
        "sources": ["VASUKI", "ASTROMAG", "TAMILCUBE", "LIFEHORO"], "confidence": "medium",
        "caveats": [
            "Scoring methods differ. This uses 1 point per hard planet per reference (the '1-1-1' method). "
            "Weighted methods (by dignity or friendship) can give a different answer.",
            "Some lists leave out Ketu (astrologymag). Totals without Ketu are shown for reference.",
            "No source gives a numeric tolerance; the rule is only that the bride's total should not exceed the groom's.",
        ],
        "without_ketu": {"bride": papa_person(bride_chart, False)["total"],
                         "groom": papa_person(groom_chart, False)["total"]},
    }


# ---------------------------------------------------------------- Dasa sandhi
def _changes(dasa: dict, start: datetime, end: datetime) -> list[dict]:
    out, prev = [], None
    for p in dasa["periods"]:
        s = p["start"] if isinstance(p["start"], datetime) else datetime.fromisoformat(str(p["start"]))
        if start < s <= end:
            out.append({"at": s, "from": prev, "to": p["lord"]})
        prev = p["lord"]
    return out


def _running(dasa: dict, at: datetime) -> str | None:
    for p in dasa["periods"]:
        s = p["start"] if isinstance(p["start"], datetime) else datetime.fromisoformat(str(p["start"]))
        e = p["end"] if isinstance(p["end"], datetime) else datetime.fromisoformat(str(p["end"]))
        if s <= at < e:
            return p["lord"]
    return None


def dasa_sandhi(bride_dasa: dict, groom_dasa: dict, start: datetime,
                years: int = SANDHI_YEARS, window_days: int = SANDHI_WINDOW_DAYS) -> dict:
    end = start + timedelta(days=365.25 * years)
    bc, gc = _changes(bride_dasa, start, end), _changes(groom_dasa, start, end)
    close = []
    for x in bc:
        for y in gc:
            gap = abs((x["at"] - y["at"]).days)
            if gap <= window_days:
                close.append({"bride": x, "groom": y, "gap_days": gap})
    rb, rg = _running(bride_dasa, start), _running(groom_dasa, start)
    return {
        "id": "dasa", "rule_id": "MATCH_DASA_SANDHI_001", "status": "caution" if close else "clear",
        "reason": "changes_close" if close else "no_close_changes",
        "start": start, "end": end, "years": years, "window_days": window_days,
        "bride_changes": bc, "groom_changes": gc, "close": close,
        "running": {"bride": rb, "groom": rg, "same_lord": rb is not None and rb == rg},
        "sources": ["TAMILCUBE"], "confidence": "low",
        "caveats": [
            "Tamilcube checks the next 12 years. No readable source gave how close two changes must be; "
            "the engine uses one year and shows the exact gap so you can judge.",
            "Some sources call it dasa sandhi when both partners run the same dasa lord; that is shown separately.",
            "Some astrologers reject dasa sandhi as a regional custom with no classical basis.",
        ],
    }


# ---------------------------------------------------------------- 7th and 8th house blemishes
def houses_person(chart: dict) -> dict:
    pm = planet_map(chart)
    l7 = next(r for r in chart["lords"] if r["house"] == 7)
    l8 = next(r for r in chart["lords"] if r["house"] == 8)
    ven = pm["Venus"]
    venus_l7 = (l7["lord"] != "Venus" and ven["rasi"] == l7["lord_rasi"] and ven["house_whole_sign"] in DUSTHANA)
    return {
        "lord7": l7["lord"], "lord7_house": l7["lord_house"],
        "lord8": l8["lord"], "lord8_house": l8["lord_house"],
        "l7_in_8": l7["lord_house"] == 8, "l8_in_7": l8["lord_house"] == 7,
        "exchange_7_8": l7["lord_house"] == 8 and l8["lord_house"] == 7,
        "venus_with_l7_in_dusthana": venus_l7, "venus_house": ven["house_whole_sign"],
        "venus_is_l7": l7["lord"] == "Venus",
    }


def houses_pair(bride_chart: dict, groom_chart: dict) -> dict:
    b, g = houses_person(bride_chart), houses_person(groom_chart)
    exchange_balanced = b["exchange_7_8"] and g["exchange_7_8"]

    def found(x: dict) -> list[str]:
        out = []
        if x["exchange_7_8"] and not exchange_balanced:
            out.append("exchange_7_8")
        else:
            if x["l7_in_8"] and not x["exchange_7_8"]:
                out.append("l7_in_8")
            if x["l8_in_7"] and not x["exchange_7_8"]:
                out.append("l8_in_7")
        if x["venus_with_l7_in_dusthana"]:
            out.append("venus_with_l7_in_dusthana")
        return out

    fb, fg = found(b), found(g)
    return {
        "id": "houses", "rule_id": "MATCH_MARRIAGE_HOUSES_001",
        "status": "caution" if (fb or fg) else "clear",
        "bride": {**b, "found": fb}, "groom": {**g, "found": fg},
        "exchange_balanced": exchange_balanced, "sources": ["DAILYMIRROR"], "confidence": "low",
        "caveats": [
            "These blemishes come from one published list (Daily Mirror, 2019, part 1). Treat them as points to ask an astrologer about.",
            "A 7th and 8th lord exchange is said to be cancelled when the partner's chart has the same exchange.",
        ],
    }


# ---------------------------------------------------------------- facts astrologers read (no verdict)
def marriage_facts(report: dict) -> dict:
    ch = report["chart"]
    pm = planet_map(ch)
    sun_lon = pm["Sun"]["sidereal_lon"]
    lords = {r["house"]: r for r in ch["lords"]}
    d9 = {p["planet"]: p for p in (report.get("vargas") or {}).get("D9", {}).get("planets", [])}

    def pinfo(name: str) -> dict:
        p = pm[name]
        return {"planet": name, "sign": p["rasi"], "house": p["house_whole_sign"],
                "dignity": _sign_dignity(name, p["rasi"], p["degree_in_sign"]),
                "combust": is_combust(name, p["sidereal_lon"], sun_lon, p["retrograde"]),
                "retro": p["retrograde"] and name not in {"Rahu", "Ketu"},
                "d9_sign": d9.get(name, {}).get("rasi"),
                "d9_dignity": _sign_dignity(name, d9[name]["rasi"]) if name in d9 else None}

    l7 = lords[7]
    return {
        "lagna": ch["lagna"]["rasi"], "lagna_lord": lords[1]["lord"],
        "seventh_sign": l7["rasi"], "seventh_lord": pinfo(l7["lord"]),
        "in_seventh": [p["planet"] for p in ch["planets"] if p["house_whole_sign"] == 7],
        "venus": pinfo("Venus"), "jupiter": pinfo("Jupiter"),
        "d9_lagna": (report.get("vargas") or {}).get("D9", {}).get("lagna"),
    }


def lagna_relation(bride_report: dict, groom_report: dict) -> dict:
    bl, gl = bride_report["chart"]["lagna"]["rasi"], groom_report["chart"]["lagna"]["rasi"]
    from tamil_josiyam.data.rasis import RASI_BY_EN
    bi, gi = RASI_BY_EN[bl]["index"], RASI_BY_EN[gl]["index"]
    a, b = (gi - bi) % 12 + 1, (bi - gi) % 12 + 1
    bll, gll = SIGN_LORDS[bl], SIGN_LORDS[gl]
    return {"bride_lagna": bl, "groom_lagna": gl, "count": a, "count_back": b,
            "six_eight": {a, b} == {6, 8},
            "lords": [bll, gll], "lords_relation": natural_relation(bll, gll) if bll != gll else "same",
            "lords_relation_back": natural_relation(gll, bll) if bll != gll else "same"}


# ---------------------------------------------------------------- all together
def full_match(bride_report: dict, groom_report: dict, star_match: dict | None = None,
               start: datetime | None = None, include_2nd: bool = True) -> dict:
    """Run every full chart check. `start` anchors dasa sandhi (default: now)."""
    bc, gc = bride_report["chart"], groom_report["chart"]
    start = start or datetime.now()
    checks = [
        chevvai_pair(bc, gc, include_2nd),
        naga_pair(bc, gc),
        papa_pair(bc, gc),
        dasa_sandhi(bride_report["dasa"], groom_report["dasa"], start),
        houses_pair(bc, gc),
    ]
    tally = {k: sum(1 for c in checks if c["status"] == k) for k in ("clear", "caution", "concern")}
    return {
        "checks": checks, "tally": tally, "star": star_match,
        "facts": {"bride": marriage_facts(bride_report), "groom": marriage_facts(groom_report)},
        "lagna_relation": lagna_relation(bride_report, groom_report),
        "note": "Each check lists its sources and how far they agree. Low confidence checks are shown for "
                "discussion and do not decide the match. This is traditional reading, not a prediction.",
    }
