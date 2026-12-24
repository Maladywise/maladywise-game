# -*- coding: utf-8 -*-
"""Slim the top of every quiz page so the quiz itself is reachable on a phone.

24 Dec 2026 (owner): "less words so it fits in a phone page, heart is on its own line looks
stupid, is the key necessary or hide lower". Three changes, none of which delete content:

  1. The topic icon and the h1 go in one row, instead of the icon sitting on a line of
     its own above the title.
  2. The lede keeps its first sentence above the quiz; the rest moves below it. The full
     text stays on the page, and the meta description is untouched, so nothing is lost
     to search.
  3. The key line (ECG paper speed, dosage rules, and the like) moves below the quiz too.
     It is reference material you want while answering, not before starting.

Run after the page is generated; it is idempotent.
"""
import io
import os
import re
import sys
import glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARK = '<div class="qk-head">'


def first_sentence(html):
    """Split the lede after its first sentence, not inside 'e.g.' or a decimal."""
    txt = re.sub(r"\s+", " ", html).strip()
    m = re.search(r"(?<![A-Z])(?<!\be\.g)(?<!\bi\.e)[.!?](?=\s+[A-Z\u2018\u201c])", txt)
    if not m:
        return txt, ""
    return txt[:m.end()].strip(), txt[m.end():].strip()


def section_end(s, i):
    """End of the <section class="qk"> that starts at i, by counting nested sections."""
    d = 0
    for m in re.finditer(r"<(/?)section\b", s[i:]):
        d += -1 if m.group(1) else 1
        if d == 0:
            return i + m.end() + s[i + m.end():].index(">") + 1
    return -1


def slim(path):
    s = io.open(path, encoding="utf-8").read()
    if MARK in s:
        return False
    m = re.search(r'(<img class="qk-hero"[^>]*>)\s*(<h1>.*?</h1>)', s, re.S)
    if not m:
        return False
    s = s[:m.start()] + MARK + m.group(1) + m.group(2) + "</div>" + s[m.end():]

    ml = re.search(r'<p class="lede">(.*?)</p>', s, re.S)
    note = re.search(r'<p class="meta">(.*?)</p>', s, re.S)
    tail = []
    if ml:
        head, rest = first_sentence(ml.group(1))
        s = s[:ml.start()] + '<p class="lede">%s</p>' % head + s[ml.end():]
        if rest:
            tail.append('<p>%s</p>' % rest)
    if note:
        note = re.search(r'<p class="meta">(.*?)</p>', s, re.S)  # offsets moved
        tail.append('<p class="qk-key">%s</p>' % note.group(1).strip())
        s = s[:note.start()] + s[note.end():]

    if tail:
        i = s.find('<section class="qk"')
        j = section_end(s, i) if i >= 0 else -1
        if j > 0:
            s = s[:j] + '\n<section class="qk-about"><h2>About this quiz</h2>%s</section>' % "".join(tail) + s[j:]
        else:
            return False
    io.open(path, "w", encoding="utf-8").write(s)
    return True


def main():
    files = sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, "*-quiz", "index.html")) +
                                   glob.glob(os.path.join(ROOT, "anatomy-quiz", "*", "index.html")))
    n = sum(1 for f in files if slim(f))
    print("quiz slim: %d page(s) changed" % n)


if __name__ == "__main__":
    main()
