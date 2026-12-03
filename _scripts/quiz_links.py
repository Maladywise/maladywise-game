#!/usr/bin/env python3
"""Fact sheet -> quiz -> games (29 Nov 2026). Adds a small "Test yourself" box to each fact sheet or blood test page
that has a matching "[condition] quiz" page, linking to the quiz and a daily game. Idempotent: rewrites the block
between <!-- quiz-link --> markers. Run after any fact sheet or quiz build:  python3 _scripts/quiz_links.py"""
import html, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "_scripts", "quizkit"))
from conds import CONDS
from conds2 import CONDS2
from conds3 import CONDS3
from conds4 import CONDS4
from conds5 import CONDS5
from conds6 import CONDS6
from conds7 import CONDS7

ALIAS = {"coeliac-disease": "coeliac", "hypothyroidism": "underactive-thyroid",
         "kawasaki-disease": "health/kawasakis-disease", "marfan-syndrome": "health/marfans-syndrome"}
EXTRA = {"fatty-liver": ["/high-alt-quiz/"], "blood-tests/high-alt": ["/fatty-liver-quiz/"]}  # second quiz on close cousins
A, B = "<!-- quiz-link -->", "<!-- /quiz-link -->"


def run():
    quiz = {}
    for z in CONDS + CONDS2 + CONDS3 + CONDS4 + CONDS5 + CONDS6 + CONDS7:
        slug = z["path"].strip("/").replace("-quiz", "")
        quiz[z["path"]] = (z["h1"].replace(" Quiz", ""), len(z["qs"]))
        fact = (z.get("fact") or "/" + ALIAS.get(slug, slug) + "/").strip("/")
        z["_fact"] = fact
    n = 0
    for z in CONDS + CONDS2 + CONDS3 + CONDS4 + CONDS5 + CONDS6 + CONDS7:
        fp = os.path.join(ROOT, z["_fact"], "index.html")
        if not os.path.exists(fp):
            continue
        links = [z["path"]] + [p for p in EXTRA.get(z["_fact"], []) if p in quiz]
        game = ('<a href="/panelysis/">Panelysis</a>, the daily blood test puzzle' if z["_fact"].startswith("blood-tests/")
                else '<a href="/dxtective/">Dxtective</a>, the daily diagnosis case')
        qs = " · ".join('<a href="%s"><b>%s quiz</b></a> (%d questions)' % (p, html.escape(quiz[p][0][:1] + quiz[p][0][1:].replace(" Liver", " liver").replace(" Potassium", " potassium")), quiz[p][1]) for p in links)
        s = open(fp, encoding="utf-8").read()
        bare = re.sub(re.escape(A) + ".*?" + re.escape(B), "", s, flags=re.S)
        if re.search(r'href="/(panelysis|dxtective)/"', game) and re.search(r'href="/%s/"' % re.search(r'/(\w+)/', game).group(1), bare):
            game = ""  # the page already points at that game
        box = ('%s<aside class="qz-link" aria-label="Test yourself"><p><span>🧠 Test yourself:</span> %s.%s</p></aside>%s'
               % (A, qs, (" Then try %s." % game) if game else "", B))
        if A in s:
            t = re.sub(re.escape(A) + ".*?" + re.escape(B), lambda m: box, s, flags=re.S)
        else:
            m = re.search(r'<section class="faq">|<section class="related">|<h2>Evidence and more information</h2>|<h2>Helpful resources</h2>', s)
            if not m:
                continue
            t = s[:m.start()] + box + "\n" + s[m.start():]
        if t != s:
            open(fp, "w", encoding="utf-8").write(t)
            n += 1
    print("quiz_links: %d page(s) updated" % n)


if __name__ == "__main__":
    run()
