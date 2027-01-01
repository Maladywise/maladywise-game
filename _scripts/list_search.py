#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Put the list search box into the HTML instead of letting shell.js inject it.

22 Dec 2026 (owner): PageSpeed flagged a 0.125 cumulative layout shift. The box was created
after load and inserted ABOVE the first section, so every list page shoved its whole body
down once the script ran. On /tropical/ that alone measured 0.158.

The markup now ships in the page, disabled, and shell.js enables and wires it. Nothing moves.
The rules here must match listSearch() in shell.js: main.doc, ul.tx or ul.fslist, at least six
items in total, skipped where a #fs-q search already exists, and the box goes above any run of
h2/h3 headings immediately before the first list.
"""
import io, os, re, sys, glob
from bs4 import BeautifulSoup
from bs4.formatter import HTMLFormatter


class KeepOrder(HTMLFormatter):
    """1 Jan 2027: bs4 sorts attributes alphabetically and writes <meta .../> by default. That turned
    <meta property="og:image" content=...> into <meta content=... property="og:image"/> on ten list pages,
    which the og_cards, key_cards, share_block and breadcrumb scripts then failed to recognise, so every
    run appended another copy (up to 40 og:image tags on /medicines/). Keep the page's own attribute order."""
    def attributes(self, tag):
        return list(tag.attrs.items()) if tag.attrs else []


KEEP = KeepOrder(void_element_close_prefix="", empty_attributes_are_booleans=True)

MARK = "data-lsrch"
SKIP = {"/crosswords/"}   # a hub of cards, not a list to filter
NAMES = {"/medicines/": "Search medicines", "/deep-dives/": "Search deep dives"}


def url_of(path):
    d = os.path.dirname(path)
    return "/" + (d + "/" if d not in ("", ".") else "")


def wanted(soup, url=None):
    if url in SKIP:
        return None, None
    main = soup.select_one("main.doc")
    if not main or soup.find(id="fs-q"):
        return None, None
    uls = main.select("ul.tx, ul.fslist")
    if not uls:
        return None, None
    if sum(len(u.find_all("li", recursive=False)) for u in uls) < 6:
        return None, None
    return main, uls[0]


def anchor_for(ul):
    a, prev = ul, ul.find_previous_sibling()
    while prev is not None and getattr(prev, "name", "") in ("h2", "h3"):
        a, prev = prev, prev.find_previous_sibling()
    return a


def run(paths):
    changed = 0
    for p in paths:
        s0 = io.open(p, encoding="utf-8").read()
        if "doc" not in s0 or "<main" not in s0:
            continue
        s = re.sub(r'\s*<input [^>]*%s[^>]*>' % MARK, "", s0)
        s = re.sub(r'\s*<p class="meta" hidden %s-no>[^<]*</p>' % MARK, "", s)
        soup = BeautifulSoup(s, "html.parser")
        main, ul = wanted(soup, url_of(p))
        if not main:
            if s != s0:
                io.open(p, "w", encoding="utf-8").write(s); changed += 1
            continue
        nm = NAMES.get(url_of(p), "Search this list")
        box = ('<input type="search" class="lsrch" placeholder="%s" aria-label="%s" '
               'autocomplete="off" disabled %s>' % (nm, nm, MARK))
        no = '<p class="meta" hidden %s-no>No match. Try another word.</p>' % MARK
        a = anchor_for(ul)
        out = soup.decode(formatter=KEEP)
        a_s, ul_s = a.decode(formatter=KEEP), ul.decode(formatter=KEEP)
        i = out.find(a_s)
        if i < 0:
            print("list_search: could not place the box on", p); continue
        out = out[:i] + box + "\n" + out[i:]
        j = out.find(ul_s, i + len(box))
        if j >= 0:
            out = out[:j + len(ul_s)] + "\n" + no + out[j + len(ul_s):]
        if out != s0:
            io.open(p, "w", encoding="utf-8").write(out); changed += 1
    print("list_search: %d page(s) updated" % changed)
    return 0


if __name__ == "__main__":
    args = sys.argv[1:]
    sys.exit(run(args if args else [f for f in glob.glob("**/*.html", recursive=True)]))
