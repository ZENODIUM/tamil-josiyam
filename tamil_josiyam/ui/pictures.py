"""Small pictures for things that can be drawn: the yoni animal, the sign, the element,
and the app's mascot (a rishi in meditation). Line art in the app's colours; inline SVG so
nothing loads from outside. Animal credits: assets/animals/CREDITS.md.
"""

from __future__ import annotations

import functools
import pathlib

from tamil_josiyam.ui.theme import PEACOCK, PEACOCK_DEEP

ANIMALS = pathlib.Path(__file__).with_name("assets") / "animals"

# 24x24 stroke glyphs for the twelve signs
_SIGN_PATHS = {
    "Aries": "M12 21V10M12 10c0-5-2-7-4.5-7S3.5 5 3.5 7.5 5.5 11 7.5 11M12 10c0-5 2-7 4.5-7s4 2 4 4.5-2 3.5-4 3.5",
    "Taurus": "M4 3.5c1 4 4 6.5 8 6.5s7-2.5 8-6.5M12 10a5.5 5.5 0 1 1 0 11 5.5 5.5 0 0 1 0-11Z",
    "Gemini": "M5 4c4 1.5 10 1.5 14 0M5 20c4-1.5 10-1.5 14 0M9 5v14M15 5v14",
    "Cancer": "M20 8.5C17.5 5.5 13 4.5 9 5.5M4 15.5c2.5 3 7 4 11 3M7.5 6.5a2.6 2.6 0 1 1 0 5.2 2.6 2.6 0 0 1 0-5.2ZM16.5 12.3a2.6 2.6 0 1 1 0 5.2 2.6 2.6 0 0 1 0-5.2Z",
    "Leo": "M7 12.5a3 3 0 1 1 0 6 3 3 0 0 1 0-6ZM10 15.5C10 9 10 4 14.5 4s5 4 3 8-3.5 6-1.5 8 4 0 4 0",
    "Virgo": "M3.5 7c1-1.2 3-1.2 3 1v11M6.5 8c0-2.5 4-2.5 4 0v11M10.5 8c0-2.5 4-2.5 4 0v8.5c0 2.5 2.5 3.5 5 .5M14.5 13c2-2.5 5.5-1.5 4.5 2",
    "Libra": "M4 19.5h16M4 15.5h5.2a3.6 3.6 0 1 1 5.6 0H20",
    "Scorpio": "M3.5 7c1-1.2 3-1.2 3 1v11M6.5 8c0-2.5 4-2.5 4 0v11M10.5 8c0-2.5 4-2.5 4 0v9.5c0 1 .8 1.5 1.8 1.5h3.7M18 16.5l2.5 2.5-2.5 2.5",
    "Sagittarius": "M5 19 19 5M12.5 5H19v6.5M7.5 11.5l5 5",
    "Capricorn": "M3.5 5.5l3 11 3.5-11v9c0 3.5 2.5 5.5 5.5 5.5a3 3 0 1 0-3-3",
    "Aquarius": "M3 10l3-3 3 3 3-3 3 3 3-3 3 3M3 17l3-3 3 3 3-3 3 3 3-3 3 3",
    "Pisces": "M6 3.5c4 4.5 4 12.5 0 17M18 3.5c-4 4.5-4 12.5 0 17M5 12h14",
}

_ELEMENT_PATHS = {
    "fire": "M12 3c3 4 6.5 6 6.5 11a6.5 6.5 0 0 1-13 0c0-3 1.8-5 3-6.2 0 3 1 4.4 2.5 4.6C11 9.4 10 6.4 12 3Z",
    "earth": "M2.5 19.5 9 8.5l4 6.2 2.5-3.7 6 8.5ZM7 12.5l2 1.5 1.5-1",
    "air": "M3 9h11a3 3 0 1 0-3-3M3 14h15a3 3 0 1 1-3 3M3 19h7",
    "water": "M12 3c4 5 6.5 8.5 6.5 11.5a6.5 6.5 0 0 1-13 0C5.5 11.5 8 8 12 3ZM9 15a3 3 0 0 0 3 3",
}


def _stroke_icon(path: str, size: int, color: str, label: str) -> str:
    return (f'<svg class="pic" width="{size}" height="{size}" viewBox="0 0 24 24" role="img" aria-label="{label}">'
            f'<path d="{path}" fill="none" stroke="{color}" stroke-width="1.8" stroke-linecap="round" '
            'stroke-linejoin="round"/></svg>')


def sign_glyph(sign: str, size: int = 20, color: str = PEACOCK) -> str:
    path = _SIGN_PATHS.get(sign)
    return _stroke_icon(path, size, color, sign) if path else ""


def element_icon(element: str, size: int = 20, color: str = PEACOCK) -> str:
    path = _ELEMENT_PATHS.get(element)
    return _stroke_icon(path, size, color, element) if path else ""


@functools.lru_cache(maxsize=None)
def _animal_body(name: str) -> str:
    f = ANIMALS / f"{name}.svg"
    if not f.exists():
        return ""
    s = f.read_text(encoding="utf-8")
    return s[s.index(">") + 1:s.rindex("</svg>")]


_WIDE = {"Mongoose": ("0 176 512 200", 1.7)}


def animal(name: str, size: int = 28, color: str = PEACOCK_DEEP) -> str:
    """Silhouette of a yoni animal ('Horse', 'Elephant', ... as in the nakshatra table)."""
    body = _animal_body(name)
    if not body:
        return ""
    # long, low animals get a wider box so they are not drawn tiny
    box, width = _WIDE.get(name, ("0 0 512 512", 1.0))
    return (f'<svg class="pic" width="{round(size * width)}" height="{size}" viewBox="{box}" fill="{color}" '
            f'role="img" aria-label="{name}">{body}</svg>')


_SKIN, _SKIN_D, _ROBE, _ROBE_D, _HAIR, _HAIR_D = "#e3a874", "#c98a57", "#d9822b", "#b5651d", "#f3eee2", "#d8cfbd"
_HALO, _SEAT, _BEAD, _LID = "#e9c46a", "#b07d16", "#6b3416", "#4a2a17"


def rishi_svg(size: int = 120, halo: bool = True, on_paper: bool = False) -> str:
    """The mascot: a white-haired rishi in meditation on a lotus, with vibhuti, a red pottu,
    a rudraksha mala and a saffron cloth. Flat shapes, no gradients."""
    hair_line = f' stroke="{_HAIR_D}" stroke-width="1.4"' if on_paper else ""
    back = "".join(f'<path d="M{x - 15} 178Q{x} 150 {x + 15} 178Z"/>' for x in (34, 58, 82, 100, 118, 142, 166))
    front = "".join(f'<path d="M{x - 13} 184Q{x} 164 {x + 13} 184Z"/>' for x in (46, 73, 100, 127, 154))
    beads = "".join(f'<circle cx="{x}" cy="{y}" r="2.3"/>' for x, y in
                    [(84, 96), (85.5, 103), (88, 109.5), (91.5, 115), (95.6, 118.6), (100, 120), (104.4, 118.6),
                     (108.5, 115), (112, 109.5), (114.5, 103), (116, 96)])
    ring = ""
    if halo:
        ring = (f'<circle cx="100" cy="64" r="44" fill="{_HALO}" opacity="{".08" if on_paper else ".14"}"/>'
                f'<circle cx="100" cy="64" r="44" fill="none" stroke="{_HALO}" stroke-width="1.6" '
                'stroke-dasharray="2 5" opacity=".8"/>')
    arm = f'fill="{_SKIN}" stroke="{_SKIN_D}" stroke-width="1.6" stroke-linejoin="round"'
    return (
        f'<svg class="rishi" xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
        f'viewBox="0 0 200 200" role="img" aria-label="rishi">{ring}'
        f'<g fill="{_HALO}" opacity=".9">{back}</g>'
        f'<ellipse cx="100" cy="185" rx="80" ry="7" fill="{_SEAT}"/>'
        f'<path fill="{_HAIR}"{hair_line} d="M84 56C74 72 72 92 66 104L82 99ZM116 56C126 72 128 92 134 104L118 99Z"/>'
        f'<path fill="{_SKIN}" d="M70 95C82 86 118 86 130 95C138 104 139 126 135 148H65C61 126 62 104 70 95Z"/>'
        f'<path fill="{_ROBE}" d="M76 92L92 91L136 140L132 150L118 150Z"/>'
        f'<path {arm} d="M71 95C59 101 55 121 58 136C60 145 70 150 88 148L90 139C79 140 70 135 70 127C70 115 74 105 79 99Z"/>'
        f'<path {arm} d="M129 95C141 101 145 121 142 136C140 145 130 150 112 148L110 139C121 140 130 135 130 127C130 115 126 105 121 99Z"/>'
        f'<path fill="{_ROBE}" d="M36 170C38 148 66 139 100 143C134 139 162 148 164 170C140 180 60 180 36 170Z"/>'
        f'<path fill="none" stroke="{_ROBE_D}" stroke-width="2" stroke-linecap="round" d="M56 163Q100 151 144 163M70 172Q100 166 130 172"/>'
        f'<ellipse cx="70" cy="154" rx="11" ry="5" transform="rotate(-12 70 154)" fill="{_SKIN}"/>'
        f'<ellipse cx="130" cy="154" rx="11" ry="5" transform="rotate(12 130 154)" fill="{_SKIN}"/>'
        f'<ellipse cx="100" cy="145" rx="17" ry="6.5" fill="{_SKIN}" stroke="{_SKIN_D}" stroke-width="1.4"/>'
        f'<path fill="none" stroke="{_SKIN_D}" stroke-width="1.3" stroke-linecap="round" d="M89 145Q100 141 111 145"/>'
        f'<rect x="92" y="78" width="16" height="14" rx="4" fill="{_SKIN_D}"/>'
        f'<ellipse cx="83" cy="64" rx="4" ry="6" fill="{_SKIN_D}"/><ellipse cx="117" cy="64" rx="4" ry="6" fill="{_SKIN_D}"/>'
        f'<ellipse cx="100" cy="63" rx="17" ry="20" fill="{_SKIN}"/>'
        f'<ellipse cx="100" cy="37" rx="10" ry="8.5" fill="{_HAIR}"{hair_line}/>'
        f'<path fill="{_HAIR_D}" d="M91 41H109V44H91Z"/>'
        f'<path fill="{_HAIR}"{hair_line} d="M83 60C82 45 92 42 100 42S118 45 117 60C113 51 106 48 100 48S87 51 83 60Z"/>'
        f'<path fill="{_HAIR}"{hair_line} d="M83.5 64C85 88 93 102 100 108C107 102 115 88 116.5 64C113 76 107 79 100 79S87 76 83.5 64Z"/>'
        f'<path fill="{_HAIR_D}" d="M91 74Q100 69 109 74Q100 77.5 91 74Z"/>'
        f'<path fill="none" stroke="{_LID}" stroke-width="1.7" stroke-linecap="round" d="M88.5 63Q92.5 66 96.5 63M103.5 63Q107.5 66 111.5 63"/>'
        '<path stroke="#ffffff" stroke-width="1.5" stroke-linecap="round" d="M90.5 51.5H109.5M90 54.5H110M90.5 57.5H109.5"/>'
        '<circle cx="100" cy="54.5" r="1.9" fill="#c0392b"/>'
        f'<g fill="{_BEAD}">{beads}</g>'
        f'<g fill="{_HALO}">{front}</g></svg>'
    )


def rishi_on_paper(size: int = 96) -> str:
    """The mascot drawn for light backgrounds (empty states, PDF)."""
    return rishi_svg(size, on_paper=True)
