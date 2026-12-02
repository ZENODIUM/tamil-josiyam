"""Picture graphs for the redesigned UI: sky wheel, life timeline, match ring,
day arc and a good-dates calendar.

Each function returns inline SVG built only from numbers the engine already
computed. Motion comes from CSS classes in theme.py (`g-pop`, `g-draw`,
`g-grow`, `g-pulse`), so it switches off for people who ask for reduced motion.
"""

from __future__ import annotations

import math
from datetime import datetime, timedelta

from tamil_josiyam.data.rasis import RASIS
from tamil_josiyam.ui.art import PLANET_COLORS
from tamil_josiyam.ui.i18n import planet_label, rasi_label
from tamil_josiyam.ui.theme import (
    BAD, BAD_SOFT, GOLD, GOLD_SOFT, INK, LINE, MAROON, MUTED, OK, PAPER_TINT, PEACOCK,
)

FONT = 'font-family="Catamaran, Noto Sans Tamil, Nirmala UI, sans-serif"'

SHORT = {
    "en": {"Sun": "Su", "Moon": "Mo", "Mars": "Ma", "Mercury": "Me", "Jupiter": "Ju",
           "Venus": "Ve", "Saturn": "Sa", "Rahu": "Ra", "Ketu": "Ke"},
    "ta": {"Sun": "சூ", "Moon": "சந்", "Mars": "செ", "Mercury": "பு", "Jupiter": "கு",
           "Venus": "சு", "Saturn": "சனி", "Rahu": "ரா", "Ketu": "கே"},
}


def _esc(s) -> str:
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _pt(cx: float, cy: float, r: float, deg: float) -> tuple[float, float]:
    """Point on a circle; 0° is the top and angles run clockwise."""
    a = math.radians(deg - 90)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def _sector(cx, cy, r0, r1, d0, d1) -> str:
    x0, y0 = _pt(cx, cy, r1, d0)
    x1, y1 = _pt(cx, cy, r1, d1)
    x2, y2 = _pt(cx, cy, r0, d1)
    x3, y3 = _pt(cx, cy, r0, d0)
    big = 1 if d1 - d0 > 180 else 0
    return (f"M{x0:.1f} {y0:.1f} A{r1} {r1} 0 {big} 1 {x1:.1f} {y1:.1f} "
            f"L{x2:.1f} {y2:.1f} A{r0} {r0} 0 {big} 0 {x3:.1f} {y3:.1f}Z")


def _arc(cx, cy, r, d0, d1) -> str:
    x0, y0 = _pt(cx, cy, r, d0)
    x1, y1 = _pt(cx, cy, r, d1)
    big = 1 if d1 - d0 > 180 else 0
    return f"M{x0:.1f} {y0:.1f} A{r} {r} 0 {big} 1 {x1:.1f} {y1:.1f}"


# ---------------------------------------------------------------- sky wheel
def sky_wheel(planets: list[dict], lang: str, lagna_lon: float | None = None,
              highlight: set[str] | None = None, mark_sign: str | None = None, mark_text: str = "") -> str:
    """12 signs round the edge, each planet as a coloured dot at its real longitude.

    planets: [{"planet", "lon", "retro"}]. highlight: signs to tint gold.
    mark_sign: one sign to outline in maroon with a short label (e.g. your Moon sign).
    """
    size, cx, cy = 440, 220, 220
    r_out, r_in = 200, 152
    highlight = highlight or set()
    pad = 80  # room either side for the Lagna and "Your Moon" labels
    parts = [f'<svg class="graph" viewBox="{-pad} 0 {size + 2 * pad} {size}" width="{size + 2 * pad}" '
             f'height="{size}" {FONT} role="img">']
    late: list[str] = []
    for i, r in enumerate(RASIS):
        d0, d1 = i * 30, i * 30 + 30
        fill = GOLD_SOFT if r["en"] in highlight else (PAPER_TINT if i % 2 else "#ffffff")
        parts.append(f'<path class="g-fade" style="--i:{i}" d="{_sector(cx, cy, r_in, r_out, d0, d1)}" '
                     f'fill="{fill}" stroke="{LINE}" stroke-width="1"/>')
        lx, ly = _pt(cx, cy, (r_in + r_out) / 2, d0 + 15)
        parts.append(f'<text x="{lx:.1f}" y="{ly + 4:.1f}" text-anchor="middle" font-size="11.5" '
                     f'fill="{MUTED}">{_esc(rasi_label(r["en"], lang))}</text>')
    if mark_sign:
        i = next(x["index"] for x in RASIS if x["en"] == mark_sign)
        parts.append(f'<path d="{_sector(cx, cy, r_in, r_out, i * 30, i * 30 + 30)}" fill="none" '
                     f'stroke="{MAROON}" stroke-width="2.5"/>')
        if mark_text:
            tx, ty = _pt(cx, cy, r_out + 14, i * 30 + 15)
            anchor = "start" if tx > cx + 4 else ("end" if tx < cx - 4 else "middle")
            late.append(f'<text x="{tx:.1f}" y="{ty + 4:.1f}" text-anchor="{anchor}" font-size="12" '
                        f'font-weight="700" fill="{MAROON}">{_esc(mark_text)}</text>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r_in}" fill="#ffffff" stroke="{LINE}"/>')
    # a small pulli kolam at the centre
    for dx in (-14, 0, 14):
        for dy in (-14, 0, 14):
            parts.append(f'<circle cx="{cx + dx}" cy="{cy + dy}" r="1.8" fill="{GOLD}" opacity=".7"/>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="26" fill="none" stroke="{GOLD}" stroke-width="1" opacity=".5"/>')

    if lagna_lon is not None:
        x0, y0 = _pt(cx, cy, 30, lagna_lon)
        x1, y1 = _pt(cx, cy, r_out + 6, lagna_lon)
        parts.append(f'<path class="g-draw" pathLength="100" d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}" '
                     f'stroke="{MAROON}" stroke-width="2" stroke-dasharray="100 100"/>')
        lx, ly = _pt(cx, cy, r_out + 16, lagna_lon)
        anchor = "start" if lx > cx + 4 else ("end" if lx < cx - 4 else "middle")
        parts.append(f'<text x="{lx:.1f}" y="{ly + 4:.1f}" text-anchor="{anchor}" font-size="12" '
                     f'font-weight="700" fill="{MAROON}">{"லக்னம்" if lang == "ta" else "Lagna"}</text>')

    # planets: step inwards when two sit close together so the dots never overlap
    placed: list[tuple[float, float]] = []
    for k, p in enumerate(sorted(planets, key=lambda q: q["lon"])):
        r = 126
        while any(abs((p["lon"] - lon + 180) % 360 - 180) < 11 and abs(r - rr) < 1 for lon, rr in placed):
            r -= 30
        placed.append((p["lon"], r))
        x, y = _pt(cx, cy, r, p["lon"])
        color = PLANET_COLORS.get(p["planet"], PEACOCK)
        label = SHORT["ta" if lang == "ta" else "en"][p["planet"]]
        retro = " ℞" if p.get("retro") and p["planet"] not in ("Rahu", "Ketu") else ""
        parts.append(
            f'<g class="g-pop" style="--i:{k + 4}"><title>{_esc(planet_label(p["planet"], lang))}'
            f'{" (retrograde)" if retro and lang != "ta" else (" (வக்ரம்)" if retro else "")}</title>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="16" fill="{color}"/>'
            f'<text x="{x:.1f}" y="{y + 4:.1f}" text-anchor="middle" font-size="{10 if lang == "ta" else 11.5}" '
            f'font-weight="700" fill="#fff">{_esc(label)}</text></g>'
        )
        if retro:
            parts.append(f'<text x="{x + 13:.1f}" y="{y - 11:.1f}" font-size="11" fill="{color}">℞</text>')
    parts.extend(late)
    parts.append("</svg>")
    return "".join(parts)


def planet_key(planets: list[str], lang: str) -> str:
    """Colour key under a sky wheel."""
    items = "".join(
        f'<span><i style="background:{PLANET_COLORS[p]}">{_esc(SHORT["ta" if lang == "ta" else "en"][p])}</i>'
        f'{_esc(planet_label(p, lang))}</span>'
        for p in planets
    )
    return f'<div class="key-row">{items}</div>'


# ---------------------------------------------------------------- life timeline
def life_timeline(periods: list[dict], birth: datetime, now: datetime, lang: str, span_years: int = 100) -> str:
    """Each mahadasa as a coloured band along the years of a life, with a 'now' marker."""
    w, h, left, right, top = 760, 150, 16, 16, 34
    bar_h = 46
    inner = w - left - right
    end_dt = birth.replace(year=birth.year + span_years) if not (birth.month == 2 and birth.day == 29) \
        else birth.replace(year=birth.year + span_years, day=28)

    def x_of(d: datetime) -> float:
        frac = (d - birth).total_seconds() / (end_dt - birth).total_seconds()
        return left + max(0.0, min(1.0, frac)) * inner

    parts = [f'<svg class="graph" viewBox="0 0 {w} {h}" width="{w}" height="{h}" {FONT} role="img">']
    for i, p in enumerate(periods):
        if p["start"] >= end_dt:
            break
        x0, x1 = x_of(p["start"]), x_of(min(p["end"], end_dt))
        color = PLANET_COLORS.get(p["lord"], PEACOCK)
        parts.append(
            f'<rect class="g-grow" style="--i:{i}" x="{x0:.1f}" y="{top}" width="{max(x1 - x0 - 2, 1):.1f}" '
            f'height="{bar_h}" rx="7" fill="{color}" opacity=".88"><title>{_esc(planet_label(p["lord"], lang))}: '
            f'{p["start"]:%Y} to {p["end"]:%Y}</title></rect>'
        )
        if x1 - x0 > 46:
            name = planet_label(p["lord"], lang)
            parts.append(f'<text x="{(x0 + x1) / 2:.1f}" y="{top + bar_h / 2 + 5:.1f}" text-anchor="middle" '
                         f'font-size="13" font-weight="700" fill="#fff">{_esc(name)}</text>')
    for age in range(0, span_years + 1, 10):
        x = left + inner * age / span_years
        parts.append(f'<line x1="{x:.1f}" y1="{top + bar_h + 6}" x2="{x:.1f}" y2="{top + bar_h + 12}" stroke="{MUTED}"/>')
        lab = f"{age}" if age else ("பிறப்பு" if lang == "ta" else "Birth")
        parts.append(f'<text x="{x:.1f}" y="{top + bar_h + 28}" text-anchor="middle" font-size="12" '
                     f'fill="{MUTED}">{lab}</text>')
    parts.append(f'<text x="{w - right}" y="{h - 2}" text-anchor="end" font-size="11.5" fill="{MUTED}">'
                 f'{"வயது (ஆண்டுகள்)" if lang == "ta" else "Age in years"}</text>')
    if birth < now < end_dt:
        x = x_of(now)
        age = int((now - birth).days / 365.25)
        parts.append(f'<line x1="{x:.1f}" y1="{top - 10}" x2="{x:.1f}" y2="{top + bar_h + 4}" '
                     f'stroke="{INK}" stroke-width="2"/>')
        parts.append(f'<circle class="g-pulse" cx="{x:.1f}" cy="{top - 12}" r="5" fill="{INK}"/>')
        txt = f"இப்போது, வயது {age}" if lang == "ta" else f"You are here, age {age}"
        anchor = "end" if x > w - 140 else ("start" if x < 140 else "middle")
        parts.append(f'<text x="{x:.1f}" y="{top - 20}" text-anchor="{anchor}" font-size="13" font-weight="700" '
                     f'fill="{INK}">{txt}</text>')
    parts.append("</svg>")
    return "".join(parts)


def chapter_steps(current: list[dict], lang: str) -> str:
    """The current period and the next ones as a short list of steps."""
    rows = []
    for c in current[:3]:
        lvl = {1: ("பெரிய காலம் (திசை)", "Main chapter (dasa)"),
               2: ("அதற்குள் (புக்தி)", "Inside it (bhukti)"),
               3: ("அதற்குள் (அந்தரம்)", "Inside that (antaram)")}.get(c["level"], ("", ""))
        color = PLANET_COLORS.get(c["lord"], PEACOCK)
        start, end = str(c["start"])[:10], str(c["end"])[:10]
        try:
            s, e = datetime.fromisoformat(start), datetime.fromisoformat(end)
            span = f"{s:%d %b %Y} முதல் {e:%d %b %Y} வரை" if lang == "ta" else f"{s:%d %b %Y} to {e:%d %b %Y}"
        except ValueError:
            span = f"{start} {end}"
        rows.append(
            f'<div class="step"><span class="dot" style="background:{color}"></span><div>'
            f'<div class="step-k">{_esc(lvl[0] if lang == "ta" else lvl[1])}</div>'
            f'<div class="step-v">{_esc(planet_label(c["lord"], lang))}</div>'
            f'<div class="step-d">{_esc(span)}</div></div></div>'
        )
    return f'<div class="steps">{"".join(rows)}</div>'


# ---------------------------------------------------------------- match ring
def score_ring(passed: int, total: int, lang: str, rajju_ok: bool = True) -> str:
    pct = 100 * passed / total if total else 0
    color = OK if (pct >= 60 and rajju_ok) else (GOLD if pct >= 40 and rajju_ok else BAD)
    if lang == "ta":
        verdict = "நல்ல பொருத்தம்" if color == OK else ("சுமாரான பொருத்தம்" if color == GOLD else "கவனம் தேவை")
        sub = f"{total} பொருத்தங்களில் {passed}"
    else:
        verdict = "A good match" if color == OK else ("An average match" if color == GOLD else "Needs a closer look")
        sub = f"{passed} of {total} checks match"
    return (
        '<div class="ring-wrap">'
        f'<svg class="graph ring" viewBox="0 0 160 160" width="160" height="160" {FONT} role="img">'
        f'<circle cx="80" cy="80" r="62" fill="none" stroke="{PAPER_TINT}" stroke-width="16"/>'
        f'<circle class="g-draw" cx="80" cy="80" r="62" fill="none" stroke="{color}" stroke-width="16" '
        f'stroke-linecap="round" pathLength="100" stroke-dasharray="{pct:.1f} 100" transform="rotate(-90 80 80)"/>'
        f'<text x="80" y="88" text-anchor="middle" font-size="34" font-weight="700" fill="{INK}">{passed}'
        f'<tspan font-size="17" fill="{MUTED}" font-weight="500">/{total}</tspan></text></svg>'
        f'<div><div class="ring-verdict" style="color:{color}">{verdict}</div>'
        f'<div class="ring-sub">{_esc(sub)}</div></div></div>'
    )


# ---------------------------------------------------------------- day arc
def _dt(s) -> datetime | None:
    try:
        return datetime.fromisoformat(str(s))
    except (TypeError, ValueError):
        return None


def _clock(d: datetime) -> str:
    return d.strftime("%I:%M").lstrip("0") + d.strftime(" %p").lower().replace(" ", " ")


def day_arc(p: dict, lang: str, now: datetime | None = None) -> str:
    """The sun's path from sunrise to sunset, with the hours to avoid and the good hour marked on it."""
    rise, sett = _dt(p.get("sunrise")), _dt(p.get("sunset"))
    if not rise or not sett:
        return ""
    w, h, cx, cy, r = 660, 330, 330, 290, 236
    day = (sett - rise).total_seconds()

    def deg(t: datetime) -> float:  # -90 at sunrise (left), +90 at sunset (right)
        return -90 + 180 * max(0.0, min(1.0, (t - rise).total_seconds() / day))

    ta = lang == "ta"
    windows = [
        ("rahu_kalam", "ராகு காலம்" if ta else "Rahu Kalam", BAD, r),
        ("yamagandam", "எமகண்டம்" if ta else "Yamagandam", "#c46a1b", r),
        ("gulika", "குளிகை" if ta else "Gulika", MAROON, r),
        ("abhijit", "அபிஜித் (நல்ல நேரம்)" if ta else "Abhijit (good hour)", OK, r - 40),
    ]
    pad = 56  # room for the labels beside the arc ends
    parts = [f'<svg class="graph" viewBox="{-pad} 0 {w + 2 * pad} {h}" width="{w + 2 * pad}" height="{h}" {FONT} role="img">',
             f'<path d="{_arc(cx, cy, r, -90, 90)}" fill="none" stroke="{LINE}" stroke-width="18" stroke-linecap="round"/>',
             f'<path d="{_arc(cx, cy, r - 40, -90, 90)}" fill="none" stroke="{PAPER_TINT}" stroke-width="10" '
             f'stroke-dasharray="2 6"/>',
             f'<line x1="40" y1="{cy}" x2="{w - 40}" y2="{cy}" stroke="{LINE}" stroke-width="1.5"/>']
    # hour ticks
    t = rise.replace(minute=0, second=0, microsecond=0) + timedelta(hours=1)
    while t < sett:
        x0, y0 = _pt(cx, cy, r - 12, deg(t))
        x1, y1 = _pt(cx, cy, r + 12, deg(t))
        parts.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#fff" stroke-width="1.5"/>')
        t += timedelta(hours=1)
    for i, (key, name, color, rr) in enumerate(windows):
        win = p.get(key) or {}
        a, b = _dt(win.get("start")), _dt(win.get("end"))
        if not a or not b:
            continue
        d0, d1 = deg(a), deg(b)
        width = 18 if rr == r else 10
        parts.append(f'<path class="g-draw" style="--i:{i + 2}" pathLength="100" stroke-dasharray="100 100" '
                     f'd="{_arc(cx, cy, rr, d0, d1)}" fill="none" stroke="{color}" stroke-width="{width}" '
                     f'stroke-linecap="butt"><title>{_esc(name)}</title></path>')
        mid = (d0 + d1) / 2
        lr = rr + 34 if rr == r else rr - 34
        lx, ly = _pt(cx, cy, lr, mid)
        anchor = "middle" if abs(mid) < 25 else ("start" if mid > 0 else "end")
        if rr != r:
            anchor = "middle"
        parts.append(f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anchor}" font-size="13" font-weight="700" '
                     f'fill="{color}">{_esc(name)}</text>')
        parts.append(f'<text x="{lx:.1f}" y="{ly + 16:.1f}" text-anchor="{anchor}" font-size="12" '
                     f'fill="{MUTED}">{_clock(a)} {"முதல்" if ta else "to"} {_clock(b)}</text>')
    # sunrise / sunset labels
    parts.append(f'<text x="{cx - r}" y="{cy + 26}" text-anchor="middle" font-size="13" fill="{INK}">'
                 f'{"சூரிய உதயம்" if ta else "Sunrise"} {_clock(rise)}</text>')
    parts.append(f'<text x="{cx + r}" y="{cy + 26}" text-anchor="middle" font-size="13" fill="{INK}">'
                 f'{"அஸ்தமனம்" if ta else "Sunset"} {_clock(sett)}</text>')
    if now and now.tzinfo is None and rise.tzinfo is not None:
        now = now.replace(tzinfo=rise.tzinfo)
    if now and rise <= now <= sett:
        sx, sy = _pt(cx, cy, r, deg(now))
        parts.append(f'<circle class="g-pulse" cx="{sx:.1f}" cy="{sy:.1f}" r="15" fill="{GOLD}" opacity=".35"/>')
        parts.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="9" fill="{GOLD}" stroke="#fff" stroke-width="2"/>')
        parts.append(f'<text x="{cx}" y="{cy - 60}" text-anchor="middle" font-size="13" fill="{MUTED}">'
                     f'{"இப்போது" if ta else "Now"}</text>')
        parts.append(f'<text x="{cx}" y="{cy - 36}" text-anchor="middle" font-size="22" font-weight="700" '
                     f'fill="{INK}">{_clock(now)}</text>')
    else:
        x, y = cx, cy - 40
        parts.append(f'<circle cx="{x}" cy="{y - 10}" r="12" fill="{GOLD}" opacity=".85"/>')
    parts.append("</svg>")
    return "".join(parts)


__all__ = ["sky_wheel", "planet_key", "life_timeline", "chapter_steps", "score_ring", "day_arc", "SHORT"]


# ---------------------------------------------------------------- marriage: papa samyam bars
def papa_bars(bride: dict, groom: dict, lang: str, w: int = 760) -> str:
    """Two stacked bars (points from Lagna, Moon, Venus) for the bride and the groom. w=340 for phones."""
    ta = lang == "ta"
    narrow = w < 500
    h, left, top, bar_h, gap = 168, ((100 if ta else 78) if narrow else 120), 22, 34, 22
    scale = (w - left - (34 if narrow else 60)) / 15.0  # 5 hard planets x 3 references
    seg_colors = {"lagna": PEACOCK, "moon": GOLD, "venus": MAROON}
    seg_names = {"lagna": "லக்னம்" if ta else "From Lagna", "moon": "சந்திரன்" if ta else "From Moon",
                 "venus": "சுக்கிரன்" if ta else "From Venus"}
    parts = [f'<svg class="graph" viewBox="0 0 {w} {h}" width="{w}" height="{h}" {FONT} role="img">']
    for k in range(0, 16, 3):
        x = left + k * scale
        parts.append(f'<line x1="{x:.1f}" y1="{top - 6}" x2="{x:.1f}" y2="{top + 2 * bar_h + gap + 6}" '
                     f'stroke="{LINE}" stroke-dasharray="3 4"/>')
        parts.append(f'<text x="{x:.1f}" y="{top + 2 * bar_h + gap + 22}" text-anchor="middle" font-size="12" '
                     f'fill="{MUTED}">{k}</text>')
    for row, (who, data) in enumerate((("மணமகள்" if ta else "Bride", bride), ("மணமகன்" if ta else "Groom", groom))):
        y = top + row * (bar_h + gap)
        parts.append(f'<text x="{left - 14}" y="{y + bar_h / 2 + 5:.1f}" text-anchor="end" font-size="14" '
                     f'font-weight="700" fill="{INK}">{_esc(who)}</text>')
        x = left
        for i, ref in enumerate(("lagna", "moon", "venus")):
            n = sum(r[ref]["point"] for r in data["rows"])
            if n:
                parts.append(f'<rect class="g-grow" style="--i:{row * 3 + i}" x="{x:.1f}" y="{y}" '
                             f'width="{n * scale - 2:.1f}" height="{bar_h}" rx="6" fill="{seg_colors[ref]}">'
                             f'<title>{_esc(seg_names[ref])}: {n}</title></rect>')
                if n * scale > 26:
                    parts.append(f'<text x="{x + n * scale / 2 - 1:.1f}" y="{y + bar_h / 2 + 5:.1f}" '
                                 f'text-anchor="middle" font-size="13" font-weight="700" fill="#fff">{n}</text>')
            x += n * scale
        parts.append(f'<text x="{x + 10:.1f}" y="{y + bar_h / 2 + 6:.1f}" font-size="17" font-weight="800" '
                     f'fill="{INK}">{data["total"]}</text>')
    lx = left
    if narrow:
        lx = 8
    for ref in ("lagna", "moon", "venus"):
        parts.append(f'<rect x="{lx}" y="{h - 14}" width="12" height="12" rx="3" fill="{seg_colors[ref]}"/>')
        parts.append(f'<text x="{lx + 17}" y="{h - 4}" font-size="12.5" fill="{MUTED}">{_esc(seg_names[ref])}</text>')
        lx += 104 if narrow else 150
    parts.append("</svg>")
    return "".join(parts)


# ---------------------------------------------------------------- marriage: dasa sandhi lanes
def dasa_lanes(bride_periods: list[dict], groom_periods: list[dict], start: datetime, end: datetime,
               close: list[dict], lang: str, w: int = 760) -> str:
    """Both partners' life periods side by side over the checked years; close changes shaded red. w=340 for phones."""
    ta = lang == "ta"
    narrow = w < 500
    h, left, right, top, lane_h, gap = 182, ((100 if ta else 72) if narrow else 110 if ta else 96), 14, 24, 40, 16
    inner = w - left - right

    def x_of(d: datetime) -> float:
        frac = (d - start).total_seconds() / (end - start).total_seconds()
        return left + max(0.0, min(1.0, frac)) * inner

    parts = [f'<svg class="graph" viewBox="0 0 {w} {h}" width="{w}" height="{h}" {FONT} role="img">']
    for c in close:
        a, b = sorted([c["bride"]["at"], c["groom"]["at"]])
        x0, x1 = x_of(a), x_of(b)
        parts.append(f'<rect class="g-fade" x="{x0 - 6:.1f}" y="{top - 8}" width="{max(x1 - x0, 0) + 12:.1f}" '
                     f'height="{2 * lane_h + gap + 16}" rx="8" fill="{BAD_SOFT}" stroke="{BAD}" stroke-dasharray="4 3"/>')
    for row, (who, periods) in enumerate((("மணமகள்" if ta else "Bride", bride_periods),
                                          ("மணமகன்" if ta else "Groom", groom_periods))):
        y = top + row * (lane_h + gap)
        parts.append(f'<text x="{left - 12}" y="{y + lane_h / 2 + 5:.1f}" text-anchor="end" font-size="14" '
                     f'font-weight="700" fill="{INK}">{_esc(who)}</text>')
        k = 0
        for p in periods:
            s, e = p["start"], p["end"]
            if e <= start or s >= end:
                continue
            x0, x1 = x_of(max(s, start)), x_of(min(e, end))
            color = PLANET_COLORS.get(p["lord"], PEACOCK)
            parts.append(f'<rect class="g-grow" style="--i:{row * 4 + k}" x="{x0:.1f}" y="{y}" '
                         f'width="{max(x1 - x0 - 2, 1):.1f}" height="{lane_h}" rx="7" fill="{color}" opacity=".9">'
                         f'<title>{_esc(planet_label(p["lord"], lang))}: {s:%d %b %Y} to {e:%d %b %Y}</title></rect>')
            if x1 - x0 > (len(planet_label(p["lord"], lang)) * 7.5 + 8):
                parts.append(f'<text x="{(x0 + x1) / 2:.1f}" y="{y + lane_h / 2 + 5:.1f}" text-anchor="middle" '
                             f'font-size="13" font-weight="700" fill="#fff">{_esc(planet_label(p["lord"], lang))}</text>')
            k += 1
    base = top + 2 * lane_h + gap + 12
    years = max(1, round((end - start).days / 365.25))
    step = (3 if narrow else 2) if years > 8 else 1
    for i in range(0, years + 1, step):
        d = start + timedelta(days=365.25 * i)
        x = x_of(d)
        parts.append(f'<line x1="{x:.1f}" y1="{base}" x2="{x:.1f}" y2="{base + 6}" stroke="{MUTED}"/>')
        parts.append(f'<text x="{x:.1f}" y="{base + 21}" text-anchor="middle" font-size="12" fill="{MUTED}">{d:%Y}</text>')
    parts.append("</svg>")
    return "".join(parts)


def responsive(draw, *args, **kw) -> str:
    """A wide drawing for desktops and a narrow one for phones; CSS shows one of them."""
    return (f'<div class="g-wide">{draw(*args, **kw)}</div>'
            f'<div class="g-narrow">{draw(*args, w=340, **kw)}</div>')
