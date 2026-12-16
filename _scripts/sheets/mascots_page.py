# /mascots/: the mascot hub (every mascot, click through), plus one page per mascot at /mascots/<name>/.
# Game mascots come from assets/games.js (MW_MASCOTS); section hosts and topic mascots from data/mascot-cast.json.
# After page() writes each file, _fix() drops the print button and the clinician footer, and adds the big hero.
import json as _j, re as _re, html as _h, os as _os, unicodedata as _ud
_src = open("assets/games.js", encoding="utf-8").read()
_M = _j.loads(_re.search(r"window\.MW_MASCOTS = (\{.*?\});\n", _src, _re.S).group(1))
_C = _j.load(open("data/mascot-cast.json", encoding="utf-8"))["mascots"]
_PF = _j.load(open("data/mascot-profiles.json", encoding="utf-8"))["mascots"]
_SHOP = {}
for _s in _j.load(open("data/shop.json", encoding="utf-8")):   # [category, image, quote, name, Redbubble url]
    for _n in _s[3].replace(" and ", ",").split(","):
        _SHOP.setdefault(_n.strip(), []).append(_s)  # job, home, personality, health quirk
_GAMES = [("dx", "Dxtective", "/dxtective/"), ("wordemic", "Wordemic", "/wordemic/"), ("triviosis", "Triviosis", "/triviosis/"), ("glimpsis", "Glimpsis", "/glimpsis/"),
          ("opacitis", "Opacitis", "/opacitis/"), ("panelysis", "Panelysis", "/panelysis/"), ("comorbix", "Comorbix", "/comorbix/"), ("labelosis", "Anatomegaly", "/anatomegaly/"),
          ("linkase", "Linkase", "/linkase/"), ("zebritis", "Zebritis", "/zebritis/"), ("gridectomy", "Gridectomy", "/gridectomy/"), ("suturix", "Suturix", "/suturix/"),
          ("morphemia", "Morphemia", "/morphemia/"), ("sensitosis", "Sensitosis", "/sensitosis/"), ("sudokrine", "Sudokrine", "/sudokrine/"), ("arrhythmix", "Arrhythmix", "/arrhythmix/"),
          ("cryptogenic", "Cryptoplexy", "/cryptoplexy/"), ("grandrounds", "Grand Rounds", "/grand-rounds/"), ("deepdives", "Deep dives", "/deep-dives/"), ("stackulus", "Stackulus", "/stackulus/"),
          ("mergeon", "Mergeon", "/mergeon/")]
# where each host works (only pages that exist and aren't redirects)
_HOME = {"medicines": "/medicines/", "normie/norm": "/normie/", "gphub": "/doctors/", "gpschool": "/gp-school/", "specialists": "/specialists/",
         "research": "/research/", "exercises": "/exercises/", "layla": "/tiredwise/", "patients": "/patients/", "mentalhealth": "/mental-health/",
         "sleep": "/sleep/", "travel": "/travel/", "basil": "/basil-clover/", "clover": "/basil-clover/"}
_HE = ("Norm", "Percy", "Magnus", "Brix", "Otto", "Hugo", "Basil")
_e = _h.escape
def _slug(n): return _re.sub(r"[^a-z0-9]+", "-", _ud.normalize("NFKD", n).encode("ascii", "ignore").decode().lower()).strip("-")
def _live(href):
    if not href: return None
    f = _os.path.join(href.strip("/"), "index.html")
    return href if _os.path.exists(f) and 'http-equiv="refresh"' not in open(f, encoding="utf-8").read(3000) else None

# one list of every mascot: (img key, name, role, href, what, vibe, story, cheer, kind)
ALL = []
for k, g, href in _GAMES:
    m = _M.get(k)
    if m: ALL.append((k, m["name"], g + " mascot", _live(href), m.get("what", ""), m.get("vibe", ""), m.get("story", ""), m.get("cheer") or [], "game"))
for k, v in _C.items():
    ALL.append((k, v["name"], v["role"], _live(_HOME.get(k)), v["animal"], v["vibe"], v["story"], [], "cat" if v.get("cat") else "host"))
_seen = {}
for i, a in enumerate(ALL):
    s = _slug(a[1]); s = s if s not in _seen else s + "-" + _slug(a[2]).split("-")[0]
    _seen[s] = 1; ALL[i] = a + (s,)

def _fix(url, hero):
    f = url.strip("/") + "/index.html"
    if not _os.path.exists(f): return
    s = open(f, encoding="utf-8").read()
    s = _re.sub(r'<div class="fs-top">.*?</div>\n', "", s, count=1)
    s = _re.sub(r'<p class="meta"><em>Updated ([^.]+)\. For health professionals\.[^<]*</em></p>', r'<p class="meta">Updated \1.</p>', s)
    if hero: s = _re.sub(r"<h1>(.*?)</h1>", hero, s, count=1)
    open(f, "w", encoding="utf-8").write(s)

_CSS = ('<style>.mcg{list-style:none!important;margin:12px 0 24px!important;padding:0!important;display:grid;gap:12px;grid-template-columns:repeat(auto-fill,minmax(150px,1fr))}'
        '.mcg li{margin:0!important}.mcg a{display:flex;flex-direction:column;align-items:center;text-align:center;gap:4px;background:var(--card,#fff);border:1px solid var(--line,#E7E0F2);border-radius:16px;padding:14px 10px;text-decoration:none;color:var(--ink);height:100%;box-sizing:border-box;transition:border-color .15s,transform .15s}'
        '.mcg a:hover,.mcg a:focus-visible{border-color:var(--brand,#4A3480);transform:translateY(-2px)}.mcg img{width:84px;height:84px}.mcg b{font-size:17px}.mcg span{font-size:12.5px;color:var(--muted,#5C4E7E);line-height:1.35}'
        '.mcg i{font-style:normal;font-size:11px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--brand,#4A3480)}</style>\n')
def _tile(a):
    k, name, role, href, what, vibe, story, cheer, kind, slug = a
    return ('<li><a href="/mascots/%s/"><img src="/assets/mascots/%s.svg" alt="" width="84" height="84" loading="lazy"><b>%s</b><i>%s</i><span>%s</span></a></li>'
            % (slug, k, _e(name), _e(role), _e(what[:1].upper() + what[1:])))
games = [a for a in ALL if a[8] == "game"]; hosts = [a for a in ALL if a[8] == "host"]; cats = [a for a in ALL if a[8] == "cat"]

# 5 Dec 2026: 51 pages of about 200 words each were the thinnest cluster on the site and nobody searches
# for them, so every mascot now lives in one page as an anchored card. The old URLs redirect to the anchor.
_PZ = [("happy", "Happy"), ("celebrate", "Celebrating"), ("wink", "Wink"), ("surprised", "Surprised"),
       ("thinking", "Thinking"), ("sad", "Sad"), ("angry", "Cross"), ("frustrated", "Frustrated")]
_HE2 = _HE

def _card(a):
    k, name, role, href, what, vibe, story, cheer, kind, slug = a
    he = name in _HE2
    pr, pv = ("he", "his") if he else ("she", "her")
    pf = _PF.get(name)
    facts = ""
    if pf:
        rows = [("Job", "job"), ("From", "from"), ("Personality", "style"), ("Health quirk", "health")]
        facts = ('<dl class="mz-facts">' + "".join('<div><dt>%s</dt><dd>%s</dd></div>' % (lab, _e(pf[key])) for lab, key in rows if pf.get(key))
                 + ('<div><dt>Medical condition</dt><dd>%s</dd></div>' % (_e(pf["condition"]) + (' <a href="%s">Read more</a>' % pf["condition_url"] if pf.get("condition_url") else "")) if pf.get("condition") else "")
                 + "</dl>")
    sents = _re.split(r"(?<=[.!?])\s+", story)
    paras = [" ".join(sents[j:j + 3]) for j in range(0, len(sents), 3)] if story else []
    vid = (('<video controls playsinline preload="none" poster="/assets/video/mascots/%s.jpg" width="320" height="568">'
            '<source src="/assets/video/mascots/%s.mp4" type="video/mp4"></video>') % (slug, slug)) if _os.path.exists("assets/video/mascots/%s.mp4" % slug) else ""
    cheers = (('<p class="mz-ck">What %s says when you win</p><ul class="mz-cheer">' % pr) + "".join("<li>\u201c%s\u201d</li>" % _e(c) for c in cheer[:4]) + "</ul>") if cheer else ""
    moods = ('<p class="mz-ck">Moods</p><ul class="mz-moods">' + "".join(
        '<li><img src="/assets/mascots/poses/%s-%s.svg" alt="%s looking %s" width="64" height="64" loading="lazy"><span>%s</span></li>' % (k, pz, _e(name), lab.lower(), lab)
        for pz, lab in _PZ if _os.path.exists("assets/mascots/poses/%s-%s.svg" % (k, pz))) + "</ul>")
    inner = facts + "".join("<p>%s</p>" % _e(x) for x in paras) + cheers + moods + vid
    link = (' <a class="mz-go" href="%s">Play %s</a>' % (href, _e(role.replace(" mascot", "")))) if href else ""
    return ('<section class="mz-card" id="%s">\n<div class="mz-hd"><img src="/assets/mascots/%s.svg" alt="%s, %s" width="96" height="96" loading="lazy">'
            '<div><h3>%s</h3><p class="mz-role">%s</p><p class="mz-vibe">%s</p>%s</div></div>\n'
            '<details class="mz-more"><summary>%s\u2019s story</summary>%s</details>\n</section>\n'
            % (slug, k, _e(name), _e(what), _e(name), _e(role), _e(vibe), link, _e(name), inner))

def _sec(title, intro, items):
    return "<h2>%s</h2>\n%s<div class=\"mz-grid\">%s</div>\n" % (_e(title), ("<p>%s</p>\n" % intro) if intro else "", "".join(_card(a) for a in items))

_MCSS = ('<style>.mz-grid{display:grid;gap:14px;margin:12px 0 26px}'
         '.mz-card{background:var(--card,#fff);border:1px solid var(--line,#E7E0F2);border-radius:16px;padding:12px 14px;scroll-margin-top:96px}'
         '.mz-hd{display:flex;gap:14px;align-items:flex-start}.mz-hd img{flex:none;width:96px;height:96px}'
         '.mz-hd h3{margin:0;font-size:21px}.mz-role{margin:1px 0 0;font-size:11px;font-weight:600;letter-spacing:.09em;text-transform:uppercase;color:var(--brand,#4A3480)}'
         '.mz-vibe{margin:5px 0 0;font-size:15px}.mz-go{display:inline-flex;align-items:center;min-height:44px;margin-bottom:-8px;font-weight:600;font-size:14px}'
         '.mz-more{margin-top:0}.mz-card .mz-more{margin-bottom:-12px}.mz-more summary{cursor:pointer;font-weight:600;color:var(--brand,#4A3480);font-size:14px}'
         '.mz-more p{font-size:15px;line-height:1.6}.mz-ck{font-size:11px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--muted,#6B5A93);margin:14px 0 4px}'
         '.mz-facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:8px;margin:10px 0 12px}'
         '.mz-facts div{background:var(--bg,#FAF7F2);border-radius:11px;padding:8px 10px}.mz-facts dt{font-size:10.5px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--brand,#4A3480)}'
         '.mz-facts dd{margin:2px 0 0;font-size:14.5px;line-height:1.4}'
         '.mz-cheer{list-style:none!important;padding:0!important;display:grid;gap:6px;margin:0 0 4px!important}.mz-cheer li{margin:0!important;background:var(--bg,#FAF7F2);border-radius:10px;padding:7px 10px;font-style:italic;font-size:14px}'
         '.mz-moods{list-style:none!important;padding:0!important;margin:4px 0 10px!important;display:grid;gap:6px;grid-template-columns:repeat(auto-fill,minmax(74px,1fr))}'
         '.mz-moods li{margin:0!important;text-align:center;font-size:11.5px;color:var(--muted,#6B5A93)}.mz-moods img{display:block;margin:0 auto}'
         '.mz-more video{display:block;margin:8px auto 0;width:min(100%,320px);height:auto;border-radius:14px;background:#1B1430}'
         '.mz-jump{list-style:none!important;padding:0!important;display:flex;flex-wrap:wrap;gap:7px;margin:0 0 18px!important}.mz-jump li{margin:0!important}'
         '.mz-jump a{display:inline-flex;align-items:center;min-height:44px;min-width:44px;justify-content:center;box-sizing:border-box;background:var(--card,#fff);border:1px solid var(--line,#E7E0F2);border-radius:999px;padding:5px 11px;text-decoration:none;font-size:13.5px}'
         '@media(max-width:520px){.mz-hd img{width:76px;height:76px}.mz-hd h3{font-size:19px}}</style>\n')

body = ('<p class="lede">Every Malady Wise puzzle has a mascot, and every part of the site has a host. Open a card to read her story.</p>\n'
        '<p class="sass">All characters are fictional. Any resemblance to your registrar is a coincidence.</p>\n'
        '<ul class="mz-jump">' + "".join('<li><a href="#%s">%s</a></li>' % (a[9], _e(a[1])) for a in ALL) + "</ul>\n"
        + _sec("Game mascots", "", games)
        + _sec("Hosts and topic mascots", "They look after hubs, sections and health topics.", hosts)
        + _sec("Basil and Clover", 'The two real cats who started it all, drawn as cartoons. They star in the <a href="/basil-clover/">Basil + Clover</a> arcade game and most of the <a href="/shop/">stickers</a>.', cats)
        + _MCSS)
page("/mascots/", "Meet the Malady Wise Mascots: Back Stories and Win Lines",
     "Meet the mascots behind every Malady Wise puzzle and section: Dex the fox detective, Lumo the see-through jellyfish, Pippa the elephant and the rest, each with a back story.",
     "Meet the mascots", "Malady Wise mascots", "About", [("Malady Wise", "/"), ("Mascots", "/mascots/")], body, [], [],
     [("All puzzles", "/medical-games/"), ("Stickers", "/shop/"), ("About", "/about/")], audience="Patient", about_type="WebPage")
_fix("/mascots/", None)

_STUB = ('<!doctype html><html lang="en-AU"><head><meta charset="utf-8"><title>Moved | Malady Wise</title>'
         '<meta name="robots" content="noindex"><meta name="description" content="This page has moved. You are being redirected to its new address on Malady Wise.">'
         '<link rel="canonical" href="https://maladywise.com/mascots/#%s">'
         '<meta http-equiv="refresh" content="0;url=/mascots/#%s"></head>'
         '<body><h1>This page has moved</h1><p>Continue to <a href="/mascots/#%s">%s on the mascots page</a>.</p></body></html>\n')
for a in ALL:
    d = "mascots/" + a[9]
    _os.makedirs(d, exist_ok=True)
    open(d + "/index.html", "w", encoding="utf-8").write(_STUB % (a[9], a[9], a[9], _e(a[1])))
print("mascots: 1 page with %d cards, %d redirects" % (len(ALL), len(ALL)))
