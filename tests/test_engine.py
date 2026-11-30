"""Golden-reference and unit tests for the Tamil Josiyam engine."""

from __future__ import annotations

from datetime import datetime

from tamil_josiyam.data.ashtakavarga import EXPECTED_TOTALS, SAV_TOTAL, RAMAN_1918_SIGNS, RAMAN_1918_SUN_BAV, RAMAN_1918_SAV
from tamil_josiyam.data.nakshatras import NAKSHATRAS, nakshatra_from_longitude, NAKSHATRA_SPAN
from tamil_josiyam.data.planets import NATURAL_FRIENDS, NATURAL_ENEMIES, VIMSHOTTARI_YEARS, VIMSHOTTARI_SEQUENCE
from tamil_josiyam.data.tamil_calendar import samvatsara_for_tamil_year_start, SAMVATSARA
from tamil_josiyam.data.terminology import normalize_query
from tamil_josiyam.data.rules_catalog import RULES, KALASARPA_TYPES
from tamil_josiyam.engine.ashtakavarga import compute_ashtakavarga
from tamil_josiyam.engine.porutham import match_porutham, _dina, _rajju, _vedha, _mahendra, _rasi
from tamil_josiyam.engine.dignity import natural_relation, compound_relation, temporal_relation
from tamil_josiyam.engine.dasa import vimshottari_balance
from tamil_josiyam.engine.chart import build_chart
from tamil_josiyam.engine.varga import varga_sign_index
from tamil_josiyam.engine.intent import route
from tamil_josiyam.schema import Rule


def test_nakshatra_count_and_lords():
    assert len(NAKSHATRAS) == 27
    assert NAKSHATRAS[0]["en"] == "Ashwini" and NAKSHATRAS[0]["lord"] == "Ketu"
    assert NAKSHATRAS[1]["lord"] == "Venus"
    assert NAKSHATRAS[2]["lord"] == "Sun"
    assert NAKSHATRAS[26]["en"] == "Revati" and NAKSHATRAS[26]["lord"] == "Mercury"
    # 108 padas
    n = nakshatra_from_longitude(0.0)
    assert n["pada"] == 1
    n = nakshatra_from_longitude(NAKSHATRA_SPAN - 0.001)
    assert n["en"] == "Ashwini" and n["pada"] == 4


def test_vimshottari_years_sum_120():
    assert sum(VIMSHOTTARI_YEARS.values()) == 120
    assert VIMSHOTTARI_SEQUENCE[0] == "Ketu"
    assert len(VIMSHOTTARI_SEQUENCE) == 9


def test_grah_maitri_bphs():
    assert "Moon" in NATURAL_FRIENDS["Sun"]
    assert "Venus" in NATURAL_ENEMIES["Sun"]
    assert NATURAL_ENEMIES["Moon"] == []
    assert natural_relation("Saturn", "Sun") == "enemy"
    assert compound_relation("friend", "friend") == "great_friend"
    assert compound_relation("enemy", "enemy") == "great_enemy"
    assert compound_relation("friend", "enemy") == "neutral"


def test_ashtakavarga_raman_1918():
    # Fake a chart-like object with Raman's sign indices
    rasis = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
             "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"]
    inv = {v: k for k, v in enumerate(rasis)}
    # Map planet -> rasi name from RAMAN_1918_SIGNS which stores sign INDEX
    names = {0: "Aries", 1: "Taurus", 2: "Gemini", 3: "Cancer", 4: "Leo", 5: "Virgo",
             6: "Libra", 7: "Scorpio", 8: "Sagittarius", 9: "Capricorn", 10: "Aquarius", 11: "Pisces"}
    planets = []
    for p, idx in RAMAN_1918_SIGNS.items():
        if p == "Lagna":
            continue
        planets.append({
            "planet": p, "rasi": names[idx], "sidereal_lon": idx * 30 + 5,
            "house_whole_sign": 1, "retrograde": False, "degree_in_sign": 5,
            "nakshatra": "Ashwini", "pada": 1,
        })
    # add rahu/ketu dummy for chart completeness not used by AV
    for p, r in [("Rahu", "Aries"), ("Ketu", "Libra")]:
        planets.append({"planet": p, "rasi": r, "sidereal_lon": 0, "house_whole_sign": 1,
                        "retrograde": True, "degree_in_sign": 0, "nakshatra": "Ashwini", "pada": 1})
    chart = {
        "lagna": {"rasi": names[RAMAN_1918_SIGNS["Lagna"]]},
        "planets": planets,
    }
    av = compute_ashtakavarga(chart)
    assert av["sav_total"] == SAV_TOTAL
    for k, tot in EXPECTED_TOTALS.items():
        assert av["totals"][k] == tot
    assert av["bhinna"]["Sun"] == RAMAN_1918_SUN_BAV
    assert av["sarva"] == RAMAN_1918_SAV


def test_porutham_known_rules():
    # Same nakshatra: dina remainder 1 (janma) — raman remainder should fail
    d = _dina("Rohini", "Rohini")
    assert d["count"] == 1 and d["match"] is False
    # Mahendra 4th
    m = _mahendra("Ashwini", "Rohini")  # 1 to 4 = 4
    assert m["count"] == 4 and m["match"] is True
    r = _rajju("Mrigashira", "Chitra")  # both Siro
    assert r["match"] is False
    v = _vedha("Ashwini", "Jyeshtha")
    assert v["match"] is False
    res = match_porutham("Rohini", "Pushya", "Taurus", "Cancer", schema="tamil_10_standard_v1")
    assert res["total"] == 10
    assert "rajju_ok" in res["gates"]
    assert "Nadi Porutham" in res["nadi_vs_nadi_jothidam"] or "Nadi" in res["nadi_vs_nadi_jothidam"]
    assert res["factors"]["rasi"]["seventh"] is False


def test_samvatsara_prabhava_1987():
    s = samvatsara_for_tamil_year_start(1987)
    assert s["en"] == "Prabhava" and s["index"] == 1
    s2 = samvatsara_for_tamil_year_start(2024)
    # 2024 Puthandu = Krodhi (index 38) per Wikipedia table
    assert s2["en"] == "Krodhi"
    assert len(SAMVATSARA) == 60 and SAMVATSARA[-1][1] == "Akshaya"


def test_terminology_aliases():
    hits = normalize_query("எனக்கு சனி திசை மற்றும் ஏழரை சனி")
    assert "PLANET_SATURN" in hits
    assert "DASA_MAHA" in hits
    r = route("Will I get this job? KP prashna")
    assert "kp_prashna" in r["domains"]


def test_every_rule_has_provenance():
    assert len(RULES) >= 20
    for rid, rule in RULES.items():
        assert isinstance(rule, Rule)
        assert rule.rule_id == rid
        assert rule.source
        assert rule.confidence in {"high", "medium", "low"}
        assert rule.taxonomy in {"jyotisha", "nadi_tradition", "related"}
    assert len(KALASARPA_TYPES) == 12


def test_navamsa_formula_examples():
    # 0° Aries movable → first navamsa Aries
    assert varga_sign_index(0.0, 9) == 0
    # 15° Taurus (fixed) — 5th navamsa of Taurus starting from Capricorn (9th from Taurus)
    # Taurus index 1, fixed start = 1+8=9 Capricorn, 15° is pada index 4 (0-based)
    assert varga_sign_index(30 + 15, 9) == (9 + 4) % 12


def test_dasa_balance_ashwini_start():
    # Moon at 0° Aries = Ashwini start, Ketu dasa almost full 7y remaining
    b = vimshottari_balance(0.0)
    assert b["lord"] == "Ketu"
    assert b["balance_years"] == 7
    # Moon at end of Ashwini
    b2 = vimshottari_balance(NAKSHATRA_SPAN - 0.0001)
    assert b2["lord"] == "Ketu"
    assert b2["balance_years"] < 0.01


def test_india_independence_chart_signs():
    """Golden: 15 Aug 1947 00:00 IST Delhi, Lahiri — Taurus lagna, Cancer stellium, Mars Gemini.

    Sources: multiple published India national charts under Lahiri (Taurus lagna).
    """
    ch = build_chart(
        "India",
        datetime(1947, 8, 15, 0, 0, 0),
        "Asia/Kolkata",
        28.6139, 77.2090,
        place_name="Delhi",
        ayanamsa_mode="lahiri",
        node_type="mean",
    )
    assert ch["lagna"]["rasi"] == "Taurus", ch["lagna"]
    by = {p["planet"]: p["rasi"] for p in ch["planets"]}
    assert by["Sun"] == "Cancer"
    assert by["Moon"] == "Cancer"
    assert by["Mars"] == "Gemini"
    assert by["Jupiter"] == "Libra"
    assert by["Rahu"] == "Taurus"
    assert by["Ketu"] == "Scorpio"
    # Saturn and Venus/Mercury in Cancer on the published Lahiri India chart
    assert by["Saturn"] == "Cancer"
    assert by["Venus"] == "Cancer"
    assert 5.0 <= ch["lagna"]["degree_in_sign"] <= 12.0
    moon = next(p for p in ch["planets"] if p["planet"] == "Moon")
    assert moon["nakshatra"] == "Pushya"


def test_panchangam_tamil_year_puthandu_2024():
    from tamil_josiyam.engine.panchangam import compute_panchangam
    p = compute_panchangam(datetime(2024, 4, 14, 8, 0), "Asia/Kolkata", 13.08, 80.27)
    assert p["tamil_month"]["en"] == "Chithirai"
    assert p["tamil_year"]["en"] == "Krodhi"
    p2 = compute_panchangam(datetime(2024, 1, 15, 8, 0), "Asia/Kolkata", 13.08, 80.27)
    assert p2["tamil_year"]["en"] == "Sobhakrit"
    assert p2["anchored_at"] == "sunrise"


def test_pipeline_sav_and_namakaranam():
    from tamil_josiyam.engine.pipeline import full_report
    rep = full_report("T", datetime(1990, 5, 15, 9, 30), "Asia/Kolkata", 13.0827, 80.2707)
    assert rep["ashtakavarga"]["sav_total"] == 337
    assert rep["chart"]["moon_nakshatra"] == "Uttara Ashadha"
    assert rep["namakaranam"]["latin"] == "Be"
    assert rep["doshas"]["kalasarpa"]["complete"] is False
    assert rep["doshas"]["kalasarpa"]["type"] is None


def test_gana_nadi_partition():
    from collections import Counter
    from tamil_josiyam.data.nakshatras import NAKSHATRAS
    g = Counter(n["gana"] for n in NAKSHATRAS)
    n = Counter(n["nadi"] for n in NAKSHATRAS)
    u = Counter(n["guna"] for n in NAKSHATRAS)
    assert g == {"Deva": 9, "Manushya": 9, "Rakshasa": 9}
    assert n == {"Adi": 9, "Madhya": 9, "Antya": 9}
    assert u == {"Sattva": 9, "Rajas": 9, "Tamas": 9}


def test_rasi_porutham_sama_saptama_is_a_match():
    """Tamil sources: 7th is best; 6/8 is the dosha. Engine previously failed 7th — regression lock."""
    r = _rasi("Cancer", "Capricorn")
    assert r["seventh"] is True and r["match"] is True and r["grade"] == "sama_saptama"
    r6 = _rasi("Taurus", "Libra")
    assert r6["shashtashtama"] is True and r6["match"] is False
    r8 = _rasi("Taurus", "Sagittarius")
    assert r8["shashtashtama"] is True and r8["match"] is False
    r12 = _rasi("Aries", "Pisces")
    assert r12["match"] is True  # 12th is not a default fail
    r12b = _rasi("Aries", "Pisces", mode="prokerala_6_8_12")
    assert r12b["match"] is False


def test_vimshottari_balance_does_not_rescale_antardashas():
    """Moon at 50% Ashwini: remaining Ketu 3.5y must keep full-MD antardasha lengths."""
    import pytest
    from tamil_josiyam.engine.dasa import build_dasa
    moon_lon = NAKSHATRA_SPAN / 2.0
    birth = datetime(2000, 1, 1, 12, 0)
    chart = {
        "person": {"dt_local": birth.isoformat(sep=" ")},
        "planets": [{"planet": "Moon", "sidereal_lon": moon_lon}],
    }
    dasa = build_dasa(chart, levels=2)
    first = dasa["periods"][0]
    assert first["lord"] == "Ketu"
    assert first["years"] == pytest.approx(3.5, abs=0.01)
    ads = first["children"]
    assert ads[0]["lord"] == "Rahu"
    # Full Ketu-Rahu AD = 7 * 18/120 = 1.05y; elapsed 3.5 falls 0.4667y into that AD remaining.
    assert ads[0]["years"] == pytest.approx(0.466666, abs=0.02)
    assert ads[1]["lord"] == "Jupiter"
    assert ads[1]["years"] == pytest.approx(7 * 16 / 120, abs=0.002)
    assert [a["lord"] for a in ads] == ["Rahu", "Jupiter", "Saturn", "Mercury"]


def test_ashtakavarga_table_row_sums():
    from tamil_josiyam.data.ashtakavarga import BHINNA
    for planet, contributors in BHINNA.items():
        total = sum(len(hs) for hs in contributors.values())
        assert total == EXPECTED_TOTALS[planet], (planet, total)


def test_puthandu_2024_chennai_matches_drik_limbs():
    """Golden: Drik Panchang Chennai 14 Apr 2024 sunrise-anchored limbs."""
    from tamil_josiyam.engine.panchangam import compute_panchangam
    p = compute_panchangam(datetime(2024, 4, 14, 8, 0), "Asia/Kolkata", 13.0827, 80.2707)
    assert p["tithi"]["name"] == "Shashthi"
    assert p["nakshatra"]["en"] == "Ardra"
    assert p["yoga"]["name"] == "Atiganda"
    assert p["vara"]["en"] == "Sun"
    assert p["tithi"]["paksha"] == "shukla"
    assert p["moon_rasi"]["en"] == "Gemini"
    assert p["tamil_month"]["en"] == "Chithirai"
    assert p["tamil_year"]["en"] == "Krodhi"
    assert p["karana"]["name"] in {"Taitila", "Kaulava"}  # Shashthi = Kaulava then Taitila
    # Sunday Rahu Kalam is the 8th daylight eighth (~16:48–18:22 on Drik)
    start = p["rahu_kalam"]["start"]
    assert "16:" in start or "17:" in start or "15:" in start
    assert p["ayana"] == "Uttarayana"


def test_nadi_module_never_fabricates_a_leaf():
    from tamil_josiyam.related import NADI_EDUCATION
    assert "never generate or fabricate" in NADI_EDUCATION["never"].lower()
    assert "nadi_porutham" in NADI_EDUCATION["distinction"]
    assert "nadi_jothidam" in NADI_EDUCATION["distinction"]


def test_rahu_kalam_weekday_parts():
    from tamil_josiyam.data.tamil_calendar import RAHU_KALAM_PART
    # Python weekday(): Mon=0 … Sun=6. Sunday 8th part, Monday 2nd part.
    assert RAHU_KALAM_PART[6] == 8
    assert RAHU_KALAM_PART[0] == 2


def test_amrita_siddhi_monday_is_mrigashira_not_revati():
    from tamil_josiyam.data.muhurtham_tables import AMRITA_SIDDHI, AMRITA_SIDDHI_VARIANT_MONDAY_REVATI
    from tamil_josiyam.engine.muhurtham import score_event
    assert AMRITA_SIDDHI[0] == "Mrigashira"
    assert AMRITA_SIDDHI[4] == "Revati"
    assert AMRITA_SIDDHI[6] == "Hasta"
    assert AMRITA_SIDDHI_VARIANT_MONDAY_REVATI == "Revati"
    panch = {
        "nakshatra": {"en": "Mrigashira"},
        "moon_rasi": {"en": "Taurus"},
        "tithi": {"rikta": False, "name": "Panchami"},
        "karana": {"vishti": False},
        "yoga": {"inauspicious": False, "name": "Siddha"},
        "tamil_month": {"en": "Chithirai"},
        "vara": {"weekday": 0, "en": "Mon"},
        "when": "2026-09-14 12:00:00",
        "rahu_kalam": {"start": "07:30"},
    }
    s = score_event(panch, "Rohini", "Taurus", "travel")
    assert any("Amrita" in r for r in s["reasons"])


def test_tamil_vasya_diverges_on_libra_virgo():
    from tamil_josiyam.data.porutham_tables import RAMAN_VASYA, TAMIL_VASYA
    from tamil_josiyam.engine.porutham import _vasya
    assert "Virgo" in RAMAN_VASYA["Libra"]
    assert "Virgo" not in TAMIL_VASYA["Libra"]
    assert "Virgo" in TAMIL_VASYA["Scorpio"]
    assert _vasya("Libra", "Virgo", "raman")["match"] is True
    assert _vasya("Libra", "Virgo", "tamil")["match"] is False


def test_expanded_tables_inventory():
    from tamil_josiyam.data.muhurtham_tables import EVENT_RULES
    from tamil_josiyam.data.cities import CITIES
    from tamil_josiyam.data.remedies import NAVAGRAHA_GRAPH, KM_FROM_KUMBAKONAM, NAVAGRAHA_CIRCUIT
    from tamil_josiyam.data.source_registry import SOURCES
    from tamil_josiyam.data.golden_references import GOLDEN_PANCHANGAM, GOLDEN_CHARTS
    from tamil_josiyam.data.life_areas import LIFE_AREAS
    from tamil_josiyam.data.gochara_tables import SADE_SATI_HOUSES
    assert set(EVENT_RULES) >= {
        "marriage", "griha_pravesam", "namakaranam", "upanayanam",
        "education", "travel", "business", "vehicle", "seemantham",
        "ear_piercing", "religious",
    }
    assert len(CITIES) >= 35
    assert "Karaikal" in CITIES and "Chennai" in CITIES
    assert NAVAGRAHA_CIRCUIT[-2:] == ["Rahu", "Ketu"]
    assert len(NAVAGRAHA_GRAPH) == 9
    assert KM_FROM_KUMBAKONAM["Saturn"] == 55
    assert len(SOURCES) >= 20
    assert any(g["id"] == "puthandu_2024_chennai_drik" for g in GOLDEN_PANCHANGAM)
    assert any(g["id"] == "india_independence_1947" for g in GOLDEN_CHARTS)
    assert SADE_SATI_HOUSES == {12, 1, 2}
    assert "health" in LIFE_AREAS


def test_namakaranam_uttara_ashadha_be_vs_bhe_variant():
    from tamil_josiyam.data.namakaranam import syllables_for
    s = syllables_for(20, 1)
    assert s["latin"] == "Be"
    assert s["tamil"] == "பே"
    assert s["variant"]["latin"] == "Bhe"
    assert s["table"] == "drik_swar_siddhanta_v1"


def test_i18n_planet_and_ui_strings():
    from tamil_josiyam.ui.i18n import planet_label, rasi_label, nak_label, t, nak_en, rasi_en
    assert planet_label("Saturn", "ta") == "சனி"
    assert planet_label("Saturn", "en") == "Saturn"
    assert rasi_label("Cancer", "ta") == "கடகம்"
    assert nak_label("Rohini", "ta") == "ரோகிணி"
    assert nak_en("ரோகிணி") == "Rohini"
    assert rasi_en("மேஷம்") == "Aries"
    assert t("compute", "en") == "Compute"
    assert t("compute", "ta") == "கணி"
    assert "Lucide" in t("icon_credit", "en")
    assert t("hero_alt", "en").startswith("South Indian")
    assert t("tab_portrait", "en") == "About you"
    assert t("everyday_words", "en").startswith("In everyday")
    assert "2000" not in t("date_range_note", "en") or "Not capped" in t("date_range_note", "en")
    assert "1900" in t("date_range_note", "en") and "2053" in t("date_range_note", "en")
    from tamil_josiyam.viz.charts import south_indian_svg
    svg = south_indian_svg({
        "lagna": {"rasi": "Gemini", "lon": 70.0},
        "planets": [{"planet": "Moon", "rasi": "Sagittarius", "sidereal_lon": 270.0, "retrograde": False}],
    }, lang="en", theme="light")
    assert "#fffcf7" in svg
    assert "#fff8ee" in svg
    assert "South Indian" in svg
    svg_ta = south_indian_svg({
        "lagna": {"rasi": "Gemini", "lon": 70.0},
        "planets": [{"planet": "Moon", "rasi": "Sagittarius", "sidereal_lon": 270.0, "retrograde": False}],
    }, lang="ta", theme="light")
    assert "மிதுனம்" in svg_ta


def test_brand_and_chart_svgs():
    from tamil_josiyam.ui.theme import BRAND, PAPER, brand_header_html
    from tamil_josiyam.viz.charts import bars_svg, porutham_strip_svg, muhurtham_score_svg
    html = brand_header_html("Title", "Caption", "Kicker")
    assert BRAND.startswith("#") and PAPER.startswith("#")
    assert "brand-title" in html and "Kicker" in html
    svg = bars_svg([("Aries", 28), ("Taurus", 12)], "SAV", max_v=40)
    assert "Aries" in svg and "28" in svg
    strip = porutham_strip_svg({"dina": {"match": True}, "gana": {"match": False}}, ["dina", "gana"], lang="en")
    assert "Yes" in strip and "No" in strip
    scores = muhurtham_score_svg([{"date": "2026-09-18T12:00:00", "score": 3}, {"date": "2026-09-19T12:00:00", "score": -1}], lang="en")
    assert "Muhurtham" in scores


def test_lucide_style_icons_use_brand_color():
    from tamil_josiyam.ui.icons import icon, icon_rail, section_head
    from tamil_josiyam.ui.theme import BRAND, GOLD
    svg = icon("sun")
    assert "svg" in svg and BRAND in svg
    assert "M12 2v2" in svg
    rail = icon_rail([("moon", "Moon"), ("heart", "Match")])
    assert "icon-chip" in rail and "Moon" in rail
    head = section_head("calendar", "Panchangam")
    assert "Panchangam" in head and "icon-tile" in head
    assert "<rect" in icon("si-chart")
    assert GOLD in icon("kolam") and "<circle" in icon("wheel")
    from pathlib import Path
    assets = Path(__file__).resolve().parents[1] / "tamil_josiyam" / "ui" / "assets"
    assert (assets / "header-banner.png").is_file()
    assert (assets / "empty-kolam.png").is_file()
    assert (assets / "app-mark.png").is_file()


def test_de421_civil_window_covers_present():
    from datetime import date
    from tamil_josiyam.engine.ephemeris import DE421_MAX_DATE, DE421_MIN_DATE
    today = date.today()
    assert DE421_MIN_DATE == date(1900, 1, 1)
    assert DE421_MAX_DATE == date(2053, 10, 9)
    assert DE421_MIN_DATE < today < DE421_MAX_DATE
    assert DE421_MAX_DATE.year >= 2053


def test_dignity_degree_bands_before_whole_sign_exaltation():
    from tamil_josiyam.engine.dignity import dignity_of
    assert dignity_of("Moon", "Taurus", 3.0) == "exalted"
    assert dignity_of("Moon", "Taurus", 10.0) == "moolatrikona"
    assert dignity_of("Moon", "Taurus", 25.0) == "exalted"
    assert dignity_of("Moon", "Cancer", 12.0) == "own"
    assert dignity_of("Mercury", "Virgo", 10.0) == "exalted"
    assert dignity_of("Mercury", "Virgo", 18.0) == "moolatrikona"
    assert dignity_of("Mercury", "Virgo", 25.0) == "own"
    assert dignity_of("Sun", "Leo", 10.0) == "moolatrikona"
    assert dignity_of("Sun", "Leo", 25.0) == "own"
    assert dignity_of("Sun", "Aries", 10.0) == "exalted"


def test_shadbala_uccha_peaks_at_exaltation_degree():
    from tamil_josiyam.engine.shadbala import shadbala
    names = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
             "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"]
    # Sun exalted at 10° Aries (lon 10). Place others in later signs, house 2 (not kendra).
    def planet(name, rasi, deg):
        idx = names.index(rasi)
        return {
            "planet": name, "rasi": rasi, "degree_in_sign": deg,
            "sidereal_lon": idx * 30 + deg, "house_whole_sign": 2,
            "retrograde": False, "nakshatra": "Ashwini", "pada": 1,
        }
    base = {
        "Sun": ("Aries", 10.0),
        "Moon": ("Cancer", 5.0),
        "Mars": ("Aries", 20.0),
        "Mercury": ("Gemini", 5.0),
        "Jupiter": ("Sagittarius", 5.0),
        "Venus": ("Libra", 5.0),
        "Saturn": ("Aquarius", 5.0),
    }
    chart_exact = {
        "person": {"dt_local": "1990-05-15 09:30:00"},
        "planets": [planet(n, r, d) for n, (r, d) in base.items()],
    }
    chart_off = {
        "person": {"dt_local": "1990-05-15 09:30:00"},
        "planets": [planet(n, r, d + (10 if n == "Sun" else 0)) for n, (r, d) in base.items()],
    }
    exact = shadbala(chart_exact)["planets"]["Sun"]["sthana"]
    off = shadbala(chart_off)["planets"]["Sun"]["sthana"]
    assert exact > off


def test_catalog_has_dasa_and_panchanga_rule_ids():
    assert "DASA_VIMSHOTTARI_001" in RULES
    assert "PANCHANGA_TITHI_001" in RULES
    assert RULES["DASA_VIMSHOTTARI_001"].source
    assert RULES["PANCHANGA_TITHI_001"].confidence


def test_raja_yoga_yogakaraka_not_lagna_only():
    from tamil_josiyam.engine.yoga import detect_yogas
    rasis = ["Cancer", "Leo", "Virgo", "Libra", "Scorpio", "Sagittarius",
             "Capricorn", "Aquarius", "Pisces", "Aries", "Taurus", "Gemini"]
    lords_cycle = ["Moon", "Sun", "Mercury", "Venus", "Mars", "Jupiter",
                   "Saturn", "Saturn", "Jupiter", "Mars", "Venus", "Mercury"]
    seen = {}
    for i, lord in enumerate(lords_cycle):
        if lord not in seen:
            seen[lord] = {
                "planet": lord, "rasi": rasis[i], "degree_in_sign": 5.0,
                "sidereal_lon": ((3 + i) % 12) * 30 + 5,
                "house_whole_sign": i + 1, "retrograde": False,
                "nakshatra": "Ashwini", "pada": 1,
            }
    for extra, rasi, h in (("Rahu", "Taurus", 11), ("Ketu", "Scorpio", 5)):
        seen[extra] = {
            "planet": extra, "rasi": rasi, "degree_in_sign": 0.0,
            "sidereal_lon": 0.0, "house_whole_sign": h, "retrograde": True,
            "nakshatra": "Ashwini", "pada": 1,
        }
    lords = []
    for h in range(1, 13):
        lords.append({
            "house": h, "rasi": rasis[h - 1], "lord": lords_cycle[h - 1],
            "lord_house": seen[lords_cycle[h - 1]]["house_whole_sign"],
        })
    chart = {
        "lagna": {"rasi": "Cancer"},
        "planets": list(seen.values()),
        "lords": lords,
    }
    firings = {f.rule_id: f for f in detect_yogas(chart)}
    raja = firings["RAJA_YOGA_001"]
    assert raja.fired
    assert "Mars" in raja.details.get("yogakaraka", [])


def test_glossary_covers_core_terms_and_languages():
    from tamil_josiyam.data.glossary import TERMS, lookup, localize
    for key in ("LAGNA", "NAKSHATRA", "VIMSHOTTARI", "CHEVVAI_DOSHA", "NADI_JOTHIDAM",
                "PLANET_SATURN", "RASI_CANCER", "NAK_ROHINI", "HOUSE_7", "PORUTHAM_RAJJU"):
        rec = lookup(key)
        assert rec, key
        en = localize(rec, "en")
        ta = localize(rec, "ta")
        assert en["what"] and en["tells"]
        assert ta["what"] and ta["tells"]
        assert en["what"] != ta["what"] or key.startswith("RAJA")
    assert lookup("லக்னம்")
    assert lookup("ஏழரை சனி")
    assert lookup("Saturn")
    assert len(TERMS) > 120


def test_chat_prompt_contains_frozen_chart_and_rules():
    from tamil_josiyam.engine.pipeline import full_report
    from tamil_josiyam.engine.chat_prompt import build_chat_prompt
    from tamil_josiyam.engine.porutham import match_porutham
    dt = datetime(1990, 5, 15, 9, 30)
    rep = full_report("Example", dt, "Asia/Kolkata", 13.08, 80.27, place_name="Chennai")
    pr = match_porutham("Rohini", "Pushya", "Taurus", "Cancer")
    text = build_chat_prompt(rep, "en", extra={"porutham": pr})
    assert "Do not invent" in text
    assert "Never generate" in text or "Never generate, simulate" in text
    assert "Gemini" in text or "மிதுனம்" in text or "lagna" in text.lower()
    assert "RAJA_YOGA_001" in text or "GAJA_KESARI_001" in text
    assert "rule_id" in text.lower() or "Conditions:" in text
    assert "Rohini" in text and "Pushya" in text
    assert "EASY-ENGLISH PORTRAIT" in text
    assert "FULL glossary" not in text
    assert "Olai" in text or "Nadi" in text
    assert text.count("What it is:") < 20
    assert len(text) > 8000
    assert "Personality" in text or "personality" in text.lower()


def test_portrait_covers_person_in_plain_words():
    from tamil_josiyam.engine.pipeline import full_report
    from tamil_josiyam.engine.portrait import build_portrait
    dt = datetime(1990, 5, 15, 9, 30)
    rep = full_report("Example", dt, "Asia/Kolkata", 13.08, 80.27, place_name="Chennai")
    port = build_portrait(rep, "en")
    blob = port["plain_text"]
    ids = {s["id"] for s in port["sections"]}
    assert {"who", "personality", "life", "likes", "now"} <= ids
    assert "Example" in blob
    assert "Lagna" in blob or "rising" in blob.lower()
    assert "mahadasha" in blob.lower() or "chapter" in blob.lower()
    assert "not a medical" in blob.lower() or "traditional" in blob.lower()
    ta = build_portrait(rep, "ta")
    assert ta["plain_text"]
    assert ta["plain_text"] != blob


