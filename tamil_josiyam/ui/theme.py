"""Brand tokens and Streamlit chrome.

Palette is taken from a Kanchipuram silk saree: peacock teal body, zari gold
accents and border, kumkum maroon kept for warnings, on a very light teal ground
with a faint pulli kolam dot grid. Every color used by the CSS and by viz/charts.py lives here.

Look: soft paper panels with a shadow instead of outlined boxes, Catamaran for
reading and Noto Serif Tamil for headings (the feel of a printed almanac).
"""

from __future__ import annotations

PAPER = "#eff6f5"          # very light peacock teal
PAPER_RAISED = "#ffffff"
PAPER_TINT = "#e0eeeb"     # teal kolam tint
INK = "#1d2327"
MUTED = "#5a6570"
LINE = "#cfe2de"
PEACOCK = "#0d4f5c"
PEACOCK_DEEP = "#08343d"
PEACOCK_SOFT = "#e3eff0"
MAROON = "#8c1d2f"
MAROON_DEEP = "#6b1323"
GOLD = "#c8961e"
GOLD_TEXT = "#94690c"
GOLD_SOFT = "#f7ecd0"
OK = "#2f7a4b"
OK_SOFT = "#e5f2e9"
BAD = "#b0302a"
BAD_SOFT = "#f8e4e1"

# Older names kept for callers (icons.py, tests).
BRAND = MAROON
BRAND_DEEP = MAROON_DEEP
SAGE = PEACOCK

LOGO_SVG = f"""<svg class="brand-mark" viewBox="0 0 64 64" aria-hidden="true">
  <circle cx="32" cy="32" r="30" fill="{PEACOCK_DEEP}" stroke="{GOLD}" stroke-width="2"/>
  <g fill="none" stroke="{GOLD}" stroke-width="2" stroke-linecap="round">
    <path d="M32 12c6 7 6 13 0 20-6-7-6-13 0-20Z"/>
    <path d="M32 52c6-7 6-13 0-20-6 7-6 13 0 20Z"/>
    <path d="M12 32c7-6 13-6 20 0-7 6-13 6-20 0Z"/>
    <path d="M52 32c-7-6-13-6-20 0 7 6 13 6 20 0Z"/>
  </g>
  <g fill="{PAPER}">
    <circle cx="32" cy="32" r="3"/>
    <circle cx="19" cy="19" r="1.8"/><circle cx="45" cy="19" r="1.8"/>
    <circle cx="19" cy="45" r="1.8"/><circle cx="45" cy="45" r="1.8"/>
  </g>
</svg>"""

# Fonts are served by the app itself (static/fonts, SIL OFL), so no page view reaches Google.
_TA_RANGE = "U+0964-0965, U+0B82-0BFA, U+200C-200D, U+20B9, U+25CC"
_LATIN_RANGE = ("U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, "
                "U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD")
_FONT_FILES = [("Catamaran", "catamaran-latin", _LATIN_RANGE), ("Catamaran", "catamaran-tamil", _TA_RANGE),
               ("Noto Serif Tamil", "noto-serif-tamil-latin", _LATIN_RANGE),
               ("Noto Serif Tamil", "noto-serif-tamil-tamil", _TA_RANGE)]
FONT_FACES = "".join(
    f"@font-face {{ font-family: '{fam}'; font-style: normal; font-weight: 100 900; font-display: swap; "
    f"src: url('app/static/fonts/{f}-wght-normal.woff2') format('woff2'); unicode-range: {rng}; }}" + chr(10)
    for fam, f, rng in _FONT_FILES)

SHADOW = "0 1px 2px rgba(8,52,61,.06), 0 10px 26px -14px rgba(8,52,61,.28)"

CSS = f"""
{FONT_FACES}

:root {{
    --paper: {PAPER}; --raised: {PAPER_RAISED}; --tint: {PAPER_TINT};
    --ink: {INK}; --muted: {MUTED}; --line: {LINE};
    --peacock: {PEACOCK}; --peacock-deep: {PEACOCK_DEEP}; --peacock-soft: {PEACOCK_SOFT};
    --maroon: {MAROON}; --maroon-deep: {MAROON_DEEP};
    --gold: {GOLD}; --gold-text: {GOLD_TEXT}; --gold-soft: {GOLD_SOFT};
    --ok: {OK}; --ok-soft: {OK_SOFT}; --bad: {BAD}; --bad-soft: {BAD_SOFT};
    --shadow: {SHADOW};
    --body: "Catamaran", "Noto Sans Tamil", "Nirmala UI", system-ui, sans-serif;
    --display: "Noto Serif Tamil", "Catamaran", Georgia, serif;
}}

html, body, .stApp, .stMarkdown, p, label, li, input, textarea, button {{
    font-family: var(--body) !important;
}}
.stApp p, .stApp li {{ font-size: 1.04rem; line-height: 1.6; }}
.material-icons, .material-symbols-outlined, .material-symbols-rounded,
[class*="material-symbols"], [data-testid="stIconMaterial"],
[data-testid="stExpanderToggleIcon"] {{
    font-family: "Material Symbols Rounded", "Material Symbols Outlined", "Material Icons" !important;
    font-style: normal; font-weight: normal; letter-spacing: normal; text-transform: none;
}}

/* paper with a faint pulli kolam dot grid */
.stApp {{
    background-color: var(--paper) !important;
    background-image: radial-gradient(circle, #cfe3df 1px, transparent 1.2px) !important;
    background-size: 28px 28px !important;
    color: var(--ink) !important;
}}
header[data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"],
.stAppToolbar, .stDeployButton, [data-testid="stAppDeployButton"], [data-testid="stStatusWidget"] {{
    display: none !important;
}}
footer {{ visibility: hidden; height: 0; }}
.block-container {{
    padding-top: 1rem !important; padding-bottom: 4rem !important; max-width: 1080px !important;
}}
@media (max-width: 640px) {{
    .block-container {{ padding-left: 1rem !important; padding-right: 1rem !important; }}
}}

h1, h2, h3, h4 {{ font-family: var(--display) !important; color: var(--ink) !important; letter-spacing: 0; }}

/* ---------- motion (off when the visitor asks for reduced motion) ---------- */
@keyframes rise {{ from {{ opacity: 0; transform: translateY(10px); }} to {{ opacity: 1; transform: none; }} }}
@keyframes fade {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
@keyframes pop {{ from {{ opacity: 0; transform: scale(.4); }} to {{ opacity: 1; transform: none; }} }}
@keyframes draw {{ from {{ stroke-dasharray: 0 100; }} }}
@keyframes grow {{ from {{ transform: scaleX(0); }} }}
@keyframes pulse {{ 0%, 100% {{ opacity: .9; transform: scale(1); }} 50% {{ opacity: .35; transform: scale(1.6); }} }}
@keyframes spin {{ to {{ transform: rotate(360deg); }} }}
.rise {{ animation: rise .55s cubic-bezier(.2,.7,.2,1) both; animation-delay: calc(var(--i, 0) * 70ms); }}
.g-fade {{ animation: fade .5s ease both; animation-delay: calc(var(--i, 0) * 25ms); }}
.g-pop {{ animation: pop .45s cubic-bezier(.3,1.4,.5,1) both; animation-delay: calc(200ms + var(--i, 0) * 45ms);
         transform-box: fill-box; transform-origin: center; }}
.g-draw {{ animation: draw 1.1s cubic-bezier(.3,.6,.2,1) both; animation-delay: calc(var(--i, 0) * 120ms); }}
.g-grow {{ animation: grow .7s cubic-bezier(.3,.7,.2,1) both; animation-delay: calc(var(--i, 0) * 80ms);
          transform-box: fill-box; transform-origin: left center; }}
.g-pulse {{ animation: pulse 2.2s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
@media (prefers-reduced-motion: reduce) {{
    .rise, .g-fade, .g-pop, .g-draw, .g-grow, .g-pulse, .hero-spin {{ animation: none !important; }}
}}

/* ---------- header band ---------- */
.hero {{
    position: relative;
    background: radial-gradient(120% 140% at 0% 0%, #136371 0%, var(--peacock) 40%, var(--peacock-deep) 100%);
    color: #fdfaf2; border-radius: 20px 20px 0 0; padding: 26px 28px 22px; overflow: hidden;
    display: flex; align-items: center; gap: 18px;
}}
.hero .brand-mark {{ width: 56px; height: 56px; flex: 0 0 56px; }}
.hero-note {{ margin: 8px 0 0; color: #a9c9c9; font-size: 0.78rem; line-height: 1.4; max-width: 560px; font-style: italic; }}
.hero .rishi {{ flex: 0 0 auto; margin: -14px -4px -18px -10px; }}
.hero-text {{ position: relative; z-index: 1; min-width: 0; }}
.hero-kicker {{ color: #e9c46a; font-size: 0.98rem; font-weight: 600; margin: 0 0 2px; }}
.hero .hero-title {{
    font-family: var(--display) !important; font-size: 2.15rem; font-weight: 700;
    margin: 0; line-height: 1.2; color: #fffdf6;
}}
.hero-caption {{ margin: 6px 0 0; color: #d3e6e6; font-size: 1.02rem; max-width: 540px; line-height: 1.5; }}
.hero-art {{ position: absolute; right: -24px; top: 50%; transform: translateY(-50%); opacity: .9; pointer-events: none; }}
.hero-spin {{ animation: spin 90s linear infinite; transform-origin: center; display: inline-block; }}
/* pictures: signs, rulers, yoni animals, elements, the rishi */
.sheet .mean {{ font-size: .84rem; color: var(--muted); line-height: 1.5; margin-top: 4px; font-weight: 400; }}
.sheet tr.pair td {{ background: var(--tint); font-size: .88rem; color: var(--ink); line-height: 1.5; }}
.means-h {{ font-family: var(--display); font-weight: 700; margin: 1.1rem 0 .4rem; color: var(--ink); }}
.means {{ list-style: none; margin: 0; padding: 0; display: grid; gap: 10px; }}
.means li {{ display: grid; grid-template-columns: 120px 1fr; gap: 12px; align-items: start; padding: 10px 0; border-top: 1px solid var(--line); }}
.means li p {{ margin: 0; line-height: 1.6; font-size: .93rem; }}
.means .hn {{ display: inline-grid; place-items: center; width: 28px; height: 28px; border-radius: 50%; border: 1.5px solid var(--gold, #c9a227); font-size: .9rem; }}
@media (max-width: 640px) {{ .means li {{ grid-template-columns: 1fr; gap: 4px; }} }}
.pic {{ vertical-align: middle; flex: none; }}
.wp {{ display: inline-flex; align-items: center; gap: 8px; }}
.bc-value {{ display: flex; align-items: center; gap: 8px; }}
.empty-state .rishi {{ display: block; margin: 0 auto; }}
@media (max-width: 720px) {{
    .hero {{ padding: 20px 18px 18px; }}
    .hero .hero-title {{ font-size: 1.6rem; }}
    .hero:has(.rishi) {{ align-items: flex-start; gap: 10px; }}
    .hero .rishi {{ width: 68px; height: 68px; margin: -6px -4px 0 -8px; }}
    .hero-art {{ opacity: .16; right: -60px; }}
}}
/* zari border: gold band with maroon temple tower triangles */
.zari {{
    height: 14px; border-radius: 0 0 8px 8px; margin-bottom: 16px;
    background:
        linear-gradient(135deg, var(--maroon) 25%, transparent 25.5%) 0 5px / 14px 9px repeat-x,
        linear-gradient(225deg, var(--maroon) 25%, transparent 25.5%) 0 5px / 14px 9px repeat-x,
        linear-gradient(var(--gold), var(--gold));
}}

/* ---------- section navigation ---------- */
div[data-testid="stButtonGroup"] {{ margin: 0.1rem 0 0.8rem; }}
div[data-testid="stButtonGroup"] button {{
    border-radius: 999px !important; border: 0 !important; box-shadow: none !important;
    background: transparent !important; color: var(--ink) !important;
    padding: 0.42rem 0.95rem !important; font-weight: 600 !important; transition: background .2s, color .2s;
}}
div[data-testid="stButtonGroup"] button:hover {{ background: var(--tint) !important; }}
div[data-testid="stButtonGroup"] button[kind$="Active"],
div[data-testid="stButtonGroup"] button[aria-checked="true"],
div[data-testid="stButtonGroup"] button[aria-pressed="true"] {{
    background: var(--peacock-deep) !important; color: #fff !important;
}}
div[data-testid="stButtonGroup"] button[kind$="Active"] p,
div[data-testid="stButtonGroup"] button[kind$="Active"] span {{ color: #fff !important; }}

div[data-testid="stRadio"] [role="radiogroup"] {{ gap: 0.4rem !important; flex-wrap: wrap; }}

/* ---------- tabs ---------- */
[data-testid="stTabs"] [role="tablist"] {{ gap: 0.2rem; border-bottom: 1px solid var(--line); }}
[data-testid="stTabs"] button[role="tab"] {{
    color: var(--muted) !important; font-weight: 600 !important; padding: 0.5rem 0.8rem !important;
}}
[data-testid="stTabs"] button[role="tab"] p {{ font-size: 1rem !important; }}
[data-testid="stTabs"] button[aria-selected="true"] {{ color: var(--peacock-deep) !important; }}
[data-testid="stTabs"] [data-baseweb="tab-highlight"] {{ background-color: var(--gold) !important; height: 3px; border-radius: 3px; }}
[data-testid="stTabs"] [data-baseweb="tab-border"] {{ display: none; }}

/* ---------- buttons ---------- */
.stButton > button, .stDownloadButton > button, .stFormSubmitButton > button {{
    border-radius: 999px !important; font-weight: 700 !important;
    border: 0 !important; background: var(--tint) !important; color: var(--ink) !important;
    transition: transform .15s, background .2s;
}}
.stButton > button:hover, .stDownloadButton > button:hover {{ background: #d2e7e3 !important; }}
.stButton > button[kind="primary"], .stFormSubmitButton > button[kind="primary"], .stFormSubmitButton > button {{
    background: var(--gold) !important; color: var(--peacock-deep) !important;
    font-weight: 800 !important; padding: 0.6rem 1.5rem !important;
    box-shadow: 0 6px 16px -8px rgba(140,29,47,.7);
}}
.stButton > button[kind="primary"] p, .stFormSubmitButton > button p {{ color: #fff !important; }}
.stButton > button[kind="primary"]:hover, .stFormSubmitButton > button:hover {{ background: #b9871a !important; color: #fff !important; }}

/* ---------- inputs ---------- */
.stTextInput input, .stNumberInput input, .stDateInput input, .stTimeInput input, textarea,
.stSelectbox div[data-baseweb="select"] > div {{
    background: #fbfefe !important; border-color: #cfe2de !important;
    color: var(--ink) !important; border-radius: 12px !important;
}}
[data-testid="stForm"] {{
    background: var(--raised); border: 0 !important; border-radius: 18px; box-shadow: var(--shadow);
    padding: 1.2rem 1.3rem 1.1rem;
}}

/* ---------- streamlit blocks ---------- */
div[data-testid="stExpander"] details {{
    background: transparent; border: 0 !important; border-top: 1px solid var(--line) !important; border-radius: 0;
}}
div[data-testid="stExpander"] summary p {{ font-weight: 700; color: var(--peacock-deep); }}
[data-testid="stDataFrame"] {{ border-radius: 12px; overflow: hidden; box-shadow: var(--shadow); }}
[data-testid="stChatMessage"] {{ background: var(--raised); border-radius: 16px; box-shadow: var(--shadow); }}
[data-testid="stAlert"] > div {{ border-radius: 14px; border: 0; }}
[data-testid="stCaptionContainer"] p {{ font-size: 0.95rem; }}

/* ---------- headings inside sections ---------- */
.sec-head {{ margin: 1.2rem 0 0.2rem; }}
.sec-head h3 {{ margin: 0 !important; padding: 0 !important; font-size: 1.6rem; font-weight: 700; }}
.sec-head .orn {{ display: block; margin-top: 4px; }}
.section-sub {{ color: var(--muted); margin: 0.2rem 0 1rem; font-size: 1.04rem; }}
.ui-icon {{ display: inline-block; vertical-align: -0.2em; }}
.sub-h {{ font-family: var(--display); font-weight: 700; font-size: 1.15rem; margin: 1.3rem 0 0.4rem; color: var(--ink); }}

/* ---------- panels ---------- */
.simple-box {{
    background: #fdf6e3; border-radius: 18px; padding: 1.05rem 1.25rem 0.95rem; margin: 0.6rem 0 1.1rem;
}}
.simple-box .simple-label {{
    font-family: var(--display); font-size: 1rem; font-weight: 700; color: var(--maroon);
    margin-bottom: 0.25rem; display: flex; align-items: center; gap: 8px;
}}
.simple-box p {{ margin: 0.3rem 0; line-height: 1.65; font-size: 1.06rem; color: var(--ink); }}

/* the big three: one strip, three columns */
.big3 {{
    display: grid; grid-template-columns: repeat(3, 1fr); background: var(--raised);
    border-radius: 18px; box-shadow: var(--shadow); margin: 0.6rem 0 1.1rem; overflow: hidden;
}}
.big-card {{ padding: 1.05rem 1.2rem 1rem; position: relative; }}
.big-card + .big-card {{ border-left: 1px dashed #e4d9bf; }}
.big-card .bc-top {{ display: flex; align-items: center; gap: 8px; }}
.big-card .bc-label {{ color: var(--muted); font-size: 0.95rem; font-weight: 600; }}
.big-card .bc-value {{ font-family: var(--display); font-size: 1.6rem; color: var(--peacock-deep); font-weight: 700; margin: 0.25rem 0 0; line-height: 1.3; }}
.big-card .bc-sub {{ color: var(--muted); font-size: 0.92rem; }}
.big-card .bc-say {{ margin: 0.5rem 0 0; font-size: 0.98rem; line-height: 1.55; }}
@media (max-width: 760px) {{
    .big3 {{ grid-template-columns: 1fr; }}
    .big-card + .big-card {{ border-left: 0; border-top: 1px dashed #e4d9bf; }}
}}

.planet-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(290px, 1fr)); gap: 12px; margin: 0.5rem 0 1rem; }}
.planet-card {{
    display: flex; gap: 12px; background: var(--raised); border-radius: 16px; box-shadow: var(--shadow);
    padding: 0.85rem 0.95rem; align-items: flex-start;
}}
.planet-card .pc-body {{ min-width: 0; }}
.planet-card .pc-title {{ font-weight: 800; font-size: 1.06rem; }}
.planet-card .pc-where {{ color: var(--muted); font-size: 0.92rem; margin-top: 1px; }}
.planet-card .pc-say {{ font-size: 0.97rem; line-height: 1.55; margin-top: 0.35rem; }}
.badge {{
    display: inline-block; font-size: 0.78rem; font-weight: 700; border-radius: 999px;
    padding: 1px 9px; margin-left: 6px; vertical-align: 2px; white-space: nowrap;
}}
.badge.good {{ background: var(--ok-soft); color: var(--ok); }}
.badge.weak {{ background: var(--bad-soft); color: var(--bad); }}
.badge.home {{ background: var(--gold-soft); color: var(--gold-text); }}
.badge.info {{ background: var(--peacock-soft); color: var(--peacock); }}

/* porutham checks as one list */
.check-grid {{
    display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); column-gap: 28px;
    background: var(--raised); border-radius: 18px; box-shadow: var(--shadow); padding: 0.4rem 1.2rem; margin: 0.6rem 0 1rem;
}}
.check {{ display: flex; gap: 12px; padding: 0.75rem 0; border-bottom: 1px dashed #ece5d5; }}
.check .mark {{
    flex: 0 0 28px; height: 28px; border-radius: 50%; display: flex; align-items: center; justify-content: center;
    font-weight: 800; font-size: 0.95rem;
}}
.check.yes .mark {{ background: var(--ok-soft); color: var(--ok); }}
.check.no .mark {{ background: var(--bad-soft); color: var(--bad); }}
.check .ck-title {{ font-weight: 700; }}
.check .ck-say {{ color: var(--muted); font-size: 0.93rem; margin-top: 0.1rem; line-height: 1.45; }}

/* graphs */
.chart-frame {{
    background: var(--raised); border-radius: 18px; box-shadow: var(--shadow); padding: 14px;
    overflow-x: auto; display: flex; justify-content: center; margin: 0.4rem 0 1rem;
}}
.chart-frame svg {{ max-width: 100%; height: auto; }}
.key-row {{ display: flex; flex-wrap: wrap; gap: 6px 16px; justify-content: center; margin: -0.3rem 0 1rem; font-size: 0.95rem; }}
.key-row span {{ display: inline-flex; align-items: center; gap: 6px; color: var(--ink); }}
.key-row i {{
    display: inline-flex; align-items: center; justify-content: center; min-width: 22px; height: 22px; padding: 0 4px;
    border-radius: 11px; color: #fff; font-style: normal; font-size: 0.72rem; font-weight: 800;
}}
.ring-wrap {{ display: flex; align-items: center; gap: 22px; background: var(--raised); border-radius: 18px;
             box-shadow: var(--shadow); padding: 1rem 1.4rem; margin: 0.6rem 0 1rem; flex-wrap: wrap; }}
.ring-verdict {{ font-family: var(--display); font-size: 1.5rem; font-weight: 700; }}
.ring-sub {{ color: var(--muted); font-size: 1.02rem; }}
.steps {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 12px; margin: 0.4rem 0 1rem; }}
.step {{ display: flex; gap: 10px; background: var(--raised); border-radius: 16px; box-shadow: var(--shadow); padding: 0.85rem 1rem; }}
.step .dot {{ flex: 0 0 12px; height: 12px; border-radius: 50%; margin-top: 6px; }}
.step-k {{ color: var(--muted); font-size: 0.9rem; }}
.step-v {{ font-family: var(--display); font-weight: 700; font-size: 1.2rem; }}
.step-d {{ font-size: 0.92rem; color: var(--ink); }}

.facts {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 12px; margin: 0.4rem 0 1rem; }}
.fact {{ background: var(--raised); border-radius: 16px; box-shadow: var(--shadow); padding: 0.85rem 1rem; }}
.fact .f-k {{ color: var(--muted); font-size: 0.92rem; }}
.fact .f-v {{ font-family: var(--display); font-weight: 700; font-size: 1.35rem; color: var(--peacock-deep); line-height: 1.35; }}
.fact .f-s {{ font-size: 0.9rem; color: var(--muted); }}
.fact.on {{ background: var(--bad-soft); }}
.fact.on .f-v {{ color: var(--bad); }}
.tp-label {{ font-size: 1rem; margin-bottom: 0.3rem; color: var(--ink); }}
@media (max-width: 600px) {{ .fact .f-v {{ font-size: 1.12rem; word-break: keep-all; }} }}

.empty-state {{
    text-align: center; padding: 1.8rem 1rem 1.6rem; color: var(--muted);
    background: var(--raised); border-radius: 18px; box-shadow: var(--shadow); margin: 0.6rem 0;
}}
.empty-state p {{ margin: 0.5rem auto 0; max-width: 440px; font-size: 1.04rem; }}


.portrait-block {{ background: var(--raised); border-radius: 18px; box-shadow: var(--shadow); padding: 1rem 1.25rem; margin: 0.6rem 0; }}
.portrait-block h4 {{ color: var(--peacock-deep) !important; margin: 0 0 0.4rem; padding: 0 !important; font-size: 1.15rem; }}
.portrait-block p {{ margin: 0.3rem 0; line-height: 1.65; }}
.portrait-foot {{ color: var(--muted); font-size: 0.92rem; margin-top: 0.4rem; }}

/* hover or tap tooltip for astrology words */
.tip {{ position: relative; border-bottom: 2px dotted var(--gold); cursor: help; outline: none; }}
.tip .tip-body {{
    visibility: hidden; opacity: 0; transform: translateY(4px); transition: opacity .15s, transform .15s;
    position: absolute; left: 0; top: calc(100% + 6px); z-index: 50; width: min(280px, 80vw);
    background: var(--peacock-deep); color: #f4fbfb; font-size: 0.92rem; font-weight: 400;
    line-height: 1.5; padding: 0.6rem 0.75rem; border-radius: 12px; box-shadow: 0 10px 24px rgba(0,0,0,.2);
}}
.tip:hover .tip-body, .tip:focus .tip-body, .tip:focus-within .tip-body {{ visibility: visible; opacity: 1; transform: none; }}


/* ---------- points and coloured key words ---------- */
ul.pts {{ list-style: none; margin: 0.25rem 0 0.4rem; padding: 0; }}
ul.pts li {{ position: relative; padding: 0.26rem 0 0.26rem 1.25rem; line-height: 1.6; }}
ul.pts li::before {{
    content: ""; position: absolute; left: 0.2rem; top: 0.86rem; width: 7px; height: 7px;
    border-radius: 50%; background: var(--gold);
}}
ul.pts li.good::before {{ background: var(--ok); }}
ul.pts li.bad::before {{ background: var(--bad); }}
ul.pts li.warn::before {{ background: var(--gold); }}
ul.pts.small li {{ font-size: 0.92rem; color: var(--muted); padding-top: 0.15rem; padding-bottom: 0.15rem; }}
.simple-box ul.pts li {{ font-size: 1.06rem; }}
.simple-box b {{ color: var(--peacock-deep); }}
.hl-p {{ font-weight: 700; }}
.hl-s {{ font-weight: 600; color: var(--peacock); }}
.hl-h {{ font-weight: 700; color: var(--gold-text); }}
.hl-k {{ font-weight: 800; color: var(--peacock-deep); }}
.hl-g {{ font-weight: 700; color: var(--ok); background: var(--ok-soft); padding: 0 0.32em; border-radius: 6px; }}
.hl-b {{ font-weight: 700; color: var(--bad); background: var(--bad-soft); padding: 0 0.32em; border-radius: 6px; }}
.hl-w {{ font-weight: 700; color: #7a5200; background: var(--gold-soft); padding: 0 0.32em; border-radius: 6px; }}


/* ---------- life areas: one panel, a list of rows that open in place ---------- */
.areas {{ background: var(--raised); border: 1px solid var(--line); border-radius: 14px; margin: 0.5rem 0 1.4rem; }}
details.acard + details.acard {{ border-top: 1px solid var(--line); }}
details.acard > summary {{
    list-style: none; cursor: pointer; display: grid; grid-template-columns: 28px 1fr auto 34px;
    gap: 14px; align-items: center; padding: 0.9rem 1.1rem;
}}
details.acard > summary::-webkit-details-marker {{ display: none; }}
details.acard > summary:hover {{ background: var(--tint); }}
details.acard[open] > summary {{ background: var(--tint); }}
.ac-ic {{ display: grid; place-items: center; }}
.ac-ic svg, .ac-ic svg * {{ stroke: var(--peacock) !important; }}
.ac-t b {{ display: block; font-family: var(--display); font-size: 1.06rem; color: var(--peacock-deep); line-height: 1.3; }}
.ac-t small {{ display: block; color: var(--muted); font-size: 0.86rem; line-height: 1.4; margin-top: 1px; }}
.ac-v {{ display: flex; flex-direction: column; align-items: flex-end; gap: 5px; }}
.ac-word {{ font-size: 0.86rem; font-weight: 700; white-space: nowrap; }}
.v-strong .ac-word, .v-good .ac-word {{ color: var(--ok); }}
.v-mixed .ac-word {{ color: var(--gold-text); }}
.v-effort .ac-word {{ color: var(--bad); }}
.pips {{ display: flex; gap: 3px; }}
.pips i {{ width: 14px; height: 5px; border-radius: 1px; background: var(--line); }}
.v-strong .pips i.on, .v-good .pips i.on {{ background: var(--ok); }}
.v-mixed .pips i.on {{ background: var(--gold); }}
.v-effort .pips i.on {{ background: var(--bad); }}
/* open / close: a real button shape, away from the scale */
.ac-btn {{
    width: 32px; height: 32px; border-radius: 50%; border: 1.5px solid var(--peacock); position: relative;
    justify-self: end; transition: background .15s;
}}
.ac-btn::before, .ac-btn::after {{
    content: ""; position: absolute; left: 50%; top: 50%; width: 12px; height: 2px; margin: -1px 0 0 -6px;
    background: var(--peacock); border-radius: 1px; transition: transform .2s;
}}
.ac-btn::after {{ transform: rotate(90deg); }}
details.acard[open] .ac-btn::after {{ transform: rotate(0deg); }}
details.acard > summary:hover .ac-btn {{ background: var(--peacock); }}
details.acard > summary:hover .ac-btn::before, details.acard > summary:hover .ac-btn::after {{ background: #fff; }}
.ac-body {{ padding: 0.2rem 1.4rem 1.1rem calc(1.1rem + 42px); }}
.ac-lead {{ font-size: 1.05rem; margin: 0.7rem 0 0.15rem; color: var(--ink); font-weight: 600; }}
.ac-houses {{ color: var(--muted); font-size: 0.86rem; margin: 0 0 0.3rem; }}
.ac-sub {{ font-weight: 700; color: var(--peacock-deep); font-size: 0.92rem; margin: 0.9rem 0 0.1rem; }}
.ac-note {{ color: var(--muted); font-size: 0.9rem; }}
.now {{ color: var(--ok); border: 1px solid var(--ok); border-radius: 4px; padding: 0 0.35rem; font-size: 0.76rem; font-weight: 700; margin-left: 4px; }}
@media (max-width: 760px) {{
    details.acard > summary {{ grid-template-columns: 24px 1fr 32px; gap: 10px; padding: 0.85rem 0.8rem; }}
    .ac-v {{ grid-column: 2; grid-row: 2; flex-direction: row; align-items: center; justify-content: flex-start; gap: 8px; }}
    .ac-btn {{ grid-column: 3; grid-row: 1 / span 2; }}
    .ac-body {{ padding: 0.1rem 0.9rem 1rem; }}
}}

/* ---------- more about you ---------- */
.ac-today {{ color: var(--muted); font-size: 0.92rem; }}
.v-note .ac-word {{ color: var(--muted); font-weight: 600; }}
p.traits {{ margin: 0.3rem 0 0.2rem; line-height: 1.9; }}
p.traits .dot {{ color: var(--line); margin: 0 0.5rem; font-weight: 700; }}
p.traits span:not(.dot) {{ display: inline-block; word-break: normal; overflow-wrap: normal; }}
p.traits.good span:not(.dot) {{ color: var(--ink); }}
p.traits.warn span:not(.dot) {{ color: #7a5200; }}
.things {{ margin: 0.7rem 0 0.4rem; }}
.th-h {{ font-weight: 700; margin-bottom: 0.35rem; }}
.th-h small {{ color: var(--muted); font-weight: 500; margin-left: 6px; }}
.th-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(140px, 1fr)); border: 1px solid var(--line); border-radius: 10px; overflow: hidden; }}
.tf {{ padding: 0.5rem 0.75rem; border-right: 1px solid var(--line); border-bottom: 1px solid var(--line); margin: 0 -1px -1px 0; }}
.tf span {{ display: block; font-size: 0.78rem; color: var(--muted); }}
.tf b {{ font-weight: 600; color: var(--ink); }}

/* ---------- detail sheets ---------- */
.sheet-wrap {{ overflow-x: auto; margin: 0.5rem 0; }}
table.sheet {{ width: 100%; border-collapse: collapse; font-size: 0.95rem; background: var(--raised); }}
table.sheet th, table.sheet td {{ text-align: left; padding: 0.45rem 0.7rem; border-bottom: 1px solid var(--line); vertical-align: top; }}
table.sheet thead th {{ font-size: 0.82rem; color: var(--muted); font-weight: 700; background: var(--tint); white-space: nowrap; }}
table.sheet.kv th {{ width: 42%; color: var(--muted); font-weight: 600; }}
table.sheet.kv td {{ font-weight: 600; color: var(--ink); }}
table.sheet.wide td {{ white-space: nowrap; }}
table.sheet.wide td:first-child {{ font-weight: 700; color: var(--peacock-deep); }}
table.sheet.cmp {{ border: 1px solid var(--line); border-radius: 12px; }}
table.sheet.cmp thead th {{ font-size: 0.95rem; color: var(--peacock-deep); }}
table.sheet.cmp tbody th {{ color: var(--muted); font-weight: 600; width: 30%; }}
table.sheet.cmp td {{ width: 35%; font-weight: 600; }}
table.sheet.cmp td + td {{ border-left: 1px solid var(--line); }}
table.sheet tr.grp td {{ background: var(--tint); color: var(--peacock-deep); font-weight: 700; font-size: 0.88rem; }}
table.sheet tr.hit td {{ background: var(--gold-soft); }}
.same {{ font-size: 0.72rem; color: #7a5200; border: 1px solid #d9b45a; border-radius: 4px; padding: 0 0.3rem; margin-left: 4px; white-space: nowrap; }}
@media (max-width: 760px) {{
    table.sheet {{ font-size: 0.88rem; }}
    table.sheet th, table.sheet td {{ padding: 0.4rem 0.5rem; }}
}}

/* ---------- ask your own AI: three steps ---------- */
.ask-steps {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin: 0.4rem 0 1rem; }}
.ask-steps .step {{ background: var(--raised); border-radius: 16px; box-shadow: var(--shadow); padding: 0.9rem 1rem; display: flex; gap: 12px; }}
.ask-steps .n {{
    flex: 0 0 34px; height: 34px; border-radius: 50%; background: var(--maroon); color: #fff;
    display: grid; place-items: center; font-weight: 800; font-size: 1.05rem;
}}
.ask-steps p {{ margin: 0; line-height: 1.5; }}
@media (max-width: 760px) {{ .ask-steps {{ grid-template-columns: 1fr; }} }}

/* ---------- full horoscope match ---------- */
.mtiles {{ display: grid; grid-template-columns: repeat(5, 1fr); gap: 10px; margin: 0.6rem 0 1rem; }}
.mtile {{ background: var(--raised); border-radius: 14px; box-shadow: var(--shadow); padding: 0.7rem 0.8rem; display: flex; gap: 9px; align-items: flex-start; }}
.mtile .dot {{ flex: 0 0 12px; height: 12px; border-radius: 50%; margin-top: 0.35rem; background: var(--ok); }}
.mtile.caution .dot {{ background: var(--gold); }}
.mtile.concern .dot {{ background: var(--bad); }}
.mtile .mt-name {{ font-weight: 700; font-size: 0.93rem; line-height: 1.3; }}
.mtile .mt-st {{ color: var(--muted); font-size: 0.86rem; }}
.mtile.concern {{ background: var(--bad-soft); }}
.mcheck {{ background: var(--raised); border-radius: 18px; box-shadow: var(--shadow); padding: 1rem 1.25rem 0.8rem; margin: 0.8rem 0; }}
.mc-head {{ display: flex; justify-content: space-between; align-items: center; gap: 10px; }}
.mc-head h4 {{ margin: 0 !important; padding: 0 !important; color: var(--ink) !important; font-size: 1.18rem; }}
.chip {{ font-size: 0.85rem; font-weight: 700; border-radius: 999px; padding: 0.16rem 0.75rem; white-space: nowrap; }}
.chip.clear {{ background: var(--ok-soft); color: var(--ok); }}
.chip.caution {{ background: var(--gold-soft); color: #7a5200; }}
.chip.concern {{ background: var(--bad-soft); color: var(--bad); }}
.mc-verdict {{ margin: 0.45rem 0 0.6rem; font-size: 1.04rem; line-height: 1.6; }}
.mc-pair {{ display: grid; grid-template-columns: 1fr 1fr; gap: 0 1.6rem; }}
.mc-who {{ font-family: var(--display); font-weight: 700; color: var(--maroon); margin-top: 0.3rem; }}
.mc-note {{ color: var(--muted); font-size: 0.92rem; margin: 0.4rem 0; }}
.c-head {{ font-weight: 700; font-size: 0.92rem; color: var(--muted); margin: 0.5rem 0 0.2rem; }}
.cancels ul {{ list-style: none; padding: 0; margin: 0; }}
.cancels li {{ display: flex; gap: 8px; align-items: baseline; padding: 0.18rem 0; font-size: 0.94rem; color: var(--muted); }}
.cancels li.met {{ color: var(--ink); }}
.cancels .mk {{ flex: 0 0 1.2rem; text-align: center; font-weight: 800; }}
.cancels .mk.yes {{ color: var(--ok); }}
.cancels .mk.no {{ color: #b9b2a2; }}
.cancels .tag {{ margin-left: auto; font-size: 0.78rem; border-radius: 999px; padding: 0 0.55rem; background: var(--tint); color: var(--muted); white-space: nowrap; }}
.cancels .tag.on {{ background: var(--peacock-soft); color: var(--peacock); }}
details.why {{ margin-top: 0.6rem; border-top: 1px solid #efe8d8; padding-top: 0.45rem; }}
details.why summary {{ cursor: pointer; color: var(--peacock); font-weight: 700; font-size: 0.93rem; }}
details.why p {{ margin: 0.3rem 0; font-size: 0.93rem; }}
.conf {{ font-weight: 700; border-radius: 6px; padding: 0 0.35em; }}
.conf.high, .conf.medium {{ color: var(--ok); background: var(--ok-soft); }}
.conf.low {{ color: #7a5200; background: var(--gold-soft); }}
table.papa {{ border-collapse: separate; border-spacing: 4px; margin: 0.3rem 0; }}
table.papa th {{ font-size: 0.85rem; color: var(--muted); font-weight: 600; text-align: left; padding: 0 0.3rem; }}
table.papa tbody th {{ font-size: 0.95rem; }}
table.papa td {{ width: 3.2rem; text-align: center; border-radius: 8px; background: var(--tint); font-weight: 600; padding: 0.15rem 0; }}
table.papa td.pt {{ background: var(--bad-soft); color: var(--bad); font-weight: 800; }}
.g-narrow {{ display: none; }}
@media (max-width: 600px) {{ .g-wide {{ display: none; }} .g-narrow {{ display: block; }} }}

@media (max-width: 760px) {{
    .cancels li {{ flex-wrap: wrap; }}
    .cancels li span:not(.mk):not(.tag) {{ flex: 1 1 calc(100% - 2rem); }}
    .cancels .tag {{ margin-left: 1.7rem; }}
    .mtiles {{ grid-template-columns: repeat(2, 1fr); }}
    .mc-pair {{ grid-template-columns: 1fr; }}
}}

.foot {{ color: var(--muted); font-size: 0.88rem; text-align: center; margin-top: 2.5rem; }}
"""


def brand_header_html(title: str, caption: str, kicker: str, art: str = "", mark: str = "", note: str = "") -> str:
    return (
        '<div class="hero">'
        f"{mark or LOGO_SVG}"
        '<div class="hero-text">'
        f'<div class="hero-kicker brand-kicker">{kicker}</div>'
        f'<div class="hero-title brand-title">{title}</div>'
        f'<div class="hero-caption">{caption}</div>'
        + (f'<div class="hero-note">{note}</div>' if note else "")
        + "</div>"
        f'<div class="hero-art">{art}</div>'
        '</div><div class="zari"></div>'
    )


def section_title(title: str, sub: str | None = None) -> str:
    """Section heading with a short gold kolam line under it (no icon tile)."""
    dots = "".join(f'<circle cx="{4 + i * 12}" cy="4" r="{2.4 if i % 2 == 0 else 1.6}" fill="{GOLD if i % 2 == 0 else MAROON}"/>'
                   for i in range(7))
    orn = f'<svg class="orn" width="84" height="8" viewBox="0 0 84 8" aria-hidden="true">{dots}</svg>'
    sub_html = f'<p class="section-sub">{sub}</p>' if sub else ""
    return f'<div class="sec-head rise"><h3>{title}</h3>{orn}</div>{sub_html}'
