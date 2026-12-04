#!/usr/bin/env python3
"""Game pages (5 Dec 2026): the h1 is drawn by shell.js, so crawlers that read the raw HTML see none
(316 'H1 tag missing' notices in Bing's site scan). Put the game's name in the splash section as static
HTML. The shell replaces the splash on load, so nothing changes on screen. Idempotent."""
import glob, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
n = 0
for f in sorted(glob.glob(os.path.join(ROOT, "*", "index.html"))):
    s = open(f, encoding="utf-8").read()
    if 'data-mw="game"' not in s or "<h1" in s:
        continue
    m = re.search(r"<h2[^>]*>About ([^<]+)</h2>", s) or re.search(r"<title>([^<|]+)", s)
    if not m:
        print("no name for", f); continue
    name = m.group(1).strip()
    s2 = re.sub(r'(<section class="splash" id="splash">)(\s*</section>)',
                r'\1<h1>' + name + r'</h1>\2', s, count=1)
    if s2 == s:
        print("no empty splash in", f); continue
    open(f, "w", encoding="utf-8").write(s2); n += 1
print("game pages given a static h1:", n)
