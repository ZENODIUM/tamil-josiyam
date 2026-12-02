"""UI tests: plain-language layer, graphs, and the whole app via AppTest."""

from __future__ import annotations

import re
from datetime import date, datetime

import pytest

from tamil_josiyam.data.glossary import EASY, TERMS
from tamil_josiyam.engine.panchangam import compute_panchangam
from tamil_josiyam.engine.pipeline import full_report
from tamil_josiyam.engine.porutham import match_porutham
from tamil_josiyam.ui import plain

APP = "tamil_josiyam_app.py"


@pytest.fixture(scope="module")
def report():
    return full_report(name="T", dt_local=datetime(1990, 5, 15, 9, 30), tz_name="Asia/Kolkata",
                       lat=13.0827, lon=80.2707, lang="en")


# ---------------------------------------------------------------- plain language
def test_every_glossary_term_has_an_everyday_explanation_in_both_languages():
    missing = [k for k in TERMS if k not in EASY]
    assert not missing
    for k, (en, ta) in EASY.items():
        assert en.strip() and ta.strip(), k


@pytest.mark.parametrize("lang", ["en", "ta"])
def test_plain_summaries_use_engine_values(report, lang):
    ch = report["chart"]
    text = " ".join(plain.chart_summary(report, lang))
    assert "Gemini" in text or "மிதுனம்" in text
    three = plain.big_three(ch, lang)
    assert three.count("big-card") == 3 and 'class="tip"' in three
    digs = {d["planet"]: d["dignity"] for d in report["dignity"]["dignities"]}
    cards = plain.planet_cards(ch, digs, lang)
    assert cards.count("planet-card") == 9
    md = report["dasa_current"][0]["lord"]
    dasa = " ".join(plain.dasa_summary(report, lang))
    assert md in dasa or plain.planet_label(md, lang) in dasa
    assert plain.dosha_summary(report, lang) and plain.gochara_summary(report, lang)


@pytest.mark.parametrize("lang", ["en", "ta"])
def test_plain_porutham_and_panchang(lang):
    res = match_porutham("Rohini", "Hasta", "Taurus", "Virgo")
    summary = " ".join(plain.porutham_summary(res, lang))
    assert f"{res['passed']}" in summary
    assert not res["gates"]["rajju_ok"]  # Rohini/Hasta are both Kantha rajju
    assert ("does not match" in summary) or ("பொருந்தவில்லை" in summary)
    keys = ["dina", "gana", "mahendra", "sthree_deergha", "yoni", "rasi", "rasi_adhipathi", "vasya", "rajju", "vedha"]
    grid = plain.porutham_checks(res, keys, lang)
    assert grid.count('class="check ') == 10
    assert grid.count('class="check yes') == res["passed"]

    p = compute_panchangam(datetime(2026, 11, 30, 12), "Asia/Kolkata", 13.08, 80.27)
    ptxt = " ".join(plain.panchang_summary(p, lang))
    assert "14" in ptxt and ("7:40 AM" in ptxt)  # Karthigai 14, Rahu Kalam start (engine values)



def test_graphs_draw_engine_values(report):
    from tamil_josiyam.ui import graphs
    ch = report["chart"]
    wheel = graphs.sky_wheel([{"planet": p["planet"], "lon": p["sidereal_lon"], "retro": p["retrograde"]}
                              for p in ch["planets"]], "en", lagna_lon=ch["lagna"]["lon"])
    assert wheel.count('class="g-pop"') == 9 and "Lagna" in wheel
    birth = datetime(1990, 5, 15, 9, 30)
    line = graphs.life_timeline(report["dasa"]["periods"], birth, datetime(2026, 11, 30), "en")
    assert "age 36" in line and "Rahu" in line
    ring = graphs.score_ring(6, 10, "en", rajju_ok=False)
    assert "Needs a closer look" in ring and 'stroke-dasharray="60.0 100"' in ring
    p = compute_panchangam(datetime(2026, 11, 30, 12), "Asia/Kolkata", 13.08, 80.27)
    arc = graphs.day_arc(p, "en", datetime(2026, 11, 30, 10, 0))
    assert "Rahu Kalam" in arc and "7:40" in arc and "Now" in arc


def test_tooltip_escapes_and_falls_back():
    assert "tip-body" in plain.tip("Rajju", "PORUTHAM_RAJJU", "en")
    assert plain.tip("<b>", "NO_SUCH_TERM", "en") == "&lt;b&gt;"


# ---------------------------------------------------------------- whole app (Streamlit AppTest)
def _no_exceptions(at):
    assert not at.exception, [e.value for e in at.exception]


def _no_dashes(at, where):
    """Visible text must not use em or en dashes (they read as machine written)."""
    shown = [m.value for m in at.markdown] + [c.value for c in at.caption] + [i.value for i in at.info]
    bad = [s[:80] for s in shown if "—" in s or "–" in s]
    assert not bad, (where, bad)


RAW_ID = re.compile(r"\b[A-Z]{2,}(?:_[A-Z0-9]+)*_\d{3}\b")


def _no_raw_ids(at, where):
    """Rule ids like RAJA_YOGA_001 are for the engine and the AI text, never for people."""
    shown = [m.value for m in at.markdown] + [c.value for c in at.caption]
    bad = [RAW_ID.search(s).group(0) for s in shown if RAW_ID.search(s)]
    assert not bad, (where, bad)


def _button(at, label):
    for b in at.button:
        if b.label == label:
            return b
    raise AssertionError(f"button {label!r} not found: {[b.label for b in at.button]}")


@pytest.mark.parametrize("lang", ["en", "ta"])
def test_app_every_section_runs(lang, monkeypatch):
    from streamlit.testing.v1 import AppTest
    from tamil_josiyam.ui.i18n import t
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)

    at = AppTest.from_file(APP, default_timeout=120)
    at.query_params["lang"] = lang
    at.run()
    _no_exceptions(at)
    _button(at, t("compute", lang)).click().run()
    _no_exceptions(at)
    assert at.session_state["report"]["chart"]["lagna"]["rasi"] == "Gemini"
    md = " ".join(m.value for m in at.markdown)
    assert "simple-box" in md and "planet-card" in md
    assert md.count('<details class="acard') == 19  # 5 detail rows + 4 about-you rows + 10 life areas
    assert all(w in md for w in (["ரஜ்ஜு", "நாடி", "மத்திய வானம்"] if lang == "ta" else ["Rajju", "Nadi", "Midheaven"]))
    assert "Brihat Jataka" in md
    assert "You are here" in md or "இப்போது, வயது" in md  # life timeline
    assert md.count('class="g-pop"') >= 18  # natal and today sky wheels, nine planets each
    _no_dashes(at, "chart")
    _no_raw_ids(at, "chart")

    for sec in ["match", "panchang", "ask", "words"]:
        at.session_state["section"] = sec
        at.run()
        _no_exceptions(at)
        if sec == "match":
            _button(at, t("see_porutham", lang)).click().run()  # full horoscope mode is the default
            _no_exceptions(at)
            assert at.session_state["porutham"]["total"] == 10
            md = " ".join(m.value for m in at.markdown)
            assert md.count('class="mcheck') == 6 and 'class="mtiles"' in md  # 5 checks + facts card
            assert "papa" in md and "<details" in md
            assert md.count('<details class="acard') == 2  # bride and groom marriage rows
            assert 'class="sheet cmp"' in md  # side by side details
        if sec == "ask":
            text = at.code[0].value  # copy for your own AI, with the full match appended
            assert "Uttara Ashadha" in text and "MATCH_PAPA_SAMYAM_001" in text
        if sec == "words":
            assert not any("Panchapakshi" in c.value for c in at.caption)
        _no_dashes(at, sec)
        _no_raw_ids(at, sec)


def test_app_match_stars_only():
    from streamlit.testing.v1 import AppTest
    from tamil_josiyam.ui.i18n import t
    at = AppTest.from_file(APP, default_timeout=120)
    at.query_params["lang"] = "en"
    at.session_state["section"] = "match"
    at.run()
    at.radio(key="match_mode").set_value("stars").run()
    _no_exceptions(at)
    _button(at, t("see_porutham", "en")).click().run()
    _no_exceptions(at)
    assert at.session_state["porutham"]["total"] == 10
    assert any(t("match_full_hint", "en") in i.value for i in at.info)
    md = " ".join(m.value for m in at.markdown)
    assert 'class="mcheck' not in md
    # the copy for AI page works with only a match and no own horoscope
    at.session_state["section"] = "ask"
    at.run()
    _no_exceptions(at)


def test_place_search_any_town_in_english_or_tamil():
    from tamil_josiyam.data import places
    k = places.search("Kumbakonam")[0]
    assert k["tz"] == "Asia/Kolkata" and abs(k["lat"] - 10.96) < 0.05 and abs(k["lon"] - 79.39) < 0.05
    assert places.search("கும்பகோ")[0]["name"] == "Kumbakonam"
    assert places.label(k, "ta").startswith("கும்பகோணம், இந்தியா")
    assert places.search("London")[0]["country"] == "United Kingdom"  # biggest first
    assert places.search("zzqxv") == () and places.search("a") == ()
    assert places.timezone_at(10.5, 79.1) == "Asia/Kolkata"
    assert places.timezone_at(40.71, -74.0) == "America/New_York"


def test_app_birth_place_time_and_coordinates():
    from streamlit.testing.v1 import AppTest
    from tamil_josiyam.ui.i18n import t
    at = AppTest.from_file(APP, default_timeout=120)
    at.query_params["lang"] = "en"
    at.run()
    at.text_input(key="j_city_q").set_value("Kovilpatti").run()
    at.number_input(key="j_t_h").set_value(7).run()
    at.number_input(key="j_t_m").set_value(5).run()
    at.radio(key="j_t_ap").set_value("PM").run()
    _button(at, t("compute", "en")).click().run()
    _no_exceptions(at)
    person = at.session_state["report"]["chart"]["person"]
    assert person["place"] == "Kovilpatti" and str(person["dt_local"]).endswith("19:05:00")

    at.text_input(key="j_city_q").set_value("zzqxv").run()  # unknown place: compute is blocked, not guessed
    assert _button(at, t("compute", "en")).disabled
    at.checkbox(key="j_city_use").check().run()
    at.number_input(key="j_city_lat").set_value(9.5).run()
    at.number_input(key="j_city_lon").set_value(78.0).run()
    assert not _button(at, t("compute", "en")).disabled
    _button(at, t("compute", "en")).click().run()
    _no_exceptions(at)
    assert at.session_state["report"]["chart"]["person"]["place"] == "9.5000, 78.0000"


def test_app_wedding_date_is_optional():
    from streamlit.testing.v1 import AppTest
    at = AppTest.from_file(APP, default_timeout=120)
    at.query_params["lang"] = "en"
    at.session_state["section"] = "match"
    at.run()
    assert not [d for d in at.date_input if d.key == "wed_d"]  # hidden until asked for
    at.toggle(key="wed_on").set_value(True).run()
    assert [d for d in at.date_input if d.key == "wed_d"]
    _no_exceptions(at)


@pytest.mark.parametrize("lang", ["en", "ta"])
def test_every_detail_row_planet_and_house_has_a_meaning(report, lang):
    from tamil_josiyam.ui import meanings
    from tamil_josiyam.ui.details_view import rows

    m = meanings.row_meanings(report, lang)
    assert not [k for g in rows(report, lang).values() for k, _ in g if k not in m]
    assert len(meanings.planet_meanings(report, lang)) == 9
    assert len(meanings.house_meanings(report, lang)) == 12
    notes = meanings.pair_notes(report, report, lang)
    assert {"rasi", "gana", "yoni", "rajju", "nadi", "star"} <= notes.keys()
