#!/usr/bin/env python3
"""Search the CDC Public Health Image Library (PHIL) for Glimpsis candidates.

  python3 _scripts/phil_find.py "dermatitis herpetiformis" "raynaud" ...

PHIL is the DEFAULT source for Glimpsis images (5 Dec 2026, owner): everything in
it is public domain, the credit line is simple, and wwwn.cdc.gov is not rate
limited, unlike Commons, which 429s this machine on most requests. Commons is now
the fallback for signs PHIL does not cover, which is most of general dermatology
and ophthalmology: PHIL is strongest on infectious disease.

Prints the candidate IDs with their descriptions, skipping images already used in
glimpsis/puzzles. Nothing is downloaded: use phil_fetch.py for that.
"""
import re, html, json, glob, os, sys, urllib.parse, urllib.request, http.cookiejar

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "MaladyWiseBot/1.0 (https://www.maladywise.com; maladywise@gmail.com)"
SEARCH = "https://wwwn.cdc.gov/phil/QuickSearch.aspx"
DETAIL = "https://wwwn.cdc.gov/phil/Details.aspx?pid=%s"
IMG_TIF = "https://wwwn.cdc.gov/phil/PHIL_Images/%s/%s.tif"
IMG_LOW = "https://wwwn.cdc.gov/phil/PHIL_Images/%s/%s_lores.jpg"


def used():
    """PHIL ids already used in a Glimpsis puzzle, so we never repeat an image."""
    s = set()
    for f in glob.glob(os.path.join(ROOT, "glimpsis", "puzzles", "**", "*.json"), recursive=True):
        try:
            d = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        for x in (d if isinstance(d, list) else []):
            pg = (x.get("img") or {}).get("page", "") if isinstance(x, dict) else ""
            m = re.search(r"pid=(\d+)", pg or "")
            if m:
                s.add(m.group(1))
    return s


def _opener():
    cj = http.cookiejar.CookieJar()
    op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
    op.addheaders = [("User-Agent", UA)]
    return op


def search(term, photos_only=True):
    """QuickSearch is an ASP.NET postback, so read the form, then post it back."""
    op = _opener()
    s = op.open(SEARCH, timeout=40).read().decode("utf-8", "ignore")

    def f(n):
        m = re.search(r'name="%s"[^>]*value="([^"]*)"' % re.escape(n), s)
        return html.unescape(m.group(1)) if m else ""
    data = {"__VIEWSTATE": f("__VIEWSTATE"), "__VIEWSTATEGENERATOR": f("__VIEWSTATEGENERATOR"),
            "__EVENTVALIDATION": f("__EVENTVALIDATION"),
            "ctl00$contentArea2$ucQuickSearch$txtQuickKeywords": term,
            "ctl00$contentArea2$ucQuickSearch$bntSearch": "Search"}
    if photos_only:
        data["ctl00$contentArea2$ucQuickSearch$chkTypes$chkTypes_0"] = "Photo"
    req = urllib.request.Request(SEARCH, urllib.parse.urlencode(data).encode(),
                                 {"User-Agent": UA, "Content-Type": "application/x-www-form-urlencoded"})
    out = op.open(req, timeout=60).read().decode("utf-8", "ignore")
    return sorted(set(re.findall(r"Details\.aspx\?pid=(\d+)", out)), key=int)


def details(pid):
    """Title, description and credit, read from the PHIL details page itself."""
    op = _opener()
    s = op.open(DETAIL % pid, timeout=40).read().decode("utf-8", "ignore")
    out = {"pid": str(pid), "page": DETAIL % pid, "licence": "Public domain",
           "source": "CDC Public Health Image Library", "licence_url": ""}
    for k, lbl in (("desc", "Desc"), ("author", "Contprov"), ("date", "CretDt")):
        m = re.search(r'<span[^>]*id="[^"]*lbl%s"[^>]*>(.*?)</span>' % lbl, s, re.S)
        out[k] = re.sub(r"<[^>]+>", "", html.unescape(m.group(1))).strip() if m else ""
    out["author"] = out["author"] or "CDC"
    return out


def main(terms):
    skip = used()
    for t in terms:
        try:
            pids = search(t)
        except Exception as e:
            print("\n== %s\n   SEARCH FAILED: %s" % (t, e))
            continue
        fresh = [p for p in pids if p not in skip]
        print("\n== %s  (%d photos, %d unused)" % (t, len(pids), len(fresh)))
        for p in fresh[:8]:
            try:
                d = details(p)
            except Exception as e:
                print("   %-7s detail failed: %s" % (p, e))
                continue
            print("   %-7s %s" % (p, (d["desc"] or "")[:150]))
            print("           credit: %s" % (d["author"] or "CDC")[:90])
        if not pids:
            print("   nothing in PHIL — fall back to Commons (glim_find.py)")


if __name__ == "__main__":
    main(sys.argv[1:])
