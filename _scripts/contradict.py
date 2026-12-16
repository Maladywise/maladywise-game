#!/usr/bin/env python3
"""Find pages that argue with themselves.

16 Dec 2026: the unbacked-hedge count turned out to be mostly honest hedging ("no good trials
comparing methods") plus a boilerplate line on every sheet, so chasing it page by page was not
worth the hours. Sampling it did turn up two real faults, and these are what this looks for:

  1. the same sentence printed twice on one page
  2. two different ages given for the same "common after N" claim

Both are things a reader notices and neither needs a judgement call to fix."""
import re, sys, os, glob, html
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clarity_report import body_text, pages

AGE = re.compile(r"\b(?:after|over|from|past|beyond)\s+(?:age\s+)?(\d{2})\b", re.I)
COMMON = re.compile(r"\b(?:common|commoner|commonest|usual|typical|peaks?|rises?|increases?)\b", re.I)


def sentences(b):
    for s in re.split(r"(?<=[.!?])\s+", b):
        s = " ".join(html.unescape(s).split())
        if len(s.split()) >= 8:
            yield s


def main():
    dupes, ages = [], []
    for slug, path in pages():
        b = body_text(path)
        ss = list(sentences(b))
        for s, n in Counter(ss).items():
            if n > 1 and "Save your money" not in s and "heavily marketed" not in s:
                dupes.append((slug, n, s))
        # Only count ages that disagree ACROSS sentences. "half of men over 50 and 8 in 10 over 80"
        # is one correct claim, and "over 99% effective" is a percentage, not an age.
        seen = {}
        for s in sentences(b):
            if not COMMON.search(s):
                continue
            got = {int(m.group(1)) for m in AGE.finditer(s)
                   if not re.match(r"\s*(?:%|per cent)", s[m.end():])}
            if len(got) == 1:
                seen.setdefault(got.pop(), s)
        if len(seen) > 1:
            ages.append((slug, sorted(seen), list(seen.values())))

    print("Sentences printed twice on the same page: %d" % len(dupes))
    for slug, n, s in sorted(dupes)[:40]:
        print("  %-38s x%d  %s" % (slug, n, s[:90]))
    print("\nTwo different ages for the same 'common after N' claim: %d" % len(ages))
    for slug, got, ss in sorted(ages)[:40]:
        print("  %-38s %s" % (slug, got))
        for s in ss[:2]:
            print("      %s" % s[:100])


if __name__ == "__main__":
    main()
