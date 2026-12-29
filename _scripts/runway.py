"""How many days of puzzles each dated game has left.

Owner asked on 29 Dec 2026 for a few months' cover on every game. This counts the
dated puzzles from today onwards so the thin ones are obvious before they run dry.

Usage: python3 _scripts/runway.py [--json]
site_check calls it as a library (shortest()) so a game about to run out fails the check.
"""
import io, json, glob, os, sys, datetime, signal

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# game -> (glob of dated files, kind). "months" = YYYY-MM.json holding a list of
# {date: ...}; "single" = one file holding a list; "daily" = one file per date.
GAMES = {
    "dxtective":   ("cases/20*.json", "months"),
    "wordemic":    ("wordemic/puzzles/20*.json", "months"),
    "panelysis":   ("panelysis/puzzles/20*.json", "months"),
    "glimpsis":    ("glimpsis/puzzles/20*.json", "months"),
    "opacitis":    ("opacitis/puzzles/20*.json", "months"),
    "anatomegaly": ("anatomegaly/puzzles/20*.json", "months"),
    "linkase":     ("linkase/puzzles/20*.json", "months"),
    "zebritis":    ("zebritis/puzzles/20*.json", "months"),
    "gridectomy":  ("gridectomy/puzzles/20*.json", "months"),
    "comorbix":    ("comorbix/puzzles/20*.json", "months"),
    "toxiquest":   ("toxiquest/puzzles/20*.json", "months"),
    "sudokrine":   ("sudokrine/puzzles/20*.json", "months"),
    "acrostasis":  ("acrostasis/puzzles/20*.json", "months"),
    "morphemia":   ("morphemia/puzzles/20*.json", "months"),
    "quantosis":   ("quantosis/puzzles/20*.json", "months"),
    "dactylosis":  ("dactylosis/puzzles/20*.json", "months"),
    "suturix":     ("suturix/puzzles/20*.json", "months"),
    "sensitosis":  ("sensitosis/puzzles/20*.json", "months"),
    "fittula":     ("fittula/puzzles/20*.json", "months"),
    "cluetaneous": ("cluetaneous/puzzles/20*.json", "months"),
    "arrhythmix":  ("arrhythmix/puzzles/puzzles.json", "single"),
    "cryptoplexy": ("cryptoplexy/puzzles.json", "single"),
    "triviosis":   ("triviosis/quizzes.json", "single"),
}

# Games with no dated puzzle file: every play is generated or drawn from a pool,
# so they can never run out and are not counted here.
POOLED = ["bunkemia", "nomulous", "triagic", "stackulus", "labelosis", "mergeon",
          "clinicraft", "organ-drop", "zebroid"]

# Labs games, left to run dry on purpose (owner, 29 Dec 2026: "stop adding labs games, let them
# run dry"). Written to 31 Mar 2027, then they stop. Not flagged, because the shortfall is the plan.
DRYING = ["sensitosis", "fittula", "cluetaneous", "acrostasis"]

# Archived: pages and past puzzles stay, nothing new is written, and STYLE.md says never to flag
# their runway. Listed so a later reader can see they were considered and left out on purpose.
# Cryptoplexy and Lunicorn both came OFF this list on 29 Dec 2026: each is on the main grid, so each
# counts. Lunicorn needs no entry in GAMES below, because its full-moon dates are computed, not written.
# Check a game against MW_GAMES in games.js before adding it here.
ARCHIVED = ["dactylosis", "grandrounds", "dxtective-gauntlet", "fridaemia"]

# Games that never go dark when the written puzzles run out, because the game itself falls back.
# Cryptoplexy replays its bank in order, each replay labelled as one (cryptogenic.js, owner
# 28 Dec 2026), because twenty-eight sound cryptic clues a week is not writable - see the note at
# the top of _scripts/cry_mini.py. So a thin Cryptoplexy runway means players see a labelled
# replay, not an empty page. Still reported, so new cryptics get written, but never flagged
# urgent: at 0.2 opens a day it would otherwise sit above games played 70 times a day.
REPLAYS = ["cryptoplexy"]


def _dates_from(obj):
    if isinstance(obj, dict):
        obj = obj.get("puzzles") or obj.get("items") or obj.get("quizzes") or []
    out = []
    for x in obj if isinstance(obj, list) else []:
        d = isinstance(x, dict) and x.get("date")
        if d:
            out.append(d)
    return out


def dates_for(game):
    pat, kind = GAMES[game]
    seen = set()
    for p in glob.glob(os.path.join(ROOT, pat)):
        try:
            obj = json.load(io.open(p, encoding="utf-8"))
        except Exception:
            continue
        if kind == "daily":
            base = os.path.basename(p)[:-5]
            seen.add(base)
        else:
            seen.update(_dates_from(obj))
    return sorted(seen)


def runway(today=None, include_archived=False):
    today = today or datetime.date.today().isoformat()
    rows = []
    for g in sorted(GAMES):
        if g in ARCHIVED and not include_archived:
            continue
        if g in DRYING and not include_archived:
            continue
        ds = [d for d in dates_for(g) if d >= today]
        last = max(dates_for(g)) if dates_for(g) else None
        rows.append({"game": g, "ahead": len(ds), "last": last})
    rows.sort(key=lambda r: r["ahead"])
    return rows


def shortest(today=None):
    r = runway(today)
    return r[0] if r else None


if __name__ == "__main__":
    # piping into head closes the pipe early; that is not an error worth a traceback
    try:
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    except (AttributeError, ValueError):
        pass
    today = datetime.date.today().isoformat()
    rows = runway(today)
    if "--json" in sys.argv:
        print(json.dumps(rows, indent=1)); sys.exit(0)
    print("Puzzles dated %s or later\n" % today)
    for r in rows:
        if r["game"] in REPLAYS:
            bar, tail = "  ", "  then labelled replays"
        else:
            bar = "!!" if r["ahead"] < 30 else ("! " if r["ahead"] < 60 else "  ")
            tail = ""
        print(" %s %-12s %4d  last %s%s" % (bar, r["game"], r["ahead"], r["last"] or "-", tail))
    print("\n  pooled (cannot run out): " + ", ".join(POOLED))
    print("  archived (nothing new written): " + ", ".join(ARCHIVED))
    print("  Labs, left to run dry after 31 Mar 2027: " + ", ".join(DRYING))
