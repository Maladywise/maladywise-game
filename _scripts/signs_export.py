#!/usr/bin/env python3
"""Export the sign diagrams as standalone CC BY 4.0 SVG files.

13 Dec 2026 (owner): the diagrams in _scripts/signs_pages.py are original drawings, written as SVG
paths from scratch -- nothing traced, referenced or derived from an atlas. Releasing them under
CC BY 4.0 lets Wikipedia and anyone else use them, with attribution back to maladywise.com.

Writes assets/signs-cc/<slug>.svg (one file per sign, with RDF licence metadata and the caption
baked in as real text) and assets/signs-cc/COMMONS.md, the upload sheet for Wikimedia Commons.

Run: python3 _scripts/signs_export.py
"""
import importlib.util
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "signs-cc")
LICENCE = "https://creativecommons.org/licenses/by/4.0/"
ATTRIB = "Malady Wise (maladywise.com)"

spec = importlib.util.spec_from_file_location("signs_pages", os.path.join(ROOT, "_scripts", "signs_pages.py"))
sp = importlib.util.module_from_spec(spec)
sys.modules["signs_pages"] = sp
try:
    spec.loader.exec_module(sp)
except SystemExit:
    pass


def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


def standalone(name, body):
    """One diagram as its own file: the drawing, the caption as real text, and the licence metadata."""
    caps = re.findall(r"<!--CAP:(.*?)-->", body)
    art = re.sub(r"<!--CAP:.*?-->", "", body)
    h = 216 + (22 * len(caps) if caps else 0) + (10 if caps else 0)
    title = "%s: clinical sign diagram" % name
    desc = "Diagram of the %s. %s" % (name, " ".join(caps)) if caps else "Diagram of the %s." % name
    cap_txt = ""
    for i, c in enumerate(caps):
        cap_txt += ('<text x="160" y="%d" text-anchor="middle" font-family="Poppins, system-ui, sans-serif" '
                    'font-size="12" fill="#6B5A93">%s</text>' % (236 + i * 22, esc(c)))
    meta = (
        '<metadata><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#" '
        'xmlns:cc="http://creativecommons.org/ns#" xmlns:dc="http://purl.org/dc/elements/1.1/">'
        '<cc:Work rdf:about=""><dc:title>%s</dc:title><dc:description>%s</dc:description>'
        '<dc:creator><cc:Agent><dc:title>%s</dc:title></cc:Agent></dc:creator>'
        '<dc:source>https://maladywise.com/signs/</dc:source>'
        '<dc:type rdf:resource="http://purl.org/dc/dcmitype/StillImage"/>'
        '<cc:license rdf:resource="%s"/></cc:Work>'
        '<cc:License rdf:about="%s"><cc:permits rdf:resource="http://creativecommons.org/ns#Reproduction"/>'
        '<cc:permits rdf:resource="http://creativecommons.org/ns#Distribution"/>'
        '<cc:permits rdf:resource="http://creativecommons.org/ns#DerivativeWorks"/>'
        '<cc:requires rdf:resource="http://creativecommons.org/ns#Attribution"/>'
        '<cc:requires rdf:resource="http://creativecommons.org/ns#Notice"/></cc:License></rdf:RDF></metadata>'
        % (esc(title), esc(desc), esc(ATTRIB), LICENCE, LICENCE))
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<svg xmlns="http://www.w3.org/2000/svg" xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#" '
            'viewBox="0 0 320 %d" width="320" height="%d" role="img" aria-labelledby="t d">\n'
            '<title id="t">%s</title><desc id="d">%s</desc>\n%s\n'
            '<rect width="320" height="%d" fill="#FBF8F3"/>%s%s\n</svg>\n'
            % (h, h, esc(title), esc(desc), meta, h, art, cap_txt))


COMMONS_HEAD = """# Wikimedia Commons upload sheet

Fifty-six original clinical sign diagrams, released under **CC BY 4.0**.

These are original drawings. Every path was written from scratch; nothing was traced, copied or
derived from an atlas, a photograph or any other source. That is what makes them uploadable.

## Before uploading

Commons uploads need a signed-in account, so these have to go up by hand or through a batch tool.
The files are in `assets/signs-cc/`.

For each file use:

- **Licence:** Creative Commons Attribution 4.0 International (`{{cc-by-4.0}}`)
- **Author:** `Malady Wise`
- **Source:** `https://maladywise.com/signs/` (own work)
- **Categories:** `Category:Medical diagrams` plus any listed per file below

If a diagram is used on a Wikipedia article, that article links back to the source. That is the
point of the exercise.

## Files

"""


def main():
    os.makedirs(OUT, exist_ok=True)
    rows, n = [], 0
    for name, body in sp.D.items():
        s = sp.slug(name)
        path = os.path.join(OUT, s + ".svg")
        txt = standalone(name, body)
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
        if old != txt:
            open(path, "w", encoding="utf-8").write(txt)
        n += 1
        grp = sp.GROUP_OF.get(name, "") if hasattr(sp, "GROUP_OF") else ""
        rows.append("- **%s** &mdash; `%s.svg`%s\n  Description: Diagram of the %s.\n"
                    % (name, s, ("  \n  Group: %s" % grp) if grp else "", name))
    doc = COMMONS_HEAD + "".join(rows)
    doc += ("\n## Attribution line to use elsewhere\n\n"
            "> Diagram by Malady Wise (maladywise.com), CC BY 4.0\n")
    open(os.path.join(OUT, "COMMONS.md"), "w", encoding="utf-8").write(doc)
    print("assets/signs-cc/: %d SVG files + COMMONS.md" % n)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
