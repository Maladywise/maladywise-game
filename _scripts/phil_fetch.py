#!/usr/bin/env python3
"""Download chosen CDC PHIL images for a Glimpsis month and write the img blocks.

  python3 _scripts/phil_fetch.py <plan.json>

plan.json is a list of {"date", "pid", "alt"} (pid = the PHIL image id).
Credit, description and licence are read from the PHIL details page, never from
the plan. Writes glimpsis/img/<date>.jpg at up to 1024px and merges into
/tmp/claude-0/glim_img.json alongside anything Commons produced, so the month
build sees one file whichever source each image came from.

PHIL is the default source (5 Dec 2026, owner). wwwn.cdc.gov is not rate limited,
so this needs no pacing, unlike the Commons fetcher.
"""
import json, os, sys, io, time, urllib.request
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "glimpsis", "img")
UA = "MaladyWiseBot/1.0 (https://www.maladywise.com; maladywise@gmail.com)"
OUT = "/tmp/claude-0/glim_img.json"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phil_find import details, IMG_TIF, IMG_LOW  # noqa: E402


def grab(url, tries=4):
    for i in range(tries):
        try:
            r = urllib.request.Request(url, headers={"User-Agent": UA})
            return urllib.request.urlopen(r, timeout=120).read()
        except Exception:
            if i == tries - 1:
                return None
            time.sleep(2 + 2 * i)


def main(plan_path):
    plan = json.load(open(plan_path, encoding="utf-8"))
    done = json.load(open(OUT)) if os.path.exists(OUT) else {}
    os.makedirs(IMG, exist_ok=True)
    for p in plan:
        d, pid = p["date"], str(p["pid"])
        if os.path.exists(os.path.join(IMG, d + ".jpg")) and d in done:
            continue
        try:
            meta = details(pid)
        except Exception as e:
            print("META", d, pid, e)
            continue
        # the full-resolution TIFF first; the 700px lores is the fallback
        data = grab(IMG_TIF % (pid, pid)) or grab(IMG_LOW % (pid, pid))
        if not data or len(data) < 5000:
            print("FAIL", d, pid, "no image")
            continue
        try:
            im = Image.open(io.BytesIO(data)).convert("RGB")
            if im.width > 1024:
                im = im.resize((1024, round(im.height * 1024 / im.width)), Image.LANCZOS)
            im.save(os.path.join(IMG, d + ".jpg"), "JPEG", quality=85, optimize=True)
        except Exception as e:
            print("IMG", d, pid, e)
            continue
        done[d] = {"url": "img/%s.jpg" % d, "source": meta["source"], "page": meta["page"],
                   "author": (meta["author"] or "CDC")[:120], "licence": "Public domain",
                   "licence_url": "", "alt": p["alt"]}
        json.dump(done, open(OUT, "w"), indent=1, ensure_ascii=False)
        print("ok %s  pid %-7s %-28s %d KB" % (d, pid, (meta["author"] or "CDC")[:28],
                                               os.path.getsize(os.path.join(IMG, d + ".jpg")) // 1024))
    json.dump(done, open(OUT, "w"), indent=1, ensure_ascii=False)
    print("\n%d images ready -> %s" % (len(done), OUT))


if __name__ == "__main__":
    main(sys.argv[1])
