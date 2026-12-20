#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Links a fact sheet UP to its quiz.

Each condition quiz ends with a CTA pointing down to its fact sheet. This closes the loop: it
reads that CTA, and on the fact sheet adds one line pointing back to the quiz, just before the
share card. Idempotent: a page that already links to its quiz is left alone.

    python3 _scripts/quiz_backlinks.py          add any that are missing
    python3 _scripts/quiz_backlinks.py --dry    list what it would do
"""
import os, re, sys, glob, html, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LINE = ('<p class="qk-cta"><b>Test yourself:</b> try the <a href="%s">%s quiz</a>, '
        'twelve questions from the basics up.</p>\n')


def fact_urls():
    """The fact sheets, from MW_FACTS in assets/site.js: games and hubs must never get this line."""
    s = open(os.path.join(ROOT, "assets", "site.js"), encoding="utf-8").read()
    m = re.search(r"window\.MW_FACTS\s*=\s*(\{.*?\});?\s*$", s, re.S | re.M)
    d = json.loads(m.group(1)) if m else {}
    return {u for u, v in d.items() if v.get("k") == "fact"}


def quiz_pairs():
    """[(quiz url, quiz name, fact url)] for every quiz whose CTA points at a fact sheet."""
    facts = fact_urls()
    out = []
    for fp in sorted(glob.glob(os.path.join(ROOT, "*-quiz", "index.html"))):
        u = "/" + os.path.basename(os.path.dirname(fp)) + "/"
        s = open(fp, encoding="utf-8").read()
        cta = re.search(r'<p class="qk-cta">(.*?)</p>', s, re.S)
        if not cta:
            continue
        hit = [h for h in re.findall(r'<a href="(/[a-z0-9-]+/)">', cta.group(1)) if h in facts]
        if not hit:
            continue
        m = hit[0]
        t = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
        name = html.unescape(re.sub(r"<[^>]+>", "", t.group(1))).strip() if t else u.strip("/")
        name = re.sub(r"\s*Quiz$", "", name)
        out.append((u, name, m))
    return out


def main(argv):
    dry = "--dry" in argv
    added = skipped = missing = 0
    for quiz, name, fact in quiz_pairs():
        fp = os.path.join(ROOT, fact.strip("/"), "index.html")
        if not os.path.isfile(fp):
            missing += 1
            continue
        s = open(fp, encoding="utf-8").read()
        if 'href="%s"' % quiz in s:
            skipped += 1
            continue
        anchor = "<!-- share-card -->"
        if anchor not in s:
            anchor = "</main>"
        if anchor not in s:
            missing += 1
            continue
        if not dry:
            s = s.replace(anchor, LINE % (quiz, name) + anchor, 1)
            open(fp, "w", encoding="utf-8").write(s)
        print("  + %s -> %s" % (fact, quiz))
        added += 1
    print("quiz_backlinks: %d added, %d already linked, %d with no fact sheet" % (added, skipped, missing))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
