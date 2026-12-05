#!/usr/bin/env python3
"""Find Wikimedia Commons image candidates for Glimpsis, with the licence read from the API.

  python3 _scripts/glim_find.py "erythema multiforme" "pterygium" ...

Prints, per search term, the files whose licence is one Glimpsis accepts
(public domain, CC0, CC BY or CC BY-SA), skipping anything already used in
glimpsis/puzzles. Nothing is downloaded: use glim_fetch.py for that."""
import json, re, sys, glob, os, time, random, urllib.parse, urllib.request, urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = "https://commons.wikimedia.org/w/api.php"
UA = "MaladyWiseBot/1.0 (https://www.maladywise.com; maladywise@gmail.com)"
OK = re.compile(r"^(Public domain|PD.*|CC0.*|CC BY(-SA)? [1-4]\.0.*|CC BY(-SA)? 2\.[05].*)$", re.I)
BAD = re.compile(r"dermnet|radiopaedia", re.I)


def used():
    s = set()
    for f in glob.glob(os.path.join(ROOT, "glimpsis", "puzzles", "**", "*.json"), recursive=True):
        for x in json.load(open(f, encoding="utf-8")):
            if isinstance(x, dict) and "img" in x:
                pg = x["img"].get("page", "")
                s.add(urllib.parse.unquote(pg.split("File:")[-1]).replace("_", " "))
    return s


_last = [0.0]


def api(params, tries=40):
    """Commons answers 429 often from a shared cloud IP, but its Retry-After is
    only a few seconds: honour it and keep trying rather than backing off for
    minutes."""
    params = dict(params, format="json", formatversion="2")
    url = API + "?" + urllib.parse.urlencode(params)
    for i in range(tries):
        gap = 1.5 + random.random() - (time.time() - _last[0])
        if gap > 0:
            time.sleep(gap)
        _last[0] = time.time()
        try:
            r = urllib.request.Request(url, headers={"User-Agent": UA})
            return json.load(urllib.request.urlopen(r, timeout=40))
        except urllib.error.HTTPError as e:
            if e.code != 429 or i == tries - 1:
                raise
            try:
                wait = float(e.headers.get("Retry-After") or 5)
            except ValueError:
                wait = 5
            time.sleep(min(max(wait, 2), 30) + random.random() * 2)
    raise RuntimeError("unreachable")


def strip(h):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h or "")).strip()


def find(term, n=8):
    j = api({"action": "query", "generator": "search", "gsrsearch": "filetype:bitmap " + term,
             "gsrnamespace": "6", "gsrlimit": str(n * 3), "prop": "imageinfo",
             "iiprop": "url|size|extmetadata", "iiurlwidth": "1200"})
    out = []
    for p in (j.get("query", {}).get("pages") or []):
        ii = (p.get("imageinfo") or [{}])[0]
        m = ii.get("extmetadata", {})
        lic = strip(m.get("LicenseShortName", {}).get("value"))
        name = p["title"].split("File:")[-1]
        if not OK.match(lic or "") or BAD.search(json.dumps(m)[:4000]):
            continue
        if ii.get("width", 0) < 640:
            continue
        out.append({
            "file": name,
            "page": "https://commons.wikimedia.org/wiki/" + p["title"].replace(" ", "_"),
            "author": strip(m.get("Artist", {}).get("value"))[:80],
            "licence": lic,
            "licence_url": strip(m.get("LicenseUrl", {}).get("value")),
            "thumb": ii.get("thumburl"),
            "px": "%sx%s" % (ii.get("width"), ii.get("height")),
            "desc": strip(m.get("ImageDescription", {}).get("value"))[:140],
        })
        if len(out) >= n:
            break
    return out


if __name__ == "__main__":
    U = used()
    res = {}
    for t in sys.argv[1:]:
        try:
            r = [c for c in find(t) if c["file"].replace("_", " ") not in U]
        except Exception as e:
            print("!!", t, e)
            continue
        res[t] = r
        print("\n==", t)
        for c in r:
            print("   %-58s %-18s %-10s %s" % (c["file"][:58], c["licence"][:18], c["px"], c["desc"][:60]))
    out = "/tmp/claude-0/glim_cands.json"
    old = json.load(open(out)) if os.path.exists(out) else {}
    old.update(res)
    json.dump(old, open(out, "w"), indent=1)
    print("\nsaved /tmp/claude-0/glim_cands.json")
