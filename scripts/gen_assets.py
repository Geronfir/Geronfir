#!/usr/bin/env python3
"""Generate self-contained animated SVG assets for the GitHub profile README.

GitHub strips <style>, <script> and inline style attributes from README.md, but
it renders SVGs referenced as images and runs CSS/SMIL animations inside them.
Everything stays self-hosted and uses the portfolio palette only.

Run: python3 scripts/gen_assets.py
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

BG, PANEL, PANEL2, BORDER = "#0d1117", "#161b22", "#1c2230", "#30363d"
FG, MUTED, BLUE, GREEN, PURPLE = "#e6edf3", "#8b949e", "#58a6ff", "#3fb950", "#d2a8ff"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

COMMON_CSS = f"""
  @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important }} }}
  .fade {{ animation: fade .8s ease-out both }}
  @keyframes fade {{ from {{ opacity:0; transform:translateY(8px) }} to {{ opacity:1; transform:none }} }}
  .blink {{ animation: blink 1s step-end infinite }}
  @keyframes blink {{ 50% {{ opacity:0 }} }}
  .pulse {{ animation: pulse 2.4s ease-in-out infinite }}
  @keyframes pulse {{ 50% {{ opacity:.25 }} }}
  .mono {{ font-family:{MONO} }}
  .fg {{ fill:{FG} }} .dim {{ fill:{MUTED} }} .blue {{ fill:{BLUE} }}
  .green {{ fill:{GREEN} }} .purple {{ fill:{PURPLE} }}
"""


def frame(w, h, body, css="", defs=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
 viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">
<defs>
<style><![CDATA[
{COMMON_CSS}
{css}
]]></style>
{defs}
</defs>
{body}
</svg>
'''


def rect(x, y, w, h, fill, rx=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {extra}/>'


def text(x, y, s, fill, size=14, extra=""):
    return (f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" '
            f'font-family="{MONO}" {extra}>{s}</text>')


# ---------------------------------------------------------------- hero.svg
hero_css = f"""
  .grid {{ animation: gridmove 8s linear infinite }}
  @keyframes gridmove {{ to {{ transform: translateY(40px) }} }}
  .driftA {{ animation: driftA 13s ease-in-out infinite alternate }}
  @keyframes driftA {{ to {{ transform: translate(70px, 24px) scale(1.12) }} }}
  .driftB {{ animation: driftB 16s ease-in-out infinite alternate }}
  @keyframes driftB {{ to {{ transform: translate(-60px, -18px) scale(1.08) }} }}
  .grain {{ animation: grain 9s steps(6) infinite }}
  @keyframes grain {{ 0% {{ opacity:.12 }} 50% {{ opacity:.2 }} 100% {{ opacity:.12 }} }}
  .scan {{ animation: scan 7s linear infinite }}
  @keyframes scan {{ 0% {{ transform: translateY(-140px) }} 100% {{ transform: translateY(340px) }} }}
  .typed {{ animation: type 3s steps(44,end) both }}
  @keyframes type {{ from {{ clip-path: inset(0 100% 0 0) }} to {{ clip-path: inset(0 0 0 0) }} }}
  .caret {{ animation: blink 1s step-end infinite; animation-delay: 3s }}
  @keyframes blink {{ 50% {{ opacity:0 }} }}
  .shine {{ animation: shine 5.5s ease-in-out infinite }}
  @keyframes shine {{ 0% {{ transform: translateX(-220px) }} 55%,100% {{ transform: translateX(1120px) }} }}
  .barfill {{ transform-origin: 32px 0; animation: barfill 2.2s cubic-bezier(.2,.8,.2,1) .6s both }}
  @keyframes barfill {{ from {{ transform: scaleX(0) }} to {{ transform: scaleX(1) }} }}
  .barspark {{ animation: spark 2.6s ease-in-out infinite }}
  @keyframes spark {{ 0%,100% {{ opacity:0; transform:translateX(0) }} 45% {{ opacity:.9 }} 70%,100% {{ transform:translateX(780px) }} }}
  .p1 {{ animation: float 8s ease-in-out infinite }}
  .p2 {{ animation: float 10s ease-in-out 1.4s infinite }}
  .p3 {{ animation: float 7s ease-in-out 2.6s infinite }}
  @keyframes float {{ 0%,100% {{ transform:translateY(0); opacity:.12 }} 50% {{ transform:translateY(-30px); opacity:.75 }} }}
"""
hero_defs = f'''
<filter id="blur"><feGaussianBlur stdDeviation="26"/></filter>
<filter id="soft"><feGaussianBlur stdDeviation="7"/></filter>
<filter id="grainf">
  <feTurbulence type="fractalNoise" baseFrequency=".7" numOctaves="2" seed="7" stitchTiles="stitch"/>
  <feColorMatrix type="saturate" values="0"/>
  <feComponentTransfer><feFuncA type="linear" slope=".16"/></feComponentTransfer>
</filter>
<radialGradient id="auroraB"><stop offset="0" stop-color="{BLUE}" stop-opacity=".55"/>
  <stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>
<radialGradient id="auroraG"><stop offset="0" stop-color="{GREEN}" stop-opacity=".4"/>
  <stop offset="1" stop-color="{GREEN}" stop-opacity="0"/></radialGradient>
<linearGradient id="blobGrad" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="{BLUE}" stop-opacity=".5"/>
  <stop offset="1" stop-color="{PURPLE}" stop-opacity=".25"/></linearGradient>
<linearGradient id="shine" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="{BLUE}" stop-opacity="0"/>
  <stop offset=".5" stop-color="{BLUE}" stop-opacity=".55"/>
  <stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></linearGradient>
<linearGradient id="scan" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="{BLUE}" stop-opacity="0"/>
  <stop offset="1" stop-color="{BLUE}" stop-opacity=".13"/></linearGradient>
<clipPath id="cardClip"><rect x="0" y="0" width="880" height="320" rx="16"/></clipPath>
<clipPath id="titleClip"><text x="440" y="176" text-anchor="middle" font-size="62"
  font-weight="700" letter-spacing="5" font-family="{MONO}">GERONFIR</text></clipPath>
<path id="route" d="M40 292 C 240 250, 260 120, 440 150 S 700 250, 842 96" fill="none"/>
'''
grid_lines = "".join(
    f'<line x1="0" y1="{y}" x2="880" y2="{y}" stroke="{BLUE}" stroke-opacity=".07"/>'
    for y in range(0, 881, 40)
) + "".join(
    f'<line x1="{x}" y1="0" x2="{x}" y2="320" stroke="{BLUE}" stroke-opacity=".05"/>'
    for x in range(0, 881, 40)
)
floor = "".join(
    f'<line x1="440" y1="320" x2="{x}" y2="228" stroke="{BLUE}" stroke-opacity=".08"/>'
    for x in range(60, 881, 90)
)
hero_body = f'''
{rect(0, 0, 880, 320, BG, 16, f'stroke="{BORDER}" stroke-width="1"')}
<g clip-path="url(#cardClip)">
  <ellipse cx="170" cy="50" rx="250" ry="140" fill="url(#auroraB)" class="driftA"/>
  <ellipse cx="730" cy="280" rx="270" ry="130" fill="url(#auroraG)" class="driftB"/>
  <g filter="url(#blur)" opacity=".16">
    <path fill="url(#blobGrad)" d="M280 150 C 330 80, 520 80, 590 140 C 660 200, 560 250, 430 240 C 300 230, 230 220, 280 150 Z">
      <animate attributeName="d" dur="9s" repeatCount="indefinite"
        values="M280 150 C 330 80, 520 80, 590 140 C 660 200, 560 250, 430 240 C 300 230, 230 220, 280 150 Z;
                M300 130 C 360 110, 500 60, 600 150 C 640 230, 540 240, 420 250 C 290 260, 240 170, 300 130 Z;
                M280 150 C 330 80, 520 80, 590 140 C 660 200, 560 250, 430 240 C 300 230, 230 220, 280 150 Z"/>
    </path>
  </g>
  <g class="grid">{grid_lines}</g>
  <g>{floor}</g>
  <rect x="0" y="0" width="880" height="320" filter="url(#grainf)" class="grain"/>
  <rect x="1" y="1" width="878" height="318" fill="url(#scan)" class="scan"/>
  <use xlink:href="#route" stroke="{BLUE}" stroke-opacity=".16" stroke-width="1.5" stroke-dasharray="4 7"/>
  <circle r="3.5" fill="{GREEN}">
    <animateMotion dur="7s" repeatCount="indefinite" rotate="auto"><mpath xlink:href="#route"/></animateMotion>
  </circle>
</g>
{rect(0, 0, 880, 38, PANEL, 16)}{rect(0, 24, 880, 14, PANEL)}
<circle cx="24" cy="19" r="5" fill="{MUTED}"/><circle cx="42" cy="19" r="5" fill="{BLUE}"/>
<circle cx="60" cy="19" r="5" fill="{GREEN}" class="pulse"/>
{text(840, 24, "zsh", MUTED, 12, 'text-anchor="end"')}
<g class="typed"><text x="32" y="76" font-size="16">
  <tspan fill="{GREEN}">geronfir@laptop</tspan><tspan fill="{MUTED}">:</tspan><tspan fill="{BLUE}">~</tspan><tspan fill="{MUTED}">$ ./upgrade --from=termux</tspan>
</text></g>
<rect x="452" y="63" width="9" height="17" fill="{BLUE}" class="caret"/>
<g class="fade" style="animation-delay:.35s">
  <text x="440" y="176" text-anchor="middle" font-size="62" font-weight="700" letter-spacing="5"
        font-family="{MONO}" fill="{BLUE}" opacity=".28" filter="url(#soft)">GERONFIR</text>
  <text x="440" y="176" text-anchor="middle" font-size="62" font-weight="700" letter-spacing="5"
        font-family="{MONO}" fill="{FG}">GERONFIR</text>
  <g clip-path="url(#titleClip)"><rect x="0" y="108" width="180" height="82" fill="url(#shine)" class="shine"/></g>
</g>
<g class="fade" style="animation-delay:1s">{text(440, 212, "Born in Termux. Now on a laptop. Still terminal-first.", MUTED, 16, 'text-anchor="middle"')}</g>
{rect(32, 244, 816, 8, PANEL2, 4)}
<rect x="32" y="244" width="816" height="8" rx="4" fill="{BLUE}" class="barfill"/>
<rect x="32" y="244" width="40" height="8" rx="4" fill="{FG}" opacity=".5" class="barspark"/>
{text(32, 280, "terminal-first workflow", MUTED, 12)}
{text(848, 280, "100% shipped", GREEN, 12, 'text-anchor="end"')}
<circle cx="780" cy="120" r="3" fill="{BLUE}" class="p1"/>
<circle cx="820" cy="180" r="2.5" fill="{GREEN}" class="p2"/>
<circle cx="100" cy="150" r="3" fill="{PURPLE}" class="p3"/>
'''
(OUT / "hero.svg").write_text(frame(880, 320, hero_body, hero_css, hero_defs))

# ---------------------------------------------------------------- now.svg
now_css = f"""
  .ring {{ transform-origin: 76px 76px; animation: spin 9s linear infinite }}
  .ring2 {{ transform-origin: 76px 76px; animation: spin 6s linear infinite reverse }}
  @keyframes spin {{ to {{ transform: rotate(360deg) }} }}
  .eq rect {{ transform-box: fill-box; transform-origin: center; animation: eq 1.1s ease-in-out infinite alternate }}
  .eq rect:nth-child(2) {{ animation-delay:.15s }} .eq rect:nth-child(3) {{ animation-delay:.3s }}
  .eq rect:nth-child(4) {{ animation-delay:.45s }} .eq rect:nth-child(5) {{ animation-delay:.6s }}
  @keyframes eq {{ from {{ transform:scaleY(.2) }} to {{ transform:scaleY(1) }} }}
  .line {{ animation: fadein .6s ease-out both }}
  @keyframes fadein {{ from {{ opacity:0 }} to {{ opacity:1 }} }}
  .node {{ animation: pulse 2.6s ease-in-out infinite }}
  .node:nth-of-type(2) {{ animation-delay:.6s }} .node:nth-of-type(3) {{ animation-delay:1.2s }}
  @keyframes pulse {{ 50% {{ opacity:.2 }} }}
"""
now_defs = f'''
<path id="e1" d="M180 122 L300 52" fill="none"/>
<path id="e2" d="M180 122 L340 122" fill="none"/>
<path id="e3" d="M300 52 L340 122" fill="none"/>
<filter id="nblur"><feGaussianBlur stdDeviation="5"/></filter>
'''
now_body = f'''
{rect(0, 0, 880, 152, PANEL, 14, f'stroke="{BORDER}" stroke-width="1"')}
{rect(0, 20, 4, 112, GREEN, 2)}
<g filter="url(#nblur)" opacity=".22"><ellipse cx="76" cy="76" rx="42" ry="42" fill="{BLUE}"/></g>
<circle cx="76" cy="76" r="48" fill="none" stroke="{BORDER}" stroke-width="2"/>
<g class="ring"><circle cx="76" cy="76" r="44" fill="none" stroke="{BLUE}" stroke-width="2.5" stroke-dasharray="18 258" stroke-linecap="round"/></g>
<g class="ring2"><circle cx="76" cy="76" r="36" fill="none" stroke="{GREEN}" stroke-width="2" stroke-dasharray="8 218" stroke-linecap="round"/></g>
{text(76, 82, "NOW", BLUE, 18, 'text-anchor="middle" letter-spacing="2"')}
<g opacity=".2"><use xlink:href="#e1" stroke="{BLUE}"/><use xlink:href="#e2" stroke="{BLUE}"/><use xlink:href="#e3" stroke="{GREEN}"/></g>
<circle r="3" fill="{BLUE}"><animateMotion dur="4s" repeatCount="indefinite"><mpath xlink:href="#e1"/></animateMotion></circle>
<circle r="3" fill="{GREEN}"><animateMotion dur="5s" repeatCount="indefinite"><mpath xlink:href="#e2"/></animateMotion></circle>
<circle r="2.5" fill="{PURPLE}"><animateMotion dur="4.6s" repeatCount="indefinite"><mpath xlink:href="#e3"/></animateMotion></circle>
<circle cx="180" cy="122" r="3" fill="{BLUE}" class="node"/>
<circle cx="300" cy="52" r="3" fill="{GREEN}" class="node"/>
<circle cx="340" cy="122" r="3" fill="{PURPLE}" class="node"/>
{text(374, 44, "CURRENTLY BUILDING", BLUE, 12, 'letter-spacing="2"')}
<g class="line" style="animation-delay:.2s">{text(374, 76, "Kotlin  /  ESP32-S3  /  Gemini Live API", FG, 17)}</g>
<g class="line" style="animation-delay:.45s">{text(374, 102, "Lua  /  Yazi  /  terminal tooling", MUTED, 15)}</g>
<g class="line" style="animation-delay:.7s">{text(374, 126, "AI agents for planning and shipping side projects", MUTED, 14)}</g>
<g class="eq">{rect(790, 96, 7, 32, BLUE, 3)}{rect(804, 84, 7, 44, GREEN, 3)}{rect(818, 74, 7, 54, BLUE, 3)}{rect(832, 88, 7, 40, PURPLE, 3)}{rect(846, 99, 7, 29, GREEN, 3)}</g>
'''
(OUT / "now.svg").write_text(frame(880, 152, now_body, now_css, now_defs))


# ------------------------------------------------------------ project cards
def project(file, accent, badge, title, subtitle, icon, css, defs=""):
    body = f'''
{rect(0, 0, 880, 118, PANEL, 14, f'stroke="{BORDER}" stroke-width="1"')}
{rect(0, 18, 4, 82, accent, 2)}
{icon}
{text(122, 50, title, FG, 21, 'font-weight="700"')}
{text(122, 78, subtitle, MUTED, 13)}
{rect(706, 40, 150, 38, PANEL2, 19, f'stroke="{BORDER}" stroke-width="1"')}
{text(781, 64, badge, accent, 13, 'text-anchor="middle" letter-spacing="1"')}
'''
    (OUT / file).write_text(frame(880, 118, body, css, defs))


vox_css = f"""
  .orbit {{ transform-origin: 60px 59px; animation: spin 7s linear infinite }}
  @keyframes spin {{ to {{ transform: rotate(360deg) }} }}
  .wave {{ animation: wave 4s ease-in-out infinite alternate }}
  @keyframes wave {{ to {{ transform: scaleY(1.18) }} }}
"""
vox_defs = f'''
<path id="vroute" d="M38 60 Q 50 34 60 60 T 84 60" fill="none"/>
<filter id="vglow"><feGaussianBlur stdDeviation="4"/></filter>
'''
vox_icon = f'''
{rect(30, 29, 60, 60, PANEL2, 10, f'stroke="{BORDER}" stroke-width="1"')}
<g class="orbit"><circle cx="60" cy="59" r="38" fill="none" stroke="{BLUE}" stroke-width="2" stroke-dasharray="6 232" stroke-linecap="round"/></g>
<use xlink:href="#vroute" stroke="{BLUE}" stroke-opacity=".18"/>
<g class="wave" filter="url(#vglow)" opacity=".55">
  <path d="M38 60 Q 50 34 60 60 T 84 60" fill="none" stroke="{GREEN}" stroke-width="6" stroke-linecap="round">
    <animate attributeName="d" dur="4s" repeatCount="indefinite"
      values="M38 60 Q 50 34 60 60 T 84 60;
              M38 60 Q 50 82 60 60 T 84 60;
              M38 60 Q 50 34 60 60 T 84 60"/>
  </path>
</g>
<circle r="2.5" fill="{BLUE}"><animateMotion dur="3.4s" repeatCount="indefinite"><mpath xlink:href="#vroute"/></animateMotion></circle>
{text(60, 82, "ESP32", MUTED, 9, 'text-anchor="middle"')}
'''
project("voxnova.svg", BLUE, "AI + HARDWARE", "Voxnova-esp32",
        "Gemini Live voice assistant on ESP32-S3", vox_icon, vox_css, vox_defs)

lex_css = f"""
  .hand {{ transform-origin: 60px 59px; animation: spin 8s linear infinite }}
  @keyframes spin {{ to {{ transform: rotate(360deg) }} }}
  .ripple {{ transform-origin: 60px 59px; animation: ripple 3s ease-out infinite }}
  .ripple2 {{ transform-origin: 60px 59px; animation: ripple 3s ease-out 1.5s infinite }}
  @keyframes ripple {{ 0% {{ transform:scale(.5); opacity:.8 }} 100% {{ transform:scale(1.5); opacity:0 }} }}
  .tick {{ animation: pulse 2s ease-in-out infinite }}
  @keyframes pulse {{ 50% {{ opacity:.25 }} }}
"""
lex_icon = f'''
<circle cx="60" cy="59" r="29" fill="{PANEL2}" stroke="{BORDER}" stroke-width="2"/>
<circle cx="60" cy="59" r="24" fill="none" stroke="{BLUE}" stroke-width="1" stroke-dasharray="3 5"/>
<circle cx="60" cy="59" r="20" fill="none" stroke="{GREEN}" stroke-width="1" class="ripple"/>
<circle cx="60" cy="59" r="20" fill="none" stroke="{GREEN}" stroke-width="1" class="ripple2"/>
<g class="hand"><line x1="60" y1="59" x2="60" y2="38" stroke="{GREEN}" stroke-width="3" stroke-linecap="round"/>
<line x1="60" y1="59" x2="76" y2="59" stroke="{BLUE}" stroke-width="2" stroke-linecap="round"/></g>
<circle cx="60" cy="59" r="3" fill="{FG}"/><circle cx="84" cy="35" r="4" fill="{GREEN}" class="tick"/>
'''
project("lexiclock.svg", GREEN, "71 TESTS PASS", "Lexiclock",
        "Word-clock widget, pure-Kotlin engine, 71 JVM tests", lex_icon, lex_css)

bif_css = f"""
  .travel {{ animation: travel 3.8s ease-in-out infinite }}
  @keyframes travel {{ 0%,8% {{ transform:translateX(0) }} 44%,56% {{ transform:translateX(28px) }} 92%,100% {{ transform:translateX(0) }} }}
  .split {{ animation: split 3.8s ease-in-out infinite }}
  @keyframes split {{ 50% {{ transform:translateX(3px) }} }}
  .spark {{ animation: pulse 1.9s ease-in-out infinite }}
  @keyframes pulse {{ 50% {{ opacity:.25 }} }}
"""
bif_icon = f'''
{rect(28, 32, 28, 54, PANEL2, 6, f'stroke="{BORDER}" stroke-width="1"')}
{rect(64, 32, 28, 54, PANEL2, 6, f'stroke="{BORDER}" stroke-width="1"')}
<g class="split"><line x1="60" y1="32" x2="60" y2="86" stroke="{BLUE}" stroke-width="2"/></g>
<g class="travel">{rect(35, 42, 14, 10, BLUE, 3)}</g>
{text(78, 56, "↔", GREEN, 15, 'text-anchor="middle" class="spark"')}
'''
project("bifold.svg", PURPLE, "TERMINAL TUI", "Bifold.yazi",
        "Dual-pane Yazi plugin written in pure Lua", bif_icon, bif_css)

# ---------------------------------------------------------------- stack.svg
stack_css = f"""
  .chip {{ animation: chipin .6s ease-out both }}
  @keyframes chipin {{ from {{ opacity:0; transform:translateY(10px) }} to {{ opacity:1; transform:none }} }}
  .flow {{ animation: flow 4s linear infinite }}
  @keyframes flow {{ to {{ transform: translateX(700px) }} }}
  .led {{ animation: pulse 1.8s ease-in-out infinite }}
  @keyframes pulse {{ 50% {{ opacity:.25 }} }}
  .glyph {{ animation: glyph 3.2s ease-in-out infinite }}
  @keyframes glyph {{ 50% {{ opacity:.55 }} }}
"""
stack_defs = f'''
<linearGradient id="linegrad" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="{BLUE}" stop-opacity="0"/>
  <stop offset=".5" stop-color="{BLUE}" stop-opacity=".8"/>
  <stop offset="1" stop-color="{GREEN}" stop-opacity="0"/></linearGradient>
'''


def chip(x, label, glyph, accent, delay):
    size = 11 if len(label) > 9 else 12
    return f'''
<g class="chip" style="animation-delay:{delay}s">
  {rect(x, 48, 130, 40, PANEL2, 10, f'stroke="{BORDER}" stroke-width="1"')}
  {glyph}
  {text(x + 40, 73, label, FG, size)}
</g>'''


x0 = [28, 166, 304, 442, 580, 718]

# Android: robot head with antennas and two eyes
android = (f'<rect x="{x0[0]+14}" y="61" width="20" height="14" rx="7" fill="none" stroke="{BLUE}" stroke-width="1.6"/>'
           f'<line x1="{x0[0]+18}" y1="61" x2="{x0[0]+16}" y2="56" stroke="{BLUE}" stroke-width="1.4"/>'
           f'<line x1="{x0[0]+30}" y1="61" x2="{x0[0]+32}" y2="56" stroke="{BLUE}" stroke-width="1.4"/>'
           f'<circle cx="{x0[0]+19}" cy="68" r="1.6" fill="{BLUE}"/>'
           f'<circle cx="{x0[0]+29}" cy="68" r="1.6" fill="{BLUE}"/>')

# HTML: angle brackets
html = text(x0[1] + 15, 73, "&lt;&gt;", BLUE, 14, 'font-weight="700" class="glyph"')

# CSS: stacked style layers
css = "".join(
    rect(x0[2] + 15 + (2 if i == 1 else 0), 62 + i * 5, 16, 2.5, GREEN if i == 1 else BLUE, 1)
    for i in range(3)
)

# JS: square badge with letters
js = (rect(x0[3] + 15, 60, 20, 16, PANEL2, 4, f'stroke="{PURPLE}" stroke-width="1.2"')
      + text(x0[3] + 25, 72, "JS", PURPLE, 11, 'text-anchor="middle" font-weight="700"'))

# Python: two interlocking bands
python = (rect(x0[4] + 16, 61, 16, 6, BLUE, 3)
          + rect(x0[4] + 16, 69, 16, 6, GREEN, 3)
          + f'<circle cx="{x0[4]+32}" cy="64" r="2" fill="{BLUE}"/>'
          + f'<circle cx="{x0[4]+16}" cy="75" r="2" fill="{GREEN}"/>')

# Cybersecurity: shield with check mark
cyber = (f'<path d="M{x0[5]+24} 60 L{x0[5]+33} 63 L{x0[5]+33} 69 Q{x0[5]+33} 76 {x0[5]+24} 79 '
         f'Q{x0[5]+15} 76 {x0[5]+15} 69 L{x0[5]+15} 63 Z" fill="none" stroke="{GREEN}" stroke-width="1.6"/>'
         f'<polyline points="{x0[5]+20},69 {x0[5]+23},72 {x0[5]+28},66" fill="none" stroke="{GREEN}" '
         f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" class="glyph"/>')

stack_body = f'''
{rect(0, 0, 880, 108, PANEL, 14, f'stroke="{BORDER}" stroke-width="1"')}
{text(28, 34, "STACK", BLUE, 12, 'letter-spacing="2"')}
<circle cx="86" cy="30" r="4" fill="{GREEN}" class="led"/>
{rect(28, 98, 824, 1, BORDER)}
<rect x="28" y="97" width="120" height="3" rx="1" fill="url(#linegrad)" class="flow"/>
{chip(x0[0], "Android", android, BLUE, .1)}
{chip(x0[1], "HTML", html, BLUE, .25)}
{chip(x0[2], "CSS", css, GREEN, .4)}
{chip(x0[3], "JS", js, PURPLE, .55)}
{chip(x0[4], "Python", python, BLUE, .7)}
{chip(x0[5], "Cybersecurity", cyber, GREEN, .85)}
'''
(OUT / "stack.svg").write_text(frame(880, 108, stack_body, stack_css, stack_defs))

print("Generated:", ", ".join(sorted(p.name for p in OUT.glob("*.svg"))))
