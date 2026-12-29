#!/usr/bin/env python3
"""Build a month of Morphemia letter sets: python3 _scripts/gen/mph_build.py 2027-02

Generalised from mph_jan27.py on 29 Dec 2026, which was hardcoded to January and depended on a
hunspell en_AU dictionary in a scratchpad that no longer exists. The word list now comes from the
site's own files, which are already Australian spelling and already in the repository:
  suturix/words.txt            general English
  morphemia/medical-words.txt  medical words, scored double
  dictionary/medical-au.txt    more medical words
Same recipe otherwise: seven distinct letters, a pangram, a centre letter that must appear in every
word, medical words doubled and a seven-point pangram bonus. Letter sets are never reused.
"""
import io, json, glob, os, random, datetime, sys, collections

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

BLOCK = set("""anal anus arse arses ass asses bitch boob boobs booby butt cock cocks coon crap cunt damn dick
dildo dyke fag fags fuck gook homo hooker jizz kike nazi nazis nigga paki penis piss poop porn prick pubic queer
rape raped rapist scrotum semen shit slut spic tits titty turd twat vagina wank whore sexy sexual sex orgasm
erotic horny nude nudes strip stripper bimbo hussy tramp slag pimp pimps aint dont cant wont isnt
alan anna hanna irene rita tara nina gina lena tina mina elena diana dana edna enid ada ida ira eli leon leo
nora nell toxic""".split())


def load():
    gen = set()
    for line in io.open(os.path.join(ROOT, "suturix/words.txt"), encoding="utf-8"):
        w = line.strip().lower()
        if 4 <= len(w) <= 12 and w.isalpha() and w.isascii():
            gen.add(w)
    med = set()
    for p in ("morphemia/medical-words.txt", "dictionary/medical-au.txt"):
        for w in io.open(os.path.join(ROOT, p), encoding="utf-8").read().split():
            w = w.strip().lower()
            if 4 <= len(w) <= 12 and w.isalpha() and w.isascii():
                med.add(w)
    med -= BLOCK
    return (gen | med) - BLOCK, med


VALID, MED = load()


def words_for(letters, centre):
    L = set(letters)
    return sorted(w for w in VALID if centre in w and set(w) <= L)


def score(w, letters):
    p = 1 if len(w) == 4 else len(w)
    if set(w) == set(letters):
        p += 7
    if w in MED:
        p *= 2
    return p


def main():
    if len(sys.argv) < 2:
        print(__doc__); return 2
    ym = sys.argv[1]
    y, m = int(ym[:4]), int(ym[5:7])
    used, number = set(), 0
    for f in sorted(glob.glob(os.path.join(ROOT, "morphemia/puzzles/2*.json"))):
        if os.path.basename(f) == ym + ".json":
            continue
        for r in json.load(io.open(f, encoding="utf-8")):
            used.add("".join(sorted((r["centre"] + r["outer"]).lower())))
            if r["date"] < ym + "-01":
                number = max(number, r["number"])

    # Group every word by the SET of letters it uses, as a 26-bit mask. A candidate board's words are
    # then the union over the 128 submasks of its seven letters, which turns a scan of the whole word
    # list per candidate into a handful of dictionary lookups. The first version scanned 63,000 words
    # for every letter set and centre, and did not finish.
    bit = {chr(97 + i): 1 << i for i in range(26)}
    by_mask = collections.defaultdict(list)
    for w in VALID:
        mask = 0
        for ch in w:
            mask |= bit[ch]
        by_mask[mask].append(w)

    def board_words(letters):
        ls = [bit[c] for c in letters]
        out = []
        for sub in range(1 << 7):
            mask = 0
            for i in range(7):
                if sub >> i & 1:
                    mask |= ls[i]
            if mask in by_mask:
                out.extend(by_mask[mask])
        return out

    by_set = collections.defaultdict(set)
    for w in VALID:
        s = set(w)
        if len(s) == 7:
            by_set["".join(sorted(s))].add(w)
    cands = []
    for letters, pangrams in by_set.items():
        if letters in used:
            continue
        allw = board_words(letters)
        for c in letters:
            ws = [w for w in allw if c in w]
            med = [w for w in ws if w in MED]
            if 18 <= len(ws) <= 75 and len(med) >= 4 and any(c in p for p in pangrams):
                cands.append({"letters": letters, "centre": c, "n": len(ws), "med": len(med)})
    best = {}
    for c in cands:
        if c["letters"] not in best or c["n"] > best[c["letters"]]["n"]:
            best[c["letters"]] = c
    chosen = sorted(best.values(), key=lambda c: -c["med"] * 3 - c["n"] / 10)
    days = (datetime.date(y + (m == 12), m % 12 + 1, 1) - datetime.date(y, m, 1)).days
    print("letter sets available: %d, needed: %d" % (len(chosen), days))
    if len(chosen) < days:
        return "not enough new letter sets"

    n = len(chosen)
    pools = {"Easy": chosen[:n // 4], "Medium": chosen[n // 4:n // 2],
             "Hard": chosen[n // 2:3 * n // 4], "Genius": chosen[3 * n // 4:]}
    rnd = random.Random(int(ym.replace("-", "")))
    for p in pools.values():
        rnd.shuffle(p)
    BYDOW = {0: "Easy", 1: "Easy", 2: "Medium", 3: "Medium", 4: "Hard", 5: "Hard", 6: "Genius"}
    out = []
    d = datetime.date(y, m, 1)
    while d.month == m:
        diff = BYDOW[d.weekday()]
        if not pools[diff]:
            diff = max(pools, key=lambda k: len(pools[k]))
        c = pools[diff].pop()
        ws = words_for(c["letters"], c["centre"])
        others = [x for x in c["letters"] if x != c["centre"]]
        rnd.shuffle(others)
        number += 1
        out.append({"date": d.isoformat(), "number": number, "difficulty": BYDOW[d.weekday()],
                    "centre": c["centre"].upper(), "outer": "".join(others).upper(),
                    "words": [w.upper() for w in ws],
                    "medical": [w.upper() for w in ws if w in MED],
                    "pangrams": [w.upper() for w in ws if set(w) == set(c["letters"])],
                    "max": sum(score(w, c["letters"]) for w in ws)})
        d += datetime.timedelta(1)
    for r in out:
        assert r["pangrams"], "%s has no pangram" % r["date"]
        assert len(r["medical"]) >= 4, "%s has too few medical words" % r["date"]
        assert all(r["centre"] in w for w in r["words"]), r["date"]
        assert len(set(r["centre"] + r["outer"])) == 7, r["date"]
    json.dump(out, io.open(os.path.join(ROOT, "morphemia/puzzles/%s.json" % ym), "w", encoding="utf-8"),
              separators=(",", ":"))
    print("%s: %d days, #%d-#%d, words %d-%d" % (ym, len(out), out[0]["number"], out[-1]["number"],
                                                 min(len(r["words"]) for r in out), max(len(r["words"]) for r in out)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
