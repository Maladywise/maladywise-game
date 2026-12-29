#!/usr/bin/env python3
"""Quiz banks (30 Nov 2026). Every quiz page plays a fresh random set each time: its own questions plus past daily
Triviosis questions on the same topic. Writes data/quizbank/<quiz id>.json and adds data-bank to the quiz section.
Future Triviosis questions are included with their date and only used once that date has passed (filtered in quizkit.js).
Run after any quiz build or Triviosis update:  python3 _scripts/quiz_banks.py"""
import glob, html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "quizbank")
MIN_EXTRA = 3

# A question can match a quiz's keyword and still be about something else: "cervical" catches
# cervical cancer as readily as the cervical spine, and "inhaled corticosteroid" catches COPD.
# These patterns disqualify a harvested question for that quiz.
NOT = {
    "multiple-sclerosis": r"\becg\b|pr interval|\bqrs\b|sodium|hyponatr",
    "anat-spine": r"cervical cancer|cervical screen|\bhpv\b|heel.prick|lazarus|blood is made",
    "anat-bones": r"cushing|anthony nolan|lazarus|where is most blood made",
    "asthma": r"\bcopd\b|emphysema|\bgold\b|bode index",
    "phys-lung": r"haggis|cushing|penguin|lazarus|therapeutic hypothermia|burns night",
    "anat-ear": r"cushing|battle|skull is made|cochlear implant",
}
DATED = re.compile(r"\bthis (week|month|morning)\b|\btoday\b|\brecently\b|\bon this date\b|\bin the news\b|\bthis week’s\b|\bsurging\b|\bnow (trending|in the news)\b|\bAnd it’s\b", re.I)  # news-of-the-day questions go stale  # only attach a bank when it adds at least this many questions

# topic keywords per quiz id (regex, case-insensitive, matched on question + answer + explanation)
KW = {
    "addisons-disease": r"addison|adrenal insufficien|cortisol|adrenal crisis",
    "adhd": r"\badhd\b|attention.deficit|methylphenidate|dexamfetamine|lisdexamfetamine|stimulant",
    "asthma": r"asthma|salbutamol|inhaled (cortico)?steroid|bronchospasm|wheez",
    "atrial-fibrillation": r"atrial fibrillation|\baf\b|anticoagula|warfarin|apixaban|rivaroxaban|cha.?ds",
    "atypical-presentations": r"atypical|silent (heart attack|mi)|in women|older (people|adults)",
    "coeliac-disease": r"coeliac|celiac|gluten|tissue transglutaminase",
    "copd": r"\bcopd\b|emphysema|chronic bronchitis|spirometr",
    "cushings-syndrome": r"cushing|excess cortisol|moon face",
    "eczema": r"eczema|atopic dermatitis|emollient",
    "ehlers-danlos-syndrome": r"ehlers|hypermobil|collagen disorder",
    "endometriosis": r"endometrio|dysmenorrh",
    "fatty-liver": r"fatty liver|masld|nafld|steato|\bmash\b|\bnash\b",
    "first-aid": r"\bcpr\b|first aid|defibrillat|\baed\b|recovery position|choking|heimlich|resuscitat",
    "gout": r"\bgout|urate|uric acid|allopurinol|colchicine|podagra",
    "guillain-barre-syndrome": r"guillain|ascending paralysis",
    "haemochromatosis": r"haemochromatosis|hemochromatosis|iron overload|ferritin.*high|venesection",
    "heart-attack": r"heart attack|myocardial infarction|\bstemi\b|troponin|angina|coronary",
    "high-alt": r"\balt\b|liver enzyme|transaminase|hepatitis",
    "high-cholesterol": r"cholesterol|\bldl\b|\bhdl\b|statin|lipid|triglycerid",
    "high-potassium": r"potassium|hyperkal|peaked t",
    "high-tsh": r"\btsh\b|thyroid|thyroxine|hashimoto",
    "hypothyroidism": r"hypothyroid|thyroxine|hashimoto|underactive thyroid|\btsh\b",
    "huntingtons-disease": r"huntington|chorea|cag repeat",
    "ibs": r"\bibs\b|irritable bowel|fodmap",
    "kawasaki-disease": r"kawasaki",
    "low-b12": r"\bb12\b|cobalamin|pernicious|intrinsic factor",
    "low-ferritin": r"ferritin|iron deficien|iron.deficiency|\biron\b",
    "lupus": r"lupus|\bsle\b|butterfly rash|anti.?dsdna",
    "marfan-syndrome": r"marfan|fibrillin",
    "migraine": r"migraine|aura|triptan|headache",
    # 26 Dec 2026: \bms\b matched milliseconds, so ECG paper-speed, PR interval and QRS
    # questions were all being asked in the multiple sclerosis quiz.
    "multiple-sclerosis": r"multiple sclerosis|demyelinat|optic neuritis",
    "myasthenia-gravis": r"myasthenia|acetylcholine receptor|ptosis",
    "osteoporosis": r"osteoporo|bone density|\bdexa\b|bisphosphonate|denosumab|fragility fracture",
    "pcos": r"\bpcos\b|polycystic ovar",
    "perimenopause": r"menopaus|hot flush|\bhrt\b|\bmht\b",
    "pots": r"\bpots\b|postural (orthostatic )?tachycardia|dysautonomia",
    "sarcoidosis": r"sarcoid|granuloma",
    "sleep-apnoea": r"sleep apn|\bcpap\b|snor",
    "stroke": r"stroke|\btia\b|thromboly|\bfast\b test|cerebral infarct",
    "type-2-diabetes": r"diabet|insulin|metformin|\bhba1c\b|glucose|glp-1|semaglutide|sglt2",
    "wilson-disease": r"wilson|copper|kayser",
    "off-label-medicines": r"off.label",
    "pharmacology": r"antibiotic|overdose|antidote|side effect|adverse effect|penicillin|aspirin|paracetamol|ibuprofen|nsaid|opioid|morphine|naloxone|statin|warfarin|digoxin|digitalis|insulin|metformin|beta.blocker|ace inhibitor|diuretic|antidepressant|ssri|lithium|benzodiazepine|antihistamine|steroid|prednisolone|anticoagula|\bdrug (class|interaction)",
    "infectious-diseases": r"infect|bacteri|virus|viral|fung|parasit|malaria|tuberculosis|\btb\b|hiv|aids|measles|cholera|vaccin|antibiotic|penicillin|sepsis|plague|pandemic|outbreak|legionella|pneumonia|influenza|\bflu\b|hepatitis|syphilis|leprosy|rabies|typhoid|polio|smallpox|ebola|covid|mosquito|worm",
    "vitamin-d": r"vitamin d|calciferol|rickets|osteomalacia|sunlight|\buvb\b",
    "anaemia": r"anaemi|anemi|haemoglobin|hemoglobin|thalassaem|sickle|pernicious|\bmcv\b",
    "uti": r"\buti\b|urinary tract infection|cystitis|pyelonephritis|nitrofurantoin|bacteriuria",
    "high-blood-pressure": r"blood pressure|hypertens|systolic|diastolic|pre.?eclampsia|ace inhibitor",
    "psoriasis": r"psoria|koebner",
    "kidney-stones": r"kidney stone|renal colic|nephrolith|urolith|staghorn|\bcalculi\b",
    "shingles": r"shingles|herpes zoster|zoster|post.herpetic|ramsay hunt",
    "kidney-function": r"\begfr\b|kidney function|creatinine|chronic kidney|\bckd\b|dialysis|nephron|glomerul|albuminuria",
    "ecg": r"\becg\b|\bekg\b|qrs|p wave|t wave|qt interval|arrhythm|tachycardia|bradycardia|heart block",
    "anat-bones": r"\bbone\b|skeleton|femur|tibia|humerus|radius|ulna|skull|vertebra|pelvis|clavicle|scapula|hyoid|stapes",
    "anat-brain": r"\bbrain\b|cerebr|cortex|hippocamp|amygdala|thalamus|brainstem|frontal lobe|temporal lobe",
    "anat-circle-of-willis": r"circle of willis|cerebral arter",
    "anat-coronary-arteries": r"coronary arter|left anterior descending|\blad\b",
    "anat-cranial-nerves": r"cranial nerve|vagus|trigeminal|facial nerve|olfactory|optic nerve|bell.s palsy",
    "anat-dermatomes": r"dermatome|shingles|nerve root",
    "anat-digestive-system": r"stomach|oesophag|esophag|duoden|jejun|ileum|colon|appendix|pancrea|gallbladder|bowel|intestin",
    "anat-ear": r"\bear\b|cochlea|eardrum|tympan|stapes|incus|malleus|hearing",
    "anat-eye": r"\beye\b|retina|cornea|iris|pupil|lens|macula|optic",
    "anat-head-and-neck": r"thyroid|larynx|pharynx|tonsil|salivary|parotid|jaw|mandible|neck",
    "anat-heart": r"\bheart\b|ventricle|atri(um|a)\b|aorta|mitral|tricuspid|valve|pacemaker|sinoatrial",
    "anat-lower-limb": r"\bknee\b|hip\b|ankle|femur|tibia|fibula|achilles|hamstring|quadriceps|sciatic|foot",
    "anat-lungs": r"\blung|alveol|bronch|trachea|pleura|diaphragm|surfactant",
    "anat-muscles": r"muscle|biceps|triceps|quadriceps|hamstring|deltoid|gluteus|sartorius",
    "anat-skull": r"skull|cranium|fontanelle|sutures?\b|mandible|maxilla",
    "anat-spine": r"spine|spinal|vertebra|disc|sciatica|lumbar|cervical|coccyx",
    "anat-upper-limb": r"shoulder|elbow|wrist|\bhand\b|thumb|rotator cuff|carpal|median nerve|ulnar|radial nerve|humerus",
    "anat-mixed": r"anatom",
    "phys-bone": r"\bbone\b|osteo|calcium|vitamin d|parathyroid",
    "phys-bowel": r"bowel|gut|intestin|colon|stool|faec|microbiome|peristal",
    "phys-brain": r"\bbrain\b|neuron|neurotransmitter|dopamine|serotonin|synap",
    "phys-ear": r"hearing|cochlea|vestibular|balance|\bear\b",
    "phys-eye": r"vision|retina|\bcone|\brods?\b|colour blind|pupil",
    "phys-heart": r"\bheart\b|cardiac output|blood pressure|heart rate|pacemaker",
    "phys-kidney": r"kidney|renal|nephron|urine|dialysis|creatinine",
    "phys-liver": r"\bliver\b|hepat|bile|bilirubin",
    "phys-lung": r"\blung|breath|oxygen|carbon dioxide|alveol|surfactant",
    "phys-mouth": r"saliva|mouth|tongue|taste|swallow",
    "phys-nose": r"\bnose\b|smell|olfact|sneez|sinus",
    "phys-pancreas": r"pancrea|insulin|glucagon|islet",
    "phys-skin": r"\bskin\b|sweat|melanin|sunburn|dermis",
    "phys-teeth": r"tooth|teeth|enamel|dental|fluoride",
    "physiology": r"physiolog|homeosta",
    "abbreviations": r"abbreviat|stands for",
    "terms-prefixes": r"prefix",
    "terms-suffixes": r"suffix",
    "terms-roots": r"\broot\b.*word|latin|greek",
    "ct": r"\bct\b|computed tomograph|hounsfield",
    "mri": r"\bmri\b|magnetic resonance",
    "nuclear": r"nuclear medicine|\bpet\b|isotope|radioactiv|technetium",
    "ultrasound": r"ultrasound|sonograph|doppler",
    "x-ray": r"x-ray|roentgen|radiograph",
}


# Shared banks (2 Dec 2026, owner): quizzes also borrow each other's questions. A question from another quiz joins this
# quiz's bank when it matches this quiz's topic keywords (same family only: conditions with conditions, anatomy with
# anatomy, physiology with physiology), and close cousins below share their whole sets.
RELATED = [("fatty-liver", "high-alt"), ("high-tsh", "hypothyroidism"), ("high-cholesterol", "heart-attack"),
           ("stroke", "atrial-fibrillation"), ("osteoporosis", "vitamin-d"), ("kidney-function", "high-potassium"), ("anaemia", "low-ferritin"), ("kidney-stones", "kidney-function")]  # near-synonyms only


def family(qid):
    for f in ("anat-", "phys-", "terms-"):
        if qid.startswith(f):
            return f
    return "img" if qid in ("ct", "mri", "nuclear", "ultrasound", "x-ray") else "cond"


def quiz_pool(pages):
    """Every single-section quiz page's own questions, in the bank format, tagged with the quiz they came from."""
    out = []
    for fp in pages:
        s = open(fp, encoding="utf-8").read()
        if s.count('<section class="qk"') != 1:
            continue
        m = re.search(r'<section class="qk"[^>]*data-id="([^"]+)"', s)
        if not m:
            continue
        qid = m.group(1)
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
        title = re.sub(r"<[^>]+>", "", h1.group(1)).strip() if h1 else qid
        href = "/" + os.path.relpath(os.path.dirname(fp), ROOT).replace(os.sep, "/") + "/"
        for chunk in s.split('<li class="qk-q"')[1:]:  # one chunk per question
            li = re.match(r'[^>]*data-a="(\d+)"[^>]*>', chunk)
            if not li:
                continue
            body = chunk.split("</details>")[0]
            # A question that leans on a picture or a case vignette cannot be
            # carried into another quiz's pool: the figure and the vignette are
            # left behind and the question arrives unanswerable ("What does this
            # PSMA PET/CT show?" with no scan). Leave those on their own page.
            if "<figure" in body or "qk-case" in body:
                continue
            q = re.search(r'<h3 class="qk-p">(.*?)</h3>', body, re.S)
            opts = re.search(r'<ol class="qk-opts"[^>]*>(.*?)</ol>', body, re.S)
            if not q or not opts:
                continue
            o = [html.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<li>(.*?)</li>", opts.group(1), re.S)]
            a = int(li.group(1))
            if a >= len(o) or len(o) < 4:
                continue
            why = re.search(r'<span class="why">(.*?)</span>', body, re.S)
            out.append({"q": html.unescape(re.sub(r"<[^>]+>", "", q.group(1))).strip(), "a": o[a], "w": [x for i, x in enumerate(o) if i != a][:3],
                        "e": html.unescape(re.sub(r"<[^>]+>", "", why.group(1))).strip() if why else "", "d": "2026-01-01",
                        "src": title, "from": qid, "href": href})
    return out


def kw_rx(rx):  # short whole words (iris, lens, ear, hip…) must not match longer words (Irish, lenses…)
    parts = rx.split("|")
    return "|".join(p + r"(?!\w)" if re.fullmatch(r"[a-z]{2,5}", p) else p for p in parts)


def norm(t):
    return re.sub(r"\W+", " ", (t or "").lower()).strip()


# Count wording (2 Dec 2026). A banked quiz plays min(PER_PLAY, own + past bank questions) in a shuffled order, so the
# page's "Twelve questions, easy to hard" wording went stale. sync_counts() rewrites the count and the order claim in
# the lede, meta/og/twitter descriptions and JSON-LD descriptions, and the question counts on the quiz hubs.
PER_PLAY = 15  # keep in step with PER_PLAY in assets/quizkit.js
WORDS = ["Zero", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve", "Thirteen",
         "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen", "Twenty", "Twenty-one", "Twenty-two",
         "Twenty-three", "Twenty-four", "Twenty-five", "Twenty-six", "Twenty-seven", "Twenty-eight", "Twenty-nine", "Thirty"]
NUM = r"(?:\d{1,2}|" + "|".join(sorted(WORDS[1:], key=len, reverse=True)) + r")"


def _say(tok, n):  # keep the page's style: digits stay digits, words stay words
    return str(n) if tok[0].isdigit() else WORDS[n]


def _fix_text(t, n):
    t = re.sub(r"\b(" + NUM + r") questions\b", lambda m: _say(m.group(1), n) + " questions", t)
    t = re.sub(r"\b(" + NUM + r") real ", lambda m: _say(m.group(1), n) + " questions, mostly real ", t)
    t = re.sub(r",? starting easy and getting harder", ", a fresh mix each play", t)
    t = t.replace(", easy to hard,", ", a fresh mix each play,").replace(", easy to hard:", ", a fresh mix each play:")
    t = t.replace(", easy to hard", ", a fresh mix each play").replace("Easy to hard.", "A fresh mix each play.")
    return t


def sync_page(s, n):
    s = re.sub(r'(<p class="lede">)(.*?)(</p>)', lambda m: m.group(1) + _fix_text(m.group(2), n) + m.group(3), s, count=1, flags=re.S)
    s = re.sub(r'(<meta (?:name|property)="(?:description|og:description|twitter:description)" content=")([^"]*)(")',
               lambda m: m.group(1) + _fix_text(m.group(2), n) + m.group(3), s)
    s = re.sub(r'("description": ?")([^"]*)(")', lambda m: m.group(1) + _fix_text(m.group(2), n) + m.group(3), s)
    return s


def sync_hubs(counts):
    """counts: {"/anatomy-quiz/heart/": 15, ...} for every single-quiz page. Updates the hub cards' "N questions"
    text and data-qk-n (the "Your best: x/N" score), and an "N questions each" line in a hub lede."""
    for hub in ("anatomy-quiz", "physiology-quiz"):
        fp = os.path.join(ROOT, hub, "index.html")
        if not os.path.exists(fp):
            continue
        s = open(fp, encoding="utf-8").read()
        seen = []

        def card(m):
            n = counts.get(m.group(1))
            if n is None:
                return m.group(0)
            seen.append(n)
            return re.sub(r'data-qk-n="\d+">\d+ questions', 'data-qk-n="%d">%d questions' % (n, n), m.group(0))
        t = re.sub(r'<a href="(/%s/[^"/]+/)"><b>[^<]*</b><span>[^<]*</span><small data-qk-best="[^"]*" data-qk-n="\d+">\d+ questions</small>' % hub, card, s)
        if seen:
            lo, hi = min(seen), max(seen)
            each = "%d questions each" % lo if lo == hi else "%d to %d questions each" % (lo, hi)
            t = re.sub(r"\b\d{1,2}(?: to \d{1,2})? questions each", each, t)
        if t != s:
            open(fp, "w", encoding="utf-8").write(t)


def sync_links(counts, pages):
    """Fact sheets' "Test yourself" boxes (quiz_links.py) say "(N questions)": keep N in step with what the quiz plays."""
    rx = re.compile(r'(<a href="(/[^"]*quiz/)"><b>[^<]*</b></a> \()(\d+)( questions\))')
    for fp in pages:
        s = open(fp, encoding="utf-8").read()
        if "<!-- quiz-link -->" not in s:
            continue
        t = rx.sub(lambda m: m.group(1) + str(counts.get(m.group(2), m.group(3))) + m.group(4), s)
        if t != s:
            open(fp, "w", encoding="utf-8").write(t)


def run():
    triv = json.load(open(os.path.join(ROOT, "triviosis", "quizzes.json")))
    pool = []
    for day in triv:
        for q in day.get("questions", []):
            if q.get("q") and q.get("a") and len(q.get("w") or []) >= 3 and not DATED.search(q["q"]):
                pool.append({"q": q["q"], "a": q["a"], "w": q["w"][:3], "e": q.get("e", ""), "d": day["date"],
                             "src": "Triviosis #%s" % day.get("number", "")})
    os.makedirs(OUT, exist_ok=True)
    pages = glob.glob(os.path.join(ROOT, "*", "index.html")) + glob.glob(os.path.join(ROOT, "*", "*", "index.html"))
    made = 0
    counts = {}
    qpool = quiz_pool(sorted(pages))
    rel = {}
    for x, y in RELATED:
        rel.setdefault(x, set()).add(y); rel.setdefault(y, set()).add(x)
    today = __import__("datetime").date.today().isoformat()
    for fp in sorted(pages):
        s = open(fp, encoding="utf-8").read()
        m = re.search(r'<section class="qk"([^>]*)data-id="([^"]+)"', s)
        if not m:
            continue
        if s.count('<section class="qk"') > 1:  # pages with several quiz sections (terminology) keep their fixed sets
            continue
        qid = m.group(2)
        rx = KW.get(qid)
        if not rx:
            continue
        own = {norm(x) for x in re.findall(r'<h3 class="qk-p">(.*?)</h3>', s)}
        r = re.compile(r"\b(?:" + kw_rx(rx) + r")", re.I)  # matches must start at a word boundary
        no = re.compile(NOT[qid], re.I) if qid in NOT else None
        def fits(q):
            blob = q["q"] + " " + q["a"]
            return r.search(blob) and not (no and no.search(blob))
        extra = [q for q in pool if norm(q["q"]) not in own and fits(q)]  # topic must be in the question or answer
        seen = own | {norm(q["q"]) for q in extra}
        for q in qpool:  # other quizzes' questions: close cousins share everything; same-family quizzes share on-topic ones
            k = norm(q["q"])
            if q["from"] == qid or k in seen:
                continue
            if q["from"] in rel.get(qid, ()) or (family(q["from"]) == family(qid) and fits(q)):
                extra.append({kk: v for kk, v in q.items() if kk != "from"}); seen.add(k)
        bank_attr = ' data-bank="/data/quizbank/%s.json"' % qid
        # 25 Dec 2026: this script used to own the bank file outright, rebuilding it from the
        # Triviosis pool and deleting it when the keywords matched too little. Questions written
        # by hand straight into a bank were therefore wiped on the next build, silently. A
        # harvested question always carries a date; a hand-written evergreen one does not, so
        # the undated ones are read back and kept, and they count towards keeping the bank.
        kept = []
        existing = os.path.join(OUT, qid + ".json")
        if os.path.exists(existing):
            try:
                prev = json.load(open(existing, encoding="utf-8")).get("extra", [])
                # 26 Dec 2026: key on the answer and the image too, not the question alone.
                # Image questions legitimately share a stem - "What does this X-ray show?" is
                # the whole question - so deduping on the stem collapsed thirty of them into one.
                def key(q):
                    return (norm(q.get("q", "")), norm(q.get("a", "")),
                            (q.get("img") or {}).get("url", ""))
                have = {key(q) for q in extra}
                for q in prev:
                    if not q.get("d") and key(q) not in have:
                        kept.append(q); have.add(key(q))
            except Exception:
                kept = []
        extra = kept + extra
        # the dated pool can hold the same question twice (a puzzle reused on another day),
        # so drop repeats here rather than leaving two identical questions in one bank
        dd_seen, dd = set(), []
        for q in extra:
            k = (norm(q.get("q", "")), norm(q.get("a", "")), (q.get("img") or {}).get("url", ""))
            if k in dd_seen:
                continue
            dd_seen.add(k); dd.append(q)
        extra = dd
        # 29 Dec 2026: a harvested question whose right answer is far longer than every
        # distractor is guessable without reading the question (STYLE.md, 26 Nov 2026).
        # The earlier fixing pass cleaned the bank files but not the daily puzzles they are
        # harvested from, so every rebuild quietly put them back and site_check's giveaway
        # ratchet rose from 0 to 251. Filter at harvest: the bank is derived content, so
        # this is the right place, and it cannot drift out of step again. Hand-written
        # questions on the quiz page itself are untouched.
        try:
            import giveaway_guard
            extra = [q for q in extra
                     if not (isinstance(q.get("a"), str) and isinstance(q.get("w"), list)
                             and giveaway_guard.is_giveaway(q["a"], q["w"]))]
        except Exception as e:
            print("  giveaway filter skipped: %s" % e)
        if len(extra) < MIN_EXTRA:
            t = s.replace(bank_attr, "")
            # 13 Dec 2026: dropping the bank used to leave the old JSON on disk. Nothing loaded it, but it
            # sat there going stale and showing up in audits as if it were live. Take it with us.
            stale = os.path.join(OUT, qid + ".json")
            if os.path.exists(stale):
                os.remove(stale)
        else:
            json.dump({"id": qid, "extra": extra}, open(os.path.join(OUT, qid + ".json"), "w"), ensure_ascii=False, separators=(",", ":"))
            t = s if bank_attr in s else s.replace('<section class="qk"', '<section class="qk"' + bank_attr, 1)
            made += 1
        nown = len(re.findall(r'<li class="qk-q"', t))
        if bank_attr in t and nown:
            n = min(PER_PLAY, nown + len([q for q in extra if q.get("d", "") <= today]))
            t = sync_page(t, n)
        else:
            n = nown
        counts["/" + os.path.relpath(os.path.dirname(fp), ROOT).replace(os.sep, "/") + "/"] = n
        if t != s:
            open(fp, "w", encoding="utf-8").write(t)
    sync_hubs(counts)
    sync_links(counts, pages)
    print("quiz_banks: %d banks" % made)


if __name__ == "__main__":
    run()
