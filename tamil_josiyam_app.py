"""Tamil Josiyam: Streamlit UI. All numbers come from the calculation engine.

Layout: a header band, then five sections picked from a pill bar
(My horoscope, Marriage match, Today, Ask your own AI, Word list). Only the chosen section runs, which keeps reruns fast. Each result
opens with an 'In simple words' note and a picture graph; technical tables sit
in collapsed panels for people who want them.
"""

from __future__ import annotations

from datetime import date, datetime, time
from pathlib import Path
from zoneinfo import ZoneInfo

import re

import streamlit as st

from tamil_josiyam.data import places
from tamil_josiyam.data.glossary import TERMS, categories
from tamil_josiyam.data.rule_names import rule_name
from tamil_josiyam.data.tamil_calendar import KARANA_TAMIL, YOGA_TAMIL
from tamil_josiyam.data.nakshatras import NAKSHATRAS
from tamil_josiyam.data.rasis import RASIS
from tamil_josiyam.engine.characteristics import house_lord_says
from tamil_josiyam.engine.chart import build_chart
from tamil_josiyam.engine.chat_prompt import build_chat_prompt, build_match_prompt
from tamil_josiyam.engine.ephemeris import AYANAMSA_LABELS, AYANAMSA_MODES
from tamil_josiyam.engine.explainer import DISCLAIMER_EN, DISCLAIMER_TA
from tamil_josiyam.engine.panchangam import compute_panchangam
from tamil_josiyam.engine.pipeline import full_report
from tamil_josiyam.engine.portrait import build_portrait
from tamil_josiyam.engine.about_you import about_you
from tamil_josiyam.engine.life_reading import read_area, read_life
from tamil_josiyam.engine.marriage import full_match
from tamil_josiyam.engine.porutham import match_porutham
from tamil_josiyam.ui import about_view, details_view, graphs, life_view, match_view, plain, report_pdf
from tamil_josiyam.ui.highlight import hl, points
from tamil_josiyam.ui.pictures import rishi_on_paper, rishi_svg
from tamil_josiyam.ui.explain import render_term_list, words_explained
from tamil_josiyam.ui.i18n import (
    GENDERS, TIME_CONF, current_lang, nak_en, nak_label, nak_options,
    planet_label, profile_options, rasi_en, rasi_label, rasi_options, t,
)
from tamil_josiyam.ui.icons import icon
from tamil_josiyam.ui.theme import CSS, brand_header_html, section_title
from tamil_josiyam.viz.charts import grah_maitri_svg, nakshatra_wheel_svg, north_indian_svg, south_indian_svg

ASSETS = Path(__file__).resolve().parent / "tamil_josiyam" / "ui" / "assets"
_PAGE_ICON = ASSETS / "app-mark.png"

st.set_page_config(
    page_title="Tamil Josiyam · தமிழ் ஜோசியம்",
    page_icon=str(_PAGE_ICON) if _PAGE_ICON.exists() else None,
    layout="wide",
    initial_sidebar_state="collapsed",
)

SECTIONS = ["chart", "match", "panchang", "ask", "words"]
SECTION_ICONS = {
    "chart": ":material/grid_view:", "match": ":material/favorite:", "panchang": ":material/wb_sunny:",

    "ask": ":material/forum:", "words": ":material/menu_book:",
}
PLANET_ORDER = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"]
# glossary groups that belonged to tools this app no longer offers
HIDDEN_WORD_GROUPS = {"pariharam", "temple", "related", "jaimini", "kp", "strength", "panchapakshi", "nadi"}

# --- language + section come from the URL so links can be shared
qp_lang = str(st.query_params.get("lang", ""))
if qp_lang in ("ta", "en"):
    if st.session_state.get("ui_lang") != qp_lang:
        st.session_state.ui_lang = qp_lang
elif "ui_lang" not in st.session_state:
    st.session_state.ui_lang = "ta"
if "section" not in st.session_state:
    qp_s = str(st.query_params.get("s", ""))
    st.session_state.section = qp_s if qp_s in SECTIONS else "chart"

st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)
# Birth details are personal: stop the browser from remembering what was typed in any field
# (Streamlit only offers this switch on text inputs). Fixed script, no user text in it.
st.html("""<script>
(() => {
  const off = () => document.querySelectorAll("input").forEach(i => i.setAttribute("autocomplete", "off"));
  off(); new MutationObserver(off).observe(document.body, {childList: true, subtree: true});
})();
</script>""", unsafe_allow_javascript=True)

# JPL DE421 kernel span (NAIF de421.bsp): 1899-07-29 to 2053-10-09.
DE421_MIN_DATE = date(1900, 1, 1)
DE421_MAX_DATE = date(2053, 10, 9)
# what the date pickers offer: whole years 1900 to 2050, inside the kernel span
PICK_MIN_DATE, PICK_MAX_DATE = date(1900, 1, 1), date(2050, 12, 31)


# ------------------------------------------------------------------ cached engine calls
# birth details stay in server memory at most an hour (see the privacy note); never on disk
@st.cache_data(max_entries=300, ttl=3600, show_spinner=False)
def cached_report(**kw) -> dict:
    return full_report(**kw)


@st.cache_data(max_entries=300, show_spinner=False)
def cached_panchangam(d: date, tz: str, lat: float, lon: float) -> dict:
    return compute_panchangam(datetime.combine(d, time(12, 0)), tz, lat, lon)


@st.cache_data(max_entries=100, ttl=3600, show_spinner=False)
def cached_full_match(bride: tuple, groom: tuple, wedding: date) -> dict:
    """bride / groom: (datetime, tz, lat, lon, place). Returns both reports, the star match and the full match."""
    reps = []
    for who, (dt, tz, lat, lon, place) in (("bride", bride), ("groom", groom)):
        reps.append(full_report(name=who, dt_local=dt, tz_name=tz, lat=lat, lon=lon, place_name=place,
                                gender="female" if who == "bride" else "male"))
    b, g = reps
    star = match_porutham(b["chart"]["moon_nakshatra"], g["chart"]["moon_nakshatra"],
                          b["chart"]["moon_rasi"], g["chart"]["moon_rasi"])
    m = full_match(b, g, star_match=star, start=datetime.combine(wedding, time(12, 0)))
    return {"bride": b, "groom": g, "star": star, "match": m, "wedding": wedding}


@st.cache_data(max_entries=300, show_spinner=False)
def cached_porutham(bn: str, gn: str, br: str, gr: str, schema: str, profile: str) -> dict:
    return match_porutham(bn, gn, br, gr, schema=schema, profile=profile)


# ------------------------------------------------------------------ small render helpers
def html(markup: str) -> None:
    st.markdown(markup, unsafe_allow_html=True)


def svg(markup: str) -> None:
    html(f'<div class="chart-frame rise">{markup}</div>')


def _safe_file(name: str) -> str:
    """A download name from typed text: letters, digits and dashes only."""
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")[:40] or "jathagam"


def pdf_button(make, file_name: str) -> None:
    """Build the PDF only when asked; it takes about a second."""
    st.caption(t("pdf_cap"))
    st.download_button(t("pdf_download"), data=make, file_name=file_name, mime="application/pdf",
                       icon=":material/picture_as_pdf:", on_click="ignore")


def heading(title: str, sub: str | None = None) -> None:
    html(section_title(plain.esc(title), plain.esc(sub) if sub else None))


def sub_heading(text: str) -> None:
    html(f'<div class="sub-h">{plain.esc(text)}</div>')


def empty(msg: str) -> None:
    html(f'<div class="empty-state rise">{rishi_on_paper(110)}<p>{plain.esc(msg)}</p></div>')


def facts(rows: list[tuple[str, str, str, bool]]) -> None:
    """Small fact tiles: (label html, value, note, highlighted)."""
    tiles = "".join(
        f'<div class="fact rise{" on" if on else ""}" style="--i:{i}"><div class="f-k">{label}</div>'
        f'<div class="f-v">{plain.esc(value)}</div>'
        + (f'<div class="f-s">{plain.esc(note)}</div>' if note else "") + "</div>"
        for i, (label, value, note, on) in enumerate(rows)
    )
    html(f'<div class="facts">{tiles}</div>')


def date_input(label: str, value: date, key: str):
    return st.date_input(label, value=value, min_value=PICK_MIN_DATE, max_value=PICK_MAX_DATE,
                         key=key, format="DD/MM/YYYY", help=t("date_range_note"))


def time_picker(label: str, default: time, key: str) -> time:
    """Hour, minute and AM/PM typed or stepped directly, instead of a long dropdown of times."""
    st.markdown(f"<div class='tp-label'>{plain.esc(label)}</div>", unsafe_allow_html=True)
    h, m, ap = st.columns([1, 1, 1.3])
    hour = h.number_input(t("hour"), 1, 12, (default.hour % 12) or 12, key=f"{key}_h")
    minute = m.number_input(t("minute"), 0, 59, default.minute, key=f"{key}_m")
    half = ap.radio(t("am_pm"), ["AM", "PM"], index=1 if default.hour >= 12 else 0, key=f"{key}_ap",
                    horizontal=True, format_func=lambda x: t("am", lang) if x == "AM" else t("pm", lang))
    return time((int(hour) % 12) + (12 if half == "PM" else 0), int(minute))


def place_picker(label: str, key: str, default: str = "Chennai") -> dict | None:
    """Type any town or village (English or Tamil) and tap the right one; or give map coordinates."""
    q = st.text_input(label, default, key=f"{key}_q", placeholder=t("place_ph"), max_chars=80, autocomplete="off")
    found = places.search(q) if q else ()
    pick = None
    if len(found) == 1:
        pick = found[0]
    elif found:
        i = st.pills(t("place_pick"), list(range(len(found))), default=0, key=f"{key}_pick_{q}",
                     format_func=lambda i: places.label(found[i], lang), label_visibility="collapsed")
        pick = found[0 if i is None else i]
    if len(found) == 1:
        st.caption(f"📍 {places.label(pick, lang)} · {pick['tz']}")
    with st.expander(t("place_coords"), icon=":material/my_location:"):
        use = st.checkbox(t("place_use_coords"), key=f"{key}_use")
        a, b = st.columns(2)
        lat = a.number_input(t("latitude"), -90.0, 90.0, pick["lat"] if pick else 13.0827, format="%.4f", key=f"{key}_lat")
        lon = b.number_input(t("longitude"), -180.0, 180.0, pick["lon"] if pick else 80.2707, format="%.4f", key=f"{key}_lon")
    if use:
        tz = places.timezone_at(lat, lon)
        if not tz:
            st.warning(t("place_no_tz"), icon=":material/public_off:")
            return None
        pick = {"name": f"{lat:.4f}, {lon:.4f}", "ta": "", "lat": lat, "lon": lon, "tz": tz, "country": ""}
    if not pick:
        st.warning(t("place_none"), icon=":material/travel_explore:")
        return None
    if use:
        st.caption(f"📍 {pick['name']} · {pick['tz']}")
    return {"name": pick["name"], "lat": pick["lat"], "lon": pick["lon"], "tz": pick["tz"]}


# ------------------------------------------------------------------ header + nav
def _on_lang_change() -> None:
    st.query_params["lang"] = st.session_state.ui_lang


_, lang_col = st.columns([5, 2])
with lang_col:
    st.radio(
        t("language"), options=["ta", "en"],
        format_func=lambda x: "தமிழ்" if x == "ta" else "English",
        key="ui_lang", on_change=_on_lang_change, horizontal=True, label_visibility="collapsed",
    )
lang = current_lang()
st.query_params["lang"] = lang

html(brand_header_html(t("app_title"), t("app_caption"), t("brand_kicker"), mark=rishi_svg(132), note=plain.esc(t("header_note"))))

st.segmented_control(
    t("nav_label"), SECTIONS, key="section", label_visibility="collapsed",
    format_func=lambda s: f"{SECTION_ICONS[s]} {t('nav_' + s, lang)}",
)
section = st.session_state.get("section") or "chart"
st.query_params["s"] = section


# ================================================================== MY HOROSCOPE
def birth_form() -> dict | None:
    conf_labels = {"exact": t("conf_exact"), "approximate": t("conf_approx"), "unknown": t("conf_unknown")}
    with st.container():
        c1, c2 = st.columns(2)
        with c1:
            name = st.text_input(t("name"), st.session_state.get("last_name", ""), placeholder=t("name_ph"),
                                 max_chars=60, autocomplete="off")
            d = date_input(t("date"), date(1990, 5, 15), key="j_d")
            tm = time_picker(t("time"), time(9, 30), key="j_t")
        with c2:
            place = place_picker(t("place"), "j_city")
            conf = st.selectbox(t("time_confidence"), TIME_CONF, format_func=lambda c: conf_labels[c], key="j_c")
            gender = st.selectbox(t("gender"), GENDERS, format_func=lambda g: t(f"gender_{g}", lang), key="j_g")
        with st.expander(t("advanced"), icon=":material/tune:"):
            a1, a2 = st.columns(2)
            ayan = a1.selectbox(t("ayanamsa"), list(AYANAMSA_MODES), key="j_ay",
                                format_func=lambda m: AYANAMSA_LABELS.get(m, m), help=plain.easy("AYANAMSA", lang))
            node = a2.selectbox(t("nodes"), ["mean", "true"], key="j_node", help=t("nodes_help"))
        submitted = st.button(t("compute"), type="primary", icon=":material/auto_awesome:", disabled=place is None)
    if not submitted:
        return None
    st.session_state.last_name = name
    return dict(
        name=name, dt_local=datetime.combine(d, tm), tz_name=place["tz"], lat=place["lat"],
        lon=place["lon"], gender=gender, time_confidence=conf, ayanamsa_mode=ayan, node_type=node,
        place_name=place["name"], lang=lang,
    )


def render_portrait(rep: dict) -> None:
    port = build_portrait(rep, lang)
    chunks = []
    for i, sec in enumerate(port["sections"]):
        body = points([hl(p) for p in sec["paragraphs"]])
        chunks.append(f'<div class="portrait-block rise" style="--i:{i}"><h4>{plain.esc(sec["title"])}</h4>{body}</div>')
    chunks.append(f'<p class="portrait-foot">{plain.esc(port["footer"])}</p>')
    html("".join(chunks))


def _sign_index(sign: str) -> int:
    return next(r["index"] for r in RASIS if r["en"] == sign)


def section_chart() -> None:
    rep = st.session_state.get("report")
    with st.expander(t("change_details") if rep else t("enter_details"), expanded=not rep,
                     icon=":material/edit_calendar:"):
        inp = birth_form()
    if inp:
        with st.spinner(t("computing")):
            st.session_state.report = cached_report(**inp)
            st.session_state.report_input = {"name": inp["name"], "place": inp["place_name"],
                                             "dt": inp["dt_local"]}
        st.rerun()  # collapse the form now that there is a result
    if not rep:
        empty(t("empty_chart"))
        return

    ch = rep["chart"]
    meta = st.session_state.get("report_input") or {}
    who = meta.get("name")
    title = t("chart_of", name=who) if who else t("your_horoscope")
    born = meta.get("dt") or datetime.fromisoformat(ch["person"]["dt_local"])
    when = born.strftime("%d.%m.%Y, %H:%M") if lang == "ta" else born.strftime("%d %b %Y, %I:%M %p").lstrip("0")
    heading(title, f"{when} · {meta.get('place') or ch['person'].get('place', '')}")
    html(plain.simple_box(plain.chart_summary(rep, lang), lang))
    html(plain.big_three(ch, lang))
    pdf_button(lambda: report_pdf.horoscope_pdf(rep, lang, who or "", meta.get("place") or ""),
               f"horoscope-{_safe_file(who or 'jathagam')}-{lang}.pdf")
    sub_heading(t("details_title"))
    st.caption(t("details_cap"))
    html(details_view.render_details(rep, lang))
    sub_heading(t("about_title"))
    st.caption(t("about_cap"))
    html(about_view.render_about(about_you(rep), lang))
    sub_heading(t("areas_title"))
    st.caption(t("areas_cap"))
    html(life_view.render_areas(read_life(rep), lang))

    tabs = st.tabs([t("tab_overview"), t("tab_chart_pic"), t("tab_planets"), t("tab_periods"),
                    t("tab_yoga"), t("tab_transits")])

    with tabs[0]:
        st.caption(t("portrait_cap"))
        render_portrait(rep)

    with tabs[1]:
        style = st.radio(t("chart_style"), [t("south_indian"), t("north_indian")], horizontal=True, key="chart_style")
        st.caption(t("chart_pic_help"))
        left, right = st.columns(2)
        with left:
            svg(south_indian_svg(ch, lang=lang) if style == t("south_indian") else north_indian_svg(ch, lang=lang))
        with right:
            svg(nakshatra_wheel_svg(ch, lang=lang))
        with st.expander(t("navamsa"), icon=":material/layers:"):
            st.caption(plain.easy("CHART_NAVAMSA", lang))
            d9 = rep["vargas"]["D9"]
            st.caption(f"{t('d9_lagna')}: {rasi_label(d9['lagna'])}")
            st.dataframe([{
                t("graha"): planet_label(p["planet"]), t("rasi"): rasi_label(p["rasi"]),
                t("house_ws"): p["house"], t("retro"): p["retrograde"],
            } for p in d9["planets"]], width="stretch", hide_index=True)
        with st.expander(t("tech_table"), icon=":material/table_view:"):
            st.dataframe([{
                t("graha"): planet_label(p["planet"]), t("rasi"): rasi_label(p["rasi"]), t("lon"): p["dms"],
                t("nakshatra"): nak_label(p["nakshatra"]), t("pada"): p["pada"],
                t("house_ws"): p["house_whole_sign"], t("house_pl"): p["house_placidus"], t("retro"): p["retrograde"],
            } for p in ch["planets"]], width="stretch", hide_index=True)
            st.caption(f"{t('ayanamsa')}: {AYANAMSA_LABELS.get(ch['settings']['ayanamsa_mode'], '')} = "
                       f"{ch['settings']['ayanamsa_deg']:.4f}° · {ch['settings']['backend']}")
        words_explained(["CHART_BIRTH", "SOUTH_INDIAN_CHART", "LAGNA", "RASI", "NAKSHATRA", "PADA",
                         "CHART_NAVAMSA", "RETROGRADE", "AYANAMSA"], lang)

    with tabs[2]:
        sub_heading(t("sky_title"))
        natal = [{"planet": p["planet"], "lon": p["sidereal_lon"], "retro": p["retrograde"]} for p in ch["planets"]]
        svg(graphs.sky_wheel(natal, lang, lagna_lon=ch["lagna"]["lon"]))
        html(graphs.planet_key(PLANET_ORDER, lang))
        st.caption(t("sky_cap"))
        sub_heading(t("tab_planets"))
        st.caption(t("planets_help"))
        digs = {d["planet"]: d["dignity"] for d in rep["dignity"]["dignities"]}
        html(plain.planet_cards(ch, digs, lang))
        with st.expander(t("house_lords"), icon=":material/home:"):
            for row in ch["lords"]:
                st.markdown(f"**{row['house']}.** {house_lord_says(row, lang)}")
        with st.expander(t("grah_maitri"), icon=":material/diversity_3:"):
            st.caption(plain.easy("GRAH_MAITRI", lang))
            svg(grah_maitri_svg(rep["dignity"]["grah_maitri"], lang=lang))
        words_explained(["NAVAGRAHA", "BHAVA", "DIGNITY_EXALTED", "DIGNITY_OWN", "DIGNITY_MOOLATRIKONA",
                         "DIGNITY_DEBILITATED", "COMBUST", "RETROGRADE"], lang)

    with tabs[3]:
        html(plain.simple_box(plain.dasa_summary(rep, lang), lang))
        sub_heading(t("chapters_now"))
        html(graphs.chapter_steps(rep["dasa_current"], lang))
        sub_heading(t("timeline_title"))
        birth = datetime.fromisoformat(str(ch["person"]["dt_local"]))
        svg(graphs.life_timeline(rep["dasa"]["periods"], birth, datetime.now(), lang))
        st.caption(t("timeline_cap"))
        bal = rep["dasa"]["balance"]
        st.caption(t("birth_balance", lord=planet_label(bal["lord"]), years=bal["balance_years"],
                     nak=nak_label(bal["nakshatra"]), pada=bal["pada"], pct=bal["fraction_elapsed"] * 100))
        with st.expander(t("md_list"), icon=":material/table_view:"):
            st.dataframe([{
                t("lord"): planet_label(p["lord"]), t("start"): p["start"].strftime("%d.%m.%Y"),
                t("end"): p["end"].strftime("%d.%m.%Y"), t("years"): round(p["years"], 2),
            } for p in rep["dasa"]["periods"][:12]], width="stretch", hide_index=True)
            st.dataframe([{
                t("level"): r["level"], t("lord"): planet_label(r["lord"]), t("start"): r["start"][:16],
                t("end"): r["end"][:16], t("years"): round(float(r["years"]), 3),
            } for r in rep["dasa_current"]], width="stretch", hide_index=True)
        words_explained(["VIMSHOTTARI", "DASA_MAHA", "DASA_ANTARA", "DASA_PRATYANTARA"], lang)

    with tabs[4]:
        html(plain.simple_box(plain.dosha_summary(rep, lang), lang))
        che, kala = rep["doshas"]["chevvai"], rep["doshas"]["kalasarpa"]
        for cap in (che.get("disclaimer"), kala.get("disclaimer"), (rep["doshas"].get("pitru") or {}).get("disclaimer")):
            if cap:
                st.caption(cap)
        yogas = rep.get("yogas") or []
        fired = [y["rule_id"] for y in yogas if y.get("fired")]
        quiet = [y["rule_id"] for y in yogas if not y.get("fired")]
        if fired:
            sub_heading(t("yogas_found"))
            render_term_list(fired, lang)
        with st.expander(t("yogas_not_found", n=len(quiet)), icon=":material/visibility_off:"):
            render_term_list(quiet, lang)
        words_explained(["CHEVVAI_DOSHA", "KALASARPA", "PITRU_DOSHA"], lang)

    with tabs[5]:
        html(plain.simple_box(plain.gochara_summary(rep, lang), lang))
        g = rep["gochara"]
        state = {k: bool(g[k].get("active")) for k in ("sade_sati", "ashtama_sani", "ardha_ashtama_sani", "kandaka_sani")}
        facts([
            (plain.tip(t("sade_sati"), "SADE_SATI", lang), t("active") if state["sade_sati"] else t("inactive"), "",
             state["sade_sati"]),
            (plain.tip(t("ashtama"), "ASHTAMA_SANI", lang), t("active") if state["ashtama_sani"] else t("inactive"), "",
             state["ashtama_sani"]),
            (plain.tip(t("ardha_ashtama"), "ARDHA_ASHTAMA_SANI", lang),
             t("active") if state["ardha_ashtama_sani"] else t("inactive"), "", state["ardha_ashtama_sani"]),
            (plain.esc(t("kandaka")), t("active") if state["kandaka_sani"] else t("inactive"), "",
             state["kandaka_sani"]),
        ])
        sub_heading(t("now_title"))
        moon_sign = ch["moon_rasi"]
        mi = _sign_index(moon_sign)
        zone = {RASIS[(mi + k) % 12]["en"] for k in (-1, 0, 1)}
        now_planets = [{"planet": k, "lon": v["lon"], "retro": v.get("retrograde")}
                       for k, v in g["transits"].items() if isinstance(v, dict) and v.get("lon") is not None]
        svg(graphs.sky_wheel(now_planets, lang, highlight=zone, mark_sign=moon_sign, mark_text=t("your_moon")))
        html(graphs.planet_key(PLANET_ORDER, lang))
        st.caption(t("now_cap"))
        with st.expander(t("tech_table"), icon=":material/table_view:"):
            st.dataframe([{
                t("graha"): planet_label(k), t("rasi"): rasi_label(v["rasi"]),
                t("from_moon"): v.get("house_from_moon"), t("from_lagna"): v.get("house_from_lagna"),
                t("retro"): v.get("retrograde"),
            } for k, v in g["transits"].items() if isinstance(v, dict) and v.get("rasi")],
                width="stretch", hide_index=True)
        words_explained(["GOCHARA", "SADE_SATI", "ASHTAMA_SANI", "ARDHA_ASHTAMA_SANI"], lang)


# ================================================================== MARRIAGE MATCH
def _star_inputs(who: str, default_nak: int, default_rasi: int) -> tuple[str, str]:
    nak = nak_en(st.selectbox(t("nakshatra"), nak_options(), index=default_nak, key=f"{who}_nak",
                              help=plain.easy("NAKSHATRA", lang)))
    rasi = rasi_en(st.selectbox(t("rasi"), rasi_options(), index=default_rasi, key=f"{who}_rasi",
                                help=plain.easy("RASI", lang)))
    return nak, rasi


def _birth_inputs(who: str, default: date, default_time: time) -> tuple:
    d = date_input(t("date"), default, key=f"{who}_d")
    tm = time_picker(t("time"), default_time, key=f"{who}_t")
    place = place_picker(t("place"), f"{who}_city")
    if not place:
        return None
    return datetime.combine(d, tm), place["tz"], place["lat"], place["lon"], place["name"]


def _star_detail(res: dict) -> None:
    keys = ["dina", "gana", "mahendra", "sthree_deergha", "yoni", "rasi", "rasi_adhipathi", "vasya", "rajju", "vedha"]
    if str(res.get("schema", "")).endswith("12_v1"):
        keys += ["nadi"]
    html(plain.porutham_checks(res, keys, lang))
    with st.expander(t("tech_table"), icon=":material/table_view:"):
        st.dataframe([{t("factor"): rule_name(v.get("rule_id", k), lang), t("match"): v.get("match"),
                       **{kk: str(vv) for kk, vv in v.items() if kk not in ("match", "rule_id")}}
                      for k, v in res["factors"].items() if k in keys], width="stretch", hide_index=True)
        st.caption(res["tier_note"])
        st.caption(t("porutham_rasi_cap"))


def _side_by_side(bundle: dict) -> None:
    """Both people's details and charts in two columns, so they are easy to compare."""
    b, g = bundle["bride"], bundle["groom"]
    names = (t("bride"), t("groom"))
    sub_heading(t("side_title"))
    st.caption(t("side_cap"))
    html(details_view.render_compare(b, g, lang, names))
    sub_heading(t("side_charts"))
    for label, pick in ((t("rasi_chart"), lambda r: r["chart"]),
                        (t("navamsa"), lambda r: {"lagna": {"rasi": r["vargas"]["D9"]["lagna"]},
                                                  "planets": r["vargas"]["D9"]["planets"]})):
        st.markdown(f"**{label}**")
        left, right = st.columns(2)
        for col, rep_, nm in ((left, b, names[0]), (right, g, names[1])):
            with col:
                st.caption(nm)
                svg(south_indian_svg(pick(rep_), lang=lang, title=label))


def section_match() -> None:
    heading(t("porutham_title"), t("match_sub"))
    mode = st.radio(t("match_mode"), ["full", "stars"], horizontal=True, key="match_mode",
                    format_func=lambda m: t("match_mode_full", lang) if m == "full" else t("match_mode_stars", lang))
    c1, c2 = st.columns(2)
    if mode == "full":
        with c1:
            sub_heading(t("bride"))
            bride = _birth_inputs("bride", date(1996, 3, 2), time(6, 15))
        with c2:
            sub_heading(t("groom"))
            groom = _birth_inputs("groom", date(1992, 11, 20), time(22, 40))
        wedding = (date_input(t("wedding_around"), date.today(), key="wed_d")
                   if st.toggle(t("wedding_known"), key="wed_on") else date.today())
        if st.button(t("see_porutham"), type="primary", icon=":material/favorite:", disabled=not (bride and groom)):
            with st.spinner(t("computing_match")):
                st.session_state.full_match = cached_full_match(bride, groom, wedding)
                st.session_state.porutham = st.session_state.full_match["star"]
        bundle = st.session_state.get("full_match")
        if not bundle:
            empty(t("empty_match"))
            return
        res, m = bundle["star"], bundle["match"]
        html(graphs.score_ring(res["passed"], res["total"], lang, (res.get("gates") or {}).get("rajju_ok", True)))
        html(plain.simple_box(match_view.summary_lines(m, res, lang), lang))
        blocks = match_view.render_full(m, bundle["bride"], bundle["groom"], lang)
        _side_by_side(bundle)
        sub_heading(t("full_checks"))
        st.caption(t("full_checks_sub"))
        html(blocks["tiles"])
        html(blocks["cards"])
        html(blocks["facts"])
        sub_heading(t("marriage_each"))
        st.caption(t("marriage_each_cap"))
        start = datetime.combine(bundle.get("wedding") or date.today(), time(12, 0))
        mb, mg = read_area("marriage", bundle["bride"], start), read_area("marriage", bundle["groom"], start)
        html('<div class="areas">'
             + life_view.card(mb, lang, title_suffix=f" · {t('bride')}")
             + life_view.card(mg, lang, title_suffix=f" · {t('groom')}") + "</div>")
        sub_heading(t("together_years"))
        st.caption(t("together_cap"))
        html(life_view.overlap_points(life_view.overlap(mb, mg), lang))
        pdf_button(lambda: report_pdf.match_pdf(bundle, lang, (t("bride"), t("groom"))), f"porutham-{lang}.pdf")
        sub_heading(t("star_checks"))
        _star_detail(res)
        words_explained(["PORUTHAM", "PORUTHAM_RAJJU", "CHEVVAI_DOSHA", "MATCH_PAPA_SAMYAM_001",
                         "MATCH_DASA_SANDHI_001", "NAVAMSA", "SHASHTASHTAKA"], lang)
        return

    with c1:
        sub_heading(t("bride"))
        bn, br = _star_inputs("bride", 3, 1)
    with c2:
        sub_heading(t("groom"))
        gn, gr = _star_inputs("groom", 12, 5)
    with st.expander(t("advanced"), icon=":material/tune:"):
        schema = st.selectbox(t("schema"), ["tamil_10_standard_v1", "extended_12_v1"],
                              format_func=lambda s: t("schema_10", lang) if s.startswith("tamil_10") else t("schema_12", lang))
        prof_opts = profile_options()
        profile = st.selectbox(t("profile"), [p[0] for p in prof_opts], format_func=lambda p: dict(prof_opts)[p])
    if st.button(t("see_porutham"), type="primary", icon=":material/favorite:"):
        st.session_state.porutham = cached_porutham(bn, gn, br, gr, schema, profile)
        st.session_state.full_match = None
    res = st.session_state.get("porutham")
    if not res:
        empty(t("empty_match"))
        return
    html(graphs.score_ring(res["passed"], res["total"], lang, (res.get("gates") or {}).get("rajju_ok", True)))
    html(plain.simple_box(plain.porutham_summary(res, lang), lang))
    st.info(t("match_full_hint"), icon=":material/manage_search:")
    _star_detail(res)
    words_explained(["PORUTHAM", "PORUTHAM_RAJJU", "SAMASAPTAMA", "SHASHTASHTAKA", "NADI_PORUTHAM"], lang)


# ================================================================== TODAY
def section_panchang() -> None:
    heading(t("panchangam_title"), t("panchang_sub"))
    c1, c2 = st.columns(2)
    with c1:
        place = place_picker(t("place"), "pan_city")
    with c2:
        d = date_input(t("panchang_date"), date.today(), key="pan_d")
    if not place:
        return
    p = cached_panchangam(d, place["tz"], place["lat"], place["lon"])
    st.session_state.panchangam = p
    html(plain.simple_box(plain.panchang_summary(p, lang), lang))
    tithi, month, year = p["tithi"], p["tamil_month"], p["tamil_year"]
    ta = lang == "ta"
    facts([
        (plain.tip("தமிழ் தேதி" if ta else "Tamil date", "TAMIL_CALENDAR", lang),
         f"{month.get('ta') if ta else month.get('en')} {p.get('tamil_day', '')}",
         f"{year.get('tamil') if ta else year.get('en')} {'ஆண்டு' if ta else 'year'}", False),
        (plain.tip(t("tithi"), "TITHI", lang), tithi.get("tamil") if ta else tithi["name"],
         t("waxing") if tithi["paksha"] == "shukla" else t("waning"), False),
        (plain.tip(t("nakshatra"), "NAKSHATRA", lang), p["nakshatra"]["tamil"] if ta else p["nakshatra"]["en"], "", False),
        (plain.tip(t("yoga_limb"), "YOGA_PANCHANGA", lang), YOGA_TAMIL.get(p["yoga"]["name"], p["yoga"]["name"]) if ta else p["yoga"]["name"], "", False),
        (plain.tip(t("karana"), "KARANA", lang), KARANA_TAMIL.get(p["karana"]["name"], p["karana"]["name"]) if ta else p["karana"]["name"], "", False),
    ])
    sub_heading(t("day_title"))
    now = datetime.now(ZoneInfo(place["tz"])) if d == date.today() else None
    svg(graphs.day_arc(p, lang, now))
    st.caption(t("day_cap"))
    if p.get("cultural_month_note"):
        note = p["cultural_month_note"]
        st.info(note["text_ta"] if ta else note["text_en"], icon=":material/celebration:")
    words_explained(["PANCHANGAM", "TITHI", "NAKSHATRA", "YOGA_PANCHANGA", "KARANA", "RAHU_KALAM",
                     "YAMAGANDAM", "GULIKA", "TAMIL_CALENDAR"], lang)


# ================================================================== ASK YOUR OWN AI
def section_ask() -> None:
    """The whole chart as text, ready to paste into any AI chat app. No AI runs on this site."""
    heading(t("ask_title"), t("ask_sub"))
    rep = st.session_state.get("report")
    bundle = st.session_state.get("full_match")
    extra = {"porutham": st.session_state.get("porutham"), 
             "panchangam": st.session_state.get("panchangam")}
    if bundle:
        extra["full_match"] = bundle
    if rep:
        prompt = build_chat_prompt(rep, lang, extra=extra)
    elif bundle:
        prompt = build_match_prompt(bundle, lang)
    else:
        empty(t("share_need"))
        return
    steps = "".join(f'<div class="step rise" style="--i:{i}"><span class="n">{i + 1}</span><p>{plain.esc(x)}</p></div>'
                    for i, x in enumerate(t("ask_steps").split("|")))
    html(f'<div class="ask-steps">{steps}</div>')
    if bundle:
        st.caption(t("share_has_match"))
    st.download_button(t("download_prompt"), data=prompt.encode("utf-8"),
                       file_name="tamil-josiyam-for-ai.txt", mime="text/plain", icon=":material/download:")
    st.code(prompt, language=None, wrap_lines=True, height=380)
    sub_heading(t("ask_try"))
    html(points([plain.esc(q) for q in t("ask_examples").split("|")]))


# ================================================================== WORD LIST
def section_words() -> None:
    heading(t("words_title"), t("words_sub"))
    c1, c2 = st.columns([1, 2])
    cats = ["all"] + [c for c in categories() if c not in HIDDEN_WORD_GROUPS]
    pick = c1.selectbox(t("glossary_cat"), cats, format_func=lambda c: t("all", lang) if c == "all" else c)
    qg = c2.text_input(t("glossary_search"), "", placeholder=t("glossary_ph"), max_chars=60, autocomplete="off")
    needle = qg.strip().lower()
    keys = []
    for rec in TERMS.values():
        if rec["category"] in HIDDEN_WORD_GROUPS or (pick != "all" and rec["category"] != pick):
            continue
        blob = " ".join([rec["id"], rec["en"], rec["ta"], rec["what_en"], rec["tells_en"],
                         rec["what_ta"], rec["tells_ta"], rec["category"]]).lower()
        if needle and needle not in blob:
            continue
        keys.append(rec["id"])
    st.caption(t("glossary_shown", n=len(keys)))
    if keys:
        render_term_list(keys, lang)
    else:
        st.caption(t("no_terms"))


{
    "chart": section_chart, "match": section_match, "panchang": section_panchang,
    "ask": section_ask, "words": section_words,
}[section]()

html(f'<div class="foot">{icon("info", 14, "currentColor")} '
     f'{plain.esc(DISCLAIMER_TA if lang == "ta" else DISCLAIMER_EN)}</div>')
with st.expander(t("privacy_title"), icon=":material/shield:"):
    html(points([plain.esc(x) for x in t("privacy_points").split("|")]))
