# Dxtective answers without fact sheets, batch O (11 Dec 2026).
# Run: python3 _scripts/gen_sheets.py _scripts/sheets/dx_dec26o.py
T1D = ("Holt RIG et al. The management of type 1 diabetes in adults: a consensus report by the ADA and EASD. Diabetologia 2021;64:2609-52", "https://doi.org/10.1007/s00125-021-05568-3")
HUS = ("Fakhouri F, Zuber J, Fremeaux-Bacchi V, Loirat C. Haemolytic uraemic syndrome. Lancet 2017;390:681-96", "https://doi.org/10.1016/S0140-6736(17)30062-4")
WE = ("Galvin R et al. EFNS guidelines for diagnosis, therapy and prevention of Wernicke encephalopathy. Eur J Neurol 2010;17:1408-18", "https://doi.org/10.1111/j.1468-1331.2010.03153.x")
KFD = ("Perry AM, Choi SM. Kikuchi-Fujimoto disease: a review. Arch Pathol Lab Med 2018;142:1341-6", "https://doi.org/10.5858/arpa.2018-0219-RA")
EP = ("American College of Obstetricians and Gynecologists. ACOG practice bulletin no. 193: tubal ectopic pregnancy. Obstet Gynecol 2018;131:e91-103", "https://doi.org/10.1097/AOG.0000000000002560")
LEG = ("Chahin A, Opal SM. Severe pneumonia caused by Legionella pneumophila: differential diagnosis and therapeutic considerations. Infect Dis Clin North Am 2017;31:111-21", "https://doi.org/10.1016/j.idc.2016.10.009")
PA = ("Lin CH et al. Aldosterone-to-renin ratio as a screening tool for primary aldosteronism. J Formos Med Assoc 2024;123(Suppl 2):S98-103", "https://doi.org/10.1016/j.jfma.2023.04.019")
PSP = ("Hoglinger GU et al. Clinical diagnosis of progressive supranuclear palsy: the Movement Disorder Society criteria. Mov Disord 2017;32:853-64", "https://doi.org/10.1002/mds.26987")

fact("diabetic-ketoacidosis", "Diabetic Ketoacidosis: When the Body Burns Fat Instead",
 "Diabetic ketoacidosis explained: thirst, vomiting, deep breathing and a fruity smell when insulin runs out, the sick day rules that prevent it, and the trap of euglycaemic DKA.",
 "Diabetic ketoacidosis", "Diabetic ketoacidosis",
 "Without enough insulin, glucose cannot get into cells, so the body burns fat instead and floods the blood with ketones. The result is dehydration, acidosis and, untreated, death. It can be the first presentation of type 1 diabetes, and it is usually preventable in people who already know they have it.",
 "<h2>What is happening</h2>\n"
 "<p>Insulin deficiency plus a surge in counter-regulatory hormones drives three processes at once: glucose pours out of the liver, cells cannot take it up, and fat is broken down into ketone bodies. Ketones are acids. Glucose spills into the urine and drags water and electrolytes with it, so the person becomes profoundly dehydrated while also becoming acidotic.</p>\n"
 "<p>Total body potassium is depleted even when the measured level looks normal or high, because acidosis pushes potassium out of cells. Give insulin without watching potassium and it crashes.</p>\n"
 "<h2>What sets it off</h2>\n"
 "<ul><li><b>New type 1 diabetes,</b> which is how about a quarter of children present</li>"
 "<li><b>Missed or reduced insulin,</b> including pump failure, which produces DKA faster than injections because there is no long-acting depot</li>"
 "<li><b>Infection and other acute illness,</b> which raises insulin requirements at the very time appetite falls</li>"
 "<li><b>SGLT2 inhibitors,</b> which can cause <b>euglycaemic DKA</b> with a normal or only mildly raised glucose. This is the trap: the diagnosis is missed because the sugar looks fine. Ketones must be checked in any unwell person on these drugs, and they are withheld during acute illness and before surgery.</li>"
 "<li><b>Deliberate insulin omission,</b> sometimes for weight control, which needs addressing directly and without judgement</li></ul>\n"
 "<h2>Symptoms</h2>\n"
 "<ul><li>Thirst, passing large volumes of urine, weight loss</li>"
 "<li>Nausea, vomiting and abdominal pain, which can be severe enough to mimic a surgical abdomen</li>"
 "<li><b>Kussmaul breathing:</b> deep, sighing respirations as the body blows off carbon dioxide to compensate</li>"
 "<li><b>A sweet, acetone or nail-polish smell on the breath,</b> which not everyone can detect</li>"
 "<li>Drowsiness, confusion and eventually coma</li>"
 "<li>In children, lethargy and abdominal pain often dominate and the diagnosis is delayed</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<p>The order matters.</p>\n"
 "<ol><li><b>Fluids first.</b> Intravenous sodium chloride to restore circulating volume, which alone lowers glucose substantially.</li>"
 "<li><b>Potassium</b> added once it is known to be below the upper limit and urine is being passed, before or with insulin.</li>"
 "<li><b>Fixed-rate insulin infusion</b> to switch off ketogenesis. The target is clearing the ketones, not simply normalising the glucose.</li>"
 "<li><b>Glucose added to the fluids</b> once blood glucose falls below about 14 mmol/L, while continuing insulin, so that ketones keep clearing without hypoglycaemia.</li>"
 "<li><b>Continue the long-acting insulin</b> throughout, which prevents rebound when the infusion stops.</li>"
 "<li><b>Find and treat the precipitant.</b></li>"
 "<li><b>Bicarbonate is not routinely given,</b> even with severe acidosis.</li>"
 "<li><b>Watch for cerebral oedema,</b> particularly in children, where overly rapid fluid and sodium shifts are implicated. Any deterioration in conscious level during treatment is an emergency.</li></ol>\n"
 "<h2>Sick day rules</h2>\n"
 "<p>This is the part that prevents admissions. Anyone with type 1 diabetes should know them before they are ill, not during:</p>\n"
 "<ul><li><b>Never stop insulin,</b> even if you are not eating. Illness raises insulin needs.</li>"
 "<li><b>Check glucose every two to four hours,</b> and check <b>ketones</b> whenever glucose is above about 14 mmol/L or you feel unwell at any glucose level</li>"
 "<li><b>Extra rapid-acting insulin</b> according to an agreed plan when ketones are raised</li>"
 "<li><b>Keep drinking,</b> aiming for a cup of fluid each hour, with carbohydrate-containing drinks if you cannot eat</li>"
 "<li><b>Seek help</b> if you cannot keep fluids down, ketones stay high despite extra insulin, you are breathless or drowsy, or you are unsure</li>"
 "<li><b>Have ketone strips at home and in date</b></li></ul>\n"
 "<h2>Go to an emergency department if</h2>\n"
 "<ul><li>You have diabetes and are vomiting and cannot keep fluids down</li>"
 "<li>Blood ketones are above 3.0 mmol/L, or urine ketones are strongly positive</li>"
 "<li>You are breathing deeply and fast, or feel drowsy and confused</li>"
 "<li>You take an SGLT2 inhibitor and feel unwell with ketones, even if your glucose is normal</li></ul>\n",
 [("What is diabetic ketoacidosis?", "A dangerous state in which a lack of insulin makes the body burn fat for fuel, flooding the blood with acidic ketones while glucose rises and the person becomes severely dehydrated."),
  ("What are the warning signs?", "Thirst, passing lots of urine, vomiting, abdominal pain, deep sighing breathing, a sweet smell on the breath, and drowsiness or confusion."),
  ("What is euglycaemic DKA?", "Ketoacidosis with a normal or only mildly raised glucose, which occurs with SGLT2 inhibitors. Ketones must be checked in anyone unwell on these drugs, regardless of the glucose reading."),
  ("Why is potassium so important?", "Total body potassium is depleted even when the blood level looks normal. Insulin drives potassium into cells, so it must be replaced before or alongside insulin."),
  ("What are sick day rules?", "Never stop insulin, check glucose and ketones frequently, take extra rapid-acting insulin by an agreed plan, keep drinking, and seek help if you cannot keep fluids down."),
  ("Why keep giving insulin once glucose is normal?", "Because the aim is to clear the ketones, not just the glucose. Glucose is added to the drip so insulin can continue safely.")],
 [],
 [T1D],
 [("Type 2 diabetes", "/type-2-diabetes/"), ("HbA1c", "/blood-tests/hba1c/"), ("Gastro", "/gastro/")],
 groups=["Hormones", "Other"],
 blurb="Thirst, vomiting and deep sighing breaths: never stop the insulin, and check ketones even if the sugar is normal.",
 search="diabetic ketoacidosis DKA ketones Kussmaul breathing euglycaemic SGLT2 inhibitor sick day rules potassium insulin infusion cerebral oedema type 1 diabetes")

fact("haemolytic-uraemic-syndrome", "Haemolytic Uraemic Syndrome: Kidney Failure After Bloody Diarrhoea",
 "Haemolytic uraemic syndrome explained: the triad of anaemia, low platelets and kidney failure after E. coli O157 infection, why antibiotics are avoided, and the atypical form with a specific treatment.",
 "Haemolytic uraemic syndrome", "Haemolytic uraemic syndrome",
 "A thrombotic microangiopathy: small blood vessels in the kidney become clogged with platelet-rich clots, shredding red cells as they pass. The classic triad is anaemia, low platelets and acute kidney injury, usually in a young child, usually a few days after bloody diarrhoea.",
 "<h2>The forms</h2>\n"
 "<ul><li><b>Shiga toxin-associated (typical) HUS,</b> around 90 per cent of childhood cases, following infection with Shiga toxin-producing <i>E. coli</i>, most often O157:H7, or <i>Shigella</i>. The toxin damages the endothelium of small vessels.</li>"
 "<li><b>Atypical HUS,</b> from dysregulation of the complement system, often with an inherited predisposition, and frequently triggered by an infection, pregnancy or surgery. It relapses and progresses without treatment.</li>"
 "<li><b>Pneumococcal HUS,</b> following invasive pneumococcal infection</li>"
 "<li><b>Secondary HUS</b> from drugs, cancer, transplantation, autoimmune disease or cobalamin C defect</li></ul>\n"
 "<h2>Where the infection comes from</h2>\n"
 "<ul><li>Undercooked minced beef, which is the classic source because grinding spreads surface contamination through the meat</li>"
 "<li>Unpasteurised milk and juice, and contaminated leafy greens and sprouts</li>"
 "<li>Petting zoos, farm visits and contact with cattle or their faeces</li>"
 "<li>Contaminated water, including swimming in untreated water</li>"
 "<li>Person-to-person spread in households and childcare, which is why exclusion applies</li></ul>\n"
 "<h2>How it presents</h2>\n"
 "<ul><li><b>Diarrhoea, often becoming bloody,</b> with crampy abdominal pain</li>"
 "<li><b>Then, around five to ten days later,</b> pallor, lethargy, reduced urine output and puffiness</li>"
 "<li><b>Bruising or petechiae</b> from the low platelet count, though serious bleeding is uncommon</li>"
 "<li><b>Hypertension</b></li>"
 "<li><b>Neurological involvement</b> in a minority: irritability, seizures, altered consciousness, which carries a worse outlook</li>"
 "<li><b>Pancreatic, cardiac and bowel involvement</b> occasionally</li></ul>\n"
 "<h2>The antibiotic question</h2>\n"
 "<p>Antibiotics are generally <b>avoided</b> in suspected Shiga toxin-producing <i>E. coli</i> infection. Killing the bacteria is thought to release more toxin, and observational data have linked antibiotic use with a higher risk of progressing to HUS. The practical consequence is that a child with bloody diarrhoea should not be given empirical antibiotics without careful thought, and antimotility agents are also avoided.</p>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Supportive care is the mainstay</b> in Shiga toxin-associated disease: careful fluid balance, electrolyte and blood pressure management, red cell transfusion where needed, and dialysis in around half</li>"
 "<li><b>Early generous intravenous fluids</b> during the diarrhoeal phase, before HUS develops, are associated with better kidney outcomes</li>"
 "<li><b>Platelet transfusion is avoided</b> unless there is significant bleeding or a procedure is planned</li>"
 "<li><b>Eculizumab,</b> a complement C5 inhibitor, has transformed <b>atypical</b> HUS, in which it is the specific treatment. Patients require meningococcal vaccination and prophylaxis before starting it.</li>"
 "<li><b>Plasma exchange</b> in selected cases, and treatment of the underlying cause in secondary forms</li>"
 "<li><b>Long-term follow-up</b> for all: blood pressure, proteinuria and kidney function, since a proportion develop chronic kidney disease years later even after apparent full recovery</li></ul>\n"
 "<h2>Prevention</h2>\n"
 "<ul><li>Cook mince thoroughly all the way through, with no pink in the middle</li>"
 "<li>Avoid unpasteurised milk and juice</li>"
 "<li>Wash hands after animal contact, farm visits and petting zoos, and supervise children doing so</li>"
 "<li>Wash salad vegetables, and keep raw meat separate from ready-to-eat food</li>"
 "<li>Exclude affected children from childcare and swimming until cleared</li></ul>\n"
 "<h2>See a doctor urgently if a child with diarrhoea</h2>\n"
 "<ul><li>Passes blood in the stool</li>"
 "<li>Becomes pale, unusually tired or stops passing urine normally</li>"
 "<li>Develops puffiness around the eyes or swelling</li>"
 "<li>Becomes drowsy, irritable or has a seizure</li></ul>\n",
 [("What is haemolytic uraemic syndrome?", "A condition in which small blood vessels, mainly in the kidney, become blocked by clots, causing anaemia, a low platelet count and acute kidney failure."),
  ("What causes it?", "Most childhood cases follow infection with Shiga toxin-producing E. coli, often O157:H7, from undercooked mince, unpasteurised milk, contaminated produce or farm animal contact."),
  ("Why are antibiotics avoided?", "Because killing the bacteria is thought to release more toxin, and antibiotic use has been linked with a higher risk of progressing to haemolytic uraemic syndrome."),
  ("How is it treated?", "Supportively, with careful fluid and electrolyte management, transfusion and dialysis where needed. Early generous fluids during the diarrhoeal phase improve kidney outcomes."),
  ("What is atypical HUS?", "A form caused by dysregulation of the complement system rather than by Shiga toxin. It relapses without treatment and responds specifically to the complement inhibitor eculizumab."),
  ("Is recovery complete?", "Often, but not always. A proportion develop high blood pressure, protein in the urine or reduced kidney function years later, so long-term follow-up is arranged for everyone.")],
 [],
 [HUS],
 [("Gastro", "/gastro/"), ("Chronic kidney disease", "/chronic-kidney-disease/"), ("Fever in children", "/fever-in-children/")],
 groups=["Kidneys and bladder", "Babies and children"],
 blurb="Bloody diarrhoea, then a week later pale, puffy and not passing urine: do not give antibiotics.",
 search="haemolytic uraemic syndrome HUS Shiga toxin E coli O157 thrombotic microangiopathy atypical HUS eculizumab complement dialysis mince petting zoo")

fact("wernicke-encephalopathy", "Wernicke Encephalopathy: Give the Thiamine First",
 "Wernicke encephalopathy explained: confusion, eye signs and unsteadiness from thiamine deficiency, why the classic triad is usually incomplete, and why glucose before thiamine is dangerous.",
 "Wernicke encephalopathy", "Wernicke encephalopathy",
 "An acute, treatable brain injury caused by thiamine deficiency. The textbook triad of confusion, eye movement abnormalities and ataxia is present in only about a tenth of cases, which is why it is so often missed, and why it is still mostly diagnosed at autopsy.",
 "<h2>Why thiamine matters so much</h2>\n"
 "<p>Thiamine is a cofactor for enzymes central to glucose metabolism. The brain depends almost entirely on glucose, and body stores of thiamine last only two to three weeks. Deficiency causes energy failure in the most metabolically active regions: the mammillary bodies, the periaqueductal grey, the medial thalamus and the cerebellar vermis.</p>\n"
 "<h2>Who is at risk</h2>\n"
 "<p>Alcohol dependence is the commonest cause, but a substantial proportion of cases have nothing to do with alcohol, and those are the ones most often missed:</p>\n"
 "<ul><li>Hyperemesis gravidarum and prolonged vomiting of any cause</li>"
 "<li>Bariatric surgery, which warrants thiamine monitoring for at least six months afterwards</li>"
 "<li>Malnutrition, anorexia nervosa, starvation</li>"
 "<li>Prolonged parenteral nutrition without supplementation</li>"
 "<li>Chemotherapy, dialysis, cancer, severe systemic illness</li>"
 "<li>Any patient with prolonged poor intake in hospital</li></ul>\n"
 "<h2>What to look for</h2>\n"
 "<ul><li><b>Confusion</b> or apathy, which is the commonest single sign</li>"
 "<li><b>Eye signs:</b> nystagmus, lateral rectus palsy with double vision, or conjugate gaze palsy</li>"
 "<li><b>Ataxia,</b> mainly of gait and stance, with a wide-based unsteady walk</li>"
 "<li><b>Hypothermia and low blood pressure</b> from hypothalamic involvement</li></ul>\n"
 "<p>In people with alcohol dependence, the diagnosis should be made if <b>two of four</b> are present: dietary deficiency, eye signs, cerebellar dysfunction, and either altered mental state or memory impairment. In people without alcohol dependence, the threshold should be lower still, because the presentation is less typical.</p>\n"
 "<h2>The thing that must not be got wrong</h2>\n"
 "<p><b>Give thiamine before any carbohydrate.</b> Glucose consumes the little remaining thiamine and can precipitate or worsen Wernicke encephalopathy. This applies to intravenous dextrose, to glucose given for hypoglycaemia, and to feeding a malnourished patient. If both are needed urgently, thiamine goes in first or at the same time, never after.</p>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Parenteral thiamine,</b> 200 mg three times daily, preferably intravenously, for suspected or manifest Wernicke encephalopathy. Oral thiamine is not adequate: absorption is poor and unreliable.</li>"
 "<li><b>Do not wait for the blood level.</b> Measure thiamine before giving it if you can, and treat regardless.</li>"
 "<li><b>Give it empirically</b> to all at-risk patients presenting to the emergency department, since the drug is extremely safe and the disease is devastating. Anaphylaxis is very rare.</li>"
 "<li><b>Replace magnesium,</b> which is a cofactor for thiamine-dependent enzymes and is often low in the same patients</li>"
 "<li><b>MRI</b> supports the diagnosis, showing changes around the third ventricle, aqueduct and mammillary bodies, but a normal scan does not exclude it and treatment must not wait for imaging</li>"
 "<li><b>Continue oral thiamine</b> after the acute phase, and address the underlying cause</li></ul>\n"
 "<h2>Korsakoff syndrome</h2>\n"
 "<p>If Wernicke encephalopathy is untreated or inadequately treated, a proportion are left with <b>Korsakoff syndrome</b>: a profound and largely irreversible deficit in forming new memories, with confabulation and relative preservation of other cognitive abilities. Many require long-term supported accommodation. It is the reason for treating aggressively on suspicion rather than waiting for certainty.</p>\n"
 "<p>Eye signs improve within hours to days of thiamine, ataxia over weeks, and confusion over days to weeks. Memory impairment recovers least.</p>\n",
 [("What is Wernicke encephalopathy?", "An acute brain injury caused by thiamine deficiency, producing confusion, eye movement abnormalities and unsteadiness. It is treatable but frequently missed."),
  ("Is it only caused by alcohol?", "No. A substantial proportion of cases follow hyperemesis in pregnancy, bariatric surgery, malnutrition, prolonged vomiting, cancer or any prolonged period of poor intake."),
  ("Why give thiamine before glucose?", "Because glucose consumes the little remaining thiamine and can precipitate or worsen the condition. Thiamine must go first or at the same time, never afterwards."),
  ("Is the classic triad usually present?", "No. All three features are present in only about a tenth of cases, which is why diagnosis rests on a low threshold rather than waiting for the full picture."),
  ("How is it treated?", "With intravenous thiamine, typically 200 mg three times daily, given on suspicion without waiting for blood levels or imaging. Magnesium is replaced at the same time."),
  ("What is Korsakoff syndrome?", "A largely irreversible inability to form new memories, with confabulation, that follows untreated or inadequately treated Wernicke encephalopathy.")],
 [],
 [WE],
 [("Alcohol", "/alcohol/"), ("Lowering your dementia risk", "/dementia-prevention/"), ("Iron deficiency", "/iron/")],
 groups=["Brain and nerves", "Blood and nutrition"],
 blurb="Confusion, odd eye movements and an unsteady gait: thiamine goes in before any glucose, always.",
 search="Wernicke encephalopathy thiamine deficiency ophthalmoplegia nystagmus ataxia confusion Korsakoff syndrome glucose before thiamine hyperemesis bariatric surgery")

fact("kikuchi-fujimoto-disease", "Kikuchi-Fujimoto Disease: A Scary-Looking Node That Gets Better by Itself",
 "Kikuchi-Fujimoto disease explained: tender neck lymph nodes with fever in a young adult, a biopsy that can be mistaken for lymphoma, and why it resolves without treatment.",
 "Kikuchi-Fujimoto disease", "Kikuchi-Fujimoto disease",
 "Painful, enlarged lymph nodes in the neck with fever, typically in a young adult. The investigations look alarming and the biopsy can be mistaken for lymphoma by a pathologist unfamiliar with it. It resolves on its own within a few months, and the main harm done is by over-treatment.",
 "<h2>Who gets it</h2>\n"
 "<ul><li>Young adults, most often in their twenties and thirties</li>"
 "<li>More common in people of Asian ancestry, though reported worldwide</li>"
 "<li>Historically described as predominantly affecting women, though the ratio is closer to even in more recent series</li></ul>\n"
 "<p>The cause remains unknown. Viral triggers and an autoimmune mechanism have both been proposed, with the strongest clinical association being with systemic lupus erythematosus, which can precede, accompany or follow it.</p>\n"
 "<h2>How it presents</h2>\n"
 "<ul><li><b>Cervical lymphadenopathy,</b> usually posterior triangle, usually one side, and characteristically <b>tender</b>, which is unlike most lymphoma</li>"
 "<li><b>Fever,</b> in around half, sometimes prolonged, making it a recognised cause of fever of unknown origin</li>"
 "<li><b>Night sweats, fatigue, weight loss,</b> which understandably raise suspicion of lymphoma or tuberculosis</li>"
 "<li><b>Rash, arthralgia, headache</b> in a minority</li>"
 "<li><b>Blood tests:</b> leucopenia is common, with atypical lymphocytes and a modestly raised ESR</li></ul>\n"
 "<h2>The biopsy and the danger of it</h2>\n"
 "<p>Excisional node biopsy shows patchy, well-circumscribed areas of necrosis in the paracortex, full of karyorrhectic nuclear debris, with abundant histiocytes and a striking <b>absence of neutrophils and eosinophils</b>. That absence is a key clue. Histiocytes stain for myeloperoxidase, and the infiltrate is overwhelmingly T cells, mostly CD8-positive, with very few B cells.</p>\n"
 "<p>The appearances can be mistaken for <b>lymphoma</b>, particularly non-Hodgkin lymphoma, and for <b>lupus lymphadenitis</b>, which is histologically almost identical. Reports of patients receiving chemotherapy for a misdiagnosed lymphoma are the reason this condition deserves to be better known. Fine needle aspiration is unreliable and excisional biopsy with an experienced haematopathologist is preferred.</p>\n"
 "<h2>What else it must be separated from</h2>\n"
 "<ul><li><b>Tuberculous lymphadenitis,</b> which also causes necrotic nodes</li>"
 "<li><b>Infectious mononucleosis, toxoplasmosis, cat-scratch disease and HIV</b></li>"
 "<li><b>Lupus,</b> which must be actively excluded and then rechecked over time</li>"
 "<li><b>Lymphoma,</b> above all</li></ul>\n"
 "<h2>Treatment and outlook</h2>\n"
 "<ul><li><b>Supportive:</b> analgesia and anti-inflammatories for the pain and fever</li>"
 "<li><b>Corticosteroids</b> for severe or prolonged symptoms, with a good response, though they are not needed in most cases</li>"
 "<li><b>Resolution over one to four months</b> without specific treatment</li>"
 "<li><b>Recurrence</b> in a small percentage, occasionally years later</li>"
 "<li><b>Follow-up for lupus,</b> which is the most important long-term action: a proportion develop systemic lupus erythematosus afterwards, so autoimmune serology and clinical review are repeated rather than done once</li></ul>\n"
 "<p>The main message for patients is that a frightening investigation sequence often ends in a benign, self-limiting condition, and that the most important thing is for the biopsy to be seen by someone who knows this entity.</p>\n",
 [("What is Kikuchi-Fujimoto disease?", "A rare, self-limiting condition causing tender swollen lymph nodes in the neck with fever, mainly in young adults. It resolves on its own within one to four months."),
  ("Why is it mistaken for lymphoma?", "Because the biopsy shows areas of necrosis and abundant histiocytes that can resemble non-Hodgkin lymphoma to a pathologist unfamiliar with the condition."),
  ("What is the clue on biopsy?", "Patchy necrosis with abundant nuclear debris and histiocytes but a striking absence of neutrophils and eosinophils, with mostly CD8-positive T cells and very few B cells."),
  ("Does it need treatment?", "Usually not. Pain relief and anti-inflammatories are enough, with corticosteroids reserved for severe or prolonged symptoms."),
  ("Is it linked to lupus?", "Yes. Lupus can precede, accompany or follow it, and lupus lymphadenitis is histologically almost identical, so follow-up with repeated autoimmune testing is important."),
  ("Can it come back?", "In a small percentage, sometimes years later.")],
 [],
 [KFD],
 [("Lymphoma", "/lymphoma/"), ("Lupus", "/lupus/"), ("Glandular fever", "/glandular-fever/")],
 groups=["Infections", "Blood and nutrition"],
 blurb="Tender neck nodes and fever in a young adult: alarming to investigate, benign, and sometimes mistaken for lymphoma.",
 search="Kikuchi-Fujimoto disease histiocytic necrotizing lymphadenitis cervical lymphadenopathy fever of unknown origin lymphoma mimic lupus lymphadenitis myeloperoxidase")

fact("ectopic-pregnancy", "Ectopic Pregnancy: A Pregnancy in the Wrong Place",
 "Ectopic pregnancy explained: abdominal pain and bleeding in early pregnancy, the pregnancy of unknown location, methotrexate versus surgery, and why shoulder tip pain matters.",
 "Ectopic pregnancy", "Ectopic pregnancy",
 "A pregnancy implanting outside the uterine cavity, most often in a fallopian tube. The tube cannot accommodate it, so it eventually ruptures and bleeds into the abdomen. It remains a leading cause of maternal death in the first trimester, and the diagnosis is a matter of assuming it until proven otherwise.",
 "<h2>Who is at higher risk</h2>\n"
 "<ul><li>Previous ectopic pregnancy, which is the strongest risk factor</li>"
 "<li>Previous tubal surgery, including sterilisation, and previous pelvic infection, particularly chlamydia</li>"
 "<li>Endometriosis and assisted reproduction</li>"
 "<li>Conception with an intrauterine device in place, or on progestogen-only contraception: these reduce pregnancy overall, but a pregnancy that does occur is more likely to be ectopic</li>"
 "<li>Smoking</li>"
 "<li><b>No risk factors at all in around half</b>, which is why risk factors are never used to decide who needs assessing</li></ul>\n"
 "<h2>Symptoms</h2>\n"
 "<ul><li><b>Abdominal or pelvic pain,</b> usually one-sided, from about six weeks of gestation</li>"
 "<li><b>Vaginal bleeding,</b> often lighter or darker than a period</li>"
 "<li><b>Amenorrhoea,</b> though a woman may not realise she is pregnant</li>"
 "<li><b>Shoulder tip pain,</b> from blood irritating the diaphragm: a sign of significant intraperitoneal bleeding and an emergency</li>"
 "<li><b>Pain on opening the bowels, or an urge to defecate,</b> from blood in the pouch of Douglas</li>"
 "<li><b>Dizziness, fainting, collapse</b> with rupture</li>"
 "<li><b>Atypical presentations are common:</b> it mimics gastroenteritis, urinary infection, appendicitis and ovarian cyst. The rule is to do a pregnancy test on every woman of reproductive age with abdominal pain, every time.</li></ul>\n"
 "<h2>Assessment</h2>\n"
 "<ul><li><b>Urine or serum hCG</b> first</li>"
 "<li><b>Transvaginal ultrasound,</b> looking for an intrauterine pregnancy. Finding one effectively excludes an ectopic, except after assisted reproduction where a heterotopic pregnancy is possible.</li>"
 "<li><b>Pregnancy of unknown location:</b> a positive test with no pregnancy visible anywhere. This is managed with serial hCG measurements, since a normal intrauterine pregnancy roughly doubles every 48 hours while an ectopic typically rises more slowly or plateaus. It is a working state, not a diagnosis, and the woman must be given clear instructions about when to return.</li>"
 "<li><b>Blood group and antibody screen,</b> with anti-D for rhesus negative women where indicated</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Expectant management</b> for a small, stable ectopic with a low and falling hCG, with close surveillance</li>"
 "<li><b>Methotrexate,</b> a single intramuscular dose with hCG measured on days 4 and 7. Suitable for a woman who is haemodynamically stable, with a low hCG, an unruptured ectopic and no fetal heart activity, and who can attend follow-up reliably. Alcohol, non-steroidal anti-inflammatories, folate supplements and conception must be avoided for a specified period afterwards.</li>"
 "<li><b>Surgery,</b> usually laparoscopic. <b>Salpingectomy</b> (removing the tube) where the other tube is healthy, or <b>salpingotomy</b> (opening the tube and leaving it) where the other tube is damaged, which preserves fertility but requires hCG follow-up for persistent trophoblast.</li>"
 "<li><b>Emergency laparotomy or laparoscopy</b> for rupture with shock</li></ul>\n"
 "<h2>Afterwards</h2>\n"
 "<p>Most women who have had an ectopic pregnancy go on to have a successful pregnancy, though the risk of another ectopic is around 1 in 10, so an early ultrasound is arranged next time. The emotional impact is frequently underestimated: it is a pregnancy loss as well as a medical emergency, and it deserves to be acknowledged as one.</p>\n"
 "<h2>Call an ambulance if</h2>\n"
 "<ul><li>You have severe abdominal pain in early pregnancy</li>"
 "<li>You have pain at the tip of your shoulder</li>"
 "<li>You feel faint, dizzy or collapse</li>"
 "<li>You are pale, clammy or your heart is racing with abdominal pain</li></ul>\n",
 [("What is an ectopic pregnancy?", "A pregnancy that implants outside the uterine cavity, most often in a fallopian tube. The tube cannot accommodate it and eventually ruptures, causing internal bleeding."),
  ("What are the warning signs?", "One-sided abdominal pain and vaginal bleeding in early pregnancy, pain at the tip of the shoulder, pain on opening the bowels, and feeling faint or collapsing."),
  ("Why does the shoulder hurt?", "Blood in the abdomen irritates the diaphragm, which refers pain to the shoulder tip through the phrenic nerve. It indicates significant internal bleeding."),
  ("What is a pregnancy of unknown location?", "A positive pregnancy test with no pregnancy visible on ultrasound. It is managed with serial hCG measurements and clear instructions about when to return, not a diagnosis in itself."),
  ("When is methotrexate used instead of surgery?", "When the woman is stable, the ectopic is unruptured with a low hCG and no fetal heart activity, and she can attend reliable follow-up."),
  ("Can I have a baby afterwards?", "Most women go on to have a successful pregnancy. The chance of another ectopic is around 1 in 10, so an early ultrasound is arranged in the next pregnancy.")],
 [],
 [EP],
 [("Contraception", "/contraception/"), ("Sexually transmitted infections", "/sexually-transmitted-infections/"), ("Endometriosis", "/endometriosis/")],
 groups=["Women’s health"],
 blurb="Pregnancy test on every woman of reproductive age with abdominal pain: half have no risk factors at all.",
 search="ectopic pregnancy tubal fallopian tube hCG transvaginal ultrasound pregnancy of unknown location shoulder tip pain methotrexate salpingectomy salpingotomy rupture")

fact("legionnaires-disease", "Legionnaires' Disease: Pneumonia From the Plumbing",
 "Legionnaires' disease explained: severe pneumonia from Legionella in water systems and potting mix, the urinary antigen test, and why it does not respond to standard pneumonia antibiotics.",
 "Legionnaires' disease", "Legionnaires' disease",
 "A severe pneumonia caused by <i>Legionella</i> bacteria, inhaled in aerosols from contaminated water or dust. It is named after an outbreak at an American Legion convention in Philadelphia in 1976. It is an intracellular organism, so beta-lactam antibiotics do not work, and the diagnosis changes treatment.",
 "<h2>Where it comes from</h2>\n"
 "<ul><li><b><i>Legionella pneumophila</i></b> lives in warm water systems: cooling towers and air conditioning, hot water systems held at insufficient temperature, spa pools, fountains, humidifiers, and showers in buildings with stagnant pipework</li>"
 "<li><b><i>Legionella longbeachae</i></b> lives in <b>potting mix and compost</b>, and is the dominant species in Australia and New Zealand, which is why Australian bags of potting mix carry a warning label. Gardeners are the at-risk group here, not conference delegates.</li>"
 "<li><b>Infection is by inhalation or aspiration</b> of aerosols or dust, not by drinking water</li>"
 "<li><b>Person-to-person transmission</b> is essentially non-existent</li>"
 "<li><b>Higher risk:</b> age over 50, smoking, chronic lung disease, diabetes, immunosuppression, and men more than women</li></ul>\n"
 "<h2>The illness</h2>\n"
 "<ul><li><b>Incubation</b> 2 to 10 days, longer for <i>L. longbeachae</i></li>"
 "<li><b>High fever and rigors,</b> often with relative bradycardia</li>"
 "<li><b>Dry cough</b> at first, becoming productive</li>"
 "<li><b>Severe malaise, headache and muscle aches,</b> often preceding the respiratory symptoms</li>"
 "<li><b>Diarrhoea, nausea and abdominal pain</b> in a substantial proportion, which can dominate</li>"
 "<li><b>Confusion and other neurological features,</b> which are more prominent than in other pneumonias</li>"
 "<li><b>Laboratory clues:</b> low sodium, raised liver enzymes, raised creatine kinase, haematuria. None is specific but together they are suggestive.</li>"
 "<li><b>Chest X-ray</b> changes often look worse than the examination suggests and may progress despite appropriate antibiotics in the first days</li></ul>\n"
 "<p>No single feature reliably separates it from other causes of pneumonia at the bedside, which is why testing matters.</p>\n"
 "<h2>Diagnosis</h2>\n"
 "<ul><li><b>Urinary antigen test,</b> rapid and widely available, but it detects only <i>L. pneumophila</i> serogroup 1. <b>It does not detect <i>L. longbeachae</i></b>, which is the common Australian species, so a negative urinary antigen does not exclude legionellosis here.</li>"
 "<li><b>PCR</b> on sputum or lower respiratory samples, which detects other species and is the better test in the Australian context</li>"
 "<li><b>Culture</b> on specialised media, important for outbreak investigation and matching to an environmental source</li>"
 "<li><b>Serology,</b> requiring paired samples, which is retrospective</li>"
 "<li><b>Ask about potting mix, compost, recent travel, hotels, spas and cooling towers</b></li>"
 "<li><b>Notify public health,</b> since clusters identify a contaminated water system that may still be exposing others</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Antibiotics that penetrate cells:</b> a macrolide such as azithromycin, or a respiratory fluoroquinolone such as levofloxacin. Doxycycline is an alternative.</li>"
 "<li><b>Beta-lactams do not work,</b> because the organism lives inside macrophages. Pneumonia failing to improve on amoxicillin or ceftriaxone should prompt consideration of Legionella.</li>"
 "<li><b>Duration</b> of 7 to 10 days for most, longer in severe disease or immunosuppression</li>"
 "<li><b>Intensive care</b> in a significant proportion; mortality is around 10 per cent and higher in hospital-acquired cases</li>"
 "<li><b>Prolonged fatigue</b> is common in survivors and should be expected rather than investigated repeatedly</li></ul>\n"
 "<h2>Prevention</h2>\n"
 "<ul><li>Open potting mix bags away from the face, dampen the mix before use, wear a mask and gloves, and wash hands afterwards</li>"
 "<li>Maintain hot water systems above 60 degrees and flush taps and showers unused for a week or more before using them</li>"
 "<li>Regulated maintenance and monitoring of cooling towers, which is a legal requirement in Australia</li>"
 "<li>Clean and maintain spa pools, humidifiers and fountains</li></ul>\n",
 [("What is Legionnaires' disease?", "A severe pneumonia caused by Legionella bacteria, inhaled in aerosols from contaminated water systems or, in Australia, from potting mix and compost."),
  ("Can you catch it from potting mix?", "Yes. Legionella longbeachae lives in potting mix and compost and is the dominant species in Australia, which is why bags carry a warning label."),
  ("Does the urine test rule it out?", "No. The urinary antigen test detects only Legionella pneumophila serogroup 1 and does not detect L. longbeachae, so PCR on a respiratory sample is often needed in Australia."),
  ("Why do usual pneumonia antibiotics not work?", "Because Legionella lives inside cells, so beta-lactams such as amoxicillin cannot reach it. A macrolide, fluoroquinolone or doxycycline is required."),
  ("What are the clues?", "High fever with confusion, diarrhoea, low sodium, raised liver enzymes and creatine kinase, with a chest X-ray that looks worse than the patient."),
  ("How can gardeners reduce the risk?", "Open potting mix away from the face, dampen it before use, wear a mask and gloves, and wash hands afterwards.")],
 [],
 [LEG],
 [("Pneumonia", "/pneumonia/"), ("Psittacosis", "/psittacosis/"), ("Q fever", "/q-fever/")],
 groups=["Infections", "Lungs and breathing"],
 blurb="Pneumonia with confusion, diarrhoea and a low sodium: ask about potting mix, and skip the amoxicillin.",
 search="Legionnaires disease Legionella pneumophila longbeachae potting mix compost cooling tower urinary antigen PCR azithromycin levofloxacin hyponatraemia")

fact("primary-aldosteronism", "Primary Aldosteronism: The Commonest Curable Cause of High Blood Pressure",
 "Primary aldosteronism explained: an adrenal gland making too much aldosterone, why it is far commoner than taught, the aldosterone-to-renin ratio, and the operation that can cure it.",
 "Primary aldosteronism", "Primary aldosteronism",
 "One or both adrenal glands make aldosterone independently of the usual controls, driving up blood pressure and often lowering potassium. It was long considered rare. It is now recognised in somewhere between 5 and 10 per cent of all hypertension and a quarter of resistant hypertension, and a substantial proportion can be cured.",
 "<h2>Why it matters more than the blood pressure alone</h2>\n"
 "<p>Excess aldosterone does not simply raise blood pressure. It damages the heart, kidneys and blood vessels directly, so people with primary aldosteronism have higher rates of atrial fibrillation, left ventricular hypertrophy, stroke, heart failure and kidney disease than people with the same blood pressure from other causes. That is the argument for finding it rather than just treating the number.</p>\n"
 "<h2>Who should be screened</h2>\n"
 "<ul><li>Resistant hypertension, meaning uncontrolled on three agents including a diuretic</li>"
 "<li>Hypertension with low potassium, whether spontaneous or brought on by a diuretic. Note that most people with primary aldosteronism have a <b>normal</b> potassium, so a normal level is no reason not to test.</li>"
 "<li>Hypertension with an adrenal mass found incidentally</li>"
 "<li>Hypertension with obstructive sleep apnoea</li>"
 "<li>Hypertension with atrial fibrillation out of proportion to other causes</li>"
 "<li>Hypertension before the age of 40, or a family history of early hypertension or stroke</li>"
 "<li>A first-degree relative with primary aldosteronism</li></ul>\n"
 "<h2>The test, and its pitfalls</h2>\n"
 "<p>The screening test is the <b>aldosterone-to-renin ratio</b>: a high aldosterone with a suppressed renin. It is a useful test with poor reproducibility, so a result that does not fit the clinical picture should be repeated rather than accepted.</p>\n"
 "<ul><li><b>Correct potassium first,</b> because hypokalaemia suppresses aldosterone and causes false negatives</li>"
 "<li><b>Medication interference:</b> spironolactone and eplerenone must be stopped for four to six weeks; beta blockers raise the ratio falsely; ACE inhibitors, angiotensin receptor blockers and diuretics lower it. Verapamil, hydralazine, prazosin and doxazosin interfere least and are used to maintain control during testing.</li>"
 "<li><b>Sampling conditions matter:</b> mid-morning, seated for at least five to fifteen minutes after being up and about, with a liberal salt intake</li>"
 "<li><b>Assay differences:</b> plasma renin activity and direct renin concentration are not interchangeable and the cut-offs differ, which is a practical source of confusion between laboratories</li>"
 "<li><b>Confirmatory testing</b> with a saline suppression or similar test follows a positive screen in most cases</li></ul>\n"
 "<h2>Finding the source</h2>\n"
 "<ul><li><b>CT of the adrenals</b> to look for an adenoma and to exclude a carcinoma</li>"
 "<li><b>Adrenal vein sampling,</b> which is the reference standard for deciding whether one gland or both are responsible. CT alone is frequently misleading, since non-functioning adenomas are common and small functioning ones are easily missed, so sampling is recommended before surgery in most adults.</li>"
 "<li><b>Genetic testing</b> for familial forms in those under 20 or with a strong family history</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Unilateral disease:</b> laparoscopic adrenalectomy. Blood pressure improves in almost everyone and a substantial proportion are cured, coming off medication entirely. Potassium normalises.</li>"
 "<li><b>Bilateral disease:</b> a mineralocorticoid receptor antagonist, spironolactone or eplerenone, which blocks the effect rather than removing the source. Spironolactone can cause breast tenderness and gynaecomastia in men, for which eplerenone is the alternative.</li>"
 "<li><b>Salt restriction</b> matters more here than in other hypertension, since the damage from aldosterone depends on salt intake</li>"
 "<li><b>Follow-up</b> of blood pressure, potassium and kidney function, which can fall transiently after treatment as the hyperfiltration masking underlying kidney damage is unmasked</li></ul>\n"
 "<p>The central message is that this is a cause of hypertension worth looking for, and that it is probably being missed in the great majority of people who have it.</p>\n",
 [("What is primary aldosteronism?", "One or both adrenal glands producing aldosterone independently of normal control, raising blood pressure and often lowering potassium. It accounts for 5 to 10 per cent of hypertension."),
  ("Do you need a low potassium to have it?", "No. Most people with primary aldosteronism have a normal potassium, so a normal level is not a reason to skip testing."),
  ("Who should be tested?", "Anyone with resistant hypertension, hypertension with low potassium, an adrenal mass, sleep apnoea, atrial fibrillation, hypertension before 40, or a relevant family history."),
  ("What is the screening test?", "The aldosterone-to-renin ratio. Potassium must be corrected first and interfering medicines adjusted, and the test should be repeated if the result does not fit."),
  ("Why is adrenal vein sampling needed?", "Because CT alone is often misleading. Sampling determines whether one gland or both are responsible, which decides between surgery and medication."),
  ("Can it be cured?", "Often. Removing a single overactive adrenal gland improves blood pressure in almost everyone and cures a substantial proportion, who come off medication entirely.")],
 [],
 [PA],
 [("Blood pressure", "/blood-pressure/"), ("Phaeochromocytoma", "/phaeochromocytoma/"), ("Sleep", "/sleep/")],
 groups=["Hormones", "Heart and lifestyle"],
 blurb="Up to 1 in 10 of all high blood pressure, usually with a normal potassium, and often curable with one operation.",
 search="primary aldosteronism Conn syndrome aldosterone renin ratio resistant hypertension hypokalaemia adrenal vein sampling adrenalectomy spironolactone eplerenone")

fact("progressive-supranuclear-palsy", "Progressive Supranuclear Palsy: Falling Backwards and Losing Downgaze",
 "Progressive supranuclear palsy explained: early falls backwards, difficulty looking down, a surprised facial expression, and why it is so often misdiagnosed as Parkinson's disease.",
 "Progressive supranuclear palsy", "Progressive supranuclear palsy",
 "A neurodegenerative disease caused by the accumulation of tau protein in the brainstem and basal ganglia. The combination that marks it out is early falls, usually backwards, and a progressive loss of the ability to look downwards. It is frequently mislabelled as Parkinson's disease for years.",
 "<h2>What distinguishes it from Parkinson's disease</h2>\n"
 "<ul><li><b>Early postural instability and falls,</b> typically backwards and within the first year, whereas falls in Parkinson's disease come much later</li>"
 "<li><b>Vertical supranuclear gaze palsy,</b> particularly downgaze. People stop seeing their feet, spill food, struggle on stairs and cannot read comfortably. It is called supranuclear because the eye muscles themselves are fine: on passive head movement the eyes move normally.</li>"
 "<li><b>Slowed vertical saccades</b> precede the full gaze palsy and are detectable earlier at the bedside</li>"
 "<li><b>Symmetrical, axial rigidity</b> of neck and trunk, with the neck often extended rather than flexed</li>"
 "<li><b>A startled, surprised facial expression</b> with reduced blinking and raised brows, sometimes described as the procerus sign</li>"
 "<li><b>Poor or absent response to levodopa,</b> as opposed to the clear response in Parkinson's disease</li>"
 "<li><b>Early dysarthria and dysphagia,</b> with a growling or strained voice</li>"
 "<li><b>Frontal cognitive and behavioural change:</b> apathy, impulsivity, slowed thinking, and the applause sign, where a person asked to clap three times continues clapping</li>"
 "<li><b>No tremor</b> in most, in contrast to Parkinson's disease</li></ul>\n"
 "<h2>The variants</h2>\n"
 "<p>The 2017 Movement Disorder Society criteria recognise that the classic Richardson syndrome is only one presentation, and that earlier criteria missed the rest. Others include PSP with predominant parkinsonism, which responds partially to levodopa and most closely mimics Parkinson's disease; PSP with progressive gait freezing; and variants presenting with speech and language problems or with a corticobasal syndrome. Diagnostic certainty is graded as probable, possible or suggestive.</p>\n"
 "<h2>Investigation</h2>\n"
 "<ul><li><b>The diagnosis is clinical,</b> with definite diagnosis requiring neuropathology</li>"
 "<li><b>MRI</b> showing midbrain atrophy, giving the <b>hummingbird sign</b> on sagittal images and the <b>morning glory sign</b> on axial views. Supportive but not present in everyone, particularly early.</li>"
 "<li><b>Exclusion of mimics:</b> Parkinson's disease, multiple system atrophy, corticobasal degeneration, vascular parkinsonism, normal pressure hydrocephalus, Whipple's disease and Niemann-Pick type C</li>"
 "<li><b>A levodopa trial,</b> given at adequate dose, since a clear sustained response argues against the diagnosis</li></ul>\n"
 "<h2>Management</h2>\n"
 "<p>There is no treatment that modifies the disease, so care is about function, safety and quality of life, and it makes a substantial difference.</p>\n"
 "<ul><li><b>A levodopa trial</b> is still worthwhile, as a minority gain some benefit</li>"
 "<li><b>Falls prevention:</b> early physiotherapy, weighted walking frames rather than sticks, home modification, and realistic conversation about risk. Falls are the main cause of injury and the main driver of hospital admission.</li>"
 "<li><b>Speech pathology</b> for communication and for swallowing, with early discussion of aspiration risk and of feeding preferences while the person can still express them</li>"
 "<li><b>Prism glasses or reading aids</b> for downgaze difficulty</li>"
 "<li><b>Treating the treatable:</b> depression, sleep disturbance, constipation, drooling, urinary symptoms, and pseudobulbar affect</li>"
 "<li><b>Botulinum toxin</b> for blepharospasm or eyelid opening apraxia, which is common and disabling</li>"
 "<li><b>Early advance care planning,</b> palliative care input and carer support, since the median survival is around six to nine years from onset and decline is steady</li></ul>\n"
 "<h2>See a doctor if</h2>\n"
 "<ul><li>Someone with suspected Parkinson's disease is falling backwards early on</li>"
 "<li>They are having trouble looking down, on stairs or at their plate</li>"
 "<li>Levodopa has made little or no difference at a proper dose</li>"
 "<li>Speech or swallowing deteriorates early in the illness</li></ul>\n",
 [("What is progressive supranuclear palsy?", "A neurodegenerative disease caused by tau protein accumulating in the brainstem and basal ganglia, causing early falls backwards, difficulty looking down and rigidity."),
  ("How is it different from Parkinson's disease?", "Falls occur early rather than late, there is usually no tremor, rigidity is axial and symmetrical, downgaze is impaired, and levodopa helps little or not at all."),
  ("What does supranuclear mean?", "That the problem is above the nerve nuclei controlling the eye muscles. The muscles themselves work, and the eyes move normally when the head is passively moved."),
  ("What does the MRI show?", "Midbrain atrophy producing the hummingbird sign on sagittal images and the morning glory sign on axial views, though this may be absent early."),
  ("Is there a treatment?", "No disease-modifying treatment. A levodopa trial is worthwhile as a minority benefit, and management focuses on falls prevention, speech and swallowing, vision aids and symptom control."),
  ("What is the outlook?", "Median survival is around six to nine years from onset, with steady decline, which is why early advance care planning and carer support matter.")],
 [],
 [PSP],
 [("Normal pressure hydrocephalus", "/normal-pressure-hydrocephalus/"), ("Frontotemporal dementia", "/frontotemporal-dementia/"), ("Lowering your dementia risk", "/dementia-prevention/")],
 groups=["Brain and nerves"],
 blurb="Falling backwards in the first year and unable to look down: not Parkinson's, and levodopa will not help.",
 search="progressive supranuclear palsy PSP Richardson syndrome vertical gaze palsy downgaze early falls backwards hummingbird sign tau levodopa unresponsive applause sign")
