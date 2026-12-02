"""Plain language layer: turns engine output into short HTML in everyday words.

Nothing here computes astrology. Every sentence is a template filled with
numbers the engine already produced, so these summaries can never disagree
with the tables shown underneath them. Astrology words are wrapped in a
hover or tap tooltip (`tip`) that gives the everyday meaning from the glossary.
"""

from __future__ import annotations

from datetime import date, datetime

from tamil_josiyam.data.glossary import EASY, lookup
from tamil_josiyam.data.planets import HOUSE_SIGNIFICATIONS
from tamil_josiyam.ui.art import planet_badge
from tamil_josiyam.ui.pictures import sign_glyph
from tamil_josiyam.ui.i18n import nak_label, planet_label, rasi_label
from tamil_josiyam.ui.theme import GOLD, MAROON, PEACOCK

_PLANET_IDS = {
    "Sun": "PLANET_SUN", "Moon": "PLANET_MOON", "Mars": "PLANET_MARS", "Mercury": "PLANET_MERCURY",
    "Jupiter": "PLANET_JUPITER", "Venus": "PLANET_VENUS", "Saturn": "PLANET_SATURN",
    "Rahu": "PLANET_RAHU", "Ketu": "PLANET_KETU",
}


def esc(s) -> str:
    return (
        str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")
    )


def easy(term_id: str, lang: str) -> str:
    rec = lookup(term_id)
    pair = EASY.get(rec["id"]) if rec else None
    if not pair:
        return ""
    return pair[1] if lang == "ta" else pair[0]


def tip(label: str, term_id: str, lang: str) -> str:
    """Word with a dotted underline; hover or tap shows its everyday meaning."""
    body = easy(term_id, lang)
    if not body:
        return esc(label)
    return f'<span class="tip" tabindex="0">{esc(label)}<span class="tip-body">{esc(body)}</span></span>'


_LEAF = (
    f'<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><g fill="none" stroke="{MAROON}" '
    'stroke-width="1.8" stroke-linecap="round"><path d="M12 3c5 4 5 10 0 18-5-8-5-14 0-18Z"/>'
    '<path d="M12 8v9"/></g></svg>'
)


def simple_box(paragraphs: list[str], lang: str) -> str:
    """'In simple words' note. Paragraphs may contain tip() HTML, so they are not escaped."""
    label = "எளிய வார்த்தைகளில்" if lang == "ta" else "In simple words"
    body = "<ul class=\"pts\">" + "".join(f"<li>{p}</li>" for p in paragraphs if p) + "</ul>"
    return f'<div class="simple-box rise"><div class="simple-label">{_LEAF} {label}</div>{body}</div>'


def rng(a: str, b: str, lang: str) -> str:
    """A time or date range in words: '7:40 AM to 9:06 AM' or '7:40 AM முதல் 9:06 AM வரை'."""
    return f"{a} முதல் {b} வரை" if lang == "ta" else f"{a} to {b}"


def _d(s) -> date | None:
    if isinstance(s, datetime):
        return s.date()
    if isinstance(s, date):
        return s
    try:
        return datetime.fromisoformat(str(s)[:19]).date()
    except ValueError:
        return None


def _fmt_date(s, lang: str) -> str:
    d = _d(s)
    if not d:
        return str(s)
    return d.strftime("%d %b %Y") if lang != "ta" else d.strftime("%d.%m.%Y")


def _house_words(n: int, lang: str) -> str:
    sig = HOUSE_SIGNIFICATIONS.get(n) or {}
    return sig.get("ta", "") if lang == "ta" else sig.get("en", "").lower()


def _ordinal(n: int) -> str:
    suffix = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suffix}"


# ---------------------------------------------------------------- chart
_GLYPHS = {
    # rising sun over the horizon, crescent moon, eight point star
    "LAGNA": f'<path d="M4 17h16M7 17a5 5 0 0 1 10 0M12 6v3M6.5 9.5l1.5 1.5M17.5 9.5 16 11" stroke="{GOLD}"/>',
    "RASI": f'<path d="M15.5 4.5a7.5 7.5 0 1 0 4 12.2A6 6 0 0 1 15.5 4.5Z" stroke="{PEACOCK}"/>',
    "NAKSHATRA": f'<path d="m12 3 2.2 6.3L21 12l-6.8 2.7L12 21l-2.2-6.3L3 12l6.8-2.7Z" stroke="{MAROON}"/>',
}


def _glyph(key: str) -> str:
    return (f'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{_GLYPHS[key]}</svg>')


def big_three(chart: dict, lang: str) -> str:
    ta = lang == "ta"
    lag = chart["lagna"]
    pics = {"LAGNA": sign_glyph(lag["rasi"], 26), "RASI": sign_glyph(chart["moon_rasi"], 26)}
    cards = [
        ("LAGNA", tip("லக்னம்" if ta else "Rising sign (Lagna)", "LAGNA", lang),
         rasi_label(lag["rasi"], lang),
         (f"{lag['degree_in_sign']:.0f}° உள்ளே" if ta else f"{lag['degree_in_sign']:.0f}° into the sign")),
        ("RASI", tip("ராசி" if ta else "Moon sign (Rasi)", "RASI", lang),
         rasi_label(chart["moon_rasi"], lang), ""),
        ("NAKSHATRA", tip("நட்சத்திரம்" if ta else "Birth star (Nakshatra)", "NAKSHATRA", lang),
         nak_label(chart["moon_nakshatra"], lang),
         (f"பாதம் {chart['moon_pada']}" if ta else f"Quarter {chart['moon_pada']} of 4")),
    ]
    out = []
    for i, (key, label, value, sub) in enumerate(cards):
        sub_html = f'<div class="bc-sub">{esc(sub)}</div>' if sub else ""
        out.append(
            f'<div class="big-card rise" style="--i:{i + 1}"><div class="bc-top">{_glyph(key)}'
            f'<span class="bc-label">{label}</span></div>'
            f'<div class="bc-value">{pics.get(key, "")}{esc(value)}</div>{sub_html}'
            f'<p class="bc-say">{esc(easy(key, lang))}</p></div>'
        )
    return f'<div class="big3">{"".join(out)}</div>'


_DIGNITY_BADGE = {
    "exalted": ("good", "Very strong", "மிக வலு"),
    "moolatrikona": ("good", "Strong", "வலு"),
    "own": ("home", "At home", "சொந்த வீடு"),
    "debilitated": ("weak", "Weak here", "பலவீனம்"),
}
_DIGNITY_TERM = {
    "exalted": "DIGNITY_EXALTED", "moolatrikona": "DIGNITY_MOOLATRIKONA",
    "own": "DIGNITY_OWN", "debilitated": "DIGNITY_DEBILITATED",
}


def planet_cards(chart: dict, dignities: dict[str, str], lang: str) -> str:
    """One card per planet: where it sits, what that house is about, how strong it is."""
    ta = lang == "ta"
    cards = []
    for i, p in enumerate(chart["planets"]):
        name = p["planet"]
        house = p["house_whole_sign"]
        dig = dignities.get(name, "neutral")
        badges = ""
        if dig in _DIGNITY_BADGE:
            cls, en, tam = _DIGNITY_BADGE[dig]
            badges += f'<span class="badge {cls}">{tip(tam if ta else en, _DIGNITY_TERM[dig], lang)}</span>'
        if p.get("retrograde") and name not in ("Rahu", "Ketu"):
            badges += f'<span class="badge info">{tip("வக்ரம்" if ta else "Retrograde", "RETROGRADE", lang)}</span>'
        where = (
            f"{rasi_label(p['rasi'], lang)} · {house}ஆம் பாவம் · {nak_label(p['nakshatra'], lang)}"
            if ta else
            f"In {p['rasi']} · house {house} · star {p['nakshatra']}"
        )
        about = easy(_PLANET_IDS[name], lang)
        area = _house_words(house, lang)
        say = (
            f"{esc(about)} இது {house}ஆம் பாவத்தில் உள்ளது ({esc(area)})."
            if ta else
            f"{esc(about)} Here it colours house {house}: {esc(area)}."
        )
        cards.append(
            f'<div class="planet-card rise" style="--i:{i}">{planet_badge(name)}<div class="pc-body">'
            f'<div class="pc-title">{esc(planet_label(name, lang))}{badges}</div>'
            f'<div class="pc-where">{esc(where)}</div>'
            f'<div class="pc-say">{say}</div></div></div>'
        )
    return f'<div class="planet-grid">{"".join(cards)}</div>'


def chart_summary(report: dict, lang: str) -> list[str]:
    ch = report["chart"]
    lag, moon, nak = ch["lagna"]["rasi"], ch["moon_rasi"], ch["moon_nakshatra"]
    cur = report["dasa_current"][0] if report.get("dasa_current") else None
    if lang == "ta":
        lines = [
            f"நீங்கள் பிறந்தபோது கிழக்கில் <b>{esc(rasi_label(lag, lang))}</b> உதித்துக்கொண்டிருந்தது. "
            f"இதுவே உங்கள் {tip('லக்னம்', 'LAGNA', lang)}.",
            f"சந்திரன் <b>{esc(rasi_label(moon, lang))}</b> ராசியில், <b>{esc(nak_label(nak, lang))}</b> நட்சத்திரத்தில் இருந்தது. "
            f"திருமணப் பொருத்தமும் ராசிபலனும் இவற்றையே பயன்படுத்துகின்றன.",
        ]
        if cur:
            lines.append(
                f"இப்போது <b>{esc(planet_label(cur['lord'], lang))}</b> {tip('திசை', 'DASA_MAHA', lang)} நடக்கிறது "
                f"({_fmt_date(cur['end'], lang)} வரை)."
            )
    else:
        lines = [
            f"When you were born, <b>{esc(lag)}</b> was rising in the east. That is your "
            f"{tip('Lagna', 'LAGNA', lang)}, the starting point of the whole chart.",
            f"The Moon was in <b>{esc(moon)}</b>, in the birth star <b>{esc(nak)}</b>. "
            f"Marriage matching and the weekly rasi palan use these two.",
        ]
        if cur:
            lines.append(
                f"Right now you are in the <b>{esc(cur['lord'])}</b> {tip('period (dasa)', 'DASA_MAHA', lang)}, "
                f"which lasts until {_fmt_date(cur['end'], lang)}."
            )
    return lines


# ---------------------------------------------------------------- dasa
def dasa_summary(report: dict, lang: str) -> list[str]:
    chain = report.get("dasa_current") or []
    if not chain:
        return []
    md = chain[0]
    ad = chain[1] if len(chain) > 1 else None
    ta = lang == "ta"
    md_about = easy(_PLANET_IDS[md["lord"]], lang)
    span = rng(_fmt_date(md["start"], lang), _fmt_date(md["end"], lang), lang)
    if ta:
        out = [
            f"வாழ்க்கை கிரக காலங்களாகப் பிரிக்கப்படுகிறது. இப்போது <b>{esc(planet_label(md['lord'], lang))}</b> "
            f"காலம் ({span}). {esc(md_about)}"
        ]
        if ad:
            out.append(
                f"அதற்குள் சிறிய காலமாக <b>{esc(planet_label(ad['lord'], lang))}</b> "
                f"{tip('புக்தி', 'DASA_ANTARA', lang)} {_fmt_date(ad['end'], lang)} வரை."
            )
    else:
        out = [
            f"Indian astrology splits a life into chapters, each led by one planet. You are in the "
            f"<b>{esc(md['lord'])}</b> chapter, {span}. {esc(md_about)}"
        ]
        if ad:
            out.append(
                f"Inside it, a {tip('smaller period', 'DASA_ANTARA', lang)} of "
                f"<b>{esc(ad['lord'])}</b> runs until {_fmt_date(ad['end'], lang)}."
            )
    return out


# ---------------------------------------------------------------- doshas
def dosha_summary(report: dict, lang: str) -> list[str]:
    ta = lang == "ta"
    che = report["doshas"]["chevvai"]
    kala = report["doshas"]["kalasarpa"]
    out = []
    che_word = tip("செவ்வாய் தோஷம்" if ta else "Chevvai (Mars) dosham", "CHEVVAI_DOSHA", lang)
    if che.get("active"):
        out.append(f"{che_word}: " + (
            "உள்ளது. திருமணப் பொருத்தத்தில் இதைக் கவனிப்பார்கள்; பல பள்ளிகள் வெவ்வேறு விதிகள் சொல்கின்றன."
            if ta else "present. Families check this during marriage matching, and schools differ on the rules."))
    elif che.get("cancelled"):
        out.append(f"{che_word}: " + (
            "செவ்வாய் அந்த இடத்தில் இருந்தாலும், வேறு காரணி அதை ரத்து செய்கிறது."
            if ta else "Mars sits in one of those houses, but another factor cancels it, so it is not counted."))
    else:
        out.append(f"{che_word}: " + ("இல்லை." if ta else "not present from your rising sign."))
    kala_word = tip("கால சர்ப்ப தோஷம்" if ta else "Kala Sarpa", "KALASARPA", lang)
    if kala.get("complete"):
        out.append(f"{kala_word}: " + ("முழுமையாக உள்ளது (இதில் கருத்து வேறுபாடு அதிகம்)." if ta
                                       else "fully formed. Astrologers disagree a lot about this one."))
    else:
        out.append(f"{kala_word}: " + ("இல்லை." if ta else "not formed."))
    fired = [y for y in (report.get("yogas") or []) if y.get("fired") and not y.get("cancelled")]
    if fired:
        names = ", ".join(tip((lookup(y["rule_id"]) or {}).get("ta" if ta else "en", y["rule_id"]), y["rule_id"], lang)
                          for y in fired[:4])
        out.append(("நல்ல இணைவுகள் (யோகங்கள்): " if ta else "Good combinations (yogas) found: ") + names + ".")
    return out


# ---------------------------------------------------------------- transits
def gochara_summary(report: dict, lang: str) -> list[str]:
    g = report["gochara"]
    ta = lang == "ta"
    sade = g["sade_sati"]
    sat_from_moon = sade.get("saturn_from_moon")
    sade_w = tip("ஏழரை சனி" if ta else "Sade Sati", "SADE_SATI", lang)
    out = []
    if sat_from_moon:
        out.append(
            f"இன்று சனி உங்கள் ராசியிலிருந்து {sat_from_moon}ஆம் இடத்தில் உள்ளது." if ta
            else f"Today Saturn is in the {_ordinal(sat_from_moon)} sign counted from your Moon sign."
        )
    if sade.get("active"):
        out.append(f"{sade_w}: " + (f"நடக்கிறது (நிலை: {esc(sade.get('phase'))})." if ta
                                    else f"running now (phase: {esc(sade.get('phase'))}). It is a slow stretch of "
                                         f"about seven and a half years, not a single bad day."))
    else:
        out.append(f"{sade_w}: " + ("இப்போது இல்லை." if ta else "not running now."))
    for key, term, en, tam in (("ashtama_sani", "ASHTAMA_SANI", "Ashtama Sani", "அஷ்டம சனி"),
                               ("ardha_ashtama_sani", "ARDHA_ASHTAMA_SANI", "Ardha Ashtama Sani", "அர்த்தாஷ்டம சனி")):
        if g.get(key, {}).get("active"):
            out.append(f"{tip(tam if ta else en, term, lang)}: " + ("நடக்கிறது." if ta else "running now."))
    return out


# ---------------------------------------------------------------- matching
FACTOR_TERMS = {
    "dina": "PORUTHAM_DINA", "gana": "PORUTHAM_GANA", "mahendra": "PORUTHAM_MAHENDRA",
    "sthree_deergha": "PORUTHAM_STHREE_DEERGHA", "yoni": "PORUTHAM_YONI", "rasi": "PORUTHAM_RASI",
    "rasi_adhipathi": "PORUTHAM_RASI_ADHIPATHI", "vasya": "PORUTHAM_VASYA", "rajju": "PORUTHAM_RAJJU",
    "vedha": "PORUTHAM_VEDHA", "nadi": "PORUTHAM_NADI_FACTOR",
}


def porutham_summary(res: dict, lang: str) -> list[str]:
    ta = lang == "ta"
    gates = res.get("gates") or {}
    rajju_ok = gates.get("rajju_ok", True)
    vedha_ok = gates.get("vedha_ok", True)
    n, tot = res["passed"], res["total"]
    rajju = tip("ரஜ்ஜு" if ta else "Rajju", "PORUTHAM_RAJJU", lang)
    vedha = tip("வேதை" if ta else "Vedha", "PORUTHAM_VEDHA", lang)
    if ta:
        out = [f"{tot} பொருத்தங்களில் <b>{n}</b> பொருந்துகின்றன."]
        out.append(f"மிக முக்கியமான {rajju} " + ("பொருந்துகிறது." if rajju_ok else
                                                "<b>பொருந்தவில்லை</b>. பல குடும்பங்கள் இதில் தொடர மாட்டார்கள்."))
        if not vedha_ok:
            out.append(f"{vedha} தோஷம் உள்ளது. இதுவும் முக்கியமாகக் கருதப்படும்.")
        out.append("இது நட்சத்திரப் பொருத்தம் மட்டுமே; முழு ஜாதகப் பொருத்தத்தை ஜோதிடரிடம் பாருங்கள்.")
    else:
        out = [f"<b>{n} of {tot}</b> traditional checks match."]
        out.append(f"The most important one, {rajju}, " + (
            "matches." if rajju_ok else "<b>does not match</b>. Many Tamil families will not go ahead when Rajju fails."))
        if not vedha_ok:
            out.append(f"There is a {vedha} clash between the stars, which is also treated as serious.")
        out.append("This compares birth stars only. A full horoscope match by an astrologer looks at much more.")
    return out


def porutham_checks(res: dict, keys: list[str], lang: str) -> str:
    ta = lang == "ta"
    cells = []
    for i, k in enumerate(keys):
        f = (res.get("factors") or {}).get(k)
        if not isinstance(f, dict) or k not in FACTOR_TERMS:
            continue
        term = FACTOR_TERMS[k]
        rec = lookup(term) or {}
        name = rec.get("ta" if ta else "en", k)
        ok = bool(f.get("match"))
        cells.append(
            f'<div class="check {"yes" if ok else "no"} rise" style="--i:{i}"><span class="mark">{"✓" if ok else "✗"}</span>'
            f'<div><div class="ck-title">{esc(name)}</div>'
            f'<div class="ck-say">{esc(easy(term, lang))}</div></div></div>'
        )
    return f'<div class="check-grid">{"".join(cells)}</div>'


# ---------------------------------------------------------------- panchangam
def _hm(s) -> str:
    try:
        return datetime.fromisoformat(str(s)).strftime("%I:%M %p").lstrip("0")
    except ValueError:
        return str(s)


def panchang_summary(p: dict, lang: str) -> list[str]:
    ta = lang == "ta"
    month = p["tamil_month"]
    rk = p.get("rahu_kalam") or {}
    tithi = p["tithi"]
    paksha_en = "waxing" if tithi["paksha"] == "shukla" else "waning"
    paksha_ta = "வளர்பிறை" if tithi["paksha"] == "shukla" else "தேய்பிறை"
    if ta:
        out = [
            f"இன்று தமிழ் மாதம் <b>{esc(month['ta'])} {p.get('tamil_day', '')}</b>. "
            f"சூரிய உதயம் {_hm(p['sunrise'])}, அஸ்தமனம் {_hm(p['sunset'])}.",
            f"சந்திரன் {paksha_ta}; {tip('திதி', 'TITHI', lang)} <b>{esc(tithi.get('tamil') or tithi['name'])}</b>, "
            f"{tip('நட்சத்திரம்', 'NAKSHATRA', lang)} <b>{esc(p['nakshatra']['tamil'])}</b>.",
        ]
        if rk:
            out.append(f"புதிய காரியம் தொடங்க {tip('ராகு காலம்', 'RAHU_KALAM', lang)} "
                       f"<b>{rng(_hm(rk['start']), _hm(rk['end']), lang)}</b> தவிர்க்கவும்.")
    else:
        out = [
            f"It is <b>{esc(month['en'])} {p.get('tamil_day', '')}</b> in the Tamil calendar. "
            f"Sunrise {_hm(p['sunrise'])}, sunset {_hm(p['sunset'])}.",
            f"The Moon is {paksha_en}. The {tip('lunar day (tithi)', 'TITHI', lang)} is <b>{esc(tithi['name'])}</b> "
            f"and the day’s {tip('star', 'NAKSHATRA', lang)} is <b>{esc(p['nakshatra']['en'])}</b>.",
        ]
        if rk:
            out.append(f"Avoid starting anything new during {tip('Rahu Kalam', 'RAHU_KALAM', lang)}, "
                       f"<b>{rng(_hm(rk['start']), _hm(rk['end']), lang)}</b>.")
    return out
