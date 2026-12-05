#!/usr/bin/env python3
"""Download the chosen Commons images for a Glimpsis month and write the img blocks.

  python3 _scripts/glim_fetch.py <plan.json>

plan.json is a list of {"date", "file", "alt"} (file = the Commons File: name).
For each one this reads the licence, author and licence URL from the Commons API
(never from the plan), downloads the 1200px JPEG to glimpsis/img/<date>.jpg, and
writes /tmp/claude-0/glim_img.json: {date: <img block>} ready to merge into the
month file. Already-downloaded dates are skipped, so it is safe to re-run."""
import json, os, sys, io, time, random, urllib.parse, urllib.request, urllib.error
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "glimpsis", "img")
UA = "MaladyWiseBot/1.0 (https://www.maladywise.com; maladywise@gmail.com)"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from glim_find import api, strip, OK, BAD  # noqa: E402

OUT = "/tmp/claude-0/glim_img.json"


def get(url, tries=40):
    """Same story as the API: 429s are frequent but Retry-After is only seconds.
    Thumbnails are requested at a standard width (1024) so Commons serves a
    cached render rather than rendering one just for us."""
    for i in range(tries):
        try:
            r = urllib.request.Request(url, headers={"User-Agent": UA})
            return urllib.request.urlopen(r, timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code != 429 or i == tries - 1:
                raise
            try:
                wait = float(e.headers.get("Retry-After") or 5)
            except ValueError:
                wait = 5
            time.sleep(min(max(wait, 2), 30) + random.random() * 2)


def main(plan_path):
    """One batched metadata call for every file, then the image downloads.

    Commons rate-limits its API hard, so this asks once for all the licences
    (titles= takes up to 50) and then pulls the pictures from upload.wikimedia.org,
    which is a different, far more generous host."""
    plan = json.load(open(plan_path, encoding="utf-8"))
    done = json.load(open(OUT)) if os.path.exists(OUT) else {}
    todo = [p for p in plan if p["date"] not in done
            or not os.path.exists(os.path.join(IMG, p["date"] + ".jpg"))]
    if not todo:
        print("nothing to do")
        return
    meta = {}
    for i in range(0, len(todo), 40):
        chunk = todo[i:i + 40]
        j = api({"action": "query", "titles": "|".join("File:" + p["file"] for p in chunk),
                 "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": "1024"})
        for pg in (j.get("query", {}).get("pages") or []):
            meta[pg["title"].split("File:")[-1].replace("_", " ")] = pg
    pace = float(os.environ.get("GLIM_PACE", "0"))  # seconds between downloads
    for k, p in enumerate(todo):
        if pace and k:
            time.sleep(pace)
        d = p["date"]
        pg = meta.get(p["file"].replace("_", " "))
        ii = (pg or {}).get("imageinfo")
        if not ii:
            print("MISSING", d, p["file"])
            continue
        ii = ii[0]
        m = ii.get("extmetadata", {})
        lic = strip(m.get("LicenseShortName", {}).get("value"))
        if not OK.match(lic or "") or BAD.search(json.dumps(m)[:4000]):
            print("LICENCE", d, p["file"], "->", lic)
            continue
        try:  # the original is a cached file; thumbnail renders get rate limited hard
            data = get(ii["url"])
        except Exception as e:
            print("FAIL", d, p["file"], e)
            continue
        if not data or len(data) < 5000:
            print("SMALL", d, p["file"])
            continue
        try:
            im = Image.open(io.BytesIO(data))
            im = im.convert("RGB")
            if im.width > 1024:
                im = im.resize((1024, round(im.height * 1024 / im.width)), Image.LANCZOS)
            im.save(os.path.join(IMG, d + ".jpg"), "JPEG", quality=85, optimize=True)
        except Exception as e:
            print("IMG", d, p["file"], e)
            continue
        done[d] = {
            "url": "img/%s.jpg" % d,
            "source": "Wikimedia Commons",
            "page": "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(
                ("File:" + p["file"]).replace(" ", "_"), safe=":/"),
            "author": strip(m.get("Artist", {}).get("value"))[:120],
            "licence": lic,
            "licence_url": strip(m.get("LicenseUrl", {}).get("value")),
            "alt": p["alt"],
        }
        print("ok %s  %-46s %-14s %d KB" % (d, p["file"][:46], lic[:14],
                                            os.path.getsize(os.path.join(IMG, d + ".jpg")) // 1024))
        json.dump(done, open(OUT, "w"), indent=1, ensure_ascii=False)
    json.dump(done, open(OUT, "w"), indent=1, ensure_ascii=False)
    print("\n%d/%d images ready -> %s" % (len(done), len(plan), OUT))


if __name__ == "__main__":
    main(sys.argv[1])
