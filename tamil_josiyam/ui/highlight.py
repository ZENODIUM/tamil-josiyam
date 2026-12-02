"""Colour the important words in engine sentences, and bullet point helpers.

hl(text) escapes plain text, then wraps planet names in their own planet colour,
sign names in peacock, house numbers in gold, and strong / weak words in green
/ red. One regex pass, so a word is never wrapped twice.
"""

from __future__ import annotations

import html as _html
import re

from tamil_josiyam.data.rasis import RASIS
from tamil_josiyam.ui.art import PLANET_COLORS

_PLANETS_TA = {"Sun": "சூரியன்", "Moon": "சந்திரன்", "Mars": "செவ்வாய்", "Mercury": "புதன்",
               "Jupiter": "குரு", "Venus": "சுக்கிரன்", "Saturn": "சனி", "Rahu": "ராகு", "Ketu": "கேது"}
_GOOD = ["exalted", "own sign", "strong", "especially comfortable", "comfortable", "cancelled",
         "உச்சம்", "ஆட்சி", "வலுவான", "ரத்து"]
_BAD = ["debilitated", "combust", "weak", "afflicted", "hard house", "நீசம்", "அஸ்தங்கம்", "பலவீன"]

_TOKENS: dict[str, tuple[str, str]] = {}
for _en, _ta in _PLANETS_TA.items():
    _TOKENS[_en] = ("p", _en)
    _TOKENS[_ta] = ("p", _en)
for _r in RASIS:
    _TOKENS[_r["en"]] = ("s", "")
    _TOKENS[_r["tamil"]] = ("s", "")
for _w in _GOOD:
    _TOKENS[_w] = ("g", "")
for _w in _BAD:
    _TOKENS[_w] = ("b", "")

_words = sorted(_TOKENS, key=len, reverse=True)
# Tamil words take case endings (குருவின், பலவீனம்) and \w misses Tamil vowel signs, so match the block
_TA_TAIL = r"[\u0B80-\u0BFF]*"


def _token(tok: str) -> tuple[str, str]:
    if tok in _TOKENS or tok.lower() in _TOKENS:
        return _TOKENS.get(tok) or _TOKENS[tok.lower()]
    return next((_TOKENS[w] for w in _words if not w.isascii() and tok.startswith(w)), ("k", ""))


_RX = re.compile(
    r"(?P<house>\b[Hh]ouse \d{1,2}\b|\b\d{1,2}(?:st|nd|rd|th) house\b|\d{1,2}\s?ஆம் பாவ[஀-௿]*)"
    r"|(?P<word>" + "|".join(
        (r"\b" + re.escape(w) + r"\b") if w.isascii() else re.escape(w) + _TA_TAIL for w in _words
    ) + ")"
)


def esc(s) -> str:
    return _html.escape(str(s), quote=True)


def hl(text: str) -> str:
    """Escaped text with highlight spans. Safe for st.markdown(unsafe_allow_html=True)."""
    out, pos = [], 0
    raw = str(text)
    for m in _RX.finditer(raw):
        out.append(esc(raw[pos:m.start()]))
        tok = m.group(0)
        if m.group("house"):
            out.append(f'<span class="hl-h">{esc(tok)}</span>')
        else:
            kind, planet = _token(tok)
            if kind == "p":
                out.append(f'<span class="hl-p" style="color:{PLANET_COLORS[planet]}">{esc(tok)}</span>')
            else:
                out.append(f'<span class="hl-{kind}">{esc(tok)}</span>')
        pos = m.end()
    out.append(esc(raw[pos:]))
    return "".join(out)


# explicit marks for sentences built in the UI (inputs are already safe HTML or plain words)
def planet(name: str, label: str) -> str:
    return f'<span class="hl-p" style="color:{PLANET_COLORS.get(name, "#0d4f5c")}">{esc(label)}</span>'


def sign(label: str) -> str:
    return f'<span class="hl-s">{esc(label)}</span>'


def house(label: str) -> str:
    return f'<span class="hl-h">{esc(label)}</span>'


def good(label: str) -> str:
    return f'<span class="hl-g">{esc(label)}</span>'


def bad(label: str) -> str:
    return f'<span class="hl-b">{esc(label)}</span>'


def warn(label: str) -> str:
    return f'<span class="hl-w">{esc(label)}</span>'


def key(label: str) -> str:
    return f'<span class="hl-k">{esc(label)}</span>'


def points(items: list, cls: str = "") -> str:
    """Bullet list. items: html strings, or (html, tone) where tone is good / bad / warn."""
    lis = []
    for it in items:
        if not it:
            continue
        body, tone = (it if isinstance(it, tuple) else (it, ""))
        lis.append(f'<li class="{tone}">{body}</li>')
    return f'<ul class="pts {cls}">{"".join(lis)}</ul>' if lis else ""
