#!/usr/bin/env python3
"""Render a themed contribution heatmap into assets/activity.svg.

Uses GitHub's public contribution fragment, so no token is required.
Designed to run daily from a GitHub Action. Motion is additive: the SVG is
complete and readable even when animations are disabled.
"""
import re
import urllib.request
from pathlib import Path

USER = "Geronfir"
URL = f"https://github.com/users/{USER}/contributions"
OUT = Path(__file__).resolve().parent.parent / "assets" / "activity.svg"

BG, PANEL, BORDER = "#0d1117", "#161b22", "#30363d"
FG, MUTED, BLUE, GREEN = "#e6edf3", "#8b949e", "#58a6ff", "#3fb950"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
LEVELS = ["#161b22", "#123524", "#1a5636", "#2f8f4e", "#3fb950"]

CELL = re.compile(
    r'<td[^>]*data-date="([^"]+)"[^>]*'
    r'id="contribution-day-component-(\d+)-(\d+)"[^>]*data-level="(\d)"[^>]*>'
)


def fetch() -> str:
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", "replace")


def build(html: str) -> str:
    cells = CELL.findall(html)
    if not cells:
        raise RuntimeError("No contribution cells found - GitHub markup may have changed")

    total_match = re.search(r"([\d,]+)\s*contributions", html)
    total = total_match.group(1) if total_match else "—"

    weeks: dict[int, list[tuple[int, int]]] = {}
    for _, weekday, week, level in cells:
        weeks.setdefault(int(week), []).append((int(weekday), int(level)))

    x0, y0, size, gap = 28, 48, 10, 4
    pitch = size + gap
    cols = []
    for i in sorted(weeks):
        delay = min(i * 0.035, 1.6)
        blocks = []
        for weekday, level in weeks[i]:
            x = x0 + i * pitch
            y = y0 + weekday * pitch
            blocks.append(
                f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="2.5" '
                f'fill="{LEVELS[min(level, 4)]}"/>'
            )
        cols.append(
            f'<g class="col" style="animation-delay:{delay:.2f}s">' + "".join(blocks) + "</g>"
        )

    grid_width = len(weeks) * pitch - gap
    css = f"""
  @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important }} }}
  .col {{ animation: rise .5s ease-out both }}
  @keyframes rise {{ from {{ opacity:0; transform:translateY(8px) }} to {{ opacity:1; transform:none }} }}
  .sweep {{ animation: sweep 9s linear infinite }}
  @keyframes sweep {{ 0% {{ transform:translateX(-40px); opacity:0 }} 20% {{ opacity:.7 }} 80% {{ opacity:.7 }} 100% {{ transform:translateX({grid_width + 60}px); opacity:0 }} }}
  .led {{ animation: pulse 2.4s ease-in-out infinite }}
  @keyframes pulse {{ 50% {{ opacity:.25 }} }}
"""
    body = f'''
<rect x="0" y="0" width="880" height="172" rx="14" fill="{PANEL}" stroke="{BORDER}" stroke-width="1"/>
<text x="28" y="29" fill="{BLUE}" font-size="12" font-family="{MONO}" letter-spacing="2">ACTIVITY</text>
<circle cx="110" cy="25" r="4" fill="{GREEN}" class="led"/>
<text x="852" y="29" fill="{MUTED}" font-size="12" font-family="{MONO}" text-anchor="end">{total} contributions in the last year</text>
<g>{''.join(cols)}</g>
<rect x="28" y="47" width="3" height="82" rx="1.5" fill="{BLUE}" opacity=".7" class="sweep"/>
<line x1="28" y1="150" x2="852" y2="150" stroke="{BORDER}" stroke-width="1"/>
<text x="28" y="165" fill="{MUTED}" font-size="11" font-family="{MONO}">Less</text>
{''.join(f'<rect x="{72 + i * 18}" y="156" width="10" height="10" rx="2.5" fill="{c}"/>' for i, c in enumerate(LEVELS))}
<text x="176" y="165" fill="{MUTED}" font-size="11" font-family="{MONO}">More</text>
<text x="852" y="165" fill="{GREEN}" font-size="11" font-family="{MONO}" text-anchor="end">updated daily · github.com/{USER}</text>
'''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 172" width="880" height="172" role="img">
<defs><style><![CDATA[{css}]]></style></defs>
{body}
</svg>
'''


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    svg = build(fetch())
    OUT.write_text(svg)
    print(f"Wrote {OUT} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
