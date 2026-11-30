"""SVG charts generated only from engine numbers (spec §4)."""

from __future__ import annotations

from tamil_josiyam.data.rasis import RASIS, SOUTH_INDIAN_CELL_RASI
from tamil_josiyam.ui.i18n import current_lang, nak_label, planet_label, rasi_label, t

GLYPH = {
    "Sun": "Su", "Moon": "Mo", "Mars": "Ma", "Mercury": "Me",
    "Jupiter": "Ju", "Venus": "Ve", "Saturn": "Sa", "Rahu": "Ra", "Ketu": "Ke",
}

PALETTES = {
    "light": {
        "bg": "#fffcf7",
        "cell": "#fff8ee",
        "cell_alt": "#f3e6d4",
        "lagna": "#fde8d0",
        "center": "#f0e4d4",
        "stroke": "#c9a882",
        "stroke_lagna": "#9a3412",
        "text": "#1c1917",
        "muted": "#57534e",
        "bar": ["#9a3412", "#b45309", "#0f766e", "#1d4ed8"],
        "bar_text": "#fff7ed",
        "moon": "#1d4ed8",
        "lagna_dot": "#c2410c",
        "gf": "#166534",
        "fr": "#15803d",
        "n": "#a8a29e",
        "en": "#c2410c",
        "ge": "#991b1b",
        "undef": "#78716c",
        "self": "#e7e5e4",
        "cell_text": "#1c1917",
    },
    "dark": {
        "bg": "#1a120b",
        "cell": "#2b2118",
        "cell_alt": "#3d2914",
        "lagna": "#3d2914",
        "center": "#2a2018",
        "stroke": "#8a6a3a",
        "stroke_lagna": "#d4a017",
        "text": "#e8d5a3",
        "muted": "#f3e6c4",
        "bar": ["#7a1f1f", "#8a5a12", "#1f4d3a", "#1a365d"],
        "bar_text": "#fff6e0",
        "moon": "#c0d4ff",
        "lagna_dot": "#d4a017",
        "gf": "#1f4d3a",
        "fr": "#2d6a4f",
        "n": "#4a4033",
        "en": "#7a3a12",
        "ge": "#7a1f1f",
        "undef": "#333333",
        "self": "#2a2018",
        "cell_text": "#f3e6c4",
    },
}


def _pal(theme: str) -> dict:
    return PALETTES.get(theme, PALETTES["light"])


def south_indian_svg(chart: dict, width: int = 520, theme: str = "light", lang: str | None = None) -> str:
    lang = lang or current_lang()
    pal = _pal(theme)
    lagna = chart["lagna"]["rasi"]
    by_sign: dict[int, list[str]] = {i: [] for i in range(12)}
    for p in chart["planets"]:
        idx = next(r["index"] for r in RASIS if r["en"] == p["rasi"])
        mark = GLYPH[p["planet"]] + ("R" if p["retrograde"] else "")
        by_sign[idx].append(mark)
    lagna_idx = next(r["index"] for r in RASIS if r["en"] == lagna)
    by_sign[lagna_idx].insert(0, t("asc", lang))

    cell = width / 4
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{width}" viewBox="0 0 {width} {width}">',
        f'<rect width="100%" height="100%" fill="{pal["bg"]}"/>',
        f'<text x="10" y="18" fill="{pal["muted"]}" font-size="12">{t("south_svg", lang)}</text>',
    ]
    for i, rasi_idx in enumerate(SOUTH_INDIAN_CELL_RASI):
        r, c = divmod(i, 4)
        x, y = c * cell, r * cell + 22
        h = cell - 4
        if rasi_idx is None:
            parts.append(f'<rect x="{x+2}" y="{y}" width="{cell-4}" height="{h}" rx="10" fill="{pal["center"]}"/>')
            continue
        rasi = RASIS[rasi_idx]
        fill = pal["lagna"] if rasi_idx == lagna_idx else pal["cell"]
        stroke = pal["stroke_lagna"] if rasi_idx == lagna_idx else pal["stroke"]
        parts.append(
            f'<rect x="{x+2}" y="{y}" width="{cell-4}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
        )
        label = rasi_label(rasi["en"], lang)
        parts.append(f'<text x="{x+8}" y="{y+16}" fill="{pal["text"]}" font-size="11">{label}</text>')
        labels = by_sign[rasi_idx]
        for j, lab in enumerate(labels):
            parts.append(
                f'<text x="{x+8}" y="{y+34+j*14}" fill="{pal["text"]}" font-size="12">{lab}</text>'
            )
    parts.append("</svg>")
    return "\n".join(parts)


def north_indian_svg(chart: dict, width: int = 520, theme: str = "light", lang: str | None = None) -> str:
    lang = lang or current_lang()
    pal = _pal(theme)
    lagna_idx = next(r["index"] for r in RASIS if r["en"] == chart["lagna"]["rasi"])
    by_house: dict[int, list[str]] = {h: [] for h in range(1, 13)}
    for p in chart["planets"]:
        by_house[p["house_whole_sign"]].append(GLYPH[p["planet"]] + ("R" if p["retrograde"] else ""))
    cx = cy = width / 2
    R = width * 0.42
    lagna_name = rasi_label(chart["lagna"]["rasi"], lang)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{width}">',
        f'<rect width="100%" height="100%" fill="{pal["bg"]}"/>',
        f'<polygon points="{cx},{cy-R} {cx+R},{cy} {cx},{cy+R} {cx-R},{cy}" fill="{pal["cell"]}" stroke="{pal["stroke_lagna"]}" stroke-width="2"/>',
        f'<line x1="{cx}" y1="{cy-R}" x2="{cx}" y2="{cy+R}" stroke="{pal["stroke"]}"/>',
        f'<line x1="{cx-R}" y1="{cy}" x2="{cx+R}" y2="{cy}" stroke="{pal["stroke"]}"/>',
        f'<line x1="{cx-R*0.5}" y1="{cy-R*0.5}" x2="{cx+R*0.5}" y2="{cy+R*0.5}" stroke="{pal["stroke"]}"/>',
        f'<line x1="{cx+R*0.5}" y1="{cy-R*0.5}" x2="{cx-R*0.5}" y2="{cy+R*0.5}" stroke="{pal["stroke"]}"/>',
        f'<text x="10" y="18" fill="{pal["muted"]}" font-size="12">{t("north_svg", lang)} {lagna_name}</text>',
    ]
    pos = {
        1: (cx, cy - R * 0.55), 2: (cx + R * 0.35, cy - R * 0.35),
        3: (cx + R * 0.55, cy), 4: (cx + R * 0.35, cy + R * 0.35),
        5: (cx, cy + R * 0.55), 6: (cx - R * 0.35, cy + R * 0.35),
        7: (cx - R * 0.55, cy), 8: (cx - R * 0.35, cy - R * 0.35),
        9: (cx - R * 0.18, cy - R * 0.18), 10: (cx + R * 0.18, cy - R * 0.18),
        11: (cx + R * 0.18, cy + R * 0.18), 12: (cx - R * 0.18, cy + R * 0.18),
    }
    for h, (x, y) in pos.items():
        rasi = RASIS[(lagna_idx + h - 1) % 12]
        labs = " ".join(by_house[h])
        rname = rasi_label(rasi["en"], lang)
        parts.append(f'<text x="{x}" y="{y}" fill="{pal["text"]}" font-size="11" text-anchor="middle">{h} {rname}</text>')
        parts.append(f'<text x="{x}" y="{y+14}" fill="{pal["muted"]}" font-size="11" text-anchor="middle">{labs}</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def dasa_gantt_svg(current: list[dict], width: int = 700, height: int = 160, theme: str = "light", lang: str | None = None) -> str:
    lang = lang or current_lang()
    pal = _pal(theme)
    if not current:
        return "<svg></svg>"
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">',
             f'<rect width="100%" height="100%" fill="{pal["bg"]}"/>',
             f'<text x="10" y="18" fill="{pal["muted"]}" font-size="12">{t("dasa_svg", lang)}</text>']
    for i, node in enumerate(current[:4]):
        y = 32 + i * 30
        parts.append(f'<rect x="10" y="{y}" width="{width-20}" height="24" rx="4" fill="{pal["bar"][i % 4]}"/>')
        lord = planet_label(node["lord"], lang)
        label = f"L{node['level']} {lord}  {node['start'][:10]} → {node['end'][:10]}"
        parts.append(f'<text x="20" y="{y+16}" fill="{pal["bar_text"]}" font-size="12">{label}</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def nakshatra_wheel_svg(chart: dict, width: int = 520, theme: str = "light", lang: str | None = None) -> str:
    import math
    lang = lang or current_lang()
    pal = _pal(theme)
    cx = cy = width / 2
    r_out, r_in = width * 0.46, width * 0.28
    moon_lon = next(p["sidereal_lon"] for p in chart["planets"] if p["planet"] == "Moon")
    lagna_lon = chart["lagna"]["lon"]
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{width}">',
        f'<rect width="100%" height="100%" fill="{pal["bg"]}"/>',
        f'<text x="10" y="18" fill="{pal["muted"]}" font-size="12">{t("wheel_svg", lang)}</text>',
    ]
    from tamil_josiyam.data.nakshatras import NAKSHATRAS
    for i, n in enumerate(NAKSHATRAS):
        a0 = math.radians(90 - n["start_deg"])
        a1 = math.radians(90 - n["end_deg"])
        x0o, y0o = cx + r_out * math.cos(a0), cy - r_out * math.sin(a0)
        x1o, y1o = cx + r_out * math.cos(a1), cy - r_out * math.sin(a1)
        x0i, y0i = cx + r_in * math.cos(a0), cy - r_in * math.sin(a0)
        x1i, y1i = cx + r_in * math.cos(a1), cy - r_in * math.sin(a1)
        fill = pal["cell_alt"] if i % 2 == 0 else pal["cell"]
        parts.append(
            f'<path d="M {x0o:.1f} {y0o:.1f} A {r_out:.1f} {r_out:.1f} 0 0 1 {x1o:.1f} {y1o:.1f} '
            f'L {x1i:.1f} {y1i:.1f} A {r_in:.1f} {r_in:.1f} 0 0 0 {x0i:.1f} {y0i:.1f} Z" '
            f'fill="{fill}" stroke="{pal["stroke"]}" stroke-width="0.6"/>'
        )
        amid = math.radians(90 - (n["start_deg"] + n["end_deg"]) / 2)
        tx = cx + (r_in + r_out) / 2 * math.cos(amid)
        ty = cy - (r_in + r_out) / 2 * math.sin(amid)
        short = nak_label(n["en"], lang)
        if lang != "ta":
            short = short[:4]
        else:
            short = short[:5]
        parts.append(
            f'<text x="{tx:.1f}" y="{ty:.1f}" fill="{pal["text"]}" font-size="7" text-anchor="middle">{short}</text>'
        )

    def _dot(lon, color, label):
        a = math.radians(90 - lon)
        x, y = cx + r_out * math.cos(a), cy - r_out * math.sin(a)
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{color}"/>')
        parts.append(f'<text x="{x+8:.1f}" y="{y+4:.1f}" fill="{color}" font-size="11">{label}</text>')

    _dot(moon_lon, pal["moon"], t("moon", lang))
    _dot(lagna_lon, pal["lagna_dot"], t("lagna", lang)[:3])
    parts.append("</svg>")
    return "\n".join(parts)


def grah_maitri_svg(maitri_rows: list[dict], width: int = 560, theme: str = "light", lang: str | None = None) -> str:
    lang = lang or current_lang()
    pal = _pal(theme)
    order = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
    cell = 64
    grid = {(r["from"], r["to"]): r["compound"] for r in maitri_rows}
    colors = {
        "great_friend": pal["gf"], "friend": pal["fr"], "neutral": pal["n"],
        "enemy": pal["en"], "great_enemy": pal["ge"], "undefined_classical": pal["undef"],
    }
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{width}">',
        f'<rect width="100%" height="100%" fill="{pal["bg"]}"/>',
        f'<text x="10" y="16" fill="{pal["muted"]}" font-size="12">{t("maitri_svg", lang)}</text>',
    ]
    for i, a in enumerate(order):
        head = planet_label(a, lang)
        short = head[:4] if lang == "ta" else a[:2]
        row = head[:5] if lang == "ta" else a[:3]
        parts.append(
            f'<text x="{30 + (i+1)*cell}" y="36" fill="{pal["text"]}" font-size="10" text-anchor="middle">{short}</text>'
        )
        parts.append(f'<text x="8" y="{52 + i*cell + 22}" fill="{pal["text"]}" font-size="10">{row}</text>')
        for j, b in enumerate(order):
            x, y = 30 + (j + 1) * cell - cell / 2, 40 + i * cell
            if a == b:
                fill = pal["self"]
                lab = "—"
                rel = None
            else:
                rel = grid.get((a, b), "neutral")
                fill = colors.get(rel, pal["n"])
                lab = {"great_friend": "GF", "friend": "Fr", "neutral": "N",
                       "enemy": "En", "great_enemy": "GE"}.get(rel, "?")
            parts.append(
                f'<rect x="{x}" y="{y}" width="{cell-4}" height="{cell-4}" fill="{fill}" stroke="{pal["stroke"]}"/>'
            )
            ink = "#fff7ed" if rel in {"great_friend", "friend", "enemy", "great_enemy"} else pal["cell_text"]
            parts.append(
                f'<text x="{x + (cell-4)/2}" y="{y + (cell-4)/2 + 4}" fill="{ink}" font-size="11" text-anchor="middle">{lab}</text>'
            )
    parts.append("</svg>")
    return "\n".join(parts)


def _esc(s) -> str:
    return (
        str(s).replace("&", "&amp;").replace("<", "&lt;")
        .replace(">", "&gt;").replace('"', "&quot;")
    )


def bars_svg(
    items: list[tuple[str, float]],
    title: str,
    *,
    width: int = 700,
    max_v: float | None = None,
    fill: str | None = None,
    theme: str = "light",
) -> str:
    pal = _pal(theme)
    fill = fill or pal["bar"][0]
    if not items:
        return "<svg></svg>"
    max_v = float(max_v if max_v is not None else max(v for _, v in items) or 1)
    row_h = 26
    height = 40 + len(items) * row_h
    inner = width - 170
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">',
        f'<rect width="100%" height="100%" fill="{pal["bg"]}"/>',
        f'<text x="10" y="18" fill="{pal["muted"]}" font-size="12">{_esc(title)}</text>',
    ]
    for i, (lab, val) in enumerate(items):
        y = 28 + i * row_h
        w = max(3.0, inner * (float(val) / max_v))
        parts.append(f'<text x="8" y="{y+14}" fill="{pal["text"]}" font-size="11">{_esc(lab)}</text>')
        parts.append(
            f'<rect x="118" y="{y+2}" width="{w:.1f}" height="16" rx="4" fill="{fill}"/>'
        )
        parts.append(
            f'<text x="{126 + w:.1f}" y="{y+14}" fill="{pal["muted"]}" font-size="11">{val:g}</text>'
        )
    parts.append("</svg>")
    return "\n".join(parts)


def ashtakavarga_bar_svg(named: dict, lang: str | None = None, theme: str = "light") -> str:
    lang = lang or current_lang()
    items = [(rasi_label(k, lang), float(v)) for k, v in named.items()]
    return bars_svg(items, t("sav_chart", lang), max_v=40, theme=theme)


def shadbala_bar_svg(planets: dict, lang: str | None = None, theme: str = "light") -> str:
    lang = lang or current_lang()
    items = [(planet_label(p, lang), float(row["total_virupa"])) for p, row in planets.items()]
    return bars_svg(items, t("shadbala_chart", lang), theme=theme)


def dasa_years_svg(periods: list[dict], lang: str | None = None, theme: str = "light") -> str:
    lang = lang or current_lang()
    items = [(planet_label(p["lord"], lang), round(float(p["years"]), 2)) for p in periods[:9]]
    return bars_svg(items, t("md_chart", lang), max_v=20, fill="#b45309", theme=theme)


def porutham_strip_svg(factors: dict, factor_keys: list[str], lang: str | None = None, theme: str = "light") -> str:
    pal = _pal(theme)
    lang = lang or current_lang()
    n = len(factor_keys)
    cell = 64
    width = max(420, 20 + n * cell)
    height = 88
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">',
        f'<rect width="100%" height="100%" fill="{pal["bg"]}"/>',
        f'<text x="10" y="16" fill="{pal["muted"]}" font-size="12">{_esc(t("porutham_chart", lang))}</text>',
    ]
    for i, k in enumerate(factor_keys):
        ok = bool((factors.get(k) or {}).get("match"))
        x = 12 + i * cell
        fill = pal["gf"] if ok else pal["ge"]
        parts.append(f'<rect x="{x}" y="26" width="{cell-8}" height="48" rx="8" fill="{fill}"/>')
        short = k.replace("_", " ")[:9]
        parts.append(
            f'<text x="{x + (cell-8)/2}" y="46" fill="#fff7ed" font-size="9" text-anchor="middle">{_esc(short)}</text>'
        )
        mark = t("yes", lang) if ok else t("no", lang)
        parts.append(
            f'<text x="{x + (cell-8)/2}" y="64" fill="#fff7ed" font-size="12" text-anchor="middle">{_esc(mark)}</text>'
        )
    parts.append("</svg>")
    return "\n".join(parts)


def muhurtham_score_svg(ranked: list[dict], lang: str | None = None, theme: str = "light") -> str:
    lang = lang or current_lang()
    items = [(r["date"][:10], float(r["score"])) for r in ranked[:21]]
    pal = _pal(theme)
    if not items:
        return "<svg></svg>"
    width, height = 720, 180
    pad_l, pad_b, pad_t = 48, 36, 28
    ys = [v for _, v in items]
    ymin, ymax = min(ys + [0]), max(ys + [1])
    span = (ymax - ymin) or 1
    inner_w = width - pad_l - 16
    inner_h = height - pad_t - pad_b
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">',
        f'<rect width="100%" height="100%" fill="{pal["bg"]}"/>',
        f'<text x="10" y="16" fill="{pal["muted"]}" font-size="12">{_esc(t("muhurtham_chart", lang))}</text>',
    ]
    n = len(items)
    bw = max(6, inner_w / max(n, 1) - 4)
    for i, (lab, val) in enumerate(items):
        x = pad_l + i * (inner_w / n)
        h = inner_h * ((val - ymin) / span)
        y = pad_t + inner_h - h
        fill = pal["gf"] if val >= 0 else pal["ge"]
        parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{max(h, 2):.1f}" rx="3" fill="{fill}"/>')
        if i % max(1, n // 7) == 0:
            parts.append(
                f'<text x="{x + bw/2:.1f}" y="{height-8}" fill="{pal["muted"]}" font-size="9" text-anchor="middle">{_esc(lab[5:])}</text>'
            )
    parts.append("</svg>")
    return "\n".join(parts)


def _parse_dt(s: str | None):
    if not s:
        return None
    from datetime import datetime
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None


def day_windows_svg(panch: dict, lang: str | None = None, theme: str = "light") -> str:
    pal = _pal(theme)
    lang = lang or current_lang()
    sr = _parse_dt(panch.get("sunrise"))
    ss = _parse_dt(panch.get("sunset"))
    if not sr or not ss or ss <= sr:
        return "<svg></svg>"
    span = (ss - sr).total_seconds()
    width, height = 720, 150
    bands = [
        ("rahu_kalam", pal["ge"], t("rahu_kalam", lang)),
        ("yamagandam", pal["en"], t("yamagandam", lang)),
        ("gulika", pal["lagna_dot"], t("gulika", lang)),
        ("abhijit", pal["gf"], t("abhijit", lang)),
    ]
    track_x = 118
    track = width - track_x - 12
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">',
        f'<rect width="100%" height="100%" fill="{pal["bg"]}"/>',
        f'<text x="10" y="16" fill="{pal["muted"]}" font-size="12">{_esc(t("day_windows", lang))}</text>',
        f'<rect x="{track_x}" y="28" width="{track}" height="16" rx="8" fill="{pal["cell_alt"]}" stroke="{pal["stroke"]}"/>',
    ]

    def _x(dt):
        return track_x + track * max(0.0, min(1.0, (dt - sr).total_seconds() / span))

    for i, (key, color, label) in enumerate(bands):
        win = panch.get(key) or {}
        a, b = _parse_dt(win.get("start")), _parse_dt(win.get("end"))
        y = 56 + i * 22
        parts.append(f'<text x="12" y="{y+11}" fill="{pal["text"]}" font-size="10">{_esc(label)}</text>')
        if not a or not b:
            continue
        x0, x1 = _x(a), _x(b)
        parts.append(f'<rect x="{x0:.1f}" y="{y}" width="{max(x1-x0, 3):.1f}" height="14" rx="4" fill="{color}"/>')
    parts.append(
        f'<text x="12" y="{height-8}" fill="{pal["muted"]}" font-size="10">{_esc(sr.strftime("%H:%M"))}</text>'
    )
    parts.append(
        f'<text x="{width-12}" y="{height-8}" fill="{pal["muted"]}" font-size="10" text-anchor="end">{_esc(ss.strftime("%H:%M"))}</text>'
    )
    parts.append("</svg>")
    return "\n".join(parts)


def gochara_bars_svg(transits: dict, lang: str | None = None, theme: str = "light") -> str:
    lang = lang or current_lang()
    order = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"]
    items = []
    for p in order:
        row = transits.get(p) or {}
        items.append((planet_label(p, lang), float(row.get("house_from_moon") or 0)))
    return bars_svg(items, t("gochara_chart", lang), max_v=12, fill="#0f766e", theme=theme)


def panchapakshi_slots_svg(slots: list[dict], lang: str | None = None, theme: str = "light") -> str:
    pal = _pal(theme)
    lang = lang or current_lang()
    colors = {
        "ruling": pal["gf"], "eating": pal["fr"], "walking": pal["moon"],
        "sleeping": pal["n"], "dying": pal["ge"],
    }
    items = []
    for s in slots:
        act = s.get("your_activity") or ""
        label = s.get("your_activity_ta") if lang == "ta" else act
        when = (s.get("start") or "")[11:16]
        items.append((f"{when} {label}", act))
    width = 720
    height = 36 + 22 * max(len(items), 1)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">',
        f'<rect width="100%" height="100%" fill="{pal["bg"]}"/>',
        f'<text x="10" y="16" fill="{pal["muted"]}" font-size="12">{_esc(t("pakshi_chart", lang))}</text>',
    ]
    for i, (lab, act) in enumerate(items):
        y = 26 + i * 22
        fill = colors.get(act, pal["n"])
        parts.append(f'<rect x="10" y="{y}" width="12" height="12" rx="3" fill="{fill}"/>')
        parts.append(f'<text x="30" y="{y+11}" fill="{pal["text"]}" font-size="11">{_esc(lab)}</text>')
    parts.append("</svg>")
    return "\n".join(parts)
