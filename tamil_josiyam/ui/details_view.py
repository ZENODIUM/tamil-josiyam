"""Every detail of a chart in plain tables, and the same rows side by side for two people.

Nothing new is computed here except house aspects (BPHS graha drishti, engine/dignity.py);
everything else is read from the report built by engine/pipeline.py.
"""

from __future__ import annotations

from datetime import datetime

from tamil_josiyam.data.nakshatras import NAKSHATRA_BY_EN
from tamil_josiyam.data.planets import PLANET_ORDER
from tamil_josiyam.data.rasis import RASIS
from tamil_josiyam.data.tamil_calendar import KARANA_TAMIL, YOGA_TAMIL
from tamil_josiyam.engine.dignity import parashari_aspects
from tamil_josiyam.ui.highlight import esc
from tamil_josiyam.ui.i18n import nak_label, planet_label, rasi_label
from tamil_josiyam.ui.art import planet_badge
from tamil_josiyam.ui.icons import icon
from tamil_josiyam.ui.meanings import house_meanings, pair_notes, planet_meanings, row_meanings, short
from tamil_josiyam.ui.pictures import animal, element_icon, sign_glyph

_SIGNS = [r["en"] for r in RASIS]
_RASI = {r["en"]: r for r in RASIS}

GANA = {"Deva": ("Deva (divine)", "தேவ கணம்"), "Manushya": ("Manushya (human)", "மனித கணம்"),
        "Rakshasa": ("Rakshasa (fierce)", "ராட்சச கணம்")}
NADI = {"Adi": ("Adi (first)", "ஆதி நாடி"), "Madhya": ("Madhya (middle)", "மத்திய நாடி"), "Antya": ("Antya (last)", "அந்திய நாடி")}
RAJJU = {"Siro": ("Siro (head)", "சிரசு ரஜ்ஜு (தலை)"), "Kantha": ("Kantha (neck)", "கண்ட ரஜ்ஜு (கழுத்து)"),
         "Udara": ("Udara (stomach)", "உதர ரஜ்ஜு (வயிறு)"), "Kati": ("Kati (waist)", "கடி ரஜ்ஜு (இடுப்பு)"),
         "Pada": ("Pada (feet)", "பாத ரஜ்ஜு")}
GUNA = {"Sattva": ("Sattva (calm, pure)", "சத்வம்"), "Rajas": ("Rajas (active)", "ரஜஸ்"), "Tamas": ("Tamas (heavy)", "தமஸ்")}
NATURE = {"light": ("light", "லகு"), "soft": ("soft", "மிருது"), "fixed": ("fixed", "ஸ்திரம்"), "movable": ("movable", "சரம்"),
          "sharp": ("sharp", "தீக்ஷ்ணம்"), "mixed": ("mixed", "மிச்ரம்"), "dreadful": ("fierce", "உக்ரம்")}
ELEMENT = {"fire": ("fire", "நெருப்பு"), "earth": ("earth", "நிலம்"), "air": ("air", "காற்று"), "water": ("water", "நீர்")}
YONI = {"Horse": "குதிரை", "Elephant": "யானை", "Goat": "ஆடு", "Serpent": "பாம்பு", "Dog": "நாய்", "Cat": "பூனை",
        "Rat": "எலி", "Cow": "பசு", "Buffalo": "எருமை", "Tiger": "புலி", "Deer": "மான்", "Monkey": "குரங்கு",
        "Mongoose": "கீரி", "Lion": "சிங்கம்"}
DEITY_TA = {
    "Ashwini Kumaras": "அஸ்வினி குமாரர்கள்", "Yama": "எமன்", "Agni": "அக்னி", "Prajapati/Brahma": "பிரம்மா",
    "Soma": "சோமன்", "Rudra": "ருத்திரன்", "Aditi": "அதிதி", "Brihaspati": "பிருகஸ்பதி", "Nagas": "நாகர்கள்",
    "Pitris": "பித்ருக்கள்", "Bhaga": "பகன்", "Aryaman": "அர்யமான்", "Savitar": "சவிதா",
    "Tvashtar/Vishwakarma": "விஸ்வகர்மா", "Vayu": "வாயு", "Indra-Agni": "இந்திராக்னி", "Mitra": "மித்திரன்",
    "Indra": "இந்திரன்", "Nirriti": "நிருதி", "Apas": "அப்பு (நீர்)", "Vishvedevas": "விஸ்வேதேவர்கள்",
    "Vishnu": "விஷ்ணு", "Vasus": "வசுக்கள்", "Varuna": "வருணன்", "Aja Ekapada": "அஜ ஏகபாதன்",
    "Ahirbudhnya": "அஹிர்புத்னியன்", "Pushan": "பூஷன்",
}
SYMBOL_TA = {
    "Horse head": "குதிரைத் தலை", "Yoni/womb": "கருப்பை", "Razor": "கத்தி", "Chariot": "தேர்", "Deer head": "மான் தலை",
    "Teardrop": "கண்ணீர்த் துளி", "Bow and quiver": "வில்லும் அம்பறாத்தூணியும்", "Cow's udder / flower": "பசுவின் மடி / பூ",
    "Coiled serpent": "சுருண்ட பாம்பு", "Throne / palanquin": "சிம்மாசனம் / பல்லக்கு",
    "Front legs of cot": "கட்டிலின் முன்கால்கள்", "Back legs of cot": "கட்டிலின் பின்கால்கள்", "Hand / fist": "கை",
    "Pearl / bright jewel": "முத்து / ஒளிரும் மணி", "Young plant / coral": "இளம் செடி / பவளம்",
    "Triumphal arch": "தோரண வாயில்", "Lotus": "தாமரை", "Circular amulet / earring": "குண்டலம்",
    "Bunch of roots": "வேர்க் கொத்து", "Fan / winnowing basket": "விசிறி / முறம்", "Elephant tusk": "யானைத் தந்தம்",
    "Ear": "காது", "Drum": "மத்தளம்", "Empty circle / 100 flowers": "வெற்று வட்டம்",
    "Sword / two faced man": "வாள் / இரு முக மனிதன்", "Twins / cot": "இரட்டையர் / கட்டில்", "Fish / drum": "மீன் / மத்தளம்",
}
DIGNITY = {"exalted": ("exalted", "உச்சம்"), "moolatrikona": ("moolatrikona", "மூலத்திரிகோணம்"), "own": ("own sign", "ஆட்சி"),
           "debilitated": ("debilitated", "நீசம்"), "neutral": ("", ""), "node": ("", "")}
WEEKDAY_TA = {"Monday": "திங்கள்", "Tuesday": "செவ்வாய்", "Wednesday": "புதன்", "Thursday": "வியாழன்",
              "Friday": "வெள்ளி", "Saturday": "சனி", "Sunday": "ஞாயிறு"}

L = {  # row labels
    "date": ("Date and time", "தேதி, நேரம்"), "place": ("Place", "இடம்"), "tz": ("Time zone", "நேர மண்டலம்"),
    "weekday": ("Weekday", "கிழமை"), "tamil_date": ("Tamil date", "தமிழ்த் தேதி"), "tamil_year": ("Tamil year", "தமிழ் ஆண்டு"),
    "sun_times": ("Sunrise and sunset", "சூரிய உதயம், அஸ்தமனம்"), "tithi": ("Tithi", "திதி"), "yoga": ("Yoga (of the day)", "யோகம்"),
    "karana": ("Karana", "கரணம்"), "ayana": ("Ayana", "அயனம்"), "season": ("Season", "ருது"),
    "dasa_birth": ("Period running at birth", "பிறப்பு திசை இருப்பு"), "ayanamsa": ("Ayanamsa", "அயனாம்சம்"),
    "lagna": ("Rising sign (Lagna)", "லக்னம்"), "lagna_star": ("Lagna star and pada", "லக்ன நட்சத்திரம், பாதம்"),
    "lagna_lord": ("Lagna ruler", "லக்ன அதிபதி"), "desc": ("Descendant (7th sign)", "7ஆம் ராசி (களத்திர ஸ்தானம்)"),
    "desc_lord": ("7th ruler", "7ஆம் அதிபதி"), "mc": ("Midheaven (MC)", "மத்திய வானம் (MC)"), "ic": ("Nadir (IC)", "பாதாளம் (IC)"),
    "chandra_lagna": ("Moon as Lagna", "சந்திர லக்னம்"), "surya_lagna": ("Sun as Lagna", "சூரிய லக்னம்"),
    "navamsa_lagna": ("Navamsa Lagna (D9)", "நவாம்ச லக்னம்"),
    "rasi": ("Moon sign (Rasi)", "ராசி"), "rasi_lord": ("Rasi ruler", "ராசி அதிபதி"), "moon_deg": ("Moon's position", "சந்திரன் நிலை"),
    "paksha": ("Moon phase", "பட்சம்"), "star": ("Birth star", "நட்சத்திரம்"), "pada": ("Pada (quarter)", "பாதம்"),
    "star_lord": ("Star ruler", "நட்சத்திர அதிபதி"), "deity": ("Star deity", "நட்சத்திரத் தெய்வம்"), "symbol": ("Star symbol", "நட்சத்திரச் சின்னம்"),
    "gana": ("Gana", "கணம்"), "yoni": ("Yoni (animal)", "யோனி"), "rajju": ("Rajju", "ரஜ்ஜு"), "nadi": ("Nadi", "நாடி"),
    "guna": ("Guna", "குணம்"), "nature": ("Star nature", "நட்சத்திர இயல்பு"), "element": ("Element of Moon sign", "ராசி தத்துவம்"),
}
GROUPS = {
    "birth": (("Birth moment and day", "பிறப்பு நேரமும் நாளும்"), "calendar"),
    "lagna": (("Rising sign and key points", "லக்னமும் முக்கியப் புள்ளிகளும்"), "compass"),
    "star": (("Moon and birth star", "சந்திரனும் நட்சத்திரமும்"), "moon"),
    "planets": (("All nine planets", "நவக்கிரகங்கள் முழுவதும்"), "orbit"),
    "houses": (("All twelve houses", "பன்னிரண்டு பாவங்கள்"), "home"),
}


def _w(pair, ta):
    return pair[1] if ta else pair[0]


def _deg(lon: float) -> str:
    m = int(round((lon % 30) * 60)) % (30 * 60)  # whole minutes, so 59.6′ becomes the next degree
    return f"{m // 60}°{m % 60:02d}′"


def _sign_of(lon: float) -> str:
    return _SIGNS[int(lon // 30) % 12]


def _nth(sign: str, n: int) -> str:
    return _SIGNS[(_SIGNS.index(sign) + n - 1) % 12]


def _time(v, ta: bool) -> str:
    try:
        d = datetime.fromisoformat(str(v))
    except ValueError:
        return str(v)
    return d.strftime("%H:%M") if ta else d.strftime("%I:%M %p").lstrip("0")


def _years(y: float, ta: bool) -> str:
    yy = int(y)
    mm = int((y - yy) * 12)
    dd = int(round(((y - yy) * 12 - mm) * 30.44))
    return f"{yy} ஆண்டு {mm} மாதம் {dd} நாள்" if ta else f"{yy} y {mm} m {dd} d"


def rows(rep: dict, lang: str) -> dict[str, list[tuple[str, str]]]:
    """Ordered (key, value) rows per group; keys index L."""
    ta = lang == "ta"
    ch = rep["chart"]
    person = ch["person"]
    pan = rep.get("panchangam") or {}
    pos = {p["planet"]: p for p in ch["planets"]}
    nak = NAKSHATRA_BY_EN[ch["moon_nakshatra"]]
    lagna = ch["lagna"]
    lagna_sign = lagna["rasi"]
    lords = {r["house"]: r["lord"] for r in ch["lords"]}
    born = datetime.fromisoformat(str(person["dt_local"]))

    out: dict[str, list] = {"birth": [], "lagna": [], "star": []}
    b = out["birth"]
    b.append(("date", born.strftime("%d.%m.%Y, %H:%M") if ta else born.strftime("%d %b %Y, %I:%M %p")))
    lat, lon = person.get("lat"), person.get("lon")
    where = person.get("place") or ""
    if lat is not None:
        where = (where + " " if where else "") + f"({abs(lat):.2f}°{'N' if lat >= 0 else 'S'}, {abs(lon):.2f}°{'E' if lon >= 0 else 'W'})"
    b.append(("place", where))
    b.append(("tz", str(person.get("tz", ""))))
    vara = (pan.get("vara") or {}).get("en_full", born.strftime("%A"))
    b.append(("weekday", WEEKDAY_TA.get(vara, vara) if ta else vara))
    tm = pan.get("tamil_month") or {}
    if tm:
        b.append(("tamil_date", f"{tm.get('ta' if ta else 'en')} {pan.get('tamil_day', '')}".strip()))
    ty = pan.get("tamil_year") or {}
    if ty:
        b.append(("tamil_year", ty.get("tamil" if ta else "en", "")))
    if pan.get("sunrise"):
        b.append(("sun_times", f"{_time(pan['sunrise'], ta)} · {_time(pan['sunset'], ta)}"))
    ti = pan.get("tithi") or {}
    if ti:
        pk = {"shukla": ("waxing (Shukla)", "வளர்பிறை"), "krishna": ("waning (Krishna)", "தேய்பிறை")}.get(ti.get("paksha"), ("", ""))
        b.append(("tithi", f"{ti.get('tamil') if ta else ti.get('name')}, {_w(pk, ta)}"))
    yg = (pan.get("yoga") or {}).get("name")
    if yg:
        b.append(("yoga", YOGA_TAMIL.get(yg, yg) if ta else yg))
    kr = (pan.get("karana") or {}).get("name")
    if kr:
        b.append(("karana", KARANA_TAMIL.get(kr, kr) if ta else kr))
    if pan.get("ayana"):
        b.append(("ayana", {"Uttarayana": "உத்தராயணம்", "Dakshinayana": "தட்சிணாயனம்"}.get(pan["ayana"], pan["ayana"]) if ta else pan["ayana"]))
    if pan.get("season"):
        b.append(("season", pan["season"].get("ta" if ta else "en", "")))
    bal = (rep.get("dasa") or {}).get("balance") or {}
    if bal:
        b.append(("dasa_birth", f"{planet_label(bal['lord'], lang)}, {_years(bal['balance_years'], ta)}"
                                + (" மீதம்" if ta else " left")))
    st_ = ch["settings"]
    mode = st_["ayanamsa_mode"].replace("_", " ").title()
    b.append(("ayanamsa", f"{'லாஹிரி' if ta and st_['ayanamsa_mode'] == 'lahiri' else mode} {st_['ayanamsa_deg']:.4f}°"))

    g = out["lagna"]
    g.append(("lagna", f"{rasi_label(lagna_sign, lang)} {_deg(lagna['lon'])}"))
    g.append(("lagna_star", f"{nak_label(lagna['nakshatra'], lang)}, {lagna['pada']}"))
    g.append(("lagna_lord", planet_label(lords[1], lang)))
    g.append(("desc", f"{rasi_label(_nth(lagna_sign, 7), lang)} {_deg(lagna['lon'] + 180)}"))
    g.append(("desc_lord", planet_label(lords[7], lang)))
    mc = ch["mc"]["lon"]
    g.append(("mc", f"{rasi_label(_sign_of(mc), lang)} {_deg(mc)}"))
    g.append(("ic", f"{rasi_label(_sign_of(mc + 180), lang)} {_deg(mc + 180)}"))
    g.append(("chandra_lagna", rasi_label(ch["chandra_lagna"], lang)))
    g.append(("surya_lagna", rasi_label(ch["surya_lagna"], lang)))
    g.append(("navamsa_lagna", rasi_label(rep["vargas"]["D9"]["lagna"], lang)))

    s = out["star"]
    moon = pos["Moon"]
    waxing = (moon["sidereal_lon"] - pos["Sun"]["sidereal_lon"]) % 360 < 180
    s.append(("rasi", rasi_label(ch["moon_rasi"], lang)))
    s.append(("rasi_lord", planet_label(_RASI[ch["moon_rasi"]]["lord"], lang)))
    s.append(("moon_deg", f"{rasi_label(moon['rasi'], lang)} {_deg(moon['sidereal_lon'])}"))
    s.append(("paksha", ("வளர்பிறை" if waxing else "தேய்பிறை") if ta else ("waxing" if waxing else "waning")))
    s.append(("star", nak_label(ch["moon_nakshatra"], lang)))
    s.append(("pada", str(ch["moon_pada"])))
    s.append(("star_lord", planet_label(nak["lord"], lang)))
    s.append(("deity", DEITY_TA.get(nak["deity"], nak["deity"]) if ta else nak["deity"]))
    s.append(("symbol", SYMBOL_TA.get(nak["symbol"], nak["symbol"]) if ta else nak["symbol"]))
    s.append(("gana", _w(GANA[nak["gana"]], ta)))
    sex = {"male": ("male", "ஆண்"), "female": ("female", "பெண்")}[nak["yoni_gender"]]
    s.append(("yoni", f"{YONI[nak['yoni']] if ta else nak['yoni']} ({_w(sex, ta)})"))
    s.append(("rajju", _w(RAJJU[nak["rajju"]], ta)))
    s.append(("nadi", _w(NADI[nak["nadi"]], ta)))
    s.append(("guna", _w(GUNA[nak["guna"]], ta)))
    s.append(("nature", _w(NATURE[nak["nature"]], ta)))
    s.append(("element", _w(ELEMENT[_RASI[ch["moon_rasi"]]["element"]], ta)))
    return out


def planet_table(rep: dict, lang: str) -> str:
    ta = lang == "ta"
    ch = rep["chart"]
    digs = {d["planet"]: d for d in rep["dignity"]["dignities"]}
    rules: dict[str, list[int]] = {}
    for r in ch["lords"]:
        rules.setdefault(r["lord"], []).append(r["house"])
    head = (["கிரகம்", "ராசி", "பாகை", "நட்சத்திரம், பாதம்", "நட். அதிபதி", "பாவம்", "ஆளும் பாவம்", "நிலை"] if ta else
            ["Planet", "Sign", "Degree", "Star, pada", "Star ruler", "House", "Rules houses", "Condition"])
    body = []
    pos = {p["planet"]: p for p in ch["planets"]}
    for name in PLANET_ORDER:
        p = pos.get(name)
        if not p:
            continue
        d = digs.get(name, {})
        cond = [_w(DIGNITY.get(d.get("dignity", "neutral"), ("", "")), ta)]
        if p.get("retrograde") and name not in ("Rahu", "Ketu"):
            cond.append("வக்ரம்" if ta else "retrograde")
        if d.get("combust"):
            cond.append("அஸ்தங்கம்" if ta else "combust")
        cells = [(planet_badge(name, 22), planet_label(name, lang)), (sign_glyph(p["rasi"], 16), rasi_label(p["rasi"], lang)),
                 _deg(p["sidereal_lon"]),
                 f"{nak_label(p['nakshatra'], lang)}, {p['pada']}", planet_label(p.get("nakshatra_lord", ""), lang),
                 str(p["house_whole_sign"]), ", ".join(str(h) for h in rules.get(name, [])) or "-",
                 ", ".join(c for c in cond if c) or "-"]
        body.append(cells)
    return _table(head, body)


def house_table(rep: dict, lang: str) -> str:
    ta = lang == "ta"
    ch = rep["chart"]
    pos = {p["planet"]: p for p in ch["planets"]}
    head = (["பாவம்", "ராசி", "அதிபதி", "அதிபதி இருக்கும் பாவம்", "இங்கு உள்ளவை", "பார்வை"] if ta else
            ["House", "Sign", "Ruler", "Ruler sits in", "Planets here", "Looked at by"])
    body = []
    for r in ch["lords"]:
        h = r["house"]
        here = [planet_label(p, lang) for p in PLANET_ORDER if p in pos and pos[p]["house_whole_sign"] == h]
        seen = [planet_label(p, lang) for p in PLANET_ORDER if p in pos and p not in ("Rahu", "Ketu")
                and pos[p]["house_whole_sign"] != h and parashari_aspects(p, pos[p]["house_whole_sign"], h)]
        body.append([str(h), (sign_glyph(r["rasi"], 16), rasi_label(r["rasi"], lang)),
                     (planet_badge(r["lord"], 22), planet_label(r["lord"], lang)), str(r["lord_house"]),
                     ", ".join(here) or "-", ", ".join(seen) or "-"])
    return _table(head, body)


def _table(head: list[str], body: list[list[str]]) -> str:
    th = "".join(f"<th>{esc(h)}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{_cell(c)}</td>" for c in r) + "</tr>" for r in body)
    return f'<div class="sheet-wrap"><table class="sheet wide"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def _cell(c, pic: str = "") -> str:
    """Text, or (picture, text); the picture sits before the words."""
    if isinstance(c, tuple):
        pic, c = c
    return f'<span class="wp">{pic}<span>{esc(c)}</span></span>' if pic else esc(c)


def pictures(rep: dict) -> dict[str, str]:
    """Picture for each detail row that has something to draw: signs, rulers, animal, element."""
    ch = rep["chart"]
    lagna_sign = ch["lagna"]["rasi"]
    lords = {r["house"]: r["lord"] for r in ch["lords"]}
    nak = NAKSHATRA_BY_EN[ch["moon_nakshatra"]]
    mc = ch["mc"]["lon"]
    moon_sign = ch["moon_rasi"]
    out = {k: sign_glyph(v, 18) for k, v in {
        "lagna": lagna_sign, "desc": _nth(lagna_sign, 7), "mc": _sign_of(mc), "ic": _sign_of(mc + 180),
        "chandra_lagna": ch["chandra_lagna"], "surya_lagna": ch["surya_lagna"],
        "navamsa_lagna": rep["vargas"]["D9"]["lagna"], "rasi": moon_sign, "moon_deg": moon_sign}.items()}
    out.update({k: planet_badge(v, 22) for k, v in {
        "lagna_lord": lords[1], "desc_lord": lords[7], "rasi_lord": _RASI[moon_sign]["lord"], "star_lord": nak["lord"]}.items()})
    bal = (rep.get("dasa") or {}).get("balance") or {}
    if bal:
        out["dasa_birth"] = planet_badge(bal["lord"], 22)
    out["yoni"] = animal(nak["yoni"], 30)
    out["element"] = element_icon(_RASI[moon_sign]["element"], 18)
    return out


def _mean(text: str) -> str:
    return f'<div class="mean">{esc(text)}</div>' if text else ""


def _kv(items: list[tuple[str, str]], ta: bool, pics: dict[str, str] | None = None,
        means: dict[str, str] | None = None) -> str:
    pics, means = pics or {}, means or {}
    tr = "".join(f"<tr><th>{esc(_w(L[k], ta))}</th><td>{_cell(v, pics.get(k, ''))}{_mean(means.get(k, ''))}</td></tr>"
                 for k, v in items)
    return f'<table class="sheet kv"><tbody>{tr}</tbody></table>'


def _row(key: str, teaser: str, body: str, ta: bool) -> str:
    title, ic = GROUPS[key]
    return (f'<details class="acard"><summary><span class="ac-ic">{icon(ic, 22)}</span>'
            f'<span class="ac-t"><b>{esc(_w(title, ta))}</b><small>{esc(teaser)}</small></span><span class="ac-v"></span>'
            f'<span class="ac-btn" aria-hidden="true"></span></summary><div class="ac-body">{body}</div></details>')


def render_details(rep: dict, lang: str) -> str:
    ta = lang == "ta"
    r = rows(rep, lang)
    pics = pictures(rep)
    m = row_meanings(rep, lang)
    v = {k: dict(items) for k, items in r.items()}
    head = "இது உங்களுக்கு என்ன சொல்கிறது" if ta else "What this means for you"
    pl = "".join(f'<li><span class="wp">{planet_badge(n, 24)}<b>{esc(planet_label(n, lang))}</b></span><p>{esc(t)}</p></li>'
                 for n, t in planet_meanings(rep, lang))
    hs = "".join(f'<li><span class="wp"><b class="hn">{h}</b></span><p>{esc(t)}</p></li>' for h, t in house_meanings(rep, lang))
    pl = f'<p class="means-h">{esc(head)}</p><ul class="means">{pl}</ul>'
    hs = f'<p class="means-h">{esc(head)}</p><ul class="means">{hs}</ul>'
    teasers = {
        "birth": f"{v['birth'].get('weekday', '')} · {v['birth'].get('tithi', '')}",
        "lagna": f"{v['lagna']['lagna']} · {v['lagna']['lagna_star']}",
        "star": f"{v['star']['star']} {v['star']['pada']} · {v['star']['gana']} · {v['star']['yoni']}",
        "planets": "ராசி, பாகை, நட்சத்திரம், பாவம், நிலை" if ta else "Sign, degree, star, house, condition of each",
        "houses": "ராசி, அதிபதி, உள்ள கிரகம், பார்வை" if ta else "Sign, ruler, planets in it, who looks at it",
    }
    return ('<div class="areas">'
            + _row("birth", teasers["birth"], _kv(r["birth"], ta, pics, m), ta)
            + _row("lagna", teasers["lagna"], _kv(r["lagna"], ta, pics, m), ta)
            + _row("star", teasers["star"], _kv(r["star"], ta, pics, m), ta)
            + _row("planets", teasers["planets"], planet_table(rep, lang) + pl, ta)
            + _row("houses", teasers["houses"], house_table(rep, lang) + hs, ta)
            + "</div>")


# ---------------------------------------------------------------- two people side by side
# rows where being the SAME is what the porutham checks look at
_SAME_MATTERS = {"rajju", "nadi", "gana", "yoni", "rasi", "star"}


def _second(text: str) -> str:
    """The planet paragraph's house line: its first sentence names what the planet stands for."""
    parts = text.split(". ", 2)
    return (parts[1] + ".") if len(parts) > 1 else text


def render_compare(bride: dict, groom: dict, lang: str, names: tuple[str, str]) -> str:
    ta = lang == "ta"
    rb, rg = rows(bride, lang), rows(groom, lang)
    xb, xg = pictures(bride), pictures(groom)
    mb, mg = row_meanings(bride, lang), row_meanings(groom, lang)
    notes = pair_notes(bride, groom, lang)
    pmb, pmg = dict(planet_meanings(bride, lang)), dict(planet_meanings(groom, lang))
    together = "இருவருக்கும் சேர்த்து" if ta else "Together"
    keep = {"birth": ["date", "place", "weekday", "tamil_date", "tithi", "yoga", "karana", "dasa_birth"],
            "lagna": None, "star": None}
    pb = {p["planet"]: p for p in bride["chart"]["planets"]}
    pg = {p["planet"]: p for p in groom["chart"]["planets"]}
    same_txt = "ஒன்றே" if ta else "same"
    th = f"<tr><th></th><th>{esc(names[0])}</th><th>{esc(names[1])}</th></tr>"
    body = []
    for grp in ("star", "lagna", "birth"):
        title, _ = GROUPS[grp]
        body.append(f'<tr class="grp"><td colspan="3">{esc(_w(title, ta))}</td></tr>')
        db, dg = dict(rb[grp]), dict(rg[grp])
        for k in (keep[grp] or [k for k, _ in rb[grp]]):
            if k not in db and k not in dg:
                continue
            a, c = db.get(k, "-"), dg.get(k, "-")
            same = a == c and k in _SAME_MATTERS
            tag = f' <span class="same">{same_txt}</span>' if same else ""
            body.append(f'<tr{" class=hit" if same else ""}><th>{esc(_w(L[k], ta))}{tag}</th>'
                        f'<td>{_cell(a, xb.get(k, ""))}{_mean(short(mb.get(k, "")))}</td>'
                        f'<td>{_cell(c, xg.get(k, ""))}{_mean(short(mg.get(k, "")))}</td></tr>')
            if k in notes:
                body.append(f'<tr class="pair"><td colspan="3"><b>{esc(together)}:</b> {esc(notes[k])}</td></tr>')
    body.append(f'<tr class="grp"><td colspan="3">{esc(_w(GROUPS["planets"][0], ta))}</td></tr>')
    for name in PLANET_ORDER:
        if name in pb and name in pg:
            cell = lambda p: f"{rasi_label(p['rasi'], lang)} {_deg(p['sidereal_lon'])} · {p['house_whole_sign']}"
            body.append(f"<tr><th>{_cell(planet_label(name, lang), planet_badge(name, 22))}</th>"
                        f"<td>{esc(cell(pb[name]))}{_mean(_second(pmb[name]))}</td><td>{esc(cell(pg[name]))}{_mean(_second(pmg[name]))}</td></tr>")
    return (f'<div class="sheet-wrap"><table class="sheet cmp"><thead>{th}</thead><tbody>{"".join(body)}</tbody></table></div>'
            + f'<p class="ac-note">{esc("கிரக வரிசையில்: ராசி, பாகை · பாவம். ரஜ்ஜு, நாடி போன்றவை இருவருக்கும் ஒன்றாக இருந்தால் குறிக்கப்படும்; பொருத்தம் பகுதியில் அதன் பொருள் விளக்கப்பட்டுள்ளது." if ta else "Planet rows: sign, degree · house. Rows like Rajju and Nadi are marked when both are the same; the checks above explain what that means.")}</p>')
