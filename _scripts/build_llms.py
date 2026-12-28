#!/usr/bin/env python3
"""Build /llms.txt (and /llms-full.txt index) from sitemap.xml: a plain-text map of the site for AI assistants.
See https://llmstxt.org. Run after adding pages; the daily days-soon workflow also runs it."""
import os, re, html

# 28 Dec 2026: the old pattern needed name= before content=. Ten pages have their head
# written with attributes in alphabetical order, so their description read as empty and
# they went into this output with no description at all. Order-agnostic now.
DESC_RE = r'<meta(?=[^>]*\sname=["\']description["\'])[^>]*\scontent="([^"]*)"'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SM = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
urls = re.findall(r"<loc>https://maladywise\.com(/[^<]*)</loc>", SM)

SECTIONS = [
    ("Daily medical puzzles and games", lambda p: p.count("/") == 2 and os.path.exists(os.path.join(ROOT, p.strip("/"), "puzzles")) or p in ("/medical-games/", "/arcade/", "/dxtective/", "/triviosis/") or p.rstrip("/").split("/")[-1] in ("stackulus", "mergeon", "basil-clover")),
    ("Quizzes", lambda p: "quiz" in p and "/archive" not in p),
    ("Blood test results explained", lambda p: p.startswith("/blood-tests/")),
    ("GLP-1 medicines (semaglutide, tirzepatide)", lambda p: p.startswith("/glp-1/")),
    ("Medicines", lambda p: p.startswith("/medicines/")),
    ("Exercise handouts", lambda p: "/exercises/" in p or "/stretches/" in p),
    ("Calculators and tools", lambda p: p.startswith("/tools/")),
    ("Comparisons", lambda p: p.startswith("/compare/")),
    ("Deep dives for health professionals", lambda p: p.startswith("/deep-dives/")),
    ("World health days", lambda p: p.startswith("/days/")),
    ("Newsletter (Zebra Mail)", lambda p: p.startswith("/zebra-mail/")),
    ("For doctors and GPs", lambda p: p.startswith(("/mbs-billing/", "/gp-school/", "/rare-conditions/"))),
]
SKIP = ("/archive", "/specialists/", "/tag-review/", "/case-1/", "/mental-health-check/")
ARCHIVED = ("/stackulus/", "/lab/gaslitis-r8q/", "/suturix/", "/cryptoplexy/", "/grand-rounds/", "/dxtective-gauntlet/", "/lunicorn/", "/fridaemia/")  # archived games (4 Dec 2026; 27 Dec 2026: Bunkemia, Sudokrine, Sensitosis and Nomulous are daily games again and Triagic is in the Arcade, so none of them are archived)

def meta(p):
    f = os.path.join(ROOT, p.strip("/"), "index.html") if p != "/" else os.path.join(ROOT, "index.html")
    if not os.path.exists(f):
        return None, None
    s = open(f, encoding="utf-8", errors="ignore").read()
    t = re.search(r"<title>(.*?)</title>", s, re.S)
    d = re.search(DESC_RE, s)
    title = html.unescape(t.group(1)).replace(" | Malady Wise", "").strip() if t else p
    return title, html.unescape(d.group(1)).strip() if d else ""

groups = {name: [] for name, _ in SECTIONS}
groups["Health fact sheets (conditions)"] = []
for p in urls:
    if p == "/" or any(x in p for x in SKIP) or p in ARCHIVED:
        continue
    title, desc = meta(p)
    if not title:
        continue
    for name, test in SECTIONS:
        try:
            ok = test(p)
        except Exception:
            ok = False
        if ok:
            groups[name].append((p, title, desc)); break
    else:
        if p.count("/") == 2:
            groups["Health fact sheets (conditions)"].append((p, title, desc))

order = ["Daily medical puzzles and games", "Quizzes", "Health fact sheets (conditions)", "Blood test results explained",
         "GLP-1 medicines (semaglutide, tirzepatide)", "Medicines", "Exercise handouts", "Calculators and tools", "Comparisons", "Deep dives for health professionals",
         "For doctors and GPs", "World health days", "Newsletter (Zebra Mail)"]
out = ["# Malady Wise", "",
       "> Free daily medical puzzles and games, plus plain-English health fact sheets, blood test explainers, exercise handouts, calculators and evidence-based deep dives for clinicians. Made with AI tools and overseen by an Australian GP. General education, not personal medical advice.", "",
       "- Audience: the public, students and health professionals worldwide; Australian details where relevant.",
       "- Spelling: Australian/British English. Units: SI.",
       "- How pages are made: https://maladywise.com/about/#how-we-make-pages",
       "- Privacy: https://maladywise.com/privacy/",
       "- Sponsorship and advertising policy: https://maladywise.com/sponsorship/", ""]
for name in order:
    items = sorted(groups.get(name, []), key=lambda x: x[1].lower())
    if not items:
        continue
    out.append("## " + name)
    out.append("")
    for p, t, d in items:
        out.append(f"- [{t}](https://maladywise.com{p})" + (f": {d}" if d else ""))
    out.append("")
open(os.path.join(ROOT, "llms-full.txt"), "w", encoding="utf-8").write("\n".join(out))
# Short llms.txt (4 Dec 2026): the essentials an AI assistant needs, with a pointer to the full list.
HUBS = [("/medical-games/", "All daily medical games"), ("/quizzes/", "All quizzes"), ("/conditions/", "Health fact sheets A to Z"), ("/medicines/", "Medicines explained"),
        ("/blood-tests/", "Blood test results explained"), ("/tools/", "Calculators and tools"), ("/exercises/", "Exercise handouts"), ("/deep-dives/", "Deep dives for health professionals"),
        ("/mbs-billing/", "MBS billing guide for Australian GPs"), ("/days/", "World health days calendar"), ("/about/", "About Malady Wise and how pages are made")]
KEY = ["/mbs-billing/", "/tools/iron-infusion/", "/medicines/dexamfetamine/", "/glp-1/pbs-cost-australia/", "/hiccups/", "/deep-dives/pots/", "/pots/", "/perioral-dermatitis/",
       "/blood-tests/high-potassium/", "/blood-tests/high-alt/", "/iron/", "/blood-pressure/", "/uti/", "/shingles/", "/anatomy-quiz/", "/ecg-quiz/", "/x-ray-quiz/"]
short = out[:out.index("## " + order[0])] if ("## " + order[0]) in out else out[:10]
short += ["## Start here", ""] + ["- [%s](https://maladywise.com%s)" % (t, p) for p, t in HUBS] + [""]
short += ["## Daily medical games (free, new every day at midnight Sydney time)", ""] + ["- [%s](https://maladywise.com%s)" % (t, p) + (": " + d if d else "") for p, t, d in sorted(groups["Daily medical puzzles and games"], key=lambda x: x[1].lower()) if p.count("/") == 2 and p not in ("/medical-games/", "/arcade/")] + [""]
allp = {p: (t, d) for v in groups.values() for p, t, d in v}
short += ["## Popular pages", ""] + ["- [%s](https://maladywise.com%s)" % (allp[p][0], p) + (": " + allp[p][1] if allp[p][1] else "") for p in KEY if p in allp] + [""]
short += ["## Everything else", "", "- [Full list of every page with a one-line summary](https://maladywise.com/llms-full.txt)", ""]
open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8").write("\n".join(short))
print("llms.txt:", len(short), "lines; llms-full.txt:", sum(len(v) for v in groups.values()), "pages")

# Home page "Read this week" row (data/home-reads.json)
import subprocess as _sp, sys as _sys
_sp.run([_sys.executable, __import__("os").path.join(__import__("os").path.dirname(__file__), "build_home_reads.py")])

# Site search index (data/search-index.json)
_sp.run([_sys.executable, __import__("os").path.join(__import__("os").path.dirname(__file__), "build_search.py")])

# Key facts boxes on ladder fact sheets (4 Dec 2026)
_sp.run([_sys.executable, __import__("os").path.join(__import__("os").path.dirname(__file__), "key_facts.py")])
