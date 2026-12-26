#!/usr/bin/env python3
"""Give every quiz an icon, reusing Mergeon's organs.

24 Dec 2026 (owner): quiz pages and quiz cards were text only. The organ drawings from
Mergeon already exist and already look like the site, so they are extracted to
assets/organs/*.svg (eleven of them) and joined by nine more drawn to match: skull, bone,
muscle, ear, nerve, pill, scan, gut, artery.

Matching is by keyword against the quiz's slug and its heading, longest keyword first, so
"coronary-arteries" beats "artery" and "x-ray" beats "ray". A quiz that matches nothing
gets the stethoscope-ish default rather than a wrong organ: an icon that argues with the
title is worse than a neutral one.

    python3 _scripts/quiz_icons.py          # stamp every quiz page and card
    python3 _scripts/quiz_icons.py --list   # show what each quiz would get
"""

import io
import os
import re
import sys
import glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT = "scan"

# longest first; first hit wins
MAP = [
    # Mergeon has eleven chain organs and thirty-one hidden finds; all forty-two are in
    # assets/organs/. Order matters, first match wins, so the specific keys come first.
    ("gout", "bigtoe"), ("bunion", "bigtoe"),
    ("osteoarthritis", "cartilage"), ("rheumatoid", "cartilage"), ("arthritis", "cartilage"),
    ("achilles", "tendon"), ("tendon", "tendon"), ("tendinopathy", "tendon"),
    ("kidney-stone", "kidneystone"), ("renal-colic", "kidneystone"),
    ("gallstone", "gallstone"), ("cholecystitis", "gallstone"),
    ("addisons", "adrenal"), ("cushings", "adrenal"), ("adrenal", "adrenal"),
    ("diabetes", "pancreas"), ("pancreatitis", "pancreas"), ("insulin", "pancreas"),
    ("thyroid", "thyroid"), ("tsh", "thyroid"), ("goitre", "thyroid"),
    ("sleep-apnoea", "lungs"), ("apnoea", "lungs"),
    ("sleep", "pineal"), ("insomnia", "pineal"), ("melatonin", "pineal"),
    ("tonsil", "tonsils"), ("sore-throat", "tonsils"), ("quinsy", "tonsils"),
    ("sinus", "nose"), ("rhinitis", "nose"), ("hay-fever", "nose"), ("nosebleed", "nose"),
    ("laryngitis", "larynx"), ("hoarse", "larynx"), ("croup", "larynx"),
    ("reflux", "oesophagus"), ("gord", "oesophagus"), ("dysphagia", "oesophagus"),
    ("coeliac", "smallint"), ("crohn", "smallint"), ("malabsorption", "smallint"),
    ("ibs", "colon"), ("colitis", "colon"), ("bowel", "colon"), ("constipation", "colon"),
    ("endometriosis", "uterus"), ("menopause", "uterus"), ("cervical", "uterus"),
    ("menstrual", "uterus"), ("pregnancy", "uterus"), ("fibroid", "uterus"),
    ("pcos", "ovary"), ("ovarian", "ovary"),
    ("prostate", "testicle"), ("testic", "testicle"), ("mens-health", "testicle"),
    ("lymphoma", "lymph"), ("glandular", "lymph"), ("lymph", "lymph"),
    ("multiple-sclerosis", "spinalcord"), ("spine", "spinalcord"), ("spinal", "spinalcord"),
    ("dermatome", "spinalcord"),
    ("dental", "tooth"), ("tooth", "tooth"), ("teeth", "tooth"),
    ("myasthenia", "muscle"), ("muscle", "muscle"), ("muscular", "muscle"),
    ("eczema", "skin"), ("psoriasis", "skin"), ("dermatitis", "skin"), ("acne", "skin"),
    ("rosacea", "skin"), ("urticaria", "skin"), ("melanoma", "skin"), ("shingles", "skin"),
    ("skin", "skin"), ("rash", "skin"), ("lupus", "skin"),
    ("diaphragm", "diaphragm"), ("hiccup", "diaphragm"), ("hernia", "diaphragm"),
    ("osteoporosis", "bone"), ("fracture", "bone"), ("vitamin-d", "bone"),
    ("first-aid", "bandage"), ("wound", "bandage"), ("burns", "bandage"),
    ("medical-specialty", "steth"), ("medical-terminology", "steth"),
    ("medical-abbreviations", "steth"), ("daily-medical", "steth"),

    # 26 Dec 2026 (owner): too many quizzes shared the brain, so two could sit side by
    # side in the homepage row looking like the same tile. Where a more specific organ
    # genuinely fits, it is used: skull for concussion, artery for stroke, nerve for
    # epilepsy. The row itself also refuses to show one icon twice in a set.
    ("circle-of-willis", "artery"), ("head-and-neck", "skull"), ("coeliac", "gut"),
    ("cushings", "pill"), ("adhd", "brain"), ("thyroid", "pill"), ("crohn", "gut"),
    ("ibs", "gut"), ("reflux", "stomach"), ("gallstone", "gallbladder"), ("stroke", "artery"),
    ("epilepsy", "nerve"), ("parkinson", "brain"), ("depression", "brain"), ("sleep", "lungs"),
    ("nuclear-medicine", "scan"), ("medical-terminology", "brain"), ("medical-specialty", "scan"),
    ("atrial-fibrillation", "heart"), ("heart-failure", "heart"), ("blood-pressure", "artery"),
    ("haemochromatosis", "liver"), ("fatty-liver", "liver"), ("osteoporosis", "bone"),
    ("osteoarthritis", "bone"), ("kidney-stones", "kidney"), ("multiple-sclerosis", "nerve"),
    ("type-1-diabetes", "pill"), ("off-label-medicines", "pill"), ("pharmacology", "pill"),
    ("physiology", "heart"), ("concussion", "skull"), ("dementia", "brain"), ("migraine", "brain"),
    ("menopause", "pill"), ("first-aid", "blood-drop"), ("ehlers-danlos", "bone"),
    ("kawasaki", "heart"), ("addisons", "pill"), ("hyperthyroid", "pill"), ("vitamin-d", "bone"),
    ("low-b12", "blood-drop"), ("anaemia", "blood-drop"), ("low-ferritin", "blood-drop"),
    ("high-alt", "liver"), ("tropical-medicine", "microbe"), ("pneumonia", "lungs"),
    ("sepsis", "microbe"), ("copd", "lungs"), ("asthma", "lungs"), ("uti", "bladder"),
    ("eczema", "microbe"), ("upper-limb", "bone"), ("lower-limb", "bone"),
    ("x-ray", "scan"), ("ultrasound", "scan"), ("mri", "scan"), ("ct", "scan"), ("ecg", "heart"),
    ("digestive", "gut"), ("abdomen", "gut"), ("stomach", "stomach"), ("liver", "liver"),
    ("kidney", "kidney"), ("bladder", "bladder"), ("lungs", "lungs"), ("lung", "lungs"),
    ("heart", "heart"), ("brain", "brain"), ("skull", "skull"), ("spine", "nerve"),
    ("nerve", "nerve"), ("muscle", "muscle"), ("bones", "bone"), ("bone", "bone"),
    ("eye", "eye"), ("ear", "ear"), ("gut", "gut"), ("blood", "blood-drop"),
    ("artery", "artery"), ("arteries", "artery"), ("infection", "microbe"), ("medicine", "pill"),
    ("infectious", "microbe"), ("infectious-diseases", "microbe"), ("shingles", "nerve"),
    ("guillain-barre", "nerve"), ("myasthenia", "muscle"), ("huntingtons", "spinalcord"),
    ("vertigo", "ear"), ("wilson", "liver"), ("sarcoidosis", "lungs"), ("gout", "bone"),
    ("rheumatoid", "bone"), ("arthritis", "bone"), ("marfan", "heart"), ("pots", "heart"),
    ("cholesterol", "artery"), ("potassium", "blood-drop"), ("tsh", "pill"), ("pcos", "pill"),
    ("diabetes", "pill"), ("dosage", "pill"), ("calculation", "pill"), ("abbreviations", "brain"),
    ("kidney-function", "kidney"), ("lupus", "microbe"), ("endometriosis", "gut"),
    ("atypical-presentations", "heart"),
]


# 24 Dec 2026 (owner): assets/mascots/quiz/ already held purpose-built quiz icons in the same
# house style (joint, pancreas, adrenal, skin, thyroid, uterus, the X-ray film, the probe),
# and forty pages were already using them. Prefer those; fall back to the Mergeon organs.
QUIZ_MASCOT = os.path.join(ROOT, "assets", "mascots", "quiz")
ALIAS_IC = {"bone": "bones", "muscle": "muscles", "scan": "scanner", "spinalcord": "spine",
            "cartilage": "joint", "womb": "uterus", "smallint": "stomach", "colon": "stomach"}


def icon_src(ic):
    """Served path for an icon name, preferring the quiz mascot of that name."""
    for n in (ALIAS_IC.get(ic, ic), ic):
        if os.path.isfile(os.path.join(QUIZ_MASCOT, n + ".svg")):
            return "/assets/mascots/quiz/" + n + ".svg"
    return "/assets/organs/" + ic + ".svg"


def icon_for(slug, title=""):
    """Whole-word matching. A plain substring test let the two-letter key "ct" match inside
    practice, function and infectious, which quietly sent the ECG quiz to the scan icon."""
    flat = re.sub(r"[^a-z0-9]+", " ", (slug + " " + title).lower()).strip()
    hay = " " + flat + " "
    for key, ic in MAP:
        k = re.sub(r"[^a-z0-9]+", " ", key)
        # short keys must be whole words; longer ones may sit inside a word, so that
        # "thyroid" still catches hyperthyroidism and hypothyroidism
        if (" " + k + " ") in hay or (len(k) > 4 and k in flat):
            return ic
    return DEFAULT


def quiz_pages():
    out = []
    for p in sorted(glob.glob(os.path.join(ROOT, "*-quiz", "index.html")) +
                    glob.glob(os.path.join(ROOT, "anatomy-quiz", "*", "index.html"))):
        rel = os.path.relpath(p, ROOT)
        out.append(("/" + os.path.dirname(rel).replace(os.sep, "/") + "/", p))
    return out


def stamp_page(url, path):
    """Put the icon beside the h1.

    A page that has already been stamped has its h1 wrapped and carries a
    style attribute, so the bare-h1 search below never matched it again and a
    change to the icon mapping could not reach the pages. Update the existing
    image in place instead, then fall through for pages not yet stamped.
    """
    s = io.open(path, encoding="utf-8").read()
    m0 = re.search(r'<img class="qk-hero" src="([^"]*)"', s)
    if m0:
        h = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
        want = icon_src(icon_for(url.strip("/").replace("/", "-"),
                                 re.sub(r"<[^>]+>", "", h.group(1)) if h else ""))
        if m0.group(1) == want:
            return False
        s = s[:m0.start(1)] + want + s[m0.end(1):]
        io.open(path, "w", encoding="utf-8").write(s)
        return True
    m = re.search(r"<h1>(.*?)</h1>", s, re.S)
    if not m:
        return False
    ic = icon_for(url.strip("/").replace("/", "-"), re.sub(r"<[^>]+>", "", m.group(1)))
    # the established pattern on the imaging quizzes: icon and h1 in one flex row, so the
    # icon does not sit on a line of its own above the title
    img = ('<div class="mw-sec-hero qk-head"><img class="qk-hero" src="%s" width="56" height="56" '
           'alt="" loading="lazy"><h1 style="margin:0">%s</h1></div>' % (icon_src(ic), m.group(1)))
    s = s[:m.start()] + img + s[m.end():]
    io.open(path, "w", encoding="utf-8").write(s)
    return ic


def stamp_cards(path, href_re):
    """Put a small icon inside each quiz card that has no image yet.

    The check looks at the whole anchor, not just its opening tag: /quizzes/ cards already
    carry a game mascot, and a first version of this matched only the <a ...> and gave every
    one of them a second icon."""
    if not os.path.exists(path):
        return 0
    s = io.open(path, encoding="utf-8").read()
    n = [0]

    def fix(m):
        whole, href = m.group(0), m.group(1)
        if "<img" in whole or "<svg" in whole:
            return whole
        label = re.search(r"<b>(.*?)</b>", whole)
        ic = icon_for(href.strip("/").replace("/", "-"), label.group(1) if label else "")
        n[0] += 1
        img = '<img class="qk-ic" src="%s" width="34" height="34" alt="" loading="lazy">' % icon_src(ic)
        return m.group(2) + img + whole[len(m.group(2)):]

    s = re.sub(r'(<a (?:class="[^"]*" )?href="(' + href_re + r')"[^>]*>).*?</a>',
               lambda m: fix_anchor(m, n), s, flags=re.S)
    if n[0]:
        io.open(path, "w", encoding="utf-8").write(s)
    return n[0]


def fix_anchor(m, n):
    whole, open_tag, href = m.group(0), m.group(1), m.group(2)
    if "<img" in whole or "<svg" in whole:
        return whole
    label = re.search(r"<b>(.*?)</b>", whole)
    ic = icon_for(href.strip("/").replace("/", "-"), label.group(1) if label else "")
    n[0] += 1
    img = '<img class="qk-ic" src="%s" width="34" height="34" alt="" loading="lazy">' % icon_src(ic)
    return open_tag + img + whole[len(open_tag):]


def main():
    pages = quiz_pages()
    if "--list" in sys.argv:
        for url, path in pages:
            s = io.open(path, encoding="utf-8").read()
            m = re.search(r"<h1>(.*?)</h1>", s, re.S)
            print("%-34s %s" % (url, icon_for(url.strip("/").replace("/", "-"),
                                              re.sub(r"<[^>]+>", "", m.group(1)) if m else "")))
        return
    done = sum(1 for url, path in pages if stamp_page(url, path))
    cards = stamp_cards(os.path.join(ROOT, "anatomy-quiz", "index.html"), r"/anatomy-quiz/[a-z0-9-]+/")
    cards += stamp_cards(os.path.join(ROOT, "quizzes", "index.html"), r"/[a-z0-9-]+-quiz/")
    print("quiz icons: %d pages, %d cards" % (done, cards))


if __name__ == "__main__":
    main()
