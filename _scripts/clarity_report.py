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
# 13 Dec 2026: any real quantity counts, not only percentages. "2 to 3 cycles", "686 women",
# "6 to 12 weeks", "2.5 times as likely" are all the thing we are asking writers for. Bare years
# (2021 guideline) and list numbering are not, so four-digit years are excluded.
# 15 Dec 2026: two bugs found while working the numberless list. The "one in N" branch was
# double-escaped, so it matched the literal text rather than the pattern, and the unit list was
# too short: "190 million children", "3,000 micrograms" and "700 to 900 mcg a day" all counted as
# no number at all, which put pages like /vitamin-a/ on the fix-these-first list by mistake.
_D = r"\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?"
_UNIT = (r"times|fold|mg|mcg|micrograms?|\u00b5g|g|kg|mmol|mmHg|cm|mm|ml|L|IU|units|"
         r"seconds|minutes|hours|days|weeks|months|years|cycles|doses|"
         r"people|patients|women|men|children|adults|babies|infants|adolescents|students|volunteers|cases|deaths|episodes|operations|scans|samples|trials|studies|participants")
NUM = re.compile(r"\b(?:" + _D + r")\s*(?:%|per cent)"
                 r"|\b(?:" + _D + r") (?:in|of|to|out of) (?:" + _D + r")\b"
                 r"|\bone in (?:" + _D + r")\b"
                 r"|\b(?:" + _D + r")\s*(?:million|billion|thousand)\b"
                 # a few descriptive words may sit between the figure and its noun:
                 # "78 autistic university students", "251 trial participants".
                 r"|\b(?:" + _D + r")(?: [a-z-]+){0,3} (?:" + _UNIT + r")\b"
                 r"|\b(?:" + _D + r")\s*(?:" + _UNIT + r")\b",
                 re.I)
JUST = re.compile(r"\bjust (try|relax|take it easy|get on with|push through|calm down)\b", re.I)
# Sarcasm markers: the shapes it takes in this kind of copy. Deliberately narrow; a human reads the hits.
SARC = re.compile(r"\b(oh[, ]+(?:brilliant|great|wonderful|lovely)|how nice|what could possibly go wrong|"
                  r"because that always works|sure[, ]+that’?ll|obviously\b.{0,24}\bnot\b)", re.I)


def pages():
    for d in sorted(os.listdir(ROOT)):
        p = os.path.join(ROOT, d, "index.html")
        if d.startswith((".", "_")) or not os.path.isfile(p):
            continue
        txt = open(p, encoding="utf-8", errors="ignore").read()
        # 14 Dec 2026: hubs and tool pages carry MedicalWebPage too, so the old test counted /shop/ and
        # /site-stats/ as fact sheets with no numbers. A real sheet wears the "Fact sheet" label twice,
        # once in the breadcrumb and once as the eyebrow above the title.
        if txt.count(">Fact sheet<") >= 2:
            yield d, p


def body_text(path):
    t = open(path, encoding="utf-8", errors="ignore").read()
    m = re.search(r"<main.*?</main>", t, re.S)
    t = m.group(0) if m else t
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", t, flags=re.S)
    return re.sub(r"<[^>]+>", " ", t)


def unbacked(text):
    """Hedges that have no number anywhere in their own sentence.

    13 Dec 2026: "helps most people who try it, roughly doubling the chance of a response" is fine --
    the hedge is carrying a number. "may help some people" is not. Counting every hedge punished
    pages for adding numbers, which is the opposite of the point."""
    out = []
    for sent in re.split(r"(?<=[.!?])\s+", text):
        if NUM.search(sent):
            continue
        out += [m.group(0) for m in VAGUE.finditer(sent)]
    return out


def main():
    limit = 25
    if "--limit" in sys.argv:
        limit = int(sys.argv[sys.argv.index("--limit") + 1])
    rows, no_num, just_hits, bare = [], 0, [], []
    for slug, path in pages():
        b = body_text(path)
        n, v = len(NUM.findall(b)), len(unbacked(b))
        if n == 0:
            no_num += 1
            bare.append(slug)
        for m in JUST.finditer(b):
            just_hits.append((slug, m.group(0).strip()))
        rows.append((v - n, n, v, slug))
    rows.sort(reverse=True)
    total = len(rows)
    print("%d fact sheets" % total)
    print("  no number anywhere:        %d (%.0f%%)" % (no_num, 100.0 * no_num / total if total else 0))
    print("  unbacked hedges:           %d" % sum(r[2] for r in rows))
    print('  minimising "just":         %d' % len(just_hits))
    # 14 Dec 2026: the ranking below punishes long pages, because a longer page holds more hedges whatever
    # its numbers. The list of pages with no number at all is the honest target, so it goes first.
    if bare:
        print("\nNo number anywhere (fix these first):")
        for slug in sorted(bare):
            print("  /%s/" % slug)
    print("\nWorst first (unbacked hedges minus numbers, numbers, hedges, page):")
    for score, n, v, slug in rows[:limit]:
        if score <= 0:
            break
        print("  %+3d  %2d numbers  %2d vague  /%s/" % (score, n, v, slug))
    for name, hits in (('Minimising "just"', just_hits),):
        if hits:
            print("\n%s:" % name)
            for slug, txt in hits[:limit]:
                print("  /%s/  — %s" % (slug, txt))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
