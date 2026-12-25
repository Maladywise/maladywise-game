#!/usr/bin/env python3
"""Harvest past Opacitis rounds into the imaging quiz banks (26 Dec 2026).

The imaging quizzes had no bank, because a bank entry could not carry a picture.
It can now, and 63 past Opacitis rounds already hold an image with its author,
licence and source page, plus an answer and distractors. They are routed to the
matching quiz by modality, read from the image's own alt text and question.

Only rounds whose date has passed are used, so nothing gives away a future
puzzle. Credits travel with the image: these are used under their licence.

Run after a puzzle build:  python3 _scripts/quiz_images.py
"""
import datetime, glob, io, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "quizbank")

# Order matters: the first pattern that matches the alt text and question wins, so the
# specific modalities are tested before the bare word "x-ray".
ROUTE = [
    ("ct-quiz",               r"\bct\b|computed tomograph|\bctpa\b|\bhrct\b"),
    ("mri-quiz",              r"\bmri\b|magnetic resonance|\bdwi\b|\bflair\b"),
    ("ultrasound-quiz",       r"ultrasound|sonograph|\bdoppler\b|echocardiogra"),
    ("nuclear-medicine-quiz", r"scintigra|\bpet\b|\bspect\b|bone scan|radionuclide|\bmibi\b"),
    ("x-ray-quiz",            r"x-ray|radiograph|\bcxr\b|\bavr\b"),
]

# Opacitis grades itself; map that onto the quiz ladder.
LEVEL = {"easy": 1, "medium": 2, "hard": 3, "genius": 4, "einstein": 4}


def norm(t):
    return re.sub(r"\W+", " ", (t or "").lower()).strip()


def level_of(p):
    return LEVEL.get((p.get("difficulty") or "").strip().lower(), 3)


def route(p):
    blob = " ".join([p.get("img", {}).get("alt", ""), p.get("question", ""), p.get("title", "")]).lower()
    for quiz, pat in ROUTE:
        if re.search(pat, blob):
            return quiz
    return None


# Glimpsis rounds are clinical signs, so they route on the answer rather than the modality.
# A sign can legitimately serve more than one quiz - shingles belongs in both the infectious
# diseases round and its own - so every matching quiz gets a copy.
SIGNS = {
    "infectious-diseases-quiz":
        r"measles|koplik|chickenpox|varicella|shingles|herpes zoster|scabies|syphilis|anthrax"
        r"|smallpox|diphtheria|leprosy|impetigo|mpox|erysipelas|tularaem|slapped cheek"
        r"|fifth disease|cold sore|herpes labialis|conjunctivitis|head lice|endocarditis"
        r"|candidiasis|thrush|leukoplakia|tinea|ringworm|erythema migrans",
    "tropical-medicine-quiz":
        r"leishmania|rocky mountain|filariasis|onchocerciasis|chromoblastomycosis|mycetoma"
        r"|pinta|yaws|leprosy|orf|favus|tularaem|anthrax|kwashiorkor",
    "shingles-quiz": r"shingles|herpes zoster|chickenpox|varicella",
    "psoriasis-quiz": r"psoriasis",
    "eczema-quiz": r"eczema|contact dermatitis",
    "sarcoidosis-quiz": r"erythema nodosum",
    "wilson-disease-quiz": r"kayser",
    "anaemia-quiz": r"koilonychia|perifollicular|scurvy",
    "vitamin-d-quiz": r"rickets",
    "hyperthyroidism-quiz": r"goitre",
    "hypothyroidism-quiz": r"goitre",
    "copd-quiz": r"clubbing",
    "heart-failure-quiz": r"pitting oedema",
}


def collect_signs():
    """Past Glimpsis rounds, routed by what the sign is."""
    today = datetime.date.today().isoformat()
    by_quiz = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "glimpsis", "puzzles", "*.json"))):
        for p in json.load(io.open(f, encoding="utf-8")):
            d = p.get("date", "")
            if not d or d > today:
                continue
            img = p.get("img") or {}
            if not img.get("url") or not p.get("answer"):
                continue
            wrong = [w for w in (p.get("wrong") or []) if w != p["answer"]][:3]
            if len(wrong) < 2:
                continue
            blob = (p["answer"] + " " + p.get("title", "") + " " + img.get("alt", "")).lower()
            for quiz, pat in SIGNS.items():
                if not re.search(pat, blob):
                    continue
                by_quiz.setdefault(quiz, []).append({
                    "q": p.get("question") or "What does this image show?",
                    "ctx": p.get("context", ""),
                    "a": p["answer"],
                    "w": wrong,
                    "e": (p.get("teaching") or p.get("pearl") or
                          "From the Glimpsis round of %s." % d),
                    "lv": level_of(p),
                    "img": {
                        "url": "/glimpsis/" + img["url"].lstrip("/"),
                        "alt": img.get("alt", ""),
                        "author": img.get("author", ""),
                        "source": img.get("source", ""),
                        "licence": img.get("licence", ""),
                        "licence_url": img.get("licence_url", ""),
                        "page": img.get("page", ""),
                    },
                })
    return by_quiz


def collect():
    today = datetime.date.today().isoformat()
    by_quiz = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "opacitis", "puzzles", "*.json"))):
        for p in json.load(io.open(f, encoding="utf-8")):
            d = p.get("date", "")
            if not d or d > today:
                continue                     # never surface a puzzle before its day
            img = p.get("img") or {}
            if not img.get("url") or not p.get("answer"):
                continue
            quiz = route(p)
            if not quiz:
                continue
            wrong = [w for w in (p.get("wrong") or []) if w != p["answer"]][:3]
            if len(wrong) < 2:
                continue
            by_quiz.setdefault(quiz, []).append({
                "q": p.get("question") or "What does this image show?",
                "ctx": p.get("context", ""),
                "a": p["answer"],
                "w": wrong,
                "e": (p.get("teaching") or p.get("pearl") or
                      "From the Opacitis round of %s." % d),
                "lv": level_of(p),
                "img": {
                    # the quiz page lives elsewhere, so the path has to be absolute
                    "url": "/opacitis/" + img["url"].lstrip("/"),
                    "alt": img.get("alt", ""),
                    "author": img.get("author", ""),
                    "source": img.get("source", ""),
                    "licence": img.get("licence", ""),
                    "licence_url": img.get("licence_url", ""),
                    "page": img.get("page", ""),
                },
            })
    return by_quiz


def merge(quiz, items):
    """Add to the bank without disturbing anything already written by hand."""
    qid = quiz[:-5] if quiz.endswith("-quiz") else quiz
    path = os.path.join(OUT, qid + ".json")
    extra = []
    if os.path.exists(path):
        extra = json.load(io.open(path, encoding="utf-8")).get("extra", [])
    have = {norm(q["q"]) for q in extra} | {norm(q.get("a", "")) for q in extra}
    added = 0
    for it in items:
        if norm(it["q"]) in have and norm(it["a"]) in have:
            continue
        extra.append(it)
        have.add(norm(it["q"])); have.add(norm(it["a"]))
        added += 1
    io.open(path, "w", encoding="utf-8").write(
        json.dumps({"id": qid, "extra": extra}, ensure_ascii=False, separators=(",", ":")))
    return added, len(extra)


def wire(quiz, qid):
    f = os.path.join(ROOT, quiz, "index.html")
    if not os.path.exists(f):
        return False
    s = io.open(f, encoding="utf-8").read()
    attr = ' data-bank="/data/quizbank/%s.json"' % qid
    if attr in s:
        return False
    new, n = re.subn(r'(<section[^>]*\bclass="[^"]*\bqk\b[^"]*")', r"\1" + attr, s, count=1)
    if not n:
        return False
    io.open(f, "w", encoding="utf-8").write(new)
    return True


def run(quiet=False):
    total = 0
    merged = {}
    for src in (collect(), collect_signs()):
        for quiz, items in src.items():
            merged.setdefault(quiz, []).extend(items)
    for quiz, items in sorted(merged.items()):
        qid = quiz[:-5]
        added, size = merge(quiz, items)
        wired = wire(quiz, qid)
        total += added
        if not quiet:
            print("quiz_images: %-24s +%-3d bank now %-3d%s"
                  % (quiz, added, size, "  (wired)" if wired else ""))
    if not quiet:
        print("quiz_images: %d image questions added" % total)


if __name__ == "__main__":
    run()
