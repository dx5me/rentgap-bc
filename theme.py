"""
theme.py  -  the look of the RentGap BC website (no data or maths in here).

Style: bold brutalist (hard black borders, block shadows, chunky pointer)
+ editorial newspaper (serif headlines, masthead, kickers, drop cap)
+ economics ledger (graph-paper background, stock-ticker strip).

app.py calls apply_theme() once at the top, then uses the small helpers below.
"""

import streamlit as st

INK, PAPER, YELLOW, RED = "#111111", "#FBF4E6", "#FFE14D", "#E3120B"
MONO = "'JetBrains Mono', monospace"
SERIF = "'Fraunces', serif"

CSS = f"""
<style>
@import url("https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&display=swap");
/* Page: newsprint colour with a faint graph-paper (ledger) grid */
.stApp {{
  background-color: {PAPER};
  background-image: linear-gradient(rgba(17,17,17,.05) 1px, transparent 1px),
                    linear-gradient(90deg, rgba(17,17,17,.05) 1px, transparent 1px);
  background-size: 24px 24px;
}}
header[data-testid="stHeader"] {{ background: transparent; }}
h1, h2, h3, h4 {{ letter-spacing: -0.015em; }}

/* Number cards: white block, black border, hard shadow, press down on hover */
[data-testid="stMetric"], [class*="st-key-card"] {{
  background: #fff; border: 2px solid {INK}; box-shadow: 5px 5px 0 {INK};
  padding: 14px 16px; transition: transform .12s ease, box-shadow .12s ease;
}}
[data-testid="stMetric"]:hover, [class*="st-key-card"]:hover {{
  transform: translate(5px, 5px); box-shadow: 0 0 0 {INK};
}}
[data-testid="stMetricValue"] {{ font-weight: 700; font-variant-numeric: tabular-nums;
  letter-spacing: -0.02em; font-size: clamp(1.5rem, 2.2vw, 2.25rem); }}
[data-testid="stMetricValue"] * {{ white-space: normal !important; overflow: visible !important;
  text-overflow: clip !important; line-height: 1.1; }}
[data-testid="stMetricLabel"] p {{ font-weight: 500; }}

/* "What we found" boxes: yellow note with a red drop cap, like a newspaper lede */
[class*="st-key-note"] {{
  background: {YELLOW}; border: 2px solid {INK}; box-shadow: 6px 6px 0 {INK}; padding: 18px 22px;
}}
[class*="st-key-note"] p:first-of-type::first-letter {{
  font-family: {SERIF}; font-weight: 800; font-size: 3.4em; float: left;
  line-height: .82; margin: 6px 10px 0 0; color: {RED};
}}

/* Chart frames: white block, no movement (so hovering a chart stays steady) */
[class*="st-key-box"] {{
  background: #fff; border: 2px solid {INK}; box-shadow: 5px 5px 0 {INK}; padding: 10px 12px;
}}
[data-testid="stDataFrame"] {{ border: 2px solid {INK}; box-shadow: 5px 5px 0 {INK}; }}
[data-testid="stExpander"] details {{ background: #fff; border: 2px solid {INK}; }}

/* Tabs: chunky labels, the open tab is black with yellow text */
[data-testid="stTabs"] [role="tablist"] {{ gap: 8px; border-bottom: 3px solid {INK}; }}
[data-testid="stTab"] {{
  border: 2px solid {INK} !important; border-bottom: none !important; background: #fff !important;
  padding: 0 18px !important; transition: background .12s;
}}
[data-testid="stTab"] p {{ font-weight: 700; text-transform: uppercase; letter-spacing: .05em; color: {INK}; }}
[data-testid="stTab"]:hover {{ background: {YELLOW} !important; }}
[data-testid="stTab"][aria-selected="true"] {{ background: {INK} !important; }}
[data-testid="stTab"][aria-selected="true"] p {{ color: {YELLOW} !important; }}
[data-testid="stTab"] .react-aria-SelectionIndicator {{ display: none !important; }}

/* Buttons: yellow block that presses down */
.stButton button, .stDownloadButton button {{
  background: {YELLOW}; color: {INK}; border: 2px solid {INK}; box-shadow: 4px 4px 0 {INK};
  font-weight: 700; transition: transform .12s, box-shadow .12s;
}}
.stButton button:hover, .stDownloadButton button:hover {{
  transform: translate(4px, 4px); box-shadow: 0 0 0 {INK}; color: {INK}; border-color: {INK};
}}

/* Masthead (newspaper top) */
.rg-mast {{ border-top: 6px solid {INK}; border-bottom: 2px solid {INK}; padding: 8px 0;
  display: flex; justify-content: space-between; gap: 12px; flex-wrap: wrap;
  font-family: {MONO}; font-size: 12px; letter-spacing: .08em; text-transform: uppercase; }}
.rg-title {{ font-family: {SERIF}; font-weight: 800; font-size: clamp(52px, 8vw, 104px);
  line-height: .9; letter-spacing: -.035em; margin: 18px 0 10px; color: {INK}; }}
.rg-title span {{ background: {YELLOW}; border: 3px solid {INK}; box-shadow: 7px 7px 0 {INK};
  padding: 0 .12em; margin-left: .08em; display: inline-block; transform: rotate(-2deg);
  transition: transform .2s; }}
.rg-title span:hover {{ transform: rotate(2deg) scale(1.04); }}
.rg-dek {{ font-family: {SERIF}; font-size: 22px; line-height: 1.35; max-width: 820px; margin: 0 0 6px; }}
.rg-byline {{ font-family: {MONO}; font-size: 12px; letter-spacing: .06em; text-transform: uppercase;
  border-bottom: 1px solid {INK}; padding-bottom: 12px; margin-bottom: 18px; }}

/* Kicker: small red label above a heading */
.rg-kicker {{ display: inline-block; background: {RED}; color: #fff; font-family: {MONO};
  font-size: 12px; font-weight: 600; letter-spacing: .12em; text-transform: uppercase;
  padding: 3px 9px; margin: 10px 0 2px; }}

/* Stock-ticker strip: scrolls, pauses when you hover it */
.rg-ticker {{ display: flex; border: 2px solid {INK}; background: {INK}; box-shadow: 5px 5px 0 {RED};
  overflow: hidden; white-space: nowrap; font-family: {MONO}; font-size: 14px; margin: 6px 0 22px; }}
.rg-tlabel {{ background: {YELLOW}; color: {INK}; font-weight: 600; padding: 9px 12px;
  border-right: 2px solid {INK}; flex: none; z-index: 1; }}
.rg-window {{ overflow: hidden; flex: 1; }}
.rg-track {{ display: inline-block; padding: 9px 0; animation: rg-scroll 70s linear infinite; color: #F4EBD8; }}
.rg-ticker:hover .rg-track {{ animation-play-state: paused; }}
.rg-item {{ margin: 0 26px; }}
.rg-item b {{ color: {YELLOW}; font-weight: 600; }}
.rg-down {{ color: #FF7A6E; }}  .rg-up {{ color: #6EE7A8; }}
@keyframes rg-scroll {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-50%); }} }}

/* Affordability gauge (Find help tab) */
.rg-gauge {{ position: relative; height: 34px; background: #fff; border: 2px solid {INK};
  box-shadow: 5px 5px 0 {INK}; margin: 8px 0 30px; }}
.rg-fill {{ height: 100%; transition: width .4s; }}
.rg-line {{ position: absolute; top: -8px; bottom: -8px; width: 3px; background: {INK}; }}
.rg-line span {{ position: absolute; top: 100%; left: 6px; font-family: {MONO}; font-size: 12px; white-space: nowrap; }}

/* Footnotes */
.rg-foot {{ border-top: 3px solid {INK}; margin-top: 36px; padding-top: 10px;
  font-family: {MONO}; font-size: 12px; line-height: 1.6; }}

/* Custom pointer: hidden normal cursor, except over charts, tables and inputs */
body.rg-cursor-on *:not(.js-plotly-plot, .js-plotly-plot *, [data-testid="stDataFrame"],
  [data-testid="stDataFrame"] *, input, textarea, [data-baseweb="select"], [data-baseweb="select"] *) {{
  cursor: none !important;
}}
#rg-cursor {{ position: fixed; left: 0; top: 0; width: 18px; height: 18px; background: {INK};
  border: 2px solid {YELLOW}; pointer-events: none; z-index: 999999;
  transition: width .15s, height .15s, background .15s, opacity .15s; }}
#rg-cursor.big {{ width: 42px; height: 42px; background: {RED}; border-color: {INK}; }}
#rg-cursor.hide {{ opacity: 0; }}

@media (prefers-reduced-motion: reduce) {{
  .rg-track {{ animation: none; }}
  [data-testid="stMetric"]:hover, [class*="st-key-card"]:hover {{ transform: none; }}
}}
</style>
"""

CURSOR_JS = """
<script>
(function () {
  const on = __ON__;
  const body = document.body;
  let cur = document.getElementById('rg-cursor');
  if (!on) { body.classList.remove('rg-cursor-on'); if (cur) cur.style.display = 'none'; return; }
  body.classList.add('rg-cursor-on');
  if (!cur) { cur = document.createElement('div'); cur.id = 'rg-cursor'; body.appendChild(cur); }
  cur.style.display = 'block';
  if (window.__rgCursor) return;          /* listeners only once, even after Streamlit reruns */
  window.__rgCursor = true;
  const NATIVE = '.js-plotly-plot, [data-testid="stDataFrame"], input, textarea, [data-baseweb="select"]';
  const HOT = '[data-testid="stMetric"], [class*="st-key-card"], button, a, .rg-title span, .rg-ticker';
  document.addEventListener('mousemove', function (e) {
    const c = document.getElementById('rg-cursor');
    if (!c || !body.classList.contains('rg-cursor-on')) return;
    c.style.transform = 'translate(' + e.clientX + 'px,' + e.clientY + 'px) translate(-50%,-50%)';
    const t = e.target instanceof Element ? e.target : null;
    const native = t && t.closest(NATIVE);
    c.classList.toggle('hide', !!native);
    c.classList.toggle('big', !native && !!(t && t.closest(HOT)));
  }, { passive: true });
  document.addEventListener('mouseleave', function () {
    const c = document.getElementById('rg-cursor'); if (c) c.classList.add('hide');
  });
})();
</script>
"""


def apply_theme(cursor_on=True):
    """Add the page style and (optionally) the custom pointer."""
    st.html(CSS)
    st.html(CURSOR_JS.replace("__ON__", "true" if cursor_on else "false"),
            unsafe_allow_javascript=True)


def masthead(left, middle, right, dek, byline):
    """Newspaper-style top of the page."""
    st.html(f"""
    <div class="rg-mast"><span>{left}</span><span>{middle}</span><span>{right}</span></div>
    <div class="rg-title">RentGap<span>BC</span></div>
    <p class="rg-dek">{dek}</p>
    <div class="rg-byline">{byline}</div>
    """)


def ticker(label, items):
    """Stock-ticker strip. items = list of (name, value_text, change, is_down)."""
    cells = "".join(
        f'<span class="rg-item"><b>{name.upper()}</b> {value} '
        f'<span class="{"rg-down" if down else "rg-up"}">{"▼" if down else "▲"} {change}</span></span>'
        for name, value, change, down in items
    )
    st.html(f'<div class="rg-ticker"><div class="rg-tlabel">{label}</div>'
            f'<div class="rg-window"><div class="rg-track">{cells}{cells}</div></div></div>')


def kicker(text):
    """Small red label above a heading, like a newspaper section tag."""
    st.html(f'<span class="rg-kicker">{text}</span>')


def gauge(share, limit=30, scale=60):
    """Bar showing rent as % of income, with the 30% affordability line marked."""
    width = min(share, scale) / scale * 100
    colour = RED if share >= limit else "#0B8A4A"
    st.html(f"""
    <div class="rg-gauge">
      <div class="rg-fill" style="width:{width:.1f}%;background:{colour}"></div>
      <div class="rg-line" style="left:{limit / scale * 100:.1f}%"><span>{limit}% affordability line</span></div>
    </div>""")


def footnote(text):
    st.html(f'<div class="rg-foot">{text}</div>')
