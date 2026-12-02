"""PDF reports for a horoscope and for a marriage match, in English or Tamil.

The text is not written twice: the same HTML the app shows is turned into simple PDF
blocks (headings, paragraphs, points, tables), so screen and paper always say the same
thing. Charts are drawn directly. Tamil needs text shaping (uharfbuzz), and fpdf2's
fallback fonts do not work with shaping, so one merged font holds Latin and Tamil
(scripts/build_pdf_fonts.py).
"""

from __future__ import annotations

import io
import pathlib
import re
from datetime import datetime
from html import unescape
from html.parser import HTMLParser

from fpdf import FPDF
from fpdf.fonts import FontFace

from tamil_josiyam.data.rasis import RASIS
from tamil_josiyam.engine.about_you import about_you
from tamil_josiyam.engine.life_reading import read_area, read_life
from tamil_josiyam.ui import about_view, details_view, life_view, match_view, plain
from tamil_josiyam.ui.pictures import rishi_on_paper
from tamil_josiyam.ui.i18n import planet_label, rasi_label
from tamil_josiyam.ui.theme import BAD, GOLD_TEXT, OK, PEACOCK_DEEP

FONTS = pathlib.Path(__file__).with_name("assets") / "fonts"
TONE = {"good": OK, "bad": BAD, "warn": GOLD_TEXT, "": "#5b6b6e"}
MUTED = "#5b6b6e"
INK = "#1d2a2c"

# ---------------------------------------------------------------- HTML to blocks
_SKIP = {"tip-body", "ac-btn", "ac-ic", "mark", "pips", "hero-art", "now"}
_HEAD = {"ac-sub", "c-head", "simple-label", "th-h", "mt-name"}
_SEP = " · "
_SAY = {  # a tick or cross on screen becomes words on paper
    "check": {True: ("matches", "பொருந்துகிறது"), False: ("does not match", "பொருந்தவில்லை")},
    "mk": {True: ("applies", "பொருந்துகிறது"), False: ("does not apply", "பொருந்தவில்லை")},
}
_LIST_TONE = {"good": "good", "bad": "bad", "warn": "warn", "yes": "good", "no": "bad",
              "clear": "good", "caution": "warn", "concern": "bad"}


def _rgb(hexs: str) -> tuple[int, int, int]:
    h = hexs.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


class _Blocks(HTMLParser):
    """Our own markup only: details rows, points lists, sheets, check tiles."""

    def __init__(self, lang: str = "en") -> None:
        super().__init__(convert_charrefs=True)
        self.ta = lang == "ta"
        self.out: list[tuple] = []
        self.stack: list[tuple[str, set]] = []
        self.skip = 0
        self.cap: dict | None = None     # current text capture
        self.loose: list[str] = []
        self.table: dict | None = None
        self.cell: list[str] | None = None
        self.summary: dict | None = None

    # helpers
    def _flush_loose(self) -> None:
        text = " ".join("".join(self.loose).split())
        if text:
            self.out.append(("p", text, False))
        self.loose = []

    def _start_cap(self, kind: str, tag: str, **kw) -> None:
        self._flush_loose()
        self.cap = {"kind": kind, "tag": tag, "depth": len(self.stack), "text": [], **kw}

    def handle_starttag(self, tag, attrs):
        cls = set((dict(attrs).get("class") or "").split())
        if tag in ("br",):
            (self.cell if self.cell is not None else self.cap["text"] if self.cap else self.loose).append(" ")
            return
        if tag in ("img", "input", "hr", "meta", "link"):
            return
        self.stack.append((tag, cls))
        if self.skip or tag in ("svg", "style", "script") or cls & _SKIP:
            self.skip += 1
            return
        if self.table is not None:
            if tag == "tr":
                self.table["row"] = []
            elif tag == "thead":
                self.table["in_head"] = True
            elif tag in ("th", "td"):
                self.cell = []
            return
        if tag == "table":
            self._flush_loose()
            self.table = {"rows": [], "head": None, "kv": "kv" in cls, "row": None, "in_head": False,
                          "grp": [], "depth": len(self.stack)}
            return
        if self.cap is not None:
            if tag == "span" and "mk" in cls:
                self.cap["say"] = _SAY["mk"]["yes" in cls][self.ta]
                self.skip += 1
            elif (tag == "div" or cls & {"tag", "same"}) and "".join(self.cap["text"]).strip():
                self.cap["text"].append(_SEP)
            return
        if tag == "summary" and self.stack[-2:-1] and "acard" in self.stack[-2][1]:
            self._flush_loose()
            self.summary = {"title": [], "teaser": [], "word": [], "depth": len(self.stack), "into": None}
            return
        if self.summary is not None:
            if tag == "b":
                self.summary["into"] = "title"
            elif tag == "small":
                self.summary["into"] = "teaser"
            elif "ac-word" in cls:
                self.summary["into"] = "word"
            return
        if tag == "summary":  # the "why" fold
            self._start_cap("h4", tag)
        elif tag in ("h2", "h3", "h4") or cls & _HEAD:
            self._start_cap("h4", tag)
        elif tag == "li":
            self._start_cap("li", tag, tone=next((_LIST_TONE[c] for c in cls if c in _LIST_TONE), ""))
        elif tag == "div" and cls & {"check", "mtile"}:
            self._start_cap("li", tag, tone=next((_LIST_TONE[c] for c in cls if c in _LIST_TONE), ""))
            if "check" in cls:
                self.cap["say"] = _SAY["check"]["yes" in cls][self.ta]
        elif tag == "div" and "tf" in cls:
            self._start_cap("li", tag, tone="", pair=True)
        elif tag == "p":
            self._start_cap("p", tag, bold=bool(cls & {"ac-lead", "mc-verdict"}), muted=bool(cls & {"ac-note"}))

    def handle_endtag(self, tag):
        if tag in ("br", "img", "input", "hr", "meta", "link"):
            return
        if not self.stack:
            return
        while self.stack and self.stack[-1][0] != tag:
            self.stack.pop()
        if not self.stack:
            return
        depth = len(self.stack)
        self.stack.pop()
        if self.skip:
            self.skip -= 1
            return
        if self.table is not None:
            if tag in ("th", "td") and self.cell is not None:
                txt = " ".join("".join(self.cell).split())
                if self.table["row"] is not None:
                    self.table["row"].append(txt)
                self.cell = None
            elif tag == "tr":
                row = self.table["row"] or []
                if self.table["in_head"]:
                    self.table["head"] = row
                elif row:
                    self.table["rows"].append(row)
                self.table["row"] = None
            elif tag == "thead":
                self.table["in_head"] = False
            elif tag == "table" and depth == self.table["depth"]:
                t = self.table
                self.table = None
                self.out.append(("table", t["head"], t["rows"], t["kv"]))
            return
        if self.summary is not None:
            if tag == "summary" and depth == self.summary["depth"]:
                s = self.summary
                self.summary = None
                title = " ".join("".join(s["title"]).split())
                word = " ".join("".join(s["word"]).split())
                self.out.append(("h3", title + (f"  ·  {word}" if word else "")))
                teaser = " ".join("".join(s["teaser"]).split())
                if teaser:
                    self.out.append(("p", teaser, False, True))
            elif tag in ("b", "small", "span"):
                self.summary["into"] = None
            return
        if self.cap is not None and depth == self.cap["depth"] and tag == self.cap["tag"]:
            c = self.cap
            self.cap = None
            text = " ".join("".join(c["text"]).split())
            if not text:
                return
            if c.get("say"):
                text += _SEP + c["say"]
            if c["kind"] == "h4":
                self.out.append(("h4", text))
            elif c["kind"] == "li":
                self.out.append(("li", text, c.get("tone", "")))
            else:
                self.out.append(("p", text, c.get("bold", False), c.get("muted", False)))
            return
        if self.cap is None and tag in ("div", "details", "ul"):
            self._flush_loose()

    def handle_data(self, data):
        if self.skip:
            return
        if self.table is not None:
            if self.cell is not None:
                self.cell.append(data)
            return
        if self.summary is not None:
            into = self.summary["into"]
            if into:
                self.summary[into].append(data)
            return
        if self.cap is not None:
            if self.cap.get("pair") and self.stack and self.stack[-1][0] == "b":
                data = ": " + data
            self.cap["text"].append(data)
            return
        self.loose.append(data)

    def close(self):
        super().close()
        self._flush_loose()


def blocks(markup: str, lang: str = "en") -> list[tuple]:
    p = _Blocks(lang)
    p.feed(markup)
    p.close()
    return p.out


# ---------------------------------------------------------------- the PDF itself
_SI_POS = {  # South Indian chart: signs stay fixed; (column, row)
    "Pisces": (0, 0), "Aries": (1, 0), "Taurus": (2, 0), "Gemini": (3, 0),
    "Aquarius": (0, 1), "Cancer": (3, 1), "Capricorn": (0, 2), "Leo": (3, 2),
    "Sagittarius": (0, 3), "Scorpio": (1, 3), "Libra": (2, 3), "Virgo": (3, 3),
}
_ABBR = {"en": {"Sun": "Su", "Moon": "Mo", "Mars": "Ma", "Mercury": "Me", "Jupiter": "Ju", "Venus": "Ve",
                "Saturn": "Sa", "Rahu": "Ra", "Ketu": "Ke"},
         "ta": {"Sun": "சூரி", "Moon": "சந்", "Mars": "செவ்", "Mercury": "புத", "Jupiter": "குரு", "Venus": "சுக்",
                "Saturn": "சனி", "Rahu": "ராகு", "Ketu": "கேது"}}


class Report(FPDF):
    def __init__(self, lang: str, title: str) -> None:
        super().__init__(format="A4")
        self.lang = lang
        self.doc_title = title
        self.add_font("r", "", str(FONTS / "JosiyamReport-Regular.ttf"))
        self.add_font("r", "B", str(FONTS / "JosiyamReport-Bold.ttf"))
        # a line that starts in English would otherwise be shaped as Latin and drop Tamil vowel signs (ஜா -> ஜ)
        self.set_text_shaping(True, script="taml" if lang == "ta" else None, language="tam" if lang == "ta" else None)
        self.set_margins(16, 16, 16)
        self.set_auto_page_break(True, 18)
        self.set_title(title)
        self.set_creator("Tamil Josiyam")

    def footer(self) -> None:
        self.set_y(-12)
        self.set_font("r", "", 8)
        self.set_text_color(*_rgb(MUTED))
        note = ("பாரம்பரிய ஜோதிட வாசிப்பு; அறிவியல் முன்கணிப்போ ஆலோசனையோ அல்ல." if self.lang == "ta"
                else "Traditional astrology reading; not a scientific prediction or advice.")
        self.cell(0, 5, f"{self.doc_title} · {note}", align="L")
        self.cell(0, 5, str(self.page_no()), align="R")

    # text helpers
    def _w(self) -> float:
        return self.w - self.l_margin - self.r_margin

    def text_block(self, text: str, size: float = 10, bold: bool = False, color: str = INK, h: float = 5.2,
                   indent: float = 0) -> None:
        self.set_font("r", "B" if bold else "", size)
        self.set_text_color(*_rgb(color))
        self.set_x(self.l_margin + indent)
        self.multi_cell(self._w() - indent, h, text, new_x="LMARGIN", new_y="NEXT")

    def h1(self, text: str, sub: str = "") -> None:
        svg = rishi_on_paper(120)
        self.image(io.BytesIO(svg.encode("utf-8")), x=self.w - self.r_margin - 30, y=self.t_margin - 4, w=30)
        self.text_block(text, 20, True, PEACOCK_DEEP, 9)
        if sub:
            self.text_block(sub, 10.5, False, MUTED, 5.5)
        self.set_draw_color(*_rgb("#c8961e"))
        self.set_line_width(0.6)
        self.line(self.l_margin, self.get_y() + 2, self.l_margin + 40, self.get_y() + 2)
        self.ln(6)

    def h2(self, text: str) -> None:
        if self.get_y() > self.h - 50:
            self.add_page()
        self.ln(3)
        self.text_block(text, 14.5, True, PEACOCK_DEEP, 7)
        self.set_draw_color(*_rgb("#cfe2de"))
        self.set_line_width(0.3)
        self.line(self.l_margin, self.get_y() + 0.5, self.w - self.r_margin, self.get_y() + 0.5)
        self.ln(2.5)

    def point(self, text: str, tone: str = "") -> None:
        y = self.get_y()
        if y > self.h - 25:
            self.add_page()
            y = self.get_y()
        self.set_fill_color(*_rgb(TONE.get(tone, MUTED)))
        self.ellipse(self.l_margin + 1.2, y + 1.8, 1.6, 1.6, style="F")
        self.text_block(text, 10, False, INK, 5.2, indent=5)
        self.ln(0.6)

    def _widths(self, rows: list[list[str]], n: int) -> tuple[float, ...]:
        """Share the width by how long each column's text is, but never narrower than its
        longest word, so Tamil words are not split mid-letter."""
        want, floor = [1.0] * n, [1.0] * n
        for row in rows:
            if len(row) == 1:
                continue
            for i, c in enumerate(row[:n]):
                want[i] = max(want[i], min(self.get_string_width(c), 60))
                floor[i] = max(floor[i], max((self.get_string_width(w) for w in c.split()), default=0))
        room = self._w() - n * 2.8
        floor = [f + 1 for f in floor]
        extra = max(room - sum(floor), 0)
        grow = [max(w - f, 0) for w, f in zip(want, floor)]
        total = sum(grow) or 1
        return tuple(f + extra * g / total for f, g in zip(floor, grow))

    def grid(self, head: list[str] | None, rows: list[list[str]], kv: bool = False) -> None:
        if not rows:
            return
        n = max(len(r) for r in rows)
        size = 9 if n <= 4 else 8
        self.set_font("r", "", size)
        self.set_text_color(*_rgb(INK))
        self.set_draw_color(*_rgb("#cfe2de"))
        self.set_fill_color(255, 255, 255)
        widths = (40, 60) if kv and n == 2 else self._widths(([head] if head else []) + rows, n)
        with self.table(col_widths=widths, line_height=size * 0.55, padding=1.4,
                        first_row_as_headings=bool(head), text_align="LEFT",
                        headings_style=FontFace(emphasis="BOLD", color=_rgb(PEACOCK_DEEP), fill_color=_rgb("#e0eeeb")),
                        borders_layout="HORIZONTAL_LINES") as table:
            if head:
                r = table.row()
                for c in head + [""] * (n - len(head)):
                    r.cell(c)
            for row in rows:
                r = table.row()
                if len(row) == 1:  # group label row
                    r.cell(row[0], colspan=n, style=FontFace(emphasis="BOLD", color=_rgb(GOLD_TEXT)))
                    continue
                for c in row + [""] * (n - len(row)):
                    r.cell(c)
        self.ln(2)

    def flow(self, items: list[tuple]) -> None:
        for b in items:
            kind = b[0]
            if kind == "h3":
                if self.get_y() > self.h - 40:
                    self.add_page()
                self.ln(2)
                self.text_block(b[1], 12, True, PEACOCK_DEEP, 6)
            elif kind == "h4":
                self.ln(1)
                self.text_block(b[1], 10, True, GOLD_TEXT, 5.2)
            elif kind == "p":
                bold = b[2] if len(b) > 2 else False
                muted = b[3] if len(b) > 3 else False
                self.text_block(b[1], 9.5 if muted else 10, bold, MUTED if muted else INK, 5)
                self.ln(0.8)
            elif kind == "li":
                self.point(b[1], b[2])
            elif kind == "table":
                self.grid(b[1], b[2], b[3])

    def chart(self, x: float, y: float, size: float, chart: dict, title: str, sub: str = "") -> None:
        """South Indian square chart; signs stay fixed, Lagna box is shaded."""
        cell = size / 4
        ta = self.lang == "ta"
        lagna = chart["lagna"]["rasi"]
        by_sign: dict[str, list[str]] = {r["en"]: [] for r in RASIS}
        for p in chart["planets"]:
            mark = _ABBR["ta" if ta else "en"][p["planet"]] + ("(வ)" if ta and p.get("retrograde") and p["planet"] not in ("Rahu", "Ketu")
                                                                else "R" if p.get("retrograde") and p["planet"] not in ("Rahu", "Ketu") else "")
            by_sign[p["rasi"]].append(mark)
        self.set_draw_color(*_rgb("#b9cfcb"))
        self.set_line_width(0.3)
        for sign, (c, r) in _SI_POS.items():
            bx, by = x + c * cell, y + r * cell
            if sign == lagna:
                self.set_fill_color(*_rgb("#f7ecd0"))
                self.rect(bx, by, cell, cell, style="DF")
            else:
                self.rect(bx, by, cell, cell)
            self.set_font("r", "", 6.5)
            self.set_text_color(*_rgb(MUTED))
            self.set_xy(bx + 0.8, by + 0.6)
            self.cell(cell - 1.6, 3.2, rasi_label(sign, self.lang))
            lines = ([("லக்" if ta else "Asc")] if sign == lagna else []) + by_sign[sign]
            self.set_font("r", "B", 7.5)
            self.set_text_color(*_rgb(INK))
            for i, txt in enumerate(lines):
                self.set_xy(bx + 0.8, by + 4.2 + i * 3.4)
                self.cell(cell - 1.6, 3.4, txt)
        self.rect(x + cell, y + cell, 2 * cell, 2 * cell)
        self.set_xy(x + cell, y + cell * 1.6)
        self.set_font("r", "B", 9)
        self.set_text_color(*_rgb(PEACOCK_DEEP))
        self.multi_cell(2 * cell, 4.5, title, align="C", new_x="LMARGIN", new_y="NEXT")
        if sub:
            self.set_x(x + cell)
            self.set_font("r", "", 8)
            self.set_text_color(*_rgb(MUTED))
            self.multi_cell(2 * cell, 4, sub, align="C", new_x="LMARGIN", new_y="NEXT")


def _strip(html_text: str) -> str:
    text = re.sub(r'<span class="tip-body">.*?</span>', "", html_text)
    return " ".join(unescape(re.sub(r"<[^>]+>", " ", text)).split()).replace(" .", ".").replace(" ,", ",")


def _d9(rep: dict) -> dict:
    return {"lagna": {"rasi": rep["vargas"]["D9"]["lagna"]}, "planets": rep["vargas"]["D9"]["planets"]}


def _two_charts(pdf: Report, left: tuple, right: tuple) -> None:
    size = 84
    if pdf.get_y() > pdf.h - size - 30:
        pdf.add_page()
    y = pdf.get_y() + 2
    for (chart, title, sub), x in ((left, pdf.l_margin), (right, pdf.l_margin + size + 10)):
        pdf.chart(x, y, size, chart, title, sub)
    pdf.set_y(y + size + 5)


def _dasa_rows(rep: dict, lang: str) -> list[list[str]]:
    ta = lang == "ta"
    fmt = "%d.%m.%Y" if ta else "%d %b %Y"
    now = datetime.now()
    out = []
    for md in rep["dasa"]["periods"]:
        if md["end"] < now.replace(year=now.year - 1):
            continue
        out.append([planet_label(md["lord"], lang), md["start"].strftime(fmt), md["end"].strftime(fmt),
                    ("இப்போது" if ta else "now") if md["start"] <= now < md["end"] else ""])
    return out


def _sources(pdf: Report, ta: bool) -> None:
    pdf.h2("ஆதாரங்கள்" if ta else "Sources")
    for s in [
        "Phaladeepika (Mantreswara), tr. V. Subrahmanya Sastri, 1950: chapter 15 (house readings), chapter 5 (livelihood)",
        "Brihat Jataka (Varahamihira), tr. N. Chidambaram Aiyar, Madras 1905 (archive.org brihatjataka00varaiala): chapters 2, 10, 16, 17",
        "Brihat Parashara Hora Shastra: planet aspects, dignities, Vimshottari periods",
        "Tamil panchangam porutham rules, as listed for each check in the app",
        "Planet positions: JPL DE421 ephemeris via Skyfield, Lahiri ayanamsa",
    ]:
        pdf.point(s)


def horoscope_pdf(rep: dict, lang: str, name: str = "", place: str = "") -> bytes:
    ta = lang == "ta"
    ch = rep["chart"]
    born = datetime.fromisoformat(str(ch["person"]["dt_local"]))
    title = (f"{name} ஜாதகம்" if name else "ஜாதகம்") if ta else (f"Horoscope of {name}" if name else "Horoscope")
    pdf = Report(lang, title)
    pdf.add_page()
    when = born.strftime("%d.%m.%Y, %H:%M") if ta else born.strftime("%d %B %Y, %I:%M %p")
    pdf.h1(title, f"{when}{' · ' + place if place else ''}")

    pdf.h2("எளிய வார்த்தைகளில்" if ta else "In simple words")
    for line in plain.chart_summary(rep, lang):
        pdf.point(_strip(line))

    pdf.h2("ஜாதகக் கட்டங்கள்" if ta else "Charts")
    _two_charts(pdf, (ch, "ராசி" if ta else "Rasi (D1)", rasi_label(ch["lagna"]["rasi"], lang)),
                (_d9(rep), "நவாம்சம்" if ta else "Navamsa (D9)", rasi_label(rep["vargas"]["D9"]["lagna"], lang)))

    pdf.h2("பிறப்பு விவரங்கள் முழுமையாக" if ta else "Birth details in full")
    pdf.flow(blocks(details_view.render_details(rep, lang), lang))

    pdf.h2("உங்களைப் பற்றி மேலும்" if ta else "More about you")
    pdf.flow(blocks(about_view.render_about(about_you(rep), lang), lang))

    pdf.h2("வாழ்க்கைப் பகுதிகள்" if ta else "Your life, area by area")
    pdf.flow(blocks(life_view.render_areas(read_life(rep), lang), lang))

    pdf.h2("திசைகள்" if ta else "Main periods (Vimshottari dasa)")
    pdf.grid(["திசை", "தொடக்கம்", "முடிவு", ""] if ta else ["Period of", "From", "To", ""], _dasa_rows(rep, lang))

    _sources(pdf, ta)
    return bytes(pdf.output())


def match_pdf(bundle: dict, lang: str, names: tuple[str, str]) -> bytes:
    ta = lang == "ta"
    b, g, star, m = bundle["bride"], bundle["groom"], bundle["star"], bundle["match"]
    title = "திருமணப் பொருத்தம்" if ta else "Marriage match"
    pdf = Report(lang, title)
    pdf.add_page()
    pdf.h1(title, f"{names[0]} · {names[1]}")

    pdf.h2("எளிய வார்த்தைகளில்" if ta else "In simple words")
    for line in match_view.summary_lines(m, star, lang):
        pdf.point(_strip(line))

    pdf.h2("நட்சத்திரப் பொருத்தம்" if ta else "Star checks (porutham)")
    keys = ["dina", "gana", "mahendra", "sthree_deergha", "yoni", "rasi", "rasi_adhipathi", "vasya", "rajju", "vedha", "nadi"]
    pdf.flow(blocks(plain.porutham_checks(star, keys, lang), lang))

    full = match_view.render_full(m, b, g, lang)
    pdf.h2("முழு ஜாதகச் சோதனைகள்" if ta else "Full chart checks")
    pdf.flow(blocks(full["cards"], lang))
    pdf.flow(blocks(full["facts"], lang))

    pdf.h2("இருவரும் அருகருகே" if ta else "Side by side")
    pdf.flow(blocks(details_view.render_compare(b, g, lang, names), lang))
    _two_charts(pdf, (b["chart"], ("ராசி · " if ta else "Rasi · ") + names[0], ""),
                (g["chart"], ("ராசி · " if ta else "Rasi · ") + names[1], ""))
    _two_charts(pdf, (_d9(b), ("நவாம்சம் · " if ta else "Navamsa · ") + names[0], ""),
                (_d9(g), ("நவாம்சம் · " if ta else "Navamsa · ") + names[1], ""))

    start = datetime.combine(bundle.get("wedding") or datetime.now().date(), datetime.min.time().replace(hour=12))
    mb, mg = read_area("marriage", b, start), read_area("marriage", g, start)
    pdf.h2("ஒவ்வொரு ஜாதகத்திலும் திருமணம்" if ta else "Marriage in each chart")
    pdf.flow(blocks('<div class="areas">' + life_view.card(mb, lang, title_suffix=f" · {names[0]}")
                    + life_view.card(mg, lang, title_suffix=f" · {names[1]}") + "</div>", lang))
    pdf.h2("இருவரின் திருமணக் காலமும் ஒன்றாக வரும் ஆண்டுகள்" if ta else "Years when both marriage periods run together")
    pdf.flow(blocks(life_view.overlap_points(life_view.overlap(mb, mg), lang), lang))

    _sources(pdf, ta)
    return bytes(pdf.output())
