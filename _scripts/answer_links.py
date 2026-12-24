#!/usr/bin/env python3
"""Map every Dxtective answer to the fact sheet that explains it.

24 Dec 2026 (owner): a solved case told you the diagnosis and nothing else. Most of those
diagnoses already have a fact sheet on this site, so the answer card now offers it. This
writes the map; shell.js reads it and draws the link.

Matching is by name, not by slug, because the two rarely agree: "Community-acquired
pneumonia" lives at /pneumonia/, "Gastro-oesophageal reflux disease (GORD)" at /reflux/,
"Cystitis (bladder infection)" at /uti/. Apostrophes are stripped rather than turned into
spaces, which is what hid /bells-palsy/ and /cushings-syndrome/ on the first pass.

ALIAS holds the ones no rule will ever get. Add to it rather than loosening the matching:
a wrong fact sheet under a diagnosis is worse than none.

    python3 _scripts/answer_links.py            # write the map
    python3 _scripts/answer_links.py --missing  # list answers with no fact sheet
"""

import io
import os
import re
import sys
import json
import glob
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAMES = os.path.join(ROOT, "assets", "games.js")
BEGIN, END = "/* SHEETS:BEGIN */", "/* SHEETS:END */"

# answer -> the page that explains it, where no rule can work it out
ALIAS = {
    # the porphyria page covers the acute and the skin types; separate sheets would be thin
    "Acute intermittent porphyria": "/porphyria/",
    "Erythropoietic protoporphyria": "/porphyria/",
    "Nipah virus encephalitis": "/nipah-virus/",
    "Community-acquired pneumonia": "/pneumonia/",
    "Gastro-oesophageal reflux disease (GORD)": "/reflux/",
    "Cystitis (bladder infection)": "/uti/",
    "Sepsis from a urine infection (urosepsis)": "/sepsis/",
    "Atopic eczema (atopic dermatitis)": "/eczema/",
    "Hereditary haemochromatosis": "/haemochromatosis/",
    "Carpal tunnel syndrome": "/carpal-tunnel/",
    "Obstructive sleep apnoea": "/sleep-apnoea/",
    "Pulmonary tuberculosis": "/tuberculosis/",
    "Scrofula (tuberculous cervical lymphadenitis)": "/tuberculosis/",
    "Systemic lupus erythematosus (SLE)": "/lupus/",
    "Vitamin B12 deficiency (metformin-related)": "/b12/",
    "Kidney stone (renal colic)": "/kidney-stones/",
    "Migraine with aura": "/migraine/",
    "Strep throat (streptococcal tonsillitis)": "/sore-throat/",
    "Ringworm (tinea corporis)": "/tinea/",
    "Hypermobile Ehlers-Danlos syndrome (hEDS)": "/ehlers-danlos-syndrome/",
    "Norovirus gastroenteritis": "/norovirus/",
    "Osteomyelitis of the foot (diabetic foot infection)": "/diabetic-foot-infection/",
}

# leading words that qualify a diagnosis without changing which sheet explains it
QUALIFIER = r"^(acute|chronic|community[- ]acquired|hereditary|atopic|exertional|primary|secondary|adult|paediatric|pediatric|idiopathic|benign|infantile|systemic)\s+"


def norm(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.replace("'", "").replace("\u2019", "")      # Bell's -> bells, not bell s
    s = re.sub(r"\s*\([^)]*\)", " ", s.lower())
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def page_names():
    """Every real page, keyed by its normalised title and by its slug."""
    out = {}
    idx = os.path.join(ROOT, "data", "search-index.json")
    if os.path.exists(idx):
        for e in json.load(io.open(idx, encoding="utf-8")):
            url, title = e[0], e[1]
            if url.startswith("/") and url.count("/") == 2:
                out.setdefault(norm(title.split(":")[0].split("|")[0]), url)
                out.setdefault(norm(url.strip("/")), url)
    for d in sorted(os.listdir(ROOT)):
        if os.path.isfile(os.path.join(ROOT, d, "index.html")):
            out.setdefault(norm(d), "/" + d + "/")
    # A page's SEO title is cut at the colon, so /cpvt/ was only ever known as "CPVT"
    # and never as catecholaminergic polymorphic ventricular tachycardia. MW_FACTS holds
    # the full subject each page claims, so key on that too.
    js = os.path.join(ROOT, "assets", "site.js")
    if os.path.exists(js):
        t = io.open(js, encoding="utf-8").read()
        m = re.search(r"window\.MW_FACTS\s*=\s*(\{.*?\});?\s*$", t, re.S | re.M)
        if m:
            for url, v in json.loads(m.group(1)).items():
                if v.get("t") and os.path.isfile(os.path.join(ROOT, url.strip("/"), "index.html")):
                    out.setdefault(norm(v["t"]), url)
    return out


def answers():
    seen = set()
    for f in sorted(glob.glob(os.path.join(ROOT, "cases", "*.json"))):
        d = json.load(io.open(f, encoding="utf-8"))
        d = d if isinstance(d, list) else sum([v for v in d.values() if isinstance(v, list)], [])
        for x in d:
            if isinstance(x, dict) and isinstance(x.get("answer"), str) and x["answer"].strip():
                seen.add(x["answer"].strip())
    return sorted(seen)


def resolve(a, pages):
    if a in ALIAS:
        return ALIAS[a] if os.path.isfile(os.path.join(ROOT, ALIAS[a].strip("/"), "index.html")) else None
    base = re.sub(r"\s*\([^)]*\)", "", a).strip()
    inner = re.search(r"\(([^)]*)\)", a)
    tries = [a, base, inner.group(1) if inner else "", re.sub(QUALIFIER, "", base, flags=re.I)]
    for t in tries:
        n = norm(t)
        if n and n in pages:
            return pages[n]
    return None


def main():
    pages, hit, miss = page_names(), {}, []
    for a in answers():
        got = resolve(a, pages)
        if got:
            hit[a] = got
        else:
            miss.append(a)

    if "--missing" in sys.argv:
        print("\n".join(miss))
        print("\n%d of %d answers have no fact sheet." % (len(miss), len(hit) + len(miss)))
        return

    s = io.open(GAMES, encoding="utf-8").read()
    block = BEGIN + "\n  window.MW_SHEET = " + json.dumps(hit, sort_keys=True, ensure_ascii=False) + ";\n  " + END
    if BEGIN not in s or END not in s:
        raise SystemExit("answer_links.py: SHEETS markers missing from assets/games.js")
    s = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END), lambda _: block, s, flags=re.S)
    io.open(GAMES, "w", encoding="utf-8").write(s)
    print("answer -> fact sheet: %d linked, %d with no sheet" % (len(hit), len(miss)))


if __name__ == "__main__":
    main()
