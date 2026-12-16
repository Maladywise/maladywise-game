#!/usr/bin/env python3
"""Draw the missing QR codes that fact sheets, medicine guides and handouts show when printed (assets/qr/<path>.svg).
Only adds files that don't exist yet. Needs segno (pip install segno); without it, it says so and does nothing.
Run: python3 _scripts/qr_codes.py   (static_nav.postbuild also runs it after a page build)"""
import glob, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "qr")


def wanted():
    """Page paths that print a QR code: everything in MW_FACTS (assets/site.js), plus the exercise handouts."""
    js = open(os.path.join(ROOT, "assets", "site.js"), encoding="utf-8").read()
    urls = set(re.findall(r'["\'](/[a-z0-9-]+(?:/[a-z0-9-]+)*/)["\']\s*:\s*\{', js))
    urls |= {"/exercises/%s/" % os.path.basename(os.path.dirname(f)) for f in glob.glob(os.path.join(ROOT, "exercises", "*", "index.html"))}
    return sorted(u for u in urls if os.path.isfile(os.path.join(ROOT, u.strip("/"), "index.html")))


def main():
    todo = [(u, os.path.join(OUT, u.strip("/").replace("/", "-") + ".svg")) for u in wanted()]
    todo = [(u, f) for u, f in todo if not os.path.isfile(f)]
    if not todo:
        return 0
    try:
        import segno
    except ImportError:
        print("qr_codes: %d QR code(s) missing; pip install segno, then run _scripts/qr_codes.py" % len(todo))
        return 0
    for u, f in todo:
        segno.make("https://maladywise.com" + u, error="m", micro=False).save(f, border=1)
    print("qr_codes: %d drawn" % len(todo))
    return len(todo)


if __name__ == "__main__":
    main()
