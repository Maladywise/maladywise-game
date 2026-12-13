#!/usr/bin/env python3
"""Report where the content is vague instead of numerate, and where sarcasm has crept in.

13 Dec 2026 (owner): the standing rule is that a treatment is described with a number -- how many
people it helps, by how much, over what time -- and that humour stays literally true, because
sarcasm reads backwards to anyone who takes language at face value.

This does not fix anything. It lists the pages worth rewriting, worst first.

Run: python3 _scripts/clarity_report.py [--limit 25]
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

VAGUE = re.compile(r"\b(may help|can help|may reduce|can reduce|may improve|helps with|is effective|"
                   r"works well|appears to|tends to|is thought to|most people|many people|some people|"
                   r"often|sometimes|usually|a while|soon|shortly)\b", re.I)
NUM = re.compile(r"\b\d+(?:\.\d+)?\s*(?:%|per cent)|\b\d+ in \d+\b|\bone in \d+\b", re.I)
JUST = re.compile(r"\bjust (try|relax|take it easy|get on with|push through|calm down)\b", re.I)
# Sarcasm markers: the shapes it takes in this kind of copy. Deliberately narrow; a human reads the hits.
SARC = re.compile(r"\b(oh[, ]+(?:brilliant|great|wonderful|lovely)|how nice|what could possibly go wrong|"
                  r"because that always works|sure[, ]+that’?ll|obviously\b.{0,24}\bnot\b)", re.I)


def pages():
    for d in sorted(os.listdir(ROOT)):
        p = os.path.join(ROOT, d, "index.html")
        if d.startswith((".", "_")) or not os.path.isfile(p):
            continue
        head = open(p, encoding="utf-8", errors="ignore").read(4000)
        if "MedicalCondition" in head or "MedicalWebPage" in head:
            yield d, p


def body_text(path):
    t = open(path, encoding="utf-8", errors="ignore").read()
    m = re.search(r"<main.*?</main>", t, re.S)
    t = m.group(0) if m else t
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", t, flags=re.S)
    return re.sub(r"<[^>]+>", " ", t)


def main():
    limit = 25
    if "--limit" in sys.argv:
        limit = int(sys.argv[sys.argv.index("--limit") + 1])
    rows, no_num, sarc_hits, just_hits = [], 0, [], []
    for slug, path in pages():
        b = body_text(path)
        n, v = len(NUM.findall(b)), len(VAGUE.findall(b))
        if n == 0:
            no_num += 1
        for m in SARC.finditer(b):
            sarc_hits.append((slug, m.group(0).strip()))
        for m in JUST.finditer(b):
            just_hits.append((slug, m.group(0).strip()))
        rows.append((v - n, n, v, slug))
    rows.sort(reverse=True)
    total = len(rows)
    print("%d fact sheets" % total)
    print("  no number anywhere:        %d (%.0f%%)" % (no_num, 100.0 * no_num / total if total else 0))
    print("  vaguer than numerate:      %d" % sum(1 for r in rows if r[2] > r[1]))
    print("  possible sarcasm:          %d" % len(sarc_hits))
    print('  minimising "just":         %d' % len(just_hits))
    print("\nWorst first (vague minus numbers, numbers, vague, page):")
    for score, n, v, slug in rows[:limit]:
        if score <= 0:
            break
        print("  %+3d  %2d numbers  %2d vague  /%s/" % (score, n, v, slug))
    for name, hits in (("Possible sarcasm", sarc_hits), ('Minimising "just"', just_hits)):
        if hits:
            print("\n%s:" % name)
            for slug, txt in hits[:limit]:
                print("  /%s/  — %s" % (slug, txt))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
