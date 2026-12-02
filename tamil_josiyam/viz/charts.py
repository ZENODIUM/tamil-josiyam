"""SVG charts generated only from engine numbers (spec §4)."""

from __future__ import annotations

from tamil_josiyam.data.rasis import RASIS, SOUTH_INDIAN_CELL_RASI
from tamil_josiyam.ui.i18n import current_lang, nak_label, planet_label, rasi_label, t

GLYPH = {
    "Sun": "Su", "Moon": "Mo", "Mars": "Ma", "Mercury": "Me",
    "Jupiter": "Ju", "Venus": "Ve", "Saturn": "Sa", "Rahu": "Ra", "Ketu": "Ke",
}

PALETTES = {
    "light": {  # matches ui/theme.py (peacock / maroon / zari gold on jasmine white)
        "bg": "#ffffff",
        "cell": "#fbf9f4",
        "cell_alt": "#f3efe5",
        "lagna": "#f7ecd0",
        "center": "#e3eff0",
        "stroke": "#d8cfba",
        "stroke_lagna": "#8c1d2f",
        "text": "#1d2327",
        "muted": "#5a6570",
        "bar": ["#0d4f5c", "#c8961e", "#8c1d2f", "#2f7a4b"],
        "bar_text": "#ffffff",
        "moon": "#26408b",
        "lagna_dot": "#8c1d2f",
        "gf": "#2f7a4b",
        "fr": "#5fa777",
        "n": "#c9c2b2",
        "en": "#d9822b",
        "ge": "#b0302a",
        "undef": "#8a939b",
        "self": "#ece7db",
        "cell_text": "#1d2327",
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


def south_indian_svg(chart: dict, width: int = 520, theme: str = "light", lang: str | None = None,
                     title: str | None = None) -> str:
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
        f'<svg xmlns="http://www.w3.org/2000/svg" font-family="Hind Madurai, Nirmala UI, sans-serif" width="{width}" height="{width + 24}" viewBox="0 0 {width} {width + 24}">',
        f'<rect width="100%" height="100%" fill="{pal["bg"]}"/>',
        f'<text x="10" y="18" fill="{pal["muted"]}" font-size="12">{t("south_svg", lang)}</text>',
    ]
    for i, rasi_idx in enumerate(SOUTH_INDIAN_CELL_RASI):
        r, c = divmod(i, 4)
        x, y = c * cell, r * cell + 22
        h = cell - 4
        if rasi_idx is None:
            if (r, c) == (1, 1):  # the four centre cells become one panel
                parts.append(
                    f'<rect x="{x+2}" y="{y}" width="{2*cell-4}" height="{2*cell-4}" rx="10" fill="{pal["center"]}"/>'
                    f'<text x="{x+cell:.1f}" y="{y+cell-8:.1f}" fill="{pal["muted"]}" font-size="13" '
                    f'text-anchor="middle">{title or t("rasi_chart", lang)}</text>'
                    f'<text x="{x+cell:.1f}" y="{y+cell+16:.1f}" fill="{pal["stroke_lagna"]}" font-size="17" '
                    f'font-weight="600" text-anchor="middle">{t("lagna", lang)}: {rasi_label(lagna, lang)}</text>'
                )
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
        f'<svg xmlns="http://www.w3.org/2000/svg" font-family="Hind Madurai, Nirmala UI, sans-serif" width="{width}" height="{width}" viewBox="0 0 {width} {width}">',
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


def nakshatra_wheel_svg(chart: dict, width: int = 520, theme: str = "light", lang: str | None = None) -> str:
    import math
    lang = lang or current_lang()
    pal = _pal(theme)
    cx = cy = width / 2
    r_out, r_in = width * 0.46, width * 0.28
    moon_lon = next(p["sidereal_lon"] for p in chart["planets"] if p["planet"] == "Moon")
    lagna_lon = chart["lagna"]["lon"]
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" font-family="Hind Madurai, Nirmala UI, sans-serif" width="{width}" height="{width}" viewBox="0 0 {width} {width}">',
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
            f'<text x="{tx:.1f}" y="{ty:.1f}" fill="{pal["text"]}" font-size="9" text-anchor="middle">{short}</text>'
        )

    def _dot(lon, color, label):
        a = math.radians(90 - lon)
        x, y = cx + r_out * math.cos(a), cy - r_out * math.sin(a)
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{color}"/>')
        # keep the label inside the frame: right-half labels grow leftwards
        tx, anchor = (x - 8, "end") if x > cx else (x + 8, "start")
        parts.append(f'<text x="{tx:.1f}" y="{y+4:.1f}" fill="{color}" font-size="11" text-anchor="{anchor}">{label}</text>')

    _dot(moon_lon, pal["moon"], t("moon", lang))
    _dot(lagna_lon, pal["lagna_dot"], t("lagna", lang))
    parts.append(
        f'<text x="{cx:.1f}" y="{cy - 6:.1f}" fill="{pal["muted"]}" font-size="12" text-anchor="middle">'
        f'{t("nakshatra", lang)}</text>'
        f'<text x="{cx:.1f}" y="{cy + 18:.1f}" fill="{pal["stroke_lagna"]}" font-size="20" font-weight="600" '
        f'text-anchor="middle">{nak_label(chart["moon_nakshatra"], lang) if chart.get("moon_nakshatra") else ""}</text>'
    )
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
        f'<svg xmlns="http://www.w3.org/2000/svg" font-family="Hind Madurai, Nirmala UI, sans-serif" width="{width}" height="{width}" viewBox="0 0 {width} {width}">',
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
                lab = ":"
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


