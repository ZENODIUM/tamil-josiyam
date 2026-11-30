"""Full pipeline: birth data → engine modules → cited narrative payloads."""

from __future__ import annotations

from datetime import datetime

from tamil_josiyam.engine.chart import build_chart
from tamil_josiyam.engine.varga import build_vargas
from tamil_josiyam.engine.dignity import analyze_dignity
from tamil_josiyam.engine.dasa import build_dasa, flatten_current
from tamil_josiyam.engine.yoga import detect_yogas
from tamil_josiyam.engine.dosha import detect_doshas
from tamil_josiyam.engine.panchangam import compute_panchangam
from tamil_josiyam.engine.gochara import current_transits
from tamil_josiyam.engine.ashtakavarga import compute_ashtakavarga
from tamil_josiyam.engine.shadbala import shadbala
from tamil_josiyam.engine.jaimini import chara_karakas, bhava_arudhas
from tamil_josiyam.engine.panchapakshi import birth_bird, daily_table
from tamil_josiyam.engine.explainer import explain_firings, DISCLAIMER_EN, DISCLAIMER_TA
from tamil_josiyam.data.namakaranam import syllables_for
from tamil_josiyam.data.nakshatras import NAKSHATRA_BY_EN
from tamil_josiyam.data.remedies import NAVAGRAHA_GRAPH, GEMSTONE_CAVEAT
from tamil_josiyam.engine.dignity import dignity_of
from tamil_josiyam.data.planets import PLANETS, SIGN_LORDS
from tamil_josiyam.data.rasis import RASIS


def functional_nature(lagna: str, planet: str) -> str:
    lagna_idx = next(r["index"] for r in RASIS if r["en"] == lagna)
    houses = []
    for i, r in enumerate(RASIS):
        if SIGN_LORDS[r["en"]] == planet:
            houses.append((i - lagna_idx) % 12 + 1)
    if not houses:
        return "shadow" if planet in {"Rahu", "Ketu"} else "none"
    if any(h in {1, 5, 9} for h in houses) and not any(h in {6, 8, 12} for h in houses):
        return "functional_benefic"
    if any(h in {6, 8, 12} for h in houses) and not any(h in {1, 5, 9} for h in houses):
        return "functional_malefic"
    return "mixed"


def gemstone_advice(chart: dict) -> list[dict]:
    out = []
    lagna = chart["lagna"]["rasi"]
    for p in chart["planets"]:
        if p["planet"] in {"Rahu", "Ketu"}:
            nature = "shadow"
        else:
            nature = functional_nature(lagna, p["planet"])
        dig = dignity_of(p["planet"], p["rasi"], p["degree_in_sign"]) if p["planet"] not in {"Rahu", "Ketu"} else "n/a"
        weak = dig in {"debilitated"} or p["house_whole_sign"] in {6, 8, 12}
        suggest = nature == "functional_benefic" and weak
        rec = NAVAGRAHA_GRAPH[p["planet"]]
        out.append({
            "planet": p["planet"],
            "functional": nature,
            "dignity": dig,
            "suggest_gem": suggest,
            "gem": rec["gem"] if suggest else None,
            "temple": rec["temple"],
            "rule_id": rec["rule_id"],
            "reason": "Functional benefic and weak — optional traditional gem. Costly purchase is a personal choice."
            if suggest else "No gemstone suggested (not a functional benefic, or not weak, or shadow graha).",
        })
    return out


def full_report(
    name: str,
    dt_local: datetime,
    tz_name: str,
    lat: float,
    lon: float,
    gender: str = "unspecified",
    time_confidence: str = "exact",
    ayanamsa_mode: str = "lahiri",
    node_type: str = "mean",
    place_name: str = "",
    lang: str = "en",
) -> dict:
    chart = build_chart(name, dt_local, tz_name, lat, lon, gender, time_confidence,
                        ayanamsa_mode, node_type, place_name)
    vargas = build_vargas(chart)
    dignity = analyze_dignity(chart)
    dasa = build_dasa(chart, levels=4)
    now = datetime.now()
    current = flatten_current(dasa, now if now > datetime.fromisoformat(chart["person"]["dt_local"]) else datetime.fromisoformat(chart["person"]["dt_local"]))
    yogas = detect_yogas(chart)
    doshas = detect_doshas(chart)
    panch = compute_panchangam(dt_local, tz_name, lat, lon, ayanamsa_mode)
    gochara = current_transits(chart)
    asht = compute_ashtakavarga(chart)
    bala = shadbala(chart)
    jaim = {"karakas": chara_karakas(chart), "arudha": bhava_arudhas(chart)}
    moon_nak = chart["moon_nakshatra"]
    paksha = panch["tithi"]["paksha"]
    bird = birth_bird(moon_nak, paksha)
    pakshi = daily_table(dt_local, tz_name, lat, lon, bird["id"])
    nak_idx = NAKSHATRA_BY_EN[moon_nak]["index"]
    naming = syllables_for(nak_idx, chart["moon_pada"])
    gems = gemstone_advice(chart)
    yoga_explain = explain_firings([y.__dict__ for y in yogas], lang)
    return {
        "disclaimer_en": DISCLAIMER_EN,
        "disclaimer_ta": DISCLAIMER_TA,
        "chart": chart,
        "vargas": vargas,
        "dignity": dignity,
        "dasa_current": current,
        "dasa": dasa,
        "yogas": [y.__dict__ for y in yogas],
        "yoga_explain": yoga_explain,
        "doshas": {
            "chevvai": {k: v for k, v in doshas["chevvai"].items() if k != "firing"},
            "kalasarpa": {k: v for k, v in doshas["kalasarpa"].items() if k != "firing"},
            "pitru": {k: v for k, v in doshas["pitru"].items() if k != "firing"},
            "naga_note": doshas["naga_note"],
            "chevvai_firing": doshas["chevvai"]["firing"].__dict__,
            "kalasarpa_firing": doshas["kalasarpa"]["firing"].__dict__,
            "pitru_firing": doshas["pitru"]["firing"].__dict__,
        },
        "panchangam": panch,
        "gochara": gochara,
        "ashtakavarga": asht,
        "shadbala": bala,
        "jaimini": jaim,
        "panchapakshi": {"bird": bird, "today": pakshi},
        "namakaranam": naming,
        "pariharam": {"gemstones": gems, "caveat": GEMSTONE_CAVEAT, "graph": NAVAGRAHA_GRAPH},
    }
