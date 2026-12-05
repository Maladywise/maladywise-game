#!/usr/bin/env python3
"""Toxiquest moods (5 Dec 2026): the sick mascot always showed sleeping z's, whatever was wrong.
Give every case a mood taken from its own clues, so the picture matches the story.
Moods: sleepy, pain, fever, agitated, confused, sweaty, queasy (default). Idempotent."""
import json, os, re, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "toxiquest", "bank.json")
bank = json.load(open(P, encoding="utf-8"))

# Checked in order: the first match wins, so the most telling sign comes first.
RULES = [
 ("pain",     r"excruciating|screaming pain|agony|severe pain|worst pain|crying with pain|colick|cramp|burning pain|painful"),
 ("confused", r"confus|delirium|delirious|disorient|hallucinat|not making sense|slurred|unaware of where"),
 ("sleepy",   r"drowsy|sedat|unrousable|hard to rouse|barely rousable|sleepy|coma|slumped|unconscious|not waking"),
 ("agitated", r"agitat|restless|tremor|jitter|twitch|shaking|seizure|fitting|clonus|racing thoughts"),
 ("fever",    r"temperature 3[89]|temperature 4\d|fever|febrile|40\.\d.C|41\.\d.C|overheat"),
 ("sweaty",   r"sweat|drenched|clammy|diaphor|flush"),
 ("queasy",   r"vomit|nausea|retch|diarrhoea"),
]

def text(c):
    bits = [c.get("note", "")] + [" ".join(x) for x in c.get("clues", [])]
    return " ".join(bits).lower()

n = 0
tally = collections.Counter()
for cid, c in bank["cases"].items():
    t = text(c)
    mood = "queasy"
    for name, pat in RULES:
        if re.search(pat, t):
            mood = name
            break
    if c.get("mood") != mood:
        c["mood"] = mood; n += 1
    tally[mood] += 1
json.dump(bank, open(P, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("moods set:", n, "of", len(bank["cases"]))
for m, k in tally.most_common():
    print("  %-9s %d" % (m, k))
