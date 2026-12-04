#!/usr/bin/env python3
"""Morphemia January 2027. Same recipe as morphemia/build.py: Australian-spelling word list from
wordfreq + hunspell en_AU, medical words doubled, pangram bonus. Letter sets not used before.
Needs: pip install wordfreq spylls, and the en_AU hunspell files in DICT below."""
import json, glob, os, random, datetime, sys
from wordfreq import top_n_list, zipf_frequency
from spylls.hunspell import Dictionary

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DICT = os.environ.get("MW_AU_DICT", "/tmp/claude-0/-home-claude/2f16175d-72cc-57fe-ad9a-4efa517cd673/scratchpad/dict/en_AU")
AU = Dictionary.from_files(DICT)
MED = set(w for w in open(os.path.join(ROOT, "morphemia/medical-words.txt")).read().split()
          if len(w) >= 4 and w.isalpha())
BLOCK = set("""anal anus arse ass asses bitch boob boobs butt cock cocks coon crap cunt damn dick dildo dyke fag fags
fuck gook homo hooker jizz kike nazi nigga paki penis piss poop porn prick pubic queer rape raped rapist scrotum semen
shit slut spic tits titty turd twat vagina wank whore sexy sexual sex orgasm erotic horny nude nudes strip stripper
aint dont cant wont isnt alan anna hanna irene rita tara nina gina lena tina mina elena diana dana edna enid ada ida
ira eli leon leo nora nell toxic""".split())
GEN = set(w for w in top_n_list("en", 250000)
          if 4 <= len(w) <= 12 and w.isascii() and w.isalpha() and w.islower()
          and zipf_frequency(w, "en") >= 2.9 and AU.lookup(w))
MED = MED - BLOCK
VALID = (GEN | MED) - BLOCK

def words_for(letters, centre):
    L = set(letters)
    return sorted(w for w in VALID if centre in w and set(w) <= L)

def score(w, letters):
    p = 1 if len(w) == 4 else len(w)
    if set(w) == set(letters): p += 7
    if w in MED: p *= 2
    return p

used_sets = set()
for f in glob.glob(os.path.join(ROOT, "morphemia/puzzles/2*.json")):
    if f.endswith("2027-01.json"): continue
    for r in json.load(open(f)):
        used_sets.add("".join(sorted((r["centre"] + r["outer"]).lower())))

cands = []
for pw in sorted(VALID):
    s = set(pw)
    if len(s) != 7: continue
    letters = "".join(sorted(s))
    if letters in used_sets: continue
    for c in letters:
        ws = words_for(letters, c); med = [w for w in ws if w in MED]
        if 18 <= len(ws) <= 75 and len(med) >= 4 and (pw in MED or len(med) >= 6):
            cands.append(dict(pangram=pw, letters=letters, centre=c, n=len(ws), med=len(med),
                              z=zipf_frequency(pw, "en")))
print("candidate letter/centre pairs:", len(cands))
best = {}
for c in cands:
    k = c["letters"]
    if k not in best or c["n"] > best[k]["n"]: best[k] = c
chosen = sorted(best.values(), key=lambda c: -c["z"] * 2 - c["n"] / 15)
print("distinct new letter sets:", len(chosen))
if len(chosen) < 31: sys.exit("not enough letter sets")

n = len(chosen); q = [chosen[:n // 4], chosen[n // 4:n // 2], chosen[n // 2:3 * n // 4], chosen[3 * n // 4:]]
pools = {"Easy": q[0], "Medium": q[1], "Hard": q[2], "Genius": q[3]}
rnd = random.Random(2027)
for p in pools.values(): rnd.shuffle(p)
BYDOW = {0: "Easy", 1: "Easy", 2: "Medium", 3: "Medium", 4: "Hard", 5: "Hard", 6: "Genius"}
prev = json.load(open(os.path.join(ROOT, "morphemia/puzzles/2026-12.json")))
num = max(r["number"] for r in prev)
out = []
d = datetime.date(2027, 1, 1)
while d.month == 1:
    diff = BYDOW[d.weekday()]
    c = pools[diff].pop()
    ws = words_for(c["letters"], c["centre"])
    others = [x for x in c["letters"] if x != c["centre"]]; rnd.shuffle(others)
    num += 1
    out.append({"date": d.isoformat(), "number": num, "difficulty": diff,
                "centre": c["centre"].upper(), "outer": "".join(others).upper(),
                "words": [w.upper() for w in ws],
                "medical": [w.upper() for w in ws if w in MED],
                "pangrams": [w.upper() for w in ws if set(w) == set(c["letters"])],
                "max": sum(score(w, c["letters"]) for w in ws)})
    d += datetime.timedelta(1)
for r in out:
    assert r["pangrams"], r["date"]
    assert len(r["medical"]) >= 4, r["date"]
    assert all(r["centre"] in w for w in r["words"]), r["date"]
json.dump(out, open(os.path.join(ROOT, "morphemia/puzzles/2027-01.json"), "w"), separators=(",", ":"))
for r in out: print(r["date"], r["difficulty"][:3], r["centre"], r["outer"], len(r["words"]), "med", len(r["medical"]), r["pangrams"])
