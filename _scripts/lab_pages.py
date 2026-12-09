#!/usr/bin/env python3
"""Labs games inside the normal site shell (26 Nov 2026).
Source game code lives in _scripts/lab_src/<slug>.html (style + markup + script, standalone).
This wraps it in the Nomulous-style page: header, mascot intro, footer, noindex.
Run: python3 _scripts/lab_pages.py"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
TPL = open(ROOT + "nomulous/index.html", encoding="utf-8").read().replace("../assets/", "/assets/")
VARS = ("#lb-game{--true:#0F6B4F;--false:#A3302A;--gold:#F2B544;--dot:#F2B544;--plum:#7A2E5C;--teal:#0F5C4A;--on:#fff;--bad:#B3261E;"
        "--display:var(--title,Georgia,serif);--paper:var(--card)}\n")
def scope(css):
    """Prefix every selector with #lb-game so game classes (.card, .bar, .end...) never clash with the site CSS."""
    out, i = [], 0
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    while i < len(css):
        j = css.find("{", i)
        if j < 0: break
        sel = css[i:j].strip()
        if sel.startswith("@media") or sel.startswith("@supports"):
            depth, k = 1, j + 1
            while depth and k < len(css):
                depth += {"{": 1, "}": -1}.get(css[k], 0); k += 1
            out.append(sel + "{" + scope(css[j + 1:k - 1]) + "}"); i = k; continue
        if sel.startswith("@"):
            depth, k = 1, j + 1
            while depth and k < len(css):
                depth += {"{": 1, "}": -1}.get(css[k], 0); k += 1
            out.append(css[i:k]); i = k; continue
        k = css.find("}", j)
        out.append(",".join("#lb-game " + x.strip() for x in sel.split(",") if x.strip()) + css[j:k + 1]); i = k + 1
    return VARS + "\n".join(out) if not css.startswith("#lb") else "\n".join(out)
GAMES = [
 dict(slug="bunkemia", title="Bunkemia: Myth or Medicine?", desc="Five clinical claims, ten seconds each: myth or medicine? A Malady Wise Labs beta game, judged on the trial evidence.",
      a="#3E5C76", b="#22384D", kick="🧪 Labs beta · Myth or medicine?", h1="Bunkemia",
      lede="Five clinical claims. Ten seconds each. True or bunk? Every answer shows the trial evidence.",
      masc="Ivo the sceptical owl, who wants to see the evidence", small="<i>Ivo trusts randomised trials, not vibes.</i>", path="lab/bunkemia/"),
 dict(slug="gaslitis", title="Gaslitis: Dismiss the Patient, See What You Missed", desc="A role-reversal teaching game: play the dismissive doctor, then see the diagnosis you missed and who usually hears those lines.",
      a="#7A2E5C", b="#4A1A38", kick="🧪 Labs beta · Role reversal", h1="Gaslitis",
      lede="You\u2019re the doctor, and the aim is to do as much damage as you can. One patient a day, five rounds, four things you could say each time. At the end you find out what was actually wrong with them.",
      tag="First of all, maximise harm.",
      extra=('<div class="modes" role="group" aria-label="Difficulty">'
             '<button type="button" data-m="easy">Easy</button>'
             '<button type="button" data-m="medium" aria-pressed="true">Medium</button>'
             '<button type="button" data-m="hard">Hard</button>'
             '<button type="button" data-m="einstein">Einstein</button></div>'),
      after=('<div class="mg-warn"><b>\u26a0 Warning: satire</b>'
             '<p>The role is the wrong way round on purpose. You play the doctor doing the harm, because these shortcuts are easier to recognise from the inside than from a lecture. Doing well here means doing badly by the patient.</p>'
             '<p>A teaching game, not a guide. Not medical advice, not legal advice. The patients are invented. The lines are drawn from what patients report being told, and from published work on bias and diagnostic error, cited on every case.</p>'
             '<p>If any of it is close to something that happened to you, that is because it happens often. In Australia you can raise it with the health complaints body in your state, or with Ahpra.</p></div>'),
      masc="Flick the gas lamp, who knows exactly what gaslighting looks like", small="<i>Every line in this game is something real patients report being told. The harder the mode, the more of them sound like good medicine.</i>", path="lab/gaslitis-r8q/"),
]
INTRO_CSS = (".mg-intro .mg-tag{display:block;background:none;border:0;padding:0;margin:0 auto 12px;text-align:center;font:700 15px Poppins,system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#fff;opacity:.92}"
 ".mg-warn{margin:14px auto 0;max-width:520px;border:2px solid var(--mg-hi,#FFE08A);border-radius:16px;padding:14px 16px;text-align:left;background:rgba(0,0,0,.18)}"
 ".mg-warn b{display:block;font:800 15px Poppins,system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;margin-bottom:6px;color:var(--mg-hi,#FFE08A)}"
 ".mg-warn p{margin:0 0 8px;font-size:14px;line-height:1.55}.mg-warn p:last-child{margin:0}"
 ".modes{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:14px auto 0;max-width:420px}"
 ".modes button{flex:1 1 calc(50% - 8px);min-width:120px;min-height:44px;padding:10px 14px;border-radius:999px;border:1.5px solid rgba(255,255,255,.35);background:rgba(255,255,255,.08);color:#fff;font:700 15px Poppins,system-ui,sans-serif;cursor:pointer}"
 ".modes button[aria-pressed=\"true\"]{background:var(--mg-hi,#FFE08A);border-color:var(--mg-hi,#FFE08A);color:#2A1220}")
VOTE_CSS = (".lb-vote{margin:18px auto 0;max-width:520px;text-align:center;padding:14px;border:1.5px solid var(--line);border-radius:14px;background:var(--card)}"
            ".lb-vote b{display:block;font-size:16px}.lb-vote span{display:block;font-size:13px;color:var(--muted);margin:2px 0 10px}"
            ".lb-vote div{display:flex;gap:8px;justify-content:center}.lb-vote button{border:1.5px solid var(--line);background:var(--bg);color:var(--ink);border-radius:999px;padding:9px 16px;font:600 14px Poppins,system-ui,sans-serif;cursor:pointer}"
            ".lb-vote button.on{border-color:var(--brand,#4A3480);background:color-mix(in srgb,var(--brand,#4A3480) 14%,transparent)}")
# Thumbs poll (27 Nov 2026): counted as GoatCounter events labs-vote/<game>/up|down; one vote per browser, can change it.
VOTE_JS = ('(function(){var k="mw-labvote-%s",box=document.getElementById("lb-vote");if(!box)return;var v=null;try{v=localStorage.getItem(k)}catch(e){}'
           'function show(){box.querySelectorAll("button").forEach(function(b){b.classList.toggle("on",b.getAttribute("data-v")===v)});if(v)box.querySelector("span").textContent="Thanks. Vote counted.";}'
           'box.querySelectorAll("button").forEach(function(b){b.onclick=function(){v=b.getAttribute("data-v");try{localStorage.setItem(k,v)}catch(e){}'
           'if(window.MW_track)MW_track("labs-vote/"+k.slice(11)+"/"+v,"Labs vote "+k.slice(11)+" "+v);show();}});show();})();\n')
# 10 Dec 2026 (owner): a full run rebuilt every game from source, which quietly reverted a game whose live page
# had been edited directly. Pass slugs to rebuild only those: python3 _scripts/lab_pages.py gaslitis
import sys
only = [a for a in sys.argv[1:] if not a.startswith("-")]
for G in GAMES:
    if only and G["slug"] not in only: continue
    src = open(ROOT + "_scripts/lab_src/" + G["slug"] + ".html", encoding="utf-8").read()
    css = "\n".join(re.findall(r"<style>(.*?)</style>", src, re.S))
    css = scope(css)
    js = "\n".join(re.findall(r"<script>(.*?)</script>", src, re.S))
    # 10 Dec 2026 (owner): was anchored on <div id="app">, which silently dropped any markup above it
    # (Gaslitis has its own heading and tagline there). Take everything between the styles and the script.
    body = src[src.rindex("</style>") + 8:src.index("<script>")].strip()
    h = TPL
    h = re.sub(r'<link rel="canonical"[^>]*>', '<link rel="canonical" href="https://maladywise.com/%s">' % G["path"], h)
    h = re.sub(r'<meta name="robots"[^>]*>', '<meta name="robots" content="noindex,nofollow">', h)
    h = re.sub(r"<title>.*?</title>", "<title>%s | Malady Wise</title>" % G["title"], h)
    h = re.sub(r'<meta name="description"[^>]*>', '<meta name="description" content="%s">' % G["desc"], h)
    h = re.sub(r'<script type="application/ld\+json" id="mw-breadcrumb-ld">.*?</script>\n?', "", h, flags=re.S)
    h = re.sub(r"<style>:root\{--mg-a.*?</style>", "<style>:root{--mg-a:%s;--mg-b:%s;--mg-hi:#FFE08A}\n%s\n%s</style>" % (G["a"], G["b"], css, VOTE_CSS + INTRO_CSS), h, count=1, flags=re.S)
    h = re.sub(r'<style>\.nm-rv.*?</style>\n?', "", h, flags=re.S)
    h = re.sub(r'<meta property="og:[^>]*>\n?|<meta name="twitter:[^>]*>\n?', "", h)
    # share card from key_cards.py (29 Nov 2026), so links show a picture even though the page is noindex
    og = ('<meta property="og:type" content="website"><meta property="og:site_name" content="Malady Wise"><meta property="og:url" content="https://maladywise.com/%s">\n'
          '<meta property="og:title" content="%s | Malady Wise"><meta property="og:description" content="%s">\n'
          '<meta property="og:image" content="https://maladywise.com/assets/og/%s.png?v=1"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">\n'
          '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="https://maladywise.com/assets/og/%s.png?v=1">\n') % (G["path"], G["title"], G["desc"], G["slug"], G["slug"])
    h = h.replace("</title>\n", "</title>\n" + og, 1)
    main = ('<main class="wrap mg-page">\n  <section class="mg-intro" id="lb-intro">\n'
            '    <img class="mg-masc" src="/assets/mascots/%s.svg" alt="%s" width="104" height="104">\n'
            '    <p class="mg-kick">%s</p>\n    <h1>%s</h1>\n'
            + ('    <p class="mg-tag">%s</p>\n' % G["tag"] if G.get("tag") else "")
            + '    <p class="mg-lede">%s</p>\n'
            + ("    " + G["extra"] + "\n" if G.get("extra") else "")
            + '    <button class="big" type="button" id="lb-play">Start</button>\n    <p class="mg-small">%s</p>\n'
            + ("    " + G["after"] + "\n" if G.get("after") else "") + '  </section>\n'
            '  <section class="lb-game" id="lb-game" hidden>\n%s\n  </section>\n'
            '  <section class="lb-vote" id="lb-vote"><b>Keep this game?</b><span>Labs games that get the most thumbs up join the daily puzzles.</span>'
            '<div><button type="button" data-v="up" aria-label="Thumbs up">\U0001F44D Keep it</button><button type="button" data-v="down" aria-label="Thumbs down">\U0001F44E Not for me</button></div></section>\n'
            '  <p class="mg-foot"><a href="/">&larr; Back to the puzzles</a> · <a href="/contact/">Send feedback</a></p>\n'
            ) % (G["slug"], G["masc"], G["kick"], G["h1"], G["lede"], G["small"], body)
    i = h.index('<main class="wrap mg-page">'); j = h.index("  <footer class=\"site\">")
    h = h[:i] + main + h[j:]
    h = re.sub(r'<p class="ft-base"><span class="ft-note">[^<]*</span>', '<p class="ft-base"><span class="ft-note">A Labs beta teaching game. Education only, not advice for an individual patient.</span>', h)
    # drop Nomulous scripts, add this game's script + start wiring
    h = re.sub(r'<script defer src="/assets/mg.js[^"]*"></script>\n<script defer src="signs.js[^"]*"></script>\n<script defer src="facts.js[^"]*"></script>\n<script defer src="nomulous.js[^"]*"></script>\n', "", h)
    start = ('<script>\ndocument.getElementById("lb-play").onclick=function(){document.getElementById("lb-intro").hidden=true;var g=document.getElementById("lb-game");g.hidden=false;'
             'if(window.LB_start)LB_start();g.scrollIntoView({behavior:"smooth",block:"start"});};\n' + VOTE_JS % G["slug"] + js + "\n</script>\n")
    h = h.replace("</body>", start + "</body>")
    open(ROOT + G["path"] + "index.html", "w", encoding="utf-8").write(h)
    print("wrote", G["path"])
