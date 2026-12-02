"""Full horoscope marriage checks, on hand-built charts whose answers can be counted by hand."""

from __future__ import annotations

from datetime import datetime

from tamil_josiyam.data.planets import SIGN_LORDS
from tamil_josiyam.data.rasis import RASIS
from tamil_josiyam.engine.marriage import (
    chevvai_pair, chevvai_person, dasa_sandhi, houses_pair, naga_pair, papa_pair, papa_person,
)

SIGNS = [r["en"] for r in RASIS]


def chart(lagna: str, signs: dict[str, str], degree: float = 15.0) -> dict:
    """Minimal chart: whole-sign houses from `lagna`; every planet at `degree` in its sign."""
    li = SIGNS.index(lagna)
    planets = []
    for name in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"]:
        si = SIGNS.index(signs[name])
        planets.append({"planet": name, "rasi": signs[name], "degree_in_sign": degree,
                        "sidereal_lon": si * 30 + degree, "house_whole_sign": (si - li) % 12 + 1,
                        "retrograde": False})
    pos = {p["planet"]: p for p in planets}
    lords = []
    for h in range(1, 13):
        rasi = SIGNS[(li + h - 1) % 12]
        lord = SIGN_LORDS[rasi]
        lords.append({"house": h, "rasi": rasi, "lord": lord, "lord_house": pos[lord]["house_whole_sign"],
                      "lord_rasi": pos[lord]["rasi"]})
    return {"lagna": {"rasi": lagna}, "planets": planets, "lords": lords}


# Aries lagna. Mars in Libra = 7th from Lagna; Moon in Leo (5th) so Mars is 3rd from Moon;
# Venus in Taurus (2nd) so Mars is 6th from Venus. Jupiter in Gemini (3rd) aspects houses 7, 9 and 11.
BASE = {"Sun": "Taurus", "Moon": "Leo", "Mars": "Libra", "Mercury": "Taurus", "Jupiter": "Gemini",
        "Venus": "Taurus", "Saturn": "Aquarius", "Rahu": "Pisces", "Ketu": "Virgo"}


def test_chevvai_counts_from_lagna_moon_and_venus():
    p = chevvai_person(chart("Aries", BASE))
    assert p["counted"] == {"lagna": 7, "moon": 3, "venus": 6}
    assert p["present_refs"] == ["lagna"] and p["present"]
    # Jupiter's 5th aspect from house 3 falls on house 7, where Mars is.
    jup = next(c for c in p["cancellations"] if c["id"] == "KUJA_JUPITER")
    assert jup["met"] and jup["counts"]
    assert not p["active"] and p["cancelled_by"] == ["KUJA_JUPITER"]


def test_chevvai_exalted_mars_cancels_and_low_confidence_rules_never_count():
    signs = {**BASE, "Mars": "Capricorn", "Jupiter": "Aries"}  # Mars 10th: not a dosham house from Lagna
    p = chevvai_person(chart("Aries", signs))
    assert p["counted"]["lagna"] == 10
    signs = {**BASE, "Mars": "Cancer", "Jupiter": "Sagittarius"}  # Mars 4th, debilitated; Jupiter in 9 aspects 1, 3, 5
    p = chevvai_person(chart("Leo", signs))  # Cancer lagna rule is low confidence: listed, never counted
    leo = next(c for c in p["cancellations"] if c["id"] == "KUJA_CANCER_LEO_LAGNA")
    assert leo["met"] and not leo["counts"]
    assert p["counted"]["lagna"] == 12 and p["active"]


def test_chevvai_pair_balances_when_both_or_neither():
    active = {**BASE, "Mars": "Cancer", "Jupiter": "Sagittarius"}
    a = chart("Leo", active)
    assert chevvai_pair(a, a)["reason"] == "both_active"
    clear = {**BASE, "Mars": "Gemini", "Moon": "Gemini", "Venus": "Gemini"}  # Mars 3rd from all three
    c = chart("Aries", clear)
    assert chevvai_pair(c, c)["reason"] == "neither_active"
    one = chevvai_pair(a, c)
    assert one["one_sided"] == "bride" and one["status"] in {"caution", "concern"}
    assert {x["id"] for x in one["cross"]} == {"CROSS_RAHU_MATCHES_MARS", "CROSS_MARS_SAME_SIGN",
                                              "CROSS_HARD_PLANET_SAME_HOUSE"}


def test_papa_samyam_one_point_per_planet_per_reference():
    # Aries lagna; Moon Leo (house 5); Venus Taurus (house 2).
    # Sun Taurus h2: from Lagna 2 (pt), from Moon 10, from Venus 1 (pt)            -> 2
    # Mars Libra h7: from Lagna 7 (pt), from Moon 3, from Venus 6                  -> 1
    # Saturn Aquarius h11: from Lagna 11, from Moon 7 (pt), from Venus 10          -> 1
    # Rahu Pisces h12: from Lagna 12 (pt), from Moon 8 (pt), from Venus 11         -> 2
    # Ketu Virgo h6: from Lagna 6, from Moon 2 (pt), from Venus 5                  -> 1
    p = papa_person(chart("Aries", BASE))
    assert p["total"] == 7
    rows = {r["planet"]: r for r in p["rows"]}
    assert rows["Sun"]["venus"] == {"house": 1, "point": 1}
    assert rows["Saturn"]["moon"] == {"house": 7, "point": 1}
    assert papa_person(chart("Aries", BASE), include_ketu=False)["total"] == 6


def test_papa_rule_bride_must_not_exceed_groom():
    heavy, light = chart("Aries", BASE), chart("Aries", {**BASE, "Rahu": "Gemini", "Ketu": "Sagittarius"})
    assert papa_person(light)["total"] < papa_person(heavy)["total"]
    assert papa_pair(light, heavy)["status"] == "clear"     # bride lighter
    assert papa_pair(heavy, light)["status"] == "concern"   # bride heavier
    assert papa_pair(heavy, heavy)["status"] == "clear"     # equal is accepted


def test_naga_rahu_ketu_in_7_or_8_from_lagna_or_moon():
    b = chart("Aries", {**BASE, "Rahu": "Libra", "Ketu": "Aries"})   # Rahu 7th from Lagna
    g = chart("Aries", {**BASE, "Rahu": "Gemini", "Ketu": "Sagittarius", "Moon": "Aries"})  # 3/9 from Lagna and Moon
    res = naga_pair(b, g)
    assert res["bride"]["present"] and not res["groom"]["present"]
    assert res["status"] == "caution" and res["confidence"] == "low"
    assert naga_pair(b, b)["status"] == "clear"


def test_dasa_sandhi_flags_changes_within_a_year():
    def dasa(*changes):
        periods, prev = [], datetime(1990, 1, 1)
        for lord, when in changes:
            periods.append({"lord": "Ketu" if not periods else periods[-1]["next"], "start": prev, "end": when, "next": lord})
            prev = when
        periods.append({"lord": periods[-1]["next"], "start": prev, "end": datetime(2100, 1, 1)})
        return {"periods": periods}

    start = datetime(2027, 1, 1)
    b = dasa(("Venus", datetime(2030, 3, 1)))
    g_close = dasa(("Sun", datetime(2030, 10, 1)))
    g_far = dasa(("Sun", datetime(2034, 1, 1)))
    close = dasa_sandhi(b, g_close, start)
    assert close["status"] == "caution" and close["close"][0]["gap_days"] == 214
    assert dasa_sandhi(b, g_far, start)["status"] == "clear"
    beyond = dasa_sandhi(b, dasa(("Sun", datetime(2040, 1, 1))), start)  # 13 years out: not checked
    assert beyond["groom_changes"] == []


def test_marriage_houses_exchange_cancels_when_both_have_it():
    # Aries lagna: 7th lord Venus, 8th lord Mars. Exchange = Venus in Scorpio (8th), Mars in Libra (7th).
    ex = chart("Aries", {**BASE, "Venus": "Scorpio", "Mars": "Libra"})
    plain_c = chart("Aries", BASE)
    one = houses_pair(ex, plain_c)
    assert one["bride"]["exchange_7_8"] and one["bride"]["found"] == ["exchange_7_8"]
    both = houses_pair(ex, ex)
    assert both["exchange_balanced"] and both["bride"]["found"] == [] and both["status"] == "clear"


# ---------------------------------------------------------------- life areas (engine/life_reading.py)
def _report(lagna, signs, gender="unspecified"):
    from tamil_josiyam.engine.dignity import analyze_dignity
    ch = chart(lagna, signs)
    ch["person"] = {"dt_local": "1990-01-01 12:00:00", "gender": gender}
    return {"chart": ch, "dignity": analyze_dignity(ch), "dasa": {"periods": []}}


def test_life_area_lord_in_dusthana_harms_and_benefic_aspect_rescues():
    from tamil_josiyam.engine.life_reading import read_area
    # Aries lagna: 10th lord Saturn. Saturn in Virgo = house 6 (a hard house).
    signs = {**BASE, "Saturn": "Virgo", "Jupiter": "Gemini"}  # Jupiter in 3 does not aspect 10 (3+5=7, 3+9=11)
    codes = {f["code"] for f in read_area("career", _report("Aries", signs))["factors"]}
    assert "LORD_DUSTHANA" in codes
    signs = {**signs, "Jupiter": "Virgo"}  # Jupiter in 6 aspects 10 (its 5th)
    codes = {f["code"] for f in read_area("career", _report("Aries", signs))["factors"]}
    assert "LORD_DUSTHANA_RESCUED" in codes and "LORD_DUSTHANA" not in codes


def test_life_area_strong_lord_and_lagna_lord_here():
    from tamil_josiyam.engine.life_reading import read_area
    # Aries lagna; 7th lord Venus exalted in Pisces (house 12); Lagna lord Mars in Libra (house 7).
    # Jupiter in Cancer (house 4) aspects 8, 10 and 12, not the 7th, so nothing rescues Venus in 12.
    signs = {**BASE, "Venus": "Pisces", "Mars": "Libra", "Jupiter": "Cancer"}
    a = read_area("marriage", _report("Aries", signs))
    codes = {f["code"]: f for f in a["factors"]}
    assert codes["LORD_STRONG"]["why"] == ["exalted"]
    assert "LORD_DUSTHANA" in codes                       # Venus sits in 12 (Phaladeepika 15.5)
    assert codes["LAGNA_LORD_HERE"]["lord"] == "Mars"     # 15.9
    assert "HARD_IN" not in codes                          # the Lagna lord is not also counted as a hard planet
    signs = {**signs, "Jupiter": "Gemini"}                 # Jupiter in 3 aspects 7 (its 5th): rescued
    codes = {f["code"] for f in read_area("marriage", _report("Aries", signs))["factors"]}
    assert "LORD_DUSTHANA_RESCUED" in codes
    assert a["verdict"] in {"strong", "good", "mixed", "effort"}


def test_life_area_house_six_occupants_not_scored_and_no_house_eight():
    from tamil_josiyam.engine.life_reading import AREAS, read_area
    signs = {**BASE, "Saturn": "Virgo"}  # Saturn in 6 for Aries lagna
    f = read_area("work_health", _report("Aries", signs))["factors"]
    assert any(x["code"] == "OCCUPANTS_DISPUTED" and x["sign"] == 0 for x in f)
    assert all(8 not in v["houses"] for v in AREAS.values())


def test_life_area_female_chart_adds_jupiter_for_marriage():
    from tamil_josiyam.engine.life_reading import read_area
    assert read_area("marriage", _report("Aries", BASE, "female"))["female_jupiter"]
    assert not read_area("marriage", _report("Aries", BASE, "male"))["female_jupiter"]


def test_life_area_timing_lists_lord_periods():
    from tamil_josiyam.engine.life_reading import _windows
    md = {"lord": "Venus", "start": datetime(2025, 1, 1), "end": datetime(2045, 1, 1), "children": [
        {"lord": "Venus", "start": datetime(2025, 1, 1), "end": datetime(2028, 5, 1)},
        {"lord": "Sun", "start": datetime(2028, 5, 1), "end": datetime(2029, 5, 1)}]}
    md2 = {"lord": "Sun", "start": datetime(2045, 1, 1), "end": datetime(2051, 1, 1), "children": []}
    w = _windows([md, md2], {"Venus"}, datetime(2026, 1, 1), 15)
    assert len(w) == 1 and w[0]["md"] == "Venus" and w[0]["active"]
    w = _windows([md, md2], {"Sun"}, datetime(2026, 1, 1), 15)
    assert [(x["md"], x["ad"]) for x in w] == [("Venus", "Sun")]  # the Sun main period starts after 15 years


# ---------------------------------------------------------------- more about you (engine/about_you.py)
def test_about_tables_cover_every_star_and_sign_in_both_languages():
    from tamil_josiyam.data.brihat_jataka import MOON_SIGN_TRAITS, STAR_TRAITS
    from tamil_josiyam.data.nakshatras import NAKSHATRAS
    assert set(STAR_TRAITS) == {n["en"] for n in NAKSHATRAS}
    assert len(MOON_SIGN_TRAITS) == 12
    for v in list(STAR_TRAITS.values()) + list(MOON_SIGN_TRAITS.values()):
        assert len(v[1]) == len(v[2]) and len(v[3]) == len(v[4])
        assert v[1] or v[3]


def test_livelihood_chain_follows_brihat_jataka_10_1():
    from tamil_josiyam.engine.about_you import livelihood
    # Aries lagna: 10th = Capricorn, lord Saturn. Saturn's navamsa sign set to Leo, so the giver is the Sun.
    r = _report("Aries", {**BASE, "Moon": "Cancer", "Sun": "Aries"})
    r["chart"]["moon_rasi"] = "Cancer"
    r["vargas"] = {"D9": {"planets": [{"planet": p, "rasi": "Leo" if p == "Saturn" else "Aries"} for p in
                                      ("Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu")]}}
    w = livelihood(r)
    lagna = next(c for c in w["chains"] if c["from"] == "lagna")
    assert (lagna["tenth"], lagna["lord"], lagna["navamsa"], lagna["giver"]) == ("Capricorn", "Saturn", "Leo", "Sun")
    moon = next(c for c in w["chains"] if c["from"] == "moon")
    assert (moon["tenth"], moon["lord"]) == ("Aries", "Mars")  # 10th from Cancer
    assert w["givers"][0] == "Sun" and "Mars" in w["givers"]   # Mars in Aries navamsa: its own sign


def test_your_planets_merge_when_lagna_and_moon_share_a_ruler():
    from tamil_josiyam.engine.about_you import _your_planets
    assert [(p["planet"], p["roles"]) for p in _your_planets("Mars", "Mars")] == [("Mars", ["lagna", "moon"])]
    assert len(_your_planets("Mars", "Venus")) == 2


# ---------------------------------------------------------------- PDF report
def test_pdf_reports_both_languages():
    from tamil_josiyam.engine.marriage import full_match
    from tamil_josiyam.engine.pipeline import full_report
    from tamil_josiyam.engine.porutham import match_porutham
    from tamil_josiyam.ui import report_pdf

    b = full_report(name="b", dt_local=datetime(1996, 3, 2, 6, 15), tz_name="Asia/Kolkata",
                    lat=13.0827, lon=80.2707, gender="female")
    g = full_report(name="g", dt_local=datetime(1992, 11, 20, 22, 40), tz_name="Asia/Kolkata",
                    lat=13.0827, lon=80.2707, gender="male")
    star = match_porutham(b["chart"]["moon_nakshatra"], g["chart"]["moon_nakshatra"],
                          b["chart"]["moon_rasi"], g["chart"]["moon_rasi"])
    bundle = {"bride": b, "groom": g, "star": star, "wedding": None,
              "match": full_match(b, g, star_match=star, start=datetime(2027, 2, 1, 12))}
    for lang in ("en", "ta"):
        for data in (report_pdf.horoscope_pdf(b, lang, "Lakshmi", "Chennai"),
                     report_pdf.match_pdf(bundle, lang, ("A", "B"))):
            assert data.startswith(b"%PDF") and len(data) > 20_000


def test_pdf_blocks_keep_ticks_as_words():
    from tamil_josiyam.ui.report_pdf import blocks

    out = blocks('<div class="check yes"><span class="mark">✓</span><div class="ck-title">Rajju</div>'
                 '<div class="ck-say">Long life</div></div>'
                 '<ul><li><span class="mk no">✗</span><span>Mars own sign</span><span class="tag">counted</span></li></ul>')
    assert out[0] == ("li", "Rajju · Long life · matches", "good")
    assert out[1] == ("li", "Mars own sign · counted · does not apply", "")


def test_word_list_has_the_new_entries():
    from tamil_josiyam.data.glossary import TERMS, localize

    for key in ("MIDHEAVEN", "YONI_ANIMAL", "KENDRA", "D10_DASAMSA", "MONTH_THAI", "CHANDRASHTAMAM", "TARA_BALAM"):
        rec = localize(TERMS[key], "ta")
        assert rec["label"] and rec["what"] and rec["tells"]
    assert len(TERMS) >= 260
