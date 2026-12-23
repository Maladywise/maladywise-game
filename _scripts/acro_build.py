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

 ("ANGINA", "Angina that comes on at rest, or with less effort than last week, is unstable until proven otherwise.", [
   ("AORTA", "Largest artery in the body"),
   ("NITRATE", "Spray under the tongue for chest pain"),
   ("GOITRE", "Visible swelling of the thyroid"),
   ("INCUS", "The anvil, middle of the three ear bones"),
   ("NEPHRITIS", "Inflammation of the kidney"),
   ("ASCITES", "Fluid collecting in the abdomen")]),
 ("PLACENTA", "Retained placenta is a leading cause of postpartum haemorrhage.", [
   ("PERINEUM", "Between the genitals and the anus"),
   ("LACTOSE", "Milk sugar some adults cannot digest"),
   ("ANTRUM", "Cavity in the stomach or a sinus"),
   ("CORNEA", "Clear dome at the front of the eye"),
   ("EPISTAXIS", "A nosebleed, properly named"),
   ("NEURALGIA", "Pain along the course of a nerve"),
   ("TENDON", "It joins muscle to bone"),
   ("ANAEMIA", "Too little haemoglobin")]),
 ("THYROID", "A single TSH picks up most thyroid disease; free T4 only matters once it is abnormal.", [
   ("TRACHEA", "The windpipe"),
   ("HAEMATOMA", "A collection of clotted blood"),
   ("YAWN", "Deep involuntary breath, famously catching"),
   ("RETINA", "Light-sensitive layer at the back of the eye"),
   ("OVARY", "It releases an egg each month"),
   ("INSULIN", "Pancreatic hormone that lowers blood sugar"),
   ("DIURETIC", "Tablet that makes you pass more urine")]),
 ("VERTIGO", "True vertigo is the room spinning, not light-headedness. The difference decides the work-up.", [
   ("VERTEBRA", "One bone of the spinal column"),
   ("ENZYME", "Protein that speeds a reaction up"),
   ("RHINITIS", "Inflamed, runny nasal lining"),
   ("TINNITUS", "Ringing in the ears"),
   ("ILEUM", "Last part of the small bowel"),
   ("GLAUCOMA", "Raised pressure damaging the optic nerve"),
   ("OEDEMA", "Swelling from fluid in the tissues")]),
 ("JAUNDICE", "Painless jaundice with weight loss is pancreatic cancer until imaging says otherwise.", [
   ("JEJUNUM", "Middle part of the small bowel"),
   ("ANTIBODY", "Protein that recognises an invader"),
   ("URAEMIA", "Waste building up when kidneys fail"),
   ("NAUSEA", "The feeling before vomiting"),
   ("DIGOXIN", "Foxglove-derived drug for the heart"),
   ("INCISOR", "Front cutting tooth"),
   ("CALCIUM", "Mineral measured with albumin"),
   ("EMBOLUS", "A clot that has travelled")]),
 ("ABDOMEN", "A rigid abdomen with rebound tenderness is a surgical referral, not a review next week.", [
   ("APPENDIX", "Blind-ended tube off the caecum"),
   ("BILIRUBIN", "Pigment that yellows the skin"),
   ("DUODENUM", "First part of the small bowel"),
   ("OMENTUM", "Fatty apron hanging over the bowel"),
   ("MELAENA", "Black, tarry, digested blood"),
   ("ENDOSCOPE", "Camera on a tube, passed inside"),
   ("NEPHRON", "Filtering unit of the kidney")]),
 ("MIGRAINE", "Aura, photophobia, nausea: migraine is a diagnosis, not a word for a bad headache.", [
   ("MYELIN", "Insulating sheath around a nerve fibre"),
   ("INSOMNIA", "Not being able to sleep"),
   ("GANGRENE", "Tissue death from lost blood supply"),
   ("RETINOL", "Vitamin A"),
   ("ANTIGEN", "What the immune system recognises"),
   ("INCUBATE", "To keep warm while something develops"),
   ("NEURON", "The cell that carries the impulse"),
   ("EPIDURAL", "Injection around the spinal cord")]),
 ("CATARACT", "Cataract surgery is the most commonly performed operation in the world.", [
   ("CORTISOL", "The stress hormone from the adrenal"),
   ("ARTERY", "It carries blood away from the heart"),
   ("TIBIA", "The shin bone"),
   ("ALVEOLUS", "Tiny air sac in the lung"),
   ("RECTUM", "Last stretch of the large bowel"),
   ("ABSCESS", "A walled-off collection of pus"),
   ("CORNEAL", "Of the clear front of the eye"),
   ("THROMBUS", "A clot formed where it sits")]),
 ("PNEUMONIA", "CURB-65 decides hospital or home: confusion, urea, respiratory rate, blood pressure, age 65.", [
   ("PLEURA", "Membrane lining the lung"),
   ("NOSTRIL", "One of a pair, divided by the septum"),
   ("EPIGLOTTIS", "Flap that stops food entering the airway"),
   ("URETHRA", "It carries urine out of the body"),
   ("MUCUS", "What the airway lining produces"),
   ("OXYGEN", "What the alveoli are for"),
   ("NEBULISER", "Machine that turns medicine into mist"),
   ("INHALER", "Puffer for asthma"),
   ("APNOEA", "A pause in breathing")]),

 ("ECZEMA", "Moisturiser is the treatment, not the add-on: most eczema fails on too little of it.", [
   ("EPIDERMIS", "Outermost layer of skin"),
   ("COLLAGEN", "Protein that gives skin its strength"),
   ("ZINC", "Mineral in barrier creams and taste"),
   ("EMOLLIENT", "A moisturiser, properly named"),
   ("MELANIN", "Pigment that darkens skin"),
   ("ALLERGEN", "What sets off the immune reaction")]),
 ("ANAEMIA", "Iron deficiency in a man or a post-menopausal woman means looking at the bowel.", [
   ("ALBUMIN", "Main protein in blood plasma"),
   ("NEUTROPHIL", "Commonest white cell, first to an infection"),
   ("ARTERIOLE", "The smallest artery"),
   ("ENDOCRINE", "The system of hormone-producing glands"),
   ("MARROW", "Where blood cells are made"),
   ("IRON", "What haemoglobin is built around"),
   ("ANTRAL", "Of a cavity in the stomach or sinus")]),
 ("GOITRE", "A goitre with a hoarse voice or difficulty swallowing needs imaging, not reassurance.", [
   ("GLUCOSE", "The sugar in a finger-prick test"),
   ("OVULATION", "Release of the egg, mid-cycle"),
   ("IODINE", "The element the thyroid concentrates"),
   ("TRACHEAL", "Of the windpipe"),
   ("RENIN", "Kidney enzyme that raises blood pressure"),
   ("ENAMEL", "Hardest substance in the body")]),
 ("SEIZURE", "A first seizure is a search for a cause. Check a glucose before anything else.", [
   ("SYNAPSE", "The gap a nerve signal crosses"),
   ("EPILEPSY", "A tendency to recurrent seizures"),
   ("INCONTINENCE", "Loss of bladder or bowel control"),
   ("ZYGOTE", "The cell made at fertilisation"),
   ("URAEMIA", "Waste building up when kidneys fail"),
   ("RETINA", "Light-sensitive layer at the back of the eye"),
   ("ELECTRODE", "What the EEG sticks to the scalp")]),
 ("TREMOR", "A tremor that stops when the hand is still and worsens on reaching is cerebellar, not Parkinson's.", [
   ("THALAMUS", "The brain's relay station"),
   ("RIGIDITY", "Stiffness felt throughout a limb's movement"),
   ("ETHANOL", "The alcohol in drinks"),
   ("MYOCLONUS", "A sudden brief muscle jerk"),
   ("OLFACTORY", "Of the sense of smell"),
   ("RECEPTOR", "What a hormone or drug binds to")]),
 ("CIRRHOSIS", "Cirrhosis is often silent until it decompensates: ascites, bleeding, or confusion.", [
   ("CHOLESTASIS", "Bile flow slowing or stopping"),
   ("INR", "Clotting ratio the liver controls"),
   ("RETICULOCYTE", "A young red blood cell"),
   ("RECTAL", "Of the last stretch of the bowel"),
   ("HEPATIC", "Of the liver"),
   ("OESOPHAGUS", "Tube from throat to stomach"),
   ("SPLENIC", "Of the organ behind the stomach"),
   ("ITCH", "What bile salts in the skin cause"),
   ("SPIDER", "___ naevus, a sign of liver disease")]),
 ("FRACTURE", "A scaphoid fracture can be invisible on the first X-ray and still kill the bone.", [
   ("FEMUR", "The thigh bone"),
   ("RADIUS", "Forearm bone on the thumb side"),
   ("ANKLE", "Joint between leg and foot"),
   ("CARTILAGE", "Smooth tissue capping a joint"),
   ("TRACTION", "Steady pull used to align a bone"),
   ("ULNA", "Forearm bone on the little-finger side"),
   ("REDUCTION", "Putting the broken ends back together"),
   ("ELEVATION", "Raising a limb to settle swelling")]),
 ("DELIRIUM", "Delirium is sudden, fluctuating and reversible. Dementia is none of those things.", [
   ("DOPAMINE", "Transmitter short in Parkinson's"),
   ("ELECTROLYTE", "Sodium, potassium and the rest"),
   ("LUMBAR", "Of the lower back"),
   ("INFECTION", "The commonest trigger of the condition above"),
   ("RESTRAINT", "What makes the condition above worse"),
   ("INSOMNIA", "Not being able to sleep"),
   ("URINARY", "Of the system that makes and stores urine"),
   ("MEDICATION", "The second commonest trigger")]),
 ("REFLUX", "Reflux with weight loss, anaemia or trouble swallowing is endoscopy, not a stronger tablet.", [
   ("RANITIDINE", "Withdrawn acid blocker"),
   ("ENDOSCOPY", "Camera test for the upper gut"),
   ("FUNDUS", "Top of the stomach, or back of the eye"),
   ("LARYNX", "The voice box"),
   ("ULCER", "A break in a surface that will not heal"),
   ("XIPHOID", "Small cartilage at the sternum's tip")]),
]
START = datetime.date(2026, 12, 22)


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
