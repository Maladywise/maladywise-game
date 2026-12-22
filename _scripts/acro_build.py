#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build Acrostasis puzzles and check them before writing.

22 Dec 2026 (owner): six clues a day; the first letters of the answers, read down, spell the
day's word. The build asserts that they actually do, and that no answer repeats the target or
another answer, because an acrostic whose initials do not spell anything is just a quiz.
"""
import io, json, os, sys, datetime, collections

DIFF = ['Genius', 'Easy', 'Easy', 'Medium', 'Medium', 'Hard', 'Hard']

# (target, payoff line, [(answer, clue), ...])
P = [
 ("SEPSIS", "Sepsis is a time-critical diagnosis: antibiotics within the hour change survival.", [
   ("SPLEEN", "Organ behind the stomach, often ruptured in blunt trauma"),
   ("EMBOLUS", "A clot that has travelled from where it formed"),
   ("PUPIL", "It gets smaller in bright light"),
   ("SUTURE", "Stitch that closes a wound"),
   ("INSULIN", "Pancreatic hormone that lowers blood sugar"),
   ("SHUNT", "Tube that diverts fluid, often brain to abdomen")]),
 ("STROKE", "Time is brain: every minute without treatment costs about 1.9 million neurons.", [
   ("SCALPEL", "The surgeon's blade"),
   ("THYROID", "Butterfly-shaped gland in the neck"),
   ("RETINA", "Light-sensitive layer at the back of the eye"),
   ("OEDEMA", "Swelling from fluid in the tissues"),
   ("KIDNEY", "Bean-shaped filter, one of a pair"),
   ("ENAMEL", "Hardest substance in the body")]),
 ("ASTHMA", "Reliever use is the warning sign: more than three canisters a year means poor control.", [
   ("ARTERY", "Vessel carrying blood away from the heart"),
   ("SPUTUM", "What a productive cough brings up"),
   ("TENDON", "Cord joining muscle to bone"),
   ("HEPARIN", "Injected blood thinner"),
   ("MARROW", "Where blood cells are made"),
   ("ANAEMIA", "Too few red cells, or too little haemoglobin")]),
 ("BIOPSY", "A biopsy answers what imaging can only suggest.", [
   ("BLADDER", "It holds the urine"),
   ("INCISOR", "Front cutting tooth"),
   ("OVARY", "It releases an egg each month"),
   ("PLACEBO", "Dummy treatment used as a comparison"),
   ("SPINE", "The column of vertebrae"),
   ("YAWN", "Involuntary deep breath, often catching")]),
 ("SUTURE", "Facial sutures come out at five days; the leg can need fourteen.", [
   ("STERNUM", "Breastbone"),
   ("ULCER", "A break in a surface that will not heal"),
   ("TRACHEA", "The windpipe"),
   ("URINE", "What the kidneys make"),
   ("RECTUM", "Last stretch of the large bowel"),
   ("EMBRYO", "The earliest stage after fertilisation")]),
 ("PULSE", "A pulse you cannot feel at the wrist but can at the neck suggests a systolic under 80.", [
   ("PLASMA", "The liquid part of blood"),
   ("ULNA", "Forearm bone on the little-finger side"),
   ("LARYNX", "The voice box"),
   ("SEPTUM", "The wall between two chambers or nostrils"),
   ("ECZEMA", "Itchy, inflamed, scaly skin")]),
 ("FEVER", "Fever within a year of the tropics is malaria until a blood film says otherwise.", [
   ("FEMUR", "The thigh bone"),
   ("ENZYME", "Protein that speeds up a reaction"),
   ("VERTIGO", "The room is spinning"),
   ("EPIDURAL", "Injection into the space around the spinal cord"),
   ("RASH", "What meningococcal disease must never be waited for")]),
 ("COUGH", "A cough lasting more than eight weeks is chronic and needs a chest X-ray.", [
   ("CORNEA", "Clear dome at the front of the eye"),
   ("OESOPHAGUS", "Tube from throat to stomach"),
   ("URETHRA", "It carries urine out of the body"),
   ("GLUCOSE", "The sugar measured in a finger-prick test"),
   ("HERNIA", "Something pushing through where it should not")]),
 ("NAUSEA", "Vomiting that is worse in the morning and relieved by nothing deserves a second look.", [
   ("NERVE", "It carries the signal"),
   ("ANTIBODY", "Protein that recognises an invader"),
   ("URETER", "Tube from kidney to bladder"),
   ("SCAPULA", "The shoulder blade"),
   ("EARDRUM", "It separates outer from middle ear"),
   ("ASPIRIN", "Willow-derived painkiller and blood thinner")]),
 ("OEDEMA", "Pitting to the knee, breathless lying flat: think heart rather than veins.", [
   ("OVULATION", "Release of the egg, mid-cycle"),
   ("ENDOCRINE", "The system of hormone-producing glands"),
   ("DIURETIC", "Tablet that makes you pass more urine"),
   ("EPILEPSY", "A tendency to recurrent seizures"),
   ("MELANIN", "Pigment that darkens skin"),
   ("ANTRUM", "Cavity, as in the stomach or sinus")]),
 ("ULCER", "A painless ulcer that will not heal is a cancer until a biopsy says otherwise.", [
   ("UTERUS", "The womb"),
   ("LIGAMENT", "It joins bone to bone"),
   ("CARTILAGE", "Smooth tissue capping a joint"),
   ("EPIDERMIS", "Outermost layer of skin"),
   ("RENAL", "Of the kidney")]),
 ("SPLEEN", "No spleen means lifelong pneumococcal cover and a low threshold for antibiotics.", [
   ("SYNOVIAL", "Type of joint with a lubricating membrane"),
   ("PERICARDIUM", "Sac around the heart"),
   ("LESION", "Any abnormal area of tissue"),
   ("EPIGLOTTIS", "Flap that stops food entering the airway"),
   ("ENDOSCOPE", "Camera on a tube, passed inside"),
   ("NEPHRON", "Filtering unit of the kidney")]),
 ("KIDNEY", "Kidneys can lose half their function with normal bloods and no symptoms at all.", [
   ("KERATIN", "Protein in hair and nails"),
   ("INSOMNIA", "Not being able to sleep"),
   ("DIALYSIS", "Machine that does the kidney's job"),
   ("NEURON", "The cell that carries the impulse"),
   ("EMBOLISM", "A blockage from something that travelled"),
   ("YOLK", "Nutrient store of an egg")]),
 ("MARROW", "A marrow biopsy comes from the back of the pelvis, not the breastbone, these days.", [
   ("MIGRAINE", "Headache with light sensitivity and nausea"),
   ("ANTIGEN", "What the immune system recognises"),
   ("RIBOSOME", "Where the cell builds its proteins"),
   ("RETINOL", "Vitamin A"),
   ("OXYTOCIN", "Hormone that drives labour contractions"),
   ("WARFARIN", "Rat poison turned blood thinner")]),
]
START = datetime.date(2027, 1, 1)


def build():
    out, bad, n = [], [], 1
    for i, (target, payoff, rows) in enumerate(P):
        initials = "".join(a[0] for a, c in rows)
        if initials != target:
            bad.append((target, "initials spell %s" % initials)); continue
        answers = [a for a, c in rows]
        if len(set(answers)) != len(answers):
            bad.append((target, "an answer repeats")); continue
        if target in answers:
            bad.append((target, "an answer is the target word")); continue
        d = START + datetime.timedelta(days=i)
        out.append({"date": d.isoformat(), "number": n, "difficulty": DIFF[(d.weekday() + 1) % 7],
                    "target": target, "payoff": payoff,
                    "rows": [{"a": a, "clue": c} for a, c in rows]})
        n += 1
    return out, bad


if __name__ == "__main__":
    pz, bad = build()
    for b in bad:
        print("REJECTED %s: %s" % b, file=sys.stderr)
    if bad:
        sys.exit(1)
    os.makedirs("acrostasis/puzzles", exist_ok=True)
    by = collections.defaultdict(list)
    for x in pz:
        by[x["date"][:7]].append(x)
    for ym, lst in by.items():
        io.open("acrostasis/puzzles/%s.json" % ym, "w", encoding="utf-8").write(json.dumps(lst, ensure_ascii=False, indent=1))
        print("acrostasis/puzzles/%s.json: %d puzzles, #%d-%d" % (ym, len(lst), lst[0]["number"], lst[-1]["number"]))
    print("targets:", ", ".join(x["target"] for x in pz))
