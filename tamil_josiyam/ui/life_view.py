"""Life area cards: tap a card to see the reading, the reasons, the active years and the sources.

Every sentence is built from engine/life_reading.py output. Nothing here judges a chart.
"""

from __future__ import annotations

from datetime import datetime

from tamil_josiyam.data.planets import HOUSE_SIGNIFICATIONS
from tamil_josiyam.ui.highlight import esc, hl, points
from tamil_josiyam.ui.i18n import planet_label
from tamil_josiyam.ui.icons import icon

# key: (title en, title ta, covers en, covers ta, icon)
AREA_TEXT = {
    "self": ("You", "நீங்கள்",
             "Body, nature, confidence and how life treats you overall.",
             "உடல், இயல்பு, தன்னம்பிக்கை, வாழ்க்கை பொதுவாக உங்களை நடத்தும் விதம்.", "sun"),
    "money": ("Money and family", "பணமும் குடும்பமும்",
              "Savings, family and speech (house 2); income, gains and helpful friends (house 11).",
              "சேமிப்பு, குடும்பம், பேச்சு (2ஆம் பாவம்); வருமானம், லாபம், உதவும் நண்பர்கள் (11ஆம் பாவம்).", "coins"),
    "courage": ("Courage and siblings", "தைரியமும் உடன்பிறப்பும்",
                "Brothers and sisters, courage, effort, short trips, writing and talking.",
                "சகோதர சகோதரிகள், தைரியம், முயற்சி, சிறு பயணங்கள், எழுத்தும் பேச்சும்.", "compass"),
    "home": ("Home, mother and property", "வீடு, தாய், சொத்து",
             "Mother, house, land, vehicles, peace of mind and early schooling.",
             "தாய், வீடு, நிலம், வாகனம், மன அமைதி, ஆரம்பக் கல்வி.", "home"),
    "children": ("Children and studies", "பிள்ளைகளும் கல்வியும்",
                 "Children, intelligence, higher studies, creativity and past good deeds.",
                 "பிள்ளைகள், புத்தி, உயர் கல்வி, படைப்பாற்றல், பூர்வ புண்ணியம்.", "leaf"),
    "work_health": ("Daily work and health", "அன்றாட வேலையும் உடல்நலமும்",
                    "Day to day work, competition, debts, rivals and health habits. Not medical advice.",
                    "அன்றாட வேலை, போட்டி, கடன், எதிரிகள், உடல்நலப் பழக்கம். மருத்துவ ஆலோசனை அல்ல.", "scale"),
    "marriage": ("Marriage and partner", "திருமணமும் துணையும்",
                 "Husband or wife, married life and business partners.",
                 "கணவன் அல்லது மனைவி, திருமண வாழ்க்கை, தொழில் கூட்டாளிகள்.", "heart"),
    "fortune": ("Luck, father and faith", "பாக்கியம், தந்தை, நம்பிக்கை",
                "Fortune, father and teachers, faith, long journeys and higher learning.",
                "அதிர்ஷ்டம், தந்தை, குரு, நம்பிக்கை, நீண்ட பயணம், உயர் கல்வி.", "star"),
    "career": ("Career", "தொழில்",
               "Work, profession, status and what you are known for.",
               "வேலை, தொழில், பதவி, நீங்கள் அறியப்படும் விதம்.", "briefcase"),
    "abroad": ("Travel, abroad and spending", "பயணம், வெளிநாடு, செலவு",
               "Expenses, foreign lands, long stays away, sleep and spiritual release.",
               "செலவு, வெளிநாடு, நீண்ட காலம் வெளியூர், தூக்கம், ஆன்மிக விடுதலை.", "plane"),
}

VERDICT = {
    "strong": ("Strongly supported", "வலுவான ஆதரவு", "good",
               "Traditionally this part of life has strong support. Results tend to come more easily.",
               "பாரம்பரியப்படி இந்தப் பகுதிக்கு வலுவான ஆதரவு உண்டு. பலன்கள் எளிதாக வரும் போக்கு."),
    "good": ("Supported", "ஆதரவு உண்டு", "good",
             "Mostly supportive. Good results come with ordinary effort.",
             "பெரும்பாலும் ஆதரவு. சாதாரண முயற்சியில் நல்ல பலன்."),
    "mixed": ("Mixed", "கலவை", "warn",
              "Some help and some hurdles. Results come with steady effort.",
              "சில உதவிகள், சில தடைகள். தொடர்ந்த முயற்சியில் பலன் வரும்."),
    "effort": ("Needs patience", "பொறுமை தேவை", "bad",
               "Traditionally a slower area. Results come later and with patience; it does not mean never.",
               "பாரம்பரியப்படி மெதுவான பகுதி. பலன் தாமதமாகவும் பொறுமையுடனும் வரும்; வராது என்று பொருள் அல்ல."),
}

NATURE = {
    "Sun": ("authority, visibility, government work, pride", "அதிகாரம், புகழ், அரசுப் பணி, தன்மானம்"),
    "Moon": ("feelings, care, dealing with the public, ups and downs", "உணர்வு, அக்கறை, மக்கள் தொடர்பு, ஏற்ற இறக்கம்"),
    "Mars": ("energy, courage, land, quick action, quarrels", "ஆற்றல், தைரியம், நிலம், விரைவான செயல், சண்டை"),
    "Mercury": ("intellect, trade, talking, numbers, learning", "புத்தி, வியாபாரம், பேச்சு, கணக்கு, கற்றல்"),
    "Jupiter": ("growth, wisdom, teachers, protection, children", "வளர்ச்சி, ஞானம், ஆசிரியர், பாதுகாப்பு, பிள்ளைகள்"),
    "Venus": ("comfort, beauty, art, love, vehicles", "வசதி, அழகு, கலை, அன்பு, வாகனம்"),
    "Saturn": ("slow and steady work, delay then stability, service", "மெதுவான நிலையான உழைப்பு, தாமதம் பின் நிலைப்பு, சேவை"),
    "Rahu": ("unusual paths, foreign links, big ambition, sudden turns", "வழக்கத்துக்கு மாறான பாதை, வெளிநாட்டுத் தொடர்பு, பெரிய ஆசை, திடீர் திருப்பம்"),
    "Ketu": ("detachment, a spiritual pull, sudden breaks, research", "பற்றின்மை, ஆன்மிக ஈர்ப்பு, திடீர் முறிவு, ஆராய்ச்சி"),
}

WHY = {
    "exalted": ("exalted, its best sign", "உச்சம்"),
    "moolatrikona": ("in its favourite sign", "மூலத்திரிகோணம்"),
    "own": ("in its own sign", "ஆட்சி"),
    "debilitated": ("in its weakest sign", "நீசம்"),
    "combust": ("too close to the Sun", "அஸ்தங்கம், சூரியனுக்கு மிக அருகில்"),
    "enemy_sign": ("in an unfriendly planet's sign", "பகை ராசியில்"),
}

TONE = {1: "good", -1: "bad", 0: "warn"}


def _w(pair, ta):
    return pair[1] if ta else pair[0]


def _pl(names, lang):
    return ", ".join(planet_label(n, lang) for n in names)


def _topic(h, ta):
    t = HOUSE_SIGNIFICATIONS[h]["ta" if ta else "en"]
    return t if ta else t[:1].lower() + t[1:]


def _house(h, ta):
    return f"{h}ஆம் பாவம்" if ta else f"house {h}"


def _in_house(h, ta):
    return f"{h}ஆம் பாவத்தில்" if ta else f"in house {h}"


def factor_text(f: dict, lang: str) -> str:
    ta = lang == "ta"
    c = f["code"]
    lord = planet_label(f.get("lord", ""), lang) if f.get("lord") else ""
    lh = f.get("lord_house")
    why = ", ".join(_w(WHY[w], ta) for w in f.get("why", []))
    ps = _pl(f.get("planets", []), lang)
    one = len(f.get("planets", [])) == 1
    sit, look = ("sits", "looks") if one else ("sit", "look")
    are = "உள்ளது" if one else "உள்ளன"
    see = "பார்க்கிறது" if one else "பார்க்கின்றன"
    if c == "LORD_OWN_HOUSE":
        return (f"இதன் அதிபதி {lord} தன் சொந்த வீட்டிலேயே உள்ளது. இது இந்தப் பகுதியை வலுப்படுத்தும்." if ta else
                f"Its ruler {lord} sits in its own house. That strengthens this area.")
    if c == "LORD_GOOD_SEAT":
        return (f"இதன் அதிபதி {lord} {_in_house(lh, ta)} உள்ளது, இது வலுவான இடம் (1, 4, 5, 7, 9, 10). "
                f"இது இந்தப் பகுதியை {_topic(lh, ta)} உடன் இணைக்கிறது." if ta else
                f"Its ruler {lord} sits in {_house(lh, ta)}, a strong place (1, 4, 5, 7, 9, 10). "
                f"This links it with {_topic(lh, ta)}.")
    if c == "LORD_PLAIN_SEAT":
        return (f"இதன் அதிபதி {lord} {_in_house(lh, ta)} உள்ளது. இது இந்தப் பகுதியை {_topic(lh, ta)} உடன் இணைக்கிறது." if ta else
                f"Its ruler {lord} sits in {_house(lh, ta)}. This links it with {_topic(lh, ta)}.")
    if c == "LORD_DUSTHANA":
        return (f"இதன் அதிபதி {lord} {_in_house(lh, ta)} உள்ளது, கடினமான பாவங்களில் (6, 8, 12) ஒன்று. "
                f"பாரம்பரியப்படி இது இந்தப் பகுதியை மெதுவாக்கும்." if ta else
                f"Its ruler {lord} sits in {_house(lh, ta)}, one of the hard houses (6, 8, 12). "
                f"Traditionally this slows this area down.")
    if c == "LORD_DUSTHANA_RESCUED":
        return (f"இதன் அதிபதி {lord} கடினமான {_in_house(lh, ta)} உள்ளது; ஆனால் {ps} இந்தப் பாவத்தைப் பார்ப்பதால் அது காக்கப்படுகிறது." if ta else
                f"Its ruler {lord} sits in {_house(lh, ta)}, a hard house, but {ps} {look} at this house and {"rescues" if one else "rescue"} it.")
    if c == "LORD_STRONG":
        return (f"அதிபதி {lord} {why}: வலுவான அதிபதி." if ta else f"The ruler {lord} is {why}: a strong ruler.")
    if c == "LORD_WEAK":
        return (f"அதிபதி {lord} பலவீனம் ({why}); அதிக முயற்சி தேவைப்படும்." if ta else
                f"The ruler {lord} is weak ({why}), so it has to work harder.")
    if c == "LAGNA_LORD_HERE":
        return (f"உங்கள் லக்ன அதிபதி {lord} இங்கே உள்ளது. பாரம்பரியப்படி இது இந்தப் பகுதியைச் செழிக்க வைக்கும்." if ta else
                f"Your rising sign's ruler, {lord}, sits here. Traditionally that makes this area prosper.")
    if c == "SOFT_IN":
        return (f"{ps} இந்தப் பாவத்தில் {are}. மென்மையான கிரகங்கள் இந்தப் பகுதிக்கு உதவும்." if ta else
                f"{ps} {sit} in this house. Gentle planets help this area.")
    if c == "HARD_IN":
        return (f"{ps} இந்தப் பாவத்தில் {are}. கடின கிரகங்கள் இங்கே அழுத்தம் தரும்." if ta else
                f"{ps} {sit} in this house. Hard planets bring pressure here.")
    if c == "OCCUPANTS_DISPUTED":
        return (f"{ps} இந்தப் பாவத்தில் {are}. 6, 8, 12 பாவங்களுக்கு இதைப் பழைய நூல்கள் இரண்டு விதமாகப் படிக்கின்றன; அதனால் கணக்கில் எடுக்கவில்லை." if ta else
                f"{ps} {sit} in this house. For houses 6, 8 and 12 the old texts read this two ways, so it is not counted.")
    if c == "SOFT_ASPECT":
        return (f"{ps} இந்தப் பாவத்தைப் {see}. மென்மையான கிரகத்தின் பார்வை உதவும்." if ta else
                f"{ps} {look} at this house. A gentle planet's look helps.")
    if c == "HARD_ASPECT":
        return (f"{ps} இந்தப் பாவத்தைப் {see}. கடின கிரகத்தின் பார்வை அழுத்தம் தரும்." if ta else
                f"{ps} {look} at this house. A hard planet's look adds pressure.")
    if c in ("KARAKA_STRONG", "KARAKA_WEAK"):
        k = planet_label(f["planet"], lang)
        if c == "KARAKA_STRONG":
            return (f"இந்தப் பகுதியின் இயற்கைக் காரகன் {k} வலுவாக உள்ளது ({why})." if ta else
                    f"{k}, the natural signifier of this area, is strong ({why}).")
        return (f"இந்தப் பகுதியின் இயற்கைக் காரகன் {k} பலவீனமாக உள்ளது ({why})." if ta else
                f"{k}, the natural signifier of this area, is weak ({why}).")
    return c


def _day(d: datetime, ta: bool) -> str:
    return d.strftime("%m.%Y") if ta else d.strftime("%b %Y")


def window_text(w: dict, lang: str) -> str:
    ta = lang == "ta"
    md = planet_label(w["md"], lang)
    span = f"{_day(w['start'], ta)} {'முதல்' if ta else 'to'} {_day(w['end'], ta)}{' வரை' if ta else ''}"
    if w["level"] == 1:
        body = f"{md} மகாதிசை" if ta else f"{md} main period"
    else:
        ad = planet_label(w["ad"], lang)
        body = f"{md} திசையில் {ad} புக்தி" if ta else f"{ad} sub period inside the {md} period"
    return f"{span}: {body}"


_STEPS = {"effort": 1, "mixed": 2, "good": 3, "strong": 4}


def card(a: dict, lang: str, open_: bool = False, title_suffix: str = "") -> str:
    ta = lang == "ta"
    t_en, t_ta, c_en, c_ta, ic = AREA_TEXT[a["key"]]
    v = VERDICT[a["verdict"]]
    title = (t_ta if ta else t_en) + title_suffix
    houses = ", ".join(str(h) for h in a["houses"])

    # the reasons, grouped per house when an area has two houses
    reasons = []
    for f in a["factors"]:
        text = hl(factor_text(f, lang))
        if len(a["houses"]) > 1:
            text = f'<span class="hl-h">{esc(_house(f["house"], ta))}</span>: ' + text
        reasons.append((text, TONE[f["sign"]]))

    # what the planets involved bring
    involved = list(dict.fromkeys(a["planets"]["lords"] + a["planets"]["occupants"]))
    brings = [hl(f"{planet_label(p, lang)}: {_w(NATURE[p], ta)}") for p in involved]

    # timing
    now_txt = "இப்போது" if ta else "now"
    windows = [w for w in a["timing"] if w["level"] == 1 or not any(
        x["level"] == 1 and x["md"] == w["md"] for x in a["timing"])][:5]
    when = [(hl(window_text(w, lang)) + (f' <span class="now">{now_txt}</span>' if w["active"] else ""),
             "good" if w["active"] else "") for w in windows]
    if not when:
        when = [(esc("அடுத்த 15 ஆண்டுகளில் இந்தக் கிரகங்களின் காலம் இல்லை." if ta else
                     "None of these planets' periods fall in the next 15 years."), "warn")]

    female = ""
    if a.get("female_jupiter"):
        female = ("<p class='ac-note'>" + esc("பெண் ஜாதகத்தில் குரு கணவனுக்கான காரகனாகவும் பாரம்பரியமாகப் பார்க்கப்படுகிறது; அதுவும் சேர்க்கப்பட்டுள்ளது." if ta else
                  "In a woman's chart Jupiter is also read as the husband's signifier, by tradition; it is included.") + "</p>")
    sub = lambda s: f'<div class="ac-sub">{esc(s)}</div>'
    why_fold = (
        f'<details class="why"><summary>{esc("ஏன், எந்த ஆதாரம்" if ta else "Why, and the sources")}</summary>'
        + points([
            esc("பாவ பலன் விதிகள்: பலதீபிகை (மந்திரேஸ்வரர்) அத்தியாயம் 15, ஸ்லோகம் 1, 3, 5, 9, 18, 25. பார்வை: பிருஹத் பராசர ஹோரா சாஸ்திரம்." if ta else
                "House rules: Phaladeepika (Mantreswara) chapter 15, verses 1, 3, 5, 9, 18 and 25. Aspects: Brihat Parashara Hora Shastra."),
            esc("காலம்: ஒரு கிரகம் தன் திசையில் தான் ஆளும் பாவத்தின் பலனைத் தரும் (பலதீபிகை 15.11). இங்கு இருக்கும் கிரகங்களும் காரகனும் சேர்க்கப்பட்டுள்ளன." if ta else
                "Timing: a planet gives the results of the houses it rules in its own period (Phaladeepika 15.11). Planets in the house and the signifier are included too."),
            esc("நம்பகத்தன்மை: நடுத்தரம். இது பாரம்பரிய வாசிப்பு, முன்கணிப்போ ஆலோசனையோ அல்ல. 8ஆம் பாவம் (ஆயுள்) வேண்டுமென்றே படிக்கப்படவில்லை." if ta else
                "Confidence: medium. This is a traditional reading, not a prediction or advice. House 8 (length of life) is deliberately not read."),
        ]) + "</details>")
    steps = _STEPS[a["verdict"]]
    pips = "".join(f'<i class="{"on" if k < steps else ""}"></i>' for k in range(4))
    return (
        f'<details class="acard v-{a["verdict"]}"{" open" if open_ else ""}>'
        f'<summary><span class="ac-ic">{icon(ic, 22)}</span>'
        f'<span class="ac-t"><b>{esc(title)}</b><small>{esc(c_ta if ta else c_en)}</small></span>'
        f'<span class="ac-v"><span class="ac-word">{esc(_w(v[:2], ta))}</span>'
        f'<span class="pips" aria-hidden="true">{pips}</span></span>'
        f'<span class="ac-btn" aria-hidden="true"></span>'
        f'</summary><div class="ac-body">'
        f'<p class="ac-lead">{esc(_w(v[3:], ta))}</p>'
        f'<p class="ac-houses">{esc(("பாவம் " if ta else "House ") + houses)}</p>'
        + sub("இதைக் காட்டும் காரணங்கள்" if ta else "What the chart shows") + points(reasons)
        + sub("இங்கே தொடர்புடைய கிரகங்கள் தரும் தன்மை" if ta else "What the planets involved bring") + points(brings)
        + sub("எப்போது இது செயல்படும்" if ta else "When this area comes alive") + points(when)
        + female + why_fold + "</div></details>"
    )


def render_areas(areas: list[dict], lang: str) -> str:
    return '<div class="areas">' + "".join(card(a, lang) for a in areas) + "</div>"


def overlap(a: dict, b: dict) -> list[dict]:
    """Stretches of time when both people's marriage periods run together."""
    since = max(a["timing_from"], b["timing_from"])
    pairs = [(x, y) for x in a["timing"] for y in b["timing"]]
    # two long main periods overlapping says little; prefer stretches where a sub period is involved
    fine = [(x, y) for x, y in pairs if 2 in (x["level"], y["level"])]
    out = []
    for x, y in fine or pairs:
        s, e = max(x["start"], y["start"], since), min(x["end"], y["end"])
        if (e - s).days >= 60:
            out.append({"start": s, "end": e, "bride": x, "groom": y})
    out.sort(key=lambda o: o["start"])
    merged = []
    for o in out:
        if merged and o["start"] <= merged[-1]["end"]:
            merged[-1]["end"] = max(merged[-1]["end"], o["end"])
        else:
            merged.append(dict(o))
    return merged[:6]


def overlap_points(items: list[dict], lang: str) -> str:
    ta = lang == "ta"
    if not items:
        return points([(esc("அடுத்த 15 ஆண்டுகளில் இருவரின் திருமணக் காலங்களும் ஒன்றாக வரவில்லை." if ta else
                            "In the next 15 years the two marriage periods do not run together."), "warn")])
    rows = []
    for o in items:
        span = f"{_day(o['start'], ta)} {'முதல்' if ta else 'to'} {_day(o['end'], ta)}{' வரை' if ta else ''}"
        rows.append((hl(f"{span}: " + (f"மணமகள் {window_text(o['bride'], lang).split(': ', 1)[1]}; "
                                       f"மணமகன் {window_text(o['groom'], lang).split(': ', 1)[1]}" if ta else
                                       f"bride in {window_text(o['bride'], lang).split(': ', 1)[1]}; "
                                       f"groom in {window_text(o['groom'], lang).split(': ', 1)[1]}")), "good"))
    return points(rows)
