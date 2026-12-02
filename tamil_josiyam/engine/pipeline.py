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
from tamil_josiyam.engine.explainer import explain_firings, DISCLAIMER_EN, DISCLAIMER_TA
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
    }
