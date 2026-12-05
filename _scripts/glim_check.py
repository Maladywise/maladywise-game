#!/usr/bin/env python3
"""Check candidate Commons file names in bulk (one API call per 40) and report
which exist, how big they are and under what licence. Search is heavily rate
limited; direct title lookup is not, so this is the fast way to pick images.

  python3 _scripts/glim_check.py "Lichen planus.jpg" "Keloid.jpg" ...
  python3 _scripts/glim_check.py -f candidates.txt
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from glim_find import api, strip, OK, BAD  # noqa: E402


def check(names):
    rows = []
    for i in range(0, len(names), 40):
        chunk = names[i:i + 40]
        j = api({"action": "query", "titles": "|".join("File:" + n for n in chunk),
                 "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": "1200"})
        for p in (j.get("query", {}).get("pages") or []):
            name = p["title"].split("File:")[-1]
            if p.get("missing") or not p.get("imageinfo"):
                rows.append((name, "MISSING", "", ""))
                continue
            ii = p["imageinfo"][0]
            m = ii.get("extmetadata", {})
            lic = strip(m.get("LicenseShortName", {}).get("value")) or "?"
            ok = bool(OK.match(lic)) and not BAD.search(json.dumps(m)[:4000]) and ii.get("width", 0) >= 640
            rows.append((name, "OK" if ok else "NO", lic,
                         "%sx%s  %s" % (ii.get("width"), ii.get("height"),
                                        strip(m.get("ImageDescription", {}).get("value"))[:70])))
    return rows


if __name__ == "__main__":
    a = sys.argv[1:]
    names = open(a[1], encoding="utf-8").read().split("\n") if a[:1] == ["-f"] else a
    names = [n.strip() for n in names if n.strip()]
    for name, st, lic, info in check(names):
        print("%-3s %-54s %-16s %s" % (st if st != "OK" else "ok", name[:54], lic[:16], info))


def cat(name, n=12):
    """Files in a Commons category (not rate limited the way search is)."""
    j = api({"action": "query", "generator": "categorymembers", "gcmtitle": "Category:" + name,
             "gcmtype": "file", "gcmlimit": str(n), "prop": "imageinfo",
             "iiprop": "url|size|extmetadata", "iiurlwidth": "1200"})
    out = []
    for p in (j.get("query", {}).get("pages") or []):
        ii = (p.get("imageinfo") or [{}])[0]
        m = ii.get("extmetadata", {})
        lic = strip(m.get("LicenseShortName", {}).get("value")) or "?"
        if not OK.match(lic) or BAD.search(json.dumps(m)[:4000]) or ii.get("width", 0) < 640:
            continue
        out.append((p["title"].split("File:")[-1], lic, "%sx%s" % (ii.get("width"), ii.get("height")),
                    strip(m.get("ImageDescription", {}).get("value"))[:70]))
    return out
