"""Plain-language portrait stitched only from engine facts.

No new longitudes, scores, or dates. Traditional reading, not science.
"""

from __future__ import annotations

from tamil_josiyam.data.nakshatras import NAKSHATRA_BY_EN
from tamil_josiyam.data.planets import HOUSE_SIGNIFICATIONS, PLANETS
from tamil_josiyam.data.rasis import RASI_BY_EN
from tamil_josiyam.data.rule_names import rule_name
from tamil_josiyam.data.rules_catalog import RULES
from tamil_josiyam.data.glossary import EASY
from tamil_josiyam.engine.dignity import dignity_of
from tamil_josiyam.engine.pipeline import functional_nature

_RASI_FEEL = {
    "Aries": ("direct and energetic", "நேரடியும் உற்சாகமும்"),
    "Taurus": ("steady and comfort loving", "நிலையும் வசதியும் விரும்பும்"),
    "Gemini": ("curious and talkative", "ஆர்வமும் பேச்சும் நிறைந்த"),
    "Cancer": ("caring and home centred", "அக்கறையும் வீட்டு உணர்வும்"),
    "Leo": ("warm and proud of your work", "அன்பும் பெருமையும்"),
    "Virgo": ("careful and detail minded", "கவனமும் நுணுக்கமும்"),
    "Libra": ("fair minded and partnership oriented", "நடுநிலையும் துணை நாட்டமும்"),
    "Scorpio": ("intense and private", "தீவிரமும் தனிமையும்"),
    "Sagittarius": ("hopeful and meaning seeking", "நம்பிக்கையும் பொருள் தேடலும்"),
    "Capricorn": ("responsible and goal driven", "பொறுப்பும் இலக்கு நாட்டமும்"),
    "Aquarius": ("independent and idea driven", "சுதந்திரமும் சிந்தனையும்"),
    "Pisces": ("sensitive and imaginative", "உணர்வும் கற்பனையும்"),
}

_GANA_FEEL = {
    "Deva": ("gentler and more idealistic", "மென்மையும் இலட்சியமும்"),
    "Manushya": ("practical and people focused", "நடைமுறையும் மக்கள் நாட்டமும்"),
    "Rakshasa": ("intense and likes to do things your own way", "தீவிரமும் சுய வழியும்"),
}

_NATURE_FEEL = {
    "light": ("quick to start, light on your feet", "விரைவாகத் தொடங்கும் இயல்பு"),
    "soft": ("gentle and artistic in taste", "மென்மையும் கலை நாட்டமும்"),
    "fixed": ("likes stability and finishing what you start", "நிலையும் முடித்தலும்"),
    "movable": ("restless, likes change and travel of mind", "மாற்றமும் பயண மனமும்"),
    "sharp": ("piercing, competitive, does not sugar coat", "கூர்மையும் போட்டியும்"),
    "mixed": ("a blend of push and pause", "தள்ளலும் நில்லும் கலந்தது"),
    "dreadful": ("serious when it counts; not a light topic", "முக்கியமான விஷயத்தில் தீவிரம்"),
}

_GANA_TA = {"Deva": "தேவ", "Manushya": "மனுஷ", "Rakshasa": "ராட்சச"}
_NATURE_TA = {"light": "லகு", "soft": "மிருது", "fixed": "ஸ்திரம்", "movable": "சரம்",
              "sharp": "தீக்ஷ்ணம்", "mixed": "மிச்ரம்", "dreadful": "உக்ரம்"}

_DIG_FEEL = {
    "exalted": ("especially comfortable here", "இங்கே மிகவும் வசதி"),
    "moolatrikona": ("in a strong home base", "வலுவான சொந்த இடம்"),
    "own": ("at home in this sign", "இந்த ராசியில் வீட்டில் இருப்பது போல்"),
    "debilitated": ("has to work harder than usual", "வழக்கத்தைவிட கடினம்"),
    "neutral": ("in an ordinary seat", "சாதாரண இருக்கை"),
    "node": ("a shadow point, not a physical planet", "நிழல் புள்ளி; கிரகம் அல்ல"),
}

_EASY_KARAKA = {
    "Sun": ("being seen, duty, father figures, leading", "காட்சி, கடமை, தந்தைப் பாத்திரம்"),
    "Moon": ("feelings, home, mother figures, the public mood", "உணர்வு, வீடு, தாய் பாத்திரம்"),
    "Mars": ("courage, drive, land, getting things done", "தைரியம், உந்துதல், நிலம்"),
    "Mercury": ("talk, study, trade, clever work", "பேச்சு, படிப்பு, வியாபாரம்"),
    "Jupiter": ("teachers, faith, children, good counsel", "குரு, நம்பிக்கை, பிள்ளைகள்"),
    "Venus": ("love, art, beauty, comfort, vehicles", "காதல், கலை, அழகு, வசதி"),
    "Saturn": ("patience, duty, delay, long effort, elders", "பொறுமை, கடமை, தாமதம்"),
    "Rahu": ("the unusual, foreign, ambition that breaks the mould", "அசாதாரணம், வெளிநாடு"),
    "Ketu": ("letting go, research, spiritual or technical focus", "விடுதல், ஆய்வு, ஆன்மீகம்"),
}


def _pl(name: str, lang: str) -> str:
    rec = PLANETS.get(name)
    if not rec:
        return name
    return rec["tamil"] if lang == "ta" else name


def _rs(en: str, lang: str) -> str:
    rec = RASI_BY_EN.get(en)
    if not rec:
        return en
    return rec["tamil"] if lang == "ta" else en


def _nk(en: str, lang: str) -> str:
    rec = NAKSHATRA_BY_EN.get(en)
    if not rec:
        return en
    return rec["tamil"] if lang == "ta" else en


def _feel(table: dict, key: str, lang: str) -> str:
    pair = table.get(key)
    if not pair:
        return key
    return pair[1] if lang == "ta" else pair[0]


def _house_topic(h: int, lang: str) -> str:
    rec = HOUSE_SIGNIFICATIONS.get(h) or {"en": f"house {h}", "ta": f"பாவம் {h}"}
    if lang == "ta":
        return rec["ta"]
    return rec["en"][:1].lower() + rec["en"][1:]  # used mid sentence


def _day(value, lang: str) -> str:
    from datetime import datetime
    try:
        d = datetime.fromisoformat(str(value)[:19])
    except ValueError:
        return str(value)[:10]
    return d.strftime("%d.%m.%Y") if lang == "ta" else f"{d.day} {d:%b %Y}"


def _planet_by(chart: dict, name: str) -> dict:
    return next(p for p in chart["planets"] if p["planet"] == name)


def _dignity(p: dict) -> str:
    if p["planet"] in {"Rahu", "Ketu"}:
        return "node"
    return dignity_of(p["planet"], p["rasi"], p["degree_in_sign"])


def _strong(dig: str, house: int) -> bool:
    return dig in {"exalted", "own", "moolatrikona"}


def _hard(dig: str, house: int) -> bool:
    return dig == "debilitated" or house in {6, 8, 12}


def _born(person: dict) -> tuple[str, str]:
    from datetime import datetime
    try:
        dt = datetime.fromisoformat(str(person.get("dt_local")))
    except ValueError:
        return str(person.get("dt_local") or ""), ""
    return dt.strftime("%d %b %Y").lstrip("0"), dt.strftime("%I:%M %p").lstrip("0")


def _who_en(person: dict) -> str:
    day, tm = _born(person)
    place = person.get("place") or "the given place"
    name = (person.get("name") or "").strip()
    who = f"This reading is for {name}" if name and name.lower() != "you" else "This reading is for you"
    return f"{who}, born on {day} at {tm} in {place}"


def _who_ta(person: dict) -> str:
    from datetime import datetime
    try:
        dt = datetime.fromisoformat(str(person.get("dt_local")))
        when = dt.strftime("%d.%m.%Y, %H:%M")
    except ValueError:
        when = str(person.get("dt_local") or "")
    name = (person.get("name") or "").strip()
    who = f"{name} அவர்களின்" if name and name not in ("You", "நீங்கள்") else "உங்கள்"
    place = (person.get("place") or "").strip()
    return f"{who} ஜாதகம்: {place + ', ' if place else ''}{when}"


def build_portrait(report: dict, lang: str = "en") -> dict:
    """Return titled sections + one copy paste plain_text block."""
    ta = lang == "ta"
    ch = report["chart"]
    person = ch["person"]
    name = person.get("name") or ("நீங்கள்" if ta else "You")
    lagna = ch["lagna"]["rasi"]
    moon_r = ch["moon_rasi"]
    moon_n = ch["moon_nakshatra"]
    pada = ch["moon_pada"]
    nak = NAKSHATRA_BY_EN[moon_n]
    sun = _planet_by(ch, "Sun")
    moon = _planet_by(ch, "Moon")
    lagna_lord = next(r["lord"] for r in ch["lords"] if r["house"] == 1)
    ll = _planet_by(ch, lagna_lord)
    ll_dig = _dignity(ll)

    who = []
    if ta:
        who.append(
            f"{_who_ta(person)}. இது பாரம்பரிய வாசிப்பு; அறிவியல் முன்கணிப்பு அல்ல."
        )
        who.append(
            f"உங்கள் வெளித் தோற்றம் (லக்னம் / Lagna) {_rs(lagna, lang)}. "
            f"அந்த ராசி { _feel(_RASI_FEEL, lagna, lang) } நபராகக் காட்டும்."
        )
        who.append(
            f"உங்கள் மனம் (சந்திரன் / Moon) {_rs(moon_r, lang)}-இல், "
            f"பிறப்பு நட்சத்திரம் {_nk(moon_n, lang)} பாதம் {pada}. "
            f"கணம் {_GANA_TA.get(nak['gana'], nak['gana'])}: {_feel(_GANA_FEEL, nak['gana'], lang)}. "
            f"நட்சத்திர இயல்பு ({_NATURE_TA.get(nak['nature'], nak['nature'])}): {_feel(_NATURE_FEEL, nak['nature'], lang)}."
        )
        who.append(
            f"உள் உந்துதல் (சூரியன் / Sun) {_rs(sun['rasi'], lang)}, "
            f"{sun['house_whole_sign']}ஆம் பாவத்தில் ({_house_topic(sun['house_whole_sign'], lang)})."
        )
    else:
        who.append(
            f"{_who_en(person)}. It is a traditional reading of the "
            f"calculated chart, not a medical, legal or scientific prediction."
        )
        who.append(
            f"How you come across (Lagna, the rising sign) is {_rs(lagna, lang)}. "
            f"That sign is usually read as {_feel(_RASI_FEEL, lagna, lang)}."
        )
        who.append(
            f"Your mind and mood (Moon) sit in {_rs(moon_r, lang)}. "
            f"Your birth star is {_nk(moon_n, lang)}, quarter (pada) {pada}. "
            f"Gana {nak['gana']} means the mind is often {_feel(_GANA_FEEL, nak['gana'], lang)}. "
            f"The star's nature is “{nak['nature']}”, traditionally read as: {_feel(_NATURE_FEEL, nak['nature'], lang)}."
        )
        who.append(
            f"Your inner drive (Sun) is in {_rs(sun['rasi'], lang)}, "
            f"in the life area of house {sun['house_whole_sign']} "
            f"({_house_topic(sun['house_whole_sign'], lang)})."
        )

    personality = []
    if ta:
        personality.append(
            f"லக்ன அதிபதி {_pl(lagna_lord, lang)} {ll['house_whole_sign']}ஆம் பாவத்தில் "
            f"({_house_topic(ll['house_whole_sign'], lang)}). "
            f"அந்த இடம் தான் ‘நான் யார்’ என்பதை வெளிப்படுத்தும் வழி. "
            f"கிரக நிலை: {_feel(_DIG_FEEL, ll_dig, lang)}."
        )
        personality.append(
            f"சந்திரன் {_feel(_DIG_FEEL, _dignity(moon), lang)}. "
            f"மனநிலை வீடு/உணர்வு வழியாக {_house_topic(moon['house_whole_sign'], lang)} பகுதியில் நிற்கிறது."
        )
    else:
        personality.append(
            f"The ruler of your rising sign is {_pl(lagna_lord, lang)}, sitting in house "
            f"{ll['house_whole_sign']} ({_house_topic(ll['house_whole_sign'], lang)}). "
            f"That is the usual ‘how I show myself’ channel. "
            f"Here that planet is {_feel(_DIG_FEEL, ll_dig, lang)}."
        )
        personality.append(
            f"The Moon is {_feel(_DIG_FEEL, _dignity(moon), lang)}. "
            f"Feelings show up most in: {_house_topic(moon['house_whole_sign'], lang)}."
        )

    likes, caution = [], []
    lagna_sign = lagna
    for p in ch["planets"]:
        dig = _dignity(p)
        house = p["house_whole_sign"]
        easy = _feel(_EASY_KARAKA, p["planet"], lang)
        fun = functional_nature(lagna_sign, p["planet"])
        if _strong(dig, house) and p["planet"] not in {"Rahu", "Ketu"}:
            if ta:
                likes.append(
                    f"{_pl(p['planet'], lang)} வலுவாக ({_feel(_DIG_FEEL, dig, lang)}, "
                    f"{house}ஆம் பாவம்). இது {easy} பக்கம் இழுக்கும்."
                )
            else:
                likes.append(
                    f"{_pl(p['planet'], lang)} is in a helpful seat "
                    f"({_feel(_DIG_FEEL, dig, lang)}, house {house}). "
                    f"Traditional practice says you lean toward {easy}."
                )
        if _hard(dig, house):
            hard_house = house in {6, 8, 12}
            if ta:
                why = []
                if dig == "debilitated":
                    why.append("நீச ராசியில் உள்ளது")
                if hard_house:
                    why.append(f"{house}ஆம் பாவத்தில் ({_house_topic(house, lang)}) உள்ளது; "
                               f"இது கடினமான 6, 8, 12 பாவங்களில் ஒன்று")
                if _strong(dig, house):
                    why.append(f"ராசி மட்டும் அதற்கு ஏற்றது ({_feel(_DIG_FEEL, dig, lang)})")
                caution.append(f"{_pl(p['planet'], lang)} {'; '.join(why)}. இது தீர்ப்பு அல்ல; "
                               f"கவனம் தேவைப்படும் தலைப்பு.")
            else:
                why = []
                if dig == "debilitated":
                    why.append("is in its weakest sign (debilitated)")
                if hard_house:
                    why.append(f"sits in house {house} ({_house_topic(house, lang)}), "
                               f"one of the three harder houses (6, 8 and 12)")
                note = f", though its sign suits it ({_feel(_DIG_FEEL, dig, lang)})" if _strong(dig, house) else ""
                caution.append(f"{_pl(p['planet'], lang)} {' and '.join(why)}{note}. "
                               f"That is not a verdict against you. It is a topic that needs more care.")
        if fun == "functional_benefic" and p["planet"] not in {"Rahu", "Ketu"}:
            if ta:
                likes.append(
                    f"{_pl(p['planet'], lang)} இந்த லக்னத்தில் உதவும் கிரகம் (functional benefic)."
                )
            else:
                likes.append(
                    f"{_pl(p['planet'], lang)} is a helper planet for this rising sign "
                    f"(called a functional benefic)."
                )

    life = []
    focus_houses = (1, 2, 4, 5, 7, 10, 11)
    for row in ch["lords"]:
        if row["house"] not in focus_houses:
            continue
        lord_p = _planet_by(ch, row["lord"])
        dig = _dignity(lord_p)
        if ta:
            life.append(
                f"{row['house']}ஆம் பாவம்: {_house_topic(row['house'], lang)}. "
                f"அதிபதி {_pl(row['lord'], lang)} {row['lord_house']}ஆம் பாவத்தில் "
                f"({_feel(_DIG_FEEL, dig, lang)})."
            )
        else:
            life.append(
                f"House {row['house']} is about {_house_topic(row['house'], lang)}. "
                f"Its ruler {_pl(row['lord'], lang)} sits in house {row['lord_house']} "
                f"and is {_feel(_DIG_FEEL, dig, lang)}."
            )

    now = []
    dasa_cur = report.get("dasa_current") or []
    if dasa_cur:
        md = next((r for r in dasa_cur if r.get("level") == 1), dasa_cur[0])
        ad = next((r for r in dasa_cur if r.get("level") == 2), None)
        easy = _feel(_EASY_KARAKA, md["lord"], lang)
        if ta:
            now.append(
                f"இப்போதைய பெரிய காலம் (மகாதிசை / mahadasha) {_pl(md['lord'], lang)} "
                f"{_day(md['start'], lang)} முதல் {_day(md['end'], lang)} வரை. "
                f"இந்த நேரம் பாரம்பரியத்தில் {easy} வழியாகப் படிக்கப்படும்."
            )
            if ad:
                now.append(
                    f"உள்ளே நடக்கும் சிறிய காலம் (புக்தி / antardasha) {_pl(ad['lord'], lang)} "
                    f"{_day(ad['start'], lang)} முதல் {_day(ad['end'], lang)} வரை."
                )
        else:
            now.append(
                f"The current long chapter of life (mahadasha) is {_pl(md['lord'], lang)}, "
                f"from {_day(md['start'], lang)} to {_day(md['end'], lang)}. "
                f"Traditional timing reads this period through {easy}."
            )
            if ad:
                now.append(
                    f"Inside it, the shorter chapter (antardasha / bhukti) is "
                    f"{_pl(ad['lord'], lang)}, from {_day(ad['start'], lang)} to {_day(ad['end'], lang)}."
                )

    goc = report.get("gochara") or {}
    sade = (goc.get("sade_sati") or {})
    if sade.get("active"):
        if ta:
            now.append(
                f"ஏழரை சனி இப்போது சுட்டிக்காட்டப்படுகிறது (கட்டம்: {sade.get('phase')}). "
                f"இது சனி பிறப்புச் சந்திரனுக்கு 12/1/2-இல் இருப்பது. கடினமான ஆண்டுகள் என்று "
                f"சொல்வது வழக்கம்; இது தண்டனை அல்ல."
            )
        else:
            now.append(
                f"Sade Sati (Ezharai Sani) is marked active now (phase {sade.get('phase')}). "
                f"That only means transit Saturn is in the 12th, 1st or 2nd sign from your Moon. "
                f"It is a heavy traditional chapter, not a punishment."
            )
    elif goc:
        if ta:
            now.append("ஏழரை சனி இந்தக் கணக்கில் இப்போது சுறுசுறுப்பாக இல்லை.")
        else:
            now.append("Sade Sati is not marked active in this calculation.")

    highlights = []
    for y in report.get("yogas") or []:
        if not y.get("fired") or y.get("cancelled"):
            continue
        rule = RULES.get(y["rule_id"])
        easy = EASY.get(y["rule_id"])
        tell = (easy[1] if ta else easy[0]) if easy else (rule.interpretation if rule else "")
        name = rule_name(y["rule_id"], lang)
        highlights.append(tell if tell.startswith(name) else f"{name}: {tell}")
    if not highlights:
        highlights.append(
            "இந்தக் கணக்கில் பெரிய யோகக் கொடிகள் சுறுசுறுப்பாக இல்லை."
            if ta else
            "No major named yogas are marked as active in this calculation."
        )

    cautions = []
    che = report["doshas"]["chevvai"]
    if che.get("active"):
        cautions.append(
            f"செவ்வாய் தோஷம் சுறுசுறுப்பு (செவ்வாய் {che.get('mars_house')}ஆம் பாவம்). பள்ளிகள் மாறுபடும்."
            if ta else
            f"Chevvai / Mangal dosha is marked active (Mars in house {che.get('mars_house')}). Schools disagree; this is a matching screen, not a character stain."
        )
    elif che.get("cancelled"):
        cautions.append(
            "செவ்வாய் ஒரு திருமண உணர்திறன் பாவத்தில் இருக்கிறது, ஆனால் இந்த இயந்திரம் ரத்து விதிகளால் அதைச் செயலற்றதாகக் காட்டுகிறது."
            if ta else
            "Mars sits in a marriage sensitive house, but this engine’s cancellation rules mark Chevvai as not active."
        )
    kala = report["doshas"]["kalasarpa"]
    if kala.get("complete"):
        cautions.append(
            f"காலசர்ப்பம் முழுமை (வகை {kala.get('type')}). இது பிற்காலப் பழக்கம்; செவ்வியல் நூலில் பெயரிடப்பட்ட தோஷம் அல்ல."
            if ta else
            f"Kaal Sarpa is complete (type {kala.get('type')}). It is post-classical; not a named dosha in the oldest books."
        )
    if not cautions:
        cautions.append(
            "செவ்வாய் தோஷம் செயலில் இல்லை; காலசர்ப்பம் முழுமை அல்ல."
            if ta else
            "Chevvai is not active; Kaal Sarpa is not complete."
        )

    d9 = (report.get("vargas") or {}).get("D9") or {}
    if d9.get("lagna"):
        if ta:
            life.append(
                f"நவாம்சம் (D9) லக்னம் {_rs(d9['lagna'], lang)}, திருமணம்/உள்ளார்ந்த பலம் பற்றிய இரண்டாம் வரைபடம்; வேறு பிறப்பு நேரம் அல்ல."
            )
        else:
            life.append(
                f"The ninth division chart (Navamsa / D9) rises in {_rs(d9['lagna'], lang)}. "
                f"It is read with marriage and inner strength. It is not a second birth time."
            )

    headings = {
        "who": ("Who this chart is about", "இந்த ஜாதகம் யாருடையது"),
        "personality": ("Personality and mind", "ஆளுமையும் மனமும்"),
        "life": ("Life areas in plain words", "வாழ்க்கைப் பகுதிகள் எளிய சொல்லில்"),
        "likes": ("What this chart leans toward", "இந்த ஜாதகம் எதை நோக்கி இழுக்கிறது"),
        "caution": ("What asks for extra care", "கூடுதல் கவனம் தேவை"),
        "now": ("The period you are in", "நீங்கள் இருக்கும் காலம்"),
        "highlights": ("Good combinations found (yogas)", "காணப்பட்ட நல்ல யோகங்கள்"),
        "cautions": ("Matching / dosha screens", "பொருத்தம் / தோஷச் சல்லடை"),
    }

    sections = [
        ("who", who),
        ("personality", personality),
        ("life", life),
        ("likes", likes[:8] or (
            ["வலுவான கிரகக் கொடிகள் குறைவு: சாதாரண இருக்கைகள் அதிகம்."] if ta
            else ["Few planets sit in classic ‘strong’ seats; most are ordinary placements."]
        )),
        ("caution", caution[:8] or (
            ["சிரம இருக்கைகள் குறிப்பிடத்தக்க அளவில் இல்லை."] if ta
            else ["No especially hard planet seats stood out in this pass."]
        )),
        ("now", now),
        ("highlights", highlights[:8]),
        ("cautions", cautions),
    ]

    blocks = []
    out_sections = []
    for key, paras in sections:
        title = headings[key][1] if ta else headings[key][0]
        out_sections.append({"id": key, "title": title, "paragraphs": paras})
        blocks.append(f"## {title}")
        blocks.extend(paras)
        blocks.append("")

    footer = (
        "இவை கணிக்கப்பட்ட நிலைகளின் எளிய சொற்கள். புதிய தீர்க்கங்களோ நாடி ஓலையோ இல்லை."
        if ta else
        "These sentences only restate the calculated chart in everyday words. "
        "They do not invent new positions or a Nadi palm leaf."
    )
    blocks.append(footer)

    return {
        "name": name,
        "sections": out_sections,
        "footer": footer,
        "plain_text": "\n".join(blocks).strip(),
    }
