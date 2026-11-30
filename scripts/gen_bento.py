#!/usr/bin/env python3
"""Generate static Bento + aurora assets for the profile README.

Self-contained SVGs only. Palette matches the existing portfolio theme.
Run: python3 scripts/gen_bento.py
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

BG, PANEL, PANEL2, BORDER = "#0d1117", "#161b22", "#1c2230", "#30363d"
FG, MUTED, BLUE, GREEN, PURPLE = "#e6edf3", "#8b949e", "#58a6ff", "#3fb950", "#d2a8ff"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

REDUCE = "@media (prefers-reduced-motion: reduce) { * { animation: none !important } }"


def frame(w, h, css, body, defs=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">
<defs><style><![CDATA[{REDUCE}\n{css}]]></style>{defs}</defs>
{body}
</svg>
'''


def rect(x, y, w, h, fill, rx=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {extra}/>'


def text(x, y, s, fill, size=14, extra=""):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-family="{MONO}" {extra}>{s}</text>'


def panel(w, h):
    return rect(1, 1, w - 2, h - 2, PANEL, 14, f'stroke="{BORDER}" stroke-width="2"')


# ---------------------------------------------------------------- typing.svg
typing_css = f"""
  .line {{ opacity:0; animation: show 9s infinite }}
  .l1 {{ opacity:1; animation-delay:0s }}
  .l2 {{ animation-delay:3s }}
  .l3 {{ animation-delay:6s }}
  @keyframes show {{ 0%,28% {{ opacity:1; transform:none }} 33%,95% {{ opacity:0; transform:translateY(-7px) }} 100% {{ opacity:1; transform:translateY(7px) }} }}
  .caret {{ animation: blink 1s step-end infinite }}
  @keyframes blink {{ 50% {{ opacity:0 }} }}
  .led {{ animation: pulse 2.2s ease-in-out infinite }}
  @keyframes pulse {{ 50% {{ opacity:.3 }} }}
"""
typing_body = f'''
{panel(880, 64)}
<circle cx="26" cy="32" r="4" fill="{GREEN}" class="led"/>
<g class="line l1">{text(440, 40, "Android &amp; embedded developer", FG, 18, 'text-anchor="middle" font-weight="700"')}</g>
<g class="line l2">{text(440, 40, "Building small, sharp software", BLUE, 18, 'text-anchor="middle" font-weight="700"')}</g>
<g class="line l3">{text(440, 40, "Kotlin  ·  ESP32  ·  security", PURPLE, 18, 'text-anchor="middle" font-weight="700"')}</g>
<rect x="812" y="23" width="8" height="19" rx="2" fill="{GREEN}" class="caret"/>
'''
(OUT / "typing.svg").write_text(frame(880, 64, typing_css, typing_body))

# ------------------------------------------------------------ bento-about.svg
about_css = f"""
  .blob {{ animation: drift 12s ease-in-out infinite alternate }}
  @keyframes drift {{ to {{ transform: translate(40px, 18px) scale(1.12) }} }}
  .dot {{ animation: pulse 2.4s ease-in-out infinite }}
  @keyframes pulse {{ 50% {{ opacity:.25 }} }}
  .flow {{ animation: flow 5s linear infinite }}
  @keyframes flow {{ to {{ transform: translateX(360px) }} }}
"""
about_defs = f'''
<filter id="blur"><feGaussianBlur stdDeviation="20"/></filter>
<radialGradient id="ab"><stop offset="0" stop-color="{BLUE}" stop-opacity=".45"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>
'''
about_body = f'''
{panel(430, 180)}
<ellipse cx="60" cy="40" rx="110" ry="80" fill="url(#ab)" class="blob" filter="url(#blur)"/>
{text(24, 34, "ABOUT", BLUE, 12, 'letter-spacing="2"')}
<circle cx="80" cy="30" r="4" fill="{GREEN}" class="dot"/>
{text(24, 76, "Small, sharp software.", FG, 19, 'font-weight="700"')}
{text(24, 106, "Tested, scripted, shipped.", MUTED, 14)}
{text(24, 130, "Android  ·  embedded  ·  security", MUTED, 13)}
{text(24, 158, "Based in Indonesia", GREEN, 12)}
{rect(24, 172, 380, 2, BORDER)}
<rect x="24" y="172" width="90" height="2" rx="1" fill="{BLUE}" class="flow"/>
'''
(OUT / "bento-about.svg").write_text(frame(430, 180, about_css, about_body, about_defs))

# ------------------------------------------------------------------- tiles
def tile(name, accent, badge, title, lines, glyph, css, defs=""):
    body = f'''
{panel(280, 180)}
<g>{glyph}</g>
{text(20, 108, title, FG, 16, 'font-weight="700"')}
{''.join(text(20, 130 + i * 18, line, MUTED, 11) for i, line in enumerate(lines))}
{rect(20, 152, 108, 20, PANEL2, 10, f'stroke="{BORDER}" stroke-width="1"')}
{text(74, 166, badge, accent, 10, 'text-anchor="middle" letter-spacing="1"')}
'''
    (OUT / f"tile-{name}.svg").write_text(frame(280, 180, css, body, defs))


wave_css = f"""
  .ring {{ transform-origin: 52px 50px; animation: spin 8s linear infinite }}
  @keyframes spin {{ to {{ transform: rotate(360deg) }} }}
  .wave {{ animation: wave 3s ease-in-out infinite alternate }}
  @keyframes wave {{ to {{ transform: scaleY(1.25) }} }}
"""
wave_defs = '<path id="wr" d="M32 50 Q42 26 52 50 T72 50" fill="none"/>'
wave_glyph = f'''
{rect(20, 18, 64, 64, PANEL2, 12, f'stroke="{BORDER}" stroke-width="1"')}
<g class="ring"><circle cx="52" cy="50" r="38" fill="none" stroke="{BLUE}" stroke-width="2" stroke-dasharray="5 234" stroke-linecap="round"/></g>
<g class="wave" transform-origin="52 50"><use xlink:href="#wr" stroke="{GREEN}" stroke-width="5" stroke-linecap="round"/></g>
<circle r="3" fill="{BLUE}"><animateMotion dur="3.6s" repeatCount="indefinite"><mpath xlink:href="#wr"/></animateMotion></circle>
'''
# add xlink namespace for tiles that use animateMotion
def with_xlink(svg):
    return svg.replace('<svg xmlns="http://www.w3.org/2000/svg"', '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"', 1)

tile("voxnova", BLUE, "ESP32 + AI", "Voxnova", ["Gemini Live voice", "assistant on a chip"], wave_glyph, wave_css, wave_defs)
p = OUT / "tile-voxnova.svg"
p.write_text(with_xlink(p.read_text()))

clock_css = f"""
  .hand {{ transform-origin: 52px 50px; animation: spin 7s linear infinite }}
  @keyframes spin {{ to {{ transform: rotate(360deg) }} }}
  .ripple {{ transform-origin: 52px 50px; animation: ripple 3s ease-out infinite }}
  @keyframes ripple {{ 0% {{ transform:scale(.6); opacity:.8 }} 100% {{ transform:scale(1.4); opacity:0 }} }}
"""
clock_glyph = f'''
<circle cx="52" cy="50" r="28" fill="{PANEL2}" stroke="{BORDER}" stroke-width="2"/>
<circle cx="52" cy="50" r="23" fill="none" stroke="{BLUE}" stroke-width="1" stroke-dasharray="3 5"/>
<circle cx="52" cy="50" r="19" fill="none" stroke="{GREEN}" class="ripple"/>
<g class="hand"><line x1="52" y1="50" x2="52" y2="32" stroke="{GREEN}" stroke-width="3" stroke-linecap="round"/>
<line x1="52" y1="50" x2="66" y2="50" stroke="{BLUE}" stroke-width="2" stroke-linecap="round"/></g>
<circle cx="52" cy="50" r="3" fill="{FG}"/>
'''
tile("lexiclock", GREEN, "71 TESTS", "Lexiclock", ["Word-clock widget", "pure-Kotlin engine"], clock_glyph, clock_css)

bif_css = f"""
  .travel {{ animation: travel 3.6s ease-in-out infinite }}
  @keyframes travel {{ 0%,10% {{ transform:translateX(0) }} 45%,55% {{ transform:translateX(22px) }} 90%,100% {{ transform:translateX(0) }} }}
"""
bif_glyph = f'''
{rect(22, 22, 28, 56, PANEL2, 6, f'stroke="{BORDER}" stroke-width="1"')}
{rect(60, 22, 28, 56, PANEL2, 6, f'stroke="{BORDER}" stroke-width="1"')}
<line x1="56" y1="22" x2="56" y2="78" stroke="{BLUE}" stroke-width="2"/>
<g class="travel">{rect(29, 32, 14, 10, BLUE, 3)}</g>
{text(74, 52, "↔", GREEN, 16, 'text-anchor="middle"')}
'''
tile("bifold", PURPLE, "PURE LUA", "Bifold", ["Dual-pane layout", "for Yazi"], bif_glyph, bif_css)

# --------------------------------------------------------------- social icons
def icon(name, body):
    css = ".g { animation: pulse 3s ease-in-out infinite } @keyframes pulse { 50% { opacity:.6 } }"
    (OUT / f"icon-{name}.svg").write_text(frame(44, 44, css, body))


icon("github", f'''
<rect x="1" y="1" width="42" height="42" rx="10" fill="{PANEL}" stroke="{BORDER}" stroke-width="2"/>
<path d="M22 9a13 13 0 0 0-4 25c0-3 1-5 2-6-5-1-7-4-7-8 0-2 1-4 2-5-1-3 0-5 0-5 2 0 4 2 5 3a15 15 0 0 1 8 0c1-1 3-3 5-3 0 0 1 2 0 5 1 1 2 3 2 5 0 4-2 7-7 8 1 1 2 3 2 6a13 13 0 0 0-4-25Z" fill="{FG}"/>
''')
icon("globe", f'''
<rect x="1" y="1" width="42" height="42" rx="10" fill="{PANEL}" stroke="{BORDER}" stroke-width="2"/>
<circle cx="22" cy="22" r="13" fill="none" stroke="{BLUE}" stroke-width="2"/>
<path d="M9 22h26 M22 9c5 5 5 21 0 26 M22 9c-5 5-5 21 0 26" fill="none" stroke="{GREEN}" stroke-width="1.5" class="g"/>
''')
icon("mail", f'''
<rect x="1" y="1" width="42" height="42" rx="10" fill="{PANEL}" stroke="{BORDER}" stroke-width="2"/>
<rect x="9" y="14" width="26" height="18" rx="3" fill="none" stroke="{BLUE}" stroke-width="2"/>
<path d="M9 16l13 9 13-9" fill="none" stroke="{GREEN}" stroke-width="2" stroke-linecap="round"/>
''')

print("Generated bento assets:", ", ".join(sorted(p.name for p in OUT.glob("*.svg"))))
