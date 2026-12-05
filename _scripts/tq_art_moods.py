#!/usr/bin/env python3
"""Toxiquest art (5 Dec 2026): the sick drawing had sleeping z's baked in for every case, so a patient
in agony or confused still looked asleep. Strip the z's from the artwork unless the mood is sleepy, and
let tq.js draw the overlay that matches the mood. Idempotent."""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "toxiquest", "bank.json")
bank = json.load(open(P, encoding="utf-8"))
cases = bank["cases"]
ZTEXT = re.compile(r'<text[^>]*>\s*z\s*</text>', re.I)
n = 0
for cid, c in cases.items():
    art = c.get("art")
    if not art:
        continue
    mood = c.get("mood", "queasy")
    # the drawing is shared by any case with art_from pointing here, so go by that case's own mood
    users = [x for x in cases.values() if x.get("art_from") == cid] + [c]
    if all(u.get("mood") == "sleepy" for u in users):
        continue
    new = [ZTEXT.sub("", a) if a else a for a in art]
    if new != art:
        c["art"] = new; n += 1
json.dump(bank, open(P, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("drawings with the baked-in z's removed:", n)
