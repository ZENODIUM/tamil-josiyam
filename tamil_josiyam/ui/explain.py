"""'What does this word mean?' boxes built from the glossary.

The everyday one-liner comes first; the technical description sits behind a
second 'More detail' toggle so beginners are not buried in jargon.
"""

from __future__ import annotations

import streamlit as st

from tamil_josiyam.data.glossary import localize, lookup
from tamil_josiyam.ui.i18n import t
from tamil_josiyam.ui.plain import esc


def term_html(key: str, lang: str, this_chart: str | None = None, expanded: bool = False) -> str:
    rec = lookup(key)
    if not rec:
        return ""
    loc = localize(rec, lang)
    open_attr = " open" if expanded else ""
    easy = loc.get("easy") or loc["what"]
    body = f'<p class="term-easy">{esc(easy)}</p>'
    if this_chart:
        body += f'<p class="term-chart"><strong>{esc(t("in_this_chart", lang))}:</strong> {esc(this_chart)}</p>'
    more = (
        f"<p><strong>{esc(t('term_what', lang))}</strong><br>{esc(loc['what'])}</p>"
        f"<p><strong>{esc(t('term_tells', lang))}</strong><br>{esc(loc['tells'])}</p>"
    )
    if loc["aliases"]:
        more += (
            f'<p class="term-also">{esc(t("also_called", lang))}: '
            f"{esc(', '.join(str(a) for a in loc['aliases'][:12]))}</p>"
        )
    body += f'<details class="term-more"><summary>{esc(t("more_detail", lang))}</summary>{more}</details>'
    return (
        f'<details class="term-drop"{open_attr}>'
        f"<summary>{esc(loc['label'])}</summary>{body}</details>"
    )


_STYLE = """
<style>
.term-list { display: grid; gap: 8px; }
.term-drop {
    background: #ffffff; border-radius: 14px; padding: 0.7rem 1rem;
    box-shadow: 0 1px 2px rgba(70,50,20,.05), 0 6px 18px -12px rgba(70,50,20,.2);
    font-family: "Catamaran", "Noto Sans Tamil", "Nirmala UI", sans-serif; color: #1d2327;
}
.term-drop > summary {
    cursor: pointer; color: #08343d; font-weight: 700; font-size: 1.04rem; list-style: none;
    display: flex; justify-content: space-between; align-items: center; gap: 8px;
}
.term-drop > summary::-webkit-details-marker { display: none; }
.term-drop > summary::after {
    content: "+"; color: #c8961e; font-size: 1.4rem; line-height: 1; font-weight: 400; transition: transform .2s;
}
.term-drop[open] > summary::after { transform: rotate(45deg); }
.term-drop p { margin: 0.45rem 0 0.2rem; font-size: 1rem; line-height: 1.6; }
.term-drop .term-easy { font-size: 1.04rem; }
.term-drop .term-chart { background: #fdf6e3; border-radius: 10px; padding: 0.45rem 0.7rem; }
.term-more { margin-top: 0.35rem; }
.term-more > summary { cursor: pointer; color: #5a6570; font-size: 0.92rem; }
.term-more p { color: #3b444b; font-size: 0.95rem; }
.term-also { color: #5a6570; font-size: 0.88rem !important; }
</style>
"""


def term_dropdown(key: str, lang: str, this_chart: str | None = None, expanded: bool = False) -> None:
    html = term_html(key, lang, this_chart=this_chart, expanded=expanded)
    if html:
        st.html(_STYLE + html)


def render_term_list(keys: list[str], lang: str) -> None:
    blob = "".join(term_html(k, lang) for k in keys)
    if blob:
        st.html(_STYLE + f'<div class="term-list">{blob}</div>')


def words_explained(keys: list[str], lang: str) -> None:
    """Collapsed 'Words on this page, explained' panel."""
    with st.expander(t("words_on_page", lang), icon=":material/menu_book:"):
        render_term_list(keys, lang)
