#!/usr/bin/env python3
"""The X header image, 1500x500 (18 Dec 2026, owner).

Built from the site itself so it cannot go stale: the count and the row of mascots both come
from MW_ORDER in assets/games.js, so when a game joins or leaves the daily run, this is one
command away from being right again.

Writes assets/social/x-header.png. Needs rsvg-convert, and the Lora and Poppins fonts.

  python3 _scripts/x_header.py
"""
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "social", "x-header.png")

W, H = 1500, 500
BG1, BG2 = "#4A2F7A", "#39215E"
CREAM = "#FFFFFF"
GOLD = "#F5C451"
SOFT = "#CBBBEA"


def run_order():
    js = open(os.path.join(ROOT, "assets", "games.js"), encoding="utf-8").read()
    m = re.search(r"MW_ORDER\s*=\s*\[\s*\"", js)
    if not m:
        raise SystemExit("could not find MW_ORDER in assets/games.js")
    chunk = js[m.start():js.index("]", m.start())]
    return re.findall(r'"([a-z0-9-]+)"', chunk)


def mascot(gid):
    """That game's mascot, as an inner SVG fragment plus the viewBox it was drawn in."""
    p = os.path.join(ROOT, "assets", "mascots", gid + ".svg")
    s = open(p, encoding="utf-8").read()
    vb = re.search(r'viewBox="([^"]+)"', s)
    inner = s.split(">", 1)[1].rsplit("</svg>", 1)[0]
    return inner, (vb.group(1) if vb else "0 0 120 120")


def build(games):
    n = len(games)
    # X lays the profile photo over the bottom left of the header and crops the top and bottom
    # on narrow screens, so everything stays inside the middle band.
    size = 58
    gap = 9
    row_w = n * size + (n - 1) * gap
    x0 = (W - row_w) / 2.0
    y0 = 300

    row = []
    for i, g in enumerate(games):
        inner, vb = mascot(g)
        x = x0 + i * (size + gap)
        row.append(f'<svg x="{x:.1f}" y="{y0}" width="{size}" height="{size}" viewBox="{vb}">{inner}</svg>')

    dots = ('<pattern id="d" width="26" height="26" patternUnits="userSpaceOnUse">'
            f'<circle cx="2" cy="2" r="1.6" fill="{SOFT}" opacity=".16"/></pattern>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{BG1}"/><stop offset="1" stop-color="{BG2}"/>
  </linearGradient>
  {dots}
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<rect width="{W}" height="{H}" fill="url(#d)"/>
<text x="{W/2}" y="92" text-anchor="middle" font-family="Poppins" font-weight="700"
      font-size="26" letter-spacing="5.5" fill="{GOLD}">{n} FREE DAILY MEDICAL PUZZLES</text>
<text x="{W/2}" y="178" text-anchor="middle" font-family="Lora" font-weight="600"
      font-size="76" fill="{CREAM}">Curiosity is <tspan font-style="italic" fill="{SOFT}">contagious.</tspan></text>
<text x="{W/2}" y="236" text-anchor="middle" font-family="Poppins" font-weight="400"
      font-size="27" fill="{SOFT}">New every midnight &#183; No ads, no sign-up &#183; maladywise.com</text>
{"".join(row)}
</svg>'''


def main():
    games = run_order()
    svg = build(games)
    tmp = OUT + ".svg"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(svg)
    try:
        subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), tmp, "-o", OUT], check=True)
    except FileNotFoundError:
        raise SystemExit("rsvg-convert is not installed")
    finally:
        os.remove(tmp)
    print(f"x_header: wrote {os.path.relpath(OUT, ROOT)} with {len(games)} mascots")


if __name__ == "__main__":
    main()
