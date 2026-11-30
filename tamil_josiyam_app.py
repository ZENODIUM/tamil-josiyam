"""Tamil Josiyam Engine — Streamlit UI. All numbers come from the calculation engine."""

from __future__ import annotations  # language-aware glossary + AI prompt export


from datetime import datetime, date, time
from pathlib import Path

import streamlit as st

from tamil_josiyam.data.cities import CITIES
from tamil_josiyam.data.nakshatras import NAKSHATRAS
from tamil_josiyam.data.rules_catalog import RULES
from tamil_josiyam.data.glossary import TERMS, categories
from tamil_josiyam.engine.pipeline import full_report
from tamil_josiyam.engine.porutham import match_porutham
from tamil_josiyam.engine.muhurtham import search_muhurtham
from tamil_josiyam.engine.kp import prashna_kp
from tamil_josiyam.engine.intent import route
from tamil_josiyam.engine.explainer import DISCLAIMER_EN, DISCLAIMER_TA
from tamil_josiyam.engine.characteristics import (
    dignity_rows, house_lord_says, lagna_says, nakshatra_says, yoga_paragraphs,
)
from tamil_josiyam.engine.chat_prompt import build_chat_prompt
from tamil_josiyam.engine.portrait import build_portrait
from tamil_josiyam.related import name_number, birth_number, vastu_guidance, NADI_EDUCATION
from tamil_josiyam.ui.i18n import (
    GENDERS, TIME_CONF, current_lang, event_options, nak_en, nak_label, nak_options,
    planet_label, profile_options, rasi_en, rasi_label, rasi_options, t,
)
from tamil_josiyam.ui.theme import CSS, brand_header_html
from tamil_josiyam.ui.icons import empty_block, icon, icon_rail, section_head
from tamil_josiyam.ui.explain import render_term_list, term_dropdown
from tamil_josiyam.viz.charts import (
    south_indian_svg, north_indian_svg, dasa_gantt_svg, nakshatra_wheel_svg, grah_maitri_svg,
    ashtakavarga_bar_svg, shadbala_bar_svg, dasa_years_svg, porutham_strip_svg,
    muhurtham_score_svg, day_windows_svg, gochara_bars_svg, panchapakshi_slots_svg,
)

ASSETS = Path(__file__).resolve().parent / "tamil_josiyam" / "ui" / "assets"
_PAGE_ICON = ASSETS / "app-mark.png"

st.set_page_config(
    page_title="Tamil Josiyam | தமிழ் ஜோசியம்",
    page_icon=str(_PAGE_ICON) if _PAGE_ICON.exists() else None,
    layout="wide",
    initial_sidebar_state="collapsed",
)

qp = str(st.query_params.get("lang", ""))
if qp in ("ta", "en"):
    if st.session_state.get("ui_lang") != qp:
        st.session_state.ui_lang = qp
elif "ui_lang" not in st.session_state:
    st.session_state.ui_lang = "ta"

st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)


def _on_lang_change() -> None:
    st.query_params["lang"] = st.session_state.ui_lang


def _svg(markup: str) -> None:
    st.markdown(f'<div class="chart-frame">{markup}</div>', unsafe_allow_html=True)


def _heading(icon_name: str, title: str, term: str | None = None) -> None:
    st.markdown(section_head(icon_name, title), unsafe_allow_html=True)
    if term:
        term_dropdown(term, current_lang())


def _empty(msg: str | None = None) -> None:
    art = ASSETS / "empty-kolam.png"
    if art.exists():
        left, mid, right = st.columns([2, 1, 2])
        with mid:
            st.image(str(art), width=132)
    st.markdown(empty_block(msg or t("empty_hint")), unsafe_allow_html=True)


def _esc_html(s) -> str:
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _kv(rows: list[tuple[str, str]]) -> None:
    inner = "".join(
        f"<div><strong>{_esc_html(k)}</strong> — {_esc_html(v)}</div>"
        for k, v in rows if v not in (None, "")
    )
    if inner:
        st.markdown(f'<div class="kv">{inner}</div>', unsafe_allow_html=True)


def _snap_cards(items: list[tuple[str, str, str]]) -> None:
    cards = []
    for label, value, sub in items:
        sub_html = f'<div class="snap-sub">{_esc_html(sub)}</div>' if sub else ""
        cards.append(
            f'<div class="snap-card"><div class="snap-label">{_esc_html(label)}</div>'
            f'<div class="snap-value">{_esc_html(value)}</div>{sub_html}</div>'
        )
    st.markdown(f'<div class="snap-grid">{"".join(cards)}</div>', unsafe_allow_html=True)


def _render_portrait(report: dict, ui_lang: str) -> None:
    port = build_portrait(report, ui_lang)
    chunks = []
    for sec in port["sections"]:
        paras = "".join(f"<p>{_esc_html(p)}</p>" for p in sec["paragraphs"])
        chunks.append(
            f'<div class="portrait-block"><h4>{_esc_html(sec["title"])}</h4>{paras}</div>'
        )
    chunks.append(f'<p class="portrait-foot">{_esc_html(port["footer"])}</p>')
    st.markdown("".join(chunks), unsafe_allow_html=True)


# JPL DE421 kernel span (NAIF de421.bsp): 1899-07-29 to 2053-10-09.
DE421_MIN_DATE = date(1900, 1, 1)
DE421_MAX_DATE = date(2053, 10, 9)


def _date_input(label: str, value: date, key: str):
    return st.date_input(
        label, value=value, min_value=DE421_MIN_DATE, max_value=DE421_MAX_DATE, key=key,
    )


st.radio(
    t("language"),
    options=["ta", "en"],
    format_func=lambda x: "தமிழ்" if x == "ta" else "English",
    key="ui_lang",
    on_change=_on_lang_change,
    horizontal=True,
)

st.markdown(
    brand_header_html(t("app_title"), t("app_caption"), t("brand_kicker")),
    unsafe_allow_html=True,
)

lang = current_lang()
st.query_params["lang"] = lang
st.markdown(
    icon_rail([
        ("si-chart", t("tab_jathagam")),
        ("users", t("tab_portrait")),
        ("hourglass", t("tab_dasa")),
        ("star", t("tab_yoga")),
        ("heart", t("tab_porutham")),
        ("calendar", t("tab_panchangam")),
        ("clock", t("tab_muhurtham")),
        ("wheel", t("tab_gochara")),
        ("bird", t("tab_panchapakshi")),
        ("compass", t("tab_kp")),
        ("type", t("tab_namakaranam")),
        ("landmark", t("tab_pariharam")),
        ("kolam", t("tab_nadi")),
        ("hash", t("tab_related")),
        ("scale", t("tab_rules")),
        ("book", t("tab_glossary")),
        ("link", t("tab_share")),
        ("message", t("tab_intent")),
    ]),
    unsafe_allow_html=True,
)
st.markdown(
    f'<p class="icon-credit">{icon("globe", 14)} {t("icon_credit")}</p>',
    unsafe_allow_html=True,
)
st.markdown(
    f'<div class="disclaimer">{icon("info", 16)} '
    f'{DISCLAIMER_TA if lang == "ta" else DISCLAIMER_EN}</div>',
    unsafe_allow_html=True,
)


def _person_form(prefix: str):
    c1, c2, c3 = st.columns(3)
    gender_labels = {g: t(f"gender_{g}") for g in GENDERS}
    conf_labels = {
        "exact": t("conf_exact"),
        "approximate": t("conf_approx"),
        "unknown": t("conf_unknown"),
    }
    with c1:
        name = st.text_input(t("name"), "Example", key=f"{prefix}_name")
        gender = st.selectbox(
            t("gender"), GENDERS, format_func=lambda g: gender_labels[g], key=f"{prefix}_g",
        )
    with c2:
        d = _date_input(t("date"), date(1990, 5, 15), key=f"{prefix}_d")
        st.caption(t("date_range_note"))
        tm = st.time_input(t("time"), time(9, 30), key=f"{prefix}_t")
        conf = st.selectbox(
            t("time_confidence"), TIME_CONF, format_func=lambda c: conf_labels[c], key=f"{prefix}_c",
        )
    with c3:
        city = st.selectbox(t("place"), list(CITIES), key=f"{prefix}_city")
        ayan = st.selectbox(t("ayanamsa"), ["lahiri", "lahiri_crc1956", "kp", "raman"], key=f"{prefix}_ay")
        node = st.selectbox(t("nodes"), ["mean", "true"], key=f"{prefix}_node")
    place = CITIES[city]
    dt = datetime.combine(d, tm)
    return dict(
        name=name, dt_local=dt, tz_name=place["tz"], lat=place["lat"], lon=place["lon"],
        gender=gender, time_confidence=conf, ayanamsa_mode=ayan, node_type=node, place_name=city,
        lang=lang,
    )


tabs = st.tabs([
    t("tab_jathagam"), t("tab_portrait"), t("tab_dasa"), t("tab_yoga"), t("tab_porutham"),
    t("tab_panchangam"), t("tab_muhurtham"), t("tab_gochara"), t("tab_panchapakshi"),
    t("tab_kp"), t("tab_namakaranam"), t("tab_pariharam"), t("tab_nadi"), t("tab_related"),
    t("tab_rules"), t("tab_glossary"), t("tab_share"), t("tab_intent"),
])
(
    tab_chart, tab_you, tab_dasa, tab_yoga, tab_match, tab_panch, tab_muhur,
    tab_gochara, tab_pakshi, tab_kp, tab_name, tab_remedy, tab_nadi,
    tab_related, tab_rules, tab_terms, tab_share, tab_ask,
) = tabs

with tab_chart:
    _heading("si-chart", t("tab_jathagam"), "CHART_BIRTH")
    inp = _person_form("j")
    if st.button(t("compute"), key="go_chart"):
        with st.spinner(t("computing")):
            st.session_state["report"] = full_report(**inp)
    rep = st.session_state.get("report")
    if not rep:
        _empty()
    else:
        ch = rep["chart"]
        st.markdown(icon_rail([
            ("sun", t("lagna")),
            ("moon", t("moon")),
            ("star", t("nakshatra")),
            ("compass", t("ayanamsa")),
        ]), unsafe_allow_html=True)
        _snap_cards([
            (t("lagna"), rasi_label(ch["lagna"]["rasi"]), ch["lagna"]["dms"]),
            (t("moon"), rasi_label(ch["moon_rasi"]), ""),
            (t("nakshatra"), nak_label(ch["moon_nakshatra"]), f"{t('pada')} {ch['moon_pada']}"),
            (t("ayanamsa"), ch["settings"]["ayanamsa_mode"], f"{ch['settings']['ayanamsa_deg']:.4f}°"),
        ])
        st.caption(f"{t('place')}: {inp.get('place_name', '')} · {ch['settings']['backend']}")
        term_dropdown("LAGNA", lang, lagna_says(ch["lagna"]["rasi"], ch["lagna"]["dms"], lang))
        term_dropdown("RASI", lang, f"{rasi_label(ch['moon_rasi'])}")
        term_dropdown("NAKSHATRA", lang, nakshatra_says(ch["moon_nakshatra"], ch["moon_pada"], lang))
        term_dropdown("LAHIRI", lang, f"{ch['settings']['ayanamsa_mode']} = {ch['settings']['ayanamsa_deg']:.4f}°")
        term_dropdown("PADA", lang, f"{t('pada')} {ch['moon_pada']}")
        style = st.radio(
            t("chart_style"),
            [t("south_indian"), t("north_indian")],
            horizontal=True,
            key="chart_style",
        )
        left, right = st.columns(2)
        with left:
            svg = south_indian_svg(ch, lang=lang) if style == t("south_indian") else north_indian_svg(ch, lang=lang)
            _svg(svg)
        with right:
            _svg(nakshatra_wheel_svg(ch, lang=lang))
        st.dataframe([{
            t("graha"): planet_label(p["planet"]),
            t("rasi"): rasi_label(p["rasi"]),
            t("lon"): p["dms"],
            t("nakshatra"): nak_label(p["nakshatra"]),
            t("pada"): p["pada"],
            t("house_ws"): p["house_whole_sign"],
            t("house_pl"): p["house_placidus"],
            t("retro"): p["retrograde"],
        } for p in ch["planets"]], width="stretch", hide_index=True)
        st.write(f"**{t('char_planets')}**")
        for row in dignity_rows(ch, lang):
            pid = {
                "Sun": "PLANET_SUN", "Moon": "PLANET_MOON", "Mars": "PLANET_MARS",
                "Mercury": "PLANET_MERCURY", "Jupiter": "PLANET_JUPITER", "Venus": "PLANET_VENUS",
                "Saturn": "PLANET_SATURN", "Rahu": "PLANET_RAHU", "Ketu": "PLANET_KETU",
            }[row["planet"]]
            term_dropdown(pid, lang, row["text"])
        _heading("compare", t("grah_maitri"), "GRAH_MAITRI")
        _svg(grah_maitri_svg(rep["dignity"]["grah_maitri"], lang=lang))
        c_lords, c_d9 = st.columns(2)
        with c_lords:
            _heading("home", t("house_lords"), "BHAVA")
            st.dataframe([{
                t("house_ws"): row["house"],
                t("rasi"): rasi_label(row["rasi"]),
                t("lord"): planet_label(row["lord"]),
                t("lord_house"): row["lord_house"],
                t("meaning"): row["signification_ta"] if lang == "ta" else row["signification_en"],
            } for row in ch["lords"]], width="stretch", hide_index=True)
            st.write(f"**{t('char_houses')}**")
            for row in ch["lords"]:
                term_dropdown(f"HOUSE_{row['house']}", lang, house_lord_says(row, lang))
        with c_d9:
            _heading("layers", t("navamsa"), "CHART_NAVAMSA")
            d9 = rep["vargas"]["D9"]
            st.caption(f"{t('d9_lagna')}: {rasi_label(d9['lagna'])}")
            st.dataframe([{
                t("graha"): planet_label(p["planet"]),
                t("rasi"): rasi_label(p["rasi"]),
                t("house_ws"): p["house"],
                t("retro"): p["retrograde"],
            } for p in d9["planets"]], width="stretch", hide_index=True)
        _heading("bar-chart", t("shadbala"), "SHADBALA")
        st.caption(rep["shadbala"]["caveat"])
        _svg(shadbala_bar_svg(rep["shadbala"]["planets"], lang=lang))
        st.dataframe(
            [{t("graha"): planet_label(k), **v} for k, v in rep["shadbala"]["planets"].items()],
            width="stretch", hide_index=True,
        )
        _heading("bar-chart", t("ashtakavarga"), "ASHTAKAVARGA")
        _svg(ashtakavarga_bar_svg(rep["ashtakavarga"]["sarva_named"], lang=lang))
        st.caption(t("sav_total", n=rep["ashtakavarga"]["sav_total"]))
        _heading("compass", t("jaimini"), "JAIMINI")
        ck = rep["jaimini"]["karakas"]
        mapping = ck.get("karakas") or {}
        _kv([
            (
                name,
                f"{planet_label(rec['planet'])} · {rasi_label(rec['rasi'])} · {float(rec['degree_in_sign']):.2f}°",
            )
            for name, rec in mapping.items()
            if isinstance(rec, dict) and rec.get("planet")
        ])
        st.caption(f"{ck.get('scheme', '')} · {ck.get('note', '')}")
        ar = rep["jaimini"].get("arudha") or {}
        if ar.get("arudha_lagna") is not None:
            st.caption(f"AL A1={ar.get('arudha_lagna')} · UL A12={ar.get('upapada')}")
        _heading("users", t("portrait_title"))
        st.caption(t("portrait_cap"))
        _render_portrait(rep, lang)
        st.caption(t("portrait_more"))

with tab_you:
    _heading("users", t("portrait_title"))
    st.caption(t("portrait_cap"))
    rep = st.session_state.get("report")
    if not rep:
        _empty(t("portrait_need"))
    else:
        _render_portrait(rep, lang)

with tab_dasa:
    _heading("hourglass", t("dasa_title"), "VIMSHOTTARI")
    rep = st.session_state.get("report")
    if not rep:
        _empty(t("need_chart"))
    else:
        _svg(dasa_gantt_svg(rep["dasa_current"], lang=lang))
        _svg(dasa_years_svg(rep["dasa"]["periods"], lang=lang))
        st.write(f"**{t('current_chain')}**")
        st.dataframe([{
            t("level"): r["level"],
            t("lord"): planet_label(r["lord"]),
            t("start"): r["start"],
            t("end"): r["end"],
            t("years"): round(float(r["years"]), 4),
        } for r in rep["dasa_current"]], width="stretch", hide_index=True)
        bal = rep["dasa"]["balance"]
        st.write(t(
            "birth_balance",
            lord=planet_label(bal["lord"]),
            years=bal["balance_years"],
            nak=nak_label(bal["nakshatra"]),
            pada=bal["pada"],
            pct=bal["fraction_elapsed"] * 100,
        ))
        st.caption(t("md_list"))
        st.dataframe([{
            t("lord"): planet_label(p["lord"]),
            t("start"): p["start"].isoformat(sep=" "),
            t("end"): p["end"].isoformat(sep=" "),
            t("years"): round(p["years"], 4),
            t("balance"): p["is_balance"],
        } for p in rep["dasa"]["periods"][:12]], width="stretch", hide_index=True)
        term_dropdown("DASA_MAHA", lang)
        term_dropdown("DASA_ANTARA", lang)
        term_dropdown("DASA_PRATYANTARA", lang)

with tab_yoga:
    _heading("star", t("tab_yoga"))
    rep = st.session_state.get("report")
    if not rep:
        _empty(t("need_chart_short"))
    else:
        che = rep["doshas"]["chevvai"]
        kala = rep["doshas"]["kalasarpa"]
        if che.get("active"):
            che_status = t("active")
        elif che.get("cancelled"):
            che_status = t("cancelled")
        elif che.get("present_from_lagna"):
            che_status = t("present")
        else:
            che_status = t("absent")
        pit = rep["doshas"].get("pitru") or {}
        che_sub = f"{t('house_ws')} {che.get('mars_house')}"
        if che.get("cancelled") and che.get("bhangas"):
            che_sub = f"bhanga · {che_sub}"
        _snap_cards([
            (t("chevvai"), che_status, che_sub),
            (
                t("kalasarpa"),
                t("complete") if kala.get("complete") else t("incomplete"),
                kala.get("type") or "",
            ),
            (t("pitru"), t("present") if pit.get("hits") else t("absent"), ""),
        ])
        st.caption(che["disclaimer"])
        st.caption(kala["disclaimer"])
        if pit.get("disclaimer"):
            st.caption(pit["disclaimer"])
        term_dropdown("CHEVVAI_DOSHA", lang, f"{che_status}; house {che.get('mars_house')}")
        term_dropdown("KALASARPA", lang, f"{'complete' if kala.get('complete') else 'incomplete'}; type={kala.get('type')}")
        term_dropdown("PITRU_DOSHA", lang, str(pit.get("hits")))
        st.write(f"**{t('char_yogas')}**")
        for e in yoga_paragraphs(rep.get("yogas") or [], lang):
            ctx = f"{t('fired') if e['fired'] else t('quiet')}. {e['tells']}"
            if e.get("cancelled"):
                ctx = f"{t('cancelled')}. {e['tells']}"
            term_dropdown(e["rule_id"], lang, ctx)

with tab_match:
    _heading("heart", t("porutham_title"), "PORUTHAM")
    st.caption(t("porutham_cap"))
    st.caption(t("porutham_rasi_cap"))
    schema = st.selectbox(t("schema"), ["tamil_10_standard_v1", "extended_12_v1"])
    prof_opts = profile_options()
    profile = st.selectbox(t("profile"), [p[0] for p in prof_opts], format_func=lambda p: dict(prof_opts)[p])
    naks = nak_options()
    rasis = rasi_options()
    c1, c2 = st.columns(2)
    with c1:
        bn = nak_en(st.selectbox(t("bride_nak"), naks, index=3))
        br = rasi_en(st.selectbox(t("bride_rasi"), rasis, index=1))
    with c2:
        gn = nak_en(st.selectbox(t("groom_nak"), naks, index=7))
        gr = rasi_en(st.selectbox(t("groom_rasi"), rasis, index=3))
    if st.button(t("see_porutham")):
        st.session_state["porutham"] = match_porutham(bn, gn, br, gr, schema=schema, profile=profile)
    res = st.session_state.get("porutham")
    if res:
        st.metric(t("passed"), f"{res['passed']} / {res['total']}")
        factor_keys = ["dina", "gana", "mahendra", "sthree_deergha", "yoni", "rasi",
                       "rasi_adhipathi", "vasya", "rajju", "vedha"]
        if str(res.get("schema", schema)).endswith("12_v1"):
            factor_keys += ["nadi", "shashtashtama_flag"]
        _svg(porutham_strip_svg(res["factors"], factor_keys, lang=lang))
        st.write(t("gates"), res["gates"])
        st.caption(res["tier_note"])
        st.dataframe([{
            t("factor"): k,
            t("match"): v.get("match"),
            **{kk: vv for kk, vv in v.items() if kk not in {"match"}},
        } for k, v in res["factors"].items() if k in factor_keys], width="stretch", hide_index=True)
        term_dropdown("NADI_PORUTHAM", lang)
        term_dropdown("SAMASAPTAMA", lang)
        term_dropdown("SHASHTASHTAKA", lang)
        fmap = {
            "dina": "PORUTHAM_DINA", "gana": "PORUTHAM_GANA", "mahendra": "PORUTHAM_MAHENDRA",
            "sthree_deergha": "PORUTHAM_STHREE_DEERGHA", "yoni": "PORUTHAM_YONI",
            "rasi": "PORUTHAM_RASI", "rasi_adhipathi": "PORUTHAM_RASI_ADHIPATHI",
            "vasya": "PORUTHAM_VASYA", "rajju": "PORUTHAM_RAJJU", "vedha": "PORUTHAM_VEDHA",
            "nadi": "PORUTHAM_NADI_FACTOR",
        }
        for k in factor_keys:
            if k in fmap:
                fac = res["factors"].get(k) or {}
                term_dropdown(fmap[k], lang, f"{k}: match={fac.get('match')} {fac}")

with tab_panch:
    _heading("calendar", t("panchangam_title"), "PANCHANGAM")
    city = st.selectbox(t("place"), list(CITIES), key="pan_city")
    d = _date_input(t("panchang_date"), date.today(), key="pan_d")
    st.caption(t("date_range_note"))
    place = CITIES[city]
    if st.button(t("show_panchangam")):
        from tamil_josiyam.engine.panchangam import compute_panchangam
        st.session_state["panchangam"] = compute_panchangam(
            datetime.combine(d, time(12, 0)), place["tz"], place["lat"], place["lon"],
        )
    p = st.session_state.get("panchangam")
    if p:
        tithi = p["tithi"]
        n1, n2, n3, n4 = st.columns(4)
        n1.metric(t("tithi"), tithi.get("tamil") if lang == "ta" else tithi["name"], tithi["paksha"])
        n2.metric(t("nakshatra"), p["nakshatra"]["tamil"] if lang == "ta" else p["nakshatra"]["en"])
        n3.metric(t("yoga_limb"), p["yoga"]["name"])
        n4.metric(t("karana"), p["karana"]["name"])
        month = p["tamil_month"]
        year = p["tamil_year"]
        _kv([
            (t("tamil_year"), f"{year.get('ta') if lang == 'ta' else year.get('en')} ({p.get('puthandu_year')})"),
            (t("month"), month.get("ta") if lang == "ta" else month.get("en")),
            (t("sunrise"), p.get("sunrise")),
            (t("sunset"), p.get("sunset")),
            (t("rahu_kalam"), "{start} – {end}".format(**p["rahu_kalam"]) if p.get("rahu_kalam") else ""),
        ])
        _svg(day_windows_svg(p, lang=lang))
        if p.get("cultural_month_note"):
            note = p["cultural_month_note"]
            st.info(note["text_ta"] if lang == "ta" else note["text_en"])
        term_dropdown("TITHI", lang, str(tithi))
        term_dropdown("NAKSHATRA", lang, str(p.get("nakshatra")))
        term_dropdown("YOGA_PANCHANGA", lang, str(p.get("yoga")))
        term_dropdown("KARANA", lang, str(p.get("karana")))
        term_dropdown("RAHU_KALAM", lang, str(p.get("rahu_kalam")))
        term_dropdown("YAMAGANDAM", lang)
        term_dropdown("GULIKA", lang)
        term_dropdown("TAMIL_CALENDAR", lang)
        term_dropdown("PUTHANDU", lang)

with tab_muhur:
    _heading("clock", t("muhurtham_title"), "MUHURTHAM")
    naks = nak_options()
    rasis = rasi_options()
    jan_n = nak_en(st.selectbox(t("janma_nak"), naks, key="mu_n"))
    jan_r = rasi_en(st.selectbox(t("janma_rasi"), rasis, key="mu_r"))
    ev_opts = event_options()
    event = st.selectbox(t("event"), [e[0] for e in ev_opts], format_func=lambda e: dict(ev_opts)[e])
    city = st.selectbox(t("place"), list(CITIES), key="mu_city")
    start = _date_input(t("start_date"), date.today(), key="mu_s")
    st.caption(t("date_range_note"))
    days = st.slider(t("days_search"), 7, 60, 21)
    if st.button(t("search_muhurtham")):
        place = CITIES[city]
        st.session_state["muhurtham"] = search_muhurtham(
            datetime.combine(start, time(12, 0)), days, place["tz"],
            place["lat"], place["lon"], jan_n, jan_r, event,
        )
    ranked = st.session_state.get("muhurtham")
    if ranked:
        _svg(muhurtham_score_svg(ranked, lang=lang))
        st.dataframe([{
            t("date_col"): r["date"][:10],
            t("score"): r["score"],
            t("nakshatra"): nak_label(r["nakshatra"]),
            t("tithi"): r["tithi"],
            t("month"): r["tamil_month"]["ta"] if lang == "ta" else r["tamil_month"]["en"],
            t("tara"): r["tara"]["tara"],
            t("reasons"): "; ".join(r["reasons"]),
        } for r in ranked], width="stretch", hide_index=True)
        term_dropdown("TARABALAM", lang)
        term_dropdown("CHANDRABALAM", lang)
        term_dropdown("AMRITA_SIDDHI", lang)
        term_dropdown("SARVARTHA_SIDDHI", lang)

with tab_gochara:
    _heading("wheel", t("gochara_title"), "GOCHARA")
    rep = st.session_state.get("report")
    if not rep:
        _empty(t("need_chart_short"))
    else:
        g = rep["gochara"]
        sade = g["sade_sati"]
        a, b, c, d = st.columns(4)
        a.metric(t("sade_sati"), t("active") if sade.get("active") else t("inactive"), sade.get("phase"))
        b.metric(t("ashtama"), t("active") if g["ashtama_sani"].get("active") else t("inactive"))
        c.metric(t("ardha_ashtama"), t("active") if g["ardha_ashtama_sani"].get("active") else t("inactive"))
        d.metric(t("kandaka"), t("active") if g["kandaka_sani"].get("active") else t("inactive"))
        _svg(gochara_bars_svg(g["transits"], lang=lang))
        st.dataframe([{
            t("graha"): planet_label(k),
            t("rasi"): rasi_label(v["rasi"]) if v.get("rasi") else v,
            **{kk: vv for kk, vv in v.items() if kk != "rasi"},
        } for k, v in g["transits"].items()], width="stretch", hide_index=True)
        term_dropdown("SADE_SATI", lang, f"active={sade.get('active')} phase={sade.get('phase')}")
        term_dropdown("ASHTAMA_SANI", lang, f"active={g['ashtama_sani'].get('active')}")
        term_dropdown("ARDHA_ASHTAMA_SANI", lang, f"active={g['ardha_ashtama_sani'].get('active')}")

with tab_pakshi:
    _heading("bird", t("panchapakshi_title"), "PANCHAPAKSHI")
    st.caption(t("panchapakshi_cap"))
    rep = st.session_state.get("report")
    if not rep:
        _empty(t("need_chart_bird"))
    else:
        bird = rep["panchapakshi"]["bird"]
        st.metric(t("birth_bird"), bird["ta"] if lang == "ta" else bird["en"])
        st.caption(rep["panchapakshi"]["today"]["caveat"])
        _svg(panchapakshi_slots_svg(rep["panchapakshi"]["today"]["slots"], lang=lang))
        st.dataframe(rep["panchapakshi"]["today"]["slots"], width="stretch", hide_index=True)

with tab_kp:
    _heading("compass", t("kp_title"), "KP")
    term_dropdown("PRASHNA", lang)
    st.caption(t("kp_cap"))
    q = st.text_input(t("question_opt"), "Will this job come through?")
    city = st.selectbox(t("place_judgment"), list(CITIES), key="kp_city")
    if st.button(t("cast_prashna")):
        place = CITIES[city]
        st.session_state["kp"] = prashna_kp(datetime.now(), place["tz"], place["lat"], place["lon"], q)
    k = st.session_state.get("kp")
    if k:
        st.write(t("ruling_planets"), k["rp_set"])
        st.dataframe(k["cusps"], width="stretch", hide_index=True)
        st.dataframe(k["planets"], width="stretch", hide_index=True)
        for f in k["ayanamsa_flag"]:
            st.caption(f)

with tab_name:
    _heading("type", t("namakaranam_title"), "NAMAKARANAM")
    st.caption(t("namakaranam_cap"))
    naks = nak_options()
    n = nak_en(st.selectbox(t("nakshatra"), naks, key="nm_n"))
    pada = st.selectbox(t("pada"), [1, 2, 3, 4], key="nm_p")
    from tamil_josiyam.data.namakaranam import syllables_for
    idx = next(x["index"] for x in NAKSHATRAS if x["en"] == n)
    rec = syllables_for(idx, pada)
    primary = rec["tamil"] if lang == "ta" else rec["latin"]
    st.markdown(
        f'<div class="syllable-hero">{icon("type", 26)}'
        f'<div class="big">{primary}</div>'
        f'<div class="sub">{t("syllable")} · {nak_label(n)} {t("pada")} {pada}</div></div>',
        unsafe_allow_html=True,
    )
    if rec.get("variant"):
        var = rec["variant"]
        st.caption(f"{t('variant')}: {var.get('tamil') if lang == 'ta' else var.get('latin')}")

with tab_remedy:
    _heading("landmark", t("pariharam_title"), "PARIHARAM")
    rep = st.session_state.get("report")
    if not rep:
        _empty(t("need_chart_gem"))
    else:
        st.warning(t("gem_caveat"))
        st.dataframe([{
            t("graha"): planet_label(row["planet"]),
            **{k: v for k, v in row.items() if k != "planet"},
        } for row in rep["pariharam"]["gemstones"]], width="stretch", hide_index=True)
        st.write(t("temple_graph"))
        graph = rep["pariharam"]["graph"]
        st.dataframe(
            [{t("graha"): planet_label(k), **(v if isinstance(v, dict) else {"value": v})} for k, v in graph.items()],
            width="stretch", hide_index=True,
        )

with tab_nadi:
    _heading("kolam", t("nadi_title"), "NADI_JOTHIDAM")
    st.error(t("nadi_never"))
    _kv([(k, str(v)) for k, v in NADI_EDUCATION.items() if not isinstance(v, (dict, list))])
    if NADI_EDUCATION.get("caveat"):
        st.caption(NADI_EDUCATION["caveat"])

with tab_related:
    _heading("hash", t("related_title"), "NUMEROLOGY")
    name = st.text_input(t("name_numerology"), "விஷ்ணு")
    nn = name_number(name)
    n1, n2 = st.columns(2)
    n1.metric(t("latin_root"), nn["latin_root"], str(nn["latin_chaldean_sum"]))
    n2.metric(t("tamil_root"), nn["tamil_root"], str(nn["tamil_uyir_sum"]))
    st.caption(nn["caveat"])
    day = st.number_input(t("birth_day"), 1, 31, 15)
    bn = birth_number(int(day))
    st.metric(t("birth_day"), bn["root"])
    st.caption(bn["caveat"])
    vg = vastu_guidance()
    st.dataframe([{
        t("vastu_dir"): k,
        "ta": v["ta"],
        t("prefer"): v["prefer"],
        t("avoid"): v["avoid"],
    } for k, v in vg["rooms"].items()], width="stretch", hide_index=True)
    st.caption(vg["caveat"])
    term_dropdown("VASTU", lang)
    term_dropdown("NUMEROLOGY", lang)

with tab_rules:
    _heading("scale", t("rules_title"))
    rid = st.selectbox("rule_id", sorted(RULES))
    r = RULES[rid].to_dict()
    _kv([(k, str(v)[:400]) for k, v in r.items()])
    term_dropdown(rid, lang)

with tab_terms:
    _heading("book", t("glossary_title"))
    st.caption(t("glossary_cap"))
    cats = ["all"] + categories()
    pick = st.selectbox(t("glossary_cat"), cats, format_func=lambda c: c)
    qg = st.text_input(t("glossary_search"), "")
    needle = qg.strip().lower()
    keys = []
    for rec in TERMS.values():
        if pick != "all" and rec["category"] != pick:
            continue
        blob = " ".join([
            rec["id"], rec["en"], rec["ta"], rec["what_en"], rec["tells_en"],
            rec["what_ta"], rec["tells_ta"], rec["category"],
        ]).lower()
        if needle and needle not in blob:
            continue
        keys.append(rec["id"])
    st.caption(t("glossary_shown", n=len(keys)))
    render_term_list(keys, lang)

with tab_share:
    _heading("link", t("share_title"))
    st.caption(t("share_cap"))
    rep = st.session_state.get("report")
    if not rep:
        _empty(t("share_need"))
    else:
        prompt = build_chat_prompt(
            rep, lang,
            extra={
                "porutham": st.session_state.get("porutham"),
                "muhurtham": st.session_state.get("muhurtham"),
                "panchangam": st.session_state.get("panchangam"),
                "kp": st.session_state.get("kp"),
            },
        )
        st.caption(t("share_size", n=len(prompt)))
        st.caption(t("share_copy"))
        st.download_button(
            t("download_prompt"),
            data=prompt.encode("utf-8"),
            file_name="tamil-josiyam-chat-prompt.txt",
            mime="text/plain",
        )
        st.text_area("prompt", prompt, height=420, label_visibility="collapsed")

with tab_ask:
    _heading("message", t("intent_title"))
    q = st.text_area(t("question"), "எனக்கு ஏழரை சனி இருக்கா? When is my Guru thisai?")
    if st.button(t("route")):
        st.session_state["intent"] = route(q)
    routed = st.session_state.get("intent")
    if routed:
        _kv([(k, str(v)) for k, v in routed.items()])
    st.caption(t("intent_cap"))
