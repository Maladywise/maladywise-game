#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Refresh assets/popular.json: how often each game was opened over the window.

22 Dec 2026 (owner): the home page run order used to be a hand-written list. It is now
Dxtective, Wordemic, Zebritis, the game of the day, then the rest by how commonly played.
This writes the counts; assets/games.js does the ordering, because only it knows each
game's start date and which games are archived.

Prefers /popular (games OPENED, the honest "how commonly played"). Falls back to
/hardest (games FINISHED) while the presence service is still on an older deploy, and
records which one it used in "metric" so the site and a reader can tell.

Writes nothing if neither endpoint answers with usable rows: a stale file beats an empty one.
Run from the repo root. Needs network, so it runs in CI, not in the sandbox.
"""
import json, io, os, sys, urllib.request, datetime

BASE = os.environ.get("MW_PRESENCE", "https://mw-presence.onrender.com")
DAYS = int(os.environ.get("MW_POP_DAYS", "28"))
OUT = "assets/popular.json"


def get(path, timeout=45):
    # The service sleeps on Render's free tier, so the first call can take half a minute.
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "maladywise-popularity"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def rows_from(d):
    out = {}
    for row in (d or {}).get("rows", []):
        g, n = row.get("g"), row.get("n")
        if not g or not isinstance(n, int) or n <= 0 or g.endswith("-n"):
            continue
        out[g] = n
    return out


BEGIN = "/* POPULAR:BEGIN - generated, do not edit by hand */"
END = "/* POPULAR:END */"


def inject(doc):
    """Bake the counts into games.js between the markers, so the run order needs no fetch at load."""
    p = "assets/games.js"
    s = io.open(p, encoding="utf-8").read()
    i, j = s.find(BEGIN), s.find(END)
    if i < 0 or j < 0:
        print("popular: markers missing in %s, not injected" % p)
        return
    line = '  window.MW_POPULAR = %s;' % json.dumps(
        {"window_days": doc["window_days"], "metric": doc["metric"],
         "generated": doc["generated"], "counts": doc["counts"]}, ensure_ascii=False)
    io.open(p, "w", encoding="utf-8").write(s[:i] + BEGIN + "\n" + line + "\n  " + s[j:])
    print("popular: injected into %s" % p)


def main():
    counts, metric = {}, None
    try:
        counts, metric = rows_from(get("/popular?days=%d" % DAYS)), "opens"
    except Exception as e:
        print("popular: /popular unavailable (%s); falling back to /hardest" % e.__class__.__name__)
    if not counts:
        try:
            counts, metric = rows_from(get("/hardest?days=%d" % DAYS)), "finishes"
        except Exception as e:
            print("popular: /hardest unavailable too (%s)" % e.__class__.__name__)
    if len(counts) < 5:
        print("popular: only %d usable rows, keeping the existing file" % len(counts))
        return 0

    old = {}
    if os.path.exists(OUT):
        try:
            old = json.load(io.open(OUT, encoding="utf-8"))
        except Exception:
            old = {}

    doc = {
        "generated": datetime.datetime.now(datetime.timezone.utc).astimezone(
            datetime.timezone(datetime.timedelta(hours=11))).date().isoformat(),
        "window_days": DAYS,
        "metric": metric,
        "counts": dict(sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))),
    }
    if doc["counts"] == old.get("counts") and doc["metric"] == old.get("metric"):
        print("popular: unchanged")
        return 0
    io.open(OUT, "w", encoding="utf-8").write(json.dumps(doc, ensure_ascii=False, indent=1) + "\n")
    inject(doc)
    top = list(doc["counts"])[:4]
    print("popular: %d games by %s over %d days; top: %s" % (len(counts), metric, DAYS, ", ".join(top)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
