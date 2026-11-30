"""Brand tokens and Streamlit chrome. Colors stay in one cream–terracotta family."""

from __future__ import annotations

# Paper / ink / brand — used by CSS and by SVG palettes in viz/charts.py
PAPER = "#f7f1e6"
PAPER_RAISED = "#fffcf7"
INK = "#1c1917"
MUTED = "#57534e"
LINE = "#e7d8c4"
BRAND = "#9a3412"
BRAND_DEEP = "#7c2d12"
GOLD = "#b45309"
SAGE = "#0f766e"
OK = "#166534"
BAD = "#9f1239"

LOGO_SVG = """<svg class="brand-mark" viewBox="0 0 48 48" aria-hidden="true">
  <circle cx="24" cy="24" r="22" fill="none" stroke="#9a3412" stroke-width="1.6"/>
  <circle cx="24" cy="24" r="6.5" fill="#9a3412"/>
  <circle cx="24" cy="8" r="3.2" fill="#b45309"/>
  <circle cx="24" cy="40" r="3.2" fill="#b45309"/>
  <circle cx="8" cy="24" r="3.2" fill="#b45309"/>
  <circle cx="40" cy="24" r="3.2" fill="#b45309"/>
  <path d="M24 11.5 L27.2 20.8 L24 18.6 L20.8 20.8 Z" fill="#f7f1e6"/>
  <path d="M24 36.5 L20.8 27.2 L24 29.4 L27.2 27.2 Z" fill="#f7f1e6"/>
  <path d="M11.5 24 L20.8 20.8 L18.6 24 L20.8 27.2 Z" fill="#f7f1e6"/>
  <path d="M36.5 24 L27.2 27.2 L29.4 24 L27.2 20.8 Z" fill="#f7f1e6"/>
</svg>"""

CSS = f"""
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Tamil:wght@400;600;700&family=Source+Serif+4:opsz,wght@8..60,600;8..60,700&family=Source+Sans+3:wght@400;600;700&display=swap');

html, body, .stApp, .stMarkdown, .stText, p, label {{
    font-family: "Noto Sans Tamil", "Source Sans 3", "Nirmala UI", sans-serif !important;
}}
.material-icons, .material-symbols-outlined, .material-symbols-rounded,
[class*="material-symbols"], [data-testid="stIconMaterial"],
[data-testid="stExpanderToggleIcon"], [data-testid="stExpander"] span[class*="icon"] {{
    font-family: "Material Symbols Rounded", "Material Symbols Outlined", "Material Icons" !important;
    font-style: normal;
    font-weight: normal;
    letter-spacing: normal;
    text-transform: none;
}}
.stApp {{ background: {PAPER} !important; color: {INK} !important; }}
[data-testid="stSidebar"] {{ background: {PAPER_RAISED} !important; }}
html body .stApp header[data-testid="stHeader"],
html body .stApp [data-testid="stHeader"],
html body .stApp [data-testid="stToolbar"],
html body .stApp [data-testid="stDecoration"],
html body .stApp .stAppToolbar {{
    display: none !important;
    height: 0 !important;
    min-height: 0 !important;
    max-height: 0 !important;
    visibility: hidden !important;
    pointer-events: none !important;
    opacity: 0 !important;
}}
html body .stApp .block-container {{
    padding-top: 2rem !important;
    padding-bottom: 3rem !important;
    max-width: 1180px !important;
}}
footer {{ visibility: hidden; height: 0; }}
.stDeployButton, [data-testid="stStatusWidget"],
[data-testid="stAppDeployButton"], .stAppDeployButton {{
    display: none !important;
}}

div[data-testid="stRadio"] {{
    margin: 0 0 0.85rem !important;
}}
div[data-testid="stRadio"] > label {{
    color: {BRAND} !important;
    font-weight: 700 !important;
    font-size: 0.82rem !important;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    margin-bottom: 0.35rem !important;
}}
div[data-testid="stRadio"] [role="radiogroup"] {{
    background: {PAPER_RAISED};
    border: 1px solid {LINE};
    border-radius: 999px;
    padding: 4px;
    gap: 4px !important;
    width: fit-content;
    max-width: 100%;
    flex-wrap: wrap;
}}
div[data-testid="stRadio"] [role="radiogroup"] label {{
    padding: 0.38rem 0.95rem !important;
    border-radius: 999px !important;
    color: {INK} !important;
}}

h1, h2, h3 {{ font-family: "Source Serif 4", "Noto Sans Tamil", serif !important; color: {INK} !important; }}

[data-testid="stTabs"] {{
    background: {PAPER_RAISED};
    border: 1px solid {LINE};
    border-radius: 14px;
    padding: 6px 8px 0;
}}
[data-testid="stTabs"] button {{
    color: {MUTED} !important;
    font-weight: 600 !important;
    padding: 0.55rem 0.85rem !important;
}}
[data-testid="stTabs"] button[aria-selected="true"] {{
    color: {BRAND} !important;
    border-bottom: 2px solid {BRAND} !important;
}}
[data-testid="stTabs"] [data-baseweb="tab-highlight"] {{ background-color: {BRAND} !important; }}

.stButton>button {{
    background: {BRAND};
    color: #fff7ed;
    border: 0;
    border-radius: 10px;
    padding: 0.45rem 1.15rem;
    font-weight: 600;
    letter-spacing: 0.01em;
}}
.stButton>button:hover {{ background: {BRAND_DEEP}; color: #fff7ed; }}
div[data-testid="stMetricValue"] {{ color: {BRAND} !important; font-family: "Source Serif 4", serif !important; }}
div[data-testid="stMetricLabel"] {{ color: {MUTED} !important; }}
[data-testid="stMetric"] {{
    background: {PAPER_RAISED};
    border: 1px solid {LINE};
    border-radius: 12px;
    padding: 0.65rem 0.85rem;
}}

.stTextInput input, .stSelectbox div[data-baseweb="select"] > div,
.stNumberInput input, .stDateInput input, .stTimeInput input, textarea {{
    background: {PAPER_RAISED} !important;
    border-color: {LINE} !important;
    color: {INK} !important;
    border-radius: 10px !important;
}}

[data-testid="stDataFrame"] {{
    border: 1px solid {LINE};
    border-radius: 12px;
    overflow: hidden;
    margin: 0.45rem 0.2rem 0.95rem 0.35rem !important;
}}
[data-testid="stDataFrame"] [data-testid="stDataFrameResizable"] {{
    padding-left: 2px;
}}
div[data-testid="stHtml"] {{
    overflow: visible !important;
    padding-left: 0.15rem;
}}

.brand-bar {{
    display: flex;
    gap: 16px;
    align-items: center;
    background: {PAPER_RAISED};
    border: 1px solid {LINE};
    border-radius: 16px;
    padding: 18px 20px 16px;
    margin-bottom: 4px;
    overflow: visible;
}}
.brand-mark {{ width: 52px; height: 52px; flex: 0 0 52px; }}
.brand-kicker {{
    color: {BRAND};
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin: 0 0 4px;
    line-height: 1.35;
    white-space: normal;
}}
.brand-title {{
    font-family: "Source Serif 4", "Noto Sans Tamil", serif !important;
    font-size: 1.45rem;
    font-weight: 700;
    margin: 0;
    color: {INK};
    line-height: 1.2;
}}
.brand-caption {{
    margin: 4px 0 0;
    color: {MUTED};
    font-size: 0.92rem;
}}
.disclaimer {{
    background: #fff8ee;
    color: #78350f;
    padding: 0.75rem 1rem;
    border: 1px solid {LINE};
    border-left: 4px solid {GOLD};
    border-radius: 0 12px 12px 0;
    margin: 12px 0 6px;
    font-size: 0.9rem;
}}
.chart-frame {{
    background: {PAPER_RAISED};
    border: 1px solid {LINE};
    border-radius: 16px;
    padding: 10px;
    overflow-x: auto;
    display: flex;
    justify-content: center;
    align-items: flex-start;
    margin: 0.35rem 0 0.9rem;
}}
.syllable-hero {{
    background: {PAPER_RAISED};
    border: 1px solid {LINE};
    border-radius: 16px;
    padding: 1.4rem 1.2rem;
    text-align: center;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 4px;
}}
.syllable-hero .big {{
    font-family: "Source Serif 4", "Noto Sans Tamil", serif;
    font-size: 3rem;
    color: {BRAND};
    line-height: 1.1;
}}
.syllable-hero .sub {{ color: {MUTED}; margin-top: 0.35rem; }}
.kv {{
    background: {PAPER_RAISED};
    border: 1px solid {LINE};
    border-radius: 12px;
    padding: 0.75rem 1rem;
    margin-bottom: 0.6rem;
    font-size: 0.95rem;
}}
.kv strong {{ color: {BRAND_DEEP}; }}
.yoga-row {{
    background: {PAPER_RAISED};
    border: 1px solid {LINE};
    border-radius: 10px;
    padding: 0.45rem 0.75rem;
    margin: 0.28rem 0;
    font-size: 0.92rem;
}}
.yoga-row.on {{ border-left: 4px solid {OK}; }}
.yoga-row.off {{ border-left: 4px solid {LINE}; color: {MUTED}; }}
.empty-hint {{
    background: {PAPER_RAISED};
    border: 1px dashed {LINE};
    border-radius: 14px;
    padding: 1.1rem 1.2rem;
    color: {MUTED};
    text-align: center;
}}
.empty-hint p {{ margin: 0.4rem 0 0; }}
.empty-icon {{ margin-bottom: 0.2rem; }}
.ui-icon {{ display: inline-block; vertical-align: -0.2em; }}
.icon-rail {{
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin: 10px 0 4px;
}}
.icon-chip {{
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: {PAPER_RAISED};
    border: 1px solid {LINE};
    color: {BRAND_DEEP};
    border-radius: 999px;
    padding: 5px 10px 5px 8px;
    font-size: 0.78rem;
    font-weight: 600;
}}
.section-head {{
    display: flex;
    align-items: center;
    gap: 10px;
    margin: 1.05rem 0 0.55rem;
}}
.section-head h3 {{
    margin: 0 !important;
    font-size: 1.25rem;
}}
.icon-tile {{
    width: 36px;
    height: 36px;
    flex: 0 0 36px;
    border-radius: 10px;
    background: {PAPER_RAISED};
    border: 1px solid {LINE};
    display: inline-flex;
    align-items: center;
    justify-content: center;
}}
div[data-testid="stImage"] {{ margin-bottom: 0.35rem; }}
div[data-testid="stImage"] img {{
    border-radius: 16px;
    border: 1px solid {LINE};
    background: {PAPER_RAISED};
    max-height: 188px !important;
    width: auto !important;
    max-width: 100% !important;
    height: auto !important;
    object-fit: contain !important;
    display: block;
    margin-left: auto;
    margin-right: auto;
}}
.hero-caption {{
    color: {MUTED};
    font-size: 0.75rem;
    text-align: center;
    margin: 0 0 0.35rem;
}}
.icon-credit {{
    color: {MUTED};
    font-size: 0.75rem;
    margin: 0.2rem 0 0.6rem;
    display: flex;
    align-items: center;
    gap: 6px;
}}
.empty-art {{
    display: flex;
    justify-content: center;
    margin: 0.15rem 0 0.35rem;
}}
.empty-art img {{
    width: 132px;
    height: 132px;
    border-radius: 16px;
    border: 1px solid {LINE};
    background: {PAPER_RAISED};
}}
div[data-testid="stExpander"] {{
    background: {PAPER_RAISED};
    border: 1px solid {LINE};
    border-radius: 12px;
    margin: 0.28rem 0;
}}
.term-drop {{
    background: {PAPER_RAISED};
    border: 1px solid {LINE};
    border-radius: 12px;
    padding: 0.55rem 1rem 0.65rem 1.05rem;
    margin: 0.35rem 0.2rem 0.55rem 0.35rem;
    overflow: visible;
}}
.term-drop summary {{
    cursor: pointer;
    color: {BRAND_DEEP};
    font-weight: 600;
    list-style: none;
    position: relative;
    padding-left: 1.15rem;
    line-height: 1.4;
}}
.term-drop summary::-webkit-details-marker {{ display: none; }}
.term-drop summary::marker {{ content: ""; }}
.term-drop summary::before {{
    content: "▸";
    position: absolute;
    left: 0;
    top: 0;
    color: {BRAND};
    font-weight: 700;
}}
.term-drop[open] summary {{
    margin-bottom: 0.45rem;
}}
.term-drop[open] summary::before {{ content: "▾"; }}
.term-drop p {{
    margin: 0.35rem 0;
    color: {INK};
    font-weight: 400;
    font-size: 0.92rem;
    line-height: 1.5;
}}
.term-drop .term-also {{
    color: {MUTED};
    font-size: 0.8rem;
}}
.snap-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 10px;
    margin: 0.5rem 0 0.85rem;
}}
.snap-card {{
    background: {PAPER_RAISED};
    border: 1px solid {LINE};
    border-radius: 12px;
    padding: 0.7rem 0.9rem;
    min-width: 0;
}}
.snap-label {{
    color: {MUTED};
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.02em;
}}
.snap-value {{
    font-family: "Source Serif 4", "Noto Sans Tamil", serif;
    color: {BRAND};
    font-size: 1.08rem;
    font-weight: 700;
    line-height: 1.35;
    white-space: normal;
    overflow-wrap: anywhere;
    word-break: break-word;
    margin-top: 0.15rem;
}}
.snap-sub {{
    color: {MUTED};
    font-size: 0.8rem;
    margin-top: 0.25rem;
    white-space: normal;
    overflow-wrap: anywhere;
}}
.portrait-block {{
    background: {PAPER_RAISED};
    border: 1px solid {LINE};
    border-radius: 14px;
    padding: 0.95rem 1.15rem;
    margin: 0.5rem 0;
}}
.portrait-block h4 {{
    font-family: "Source Serif 4", "Noto Sans Tamil", serif;
    color: {BRAND};
    margin: 0 0 0.4rem;
    font-size: 1.05rem;
}}
.portrait-block p {{
    margin: 0.28rem 0;
    line-height: 1.55;
    color: {INK};
    font-size: 0.95rem;
}}
.portrait-foot {{
    color: {MUTED};
    font-size: 0.82rem;
    margin-top: 0.35rem;
}}
"""


def brand_header_html(title: str, caption: str, kicker: str, mark_src: str | None = None) -> str:
    mark = (
        f'<img class="brand-mark-img" src="{mark_src}" width="56" height="56" alt=""/>'
        if mark_src
        else LOGO_SVG
    )
    return (
        '<div class="brand-bar">'
        f"{mark}"
        "<div>"
        f'<p class="brand-kicker">{kicker}</p>'
        f'<p class="brand-title">{title}</p>'
        f'<p class="brand-caption">{caption}</p>'
        "</div></div>"
    )
