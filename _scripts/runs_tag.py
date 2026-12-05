#!/usr/bin/env python3
"""Tag every past puzzle with a specialty, and write data/runs.json.

A "run" is a themed trail through past puzzles from several different games,
so the archive gets a second life: a doctor revising dermatology plays eight
puzzles instead of one.

  python3 _scripts/runs_tag.py            tag and write data/runs.json
  python3 _scripts/runs_tag.py --report   print the counts and stop

Tagging is keyword scoring over each puzzle's own text (answer, title, clues,
explanation, associations, pearl). A puzzle keeps only its best specialty, and
only if it clears MIN_SCORE, so weak matches are left untagged rather than
padding a run with something that isn't really about the topic.
"""
import json, os, re, sys, glob, datetime, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "runs.json")
MIN_SCORE = 3          # a title/answer hit plus one body hit, or two body hits
POOL_MIN = 4           # 5 Dec 2026 (owner): cut the weak tail. A score of 3 is a single
                       # keyword hit with nothing backing it up, which is how a puzzle that
                       # merely mentions the heart ends up in the cardiology run.
SET_SIZE = 8           # puzzles shown at a time; the rest load as the player works through
MIN_POOL = 8           # a run needs at least one full set
MIN_GAMES = 4          # ...spanning at least this many different games
TOP_N = 8              # 5 Dec 2026 (owner): only the most popular specialties get a run,
                       # rather than sixteen tiles of which half are thin. "Most popular"
                       # means the ones people actually revise, in this order, not simply
                       # whichever happens to have the biggest pool this month.
PREFERRED = ["cardiology", "dermatology", "neurology", "respiratory", "gastroenterology",
             "endocrinology", "infectious-disease", "haematology", "renal-urology",
             "paediatrics", "rheumatology", "womens-health", "oncology", "ophthalmology",
             "toxicology", "mental-health"]

# Specialty: (name, slug, icon key, strong terms, supporting terms)
# Strong terms score 3 anywhere and 5 in the answer or title; supporting score 1.
SPECIALTIES = [
    ("Cardiology", "cardiology", "heart",
     r"heart|cardia?c|cardio|myocard|pericard|endocard|angina|infarct|atrial|ventric|arrhythm|"
     r"tachycard|bradycard|fibrillat|flutter|\bECG\b|\bEKG\b|murmur|valve|aortic|mitral|tricuspid|"
     r"pulmonary stenosis|heart failure|cardiomyopath|\bQT\b|\bST elevation\b|troponin",
     r"blood pressure|hypertens|cholesterol|statin|lipid|oedema|palpitat|syncope|chest pain|"
     r"stent|bypass|pacemaker|defibrillat|warfarin|anticoagul|clot|embol"),

    ("Neurology", "neurology", "brain",
     r"brain|neurolog|neuron|cerebr|cortex|cranial nerve|(?<!heat )(?<!sun)stroke|seizure|epilep|migraine|headache|"
     r"parkinson|alzheimer|dementia|multiple sclerosis|myasthenia|neuropath|meningit|encephalit|"
     r"spinal cord|\bCSF\b|aphasia|ataxia|tremor|palsy|myelin|hydrocephal",
     r"weakness|numbness|paraesthes|reflex|nystagmus|vertigo|consciousness|coma|\bGCS\b|"
     r"dizzi|memory|cognit|gait"),

    ("Dermatology", "dermatology", "skin",
     r"skin|dermat|rash|eczema|psoriasis|acne|urticaria|melanoma|naevus|mole\b|keratosis|"
     r"cellulitis|impetigo|tinea|scabies|vitiligo|alopecia|nail|erythema|pigment|blister|"
     r"vesicle|pustule|papule|plaque|lesion|pruritus|itch",
     r"sun|\bUV\b|biopsy|steroid cream|emollient|moisturis|scaly|scale|ulcer"),

    ("Respiratory", "respiratory", "lungs",
     r"lung|respirat|pulmonar|asthma|\bCOPD\b|emphysema|bronchi|pneumon|pleura|pneumothorax|"
     r"tuberculosis|\bTB\b|cystic fibrosis|bronchiectasis|sleep apnoea|sarcoidosis|spirometr",
     r"cough|breathless|dyspnoea|wheeze|sputum|oxygen|smoking|smoker|inhaler|chest x-ray|crackle"),

    ("Gastroenterology", "gastroenterology", "gut",
     r"bowel|gastro|stomach|intestin|colon|liver|hepat|pancrea|gallbladder|biliary|oesophag|"
     r"coeliac|crohn|colitis|\bIBS\b|\bIBD\b|cirrhosis|ulcer\b|reflux|jaundice|ascites|"
     r"diverticul|haemorrhoid|appendicitis",
     r"diarrhoea|constipat|vomit|nausea|abdominal|abdomen|stool|faecal|endoscop|colonoscop|"
     r"swallow|bloating|melaena"),

    ("Endocrinology", "endocrinology", "thyroid",
     r"thyroid|diabet|insulin|endocrin|hormone|pituitary|adrenal|cortisol|cushing|addison|"
     r"acromegal|parathyroid|calcium|osteoporos|testosterone|oestrogen|menopaus|\bPCOS\b|"
     r"hypoglycaem|hyperglycaem|\bHbA1c\b|metformin|graves|hashimoto",
     r"weight|obesity|glucose|sugar|fatigue|goitre|sweating|thirst|polyuria"),

    ("Infectious disease", "infectious-disease", "microbe",
     r"infect|bacteri|virus|viral|fungal|parasit|sepsis|antibiotic|antiviral|vaccin|immunis|"
     r"malaria|\bHIV\b|hepatitis|influenza|covid|measles|dengue|cholera|typhoid|leprosy|"
     r"meningococc|streptococc|staphylococc|\bMRSA\b|resistance|outbreak|epidemic|pandemic",
     r"fever|febrile|rigors|culture|swab|isolation|contagious|incubation|notifiable"),

    ("Rheumatology", "rheumatology", "joint",
     r"arthrit|rheumat|joint|lupus|\bSLE\b|gout|vasculit|scleroderma|sjogren|sjögren|"
     r"ankylosing|fibromyalgia|polymyalgia|myositis|tendon|ligament|bursitis|hypermobil|"
     r"\bEDS\b|ehlers",
     r"swelling|stiffness|inflammat|\bESR\b|\bCRP\b|autoantibod|\bANA\b|methotrexate|biologic"),

    ("Haematology", "haematology", "blood",
     r"blood|anaemia|haemo|leukaem|lymphoma|myeloma|platelet|clott|thrombo|bleeding|"
     r"sickle|thalassaem|neutropen|transfus|ferritin|\bINR\b|marrow|coagul|haemophil",
     r"bruis|pallor|iron|\bB12\b|folate|spleen|fatigue|petechi"),

    ("Oncology", "oncology", "cell",
     r"cancer|tumou?r|oncolog|malignan|carcinoma|sarcoma|metasta|chemotherap|radiotherap|"
     r"melanoma|leukaem|lymphoma|myeloma|biopsy|staging|screening programme|palliative",
     r"lump|mass|weight loss|night sweats|lymph node|\bPSA\b|mammogram|remission"),

    ("Renal and urology", "renal-urology", "kidney",
     r"kidney|renal|nephr|urin|bladder|prostate|ureter|urethra|dialysis|\beGFR\b|creatinine|"
     r"\bUTI\b|incontinence|calculus|kidney stone|glomerul|polycystic kidney",
     r"frequency|dysuria|haematuria|catheter|potassium|sodium|electrolyte|fluid"),

    ("Ophthalmology", "ophthalmology", "eye",
     r"\beye\b|eyes|ocular|ophthalm|retina|cornea|conjunctiv|glaucoma|cataract|uveitis|iris\b|"
     r"pupil|macula|optic nerve|vision|visual field|blind|lens\b|sclera|eyelid|pterygium",
     r"blurred|photophobia|floaters|red eye|watering|squint|spectacles"),

    ("Paediatrics", "paediatrics", "child",
     r"child|children|paediatr|infant|baby|babies|newborn|neonat|toddler|adolescen|teenager|"
     r"immunisation schedule|croup|bronchiolitis|kawasaki|febrile convulsion|developmental|"
     r"growth chart|milestone",
     r"school|parent|mother|nappy|feeding|weaning|crying|vaccination"),

    ("Mental health", "mental-health", "mind",
     r"depress|anxiet|anxious|psychiatr|mental health|bipolar|schizophren|psychosis|psychotic|"
     r"\bADHD\b|autis|\bPTSD\b|\bOCD\b|eating disorder|addiction|dependence|withdrawal|"
     r"antidepress|antipsychot|\bSSRI\b|lithium",
     r"mood|sleep|insomnia|stress|therapy|counselling|cognitive behaviour|alcohol|substance"),

    ("Women's health", "womens-health", "venus",
     r"pregnan|obstetric|gynaecolog|uterus|uterine|ovary|ovarian|cervix|cervical|endometri|"
     r"menstrual|period pain|menopaus|contracept|fertility|\bIVF\b|breast|vulva|vagina|"
     r"pre-?eclampsia|postnatal|labour|miscarriage",
     r"pelvic|bleeding|smear|mammogram|hormone|oestrogen|midwife|antenatal"),

    ("Toxicology", "toxicology", "flask",
     r"poison|toxic|toxin|overdose|envenom|antidote|snakebite|venom|paraquat|paracetamol overdose|"
     r"carbon monoxide|organophosphate|methanol|ethylene glycol|heavy metal|lead poisoning|"
     r"mushroom|belladonna|digoxin toxicity|salicylate|naloxone|acetylcysteine|activated charcoal",
     r"ingestion|accidental|deliberate|exposure|\bICU\b|emergency department|antivenom|chelation"),
]


def strip(s):
    return unicodedata.normalize("NFKD", s or "")


def text_of(obj, depth=0):
    """Flatten any puzzle entry into one searchable string."""
    if depth > 4:
        return ""
    if isinstance(obj, str):
        return obj + " "
    if isinstance(obj, (int, float)):
        return ""
    if isinstance(obj, list):
        return "".join(text_of(x, depth + 1) for x in obj)
    if isinstance(obj, dict):
        out = ""
        for k, v in obj.items():
            if k in ("img", "url", "page", "licence", "licence_url", "author", "source", "file", "art"):
                continue
            out += text_of(v, depth + 1)
        return out
    return ""


# Games where one day is ONE topic, so the whole puzzle belongs to a specialty.
SOLO = {"dx", "wordemic", "glimpsis", "opacitis", "panelysis", "toxiquest"}
# Letter and grid games are about making words, not about a specialty, so they never
# belong in a run however medical their word list happens to be (owner, 5 Dec 2026).
NO_RUN = {"morphemia", "gridectomy", "linkase"}
# ...and where a day is several unrelated parts. One cardiac round does not make an
# Anatomegaly day cardiology (owner spotted a brain image opening the cardiology run,
# 5 Dec 2026), so a multi-part day only joins a run when most of its parts are on topic.
PARTS = ["rounds", "questions", "prompts", "groups", "chain", "across", "down", "panels"]
PART_FRAC = 0.6


def part_texts(p):
    """One string per part, built from what the part ASKS and its right answer only.
    The wrong options are deliberately left out: a cheetah question whose distractors
    include "blood groups" is not a haematology question (owner, 5 Dec 2026)."""
    out = []
    for k in PARTS:
        v = p.get(k)
        if isinstance(v, list):
            out += [strip(core_text(x) if isinstance(x, (dict, list)) else text_of(x)).lower()
                    for x in v if x not in (None, "")]
        elif isinstance(v, dict):
            out += [strip(core_text(x) if isinstance(x, (dict, list)) else text_of(x)).lower()
                    for x in v.values()]
    return [t for t in out if t.strip()]


# The fields that say what a puzzle is ABOUT. Scoring the whole entry let a passing
# mention in a pearl ("...unlike heart failure") drag a puzzle into the wrong run, so a
# specialty must appear here, not merely somewhere in the text (owner, 5 Dec 2026).
CORE = ("answer", "title", "word", "definition", "theme", "q", "a", "why", "question",
        "clues", "story", "patient", "key", "name", "label", "prompt", "chain", "hl")
# Tighter still for the OPENER: what the player is asked, and the right answer. The
# explanation often name-drops neighbouring specialties.
ASKED = ("q", "question", "answer", "a", "word", "title", "name", "label", "prompt")


def asked_text(p, depth=0):
    out = ""
    if isinstance(p, dict):
        for k, v in p.items():
            if k in ASKED:
                out += text_of(v, depth + 1)
    elif isinstance(p, list) and depth < 2:
        for x in p:
            out += asked_text(x, depth + 1)
    return out


def core_text(p, depth=0):
    out = ""
    if isinstance(p, dict):
        for k, v in p.items():
            if k in CORE:
                out += text_of(v, depth + 1)
            elif k in PARTS and depth < 2:
                out += core_text(v, depth + 1)
    elif isinstance(p, list) and depth < 3:
        for x in p:
            out += core_text(x, depth + 1)
    return out


def headline_of(p):
    for k in ("answer", "title", "theme", "word", "prompt", "q"):
        v = p.get(k)
        if isinstance(v, str) and v.strip():
            return v.strip()
    return ""


GAMES = {
    "dx": ("Dxtective", "cases/*.json", "/dxtective/"),   # the game id is dx, the folder is /dxtective/
    "wordemic": ("Wordemic", "wordemic/puzzles/*.json", "/wordemic/"),
    "glimpsis": ("Glimpsis", "glimpsis/puzzles/*.json", "/glimpsis/"),
    "opacitis": ("Opacitis", "opacitis/puzzles/*.json", "/opacitis/"),
    "anatomegaly": ("Anatomegaly", "anatomegaly/puzzles/*.json", "/anatomegaly/"),
    "zebritis": ("Zebritis", "zebritis/puzzles/*.json", "/zebritis/"),
    "panelysis": ("Panelysis", "panelysis/puzzles/*.json", "/panelysis/"),
    "comorbix": ("Comorbix", "comorbix/puzzles/*.json", "/comorbix/"),
    "linkase": ("Linkase", "linkase/puzzles/*.json", "/linkase/"),
    "gridectomy": ("Gridectomy", "gridectomy/puzzles/*.json", "/gridectomy/"),
    "morphemia": ("Morphemia", "morphemia/puzzles/*.json", "/morphemia/"),
    "toxiquest": ("Toxiquest", "toxiquest/puzzles/*.json", "/toxiquest/"),
    "triviosis": ("Triviosis", "triviosis/quizzes.json", "/triviosis/"),
}


def entries():
    today = datetime.date.today().isoformat()
    out = []
    for gid, (name, pat, path) in GAMES.items():
        for f in glob.glob(os.path.join(ROOT, pat)):
            if "normie" in f or "reserve" in f or "sample" in f:
                continue
            try:
                data = json.load(open(f, encoding="utf-8"))
            except Exception:
                continue
            items = data if isinstance(data, list) else (
                data.get("days") or data.get("quizzes") or data.get("puzzles") or [])
            if isinstance(items, dict):
                items = list(items.values())
            if gid in NO_RUN:
                continue
            for p in items:
                if not isinstance(p, dict):
                    continue
                d = p.get("date")
                if not d or d >= today:
                    continue
                out.append({
                    "game": gid, "gameName": name, "date": d, "path": path,
                    "head": headline_of(p), "diff": p.get("difficulty", ""),
                    "text": strip(text_of(p)).lower(),
                    "core": strip(core_text(p)).lower(),
                    "theme": (p.get("theme") or "").lower(),
                    "parts": [] if gid in SOLO else part_texts(p),
                    "opener": "" if gid in SOLO else strip(asked_text(
                        next((x for k in PARTS for x in (p.get(k) or []) if x), {}))).lower(),
                })
    return out


# Cross-cutting runs: these describe WHO the patient is, not which organ, so they
# always lose the top slot to an organ specialty. They may claim a puzzle as a
# second tag instead (5 Dec 2026).
CROSS = {"paediatrics", "womens-health", "mental-health", "toxicology"}


def score_text(txt, head, strong, soft):
    n = 0
    hits = re.findall(strong, txt, re.I)
    if hits:
        n += 3
        if re.search(strong, head, re.I):
            n += 5
        n += min(len(set(h.lower() for h in hits)) - 1, 3)
    n += min(len(set(h.lower() for h in re.findall(soft, txt, re.I))), 3)
    return n


def on_topic(e, strong, soft):
    """A multi-part day counts only if most of its parts are about this specialty
    (or the day's own theme says so)."""
    if not e["parts"]:
        return True
    # The part the player sees FIRST has to be on topic: a cardiology run that opens on a
    # brain image is the bug this whole rule exists to stop. A matching day theme is not
    # enough on its own, because a themed quiz can still open on the week's news.
    if not re.search(strong, e["opener"] or e["parts"][0], re.I):
        return False
    if e["theme"] and re.search(strong, e["theme"], re.I):
        return True
    hit = sum(1 for t in e["parts"] if score_text(t, "", strong, soft) >= MIN_SCORE)
    return hit >= max(2, int(round(len(e["parts"]) * PART_FRAC)))


def score(e):
    best, scores = None, {}
    head = (e["head"] or "").lower()
    for (name, slug, icon, strong, soft) in SPECIALTIES:
        if not re.search(strong, e["core"] or e["text"], re.I):
            continue                      # the specialty has to be what the puzzle is about
        n = score_text(e["text"], head, strong, soft)
        if n and on_topic(e, strong, soft):
            scores[slug] = n
    if scores:
        slug = max(scores, key=lambda k: scores[k])
        if scores[slug] >= MIN_SCORE:
            best = (slug, scores[slug])
    also = {k: v for k, v in scores.items() if k in CROSS and v >= MIN_SCORE and (not best or k != best[0])}
    return best, also


def pool_len(by_game):
    return [e for v in by_game.values() for e in v]


def interleave(pool):
    """Order a pool so each run of eight is mixed: different games back to back, and
    difficulty rotating rather than all the easy ones first."""
    DIFF = ["Easy", "Medium", "Hard", "Genius", "Einstein", ""]
    by_game = {}
    for e in pool:
        by_game.setdefault(e["game"], []).append(e)
    # Each game starts its difficulty rotation at a different point, so the first set of
    # eight is a genuine mix rather than every game's easiest puzzle (owner, 5 Dec 2026).
    for gi, g in enumerate(sorted(by_game)):   # inside a game, rotate difficulty
        buckets = {}
        for e in by_game[g]:
            buckets.setdefault(e["diff"], []).append(e)
        for k in buckets:
            buckets[k].sort(key=lambda e: -e["score"])
        out, i = [], gi
        while any(buckets.values()):
            d = DIFF[i % len(DIFF)]
            if buckets.get(d):
                out.append(buckets[d].pop(0))
            elif not any(buckets.get(x) for x in DIFF):
                break
            i += 1
            if i > 400:
                break
        out += [e for b in buckets.values() for e in b]
        by_game[g] = out
    # No game may be more than CAP of a run: a dermatology trail that is twenty Glimpsis
    # photos in a row stops feeling like a run (5 Dec 2026).
    CAP = 0.45
    if len(by_game) > 1:
        lim = max(SET_SIZE, int(len(pool_len(by_game)) * CAP))
        for g in by_game:
            if len(by_game[g]) > lim:
                by_game[g] = by_game[g][:lim]
    games = sorted(by_game, key=lambda g: -len(by_game[g]))   # round robin across games
    out = []
    while any(by_game[g] for g in games):
        for g in games:
            if by_game[g]:
                out.append(by_game[g].pop(0))
    return out


def build():
    es = entries()
    for e in es:
        b, also = score(e)
        e["spec"], e["score"] = (b[0], b[1]) if b else (None, 0)
        e["also"] = also
    runs = {}
    for (name, slug, icon, _s, _t) in SPECIALTIES:
        def collect(th):
            out = []
            for e in es:
                sc = e["score"] if e["spec"] == slug else e.get("also", {}).get(slug, 0)
                if sc >= th and (e["spec"] == slug or slug in e.get("also", {})):
                    out.append(dict(e, score=sc))
            return out
        pool = collect(POOL_MIN)
        if len(pool) < MIN_POOL:
            pool = collect(MIN_SCORE)      # a thin specialty keeps its weaker matches
        pool = interleave(pool)
        runs[slug] = {
            "name": name, "icon": icon, "pool": len(pool), "set": SET_SIZE,
            "items": [{"game": e["game"], "gameName": e["gameName"], "date": e["date"],
                       "path": e["path"], "difficulty": e["diff"]} for e in pool],
        }
    return es, runs


if __name__ == "__main__":
    es, runs = build()
    tagged = sum(1 for e in es if e["spec"])
    print("%d past puzzles, %d tagged (%.0f%%)" % (len(es), tagged, 100 * tagged / max(len(es), 1)))
    good = {}
    for slug, r in runs.items():
        games = len({i["game"] for i in r["items"]})
        ok = r["pool"] >= MIN_POOL and games >= MIN_GAMES
        if ok:
            good[slug] = r
        print("  %-20s pool %3d  sets %d  games %2d  %s"
              % (r["name"], r["pool"], -(-r["pool"] // SET_SIZE), games, "" if ok else "** dropped **"))
    picked = [s2 for s2 in PREFERRED if s2 in good][:TOP_N]
    picked += [s2 for s2 in good if s2 not in picked][:max(0, TOP_N - len(picked))]
    top = {s2: good[s2] for s2 in picked}
    for slug in good:
        if slug not in top:
            print("     (not in the top %d: %s)" % (TOP_N, good[slug]["name"]))
    if "--report" not in sys.argv:
        json.dump({"built": datetime.date.today().isoformat(), "set": SET_SIZE, "runs": top},
                  open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        # One small file per run, so a game page loads only the trail it is on.
        d = os.path.join(ROOT, "data", "runs")
        os.makedirs(d, exist_ok=True)
        for f in os.listdir(d):
            if f.endswith(".json"):
                os.remove(os.path.join(d, f))
        for slug, r in top.items():
            json.dump({"name": r["name"], "n": r["pool"],
                       "q": [[i["path"], i["date"]] for i in r["items"]]},
                      open(os.path.join(d, slug + ".json"), "w", encoding="utf-8"),
                      ensure_ascii=False, separators=(",", ":"))
        json.dump({"built": datetime.date.today().isoformat(), "set": SET_SIZE, "runs": top},
                  open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("\nwrote %s and %d per-run files; %d runs, %d puzzles"
              % (OUT, len(top), len(top), sum(r["pool"] for r in top.values())))
