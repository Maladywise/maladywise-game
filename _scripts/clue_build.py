#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build Cluetaneous puzzles and CHECK the wordplay before writing anything.

22 Dec 2026 (owner): hand-written cryptic clues are easy to get subtly wrong -- an anagram whose
fodder has the wrong letters still reads fine and is unsolvable. Every anagram's letters and every
hidden word's position are verified here, so a broken clue cannot reach the site.
"""
import io, json, os, sys, datetime, collections

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gridgen import load as _load_words

_W = None


def _words():
    """Every real word we know, for checking that anagram fodder is itself a word."""
    global _W
    if _W is None:
        _W = set()
        for n, lst in _load_words().items():
            _W |= set(lst)
    return _W

DIFF = ['Genius', 'Easy', 'Easy', 'Medium', 'Medium', 'Hard', 'Hard']

# (date, clue, answer, device, fodder, explanation, hint)
C = [
 ("2027-01-01", "Beat, or a bean", "PULSE", "dd", "",
  "Two plain meanings side by side: the beat at the wrist, and pulses you eat \u2014 lentils, beans, chickpeas.",
  "No wordplay to unpick. Two definitions, one word."),
 ("2027-01-02", "Cinema in a shambles, and looking washed out", "ANAEMIC", "anag", "CINEMA A",
  "Anagram of CINEMA and A. \u201cIn a shambles\u201d says rearrange; \u201clooking washed out\u201d is the definition.",
  "The definition sits at one end. Count the letters you have been handed."),
 ("2027-01-03", "Barter yachts, hiding a vessel of another kind", "ARTERY", "hidden", "BARTER YACHTS",
  "Hidden in bARTER Yachts. \u201cHiding\u201d marks it, and \u201cvessel of another kind\u201d is the definition.",
  "Read straight across the gap between two words."),
 ("2027-01-04", "Womb rearranged into a stitch", "SUTURE", "anag", "UTERUS",
  "Anagram of UTERUS. \u201cRearranged\u201d does the work; \u201ca stitch\u201d defines it.",
  "The womb is not the answer. It is the raw material."),
 ("2027-01-05", "Below, we find a part of the gut", "BOWEL", "anag", "BELOW",
  "Anagram of BELOW. A gentle one: the letters are all there, just shuffled.",
  "Five letters, and they are already in front of you."),
 ("2027-01-06", "A bang, inane chatter, then crushing chest pain", "ANGINA", "hidden", "BANG INANE",
  "Hidden in bANG INAne. The definition is \u201ccrushing chest pain\u201d.",
  "Something is buried across the words."),
 ("2027-01-07", "Armband aged badly, covering a dressing", "BANDAGE", "hidden", "ARMBAND AGED",
  "Hidden in armBAND AGEd. \u201cCovering\u201d is the signal; \u201ca dressing\u201d is the definition.",
  "Ignore what the words mean. Look at the letters they make."),
 ("2027-01-08", "The earth, upset, is at the centre of it all", "HEART", "anag", "EARTH",
  "Anagram of EARTH. \u201cUpset\u201d signals the rearrangement.",
  "An old favourite: two words, same five letters."),
 ("2027-01-09", "Absorb ladders, oddly, to find what holds the urine", "BLADDER", "hidden", "ABSORB LADDERS",
  "Hidden in absorB LADDERs.",
  "The answer runs across the break between two words."),
 ("2027-01-10", "A bristle, shaken, raises one", "BLISTER", "anag", "BRISTLE",
  "Anagram of BRISTLE. \u201cShaken\u201d is the signal; \u201craises one\u201d points at a blister.",
  "Seven letters, all present already."),
 ("2027-01-11", "Gallery refurbished \u2014 it might make you sneeze", "ALLERGY", "anag", "GALLERY",
  "Anagram of GALLERY. \u201cRefurbished\u201d says shuffle.",
  "The definition is doing the sneezing."),
 ("2027-01-12", "Chorale arranged \u2014 it empties you out", "CHOLERA", "anag", "CHORALE",
  "Anagram of CHORALE. \u201cArranged\u201d is the signal; the definition is deliberately blunt.",
  "A singing group, rearranged into something far less pleasant."),
 ("2027-01-13", "Solicit new business and get an inflamed colon", "COLITIS", "anag", "SOLICIT",
  "Anagram of SOLICIT. \u201cNew\u201d is the anagram signal.",
  "Seven letters, already in the clue."),
 ("2027-01-14", "Payouts reorganised after a post-mortem", "AUTOPSY", "anag", "PAYOUTS",
  "Anagram of PAYOUTS. \u201cReorganised\u201d signals it.",
  "Money, shuffled, becomes something rather grimmer."),
 ("2027-01-15", "Gentian, cut up, provokes an immune response", "ANTIGEN", "anag", "GENTIAN",
  "Anagram of GENTIAN. \u201cCut up\u201d is the signal.",
  "A flower rearranged into immunology."),
 ("2027-01-16", "Detail, reworked, means to widen", "DILATE", "anag", "DETAIL",
  "Anagram of DETAIL. \u201cReworked\u201d says rearrange.",
  "Six letters, all given."),
 ("2027-01-17", "A fringe cut gives you a digit", "FINGER", "anag", "FRINGE",
  "Anagram of FRINGE. \u201cCut\u201d does double duty: hairdressing in the surface, anagram signal underneath.",
  "A haircut, rearranged."),
 ("2027-01-18", "Brief rearrangement of roughage", "FIBRE", "anag", "BRIEF",
  "Anagram of BRIEF. \u201cRearrangement\u201d is the signal; \u201croughage\u201d is the definition.",
  "Five letters, already there."),
 ("2027-01-19", "Alter course and stay watchful", "ALERT", "anag", "ALTER",
  "Anagram of ALTER. \u201cCourse\u201d helps the surface; \u201cstay watchful\u201d defines.",
  "A near-twin of the first word."),
 ("2027-01-20", "Bather, troubled, takes one in", "BREATH", "anag", "BATHER",
  "Anagram of BATHER. \u201cTroubled\u201d signals it; \u201ctakes one in\u201d defines taking a breath.",
  "Six letters, already in the clue."),
 ("2027-01-21", "Rubies scattered leave a mark", "BRUISE", "anag", "RUBIES",
  "Anagram of RUBIES. \u201cScattered\u201d is the signal. Red stones, red mark.",
  "Gemstones, shuffled."),
 ("2027-01-22", "A bairn, confused, uses this most of all", "BRAIN", "anag", "BAIRN",
  "Anagram of BAIRN, a Scottish child. \u201cConfused\u201d signals it.",
  "Five letters, Scottish child."),
 ("2027-01-23", "Techs reorganised the ribcage area", "CHEST", "anag", "TECHS",
  "Anagram of TECHS. \u201cReorganised\u201d is the signal.",
  "Five letters, already given."),
 ("2027-01-24", "Dimers break down into skin", "DERMIS", "anag", "DIMERS",
  "Anagram of DIMERS. \u201cBreak down\u201d says rearrange; the dermis is the layer under the epidermis.",
  "Chemistry, rearranged into anatomy."),
 ("2027-01-25", "Lariat thrown around the heart's upper chamber", "ATRIAL", "anag", "LARIAT",
  "Anagram of LARIAT, a lasso. \u201cThrown\u201d is the signal and fits the surface.",
  "A lasso, thrown."),
 ("2027-01-26", "Acrobat axial twists conceal unsteadiness", "ATAXIA", "hidden", "ACROBAT AXIAL",
  "Hidden in acrobAT AXIAl. The definition is \u201cunsteadiness\u201d.",
  "Across the break again."),
 ("2027-01-27", "Acerbic epsilon hides the muscle you flex", "BICEPS", "hidden", "ACERBIC EPSILON",
  "Hidden in acerBIC EPSilon.",
  "Look across the join."),
 ("2027-01-28", "Almanac hinges on this discomfort", "ACHING", "hidden", "ALMANAC HINGE",
  "Hidden in almanAC HINGe.",
  "Buried across two words."),
 ("2027-01-29", "Adamant acidity masks what settles the stomach", "ANTACID", "hidden", "ADAMANT ACIDIC",
  "Hidden in adamANT ACIDic.",
  "Across the gap, as usual."),
 ("2027-01-30", "Affair waylaid what you breathe through", "AIRWAY", "hidden", "AFFAIR WAYLAY",
  "Hidden in affAIR WAYlay.",
  "Two words, one answer spanning them."),
 ("2027-01-31", "Bivalve olives conceal the lung's air sacs", "ALVEOLI", "hidden", "BIVALVE OLIVE",
  "Hidden in bivALVE OLIve.",
  "Across the break between the words."),
]


def check(ans, kind, fodder):
    a = ans.upper()
    if kind == "anag":
        f = "".join(ch for ch in fodder.upper() if ch.isalpha())
        if sorted(f) != sorted(a):
            return "anagram letters do not match: %s vs %s" % (sorted(f), sorted(a))
        # 22 Dec 2026 (owner): the letters matching is not enough. Fodder has to be real words,
        # or you get "Oliveal, rebuilt" -- a scramble dressed up as a clue, which is unsolvable
        # and insulting. Drafting a cryptic by hand produces these faster than you would think.
        W = _words()
        for part in fodder.upper().split():
            if len(part) > 1 and part not in W:
                return "anagram fodder %r is not a word" % part
    elif kind == "hidden":
        f = "".join(ch for ch in fodder.upper() if ch.isalpha())
        if a not in f:
            return "answer is not hidden in the fodder"
        # and it must cross a word boundary, or it is just a word inside a word
        parts = fodder.upper().split()
        if len(parts) < 2:
            return "hidden fodder needs at least two words"
        if any(a in p for p in parts):
            return "answer sits inside one word; it should span the break"
    elif kind not in ("dd", "charade", "container", "rev"):
        return "unknown device " + kind
    return None


def build():
    bad, out, n = [], [], 1
    for date, clue, ans, kind, fodder, why, hint in C:
        err = check(ans, kind, fodder)
        if err:
            bad.append((date, ans, err))
            continue
        d = datetime.date.fromisoformat(date)
        out.append({"date": date, "number": n, "difficulty": DIFF[(d.weekday() + 1) % 7],
                    "clue": clue, "answer": ans, "enum": len(ans), "device": kind,
                    "fodder": fodder, "why": why, "hint": hint})
        n += 1
    return out, bad


if __name__ == "__main__":
    pz, bad = build()
    for b in bad:
        print("REJECTED %s %s: %s" % b, file=sys.stderr)
    if bad:
        sys.exit(1)
    os.makedirs("cluetaneous/puzzles", exist_ok=True)
    by = collections.defaultdict(list)
    for x in pz:
        by[x["date"][:7]].append(x)
    for ym, lst in by.items():
        io.open("cluetaneous/puzzles/%s.json" % ym, "w", encoding="utf-8").write(json.dumps(lst, ensure_ascii=False, indent=1))
        print("cluetaneous/puzzles/%s.json: %d clues, #%d-%d" % (ym, len(lst), lst[0]["number"], lst[-1]["number"]))
    print("devices:", dict(collections.Counter(x["device"] for x in pz)))
