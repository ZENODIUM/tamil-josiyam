"""Streamlit dropdowns for glossary terms (native HTML details, no Material icons)."""

from __future__ import annotations

import streamlit as st

from tamil_josiyam.data.glossary import lookup, localize
from tamil_josiyam.ui.i18n import t


def _esc(s: str) -> str:
    return (
        str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def term_html(key: str, lang: str, this_chart: str | None = None, expanded: bool = False) -> str:
    rec = lookup(key)
    if not rec:
        return ""
    loc = localize(rec, lang)
    open_attr = " open" if expanded else ""
    extra = ""
    if loc.get("easy"):
        extra += (
            f'<p class="term-easy"><strong>{_esc(t("everyday_words", lang))}</strong><br>'
            f"{_esc(loc['easy'])}</p>"
        )
    extra += (
        f"<p><strong>{_esc(t('term_what'))}</strong><br>{_esc(loc['what'])}</p>"
        f"<p><strong>{_esc(t('term_tells'))}</strong><br>{_esc(loc['tells'])}</p>"
    )
    if loc["aliases"]:
        extra += (
            f'<p class="term-also">{_esc(t("also_called"))}: '
            f"{_esc(', '.join(str(a) for a in loc['aliases'][:12]))}</p>"
        )
    if this_chart:
        extra += (
            f"<p><strong>{_esc(t('in_this_chart'))}</strong><br>"
            f"{_esc(this_chart)}</p>"
        )
    return (
        f'<details class="term-drop"{open_attr}>'
        f"<summary>{_esc(loc['label'])} — {_esc(t('term_what_short'))}</summary>"
        f"{extra}</details>"
    )


_STYLE = """
<style>
.term-list { padding: 0.15rem 0.2rem 0.2rem 0.35rem; overflow: visible; }
.term-drop {
    background: #fffcf7;
    border: 1px solid #e7d8c4;
    border-radius: 12px;
    padding: 0.55rem 1rem 0.65rem 1.05rem;
    margin: 0.35rem 0.2rem 0.55rem 0.35rem;
    font-family: "Noto Sans Tamil", "Source Sans 3", "Nirmala UI", sans-serif;
    color: #1c1917;
    overflow: visible;
}
.term-drop summary {
    cursor: pointer;
    color: #7c2d12;
    font-weight: 600;
    list-style: none;
    position: relative;
    padding-left: 1.15rem;
    line-height: 1.4;
}
.term-drop summary::-webkit-details-marker { display: none; }
.term-drop summary::marker { content: ""; }
.term-drop summary::before {
    content: "▸";
    position: absolute;
    left: 0;
    top: 0;
    color: #9a3412;
    font-weight: 700;
}
.term-drop[open] summary { margin-bottom: 0.45rem; }
.term-drop[open] summary::before { content: "▾"; }
.term-drop p { margin: 0.35rem 0; font-weight: 400; font-size: 0.92rem; line-height: 1.5; }
.term-drop .term-also { color: #57534e; font-size: 0.8rem; }
.term-drop .term-easy { color: #1c1917; }
</style>
"""


def term_dropdown(key: str, lang: str, this_chart: str | None = None, expanded: bool = False) -> None:
    html = term_html(key, lang, this_chart=this_chart, expanded=expanded)
    if html:
        st.html(_STYLE + html)


def render_term_list(keys: list[str], lang: str) -> None:
    chunks = [term_html(k, lang) for k in keys]
    blob = "".join(c for c in chunks if c)
    if blob:
        st.html(_STYLE + f'<div class="term-list">{blob}</div>')
