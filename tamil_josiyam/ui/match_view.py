"""Words and layout for the full horoscope marriage match (engine/marriage.py).

Everything here is wording only: every fact comes from the engine result.
Each check renders as a card: a status chip, one plain verdict line, the
evidence for each partner as short points with coloured key words, the
cancellations that were looked at, and a "why and sources" fold.
"""

from __future__ import annotations

from tamil_josiyam.data.rule_names import rule_name
from tamil_josiyam.ui import graphs
from tamil_josiyam.ui.highlight import bad, esc, good, house, key, planet, points, sign, warn
from tamil_josiyam.ui.i18n import planet_label, rasi_label

SOURCE_NAMES = {
    "TAMILCUBE": "Tamilcube porutham guide",
    "VASUKI": "Vasuki Mahal article on papasamyam (2009)",
    "ASTROMAG": "Astrologymag, papa samyam (2017)",
    "DAILYMIRROR": "Daily Mirror, conjugal blemishes (2019)",
    "LIFEHORO": "LifeHoroscope sample matching report",
    "JC": "Jataka Chandrika (attributed)",
}

CANCEL_NAMES = {
    "KUJA_OWN_EXALT": ("Mars in its own or exalted sign", "செவ்வாய் ஆட்சி அல்லது உச்ச ராசியில்"),
    "KUJA_JUPITER": ("Jupiter with Mars, or looking at Mars", "குரு செவ்வாயுடன் சேர்க்கை அல்லது பார்வை"),
    "KUJA_JUPITER_7TH": ("Jupiter looking at the 7th house", "குரு 7ஆம் பாவத்தைப் பார்க்கிறது"),
    "KUJA_SATURN": ("Saturn with Mars, or looking at Mars", "சனி செவ்வாயுடன் சேர்க்கை அல்லது பார்வை"),
    "KUJA_CANCER_LEO_LAGNA": ("Cancer or Leo rising sign", "கடக அல்லது சிம்ம லக்னம்"),
    "KUJA_SIGN_HOUSE": ("Mars in a sign that excuses that house (Jataka Chandrika list)",
                        "அந்த பாவத்துக்கு விலக்கு தரும் ராசியில் செவ்வாய் (ஜாதக சந்திரிகை பட்டியல்)"),
    "CROSS_RAHU_MATCHES_MARS": ("Partner's Rahu in the same house or sign as this Mars",
                                "துணையின் ராகு இந்தச் செவ்வாயின் அதே பாவம் அல்லது ராசியில்"),
    "CROSS_MARS_SAME_SIGN": ("Partner's Mars in the same sign", "துணையின் செவ்வாயும் அதே ராசியில்"),
    "CROSS_HARD_PLANET_SAME_HOUSE": ("Partner has Saturn, Rahu or Ketu in the same house",
                                     "துணைக்கு அதே பாவத்தில் சனி, ராகு அல்லது கேது"),
}

STATUS = {
    "clear": ("Fine", "சரி"),
    "caution": ("Discuss", "கவனிக்கவும்"),
    "concern": ("Concern", "கவலை"),
}
CONF = {
    "high": ("Sources agree", "ஆதாரங்கள் ஒத்துப்போகின்றன"),
    "medium": ("Sources mostly agree", "ஆதாரங்கள் பெரும்பாலும் ஒத்துப்போகின்றன"),
    "low": ("Thin or disputed sources", "ஆதாரம் குறைவு அல்லது கருத்து வேறுபாடு"),
}
REF = {"lagna": ("Lagna", "லக்னம்"), "moon": ("Moon", "சந்திரன்"), "venus": ("Venus", "சுக்கிரன்")}
DIGNITY = {
    "exalted": ("exalted", "உச்சம்"), "own": ("own sign", "ஆட்சி"), "debilitated": ("debilitated", "நீசம்"),
    "neutral": ("ordinary", "சாதாரணம்"), "n/a": ("", ""),
}


def _w(pair: tuple[str, str], ta: bool) -> str:
    return pair[1] if ta else pair[0]


def _who(role: str, ta: bool) -> str:
    return {"bride": ("Bride", "மணமகள்"), "groom": ("Groom", "மணமகன்")}[role][1 if ta else 0]


def _h(n: int, ta: bool) -> str:
    if ta:
        return house(f"{n}ஆம் பாவம்")
    suf = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return house(f"{n}{suf} house")


def _pl(p: str, lang: str) -> str:
    return planet(p, planet_label(p, lang))


def _sg(r: str, lang: str) -> str:
    return sign(rasi_label(r, lang))


def _sources(check: dict, ta: bool) -> str:
    names = [SOURCE_NAMES.get(s, s) for s in check.get("sources", [])]
    conf = check.get("confidence", "medium")
    caveats = check.get("caveats", [])
    title = "ஏன், எந்த ஆதாரம்" if ta else "Why, and the sources"
    rule = esc(rule_name(check["rule_id"], "ta" if ta else "en"))
    body = (
        f'<p><b>{"விதி" if ta else "Rule"}:</b> {rule}</p>'
        f'<p><b>{"ஆதாரங்கள்" if ta else "Sources"}:</b> {esc(", ".join(names)) or "-"}</p>'
        f'<p><b>{"நம்பகத்தன்மை" if ta else "How sure"}:</b> <span class="conf {conf}">{esc(_w(CONF[conf], ta))}</span></p>'
        + points([esc(c) for c in caveats], "small")
    )
    return f'<details class="why"><summary>{title}</summary>{body}</details>'


def _card(check: dict, title: str, verdict: str, body: str, ta: bool, i: int) -> str:
    st = check["status"]
    chip = f'<span class="chip {st}">{esc(_w(STATUS[st], ta))}</span>'
    return (f'<div class="mcheck rise {st}" style="--i:{i}"><div class="mc-head"><h4>{esc(title)}</h4>{chip}</div>'
            f'<p class="mc-verdict">{verdict}</p>{body}{_sources(check, ta)}</div>')


def _pair(left: str, right: str, ta: bool) -> str:
    return (f'<div class="mc-pair"><div><div class="mc-who">{_who("bride", ta)}</div>{left}</div>'
            f'<div><div class="mc-who">{_who("groom", ta)}</div>{right}</div></div>')


def _cancel_list(items: list[dict], ta: bool) -> str:
    if not items:
        return ""
    rows = []
    for c in items:
        mark = '<span class="mk yes">✓</span>' if c["met"] else '<span class="mk no">✗</span>'
        tag = ("கணக்கில்" if ta else "counted") if c["counts"] else ("குறிப்புக்கு மட்டும்" if ta else "noted only")
        name = esc(_w(CANCEL_NAMES.get(c["id"], (c["id"], c["id"])), ta))
        rows.append(f'<li class="{"met" if c["met"] else ""}">{mark}<span>{name}</span>'
                    f'<span class="tag {"on" if c["counts"] else ""}">{tag}</span></li>')
    head = "பார்த்த ரத்து விதிகள்" if ta else "Cancellations checked"
    return f'<div class="cancels"><div class="c-head">{head}</div><ul>{"".join(rows)}</ul></div>'


# ---------------------------------------------------------------- the five checks
def _chevvai(c: dict, lang: str, i: int) -> str:
    ta = lang == "ta"

    def side(p: dict) -> str:
        pts = [f'{_pl("Mars", lang)}: {_sg(p["mars_sign"], lang)}, {_h(p["mars_house"], ta)}'
               if not ta else f'{_pl("Mars", lang)} {_sg(p["mars_sign"], lang)} ராசியில், {_h(p["mars_house"], ta)}']
        for ref in ("lagna", "moon", "venus"):
            n = p["counted"][ref]
            hit = ref in p["present_refs"]
            label = (f'{esc(_w(REF[ref], ta))}-இலிருந்து {_h(n, ta)}' if ta
                     else f'From {esc(_w(REF[ref], ta))}: {_h(n, ta)}')
            pts.append((label + " · " + (bad("தோஷ இடம்") if ta else bad("dosham house")) if hit
                        else label + " · " + (good("பாதிப்பில்லை") if ta else good("clear")), "bad" if hit else "good"))
        if p["active"]:
            res = (bad("செவ்வாய் தோஷம் உள்ளது"), "bad") if ta else (bad("Active Chevvai dosham"), "bad")
        elif p["present"]:
            names = ", ".join(esc(_w(CANCEL_NAMES[x], ta)) for x in p["cancelled_by"])
            res = ((good("இருந்தாலும் ரத்து") + f": {names}", "good") if ta
                   else (good("Present but cancelled") + f": {names}", "good"))
        else:
            res = (good("செவ்வாய் தோஷம் இல்லை"), "good") if ta else (good("No Chevvai dosham"), "good")
        pts.append(res)
        return points(pts) + (_cancel_list(p["cancellations"], ta) if p["present"] else "")

    reason = c["reason"]
    one = _who(c["one_sided"], ta) if c.get("one_sided") else ""
    verdict = {
        "both_active": ("Both charts have an active Chevvai dosham, so they " + good("balance each other") + ".",
                        "இருவருக்கும் செவ்வாய் தோஷம் உள்ளது; ஒன்றையொன்று " + good("சமன் செய்கின்றன") + "."),
        "neither_active": ("Neither chart has an active Chevvai dosham. " + good("Nothing to balance") + ".",
                           "இருவருக்கும் செயலில் உள்ள செவ்வாய் தோஷம் இல்லை. " + good("சமன் செய்ய வேண்டியதில்லை") + "."),
        "one_sided": (f"Only the {key(one.lower())} has an active Chevvai dosham, and " + bad("nothing in the other chart balances it")
                      + ". Families usually ask an astrologer before deciding.",
                      f"{key(one)} ஜாதகத்தில் மட்டும் செவ்வாய் தோஷம் உள்ளது; " + bad("மற்ற ஜாதகத்தில் சமன் இல்லை")
                      + ". முடிவுக்கு முன் ஜோதிடரிடம் கேட்பது வழக்கம்."),
        "one_sided_balanced": (f"Only the {key(one.lower())} has an active Chevvai dosham. The other chart has a placement that "
                               + warn("some schools accept as balancing") + ".",
                               f"{key(one)} ஜாதகத்தில் மட்டும் செவ்வாய் தோஷம் உள்ளது. மற்ற ஜாதகத்தில் "
                               + warn("சில மரபுகள் ஏற்கும் சமன்") + " உள்ளது."),
    }[reason][1 if ta else 0]
    body = _pair(side(c["bride"]), side(c["groom"]), ta)
    if c["cross"]:
        body += _cancel_list(c["cross"], ta).replace(
            "பார்த்த ரத்து விதிகள்" if ta else "Cancellations checked",
            "மற்ற ஜாதகத்தில் சமன் உள்ளதா" if ta else "Does the other chart balance it?")
    return _card(c, rule_name(c["rule_id"], lang), verdict, body, ta, i)


def _naga(c: dict, lang: str, i: int) -> str:
    ta = lang == "ta"

    def side(p: dict) -> str:
        pts = []
        for node in ("Rahu", "Ketu"):
            rows = [r for r in p["rows"] if r["node"] == node]
            bits = []
            for r in rows:
                txt = (f'{esc(_w(REF[r["ref"]], ta))}-இலிருந்து {_h(r["house"], ta)}' if ta
                       else f'{_h(r["house"], ta)} from {esc(_w(REF[r["ref"]], ta))}')
                bits.append(bad(txt.replace('<span class="hl-h">', "").replace("</span>", "")) if r["hit"] else txt)
            pts.append((f'{_pl(node, lang)}: ' + ", ".join(bits), "bad" if any(r["hit"] for r in rows) else ""))
        pts.append((bad("ராகு கேது தோஷம் உள்ளது") if ta else bad("Rahu Ketu dosham present"), "bad") if p["present"]
                   else (good("இல்லை") if ta else good("Not present"), "good"))
        return points(pts)

    verdict = {
        "both_present": ("Both charts have it, so " + good("they balance") + ".", "இருவருக்கும் உள்ளது; " + good("சமன்") + "."),
        "neither_present": (good("Neither chart has it") + ".", good("இருவருக்கும் இல்லை") + "."),
        "one_sided": ("Only one chart has it. " + warn("Worth discussing") + ", but the sources for this check are thin.",
                      "ஒருவருக்கு மட்டும் உள்ளது. " + warn("பேச வேண்டியது") + "; ஆனால் இதற்கான ஆதாரம் குறைவு."),
    }[c["reason"]][1 if ta else 0]
    return _card(c, rule_name(c["rule_id"], lang), verdict, _pair(side(c["bride"]), side(c["groom"]), ta), ta, i)


def _papa(c: dict, lang: str, i: int) -> str:
    ta = lang == "ta"
    b, g = c["bride"]["total"], c["groom"]["total"]
    if c["status"] == "clear":
        verdict = (f"மணமகள் {key(str(b))}, மணமகன் {key(str(g))} புள்ளிகள். மணமகளின் எண்ணிக்கை அதிகமில்லை: "
                   + good("பொருந்துகிறது") + "." if ta else
                   f"Bride {key(str(b))} points, groom {key(str(g))}. The bride's load is not higher: " + good("balanced") + ".")
    else:
        verdict = (f"மணமகள் {key(str(b))}, மணமகன் {key(str(g))} புள்ளிகள். மணமகளுக்கு "
                   + bad(f"{b - g} அதிகம்") + "; பாரம்பரிய விதிப்படி இது பொருந்தாது." if ta else
                   f"Bride {key(str(b))} points, groom {key(str(g))}. The bride's load is "
                   + bad(f"{b - g} higher") + ", which the traditional rule does not accept.")

    def table(p: dict) -> str:
        head = "".join(f"<th>{esc(_w(REF[r], ta))}</th>" for r in ("lagna", "moon", "venus"))
        rows = []
        for row in p["rows"]:
            cells = "".join(
                f'<td class="{"pt" if row[r]["point"] else ""}">{row[r]["house"]}</td>' for r in ("lagna", "moon", "venus"))
            rows.append(f"<tr><th>{_pl(row['planet'], lang)}</th>{cells}</tr>")
        return (f'<table class="papa"><thead><tr><th></th>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table>')

    wk = c["without_ketu"]
    note = (f"கேது இல்லாமல் எண்ணினால்: மணமகள் {wk['bride']}, மணமகன் {wk['groom']}." if ta
            else f"Counting without Ketu (one source does): bride {wk['bride']}, groom {wk['groom']}.")
    explain = ("ஒவ்வொரு கட்டமும் அந்தக் கிரகம் எந்த பாவத்தில் உள்ளது என்று காட்டுகிறது. நிறமிட்ட கட்டம் = 1, 2, 4, 7, 8, 12 பாவம் = 1 புள்ளி."
               if ta else "Each cell is the house the planet falls in, counted from that point. "
                          "A shaded cell is house 1, 2, 4, 7, 8 or 12, which scores 1 point.")
    body = (f'<div class="chart-frame">{graphs.responsive(graphs.papa_bars, c["bride"], c["groom"], lang)}</div>'
            + _pair(table(c["bride"]), table(c["groom"]), ta)
            + f'<p class="mc-note">{esc(explain)} {esc(note)}</p>')
    return _card(c, rule_name(c["rule_id"], lang), verdict, body, ta, i)


def _dasa(c: dict, bride_periods: list, groom_periods: list, lang: str, i: int) -> str:
    ta = lang == "ta"
    yrs = c["years"]
    if c["close"]:
        x = c["close"][0]
        months = round(x["gap_days"] / 30.44)
        verdict = (f"அடுத்த {yrs} ஆண்டுகளில் இருவருக்கும் திசை மாற்றம் " + bad(f"{months} மாத இடைவெளியில்") + " வருகிறது." if ta
                   else f"In the next {yrs} years both partners change life period " + bad(f"{months} months apart") + ".")
    else:
        verdict = (f"அடுத்த {yrs} ஆண்டுகளில் இருவரின் திசை மாற்றங்களும் " + good("ஒரே நேரத்தில் இல்லை") + "." if ta
                   else f"In the next {yrs} years the two partners' period changes " + good("do not fall close together") + ".")

    def side(changes: list, running: str | None) -> str:
        pts = []
        if running:
            pts.append((f"இப்போது: {_pl(running, lang)} திசை" if ta else f"Now running: {_pl(running, lang)} period", ""))
        if not changes:
            pts.append(("இந்தக் காலத்தில் மாற்றம் இல்லை" if ta else "No change in this window", "good"))
        for ch in changes:
            close = any(ch is z["bride"] or ch is z["groom"] for z in c["close"])
            when = ch["at"].strftime("%d.%m.%Y") if ta else ch["at"].strftime("%d %b %Y")
            txt = (f"{esc(when)}: {_pl(ch['to'], lang)} திசை தொடக்கம்" if ta
                   else f"{esc(when)}: {_pl(ch['to'], lang)} period begins")
            pts.append((txt, "bad" if close else ""))
        return points(pts)

    run = c["running"]
    same = ""
    if run["same_lord"]:
        same = (f'<p class="mc-note">{warn("இருவருக்கும் இப்போது ஒரே திசை")} ({_pl(run["bride"], lang)}). சில நூல்கள் இதையும் தசா சந்தி என்கின்றன.</p>'
                if ta else f'<p class="mc-note">{warn("Both run the same period now")} ({_pl(run["bride"], lang)}). '
                           f'Some sources also call this dasa sandhi.</p>')
    body = (f'<div class="chart-frame">{graphs.responsive(graphs.dasa_lanes, bride_periods, groom_periods, c["start"], c["end"], c["close"], lang)}</div>'
            + _pair(side(c["bride_changes"], run["bride"]), side(c["groom_changes"], run["groom"]), ta) + same)
    return _card(c, rule_name(c["rule_id"], lang), verdict, body, ta, i)


def _houses(c: dict, lang: str, i: int) -> str:
    ta = lang == "ta"
    found_words = {
        "exchange_7_8": ("7th and 8th lords exchange signs", "7, 8 அதிபதிகள் பரிவர்த்தனை"),
        "l7_in_8": ("7th lord sits in the 8th house", "7ஆம் அதிபதி 8ஆம் பாவத்தில்"),
        "l8_in_7": ("8th lord sits in the 7th house", "8ஆம் அதிபதி 7ஆம் பாவத்தில்"),
        "venus_with_l7_in_dusthana": ("Venus with the 7th lord in house 6, 8 or 12", "சுக்கிரன் 7ஆம் அதிபதியுடன் 6/8/12-இல்"),
    }

    def side(p: dict) -> str:
        pts = [
            (f"7ஆம் அதிபதி {_pl(p['lord7'], lang)}: {_h(p['lord7_house'], ta)}" if ta
             else f"7th lord {_pl(p['lord7'], lang)} is in the {_h(p['lord7_house'], ta)}", ""),
            (f"8ஆம் அதிபதி {_pl(p['lord8'], lang)}: {_h(p['lord8_house'], ta)}" if ta
             else f"8th lord {_pl(p['lord8'], lang)} is in the {_h(p['lord8_house'], ta)}", ""),
        ]
        for f in p["found"]:
            pts.append((bad(_w(found_words[f], ta)), "bad"))
        if not p["found"]:
            pts.append((good("பட்டியலிட்ட குறைகள் இல்லை") if ta else good("None of the listed blemishes"), "good"))
        return points(pts)

    if c["status"] == "clear":
        verdict = (good("இரு ஜாதகத்திலும் திருமண பாவக் குறை இல்லை") + "." if ta
                   else good("No listed blemish in either chart's marriage houses") + ".")
    else:
        verdict = (warn("ஒரு குறை காணப்படுகிறது") + "; இது ஒரே ஆதாரத்திலிருந்து வருவதால் ஜோதிடரிடம் கேட்க வேண்டிய விஷயம் மட்டுமே." if ta
                   else warn("A listed blemish shows up") + ". It comes from a single source, so treat it as a question for an astrologer.")
    if c["exchange_balanced"]:
        verdict += (" இருவருக்கும் 7, 8 பரிவர்த்தனை: " + good("சமன்") + "." if ta
                    else " Both have the 7th and 8th exchange, which " + good("cancels it") + ".")
    return _card(c, rule_name(c["rule_id"], lang), verdict, _pair(side(c["bride"]), side(c["groom"]), ta), ta, i)


# ---------------------------------------------------------------- facts, summary
def _facts(f: dict, lang: str) -> str:
    ta = lang == "ta"

    def pl_line(info: dict, label_en: str, label_ta: str) -> tuple[str, str]:
        dig = _w(DIGNITY.get(info["dignity"], ("", "")), ta)
        dig_html = (good(dig) if info["dignity"] in {"exalted", "own"} else bad(dig) if info["dignity"] == "debilitated" else esc(dig))
        extra = []
        if info["combust"]:
            extra.append(bad("அஸ்தங்கம்" if ta else "combust"))
        if info["retro"]:
            extra.append(warn("வக்ரம்" if ta else "retrograde"))
        d9 = (f' · D9: {_sg(info["d9_sign"], lang)}' if info.get("d9_sign") else "")
        txt = (f'{label_ta} {_pl(info["planet"], lang)}: {_sg(info["sign"], lang)}, {_h(info["house"], ta)}' if ta
               else f'{label_en} {_pl(info["planet"], lang)}: {_sg(info["sign"], lang)}, {_h(info["house"], ta)}')
        txt += (f", {dig_html}" if dig else "") + ("".join(", " + e for e in extra)) + d9
        tone = "good" if info["dignity"] in {"exalted", "own"} else "bad" if info["dignity"] == "debilitated" or info["combust"] else ""
        return txt, tone

    in7 = ", ".join(_pl(p, lang) for p in f["in_seventh"]) or ("இல்லை" if ta else "none")
    return points([
        (f'லக்னம் {_sg(f["lagna"], lang)}, அதிபதி {_pl(f["lagna_lord"], lang)}' if ta
         else f'Rising sign {_sg(f["lagna"], lang)}, ruled by {_pl(f["lagna_lord"], lang)}', ""),
        (f'7ஆம் பாவம் (திருமணம்): {_sg(f["seventh_sign"], lang)}; அங்கே உள்ள கிரகங்கள்: {in7}' if ta
         else f'7th house (marriage): {_sg(f["seventh_sign"], lang)}; planets in it: {in7}', ""),
        pl_line(f["seventh_lord"], "7th lord", "7ஆம் அதிபதி"),
        pl_line(f["venus"], "Marriage planet", "களத்திரக் காரகன்"),
        pl_line(f["jupiter"], "Guide planet", "குரு கிரகம்"),
        (f'நவாம்ச (D9) லக்னம்: {_sg(f["d9_lagna"], lang)}' if ta else f'Navamsa (D9) rising sign: {_sg(f["d9_lagna"], lang)}', ""),
    ])


def render_full(m: dict, bride_rep: dict, groom_rep: dict, lang: str) -> dict[str, str]:
    """HTML blocks: summary tiles, the check cards, and the facts section."""
    ta = lang == "ta"
    tiles = []
    for i, c in enumerate(m["checks"]):
        tiles.append(f'<div class="mtile rise {c["status"]}" style="--i:{i}"><span class="dot"></span>'
                     f'<div><div class="mt-name">{esc(rule_name(c["rule_id"], lang))}</div>'
                     f'<div class="mt-st">{esc(_w(STATUS[c["status"]], ta))}</div></div></div>')
    cards = []
    for i, c in enumerate(m["checks"]):
        if c["id"] == "chevvai":
            cards.append(_chevvai(c, lang, i))
        elif c["id"] == "naga":
            cards.append(_naga(c, lang, i))
        elif c["id"] == "papa":
            cards.append(_papa(c, lang, i))
        elif c["id"] == "dasa":
            cards.append(_dasa(c, bride_rep["dasa"]["periods"], groom_rep["dasa"]["periods"], lang, i))
        elif c["id"] == "houses":
            cards.append(_houses(c, lang, i))
    lr = m["lagna_relation"]
    rel_words = {"friend": ("friends", "நண்பர்கள்"), "enemy": ("enemies", "பகைவர்கள்"),
                 "neutral": ("neutral", "சமம்"), "same": ("the same planet", "ஒரே கிரகம்"),
                 "undefined": ("not defined", "வரையறை இல்லை"), "undefined_classical": ("not defined", "வரையறை இல்லை")}
    lag_pts = [
        (f'மணமகள் லக்னம் {_sg(lr["bride_lagna"], lang)}, மணமகன் லக்னம் {_sg(lr["groom_lagna"], lang)}: '
         f'ஒன்றிலிருந்து மற்றது {key(str(lr["count"]))}ஆம் ராசி' if ta else
         f'Bride rising {_sg(lr["bride_lagna"], lang)}, groom rising {_sg(lr["groom_lagna"], lang)}: '
         f'the groom\'s is {key(str(lr["count"]))} signs on from the bride\'s', "bad" if lr["six_eight"] else ""),
        (f'லக்ன அதிபதிகள் {_pl(lr["lords"][0], lang)}, {_pl(lr["lords"][1], lang)}: {esc(_w(rel_words.get(lr["lords_relation"], ("", "")), ta))}'
         if ta else f'Rising sign rulers {_pl(lr["lords"][0], lang)} and {_pl(lr["lords"][1], lang)}: '
                    f'{esc(_w(rel_words.get(lr["lords_relation"], ("", "")), ta))}', ""),
    ]
    if lr["six_eight"]:
        lag_pts.append((warn("லக்னங்கள் 6/8 நிலையில்") + "; சில ஜோதிடர்கள் இதைக் கவனிப்பார்கள்." if ta
                        else warn("The rising signs sit 6 and 8 apart") + "; some astrologers look at this.", "bad"))
    facts = (
        f'<div class="mcheck rise info"><div class="mc-head"><h4>'
        f'{"ஜோதிடர் மேலும் பார்ப்பவை (தீர்ப்பு இல்லை)" if ta else "What an astrologer will also read (no verdict)"}</h4></div>'
        f'<p class="mc-verdict">{"இவற்றுக்கு மதிப்பெண் விதி இல்லை; ஆதாரங்கள் இவற்றைப் பார்க்கச் சொல்கின்றன, தீர்ப்பு சொல்லவில்லை." if ta else "No scoring rule exists for these. Sources say to look at them, not how to score them."}</p>'
        + _pair(_facts(m["facts"]["bride"], lang), _facts(m["facts"]["groom"], lang), ta)
        + f'<div class="c-head">{"இரு லக்னங்கள்" if ta else "The two rising signs"}</div>' + points(lag_pts)
        + "</div>"
    )
    return {"tiles": f'<div class="mtiles">{"".join(tiles)}</div>', "cards": "".join(cards), "facts": facts}


def summary_lines(m: dict, star: dict, lang: str) -> list[str]:
    ta = lang == "ta"
    t = m["tally"]
    rajju = (star.get("gates") or {}).get("rajju_ok", True)
    lines = [
        (f"நட்சத்திரப் பொருத்தம்: 10-இல் {key(str(star['passed']))}." if ta
         else f"Star match: {key(str(star['passed']))} of 10 traditional checks."),
        (f"முழு ஜாதகச் சோதனைகள்: {good(str(t['clear']) + ' சரி')}, {warn(str(t['caution']) + ' கவனிக்க')}, "
         f"{bad(str(t['concern']) + ' கவலை')}." if ta else
         f"Full chart checks: {good(str(t['clear']) + ' fine')}, {warn(str(t['caution']) + ' to discuss')}, "
         f"{bad(str(t['concern']) + ' concern' + ('s' if t['concern'] != 1 else ''))}."),
    ]
    if not rajju:
        lines.append(bad("ரஜ்ஜு பொருந்தவில்லை") + ": பல குடும்பங்களுக்கு இதுவே முக்கியம்." if ta
                     else bad("Rajju does not match") + ": for many families this alone decides.")
    concerns = [rule_name(c["rule_id"], lang) for c in m["checks"] if c["status"] == "concern"]
    if concerns:
        lines.append(("கவலை தரும் இடங்கள்: " if ta else "Points of concern: ") + ", ".join(bad(x) for x in concerns) + ".")
    lines.append("ஆதாரம் குறைவான சோதனைகள் பேசுவதற்காக மட்டும்; அவை தனியாக முடிவு செய்வதில்லை. இது பாரம்பரிய வாசிப்பு, முன்கணிப்பு அல்ல."
                 if ta else "Checks with thin sources are for discussion and never decide the match alone. "
                            "This is traditional reading, not a prediction.")
    return lines
