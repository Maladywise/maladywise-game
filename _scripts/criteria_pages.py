#!/usr/bin/env python3
"""/criteria/ hub and one printable page per criteria set.
14 Dec 2026 (owner): a printable list of diagnostic criteria for clinic. Data in criteria_data.py.
Run: python3 _scripts/criteria_pages.py"""
import os, re, sys, html, json

# 28 Dec 2026: this used to be a plain re.sub that needed rel= before href=. If the template's
# head is ever reformatted with attributes in another order the sub matches nothing and every
# generated page silently keeps the TEMPLATE's canonical, which would be far worse than a crash.
# Match either order, and refuse to carry on if the swap did not happen.
_CANON_RE = re.compile(r'<link(?=[^>]*\srel=["\']canonical["\'])[^>]*>', re.I)
def _sub_canonical(head, url):
    out, n = _CANON_RE.subn('<link rel="canonical" href="%s">' % url, head)
    if n != 1:
        raise SystemExit("canonical: expected 1 link in the template head, found %d" % n)
    return out

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from criteria_data import CRITERIA
E = html.escape
TODAY = "14 December 2026"

TPL = open(ROOT + "tools/ace-score/index.html", encoding="utf-8").read()
HEAD = TPL[:TPL.index("<main")]
HEAD = re.sub(r'<meta property="og:image[^>]*>\n?|<meta name="twitter:image[^>]*>\n?', "", HEAD)
HEAD = re.sub(r'<script type="application/ld\+json".*?</script>\n?', "", HEAD, flags=re.S)
HEAD = HEAD.replace('<link rel="stylesheet" href="/tools/calckit/calc.css?v=2">\n', "")

CSS = """<style>
.cr-kind{display:inline-block;margin-top:4px;font:600 11px/1 Poppins,system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;padding:5px 9px;border-radius:999px;background:var(--accent,#F1ECF8);color:var(--brand,#4A3480);margin-bottom:8px}
.cr-kind.cls{background:#FFF1E0;color:#8A5A00}
.cr-kind.ref{background:#E6F2EC;color:#1F6B47}
.cr-part{border:1px solid var(--line,#E7E0F2);border-radius:14px;padding:14px 16px;margin:14px 0;background:var(--card,#fff)}
.cr-part h3{margin:0 0 2px;font:600 16px/1.35 Poppins,system-ui,sans-serif}
.cr-need{font:600 12px/1.4 Poppins,system-ui,sans-serif;color:var(--brand,#4A3480);margin:0 0 8px}
.cr-part ul{margin:0;padding-left:0;list-style:none}
.cr-part li{position:relative;padding:7px 0 7px 30px;border-top:1px solid var(--line,#E7E0F2);line-height:1.5}
.cr-part li:first-child{border-top:0}
.cr-part li::before{content:"";position:absolute;left:0;top:10px;width:17px;height:17px;border:2px solid var(--brand,#4A3480);border-radius:5px;opacity:.5}
.cr-caveat{border-left:4px solid var(--brand,#4A3480);background:var(--accent,#F1ECF8);padding:10px 14px;border-radius:0 12px 12px 0;margin:16px 0}
.cr-grid{display:grid;gap:10px;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));margin:10px 0 22px;padding:0;list-style:none}
.cr-grid a{display:block;padding:12px 14px;border:1px solid var(--line,#E7E0F2);border-radius:14px;background:var(--card,#fff);text-decoration:none}
.cr-grid b{display:block;color:var(--ink,#2B2340);font:600 15px/1.3 Poppins,system-ui,sans-serif}
.cr-grid small{color:var(--muted,#6B5A93)}
@media print{.cr-part{break-inside:avoid;border-color:#999}.cr-part li::before{border-color:#333;opacity:1}nav,footer,.mw-print,.cr-back{display:none!important}}
html[data-theme="dark"] .cr-kind{background:#2E2448;color:#C9B8F2}html[data-theme="dark"] .cr-kind.cls{background:#3A2C12;color:#F3CF8E}html[data-theme="dark"] .cr-kind.ref{background:#16352A;color:#9FDDBD}html[data-theme="dark"] .cr-caveat{background:#2A2340}
.cr-cols .cr-part li{padding-left:18px}.cr-cols .cr-part li::before{left:2px;top:15px;width:0;height:0;border:3px solid var(--brand,#4A3480);border-radius:50%;opacity:1}
@media print{main.doc::before{content:"MALADY WISE · MALADYWISE.COM/CRITERIA";display:block;font:600 8pt Poppins,system-ui,sans-serif;letter-spacing:.14em;color:#2B2340;margin:0 0 3mm}.cr-cols{columns:2;column-gap:5mm}.cr-cols .cr-part{margin:0 0 3mm;padding:8px 12px}.cr-cols .cr-part li{padding-top:3px;padding-bottom:3px;line-height:1.35}.cr-cols .cr-part li::before{top:8px}.cr-cols~.cr-caveat{margin:6px 0}}
</style>"""

def page(path, title, desc, main, crumb):
    url = "https://maladywise.com/" + path
    h = _sub_canonical(HEAD, url)
    h = re.sub(r'<title>.*?</title>', "<title>%s</title>" % E(title), h)
    for a in ('<meta name="description" content="', '<meta property="og:description" content="'):
        h = re.sub(r'(%s)[^"]*' % re.escape(a), lambda m: m.group(1) + E(desc), h)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + E(title), h)
    h = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url, h)
    foot = ('<footer class="site">\n<p class="ft-base"><span class="ft-note">General education, not personal medical advice.</span> '
            '<span class="ft-links"><a href="/about/">About</a> <a href="/disclaimer/">Disclaimer</a> <a href="/privacy/">Privacy</a> <a href="/contact/">Contact</a> <a href="/puzzle-friends/">Puzzle friends</a></span></p></footer>\n')
    out = (h + '<main class="wrap doc">\n' + crumb + main + "\n" + CSS +
           '\n<p class="meta">Updated %s. These are restatements in our own words of criteria published openly by the bodies named on each page, with a link to the original. They are a memory aid, not a substitute for the source.</p>\n' % TODAY + foot +
           '</main>\n<script defer src="/assets/boot.js?v=1" data-mw="page"></script>\n</body>\n</html>\n')
    os.makedirs(ROOT + path, exist_ok=True)
    open(ROOT + path + "index.html", "w", encoding="utf-8").write(out)

def crumb(*bits):
    return '<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Learn</a> &middot; ' + " &middot; ".join(bits) + "</nav>\n"

def sheet(c):
    labels = {"classification": '<span class="cr-kind cls">Classification criteria</span>',
              "reference": '<span class="cr-kind ref">Reference</span>'}
    kind = labels.get(c["kind"], '<span class="cr-kind">Diagnostic criteria</span>')
    parts = ""
    for p in c["parts"]:
        need = '<p class="cr-need">%s</p>' % E(p["need"]) if p["need"] else ""
        lis = "".join("<li>%s</li>" % i for i in p["items"])
        parts += '<section class="cr-part"><h3>%s</h3>%s<ul>%s</ul></section>\n' % (E(p["h"]), need, lis)
    if c["kind"] == "reference":   # cut-offs to read, not boxes to tick; two columns in print so it fits one A4 page
        parts = '<div class="cr-cols">\n' + parts + "</div>\n"
    src = "".join('<li><a href="%s" rel="noopener">%s</a></li>' % (E(u), E(t)) for t, u in c["src"])
    note = ("" if c["kind"] != "classification" else
            '<p class="cr-caveat"><b>These are classification criteria.</b> They were written to decide who enters a '
            'research study, so they are deliberately strict. Someone can have the condition and not meet them. '
            'Use them to structure your thinking, never to refuse a diagnosis.</p>\n')
    return ('<p class="mw-print"><button class="printbtn" type="button" onclick="window.print()">\U0001f5a8 Print or save as PDF</button></p>\n'
            '%s\n<h1>%s</h1>\n<p class="lede">%s</p>\n<p class="meta">%s</p>\n%s%s'
            '<p class="cr-caveat">%s</p>\n<h2>Source</h2>\n<ul class="src">%s</ul>\n'
            % (kind, E(c["name"]), E(c["what"]), E(c["year"]), note, parts, c["caveat"], src))

def hub():
    groups = {}
    for c in CRITERIA:
        groups.setdefault(c["group"], []).append(c)
    body = ('<h1>Diagnostic criteria</h1>\n<p class="lede">The published criteria for conditions where the diagnosis '
            'turns on a checklist, restated plainly and built to print on one page. Every set links to the original.</p>\n'
            '<p class="cr-caveat"><b>Why no DSM.</b> The American Psychiatric Association holds copyright in the wording '
            'of the DSM-5 criteria, so they are not reproduced here, and the ICD-11 licence forbids derivative versions, '
            'which is what a paraphrase would be. The mental health page links to the free ICD-11 text instead, and '
            'gives the validated scales that <em>are</em> free to print.</p>\n')
    for g, items in groups.items():
        body += "<h2>%s</h2>\n<ul class=\"cr-grid\">" % E(g)
        for c in items:
            body += '<li><a href="/criteria/%s/"><b>%s</b><small>%s</small></a></li>' % (c["slug"], E(c["short"]), E(c["year"]))
        body += "</ul>\n"
    return body

if __name__ == "__main__":
    page("criteria/", "Diagnostic Criteria, Plainly Written and Printable | Malady Wise",
         "Published diagnostic and classification criteria for hypermobility, fibromyalgia, ME/CFS, POTS, gout, rheumatoid arthritis and Sjogren's, restated plainly and built to print.",
         hub(), crumb("Diagnostic criteria"))
    for c in CRITERIA:
        page("criteria/%s/" % c["slug"], "%s: Diagnostic Criteria | Malady Wise" % c["name"],
             "The %s criteria for %s, restated plainly, built to print, with a link to the original." % (c["year"], c["name"]),
             sheet(c), crumb('<a href="/criteria/">Diagnostic criteria</a>', E(c["short"])))
    print("wrote %d pages" % (len(CRITERIA) + 1))
