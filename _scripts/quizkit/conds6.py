# Condition quizzes, batch 6 (30 Nov 2026): infectious diseases, vitamin D, kidney function (eGFR).
# 12 questions each, easy to hard. First option correct. Facts match our fact sheets (/vitamin-d/, /blood-tests/low-egfr/).
from anat import Q
from conds import C

FAQ_ADV = ("Is this quiz medical advice?", "No. It’s general education. See your GP about your own symptoms or results.")
CONDS6 = []

def _cta(fact, name, game):
    return '<p class="qk-cta"><b>Want more?</b> Read the <a href="%s">%s page</a>, then try today’s %s.</p>' % (fact, name, game)
PNL = '<a href="/panelysis/">Panelysis</a> blood test puzzle'

ID = C("infectious-diseases", "Infectious Diseases", "🦠",
    "Free infectious diseases quiz: bacteria, viruses, fungi and parasites, antibiotics, vaccines, sepsis, TB, malaria and measles. A fresh mix every play.",
    "Bacteria, viruses, fungi and parasites: how they spread, what treats them, and the clues that matter. Each play mixes in past daily trivia, so no two rounds are the same.",
    [
        Q("Antibiotics treat infections caused by…", "Bacteria", ["Viruses", "Allergies", "Colds and flu"],
          "Antibiotics do nothing to viruses. Most sore throats, coughs and colds are viral and get better on their own."),
        Q("Which disease was declared eradicated worldwide in 1980?", "Smallpox", ["Polio", "Measles", "Malaria"],
          "Thanks to vaccination. Polio is close, but not there yet."),
        Q("How is malaria spread?", "Bites from infected mosquitoes", ["Contaminated water", "Coughing and sneezing", "Touching infected people"],
          "Malaria parasites live in red blood cells. Fever after travel to a malaria area needs a same-day test."),
        Q("Which infection is one of the most contagious known, with each case able to infect 12–18 others?", "Measles", ["Tuberculosis", "HIV", "Tetanus"],
          "That’s why about 95% vaccine coverage is needed to stop outbreaks."),
        Q("What does ‘MRSA’ stand for?", "Methicillin-resistant Staphylococcus aureus", ["Multiple respiratory syndrome A", "Major resistant strep A", "Mild recurrent skin abscess"],
          "A golden staph resistant to the usual penicillin-type antibiotics. Hand hygiene is the best defence."),
        Q("Sepsis is…", "A life-threatening body-wide reaction to an infection", ["A type of blood cancer", "A skin rash", "A food allergy"],
          "Warning signs include confusion, fast breathing, mottled skin and feeling the sickest you’ve ever felt. It’s an emergency."),
        Q("Which infection is treated with a combination of antibiotics for at least 6 months?", "Tuberculosis", ["Strep throat", "Urinary tract infection", "Impetigo"],
          "TB still kills more people each year than almost any other single infection worldwide."),
        Q("Which vaccine-preventable infection is known as the ‘100-day cough’?", "Whooping cough (pertussis)", ["Croup", "Diphtheria", "Mumps"],
          "Most dangerous for young babies. Vaccination in pregnancy protects newborns."),
        Q("Which is NOT a fungal infection?", "Impetigo", ["Tinea (ringworm)", "Thrush", "Pityriasis versicolor"],
          "Impetigo (school sores) is bacterial. Ringworm isn’t a worm at all: it’s a fungus."),
        Q("Which infection can cause a slapped-cheek rash in children?", "Parvovirus B19", ["Scarlet fever", "Chickenpox", "Rubella"],
          "Usually mild, but it matters in pregnancy and in people with some blood disorders."),
        Q("A bull’s-eye rash after a tick bite in parts of North America or Europe suggests…", "Lyme disease", ["Rocky Mountain spotted fever", "Malaria", "Dengue"],
          "Australia doesn’t have the Lyme bacterium, but local ticks can cause other illnesses such as Queensland tick typhus."),
        Q("Which bacterium is classically linked to stomach ulcers?", "Helicobacter pylori", ["Escherichia coli", "Clostridioides difficile", "Listeria"],
          "Its discovery by two Perth researchers, who proved it in part by one drinking it, won the 2005 Nobel Prize."),
    ],
    [("Do I need antibiotics for a cold?", "No. Colds are viral. Antibiotics won’t help and can cause side effects and resistance."),
     ("Why does the quiz change each time?", "Each round mixes these questions with past Malady Wise daily trivia on infections, so it’s different every play."),
     FAQ_ADV],
    cta='<p class="qk-cta"><b>Want more?</b> Try today’s <a href="/dxtective/">Dxtective</a> case or the <a href="/zebritis/">Zebritis</a> challenge.</p>')

VITD = C("vitamin-d", "Vitamin D", "☀️",
    "Free vitamin D quiz: sunlight, deficiency levels, supplements, who’s at risk, toxicity, rickets, and what vitamin D can and can’t do.",
    "Twelve questions, easy to hard, on vitamin D: how much sun you really need, who should supplement, and the claims the trials didn’t back up.",
    [
        Q("Where does most of our vitamin D come from?", "Sunlight on the skin", ["Milk", "Fruit and vegetables", "Bread"],
          "UVB light makes vitamin D in the skin. Food helps, but it’s hard to get enough from food alone."),
        Q("What is vitamin D’s main job?", "Helping the body use calcium for strong bones and muscles", ["Making red blood cells", "Fighting colds", "Storing iron"],
          "Without enough, children can get rickets and adults osteomalacia (soft bones)."),
        Q("In Australia, what blood level generally counts as vitamin D deficiency?", "Under 50 nmol/L", ["Under 150 nmol/L", "Under 5 nmol/L", "Under 500 nmol/L"],
          "Mild deficiency is 30–49 nmol/L. Lower levels need a bigger replacement dose."),
        Q("Who is at higher risk of low vitamin D?", "People who cover their skin or rarely go outside", ["People who drink lots of water", "People who eat lots of fruit", "Teenagers who play sport outdoors"],
          "Also people with darker skin, older people in residential care, and breastfed babies of mothers with low levels."),
        Q("Does sunscreen in everyday use cause vitamin D deficiency?", "Not usually: normal use still lets enough UV through", ["Yes, always", "Only SPF 15", "Only in children"],
          "Keep using sun protection when the UV index is 3 or above. You need minutes of sun, not a tan."),
        Q("Which food is one of the best natural sources of vitamin D?", "Oily fish such as salmon or sardines", ["Apples", "Rice", "Lettuce"],
          "Eggs and some fortified milks and spreads help a little too."),
        Q("In large trials, did vitamin D supplements in people with normal levels prevent cancer or heart disease?", "No", ["Yes, both", "Yes, cancer only", "Yes, heart disease only"],
          "Big studies such as VITAL and D-Health found no overall benefit. Supplements help people who are actually low."),
        Q("What usual daily dose is used for mild deficiency in adults?", "About 1,000–2,000 IU of vitamin D3", ["About 10 IU", "About 100,000 IU every day", "No supplement is ever needed"],
          "Doses are higher for lower levels, under a doctor’s guidance. Check with your GP or pharmacist."),
        Q("Taking far too much vitamin D can cause…", "High calcium", ["Low calcium", "Scurvy", "Night blindness"],
          "Toxicity is rare and almost always from very high-dose supplements, not sunshine."),
        Q("Why don’t you need to test vitamin D in everyone?", "Testing rarely changes care for people at normal risk", ["The test is dangerous", "Levels never change", "It’s not possible to measure"],
          "In Australia, Medicare only funds testing for people with specific risk factors."),
        Q("How long does it take for a supplement to bring a low level up?", "About 3 months", ["About 1 day", "About 1 week", "At least 5 years"],
          "Retesting too early gives a misleading result."),
        Q("Which form of vitamin D does the kidney activate into the hormone calcitriol?", "25-hydroxyvitamin D", ["Vitamin D2 directly", "Vitamin K", "Retinol"],
          "The blood test measures 25-hydroxyvitamin D, the storage form. The kidney turns it into active calcitriol."),
    ],
    [("Can I get enough vitamin D from a few minutes of sun?", "Most people at normal risk can. In summer, a few minutes on your arms most days is enough; in a southern winter, a bit longer around midday."),
     ("Should everyone take vitamin D?", "No. It helps people who are low or at high risk. Extra vitamin D on top of normal levels doesn’t prevent cancer or heart disease."),
     FAQ_ADV],
    cta=_cta("/vitamin-d/", "vitamin D deficiency", PNL))
VITD["fact"] = "/vitamin-d/"

KID = C("kidney-function", "Kidney Function (eGFR)", "🫘",
    "Free kidney function quiz: eGFR, creatinine, CKD stages, albumin in urine, medicines that affect the kidneys, and when to see a specialist.",
    "Twelve questions, easy to hard, on eGFR and kidney blood tests: what the numbers mean, the things that fool the test, and how to protect your kidneys.",
    [
        Q("What does eGFR estimate?", "How much blood your kidneys filter each minute", ["How much urine you make", "Your blood sugar", "Your kidney size"],
          "It’s calculated from creatinine, a muscle waste product, plus your age and sex."),
        Q("What eGFR is generally considered normal?", "Over 90", ["Under 15", "About 30", "Exactly 50"],
          "60–89 can be normal for an older adult. eGFR falls slowly with age."),
        Q("Chronic kidney disease means an eGFR under 60, or signs of kidney damage, for at least…", "3 months", ["3 days", "1 week", "5 years"],
          "One low result isn’t CKD. A repeat test is usually the first step."),
        Q("Which can cause a temporary dip in eGFR?", "Dehydration or a big meat meal", ["Drinking water", "A good night’s sleep", "Eating salad"],
          "So can creatine supplements and heavy exercise. Retest when well and hydrated."),
        Q("Which urine test helps detect early kidney damage?", "Albumin to creatinine ratio (ACR)", ["Urine colour chart", "Urine smell test", "Pregnancy test"],
          "Albumin leaking into urine can show damage even when eGFR is normal."),
        Q("Which two conditions are the commonest causes of chronic kidney disease?", "Diabetes and high blood pressure", ["Asthma and eczema", "Migraine and anxiety", "Gout and acne"],
          "Good control of both protects the kidneys."),
        Q("Which common painkillers should people with kidney disease generally avoid?", "Anti-inflammatories such as ibuprofen", ["Paracetamol at normal doses", "Heat packs", "Physiotherapy"],
          "Anti-inflammatories reduce blood flow to the kidneys. Paracetamol is usually the safer choice."),
        Q("Which ‘triple whammy’ combination is risky for the kidneys?", "An ACE inhibitor or sartan, a diuretic and an anti-inflammatory", ["Vitamin C, zinc and iron", "Paracetamol, water and rest", "Two different antibiotics"],
          "Together they can cause sudden kidney injury, especially when someone is dehydrated."),
        Q("At what eGFR is referral to a kidney specialist generally recommended?", "Under 30", ["Under 120", "Under 90", "Never"],
          "Also for a rapid fall, lots of albumin in the urine, or hard-to-control blood pressure."),
        Q("Why can eGFR be misleading in a very muscular bodybuilder?", "More muscle makes more creatinine, lowering the calculated eGFR", ["Muscle stops the kidneys working", "Protein shakes damage the test tube", "Exercise makes kidneys grow"],
          "A cystatin C test can help when creatinine is misleading."),
        Q("Which medicine class protects the kidneys in diabetes and CKD, beyond lowering sugar?", "SGLT2 inhibitors (the ‘flozins’)", ["Antibiotics", "Antihistamines", "Laxatives"],
          "Examples include empagliflozin and dapagliflozin. They slow kidney decline in many people with CKD."),
        Q("What is stage G5 chronic kidney disease?", "eGFR under 15: kidney failure", ["eGFR 60–89", "eGFR over 90", "Any kidney stone"],
          "Options include dialysis, a transplant or supportive care, planned well ahead with a kidney team."),
    ],
    [("Is a slightly low eGFR dangerous?", "Often not. Many results bounce back on a repeat test. CKD needs at least 3 months of low results or signs of damage."),
     ("Can I improve my kidney function?", "You can protect it: control blood pressure and diabetes, avoid regular anti-inflammatories, stay hydrated, and don’t smoke."),
     FAQ_ADV],
    cta=_cta("/blood-tests/low-egfr/", "low eGFR", PNL))
KID["fact"] = "/blood-tests/low-egfr/"

CONDS6 += [ID, VITD, KID]
