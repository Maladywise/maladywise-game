#!/usr/bin/env python3
"""Square (1:1) companions to the wide share cards, for the places Google crops to a square.

WHY (28 Dec 2026, owner): the wide 1200x630 card is right for X, Facebook and a desktop search
result, but Google Search Console's "Your content" panel and several mobile search surfaces crop
to a square. A centre crop of the wide card takes the middle 630px, which slices the title in half
on the left and the mascot in half on the right -- "n Anatomy ... e.com" with half a brain. This
draws a second card per page, 1200x1200, built so the mascot sits dead centre and survives any
crop: at thumbnail size the drawing is what reads, not the words.

The square is published as a second ImageObject in the page's JSON-LD "image" array, which is how
Google asks for several aspect ratios. og:image keeps pointing at the wide card, because that is
what X and Facebook want.

HOW TO RUN (from the repo root, after og_cards.py / key_cards.py; needs Playwright + Pillow)
    python3 _scripts/square_cards.py            draw new or changed squares
    python3 _scripts/square_cards.py --force    redraw every square
    python3 _scripts/square_cards.py --html /gout-quiz/    print one square's HTML
Files: assets/og/sq/<slug>.png, hashes in assets/og/sq/cards.json.
"""
import hashlib
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import og_cards
import static_nav

ROOT = static_nav.ROOT
BASE = "https://maladywise.com"
S = 1200
MAX_BYTES = 90 * 1024
TEMPLATE_V = "1"
OUTDIR = os.path.join(ROOT, "assets", "og", "sq")
MANIFEST = os.path.join(OUTDIR, "cards.json")

TEMPLATE = """<!doctype html><html><head><meta charset="utf-8"><style>
%(fonts)s
*{box-sizing:border-box;margin:0}
html,body{width:1200px;height:1200px;overflow:hidden;background:#F8F5EF;
  font-family:Poppins,system-ui,sans-serif;color:#2A2140;position:relative}
.disc{position:absolute;left:50%%;top:470px;width:820px;height:820px;border-radius:50%%;
  background:#E8E2F0;transform:translate(-50%%,-50%%)}
.brand{position:absolute;top:74px;left:0;right:0;text-align:center;font:600 34px Poppins;
  letter-spacing:7px;color:#5B4C99;text-transform:uppercase}
.art{position:absolute;left:50%%;top:470px;width:620px;height:620px;transform:translate(-50%%,-50%%);
  display:grid;place-items:center}
.art img,.art svg{width:100%%;height:100%%;display:block;object-fit:contain}
.art .row{display:flex;align-items:center;justify-content:center;gap:0;width:100%%}
.art .row img{width:252px;height:252px}
.art .row img:nth-child(2){width:322px;height:322px;margin:0 -32px;position:relative;z-index:1}
.cap{position:absolute;left:70px;right:70px;top:850px;bottom:70px;display:flex;
  flex-direction:column;align-items:center;justify-content:flex-start;gap:22px;text-align:center}
h1{font:700 %(ts)dpx/1.06 Lora,Georgia,serif;color:#2A2140;text-wrap:balance}
.pill{border:3px solid #D8CFE8;border-radius:40px;padding:11px 30px;color:#4A3A8A;
  font:600 27px Poppins;letter-spacing:3px;background:#fff;text-transform:uppercase;white-space:nowrap}
</style></head><body>
<div class="disc"></div>
<div class="brand">Malady Wise</div>
<div class="art">%(art)s</div>
<div class="cap"><div class="pill">%(pill)s</div><h1 id="t">%(title)s</h1></div>
</body></html>"""

FIT_JS = """() => {
  const c = document.querySelector('.cap'), t = document.getElementById('t');
  let ts = parseFloat(getComputedStyle(t).fontSize);
  const fits = () => c.scrollHeight <= c.clientHeight + 1;
  while (!fits() && ts > 34) { ts -= 2; t.style.fontSize = ts + 'px'; }
  return fits();
}"""


def _one(icon):
    if icon and icon.startswith("svg:"):
        return icon[4:]
    uri = og_cards.data_uri(icon) if icon else None
    return '<img src="%s" alt="">' % uri if uri else ""


def art_html(icon):
    """The page's own drawing, inlined so the screenshot never waits on a file read.

    A list draws a row: the home page shows three mascots so it doesn't come out looking like
    the Zebritis card, which has the same zebra on it.
    """
    if isinstance(icon, (list, tuple)):
        return '<div class="row">%s</div>' % "".join(_one(i) for i in icon)
    return _one(icon)


def title_of(spec):
    """Keep the square's words short: at thumbnail size only a few read at all."""
    t = re.sub(r"\s*[:|].*$", "", spec[1]).strip()
    return t or spec[1]


def card_html(spec):
    return TEMPLATE % {"fonts": og_cards.fonts(), "pill": html.escape(spec[0]),
                       "title": html.escape(title_of(spec)), "art": art_html(spec[3]), "ts": 74}


def card_key(spec):
    return hashlib.sha1(json.dumps([TEMPLATE_V, TEMPLATE, FIT_JS, card_html(spec)],
                                   ensure_ascii=False).encode()).hexdigest()[:12]


def url_for(u, entry):
    return "%s/assets/og/sq/%s.png?v=%s" % (BASE, og_cards.slug(u), entry["v"])


def load_manifest():
    try:
        return json.load(open(MANIFEST, encoding="utf-8"))
    except (OSError, ValueError):
        return {}


# Hubs and the home page draw a collage of nine mascots on the wide card; a collage turns to mush
# at thumbnail size, so the square shows one. The zebra fronts the site (Zebritis is the best known
# of the games and the closest thing Malady Wise has to a face).
KEY_ART = {
    "home": ["mascots/dx.svg", "mascots/zebritis.svg", "mascots/wordemic.svg"],
    "medical-games": "mascots/dx.svg",
    "anatomy-quiz": "mascots/quiz/anatomy.svg",
    "blood-tests": "mascots/panelysis.svg",
    "medicines": "mascots/comorbix.svg",
    "conditions": "mascots/zebritis.svg",
    "signs": "mascots/glimpsis.svg",
    "printables": "days/stethoscope.svg",
    "arcade": "mascots/dx.svg",
}


def key_specs():
    """(url -> spec) for the hand-designed cards in key_cards.py, which spec_for skips."""
    import key_cards
    out = {}
    for c in key_cards.CARDS:
        art = KEY_ART.get(c["id"])
        if art is None:
            art = c["mascots"][0] if c["kind"] == "game" and c.get("mascots") else None
            if not art and c.get("tiles"):
                art = next((t for t in c["tiles"] if not t.startswith("svg:")), None)
        if not art:
            continue
        for u in c["urls"]:
            out[u] = (c["pill"], c["title"], c["line"], art)
    return out


def specs_for_all(pages, idx):
    keys = key_specs()
    out = {}
    for u in sorted(idx):
        spec = keys.get(u) or og_cards.spec_for(u, pages[u], pages)
        if spec and spec[3]:
            out[u] = spec
    return out


def render(todo, manifest):
    from playwright.sync_api import sync_playwright
    bad = []
    os.makedirs(OUTDIR, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        page = b.new_page(viewport={"width": S, "height": S}, device_scale_factor=1)
        for u, spec in todo:
            page.set_content(card_html(spec), wait_until="load")
            page.evaluate("() => document.fonts.ready.then(() => true)")
            page.wait_for_timeout(40)
            if not page.evaluate(FIT_JS):
                bad.append(u)
            data = og_cards.squeeze(page.screenshot(type="png", clip={"x": 0, "y": 0, "width": S, "height": S}), MAX_BYTES)
            open(os.path.join(OUTDIR, og_cards.slug(u) + ".png"), "wb").write(data)
            manifest[og_cards.slug(u)] = {"key": card_key(spec), "v": hashlib.md5(data).hexdigest()[:8]}
            print("square %-46s %3d KB" % (u, len(data) // 1024))
        b.close()
    for u in bad:
        print("Warning: the title doesn't fit on the square for %s" % u, file=sys.stderr)


def main(argv):
    pages, idx, _, _ = static_nav.load()
    specs = specs_for_all(pages, idx)
    if "--html" in argv:
        print(card_html(specs[argv[argv.index("--html") + 1]]))
        return 0
    manifest = load_manifest()
    only = set(a for a in argv if not a.startswith("-"))
    todo = [(u, s) for u, s in sorted(specs.items())
            if (not only or u in only)
            and ("--force" in argv
                 or og_cards.slug(u) not in manifest
                 or manifest[og_cards.slug(u)].get("key") != card_key(s)
                 or not os.path.isfile(os.path.join(OUTDIR, og_cards.slug(u) + ".png")))]
    if todo:
        render(todo, manifest)
        os.makedirs(OUTDIR, exist_ok=True)
        json.dump(manifest, open(MANIFEST, "w", encoding="utf-8"), indent=1, sort_keys=True)
    size = sum(os.path.getsize(os.path.join(OUTDIR, f)) for f in os.listdir(OUTDIR)) if os.path.isdir(OUTDIR) else 0
    print("square_cards: %d drawn, %d in total, folder %.1f MB" % (len(todo), len(specs), size / 1e6))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
