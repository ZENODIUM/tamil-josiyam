"""More about you: four rows that open in place, built from engine/about_you.py.

Same row markup and styles as the life area list (ui/life_view.py, .areas / details.acard).
"""

from __future__ import annotations

from tamil_josiyam.data.brihat_jataka import LIVELIHOOD, PLANET_DAY, SOURCE, SOURCE_URL, WEALTH_FROM
from tamil_josiyam.ui.highlight import esc, hl, points
from tamil_josiyam.ui.i18n import nak_label, planet_label, rasi_label
from tamil_josiyam.ui.icons import icon

STRENGTH = {
    "fully": ("Shows fully", "முழுமையாக வெளிப்படும்", "strong",
              "Your Moon and the ruler of its sign are both strong, so the text says these traits come through fully.",
              "உங்கள் சந்திரனும் அதன் ராசி அதிபதியும் வலுவாக உள்ளன; எனவே இந்தக் குணங்கள் முழுமையாக வெளிப்படும் என்று நூல் சொல்கிறது."),
    "partly": ("Shows partly", "பகுதியாக வெளிப்படும்", "mixed",
               "Only one of your Moon and the ruler of its sign is strong, so the text says these traits come through partly.",
               "சந்திரன், அதன் ராசி அதிபதி இவற்றில் ஒன்று மட்டுமே வலுவாக உள்ளது; எனவே இந்தக் குணங்கள் பகுதியாக வெளிப்படும்."),
    "faint": ("Shows lightly", "லேசாக வெளிப்படும்", "effort",
              "Your Moon and the ruler of its sign are not strong, so the text says these traits show only lightly. Other parts of the chart matter more for you.",
              "உங்கள் சந்திரனும் அதன் ராசி அதிபதியும் வலுவாக இல்லை; எனவே இந்தக் குணங்கள் லேசாகவே வெளிப்படும். ஜாதகத்தின் மற்ற பகுதிகள் உங்களுக்கு அதிகம் முக்கியம்."),
}
FROM = {"lagna": ("your rising sign", "உங்கள் லக்னம்"), "moon": ("your Moon", "உங்கள் சந்திரன்"), "sun": ("your Sun", "உங்கள் சூரியன்")}
THING_LABEL = {"day": ("Day", "கிழமை"), "colour": ("Colour", "நிறம்"), "direction": ("Direction", "திசை"),
               "deity": ("Deity", "தெய்வம்"), "metal": ("Metal or gem", "உலோகம் / ரத்தினம்"),
               "season": ("Season", "ருது"), "taste": ("Taste", "சுவை")}


def _w(pair, ta):
    return pair[1] if ta else pair[0]


def _row(ic: str, title: str, teaser: str, body: str, side: str = "", verdict: str = "") -> str:
    side_html = f'<span class="ac-v"><span class="ac-word">{esc(side)}</span></span>' if side else '<span class="ac-v"></span>'
    return (f'<details class="acard v-{verdict}"><summary><span class="ac-ic">{icon(ic, 22)}</span>'
            f'<span class="ac-t"><b>{esc(title)}</b><small>{esc(teaser)}</small></span>{side_html}'
            f'<span class="ac-btn" aria-hidden="true"></span></summary><div class="ac-body">{body}</div></details>')


def _sub(s: str) -> str:
    return f'<div class="ac-sub">{esc(s)}</div>'


def _why(lines: list[str], ta: bool) -> str:
    src = f'<a href="{SOURCE_URL}" target="_blank" rel="noopener">{esc(SOURCE)}</a>'
    return (f'<details class="why"><summary>{esc("ஏன், எந்த ஆதாரம்" if ta else "Why, and the sources")}</summary>'
            + points([esc(x) for x in lines] + [src]) + "</details>")


_LEFT_OUT = ("The old text also has some harsh lines about caste, sex, crime or body defects; those are left out on purpose. The rest is given in plain modern words.",
             "பழைய நூலில் சாதி, பாலியல், குற்றம், உடல் குறை பற்றிய சில கடுமையான வரிகள் உள்ளன; அவை வேண்டுமென்றே விடப்பட்டுள்ளன. மீதியை எளிய இன்றைய சொற்களில் தந்துள்ளோம்.")


def _flow(items: list[str], tone: str, ta: bool) -> str:
    """Short traits read better as one wrapped line than as a tall list."""
    words = [x if ta else x[:1].upper() + x[1:] for x in items]
    return f'<p class="traits {tone}">' + ' <span class="dot">·</span> '.join(f"<span>{esc(w)}</span>" for w in words) + "</p>"


def _traits(t: tuple, strength: dict, ta: bool) -> str:
    good, watch = (t[2], t[4]) if ta else (t[1], t[3])
    s = STRENGTH[strength["level"]]
    body = ""
    if good:
        body += _sub("நல்ல குணங்கள்" if ta else "Good qualities") + _flow(good, "good", ta)
    if watch:
        body += _sub("கவனிக்க வேண்டியவை" if ta else "Things to watch") + _flow(watch, "warn", ta)
    if not good:
        body = (f'<p class="ac-lead">{esc("இந்த நட்சத்திரத்துக்குப் பழைய நூல் கண்டிப்பாகப் பேசுகிறது; அதைக் கவனிக்க வேண்டிய பழக்கங்களாகப் படியுங்கள்." if ta else "The old text is strict about this star; read it as habits to watch, not as who you are.")}</p>'
                + body)
    return body + f'<p class="ac-note">{esc(_w(s[3:], ta))}</p>'


def render_about(a: dict, lang: str) -> str:
    ta = lang == "ta"
    st_ = a["strength"]
    s = STRENGTH[st_["level"]]
    side, verdict = _w(s[:2], ta), "note"  # how fully traits show is not good or bad, so no colour

    # 1. birth star
    star, t = a["star"]["name"], a["star"]["traits"]
    teaser_list = (t[2] if ta else t[1])[:3] or (t[4] if ta else t[3])[:2]
    star_row = _row(
        "star", ("உங்கள் நட்சத்திரத்தின் இயல்பு" if ta else "Your birth star's nature"),
        f"{nak_label(star, lang)}: " + ", ".join(teaser_list), _traits(t, st_, ta)
        + _why([f"பிருஹத் ஜாதகம் அத்தியாயம் 16, ஸ்லோகம் {t[0]}. சந்திரன் வலுவாக இருந்தால் மட்டுமே பலன் முழுமையாக வரும் என்று நூல் குறிப்பு." if ta else
                f"Brihat Jataka chapter 16, stanza {t[0]}. The text notes the results come fully only if the Moon is strong.",
                _w(_LEFT_OUT, ta)], ta), side, verdict)

    # 2. Moon sign
    sign, t = a["moon"]["sign"], a["moon"]["traits"]
    teaser_list = (t[2] if ta else t[1])[:3]
    moon_row = _row(
        "moon", ("உங்கள் ராசியின் இயல்பு (சந்திர ராசி)" if ta else "Your Moon sign's nature"),
        f"{rasi_label(sign, lang)}: " + ", ".join(teaser_list), _traits(t, st_, ta)
        + _why([f"பிருஹத் ஜாதகம் அத்தியாயம் 17, ஸ்லோகம் {t[0]}; வலிமை விதி ஸ்லோகம் 13 (சந்திரன், ராசி, ராசி அதிபதி). இங்கு சந்திரனும் அதிபதியும் மட்டும் கணக்கிடப்படுகின்றன; ராசியின் தனி வலிமை கணக்கில் இல்லை." if ta else
                f"Brihat Jataka chapter 17, stanza {t[0]}; strength rule stanza 13 (the Moon, its sign and the sign's ruler). The Moon and the ruler are scored here; the sign's own strength is not.",
                _w(_LEFT_OUT, ta)], ta), side, verdict)

    # 3. work and income
    w = a["work"]
    giver_names = ", ".join(planet_label(g, lang) for g in w["givers"])
    kinds = []
    for g in w["givers"]:
        old, old_ta, now, now_ta = LIVELIHOOD[g]
        kinds.append((hl(f"{planet_label(g, lang)}: " + (old_ta if ta else old)) + "<br>"
                      + f'<span class="ac-today">{esc("இன்றைய சொற்களில் (எங்கள் விளக்கம்): " if ta else "In today’s terms (our reading): ")}'
                      + esc(now_ta if ta else now) + "</span>", "good"))
    steps = []
    for c in w["chains"]:
        f = _w(FROM[c["from"]], ta)
        steps.append(hl(
            f"{f} {rasi_label(c['from_sign'], lang)}; அதிலிருந்து 10ஆம் ராசி {rasi_label(c['tenth'], lang)}, அதன் அதிபதி {planet_label(c['lord'], lang)}; "
            f"நவாம்சத்தில் அது இருக்கும் ராசி {rasi_label(c['navamsa'], lang)}, அதன் அதிபதி {planet_label(c['giver'], lang)}." if ta else
            f"From {f} ({rasi_label(c['from_sign'], lang)}), the 10th sign is {rasi_label(c['tenth'], lang)}, ruled by {planet_label(c['lord'], lang)}. "
            f"In the D9 chart that ruler sits in {rasi_label(c['navamsa'], lang)}, ruled by {planet_label(c['giver'], lang)}."))
    through = [hl(f"{planet_label(x['planet'], lang)} " + (
        f"{_w(FROM[x['from']], ta)}-இலிருந்து 10இல் உள்ளது: பணம் {_w(WEALTH_FROM[x['planet']], ta)} மூலம் வரும் என்பது பாரம்பரியம்." if ta else
        f"sits 10th from {_w(FROM[x['from']], ta)}: traditionally money comes through {_w(WEALTH_FROM[x['planet']], ta)}."))
        for x in w["through"]]
    work_body = (
        f'<p class="ac-lead">{esc("உங்கள் ஜாதகம் இந்த வகை வேலைகளைக் காட்டுகிறது:" if ta else "Your chart points to these kinds of work:")}</p>'
        + points(kinds)
        + (_sub("பணம் யார் மூலம் வரும்" if ta else "Who the money comes through") + points(through) if through else "")
        + _sub("இது எப்படிக் கணக்கிடப்பட்டது" if ta else "How this was worked out") + points(steps)
        + f'<p class="ac-note">{esc("மூன்று வழிகளும் பொருந்தும் என்று நூல் சொல்கிறது. ஒரே கிரகம் பலமுறை வந்தால் அது அதிகம் முக்கியம். தொழில் தேர்வு உங்கள் கல்வி, விருப்பம், வாய்ப்பைப் பொறுத்தது; இது ஒரு பாரம்பரியச் சுட்டிக்காட்டல் மட்டுமே." if ta else "The text says all three paths apply; a planet that comes up more than once counts more. Your real choice depends on your studies, interests and chances; this is a traditional pointer only.")}</p>'
        + _why(["பிருஹத் ஜாதகம் அத்தியாயம் 10 (தொழில்), ஸ்லோகம் 1 முதல் 3. இன்றைய சொற்கள் எங்கள் விளக்கம், நூலின் வார்த்தைகள் அல்ல." if ta else
                "Brihat Jataka chapter 10 (\"On Avocation\"), stanzas 1 to 3. The \"today's terms\" lines are our reading, not the text's words."], ta))
    work_row = _row("briefcase", "வேலையும் வருமானமும்" if ta else "Work and income",
                    ("பொருந்தும் வேலை வகை: " if ta else "Kinds of work: ") + giver_names, work_body)

    # 4. your planets' things
    blocks, days, dirs = [], [], []
    for p in a["planets"]:
        roles = " · ".join({"lagna": ("லக்ன அதிபதி" if ta else "ruler of your rising sign"),
                            "moon": ("சந்திர ராசி அதிபதி" if ta else "ruler of your Moon sign")}[r] for r in p["roles"])
        th = dict(p["things"]); th["day"] = PLANET_DAY[p["planet"]]
        days.append(_w(th["day"], ta)); dirs.append(_w(th["direction"], ta))
        facts = "".join(f'<div class="tf"><span>{esc(_w(THING_LABEL[k], ta))}</span><b>{esc(_w(th[k], ta))}</b></div>'
                        for k in THING_LABEL)
        blocks.append(f'<div class="things"><div class="th-h">{hl(planet_label(p["planet"], lang))} '
                      f'<small>{esc(roles)}</small></div><div class="th-grid">{facts}</div></div>')
    things_body = (
        f'<p class="ac-lead">{esc("உங்களை ஆளும் கிரகங்களுக்குப் பாரம்பரியமாக உரிய நிறம், திசை, கிழமை, தெய்வம்." if ta else "The colour, direction, day and deity tradition gives to the planets that rule you.")}</p>'
        + "".join(blocks)
        + f'<p class="ac-note">{esc("இவை பாரம்பரியத் தொடர்புகள், உத்தரவாதம் அல்ல. ரத்தினக் கல் அணிவதற்கோ அதிர்ஷ்ட எண்ணுக்கோ பிருஹத் ஜாதகத்தில் விதி இல்லை; அவை பிற்கால வழக்கம், அதனால் இங்கு காட்டப்படவில்லை." if ta else "These are traditional associations, not guarantees. Brihat Jataka gives no rule for wearing gemstones or for lucky numbers; those come from later practice, so they are not shown here.")}</p>'
        + _why(["நிறம், தெய்வம், திசை: பிருஹத் ஜாதகம் 2.5. உலோகம், ருது: 2.12. சுவை: 2.14. கிழமை: வழக்கமான வார அதிபதி வரிசை." if ta else
                "Colour, deity and direction: Brihat Jataka 2.5. Metal and season: 2.12. Taste: 2.14. Day: the usual weekday lords."], ta))
    things_row = _row("compass", "உங்கள் கிரகங்களின் நிறம், கிழமை, திசை" if ta else "Your planets' colour, day and direction",
                      ", ".join(dict.fromkeys(days)) + " · " + ", ".join(dict.fromkeys(dirs)), things_body)

    return '<div class="areas">' + star_row + moon_row + work_row + things_row + "</div>"
