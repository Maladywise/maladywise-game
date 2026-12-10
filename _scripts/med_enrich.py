#!/usr/bin/env python3
"""Add the How well it works and Trivia and quirks sections to medicine pages.

Content lives in _scripts/med_data/<slug>.py as EV (list of (verdict, condition, detail))
and TRIVIA (list of strings). Verdict is one of ok / some / no.
Run: python3 _scripts/med_enrich.py [slug ...]   (no args = every slug with a data file)
Idempotent: a page that already carries a section is left alone. 11 Dec 2026 (owner).
"""
import sys, os, re, glob, importlib.util

MARK = {"ok": "✅", "some": "\U0001F7E1", "no": "❌"}
KEY = ('<p class="evkey">Per condition, from guidelines and trials. '
       '✅ works well · \U0001F7E1 helps some people, or only in some situations · ❌ no benefit.</p>')

def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def howwell(ev):
    li = "".join('<li><b>%s %s</b><span>%s</span></li>' % (MARK[v], esc(c), esc(d)) for v, c, d in ev)
    return '<h2 id="howwell">How well it works</h2>\n' + KEY + '\n<ul class="skip evl">' + li + '</ul>\n'

def trivia(items):
    return '<h2 id="trivia">Trivia and quirks</h2><ul>' + "".join('<li>%s</li>' % esc(t) for t in items) + '</ul>\n'

def load(slug):
    path = os.path.join("_scripts", "med_data", slug.replace("-", "_") + ".py")
    if not os.path.exists(path):
        return None
    spec = importlib.util.spec_from_file_location("d_" + slug.replace("-", "_"), path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def insert_before(s, heading, block):
    """Put block immediately before the <h2> whose text starts with heading."""
    m = re.search(r'<h2[^>]*>' + re.escape(heading), s)
    if not m:
        return None
    return s[:m.start()] + block + s[m.start():]

def do(slug):
    f = os.path.join("medicines", slug, "index.html")
    if not os.path.exists(f):
        return slug, "no page"
    mod = load(slug)
    if not mod:
        return slug, "no data"
    s = open(f, encoding="utf-8").read()
    added = []
    # Some pages already carry a verdict list under an older heading. Treat that as done too, or the page
    # ends up with two of them. 11 Dec 2026 (owner).
    has_ev = 'id="howwell"' in s or "What the evidence says" in s
    if getattr(mod, "EV", None) and not has_ev:
        # sits after Used for, before Side effects
        out = insert_before(s, "Side effects", howwell(mod.EV))
        if out is None:
            return slug, "no Side effects heading"
        s = out; added.append("howwell")
    if getattr(mod, "TRIVIA", None) and 'id="trivia"' not in s:
        # sits after Good to know, before Common questions
        out = insert_before(s, "Common questions", trivia(mod.TRIVIA))
        if out is None:
            return slug, "no Common questions heading"
        s = out; added.append("trivia")
    if not added:
        return slug, "already done"
    open(f, "w", encoding="utf-8").write(s)
    return slug, "added " + "+".join(added)

if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        args = sorted(os.path.basename(p)[:-3].replace("_", "-")
                      for p in glob.glob("_scripts/med_data/*.py") if not p.endswith("__init__.py"))
    for slug in args:
        print("%-28s %s" % do(slug))
