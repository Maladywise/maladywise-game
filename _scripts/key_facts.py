#!/usr/bin/env python3
"""Key facts box (4 Dec 2026): a short, quotable summary near the top of every fact sheet that has a treatment ladder.
Built only from what the page already says (its lede, the ladder's "Works" figures and its own sources), so it adds no new claims.
Idempotent: replaces any earlier box. Run after generating pages (build_llms.py calls it)."""
import glob, html, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
START, END = "<!-- keyfacts -->", "<!-- /keyfacts -->"

def text(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()

def build(s):
    m = re.search(r'<p class="lede">(.*?)</p>', s, re.S)
    lad = re.search(r'<ol class="tx ladder">(.*?)</ol>', s, re.S)
    if not m or not lad:
        return None
    lede = text(m.group(1))
    first = re.split(r"(?<=[.!?])\s+", lede)
    what = " ".join(first[:2])
    rows = []
    for li in re.findall(r"<li>(.*?)</li>", lad.group(1), re.S):
        name = re.search(r"<b>(.*?)</b>", li, re.S)
        works = re.search(r"<dt>Works</dt><dd>(.*?)</dd>", li, re.S)
        if not name or not works:
            continue
        w = text(works.group(1))
        if not re.search(r"\d", w):
            continue
        rows.append((text(name.group(1)), w))
    if not rows:
        return None
    rows = rows[:3]
    srcs = re.findall(r'<ul class="src">(.*?)</ul>', s, re.S)
    links = re.findall(r'<a href="([^"]+)">(.*?)</a>', srcs[0], re.S)[:2] if srcs else []
    li = "<li><b>What it is:</b> %s</li>" % html.escape(what, quote=False)
    li += "".join("<li><b>%s:</b> %s</li>" % (html.escape(n, quote=False), html.escape(w, quote=False)) for n, w in rows)
    src = (' <p class="kf-src">Sources: ' + "; ".join('<a href="%s">%s</a>' % (u, t) for u, t in links) + ".</p>") if links else ""
    return START + '<section class="keyfacts" aria-labelledby="kf-h"><h2 id="kf-h">Key facts</h2><ul>' + li + "</ul>" + src + "</section>" + END

n = 0
for f in glob.glob(os.path.join(ROOT, "*", "index.html")) + glob.glob(os.path.join(ROOT, "*", "*", "index.html")):
    s = open(f, encoding="utf-8").read()
    if 'class="tx ladder"' not in s:
        continue
    s2 = re.sub(r"\n*" + re.escape(START) + ".*?" + re.escape(END), "", s, flags=re.S)
    box = build(s2)
    if not box:
        continue
    m = re.search(r'<p class="lede">.*?</p>', s2, re.S)
    s2 = s2[:m.end()] + "\n" + box + s2[m.end():]
    if s2 != s:
        open(f, "w", encoding="utf-8").write(s2); n += 1
print("key facts:", n, "page(s) updated")
