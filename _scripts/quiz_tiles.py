# -*- coding: utf-8 -*-
"""Write the list the home page's Medical Quizzes row rotates through.

25 Dec 2026 (owner): "change Test what you know to Medical Quizzes - have squares for each
like the games but maybe rotate through them so each day has 3 new quizzes - 3 on mobile and
5 on desktop."

Built from the quiz pages themselves, so a new quiz joins the rotation as soon as it has been
stamped with an icon by quiz_icons.py. Writes MW_QUIZZES into assets/games.js between markers.
"""
import io
import json
import os
import re
import glob
import random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BEGIN, END = "/* QUIZZES:BEGIN", "/* QUIZZES:END */"


# 25 Dec 2026 (owner): "fun, niche, funny, sassy tag lines per topic to go under the title".
# They poke at the medicine, never at the patient. A quiz with no line here shows none, so the
# list can grow without the tiles looking half-finished.
TAGLINE = {
    "/sarcoidosis-quiz/": "Can you ACE it?",
    "/ecg-quiz/": "Read between the lines.",
    "/multiple-sclerosis-quiz/": "Lesions in time and space.",
    "/gout-quiz/": "The big toe knows.",
    "/coeliac-disease-quiz/": "Gluten for punishment.",
    "/addisons-disease-quiz/": "Low salt, high drama.",
    "/hyperthyroidism-quiz/": "Running hot.",
    "/hypothyroidism-quiz/": "Everything, but slower.",
    "/wilson-disease-quiz/": "Copper-bottomed.",
    "/psoriasis-quiz/": "Plaques and stares.",
    "/kidney-stones-quiz/": "This too shall pass.",
    "/sepsis-quiz/": "The hour that counts.",
    "/marfan-syndrome-quiz/": "Long story short.",
    "/x-ray-quiz/": "Fifty shades of grey.",
    "/ct-quiz/": "A slice at a time.",
    "/mri-quiz/": "Loud, slow, brilliant.",
    "/medical-terminology-quiz/": "It's all Greek. And Latin.",
    "/tropical-medicine-quiz/": "Souvenirs nobody wanted.",
    "/first-aid-quiz/": "Don't just stand there.",
    "/stroke-quiz/": "Time is brain.",
    "/adhd-quiz/": "Focus, for ten questions.",
    "/clinical-cases-quiz/": "Six lines, one diagnosis.",
    "/anaemia-quiz/": "Running low.",
    "/anatomy-quiz/bones/": "206, and counting.",
    "/anatomy-quiz/brain/": "Use it or lose it.",
    "/anatomy-quiz/circle-of-willis/": "Mind the gap.",
    "/anatomy-quiz/coronary-arteries/": "The widowmaker and friends.",
    "/anatomy-quiz/cranial-nerves/": "Twelve pairs, one mnemonic.",
    "/anatomy-quiz/dermatomes/": "Nipples at T4.",
    "/anatomy-quiz/digestive-system/": "Nine metres of it.",
    "/anatomy-quiz/ear/": "The three smallest bones.",
    "/anatomy-quiz/eye/": "Upside down, the whole time.",
    "/anatomy-quiz/head-and-neck/": "Crowded up here.",
    "/anatomy-quiz/heart/": "Four chambers, no waiting.",
    "/anatomy-quiz/lower-limb/": "The longest bone lives here.",
    "/anatomy-quiz/lungs/": "Three lobes right, two left.",
    "/anatomy-quiz/muscles/": "Over 600 to choose from.",
    "/anatomy-quiz/skull/": "Twenty-two bones, one puzzle.",
    "/anatomy-quiz/spine/": "Thirty-three, give or take.",
    "/anatomy-quiz/upper-limb/": "Eight carpal bones. Name them.",
    "/asthma-quiz/": "Take a deep breath.",
    "/atrial-fibrillation-quiz/": "Irregularly irregular.",
    "/atypical-presentations-quiz/": "The textbook never read this.",
    "/concussion-quiz/": "Head in the game.",
    "/copd-quiz/": "Breathe out. Slowly.",
    "/cushings-syndrome-quiz/": "Too much of a good steroid.",
    "/daily-medical-quiz/": "Ten minutes, zero stakes.",
    "/dementia-quiz/": "More than forgetting.",
    "/dosage-calculation-quiz/": "Decimal points matter.",
    "/eczema-quiz/": "Scratch that.",
    "/ehlers-danlos-syndrome-quiz/": "Bendy, and then some.",
    "/endometriosis-quiz/": "Seven years to a diagnosis.",
    "/epilepsy-quiz/": "More than one kind.",
    "/fatty-liver-quiz/": "The quiet one.",
    "/guillain-barre-syndrome-quiz/": "Ascending, and quickly.",
    "/haemochromatosis-quiz/": "Rusting from the inside.",
    "/heart-attack-quiz/": "Not always the chest.",
    "/heart-failure-quiz/": "The pump that won't.",
    "/high-alt-quiz/": "The liver's complaint.",
    "/high-blood-pressure-quiz/": "The silent one.",
    "/high-cholesterol-quiz/": "The good, the bad and the ugly.",
    "/high-potassium-quiz/": "Peaked T waves ahead.",
    "/high-tsh-quiz/": "The pituitary is shouting.",
    "/huntingtons-disease-quiz/": "Anticipation, in every sense.",
    "/ibs-quiz/": "Gut feelings.",
    "/infectious-diseases-quiz/": "Catching, isn't it?",
    "/kawasaki-disease-quiz/": "Five days of fever and counting.",
    "/kidney-function-quiz/": "Filtering the facts.",
    "/low-b12-quiz/": "Pins, needles and pallor.",
    "/low-ferritin-quiz/": "The stores are empty.",
    "/lupus-quiz/": "The great imitator.",
    "/medical-abbreviations-quiz/": "Alphabet soup, BD.",
    "/medical-specialty-quiz/": "Who would you refer to?",
    "/menopause-quiz/": "Hot takes.",
    "/migraine-quiz/": "Not just a headache.",
    "/myasthenia-gravis-quiz/": "Worse by the evening.",
    "/nuclear-medicine-quiz/": "Glow with the flow.",
    "/off-label-medicines-quiz/": "Not on the box.",
    "/osteoarthritis-quiz/": "Wear, tear and weather.",
    "/osteoporosis-quiz/": "Silent until it snaps.",
    "/pcos-quiz/": "More than the cysts.",
    "/perimenopause-quiz/": "The long run-up.",
    "/pharmacology-quiz/": "Side effects may include smugness.",
    "/physiology-quiz/": "How the body actually works.",
    "/pneumonia-quiz/": "Crackles and consolidation.",
    "/pots-quiz/": "Stand up, heart races.",
    "/rheumatoid-arthritis-quiz/": "Worse in the morning.",
    "/shingles-quiz/": "One dermatome, no crossing.",
    "/sleep-apnoea-quiz/": "Snoring is the least of it.",
    "/type-1-diabetes-quiz/": "Nothing to do with eating sugar.",
    "/type-2-diabetes-quiz/": "Insulin, ignored.",
    "/ultrasound-quiz/": "Just add gel.",
    "/uti-quiz/": "Burning questions.",
    "/vertigo-quiz/": "The room is spinning.",
    "/vitamin-d-quiz/": "Made by sunshine.",
    "/blood-tests-quiz/": "The range is not a verdict.",
}


# 25 Dec 2026 (owner): "Make all the quiz names on the home page fit one line." A tile is 88px
# wide inside its padding on a 360px phone, which is about twelve characters, so the word
# "Quiz" is dropped from the tile (the heading above already says Medical quizzes) and the
# longest topics get a shorter name here. The row then auto-shrinks anything still over.
SHORT = {
    "/medical-specialty-quiz/": "Which specialty",
    "/anatomy-quiz/lungs/": "Lungs",
    "/anatomy-quiz/digestive-system/": "Digestion",
    "/anatomy-quiz/head-and-neck/": "Head & neck",
    "/anatomy-quiz/heart/": "Heart",
    "/anatomy-quiz/brain/": "Brain",
    "/anatomy-quiz/skull/": "Skull",
    "/anatomy-quiz/muscles/": "Muscles",
    "/anatomy-quiz/bones/": "Bones",
    "/anatomy-quiz/ear/": "Ear",
    "/anatomy-quiz/eye/": "Eye",
    "/anatomy-quiz/spine/": "Spine",
    "/anatomy-quiz/lower-limb/": "Lower limb",
    "/anatomy-quiz/upper-limb/": "Upper limb",
    "/anatomy-quiz/coronary-arteries/": "Coronaries",
    "/anatomy-quiz/cranial-nerves/": "Cranial nerves",
    "/anatomy-quiz/circle-of-willis/": "Circle of Willis",
    "/anatomy-quiz/dermatomes/": "Dermatomes",
    "/kidney-function-quiz/": "Kidney function",
    "/ehlers-danlos-syndrome-quiz/": "Ehlers-Danlos",
    "/atypical-presentations-quiz/": "Atypical cases",
    "/medical-abbreviations-quiz/": "Abbreviations",
    "/medical-terminology-quiz/": "Terminology",
    "/off-label-medicines-quiz/": "Off-label",
    "/dosage-calculation-quiz/": "Dosages",
    "/rheumatoid-arthritis-quiz/": "Rheumatoid",
    "/cpr-and-first-aid-quiz/": "First aid",
    "/first-aid-quiz/": "First aid",
    "/high-blood-pressure-quiz/": "Blood pressure",
    "/high-cholesterol-quiz/": "Cholesterol",
    "/high-potassium-quiz/": "Potassium",
    "/infectious-diseases-quiz/": "Infections",
    "/atrial-fibrillation-quiz/": "AF",
    "/guillain-barre-syndrome-quiz/": "Guillain-Barr\u00e9",
    "/daily-medical-quiz/": "Daily quiz",
}


def short(title, slug):
    """A tile-sized name: drop the subtitle, keep 'quiz' on the end."""
    # a dash only ends the title when it is spaced like a subtitle separator; "Guillain-Barre"
    # and "Ehlers-Danlos" were being cut in half by the old pattern
    t = re.sub(r"\s*:.*$", "", title)
    t = re.sub(r"\s+[\u2013\u2014-]\s+.*$", "", t).strip()
    t = re.sub(r"\s*\(.*?\)\s*$", "", t).strip()
    if not re.search(r"quiz(zes)?$", t, re.I):
        t += " quiz"
    return t


def main():
    # 29 Dec 2026 (owner): the Clinical Case tile shipped with no tagline and nobody noticed,
    # because a missing entry just left the line blank and the tile short. A quiz without one
    # now fails the build instead of rendering a hole in the row.
    out = []
    missing = []
    files = sorted(glob.glob(os.path.join(ROOT, "*-quiz", "index.html")))
    files += sorted(glob.glob(os.path.join(ROOT, "anatomy-quiz", "*", "index.html")))
    for f in files:
        s = io.open(f, encoding="utf-8").read()
        # the imaging quizzes use the older .mw-qm-hero markup rather than the stamped one
        ic = (re.search(r'class="qk-hero" src="([^"]+)"', s)
              or re.search(r'class="mw-qm-hero" src="([^"]+)"', s))
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
        if not ic or not h1:
            continue
        url = "/" + os.path.relpath(os.path.dirname(f), ROOT).replace(os.sep, "/") + "/"
        title = re.sub(r"<[^>]+>", "", h1.group(1)).strip()
        # the hubs are not single quizzes; they have their own link under the row
        if url in ("/quizzes/", "/anatomy-quiz/"):
            continue
        # the tile drops "Quiz": the heading says Medical quizzes, and 88px is twelve characters
        name = SHORT.get(url) or re.sub(r"\s*quiz(zes)?$", "", short(title, url), flags=re.I).strip()
        # "Coeliac Disease" was still over at the smallest phone width even at the 9.5px floor.
        # Dropping a trailing Disease or Syndrome from the longer names costs nothing: nobody
        # reads "Coeliac" on a medical quiz tile and wonders which coeliac.
        if len(name) > 12:
            name = re.sub(r"\s+(disease|syndrome)$", "", name, flags=re.I)
        row = {"u": url, "n": name, "i": ic.group(1)}
        if TAGLINE.get(url):
            row["t"] = TAGLINE[url]
        else:
            missing.append(url)
        out.append(row)

    # Sorted by slug, a day's three would be alphabetical neighbours: Huntington's,
    # hyperthyroidism, hypothyroidism all at once. Interleave with a fixed seed so the stored
    # order is mixed but stable, and the daily window gives a spread of topics.
    out.sort(key=lambda x: x["u"])
    rnd = random.Random(20261225)
    rnd.shuffle(out)
    p = os.path.join(ROOT, "assets", "games.js")
    s = io.open(p, encoding="utf-8").read()
    block = (BEGIN + " - generated by _scripts/quiz_tiles.py, do not edit by hand */\n"
             "  window.MW_QUIZZES = " + json.dumps(out, ensure_ascii=False, separators=(",", ":")) + ";\n  " + END)
    if BEGIN in s:
        s = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END), lambda m: block, s, flags=re.S)
    else:
        s = s.replace("  /* COUNTS:BEGIN", "  " + block + "\n  /* COUNTS:BEGIN", 1)
    if missing:
        for u in missing:
            print("  FAIL no tagline for", u)
        raise SystemExit("%d quiz(zes) without a tagline; add them to TAGLINE above" % len(missing))
    io.open(p, "w", encoding="utf-8").write(s)
    print("quiz_tiles: %d quizzes, every one with a tagline" % len(out))


if __name__ == "__main__":
    main()
