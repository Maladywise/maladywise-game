#!/usr/bin/env python3
"""Alt text (5 Dec 2026): Bing's site scan counts alt="" as missing. On pages where the mascot picture
is the subject rather than decoration, give it real alt text. Idempotent."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
n = 0

# /mascots/ : each card is <img alt=""> then <b>Name</b><i>Role</i>
f = os.path.join(ROOT, "mascots", "index.html")
s = open(f, encoding="utf-8").read()
def card(m):
    global n
    n += 1
    return m.group(1) + 'alt="' + m.group(3) + ", " + m.group(4)[0].lower() + m.group(4)[1:] + '"' + m.group(2) + "<b>" + m.group(3) + "</b><i>" + m.group(4) + "</i>"
s2 = re.sub(r'(<img src="/assets/mascots/[^"]+" )alt=""( [^>]*>)<b>([^<]+)</b><i>([^<]+)</i>', card, s)
if s2 != s:
    open(f, "w", encoding="utf-8").write(s2)

for path, old, new in [
    ("stackulus/index.html", '<img class="od-omasc" src="/assets/mascots/stackulus.svg?v=3" alt=""',
     '<img class="od-omasc" src="/assets/mascots/stackulus.svg?v=3" alt="Stackulus mascot"'),
    ("basil-clover/index.html", '<img class="bk-omasc" id="bk-omasc" src="/assets/mascots/basil.svg?v=2" alt=""',
     '<img class="bk-omasc" id="bk-omasc" src="/assets/mascots/basil.svg?v=2" alt="Basil the white cat"'),
]:
    p = os.path.join(ROOT, path)
    t = open(p, encoding="utf-8").read()
    if old in t:
        open(p, "w", encoding="utf-8").write(t.replace(old, new, 1)); n += 1
print("images given alt text:", n)
