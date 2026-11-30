#!/usr/bin/env python3
"""Render assets/now-building.svg from the most recently pushed public repos.

Uses the public REST API. An optional GITHUB_TOKEN raises the rate limit.
Designed to run daily from a GitHub Action.
"""
import html
import json
import os
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

USER = "Geronfir"
URL = f"https://api.github.com/users/{USER}/repos?sort=pushed&per_page=12&type=owner"
OUT = Path(__file__).resolve().parent.parent / "assets" / "now-building.svg"

BG, PANEL, BORDER = "#0d1117", "#161b22", "#30363d"
FG, MUTED, BLUE, GREEN, PURPLE = "#e6edf3", "#8b949e", "#58a6ff", "#3fb950", "#d2a8ff"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
ACCENTS = [BLUE, GREEN, PURPLE]


def fetch() -> list:
    headers = {"User-Agent": "Geronfir-profile-bot", "Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(URL, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def age(pushed: str) -> str:
    delta = datetime.now(timezone.utc) - datetime.fromisoformat(pushed.replace("Z", "+00:00"))
    days = delta.days
    if days <= 0:
        return "today"
    if days == 1:
        return "yesterday"
    if days < 7:
        return f"{days}d ago"
    if days < 30:
        return f"{days // 7}w ago"
    return f"{days // 30}mo ago"


def clip(s: str, n: int) -> str:
    s = " ".join(s.split()) if s else ""
    return s if len(s) <= n else s[: n - 1] + "…"


def text(x, y, s, fill, size=14, extra=""):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-family="{MONO}" {extra}>{s}</text>'


def rect(x, y, w, h, fill, rx=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {extra}/>'


def build(repos: list) -> str:
    picked = [r for r in repos if not r.get("fork") and not r.get("archived")][:3]
    if not picked:
        raise RuntimeError("No public repositories returned")

    css = f"""
  @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important }} }}
  .pulse {{ animation: pulse 2.2s ease-in-out infinite }}
  @keyframes pulse {{ 50% {{ opacity:.25 }} }}
  .eq rect {{ transform-box: fill-box; transform-origin: center; animation: eq 1.2s ease-in-out infinite alternate }}
  .eq rect:nth-child(2) {{ animation-delay:.2s }} .eq rect:nth-child(3) {{ animation-delay:.4s }}
  @keyframes eq {{ from {{ transform: scaleY(.25) }} to {{ transform: scaleY(1) }} }}
"""
    rows = []
    for i, repo in enumerate(picked):
        y = 62 + i * 38
        accent = ACCENTS[i % len(ACCENTS)]
        name = html.escape(clip(repo["name"], 22))
        desc = html.escape(clip(repo.get("description") or "No description", 34))
        when = html.escape(age(repo["pushed_at"]))
        rows.append(f'''
<circle cx="20" cy="{y - 5}" r="4" fill="{accent}" class="pulse"/>
{text(34, y, name, FG, 13, 'font-weight="700"')}
{text(34, y + 15, desc, MUTED, 10)}
{text(408, y, when, accent, 10, 'text-anchor="end"')}
<line x1="20" y1="{y + 22}" x2="410" y2="{y + 22}" stroke="{BORDER}" stroke-width="1"/>
''')
    body = f'''
<rect x="1" y="1" width="428" height="178" rx="14" fill="{PANEL}" stroke="{BORDER}" stroke-width="2"/>
{text(20, 30, "NOW BUILDING", BLUE, 12, 'letter-spacing="2"')}
<circle cx="134" cy="26" r="4" fill="{GREEN}" class="pulse"/>
<g class="eq">
{rect(374, 15, 5, 18, BLUE, 2)}{rect(383, 10, 5, 23, GREEN, 2)}{rect(392, 18, 5, 15, PURPLE, 2)}
</g>
{''.join(rows)}
'''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 430 180" width="430" height="180" role="img">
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
