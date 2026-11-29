#!/usr/bin/env python3
"""Quiz banks (30 Nov 2026). Every quiz page plays a fresh random set each time: its own questions plus past daily
Triviosis questions on the same topic. Writes data/quizbank/<quiz id>.json and adds data-bank to the quiz section.
Future Triviosis questions are included with their date and only used once that date has passed (filtered in quizkit.js).
Run after any quiz build or Triviosis update:  python3 _scripts/quiz_banks.py"""
import glob, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "quizbank")
MIN_EXTRA = 3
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
    "multiple-sclerosis": r"multiple sclerosis|\bms\b(?! word)|demyelinat|optic neuritis",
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


def kw_rx(rx):  # short whole words (iris, lens, ear, hip…) must not match longer words (Irish, lenses…)
    parts = rx.split("|")
    return "|".join(p + r"(?!\w)" if re.fullmatch(r"[a-z]{2,5}", p) else p for p in parts)


def norm(t):
    return re.sub(r"\W+", " ", (t or "").lower()).strip()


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
        extra = [q for q in pool if norm(q["q"]) not in own and r.search(q["q"] + " " + q["a"])]  # topic must be in the question or answer
        bank_attr = ' data-bank="/data/quizbank/%s.json"' % qid
        if len(extra) < MIN_EXTRA:
            t = s.replace(bank_attr, "")
        else:
            json.dump({"id": qid, "extra": extra}, open(os.path.join(OUT, qid + ".json"), "w"), ensure_ascii=False, separators=(",", ":"))
            t = s if bank_attr in s else s.replace('<section class="qk"', '<section class="qk"' + bank_attr, 1)
            made += 1
        if t != s:
            open(fp, "w", encoding="utf-8").write(t)
    print("quiz_banks: %d banks" % made)


if __name__ == "__main__":
    run()
