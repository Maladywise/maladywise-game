#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fold the static "About <game>" block on every game page behind a tappable heading.

1 Jan 2027 (owner). Measured at 390x844, every game page ran 4.3 to 5.5 phone screens.
The games themselves fit the first screen; what made the pages long was the same furniture
under all of them, and the biggest piece was this About block at 890-1080px a page.

The block stays in the HTML exactly as it was, so crawlers and the FAQ markup are unchanged.
It is just wrapped in a <details>, closed by default, with the existing <h2> as its summary.
No JavaScript: a closed <details> never paints its contents, so there is no flash of the
full block on load the way a script-driven collapse would give.

Idempotent: a block already folded is left alone. Run it after adding a game page.

    python3 _scripts/about_fold.py          fold every game page
    python3 _scripts/about_fold.py --check  report, change nothing (exit 1 if any unfolded)
"""
import glob
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Keyed on the section itself, not the surrounding HTML comments: Toxiquest has the block but no
# comment markers, and keying on the comments silently skipped it on the first run.
SEC = re.compile(r'<section class="mw-about mw-about-s" id="[a-z-]*about-static"[^>]*>', re.S)
# The <h2> that becomes the summary. Its id is kept because the section's aria-labelledby points
# at it, and a few pages (Fittula, Cluetaneous, Acrostasis) use their own prefix for both.
H2 = re.compile(r'<h2 id="([a-z-]*about-h)">(.*?)</h2>', re.S)


def fold(html):
    m0 = SEC.search(html)
    if not m0:
        return html, "no about block"
    i = m0.start()
    j = html.find("</section>", i)
    if j < 0:
        return html, "no closing section"
    j += len("</section>")
    block = html[i:j]
    if 'class="mw-about-fold"' in block:
        return html, "already folded"
    m = H2.search(block)
    if not m:
        return html, "no heading found"
    body_start = m.end()
    end = block.rfind("</section>")
    body = block[body_start:end].strip("\n")
    new = (block[:m.start()]
           + '<details class="mw-about-fold">\n'
           + '<summary><h2 id="' + m.group(1) + '">' + m.group(2) + '</h2></summary>\n'
           + '<div class="mw-about-body">\n' + body + '\n</div>\n'
           + '</details>\n'
           + block[end:])
    return html[:i] + new + html[j:], "folded"


def main():
    check = "--check" in sys.argv
    pages = sorted(p for p in glob.glob(os.path.join(ROOT, "*", "index.html"))
                   if SEC.search(io.open(p, encoding="utf-8").read()))
    done = already = left = 0
    for p in pages:
        s = io.open(p, encoding="utf-8").read()
        out, how = fold(s)
        name = os.path.relpath(p, ROOT)
        if how == "folded":
            if check:
                left += 1
                print("  unfolded: %s" % name)
            else:
                io.open(p, "w", encoding="utf-8").write(out)
                done += 1
        elif how == "already folded":
            already += 1
        else:
            print("  %s: %s" % (name, how))
            left += 1
    print("%d game pages with an About block; %s" %
          (len(pages), ("%d still unfolded" % left) if check
           else ("%d folded, %d already done, %d could not be read" % (done, already, left))))
    sys.exit(1 if (check and left) else 0)


main()
