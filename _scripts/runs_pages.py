#!/usr/bin/env python3
"""ARCHIVED 6 Dec 2026 (owner): puzzle runs are no longer part of the site build.
The pages under /runs/ stay and still play, but nothing new is generated and the home
page no longer shows the specialty row. Kept so the existing pages can be rebuilt if needed.

Build the specialty puzzle-run pages from data/runs.json.

  python3 _scripts/runs_tag.py && python3 _scripts/runs_pages.py

Writes /runs/ (the hub, one icon tile per specialty) and /runs/<slug>/ (the run
itself: eight past puzzles from different games, in order, with the player's
progress kept in their own browser). Adds both to sitemap.xml. Idempotent.
"""
import json, os, re, html, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://maladywise.com"
DATA = os.path.join(ROOT, "data", "runs.json")
SECTION = "Puzzle runs"          # the player-facing section name
TODAY = datetime.date.today()
UPDATED = "%d %s %d" % (TODAY.day, TODAY.strftime("%B"), TODAY.year)


def esc(s):
    return html.escape(str(s), quote=True)


def versions():
    """Read the current ?v= numbers off the home page so runs pages match."""
    t = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    v = {}
    for f in ("shell.css", "shell.js", "games.js", "site.js"):
        m = re.search(re.escape(f) + r"\?v=(\d+)", t)
        v[f] = m.group(1) if m else "1"
    return v


# ---------------------------------------------------------------- icons
# Same drawing style as the game icons in games.js: 48x48, white stroke on a
# coloured tile, no fill. Original drawings, kept simple so they read at 44px.
ICONS = {
    "heart": '<path d="M24 41S8 30 8 19.5A8.5 8.5 0 0 1 24 15a8.5 8.5 0 0 1 16 4.5C40 30 24 41 24 41Z"/><path d="M14 24h6l3-5 4 9 3-4h4"/>',
    "brain": '<path d="M20 9a6 6 0 0 0-6 6 5 5 0 0 0-3 8 5 5 0 0 0 3 8 6 6 0 0 0 6 6h4V9Z"/><path d="M28 9a6 6 0 0 1 6 6 5 5 0 0 1 3 8 5 5 0 0 1-3 8 6 6 0 0 1-6 6h-4V9Z"/><path d="M24 9v30"/>',
    "skin": '<path d="M10 14c6-4 22-4 28 0v20c-6 4-22 4-28 0Z"/><path d="M17 22h.01M26 20h.01M31 27h.01M20 30h.01"/><circle cx="17" cy="22" r="2.5"/><circle cx="29" cy="28" r="3.5"/>',
    "lungs": '<path d="M24 8v16"/><path d="M24 20c-3-6-7-7-9-4-2 4-4 11-3 17 .4 2.6 3 3.6 5 2l7-5Z"/><path d="M24 20c3-6 7-7 9-4 2 4 4 11 3 17-.4 2.6-3 3.6-5 2l-7-5Z"/>',
    "gut": '<path d="M15 8v8a5 5 0 0 0 10 0 4.5 4.5 0 0 1 9 0v7a6 6 0 0 1-12 0 4 4 0 0 0-8 0v6a6 6 0 0 0 12 0"/><path d="M11 40h26"/>',
    "thyroid": '<path d="M16 12v9a8 8 0 0 0 16 0v-9"/><path d="M16 21c-4 1-6 5-5 9 1 4 5 6 8 4 2-1 3-4 3-7"/><path d="M32 21c4 1 6 5 5 9-1 4-5 6-8 4-2-1-3-4-3-7"/><path d="M22 20h4"/>',
    "microbe": '<circle cx="24" cy="24" r="10"/><path d="M24 14V8M24 40v-6M14 24H8M40 24h-6M17 17l-4-4M35 35l-4-4M31 17l4-4M13 35l4-4"/><path d="M21 22h.01M27 26h.01"/>',
    "joint": '<path d="M18 7c-3 0-4 2-4 4s1 3 1 5v4h8v-4c0-2 1-3 1-5s-1-4-4-4Z"/><path d="M30 41c3 0 4-2 4-4s-1-3-1-5v-4h-8v4c0 2-1 3-1 5s1 4 4 4Z"/><path d="M15 20h8M25 28h8"/><path d="M10 24h28"/>',
    "blood": '<path d="M24 7s11 13 11 20a11 11 0 0 1-22 0C13 20 24 7 24 7Z"/><path d="M19 28a5 5 0 0 0 10 0"/>',
    "cell": '<circle cx="24" cy="24" r="15"/><circle cx="21" cy="22" r="5"/><path d="M31 29h.01M30 18h.01M18 33h.01"/>',
    "kidney": '<path d="M27 8c-8 0-14 7-14 16s6 16 14 16c5 0 8-4 8-8 0-5-6-5-6-8s6-3 6-8c0-4-3-8-8-8Z"/><path d="M29 24h6M35 24l4-4M35 24l4 4"/>',
    "eye": '<path d="M5 24s7-11 19-11 19 11 19 11-7 11-19 11S5 24 5 24Z"/><circle cx="24" cy="24" r="6"/>',
    "child": '<circle cx="24" cy="14" r="6"/><path d="M14 41v-7a10 10 0 0 1 20 0v7"/><path d="M19 41v-7M29 41v-7"/>',
    "mind": '<path d="M34 38v-5a12 12 0 1 0-20-9v4l-3 4 3 1v5a3 3 0 0 0 3 3h5"/><path d="M19 22a3 3 0 0 1 6 0c0 2-3 2-3 5"/><path d="M22 32h.01"/>',
    "venus": '<circle cx="24" cy="18" r="10"/><path d="M24 28v13M18 36h12"/>',
    "flask": '<path d="M19 7v12L10 36a4 4 0 0 0 3.6 5.8h20.8A4 4 0 0 0 38 36l-9-17V7"/><path d="M16 7h16M14 28h20"/>',
}

# tile colours, reusing the site palette so runs look like part of the family
COLOURS = {
    "cardiology": ("#A13A4A", "#D4707F"), "neurology": ("#4A3480", "#8E74D6"),
    "dermatology": ("#B06A33", "#E0A068"), "respiratory": ("#2F7D86", "#63BBC4"),
    "gastroenterology": ("#7A5B2E", "#C4A164"), "endocrinology": ("#1F6B52", "#5FB294"),
    "infectious-disease": ("#2E6B33", "#6FB375"), "rheumatology": ("#5C4B8A", "#9A88C8"),
    "haematology": ("#8E2F3C", "#CE6B77"), "oncology": ("#6B3B6E", "#AE7CB1"),
    "renal-urology": ("#2C5C8A", "#6FA3CE"), "ophthalmology": ("#2B6E75", "#63AEB5"),
    "paediatrics": ("#9A5C1E", "#DB9A58"), "mental-health": ("#3E5D8A", "#7D9ACB"),
    "womens-health": ("#8A3A6B", "#C97FAB"), "toxicology": ("#3F6B2E", "#7CAE68"),
}

BLURB = {
    "cardiology": "Hearts, rhythms, murmurs and the numbers that matter.",
    "neurology": "Brain, cord and nerve, from the bedside to the scan.",
    "dermatology": "Rashes, lumps, nails and the signs you spot from the door.",
    "respiratory": "Airways, lungs and the chest film.",
    "gastroenterology": "Gut, liver and everything that goes through them.",
    "endocrinology": "Hormones, glucose, thyroid and bone.",
    "infectious-disease": "Bugs, outbreaks, vaccines and resistance.",
    "rheumatology": "Joints, autoimmunity and the long game.",
    "haematology": "Blood counts, clotting and the marrow.",
    "oncology": "Tumours, screening, staging and survivorship.",
    "renal-urology": "Kidneys, electrolytes, bladder and prostate.",
    "ophthalmology": "The external eye and what it gives away.",
    "paediatrics": "Children are not small adults.",
    "mental-health": "Mood, psychosis, neurodivergence and the medicines.",
    "womens-health": "Pregnancy, periods, menopause and the gaps in the evidence.",
    "toxicology": "Poisons, overdoses, bites and antidotes.",
}

STYLE = """<style>
.rn-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px;margin:18px 0 26px;padding:0;list-style:none}
.rn-grid li{margin:0}
.rn-card{display:flex;gap:11px;align-items:flex-start;background:var(--card,#fff);border:1px solid var(--line);border-radius:14px;padding:12px;text-decoration:none;color:inherit;min-height:44px}
.rn-card:hover,.rn-card:focus-visible{border-color:var(--brand)}
.rn-ic{flex:none;width:40px;height:40px;border-radius:11px;display:grid;place-items:center}
.rn-ic svg{width:26px;height:26px}
.rn-card b{display:block;font-size:15px;line-height:1.25}
.rn-card small{display:block;color:var(--muted);font-size:12.5px;line-height:1.35;margin-top:3px}
.rn-head{display:flex;gap:14px;align-items:center;margin:0 0 6px}
.rn-head .rn-ic{width:54px;height:54px;border-radius:15px}
.rn-head .rn-ic svg{width:34px;height:34px}
.rn-steps{list-style:none;padding:0;margin:18px 0;counter-reset:rn}
.rn-steps li{counter-increment:rn;display:flex;gap:12px;align-items:flex-start;padding:12px 0;border-top:1px solid var(--line)}
.rn-steps li:last-child{border-bottom:1px solid var(--line)}
.rn-n{flex:none;width:30px;height:30px;border-radius:50%;background:var(--brand);color:#fff;display:grid;place-items:center;font-weight:700;font-size:14px}
.rn-steps li.done .rn-n{background:#2E7D4F}
.rn-steps li.done .rn-n::after{content:"\\2713"}
.rn-steps li.done .rn-n span{display:none}
.rn-b{flex:1;min-width:0}
.rn-b b{display:block;font-size:15px}
.rn-b small{display:block;color:var(--muted);font-size:12.5px;margin-top:2px}
.rn-go{flex:none;align-self:center;font-weight:600;color:var(--brand);text-decoration:none;padding:12px 0;margin:-12px 0}
.rn-prog{font-size:13px;color:var(--muted);margin:10px 0 0}
.rn-other{font-size:14px}
.rn-start-l{font-size:14.5px;color:var(--muted);margin:2px 0 0}
.doc a.rn-start{font-size:16px;padding:14px 26px}
.rn-all{margin:18px 0;border-top:1px solid var(--line);padding-top:12px}
.rn-all summary{cursor:pointer;font-weight:600;font-size:14.5px;color:var(--brand);padding:8px 0}
.rn-list{margin:8px 0 0;padding-left:22px;display:grid;gap:7px}
.rn-list li{font-size:14px}
.rn-list li.done{color:var(--muted)}
.rn-list li.done::marker{content:"\\2713 "}
.rn-ctl{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:16px 0}
.doc .rn-ctl button.rn-btn{border:0;cursor:pointer;font:600 14px var(--body)}
.doc .rn-ctl a.rn-ghost{background:transparent;color:var(--brand);border:1.5px solid var(--brand);padding:8.5px 16.5px}
.rn-reset{background:none;border:0;color:var(--muted);font:inherit;font-size:13.5px;text-decoration:underline;cursor:pointer;padding:12px 0}
.rn-steps li[hidden]{display:none}
.doc a.rn-btn,.doc .rn-ctl button.rn-btn{text-decoration:none;display:inline-block;background:var(--brand);color:#fff;padding:10px 18px;border-radius:999px;font-weight:600;font-size:14px}
:root[data-theme="dark"] .doc a.rn-btn,:root[data-theme="dark"] .doc .rn-ctl button.rn-btn{color:#16121F}
@media (max-width:420px){.rn-grid{grid-template-columns:1fr 1fr;gap:9px}.rn-card{flex-direction:column;gap:7px;padding:10px}}
</style>"""


def tile(slug, r, big=False):
    dark, light = COLOURS.get(slug, ("#4A3480", "#8E74D6"))
    return ('<span class="rn-ic" style="background:%s"><svg viewBox="0 0 48 48" fill="none" stroke="#fff" '
            'stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg></span>'
            % (dark, ICONS.get(r["icon"], ICONS["cell"])))


def head(canon, title, desc, v, extra=""):
    return """<!doctype html>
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
%(style)s%(extra)s
</head>
<body>
<main class="wrap doc">
""" % {"canon": esc(canon), "title": esc(title), "desc": esc(desc), "css": v["shell.css"],
       "games": v["games.js"], "site": v["site.js"], "shell": v["shell.js"],
       "style": STYLE, "extra": extra}


FOOT = """<div id="nl-slot"></div>
<footer class="site"><p class="ft-base"><span class="ft-note">General education, not personal medical advice.</span> <span class="ft-links"><a href="/about/">About</a> <a href="/disclaimer/">Disclaimer</a> <a href="/privacy/">Privacy</a> <a href="/contact/">Contact</a> <a href="/puzzle-friends/">Puzzle friends</a></span></p></footer>
</main>
<script defer src="/assets/boot.js?v=1" data-mw="page"></script>
</body>
</html>
"""


def write(url, s):
    d = os.path.join(ROOT, url.strip("/"))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(s)


PROGRESS_JS = """<script>
(function(){
  // The landing page just reports where the player is up to; the run itself is played on the
  // game pages, chained by ?run=. Progress lives in this browser only.
  var slug = document.body.getAttribute("data-run"); if (!slug) return;
  var start = document.querySelector(".rn-start"), prog = document.querySelector(".rn-prog");
  var reset = document.querySelector(".rn-reset"), all = document.querySelectorAll(".rn-list li");
  var key = "mw-run-" + slug, done = {};
  try { done = JSON.parse(localStorage.getItem(key) || "{}") || {}; } catch (e) {}
  var q = [];
  Array.prototype.forEach.call(all, function (li) {
    var a = li.querySelector("a"); if (!a) return;
    var u = a.getAttribute("href"), m = /^([^?]+)\\?date=([0-9-]+)/.exec(u);
    if (m) q.push({ path: m[1], date: m[2], href: u, li: li });
  });
  function show() {
    var left = q.filter(function (x) { return !done[x.date + x.path]; });
    var played = q.length - left.length;
    q.forEach(function (x) { x.li.classList.toggle("done", !!done[x.date + x.path]); });
    if (start) {
      var n = left[0] || q[0];
      if (n) start.setAttribute("href", n.href);
      start.textContent = played ? "Keep going \\u203a" : "Start the run \\u203a";
    }
    if (prog) prog.textContent = played
      ? played + " of " + q.length + " played. Your progress stays on this device."
      : q.length + " puzzles in this run.";
    if (reset) reset.hidden = !played;
  }
  if (reset) reset.addEventListener("click", function () { done = {}; try { localStorage.setItem(key, "{}"); } catch (e) {} show(); });
  show();
})();
</script>"""


def build():
    v = versions()
    d = json.load(open(DATA, encoding="utf-8"))
    runs = d["runs"]
    order = [s for s in COLOURS if s in runs]
    urls = ["/runs/"]

    # ---- hub
    cards = []
    for slug in order:
        r = runs[slug]
        cards.append('<li><a class="rn-card" href="/runs/%s/">%s<span><b>%s</b>'
                     '<small>%d puzzles</small></span></a></li>'
                     % (slug, tile(slug, r), esc(r["name"]), len(r["items"])))
    total = sum(len(r["items"]) for r in runs.values())
    body = (head(SITE + "/runs/", "Puzzle Runs: Medical Puzzles by Specialty | Malady Wise",
                 "Play a run of past Malady Wise puzzles on one specialty, eight at a time: cardiology, "
                 "neurology, dermatology, paediatrics and more. %d puzzles across %d runs. Free."
                 % (total, len(order)), v)
            + '<h1>Puzzle runs</h1>\n'
            + '<p class="mw-archived">\U0001f4e6 <b>Archived.</b> Puzzle runs are no longer updated or linked from the home page, but every run below still plays. <a href="/">Today\u2019s games \u203a</a></p>\n'
            + ('<p class="lede">Pick a specialty and play straight through it: %d past puzzles '
               'across the %d runs, eight at a time, each set drawn from different games. '
               'Good for revision, good for a long wait.</p>\n' % (total, len(order)))
            + '<ul class="rn-grid">' + "".join(cards) + "</ul>\n"
            + '<p class="note">Every run is built from puzzles already published, so nothing here spoils '
              'today’s. New puzzles join the runs as they age out.</p>\n'
            + '<p><a class="rn-btn" href="/">Today’s puzzles</a></p>\n'
            + '<p class="meta"><em>Updated %s.</em></p>\n' % UPDATED
            + FOOT)
    write("/runs/", body)

    # ---- one page per specialty
    for slug in order:
        r = runs[slug]
        urls.append("/runs/%s/" % slug)
        steps = []
        for i, it in enumerate(r["items"], 1):
            steps.append('<li><a href="%s?date=%s&amp;run=%s">%s, %s</a> <small>%s</small></li>'
                         % (esc(it["path"]), esc(it["date"]), esc(slug), esc(it["gameName"]),
                            esc(nice(it["date"])), esc(it["difficulty"])))
        first = r["items"][0]
        start = "%s?date=%s&amp;run=%s" % (esc(first["path"]), esc(first["date"]), esc(slug))
        others = " ".join('<a href="/runs/%s/">%s</a>' % (s2, esc(runs[s2]["name"]))
                          for s2 in order if s2 != slug)
        title = "%s Puzzle Run: %d Free Medical Puzzles | Malady Wise" % (r["name"], len(r["items"]))
        desc = ("Endless %s puzzles: %d free medical puzzles on %s, one after another. Finish one and the "
                "next arrives. %s" % (r["name"].lower(), len(r["items"]), r["name"].lower(), BLURB.get(slug, "")))
        ld = {"@context": "https://schema.org", "@type": "CollectionPage",
              "name": "%s puzzle run" % r["name"], "url": "%s/runs/%s/" % (SITE, slug),
              "description": desc,
              "hasPart": [{"@type": "Game", "name": "%s, %s" % (i["gameName"], nice(i["date"])),
                           "url": "%s%s?date=%s" % (SITE, i["path"], i["date"])} for i in r["items"]]}
        body = (head("%s/runs/%s/" % (SITE, slug), title, desc, v,
                     '\n<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False))
                .replace("<body>", '<body data-run="%s">' % esc(slug))
                + '<p class="meta"><a href="/runs/">Puzzle runs</a> \u203a %s</p>\n' % esc(r["name"])
                + '<p class="mw-archived">\U0001f4e6 <b>Archived.</b> Puzzle runs are no longer updated or linked from the home page, but every run below still plays. <a href="/">Today\u2019s games \u203a</a></p>\n'
                + '<div class="rn-head">%s<h1>%s puzzle run</h1></div>\n' % (tile(slug, r), esc(r["name"]))
                + '<p class="lede">%s</p>\n' % esc(BLURB.get(slug, ""))
                + '<p class="rn-start-l">Keep going for as long as you like. Finish a puzzle and the next '
                  '%s one arrives, whichever game it comes from.</p>\n' % esc(r["name"].lower())
                + '<p class="rn-ctl"><a class="rn-btn rn-start" href="%s">Start the run \u203a</a>'
                  '<button type="button" class="rn-reset" hidden>Start again</button></p>\n' % start
                + '<p class="rn-prog"></p>\n'
                + '<details class="rn-all"><summary>Every puzzle in this run (%d)</summary>'
                  '<ol class="rn-list">%s</ol></details>\n' % (len(r["items"]), "".join(steps))
                + '<h2>Other runs</h2>\n<p class="rn-other">%s</p>\n' % others
                + '<p class="meta"><em>Updated %s. Built from puzzles already published, so nothing here '
                  'spoils today\u2019s.</em></p>\n' % UPDATED
                + PROGRESS_JS + FOOT)
        write("/runs/%s/" % slug, body)
    return urls


def nice(iso):
    y, m, d = (int(x) for x in iso.split("-"))
    return "%d %s %d" % (d, datetime.date(y, m, d).strftime("%b"), y)


def sitemap(urls):
    p = os.path.join(ROOT, "sitemap.xml")
    s = open(p, encoding="utf-8").read()
    added = 0
    for u in urls:
        full = SITE + u
        if "<loc>%s</loc>" % full not in s:
            s = s.replace("</urlset>", "  <url><loc>%s</loc><lastmod>%s</lastmod>"
                          "<changefreq>monthly</changefreq></url>\n</urlset>" % (full, TODAY.isoformat()))
            added += 1
    open(p, "w", encoding="utf-8").write(s)
    return added


def lite(order, runs):
    """A small file the home page fetches to draw the specialty row."""
    out = [{"slug": s, "name": runs[s]["name"], "icon": ICONS.get(runs[s]["icon"], ICONS["cell"]),
            "colour": COLOURS.get(s, ("#4A3480", "#8E74D6"))[0],
            "dark": COLOURS.get(s, ("#4A3480", "#8E74D6"))[1]} for s in order]
    json.dump({"built": TODAY.isoformat(), "runs": out},
              open(os.path.join(ROOT, "data", "runs-lite.json"), "w", encoding="utf-8"),
              ensure_ascii=False, separators=(",", ":"))
    return len(out)


if __name__ == "__main__":
    urls = build()
    d = json.load(open(DATA, encoding="utf-8"))
    lite([s for s in COLOURS if s in d["runs"]], d["runs"])
    n = sitemap(urls)
    print("wrote %d pages (/runs/ plus %d specialties); %d new sitemap entries"
          % (len(urls), len(urls) - 1, n))
