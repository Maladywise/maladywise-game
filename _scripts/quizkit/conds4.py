# Condition quizzes, batch 4 (29 Nov 2026): search-led blood test and liver quizzes. 12 questions each, easy to hard. First option correct.
# Facts match our fact sheets (/blood-tests/high-potassium/, /blood-tests/high-alt/, /fatty-liver/): UK Kidney Association
# hyperkalaemia guideline, American College of Gastroenterology liver test guideline, AASLD/EASL MASLD guidance.
from anat import Q
from conds import C

FAQ_ADV = ("Is this quiz medical advice?", "No. It’s general education. See your GP about your own symptoms or results.")
CONDS4 = []

def _cta(fact, name, game):
    return ('<p class="qk-cta"><b>Want more?</b> Read the <a href="%s">%s fact sheet</a>, then try today’s %s.</p>' % (fact, name, game))

HIGHK = C("high-potassium", "High Potassium", "🍌",
    "Free high potassium (hyperkalaemia) quiz: 12 questions on false highs, medicines, kidney disease, ECG changes, emergency treatment and the sick day rule.",
    "Twelve questions, easy to hard, on hyperkalaemia: why so many high results are false alarms, which medicines raise potassium, and what doctors do when it’s real.",
    [
        Q("What is a typical normal blood potassium range for adults?", "About 3.5–5.2 mmol/L", ["About 135–145 mmol/L", "About 0.5–1.2 mmol/L", "About 10–15 mmol/L"],
          "135–145 is sodium. Potassium lives mostly inside cells, so the blood level is small and tightly controlled by the kidneys."),
        Q("What is the commonest reason for an unexpected mildly high potassium?", "A haemolysed or delayed blood sample", ["Eating a banana that morning", "Drinking too much water", "A recent cold or flu"],
          "Burst red cells spill potassium into the tube. Many mild results are normal on a fresh repeat. One banana won’t do it."),
        Q("Which organ is most at risk from a truly high potassium?", "The heart", ["The liver", "The lungs", "The skin"],
          "High potassium upsets the heart’s electrical system and can cause a dangerous rhythm, sometimes without warning."),
        Q("Which blood pressure medicine commonly raises potassium?", "Spironolactone", ["Furosemide", "Amlodipine", "Hydrochlorothiazide"],
          "Spironolactone, ACE inhibitors and sartans all hold on to potassium. Furosemide and thiazides tend to lower it."),
        Q("Why can ‘low-salt’ salt substitutes be risky for some people?", "Many are made of potassium chloride", ["They contain hidden sugar", "They are high in iodine", "They contain caffeine"],
          "Fine for most people, but risky with kidney disease or potassium-raising medicines."),
        Q("Which long-term condition is the biggest risk for true hyperkalaemia?", "Chronic kidney disease", ["Asthma", "Osteoarthritis", "Migraine"],
          "The kidneys remove most of the potassium we eat. Risk climbs as kidney function falls, especially in stage 4–5."),
        Q("Under the UK Kidney Association bands, what level is ‘severe’ hyperkalaemia?", "6.5 mmol/L or more", ["5.3 mmol/L or more", "5.8 mmol/L or more", "8.0 mmol/L or more"],
          "Mild is 5.5–5.9, moderate 6.0–6.4, severe 6.5 or more. Severe needs hospital assessment straight away."),
        Q("Which ECG change is a classic early sign of high potassium?", "Tall, peaked T waves", ["A long QT interval", "Deep Q waves", "A delta wave"],
          "As it climbs: flattened P waves, a wide QRS, then a ‘sine wave’ pattern before arrest. A normal ECG doesn’t rule out danger."),
        Q("In an emergency, what does IV calcium do in hyperkalaemia?", "Protects the heart, without lowering potassium", ["Pulls potassium into the bones", "Makes the kidneys excrete potassium", "Neutralises potassium in the blood"],
          "Calcium steadies heart cell membranes within minutes. Other treatments then actually lower the level."),
        Q("Why is insulin given with glucose for high potassium?", "Insulin pushes potassium into cells", ["Insulin makes the kidneys excrete it", "Glucose binds potassium in the gut", "Both stop the body absorbing it"],
          "Glucose is there to prevent a hypo. Nebulised salbutamol shifts potassium into cells the same way."),
        Q("Which antibiotic is known for raising potassium, especially with ACE inhibitors?", "Trimethoprim", ["Amoxicillin", "Doxycycline", "Azithromycin"],
          "It blocks potassium excretion in the kidney, like the diuretic amiloride. Worth a check in older people on ACE inhibitors."),
        Q("High potassium with low sodium and low blood pressure suggests which hormone problem?", "Addison’s disease (adrenal insufficiency)", ["An overactive thyroid", "Cushing’s syndrome", "Type 1 diabetes in remission"],
          "Without aldosterone the kidneys lose sodium and keep potassium. An adrenal crisis is an emergency."),
    ],
    [("Can bananas cause high potassium?", "Not in people with healthy kidneys. Diet only matters much with advanced kidney disease, where a dietitian can help."),
     ("What is the sick day rule?", "If you’re vomiting, have diarrhoea or can’t keep fluids down, ask your GP or pharmacist whether to pause ACE inhibitors, sartans and diuretics until you’re eating and drinking again."),
     FAQ_ADV],
    cta=_cta("/blood-tests/high-potassium/", "high potassium", '<a href="/panelysis/">Panelysis</a> blood test puzzle'))
HIGHK["fact"] = "/blood-tests/high-potassium/"

HIGHALT = C("high-alt", "High ALT", "🧪",
    "Free high ALT (SGPT) quiz: 12 questions on liver blood tests, fatty liver, alcohol, medicines, supplements, exercise and when a high ALT is urgent.",
    "Twelve questions, easy to hard, on ALT and the liver panel: what a raised result usually means, the patterns doctors look for, and what brings it down.",
    [
        Q("Where is ALT mostly found?", "Inside liver cells", ["In red blood cells", "In the kidneys", "In bone"],
          "When liver cells are irritated, ALT leaks into the blood. It’s the most liver-specific of the liver enzymes."),
        Q("What is the old name for ALT, still seen on some reports?", "SGPT", ["SGOT", "GGT", "ALP"],
          "SGOT is the old name for AST. If your report says SGPT, it’s the same test as ALT."),
        Q("What is the commonest cause of a mildly raised ALT?", "Fatty liver (MASLD)", ["Hepatitis A", "Gallbladder cancer", "Wilson disease"],
          "Fatty liver travels with weight, type 2 diabetes and high triglycerides. Alcohol and medicines come next."),
        Q("An AST more than twice the ALT is a classic clue to…", "Alcohol-related liver disease", ["Fatty liver from weight", "Gallstones", "Hepatitis B"],
          "In most other liver problems ALT is higher than AST."),
        Q("Which harmless activity can push ALT and AST up for several days?", "A hard workout or heavy weights", ["A long sleep", "Drinking water", "A hot shower"],
          "Both enzymes are in muscle too. Skip hard training for a few days before a repeat test."),
        Q("Which supplement is a well-known cause of liver injury?", "Green tea extract", ["Vitamin C", "Fish oil", "Magnesium"],
          "Concentrated extracts, not the drink. Turmeric supplements and bodybuilding products are other culprits. Tell your GP everything you take."),
        Q("A raised bilirubin with otherwise normal liver tests is often…", "Gilbert’s syndrome, which is harmless", ["Early liver failure", "A bile duct cancer", "Hepatitis C"],
          "A common inherited quirk in how bilirubin is processed. It often shows up when fasting or unwell."),
        Q("Which tests show how well the liver is working, rather than how irritated it is?", "Albumin and INR (clotting)", ["ALT and AST", "GGT and ALP", "Sodium and potassium"],
          "The liver makes albumin and clotting proteins. These fall late, in serious liver disease."),
        Q("Can people with fatty liver keep taking statins?", "Yes: they’re usually safe and protect the heart", ["No: statins must always stop if ALT rises", "Only if ALT is perfectly normal", "Only for a maximum of 3 months"],
          "A small ALT rise on a statin is common and rarely harmful. Heart disease is the main risk in fatty liver."),
        Q("Which antibiotic is a classic cause of drug-induced liver injury?", "Amoxicillin-clavulanate", ["Phenoxymethylpenicillin", "Cefalexin", "Topical mupirocin"],
          "Often weeks after the course, with jaundice and itch. Report any recent antibiotic to your doctor."),
        Q("An ALT in the thousands most suggests…", "Acute hepatitis, paracetamol overdose or poor liver blood flow", ["Fatty liver from weight", "Gilbert’s syndrome", "A recent fatty meal"],
          "Very high ALT is urgent. Chronic hepatitis B or C often causes only small rises, so size doesn’t always match seriousness."),
        Q("For fatty liver, how much weight loss often brings ALT back to normal?", "About 7–10% of body weight", ["About 1% of body weight", "At least 40% of body weight", "Weight makes no difference"],
          "Slow and steady. Regular exercise lowers liver fat even before the scales move."),
    ],
    [("Is an ALT of 60 dangerous?", "It’s mildly raised and not dangerous in itself, but it deserves a cause. Your GP may check for hepatitis, iron overload and fatty liver."),
     ("Should I stop my medicines if my ALT is high?", "Not without advice. Some medicines matter more than a small ALT rise. Do bring a list of every supplement you take."),
     FAQ_ADV],
    cta=_cta("/blood-tests/high-alt/", "high ALT", '<a href="/panelysis/">Panelysis</a> blood test puzzle'))
HIGHALT["fact"] = "/blood-tests/high-alt/"

MASLD = C("fatty-liver", "Fatty Liver", "🩺",
    "Free fatty liver (MASLD) quiz: 12 questions on the new name, symptoms, FibroScan, FIB-4, weight loss, alcohol, coffee and new treatments.",
    "Twelve questions, easy to hard, on metabolic dysfunction-associated steatotic liver disease: who gets it, how scarring is checked, and what actually reverses it.",
    [
        Q("What is the new name for non-alcoholic fatty liver disease (NAFLD)?", "MASLD", ["NASH", "PBC", "ALD"],
          "Metabolic dysfunction-associated steatotic liver disease. The name now points at the cause: metabolism, not the absence of alcohol."),
        Q("What symptoms do most people with fatty liver have?", "None", ["Yellow skin", "Constant vomiting", "Severe itch"],
          "It’s usually found by accident on a blood test or scan. Jaundice and swelling are late signs."),
        Q("Which condition most often travels with fatty liver?", "Type 2 diabetes", ["Asthma", "Gout", "Migraine"],
          "Also obesity, high blood pressure and high triglycerides. People with type 2 diabetes should have their liver checked."),
        Q("What does a FibroScan measure?", "Liver stiffness, a sign of scarring", ["Liver blood flow", "The amount of iron in the liver", "Liver size only"],
          "A quick, painless ultrasound-based scan. Stiffer liver means more scarring (fibrosis)."),
        Q("Which blood score is often used first to estimate liver scarring?", "FIB-4", ["CHA₂DS₂-VA", "HbA1c", "eGFR"],
          "It uses age, AST, ALT and platelets. A low score is reassuring; a higher one leads to a FibroScan."),
        Q("Which stage of fatty liver can’t fully reverse?", "Cirrhosis", ["Simple fat (steatosis)", "Inflammation (MASH)", "Mild scarring"],
          "Fat and inflammation can reverse, and early scarring can improve. Cirrhosis is permanent, though it can be kept stable."),
        Q("What is the most common cause of death in people with fatty liver?", "Heart and blood vessel disease", ["Liver cancer", "Liver failure", "Kidney failure"],
          "That’s why blood pressure, cholesterol and diabetes care matter as much as the liver."),
        Q("How much weight loss may reverse liver inflammation and scarring?", "7–10% or more", ["1–2%", "Weight loss doesn’t help", "Only surgery-level loss of 50%"],
          "Over 10% can clear fat and inflammation. Slow, steady loss is better than crash diets."),
        Q("Which drink is linked with less liver scarring in large studies?", "Coffee", ["Fruit juice", "Energy drinks", "Soft drink"],
          "Observational studies, not trials, but consistent. Juice counts as a sugary drink, which you’re advised to cut."),
        Q("Can people of healthy weight get fatty liver?", "Yes, especially with diabetes, high triglycerides or certain genes", ["No, it only happens with obesity", "Only children can", "Only heavy drinkers can"],
          "‘Lean MASLD’ is common in some populations, including people of Asian background."),
        Q("What does the term MetALD describe?", "MASLD plus drinking more than low-risk amounts", ["Fatty liver in children", "Liver cancer from fat", "Fatty liver after surgery"],
          "Two hits on the same liver. Drinking less helps both."),
        Q("Resmetirom, approved in the US in 2024, was the first medicine specifically for…", "MASH with moderate to advanced scarring", ["Gallstones", "Hepatitis C", "Liver cancer"],
          "It isn’t on the PBS. GLP-1 medicines such as semaglutide also improve MASH in trials, largely through weight loss."),
    ],
    [("Is fatty liver reversible?", "In the early stages, yes. Losing 7–10% of body weight, moving more and cutting alcohol can reverse fat and inflammation."),
     ("Do liver detoxes work?", "No good evidence. Your liver is the detox. Spend the money on walking shoes."),
     FAQ_ADV],
    cta=_cta("/fatty-liver/", "fatty liver", '<a href="/dxtective/">Dxtective</a> case'))
MASLD["fact"] = "/fatty-liver/"

CONDS4 += [HIGHK, HIGHALT, MASLD]
