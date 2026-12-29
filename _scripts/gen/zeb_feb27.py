# -*- coding: utf-8 -*-
"""Zebritis prompts for February 2027. Five a day plus a spare, taken in order.

Rarity: 1 everyone names it, 3 fairly well known, 6 less so, 10 obscure, 20 the unicorn
(exactly one per prompt, the rarest answer on the list).
"""

def P(q, note, src, *answers):
    out = []
    for a in answers:
        name, rar = a[0], a[1]
        alts = list(a[2]) if len(a) > 2 else []
        out.append([name, rar, alts, src])
    return {"q": q, "note": note, "a": out}

POOL = [
 P("Name a classic sign of basal skull fracture",
   "Four signs, none of which need a scan to spot, and all of which mean the scan is urgent.",
   "Basilar skull fracture",
   ("Raccoon eyes", 3, ["panda eyes", "periorbital ecchymosis", "periorbital bruising"]),
   ("Battle's sign", 3, ["battle sign", "mastoid ecchymosis"]),
   ("CSF rhinorrhoea", 6, ["csf leak from nose", "csf rhinorrhea"]),
   ("CSF otorrhoea", 6, ["csf leak from ear", "csf otorrhea"]),
   ("Haemotympanum", 10, ["hemotympanum", "blood behind the eardrum"]),
   ("Cranial nerve palsy", 20, ["facial nerve palsy", "seventh nerve palsy"])),

 P("Name one of the five types of shock",
   "Hypovolaemic, cardiogenic, obstructive, distributive and the one everybody forgets.",
   "Shock (circulatory)",
   ("Hypovolaemic shock", 1, ["hypovolemic", "hypovolaemia", "blood loss shock"]),
   ("Cardiogenic shock", 1, ["cardiogenic"]),
   ("Obstructive shock", 3, ["obstructive"]),
   ("Distributive shock", 3, ["distributive", "septic shock", "sepsis"]),
   ("Anaphylactic shock", 3, ["anaphylaxis"]),
   ("Neurogenic shock", 6, ["neurogenic", "spinal shock"]),
   ("Endocrine shock", 20, ["adrenal crisis shock", "endocrinologic shock"])),

 P("Name a fat-soluble vitamin",
   "A, D, E and K. They store in the liver and fat, which is why you can overdose on them and not on vitamin C.",
   "Fat-soluble vitamins",
   ("Vitamin A", 1, ["retinol", "a"]), ("Vitamin D", 1, ["cholecalciferol", "d"]),
   ("Vitamin E", 3, ["tocopherol", "e"]), ("Vitamin K", 3, ["phylloquinone", "k"]),
   ("Retinoic acid", 10, []), ("Menaquinone", 20, ["vitamin k2", "k2"])),

 P("Name a cause of a raised anion gap metabolic acidosis",
   "The old mnemonic MUDPILES, minus the bits that have fallen out of use.",
   "High anion gap metabolic acidosis",
   ("Lactic acidosis", 1, ["lactate", "lactic acid"]),
   ("Diabetic ketoacidosis", 1, ["dka", "ketoacidosis", "ketones"]),
   ("Kidney failure", 3, ["uraemia", "uremia", "renal failure"]),
   ("Methanol", 6, ["methanol poisoning"]),
   ("Ethylene glycol", 6, ["antifreeze"]),
   ("Salicylate poisoning", 6, ["aspirin overdose", "salicylates"]),
   ("Paracetamol (pyroglutamic acidosis)", 20, ["pyroglutamic acid", "5-oxoproline", "acetaminophen"])),

 P("Name a tick-borne disease",
   "Ticks carry more human disease than any arthropod except the mosquito.",
   "Tick-borne disease",
   ("Lyme disease", 1, ["lyme", "borreliosis"]),
   ("Rocky Mountain spotted fever", 3, ["rmsf"]),
   ("Tick paralysis", 6, []),
   ("Babesiosis", 6, ["babesia"]),
   ("Anaplasmosis", 10, ["anaplasma", "human granulocytic anaplasmosis"]),
   ("Tick-borne encephalitis", 6, ["tbe"]),
   ("Queensland tick typhus", 10, ["rickettsia australis"]),
   ("Alpha-gal syndrome", 20, ["alpha gal", "mammalian meat allergy", "red meat allergy"])),

 P("Name a drug class that can cause acute kidney injury",
   "Most hospital-acquired kidney injury is a drug chart problem, not a kidney problem.",
   "Acute kidney injury",
   ("NSAIDs", 1, ["anti-inflammatories", "ibuprofen", "nsaid"]),
   ("ACE inhibitors", 1, ["ace inhibitor", "ramipril", "perindopril"]),
   ("Angiotensin receptor blockers", 3, ["arb", "sartans", "candesartan"]),
   ("Aminoglycosides", 6, ["gentamicin", "tobramycin"]),
   ("Diuretics", 3, ["frusemide", "furosemide", "thiazide"]),
   ("Contrast media", 6, ["iodinated contrast", "contrast"]),
   ("Calcineurin inhibitors", 10, ["ciclosporin", "tacrolimus", "cyclosporine"]),
   ("Lithium", 20, [])),

 P("Name a live attenuated vaccine",
   "Live vaccines are the ones you cannot give to someone significantly immunosuppressed.",
   "Attenuated vaccine",
   ("Measles, mumps and rubella", 1, ["mmr", "measles", "mumps", "rubella"]),
   ("Varicella", 3, ["chickenpox", "chicken pox"]),
   ("Rotavirus", 3, ["rota"]),
   ("Yellow fever", 6, []),
   ("BCG", 6, ["bacille calmette-guerin", "tuberculosis vaccine"]),
   ("Oral polio vaccine", 6, ["opv", "sabin"]),
   ("Zostavax (live zoster)", 10, ["live shingles vaccine", "zostavax"]),
   ("Typhoid oral vaccine", 20, ["ty21a", "oral typhoid"])),

 P("Name a cause of clubbing of the fingers",
   "Not a COPD finding. In a breathless smoker it means look harder.",
   "Nail clubbing",
   ("Lung cancer", 1, ["bronchial carcinoma", "cancer of the lung"]),
   ("Bronchiectasis", 3, []),
   ("Cystic fibrosis", 3, ["cf"]),
   ("Pulmonary fibrosis", 3, ["interstitial lung disease", "ild"]),
   ("Infective endocarditis", 6, ["endocarditis"]),
   ("Inflammatory bowel disease", 6, ["crohn's", "ulcerative colitis", "ibd"]),
   ("Cirrhosis", 6, ["liver cirrhosis"]),
   ("Cyanotic heart disease", 10, ["congenital heart disease"]),
   ("Thyroid acropachy", 20, ["acropachy", "graves acropachy"])),

 P("Name a part of the brainstem",
   "Three parts, top to bottom, and every cranial nerve but two leaves from one of them.",
   "Brainstem",
   ("Midbrain", 1, ["mesencephalon"]), ("Pons", 1, []), ("Medulla oblongata", 1, ["medulla"]),
   ("Cerebral peduncle", 6, ["peduncles"]), ("Tegmentum", 10, []),
   ("Tectum", 10, ["quadrigeminal plate"]), ("Olive", 20, ["inferior olive", "olivary body"])),

 P("Name a complication of long-term corticosteroid use",
   "The reason a steroid script comes with a plan to stop it.",
   "Corticosteroid",
   ("Osteoporosis", 1, ["bone loss", "thin bones"]),
   ("Weight gain", 1, ["central obesity", "cushingoid"]),
   ("Diabetes", 1, ["high blood sugar", "steroid diabetes", "hyperglycaemia"]),
   ("Adrenal suppression", 3, ["adrenal insufficiency", "adrenal crisis"]),
   ("Cataract", 3, ["cataracts"]),
   ("Skin thinning", 3, ["bruising", "skin atrophy"]),
   ("Avascular necrosis", 6, ["osteonecrosis", "avn"]),
   ("Glaucoma", 6, []),
   ("Proximal myopathy", 10, ["steroid myopathy", "muscle weakness"]),
   ("Posterior subcapsular cataract", 20, ["psc cataract"])),
]
