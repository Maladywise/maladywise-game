#!/usr/bin/env python3
"""Build /labs/ : the games that aren't part of the daily run.

  python3 _scripts/labs_page.py

Two kinds of game end up here. Experiments that were built and shelved before
they had a chance to find anyone (6 Dec 2026, owner), and games that work but
don't suit a daily slot. None of them need new content: each either loops its
own bank, randomises, or is generated, so Labs costs nothing to keep running.

Checked 6 Dec 2026: all five load with no console errors and no failed requests.
Adds /labs/ to sitemap.xml. Idempotent.
"""
import os, re, html, datetime, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://maladywise.com"
TODAY = datetime.date.today()
UPDATED = "%d %s %d" % (TODAY.day, TODAY.strftime("%B"), TODAY.year)


def esc(s):
    return html.escape(str(s), quote=True)


def versions():
    t = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    v = {}
    for f in ("shell.css", "shell.js", "games.js", "site.js"):
        m = re.search(re.escape(f) + r"\?v=(\d+)", t)
        v[f] = m.group(1) if m else "1"
    return v


# slug, name, what it is, why it never runs out, accent
GAMES = [
    ("nomulous", "Nomulous", "Eponyms. Whose sign, whose syndrome, whose law.",
     "Cycles through its own bank, so it never runs dry.", "#2F5DA8"),
    ("triagic", "Triagic", "Sort the emergency waiting room, Cat 1 to Cat 5, before the chaos hits 100%.",
     "Draws cases at random each time you play.", "#C2553A"),
    ("fridaemia", "Fridaemia", "The inbox you inherit at 4:55pm. ED now, call today, or Monday?",
     "Opens on Fridays.", "#B07A0C"),
    ("lab/bunkemia", "Bunkemia", "Myth or medicine. Tell the real thing from the nonsense.",
     "Works through its own bank of claims.", "#2E7D6B"),
    ("sensitosis", "Sensitosis", "How good is that test really? Guess the sensitivity and specificity.",
     "Replays its own bank of daily rounds.", "#2B7A9E"),
    ("suturix", "Suturix", "Medical word search. Trace the hidden words, find the theme.",
     "Replays its own bank of themed grids.", "#3C7D4F"),
    ("sudokrine", "Sudokrine", "Sudoku with a medical twist.",
     "Replays its own bank of puzzles.", "#6A4FB0"),
    ("cryptoplexy", "Cryptoplexy", "A cryptic crossword where every answer is medical. New one every Saturday.",
     "Replays its own bank of cryptics.", "#8A3B5C"),
    ("dxtective-gauntlet", "Dx Gauntlet", "Ten past Dxtective cases in a row. One wrong answer ends the run.",
     "Built from past Dxtective cases, so it never runs dry.", "#C46A1E"),
    ("dactylosis", "Dactylosis", "A medical word, fingerspelled. Read the hands, guess the word.",
     "Replays its own bank of words.", "#B4452F"),
    ("lab/gaslitis-r8q", "Gaslitis", "Role reversal. The consultation from the other chair.",
     "Plays from its own set of scenarios.", "#B23A6F"),
]

STYLE = """<style>
.lb-grid{list-style:none;padding:0;margin:18px 0 0;display:grid;gap:12px}
@media (min-width:700px){.lb-grid{grid-template-columns:1fr 1fr}}
.lb-card{display:block;text-decoration:none;color:inherit;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 16px}
.lb-card:hover,.lb-card:focus-visible{border-color:var(--brand)}
.lb-card b{display:block;font-size:17px;margin-bottom:3px}
.lb-card b::before{content:"";display:inline-block;width:10px;height:10px;border-radius:3px;background:var(--a);margin-right:8px;vertical-align:middle}
.lb-card p{margin:0;font-size:14.5px;line-height:1.45}
.lb-card small{display:block;margin-top:6px;color:var(--muted);font-size:12.5px}
</style>
"""

HEAD = """<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<link rel="canonical" href="%(canon)s">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png"><link rel="icon" type="image/png" sizes="48x48" href="/assets/favicon-48.png"><link rel="icon" type="image/png" sizes="96x96" href="/assets/favicon-96.png"><link rel="icon" type="image/png" sizes="192x192" href="/assets/favicon-192.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta name="theme-color" content="#4A3480">
<link rel="manifest" href="/manifest.webmanifest">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Malady Wise">
<meta property="og:type" content="website">
<meta property="og:url" content="%(canon)s">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:image" content="https://maladywise.com/assets/share.png?v=4">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/assets/fonts/poppins-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/shell.css?v=%(css)s">
<script defer src="/assets/games.js?v=%(games)s"></script>
<script defer src="/assets/site.js?v=%(site)s"></script>
<script defer src="/assets/shell.js?v=%(shell)s"></script>
%(style)s</head>
<body>
<main class="doc wrap">
<p class="meta"><a href="/">Malady Wise</a> &rsaquo; Labs</p>
"""

FOOT = """<div id="nl-slot"></div>
<footer class="site"><p class="ft-base"><span class="ft-note">General education, not personal medical advice.</span> <span class="ft-links"><a href="/about/">About</a> <a href="/disclaimer/">Disclaimer</a> <a href="/privacy/">Privacy</a> <a href="/contact/">Contact</a> <a href="/puzzle-friends/">Puzzle friends</a></span></p></footer>
</main>
<script defer src="/assets/boot.js?v=1" data-mw="page"></script>
</body>
</html>
"""


def build():
    v = versions()
    desc = ("Labs: %d Malady Wise games that sit outside the daily run. Eponyms, triage, a full-moon "
            "game, a Friday inbox and a block stacker. All free, all playable now." % len(GAMES))
    cards = []
    for slug, name, what, never, accent in GAMES:
        cards.append('<li><a class="lb-card" href="/%s/" style="--a:%s"><b>%s</b>'
                     '<p>%s</p><small>%s</small></a></li>'
                     % (slug, accent, esc(name), esc(what), esc(never)))
    body = (HEAD % {"canon": SITE + "/labs/",
                    "title": "Labs: Malady Wise Games Outside the Daily Run",
                    "desc": desc, "css": v["shell.css"], "games": v["games.js"],
                    "site": v["site.js"], "shell": v["shell.js"], "style": STYLE}
            + "<h1>Labs</h1>\n"
            + '<p class="lede">Games that sit outside the daily run. Some were built and shelved before '
              'anyone had a chance to find them; some just don’t suit a daily slot. They all work, '
              'they’re all free, and none of them need a new puzzle written each morning — so '
              'they can stay open for as long as people play them.</p>\n'
            + '<ul class="lb-grid">' + "".join(cards) + "</ul>\n"
            + '<p class="note">Nothing here counts towards your daily streak. That’s rather the point.</p>\n'
            + '<p><a class="rn-btn" href="/">Today’s puzzles</a></p>\n'
            + '<p class="meta"><em>Updated %s.</em></p>\n' % UPDATED
            + FOOT)
    d = os.path.join(ROOT, "labs")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(body)

    # sitemap
    sm_path = os.path.join(ROOT, "sitemap.xml")
    sm = open(sm_path, encoding="utf-8").read()
    added = 0
    if SITE + "/labs/" not in sm:
        sm = sm.replace("</urlset>", '<url><loc>%s/labs/</loc><lastmod>%s</lastmod></url>\n</urlset>'
                        % (SITE, TODAY.isoformat()))
        open(sm_path, "w", encoding="utf-8").write(sm)
        added = 1
    print("wrote /labs/ with %d games; %d new sitemap entries" % (len(GAMES), added))


if __name__ == "__main__":
    build()
