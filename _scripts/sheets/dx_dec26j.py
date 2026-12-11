# Dxtective answers without fact sheets, batch J (11 Dec 2026).
# Run: python3 _scripts/gen_sheets.py _scripts/sheets/dx_dec26j.py
DRTA = ("Giglio S et al. Distal renal tubular acidosis: a systematic approach from diagnosis to treatment. J Nephrol 2021;34:2073-83", "https://doi.org/10.1007/s40620-021-01032-y")
CIG = ("Chan TY. Epidemiology and clinical features of ciguatera fish poisoning in Hong Kong. Toxins 2014;6:2989-97", "https://doi.org/10.3390/toxins6102989")
ACRO = ("Giustina A et al. Multidisciplinary management of acromegaly: a consensus. Rev Endocr Metab Disord 2020;21:667-78", "https://doi.org/10.1007/s11154-020-09588-z")
CO = ("Rose JJ et al. Carbon monoxide poisoning: pathogenesis, management and future directions of therapy. Am J Respir Crit Care Med 2017;195:596-606", "https://doi.org/10.1164/rccm.201606-1275CI")
HB = ("Pipe SW et al. Gene therapy with etranacogene dezaparvovec for haemophilia B. N Engl J Med 2023;388:706-18", "https://doi.org/10.1056/NEJMoa2211644")
SJ = ("Maleki-Fischbach M et al. Manifestations and management of Sjogren's disease. Arthritis Res Ther 2024;26:43", "https://doi.org/10.1186/s13075-024-03262-4")
PDA = ("Mitra S et al. Management of the patent ductus arteriosus in preterm infants. Paediatr Child Health 2022;27:63-4", "https://doi.org/10.1093/pch/pxab085")
LI = ("Baird-Gunning J et al. Lithium poisoning. J Intensive Care Med 2017;32:249-63", "https://doi.org/10.1177/0885066616651582")

fact("distal-renal-tubular-acidosis", "Distal Renal Tubular Acidosis: Acid the Kidney Cannot Get Rid Of",
 "Distal renal tubular acidosis explained: a kidney that cannot acidify urine, causing low potassium, weak bones, kidney stones and failure to thrive, and why the urine pH gives it away.",
 "Distal renal tubular acidosis", "Distal renal tubular acidosis",
 "The collecting duct cannot pump acid into the urine. Acid accumulates in the blood while the urine stays inappropriately alkaline. The consequences are low potassium, weak bones, calcium kidney stones and, in children, poor growth. The diagnostic signature is a normal anion gap acidosis with a urine pH that will not go below 5.5.",
 "<h2>What is failing</h2>\n"
 "<p>The alpha-intercalated cells of the collecting duct excrete hydrogen ions using a proton pump and reclaim bicarbonate. If those cells cannot do their job, three things follow:</p>\n"
 "<ul><li><b>Metabolic acidosis</b> with a normal anion gap and a low bicarbonate</li>"
 "<li><b>Potassium loss,</b> because sodium is reabsorbed in exchange for potassium instead of hydrogen. This is the opposite of what people expect from acidosis, and hypokalaemia can be severe enough to cause paralysis or arrhythmia.</li>"
 "<li><b>Calcium release from bone</b> to buffer the acid, plus reduced urinary citrate. Calcium rises in the urine while the inhibitor of stone formation falls, which is a formula for stones.</li></ul>\n"
 "<p>This is type 1 RTA. Type 2, proximal, fails to reabsorb bicarbonate and can acidify urine once the bicarbonate is low. Type 4 is driven by low aldosterone and features high potassium rather than low.</p>\n"
 "<h2>How it shows up</h2>\n"
 "<ul><li><b>In children:</b> failure to thrive, poor growth, vomiting, constipation, dehydration, rickets, and muscle weakness. Growth failure with an unexplained acidosis is the classic prompt.</li>"
 "<li><b>In adults:</b> recurrent calcium phosphate kidney stones, nephrocalcinosis on imaging, osteomalacia and bone pain, muscle weakness from hypokalaemia, and fatigue</li>"
 "<li><b>Hearing loss</b> in some inherited forms, which share a gene with the inner ear proton pump</li></ul>\n"
 "<h2>Causes</h2>\n"
 "<ul><li><b>Inherited,</b> through ATP6V1B1, ATP6V0A4 or SLC4A1, presenting in infancy or childhood, sometimes with deafness</li>"
 "<li><b>Autoimmune,</b> above all Sjogren's syndrome, and also lupus and rheumatoid arthritis. In an adult with new distal RTA, Sjogren's should be actively sought.</li>"
 "<li><b>Drugs:</b> amphotericin B, lithium, ifosfamide, topiramate and analgesic nephropathy</li>"
 "<li><b>Obstructive uropathy, sickle cell disease, chronic urinary infection</b> and transplant rejection</li></ul>\n"
 "<h2>How it is diagnosed</h2>\n"
 "<ul><li><b>Venous blood gas and electrolytes:</b> low bicarbonate, normal anion gap, low potassium</li>"
 "<li><b>Urine pH:</b> inappropriately high, above 5.5, in the face of systemic acidosis. This single pairing is the diagnosis.</li>"
 "<li><b>Urinary anion gap,</b> positive, reflecting a failure to excrete ammonium</li>"
 "<li><b>An acid load or furosemide-fludrocortisone test</b> where the picture is incomplete</li>"
 "<li><b>Ultrasound or CT</b> for nephrocalcinosis and stones, and a bone density scan</li>"
 "<li><b>Autoimmune screen,</b> genetic testing in children, and a medication review</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Alkali replacement,</b> as sodium bicarbonate or potassium citrate, which corrects the acidosis, raises urinary citrate and protects bone and kidneys. Potassium citrate is often preferred because it treats both problems at once.</li>"
 "<li><b>Slow-release preparations</b> improve adherence, since conventional dosing means tablets several times a day</li>"
 "<li><b>Potassium replacement,</b> corrected before giving alkali, because correcting acidosis drives potassium into cells and can worsen hypokalaemia dangerously</li>"
 "<li><b>Treat the underlying cause</b> and stop any contributing drug</li>"
 "<li><b>Vitamin D and calcium</b> for the bone disease, and stone prevention measures</li>"
 "<li><b>Lifelong monitoring</b> of growth in children, bicarbonate, potassium, kidney function, bone density and imaging for nephrocalcinosis</li></ul>\n"
 "<p>Treated adequately and early, growth normalises in children and stone formation and bone disease are largely prevented.</p>\n",
 [("What is distal renal tubular acidosis?", "A condition in which the kidney's collecting duct cannot excrete acid into the urine, causing acid to build up in the blood while the urine stays inappropriately alkaline."),
  ("What are the consequences?", "Low potassium, weak bones from calcium being released to buffer acid, calcium kidney stones and nephrocalcinosis, and in children poor growth and rickets."),
  ("How is it diagnosed?", "By a metabolic acidosis with a normal anion gap together with a urine pH that stays above 5.5. A positive urinary anion gap supports it."),
  ("What causes it in adults?", "Most often Sjogren's syndrome and other autoimmune disease, or drugs such as lithium, amphotericin B and topiramate. Obstruction and sickle cell disease are other causes."),
  ("How is it treated?", "With alkali replacement, usually potassium citrate, which corrects the acidosis, raises urinary citrate and protects the bones and kidneys. Potassium is corrected first."),
  ("Why does potassium fall rather than rise?", "Because sodium is reabsorbed in exchange for potassium when hydrogen cannot be excreted. This is the opposite of what happens in type 4 renal tubular acidosis.")],
 [],
 [DRTA],
 [("Kidney stones", "/kidney-stones/"), ("Chronic kidney disease", "/chronic-kidney-disease/"), ("Osteoporosis", "/osteoporosis/")],
 groups=["Kidneys and bladder", "Hormones"],
 blurb="Acidosis with urine that will not go below pH 5.5: low potassium, soft bones and stones.",
 search="distal renal tubular acidosis type 1 RTA urine pH normal anion gap hypokalaemia nephrocalcinosis potassium citrate Sjogren failure to thrive")

fact("ciguatera-poisoning", "Ciguatera Poisoning: Reef Fish and a Reversed Sense of Temperature",
 "Ciguatera poisoning explained: a toxin that accumulates in large reef fish, causing gut upset then strange nerve symptoms including cold things feeling burning hot, and symptoms that recur for months.",
 "Ciguatera poisoning", "Ciguatera poisoning",
 "The commonest seafood poisoning worldwide, caused by a toxin made by algae on coral reefs that concentrates up the food chain into large predatory fish. Gut symptoms come first, then neurological ones, including the strange reversal in which cold water feels burning. Cooking does not destroy it and the fish tastes normal.",
 "<h2>Where the toxin comes from</h2>\n"
 "<p>Dinoflagellates of the genus <i>Gambierdiscus</i> grow on dead coral and macroalgae and produce ciguatoxins. Herbivorous fish eat the algae, predatory fish eat them, and the toxin concentrates at each step. The largest, oldest reef predators carry the most.</p>\n"
 "<ul><li><b>High-risk fish:</b> Spanish mackerel, coral trout, barracuda, red bass, chinaman fish, paddletail, grouper, snapper, moray eel, and large reef fish generally</li>"
 "<li><b>Head, liver and roe</b> carry the highest concentrations and should not be eaten from reef fish</li>"
 "<li><b>Australian hotspots:</b> Queensland reef waters, with outbreaks recorded as far south as New South Wales. It also occurs across the Pacific, Caribbean and Indian Oceans.</li>"
 "<li><b>The toxin is heat stable,</b> freezing stable and tasteless. No preparation makes a ciguatoxic fish safe, and no practical home test exists.</li></ul>\n"
 "<h2>Symptoms</h2>\n"
 "<p>Onset is usually within 1 to 6 hours and almost always within 24.</p>\n"
 "<ul><li><b>Gastrointestinal first:</b> nausea, vomiting, abdominal cramps and watery diarrhoea, settling within a day or two</li>"
 "<li><b>Then neurological,</b> which is what distinguishes it:<ul>"
 "<li><b>Cold allodynia:</b> cold objects or water feel burning, painful or electric. Frequently described as reversal of hot and cold, and it is close to diagnostic.</li>"
 "<li>Tingling and numbness of the lips, tongue, hands and feet</li>"
 "<li>A sensation of loose or painful teeth</li>"
 "<li>Itching, often intense and worse after alcohol</li>"
 "<li>Muscle and joint aches, weakness, fatigue</li>"
 "<li>Headache, metallic taste, blurred vision</li></ul></li>"
 "<li><b>Cardiovascular</b> in severe cases: slow heart rate and low blood pressure</li></ul>\n"
 "<h2>The long tail</h2>\n"
 "<p>Neurological symptoms commonly persist for weeks to months, and in some people years. More unusually, they <b>recur</b>, triggered by alcohol, nuts, fish, caffeine or exercise, sometimes long after the original episode. People need to be told this at the outset, and advised to avoid those triggers until symptoms have settled fully.</p>\n"
 "<h2>Diagnosis and treatment</h2>\n"
 "<ul><li><b>Clinical,</b> based on the meal history and the pattern. Testing fish is possible in reference laboratories but rarely available in time.</li>"
 "<li><b>No antidote.</b> Treatment is supportive: fluids, antiemetics, and analgesia.</li>"
 "<li><b>Intravenous mannitol</b> has been used for neurological symptoms, with trial evidence that is equivocal. It is still given in some centres within the first days.</li>"
 "<li><b>Amitriptyline, gabapentin or pregabalin</b> for the persistent neuropathic symptoms and itch</li>"
 "<li><b>Atropine</b> for symptomatic bradycardia</li>"
 "<li><b>Avoid alcohol, fish, nuts and caffeine</b> until symptoms have fully resolved, usually for three to six months</li>"
 "<li><b>Notify public health,</b> since clusters identify a contaminated catch and prevent further cases</li></ul>\n"
 "<h2>Prevention</h2>\n"
 "<ul><li>Avoid very large reef predators, particularly Spanish mackerel over about 10 kg and large coral trout</li>"
 "<li>Never eat the head, liver, roe or viscera of reef fish</li>"
 "<li>Follow local advice on waters and species known to be risky, which is specific and changes</li>"
 "<li>Remember that repeat exposure tends to produce worse illness, so anyone who has had it should avoid reef fish long term</li></ul>\n",
 [("What is ciguatera poisoning?", "Poisoning from ciguatoxins made by algae on coral reefs, which concentrate up the food chain into large predatory reef fish. It causes gut upset followed by neurological symptoms."),
  ("What is the reversal of hot and cold?", "Cold allodynia: cold objects or water feel burning, painful or electric. It is one of the most characteristic features of ciguatera poisoning."),
  ("Does cooking destroy the toxin?", "No. The toxin is heat and freeze stable and tasteless, and the fish looks and tastes normal, so no preparation method makes it safe."),
  ("How long do symptoms last?", "Gut symptoms settle in a day or two, but neurological symptoms often persist for weeks to months and can recur, triggered by alcohol, fish, nuts, caffeine or exercise."),
  ("Is there a treatment?", "No antidote. Treatment is supportive, with amitriptyline or gabapentinoids for the persistent nerve symptoms. Mannitol has been used with equivocal evidence."),
  ("Which fish are risky in Australia?", "Large reef predators in Queensland waters, especially big Spanish mackerel, coral trout, barracuda, red bass and chinaman fish. The head, liver and roe carry the most toxin.")],
 [],
 [CIG],
 [("Bites and stings", "/bites-and-stings/"), ("Gastro", "/gastro/"), ("Travel vaccines", "/travel-vaccines/")],
 groups=["Travel and outdoors", "Gut"],
 blurb="A reef fish that tastes fine, then months of tingling and cold water that burns.",
 search="ciguatera poisoning ciguatoxin Gambierdiscus reef fish Spanish mackerel coral trout cold allodynia temperature reversal mannitol Queensland")

fact("acromegaly", "Acromegaly: Growth Hormone That Never Stopped",
 "Acromegaly explained: a pituitary tumour making growth hormone in adulthood, the slow change in hands, feet and face that old photographs reveal, and the surgery and medicines that control it.",
 "Acromegaly", "Acromegaly",
 "A benign pituitary tumour secretes growth hormone after the growth plates have closed. Bones thicken rather than lengthen, soft tissue enlarges, and the changes are so gradual that the average delay to diagnosis is about a decade. Old photographs are often the most useful investigation in the room.",
 "<h2>What changes</h2>\n"
 "<ul><li><b>Hands and feet:</b> rings become tight, shoe size increases in adulthood. These are the two questions that most often open the diagnosis.</li>"
 "<li><b>Face:</b> prominent brow and jaw, increased spacing of the teeth, enlarged nose and lips, deepened voice</li>"
 "<li><b>Tongue enlargement,</b> contributing to obstructive sleep apnoea, which affects most people with the condition</li>"
 "<li><b>Skin:</b> thickened, oily, excessive sweating, skin tags</li>"
 "<li><b>Joints:</b> arthropathy of the large joints and spine, often the most disabling long-term problem and only partly reversible</li>"
 "<li><b>Carpal tunnel syndrome,</b> frequently bilateral</li>"
 "<li><b>Headache and visual field loss</b> if the tumour presses on the optic chiasm, classically a bitemporal hemianopia</li></ul>\n"
 "<h2>Why it matters beyond appearance</h2>\n"
 "<ul><li><b>Cardiovascular:</b> hypertension, cardiomyopathy, arrhythmia. This drives most of the excess mortality.</li>"
 "<li><b>Metabolic:</b> diabetes and impaired glucose tolerance in a large proportion</li>"
 "<li><b>Sleep apnoea,</b> which is both common and under-treated</li>"
 "<li><b>Colonic polyps and an increased risk of bowel cancer,</b> so colonoscopy is part of care</li>"
 "<li><b>Hypopituitarism</b> from compression of the rest of the gland, and in women menstrual disturbance</li>"
 "<li><b>Mortality</b> is raised roughly twofold when the disease is uncontrolled, and returns close to normal when growth hormone and IGF-1 are controlled</li></ul>\n"
 "<h2>Diagnosis</h2>\n"
 "<ul><li><b>IGF-1,</b> the screening test. It integrates growth hormone exposure over time, so a single level is interpretable, unlike growth hormone itself which pulses.</li>"
 "<li><b>Oral glucose tolerance test with growth hormone measurement:</b> glucose should suppress growth hormone, and failure to suppress confirms the diagnosis</li>"
 "<li><b>Pituitary MRI</b> to find and size the adenoma, most of which are macroadenomas by the time of diagnosis</li>"
 "<li><b>Visual fields</b> where the tumour approaches the chiasm</li>"
 "<li><b>Assessment of the rest of pituitary function,</b> plus echocardiography, sleep study, glucose and colonoscopy</li>"
 "<li><b>Rarely, ectopic GHRH secretion</b> from a neuroendocrine tumour, worth considering when the pituitary looks normal</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Transsphenoidal surgery</b> by an experienced pituitary surgeon is first line, and cures a majority of microadenomas and a minority of large invasive ones</li>"
 "<li><b>Somatostatin receptor ligands</b> (octreotide, lanreotide, pasireotide) as first-line medical therapy or after incomplete surgery</li>"
 "<li><b>Pegvisomant,</b> a growth hormone receptor antagonist, which normalises IGF-1 in most people who do not respond to somatostatin analogues</li>"
 "<li><b>Cabergoline,</b> useful in milder disease and alongside other agents</li>"
 "<li><b>Radiotherapy,</b> usually stereotactic, for residual or recurrent disease, accepting a long delay to effect and a high rate of later hypopituitarism</li>"
 "<li><b>Multidisciplinary care</b> through a pituitary centre, with lifelong monitoring of IGF-1, pituitary function, cardiovascular risk, sleep apnoea, joints and colonoscopy</li></ul>\n"
 "<p>Soft tissue changes improve substantially with treatment. Bony changes and established joint damage do not reverse, which is a further argument for diagnosing it earlier than a decade in.</p>\n",
 [("What is acromegaly?", "Excess growth hormone in adulthood, almost always from a benign pituitary tumour. Bones thicken and soft tissues enlarge, changing the hands, feet and face slowly over years."),
  ("What are the earliest signs?", "Rings becoming tight and shoe size increasing in adulthood, along with increased sweating, headache, carpal tunnel syndrome and snoring."),
  ("Why does diagnosis take so long?", "Because the changes are very gradual. Comparing current appearance with photographs from ten or twenty years earlier is often what makes it obvious."),
  ("How is it diagnosed?", "By measuring IGF-1, then confirming with a glucose tolerance test showing failure of growth hormone to suppress, followed by pituitary MRI."),
  ("What is the treatment?", "Transsphenoidal surgery first, with somatostatin receptor ligands, pegvisomant or cabergoline for residual disease, and radiotherapy if needed."),
  ("Do the changes reverse?", "Soft tissue changes improve substantially with treatment. Bony changes and established joint damage do not, which is why earlier diagnosis matters.")],
 [],
 [ACRO],
 [("Type 2 diabetes", "/type-2-diabetes/"), ("Sleep", "/sleep/"), ("Osteoarthritis", "/osteoarthritis/")],
 groups=["Hormones"],
 blurb="Rings that no longer fit and a shoe size that keeps climbing: the photographs make the diagnosis.",
 search="acromegaly growth hormone IGF-1 pituitary adenoma transsphenoidal surgery octreotide lanreotide pegvisomant sleep apnoea prognathism carpal tunnel")

fact("carbon-monoxide-poisoning", "Carbon Monoxide Poisoning: The Headache With No Smell",
 "Carbon monoxide poisoning explained: why pulse oximetry is falsely normal, the household and vehicle sources, the delayed brain injury weeks later, and when hyperbaric oxygen is used.",
 "Carbon monoxide poisoning", "Carbon monoxide poisoning",
 "Carbon monoxide has no colour, smell or taste. It binds haemoglobin far more avidly than oxygen and poisons the mitochondria as well. Symptoms are a headache and nausea that could be anything, the pulse oximeter reads normal, and the only way to find it is to think of it.",
 "<h2>What it does</h2>\n"
 "<p>Carbon monoxide binds haemoglobin roughly 200 to 250 times more tightly than oxygen, forming carboxyhaemoglobin, which cannot carry oxygen and also shifts the dissociation curve so that the remaining oxygen is released less readily. Beyond that, it binds cytochrome c oxidase in mitochondria, impairing energy production even after the blood levels fall, and triggers inflammation and free radical injury. That second mechanism explains why neurological damage does not track carboxyhaemoglobin levels.</p>\n"
 "<h2>Where it comes from</h2>\n"
 "<ul><li><b>Faulty or unflued gas heaters,</b> the classic Australian winter cause, and the reason heaters need regular servicing and carbon monoxide testing</li>"
 "<li><b>Blocked flues</b> on gas appliances, including from bird nests</li>"
 "<li><b>Charcoal or gas barbecues, camp stoves and heaters used indoors or in tents,</b> which kill people every year</li>"
 "<li><b>Generators</b> run in garages or near windows, particularly after storms and power outages</li>"
 "<li><b>Vehicle exhaust,</b> including boats and idling cars in enclosed spaces</li>"
 "<li><b>House fires,</b> where it coexists with cyanide toxicity</li>"
 "<li><b>Methylene chloride</b> paint strippers, which the liver converts to carbon monoxide hours after exposure</li>"
 "<li><b>Shisha and hookah smoking</b></li></ul>\n"
 "<h2>Symptoms</h2>\n"
 "<ul><li><b>Headache,</b> the most common, with dizziness, nausea, vomiting and fatigue</li>"
 "<li><b>Confusion, poor coordination, visual disturbance</b></li>"
 "<li><b>Chest pain and breathlessness,</b> and myocardial injury in around a third of moderate to severe cases</li>"
 "<li><b>Collapse, seizures, coma</b> in severe poisoning</li>"
 "<li><b>Clues to look for:</b> several people or pets in a household unwell together, symptoms that improve when away from home and return on going back, and winter onset. Cherry-red skin is a late and unreliable sign.</li></ul>\n"
 "<h2>The trap with pulse oximetry</h2>\n"
 "<p>A standard pulse oximeter cannot distinguish carboxyhaemoglobin from oxyhaemoglobin, so it reads normal, often 98 or 99 per cent, in a severely poisoned patient. The tests that matter are a <b>blood gas with co-oximetry</b> measuring carboxyhaemoglobin directly, or a <b>CO-oximeter</b>. A normal saturation reading is not reassurance.</p>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Remove from the source</b> and give <b>100 per cent oxygen</b> by a tight-fitting non-rebreather mask immediately. This shortens the half-life of carboxyhaemoglobin from around five hours on room air to about one hour.</li>"
 "<li><b>Continue oxygen</b> until carboxyhaemoglobin is below about 5 per cent and symptoms have resolved, not simply until the level falls</li>"
 "<li><b>ECG and troponin,</b> given the cardiac risk</li>"
 "<li><b>Hyperbaric oxygen</b> is considered for loss of consciousness, neurological signs, carboxyhaemoglobin above about 25 per cent, cardiac involvement, or pregnancy. It reduces, though does not eliminate, long-term neurological effects. Availability and transfer time are practical limits, and the evidence is debated rather than settled.</li>"
 "<li><b>In pregnancy,</b> fetal haemoglobin binds carbon monoxide even more avidly and the fetus clears it more slowly, so treatment thresholds are lower and oxygen is given for longer</li>"
 "<li><b>Consider cyanide</b> in fire victims and treat empirically where indicated</li></ul>\n"
 "<h2>The delayed syndrome</h2>\n"
 "<p>Between 15 and 40 per cent of people have long-term neurocognitive problems. Some develop <b>delayed neuropsychiatric sequelae</b> two to six weeks after apparent recovery: memory and concentration difficulty, personality change, parkinsonism, incontinence and low mood, with white matter changes on MRI. Everyone treated should be told this can happen and followed up, because otherwise it is attributed to something else entirely.</p>\n"
 "<h2>Prevention</h2>\n"
 "<ul><li>Have gas heaters and appliances serviced and carbon monoxide tested at least every two years</li>"
 "<li>Never use a barbecue, camp stove, generator or outdoor heater indoors, in a tent, garage or caravan</li>"
 "<li>Fit a carbon monoxide alarm, especially with unflued gas heating</li>"
 "<li>Do not run a car or boat engine in an enclosed space</li>"
 "<li>If an alarm sounds or several people in a home feel unwell together, get everyone outside and call for help</li></ul>\n",
 [("Why does a pulse oximeter read normal in carbon monoxide poisoning?", "Because it cannot tell carboxyhaemoglobin from oxyhaemoglobin. A blood gas with co-oximetry is needed to measure carbon monoxide directly."),
  ("What are the symptoms?", "Headache, dizziness, nausea, vomiting and fatigue, progressing to confusion, chest pain, collapse and seizures. Several people or pets unwell in the same house is a strong clue."),
  ("Where does it come from?", "Faulty or unflued gas heaters, blocked flues, barbecues or generators used indoors, vehicle exhaust in enclosed spaces, house fires and some paint strippers."),
  ("How is it treated?", "100 per cent oxygen by a tight-fitting mask immediately, continued until carboxyhaemoglobin is below about 5 per cent and symptoms resolve. Hyperbaric oxygen is considered in severe cases."),
  ("What are delayed neuropsychiatric sequelae?", "Memory, concentration and personality problems, parkinsonism or low mood developing two to six weeks after apparent recovery, in a proportion of those poisoned."),
  ("How can it be prevented?", "Service gas appliances every two years, fit a carbon monoxide alarm, and never use barbecues, camp stoves or generators indoors, in a tent, garage or caravan.")],
 [],
 [CO],
 [("Decompression sickness", "/decompression-sickness/"), ("Burns and scalds", "/burns-and-scalds/"), ("Heatstroke", "/heatstroke/")],
 groups=["Other", "Lungs and breathing"],
 blurb="A winter headache with a normal oxygen saturation: the oximeter cannot see it, so you have to think of it.",
 search="carbon monoxide poisoning carboxyhaemoglobin pulse oximetry false normal unflued gas heater generator hyperbaric oxygen delayed neuropsychiatric sequelae CO alarm")

fact("haemophilia-b", "Haemophilia B: Christmas Disease",
 "Haemophilia B explained: inherited factor IX deficiency causing joint and muscle bleeding, how it differs from haemophilia A, and the gene therapy that now offers a single-dose treatment.",
 "Haemophilia B", "Haemophilia B",
 "An inherited deficiency of clotting factor IX, causing bleeding into joints and muscles. It is about a fifth as common as haemophilia A and clinically almost identical, so it is separated only by laboratory testing. It is also called Christmas disease, after Stephen Christmas, the first patient described, in 1952.",
 "<h2>The basics</h2>\n"
 "<ul><li><b>X-linked recessive,</b> so it almost always affects males, while female carriers can have reduced factor levels and genuine bleeding symptoms that have historically been dismissed</li>"
 "<li><b>Around 1 in 30,000 male births,</b> roughly one fifth the frequency of haemophilia A</li>"
 "<li><b>Severity by factor level:</b> severe under 1 per cent of normal, moderate 1 to 5, mild 5 to 40</li>"
 "<li><b>About a third of cases</b> arise from new mutations with no family history</li></ul>\n"
 "<h2>How it presents</h2>\n"
 "<ul><li><b>Haemarthrosis:</b> bleeding into joints, typically knees, ankles and elbows. Children describe a tingling aura before the pain and swelling. Repeated bleeds destroy the joint, and arthropathy is the main long-term disability.</li>"
 "<li><b>Muscle haematomas,</b> including iliopsoas bleeds that present as hip or groin pain and can compress the femoral nerve</li>"
 "<li><b>Prolonged bleeding after procedures,</b> dental extraction and circumcision</li>"
 "<li><b>Intracranial haemorrhage,</b> the most feared complication, sometimes after trivial head injury</li>"
 "<li><b>Severe disease</b> usually presents in the first year or two of life as the child becomes mobile; mild disease may not declare itself until surgery or injury in adulthood</li></ul>\n"
 "<h2>Diagnosis</h2>\n"
 "<ul><li><b>Prolonged APTT</b> with a normal prothrombin time, which corrects on mixing with normal plasma</li>"
 "<li><b>Factor IX assay,</b> which makes the diagnosis and grades severity. Factor VIII is normal, distinguishing it from haemophilia A.</li>"
 "<li><b>Genetic testing</b> of F9, which identifies the variant, enables carrier testing and predicts inhibitor risk</li>"
 "<li><b>Von Willebrand disease</b> is excluded, since it can also prolong the APTT</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Factor IX replacement,</b> recombinant or plasma-derived, given on demand for bleeds or as regular prophylaxis. Prophylaxis from early childhood prevents joint damage and is now standard in severe disease.</li>"
 "<li><b>Extended half-life factor IX products,</b> which have reduced infusion frequency to roughly weekly or fortnightly</li>"
 "<li><b>Gene therapy:</b> etranacogene dezaparvovec, an adeno-associated viral vector delivering a high-activity factor IX variant. In a phase 3 trial a single infusion raised factor IX levels durably and reduced the annualised bleeding rate, with most participants stopping prophylaxis altogether. Liver enzymes are monitored and some patients need steroids.</li>"
 "<li><b>Tranexamic acid</b> for mucosal bleeding and dental work, though not for urinary tract bleeding</li>"
 "<li><b>Inhibitors</b> (antibodies against factor IX) develop in a small percentage, less often than in haemophilia A, but can cause anaphylaxis and nephrotic syndrome, which is a particular feature of haemophilia B</li>"
 "<li><b>Avoid intramuscular injections, aspirin and non-steroidal anti-inflammatories</b></li>"
 "<li><b>Specialist haemophilia treatment centre care,</b> physiotherapy, dental care, vaccination (subcutaneously), and a treatment plan the family carries</li></ul>\n"
 "<h2>Get urgent help for</h2>\n"
 "<ul><li>Any head injury, however minor, before symptoms appear</li>"
 "<li>Severe headache, vomiting, drowsiness or confusion</li>"
 "<li>Hip or groin pain with difficulty straightening the leg, which may be an iliopsoas bleed</li>"
 "<li>Bleeding into the neck or throat, or difficulty breathing or swallowing</li>"
 "<li>A joint that is swollen, hot and painful: treat early, because early factor shortens the bleed and protects the joint</li></ul>\n",
 [("What is haemophilia B?", "An inherited deficiency of clotting factor IX, causing bleeding into joints and muscles. It is also called Christmas disease, after the first patient described in 1952."),
  ("How is it different from haemophilia A?", "Haemophilia A is factor VIII deficiency and is about five times more common. The two are clinically almost identical and are separated by measuring the individual factors."),
  ("Can women have haemophilia B?", "It is X-linked, so it mainly affects males, but female carriers can have reduced factor levels and genuine bleeding symptoms that have often been overlooked."),
  ("What is the main long-term problem?", "Joint damage from repeated bleeding into knees, ankles and elbows. Regular factor prophylaxis from early childhood prevents it."),
  ("Is there a gene therapy?", "Yes. Etranacogene dezaparvovec, given as a single infusion, raised factor IX levels durably in a phase 3 trial and allowed most participants to stop regular prophylaxis."),
  ("What should be avoided?", "Intramuscular injections, aspirin and non-steroidal anti-inflammatory drugs. Any head injury needs urgent treatment before symptoms appear.")],
 [],
 [HB],
 [("Iron deficiency", "/iron/"), ("Blood tests", "/blood-tests/"), ("Rare conditions", "/rare-conditions/")],
 groups=["Blood and nutrition"],
 blurb="Factor IX missing: joint bleeds, and now a single-dose gene therapy that ends regular infusions.",
 search="haemophilia B Christmas disease factor IX X-linked haemarthrosis prophylaxis extended half-life etranacogene dezaparvovec gene therapy inhibitors tranexamic acid")

fact("sjogrens-syndrome", "Sjogren's Syndrome: Dry Eyes, Dry Mouth, and a Lot More",
 "Sjogren's syndrome explained: an autoimmune attack on tear and saliva glands causing dryness, fatigue and joint pain, the dental consequences, and the lymphoma risk that drives follow-up.",
 "Sjogren's syndrome", "Sjogren's syndrome",
 "An autoimmune disease in which lymphocytes infiltrate and destroy the glands that make tears and saliva. The dryness is what people notice, but fatigue and joint pain are often more disabling, and the condition affects kidneys, nerves, lungs and the risk of lymphoma.",
 "<h2>Symptoms</h2>\n"
 "<ul><li><b>Dry eyes:</b> gritty, burning, a foreign body sensation, light sensitivity, and paradoxically watering as the eye reflexively overcompensates</li>"
 "<li><b>Dry mouth:</b> difficulty swallowing dry food without water, altered taste, a sore or burning mouth, difficulty speaking for long, and needing water at night</li>"
 "<li><b>Fatigue,</b> reported as the most disabling symptom by many, and frequently underweighted by clinicians</li>"
 "<li><b>Joint pain</b> and inflammatory arthritis without erosion</li>"
 "<li><b>Dryness elsewhere:</b> nose, throat, skin, vagina, with dyspareunia</li>"
 "<li><b>Parotid or submandibular swelling,</b> intermittent or persistent. Persistent one-sided swelling is a warning sign for lymphoma.</li>"
 "<li><b>Raynaud phenomenon</b></li></ul>\n"
 "<h2>Beyond the glands</h2>\n"
 "<ul><li><b>Kidney:</b> interstitial nephritis and distal renal tubular acidosis, which can cause low potassium and stones</li>"
 "<li><b>Nervous system:</b> small fibre neuropathy causing burning pain, sensory ganglionopathy, and cranial neuropathies including trigeminal</li>"
 "<li><b>Lung:</b> interstitial lung disease and airway dryness causing chronic cough</li>"
 "<li><b>Blood:</b> cytopenias, cryoglobulinaemia, and low complement</li>"
 "<li><b>Pregnancy:</b> anti-Ro and anti-La antibodies cross the placenta and can cause neonatal lupus and congenital heart block, so pregnancy needs specific monitoring</li>"
 "<li><b>Lymphoma:</b> the risk of non-Hodgkin lymphoma, particularly MALT lymphoma of the parotid, is raised many-fold. The predictors are persistent gland swelling, low complement C4, cryoglobulins and purpura, and those findings change the intensity of follow-up.</li></ul>\n"
 "<h2>Diagnosis</h2>\n"
 "<ul><li><b>Anti-Ro (SSA) and anti-La (SSB) antibodies,</b> antinuclear antibody and rheumatoid factor</li>"
 "<li><b>Schirmer test</b> and ocular staining score for tear production and surface damage</li>"
 "<li><b>Unstimulated salivary flow rate</b></li>"
 "<li><b>Labial minor salivary gland biopsy,</b> showing focal lymphocytic sialadenitis, where antibodies are negative</li>"
 "<li><b>Salivary gland ultrasound,</b> increasingly used and far less invasive</li>"
 "<li><b>Exclusion of mimics:</b> medication side effects (anticholinergics, antidepressants, antihistamines, diuretics), IgG4-related disease, sarcoidosis, hepatitis C, HIV, previous head and neck radiotherapy, and simple age-related dryness</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<p>There is no treatment that restores the glands, so management is symptom control plus treatment of organ involvement.</p>\n"
 "<ul><li><b>Eyes:</b> preservative-free lubricants used frequently, gels or ointment at night, punctal plugs, and ciclosporin or lifitegrast drops for inflammation</li>"
 "<li><b>Mouth:</b> frequent sips of water, sugar-free gum, saliva substitutes, and pilocarpine or cevimeline to stimulate flow</li>"
 "<li><b>Dental care is central.</b> Saliva protects teeth, and without it decay accelerates dramatically. High-fluoride toothpaste, three to four monthly dental review and avoiding sugary drinks and lozenges matter as much as any drug.</li>"
 "<li><b>Hydroxychloroquine</b> for fatigue, joint pain and rash, widely used though trial evidence is mixed</li>"
 "<li><b>Immunosuppression or rituximab</b> for significant organ involvement rather than for dryness alone</li>"
 "<li><b>Exercise and sleep</b> for fatigue, with realistic pacing</li>"
 "<li><b>Review medications</b> that worsen dryness</li></ul>\n",
 [("What is Sjogren's syndrome?", "An autoimmune disease in which the immune system attacks the glands that make tears and saliva, causing dry eyes and mouth, along with fatigue and joint pain."),
  ("What is the most disabling symptom?", "Many people report fatigue rather than dryness as the hardest part, along with joint and muscle pain. The dryness is the most visible but not always the worst."),
  ("Why does it damage teeth?", "Saliva protects teeth against decay. Without it, decay accelerates dramatically, so high-fluoride toothpaste and three to four monthly dental review are central to care."),
  ("How is it diagnosed?", "With anti-Ro and anti-La antibodies, tear and saliva measurement, and where needed a lip gland biopsy or salivary gland ultrasound, after excluding medications and other causes of dryness."),
  ("Is there a lymphoma risk?", "Yes, raised many-fold, particularly MALT lymphoma of the parotid. Persistent one-sided gland swelling, low complement C4, cryoglobulins and purpura are the warning features."),
  ("What does it mean for pregnancy?", "Anti-Ro and anti-La antibodies cross the placenta and can cause neonatal lupus and congenital heart block, so pregnancy requires specific monitoring.")],
 [],
 [SJ],
 [("Dry eye", "/dry-eye/"), ("Lupus", "/lupus/"), ("Distal renal tubular acidosis", "/distal-renal-tubular-acidosis/")],
 groups=["Bones and joints", "Other"],
 blurb="Dry eyes and mouth are the headline; fatigue, kidneys, nerves and a lymphoma risk are the rest of it.",
 search="Sjogren syndrome sicca dry eyes dry mouth anti-Ro SSA anti-La SSB Schirmer test labial gland biopsy pilocarpine hydroxychloroquine MALT lymphoma parotid")

fact("patent-ductus-arteriosus", "Patent Ductus Arteriosus: A Fetal Shortcut That Should Have Closed",
 "Patent ductus arteriosus explained: the vessel that bypasses the lungs before birth and sometimes stays open, the machinery murmur, and why treating it in preterm babies is now debated.",
 "Patent ductus arteriosus", "Patent ductus arteriosus",
 "Before birth the lungs are not used, so a vessel called the ductus arteriosus shunts blood from the pulmonary artery straight into the aorta. It normally closes within days of birth. When it stays open, blood flows the other way, from aorta to lungs, flooding them and overworking the heart.",
 "<h2>Why it normally closes</h2>\n"
 "<p>In the fetus the ductus is held open by low oxygen and by prostaglandin E2 from the placenta. At birth, oxygen rises and placental prostaglandins disappear, the muscular wall constricts, and the vessel is permanently sealed over the following days to weeks. In preterm babies both signals are weaker and the ductal wall is less responsive, so it stays open far more often. Around two-thirds of babies born before 28 weeks have one.</p>\n"
 "<h2>What it causes</h2>\n"
 "<ul><li><b>Small:</b> often silent, found on a murmur or incidentally</li>"
 "<li><b>Moderate to large in preterm babies:</b> difficulty weaning from ventilation, pulmonary haemorrhage, and associations with chronic lung disease, necrotising enterocolitis and intraventricular haemorrhage</li>"
 "<li><b>In older children and adults:</b> breathlessness, poor feeding and growth in infancy, recurrent chest infections, heart failure</li>"
 "<li><b>Pulmonary hypertension,</b> and if long untreated, Eisenmenger syndrome where the shunt reverses and becomes inoperable</li>"
 "<li><b>Endarteritis,</b> infection of the ductus, which is the reason even small ducts were historically closed</li></ul>\n"
 "<h2>Signs</h2>\n"
 "<ul><li><b>A continuous machinery murmur</b> below the left clavicle, running through systole and diastole without a break. In preterm infants the murmur is often systolic only, or absent.</li>"
 "<li><b>Bounding pulses and a wide pulse pressure,</b> because blood runs off into the pulmonary circulation during diastole</li>"
 "<li><b>An active precordium</b> and signs of heart failure where the shunt is large</li>"
 "<li><b>Echocardiography</b> is definitive and quantifies the size and direction of flow</li></ul>\n"
 "<h2>Treatment in preterm babies, and the change in thinking</h2>\n"
 "<p>For decades every patent ductus in a preterm baby was treated. That has been substantially revised. Many close spontaneously, trials of early routine treatment have not shown the expected improvements in chronic lung disease or survival, and conservative management is now a legitimate approach for many infants. Current practice is selective: treat the babies who are symptomatic, with a large shunt, and who are not improving.</p>\n"
 "<ul><li><b>Ibuprofen or paracetamol,</b> which inhibit prostaglandin synthesis and close the duct in a majority. Paracetamol has gained ground because it avoids the renal and gastrointestinal effects of ibuprofen and indomethacin.</li>"
 "<li><b>Surgical ligation</b> for those who fail medical treatment and remain ventilator dependent, now used far less often</li>"
 "<li><b>Transcatheter closure,</b> increasingly feasible even in very small infants</li>"
 "<li><b>Supportive measures:</b> careful fluid management and respiratory support</li></ul>\n"
 "<h2>In older children and adults</h2>\n"
 "<p>A persistent patent ductus beyond infancy is closed, usually by a transcatheter device through the femoral vessels, which is a day procedure with excellent results. Surgery is reserved for anatomy unsuited to a device. Closure is not performed once irreversible pulmonary hypertension with shunt reversal has developed.</p>\n"
 "<h2>The other side of it</h2>\n"
 "<p>In some congenital heart conditions, the ductus is the only route by which blood reaches the lungs or the body. In those babies it is deliberately kept open with a prostaglandin E1 infusion until surgery. A collapsing newborn in the first days of life may be ductus-dependent, and prostaglandin is life-saving.</p>\n",
 [("What is a patent ductus arteriosus?", "A blood vessel that bypasses the lungs before birth and normally closes within days. When it stays open, blood flows from the aorta into the lungs, overloading them and the heart."),
  ("Why is it so common in premature babies?", "Because the signals that close it, a rise in oxygen and the loss of placental prostaglandins, are weaker, and the ductal wall is less responsive. Around two-thirds of babies born before 28 weeks have one."),
  ("What is a machinery murmur?", "A continuous murmur below the left clavicle that runs through both systole and diastole without a break. In preterm infants the murmur is often only systolic or absent."),
  ("Does it always need treating?", "No. Thinking has changed considerably. Many close on their own, and trials of routine early treatment did not show the expected benefits, so treatment is now selective."),
  ("How is it treated?", "With ibuprofen or paracetamol in preterm infants, and transcatheter device closure in older children and adults, with surgery reserved for unsuitable anatomy."),
  ("Is a ductus ever kept open deliberately?", "Yes. In some congenital heart conditions it is the only route blood takes to the lungs or body, and a prostaglandin infusion keeps it open until surgery.")],
 [],
 [PDA],
 [("Fever in children", "/fever-in-children/"), ("Rheumatic mitral stenosis", "/rheumatic-mitral-stenosis/"), ("Infective endocarditis", "/infective-endocarditis/")],
 groups=["Babies and children", "Heart and lifestyle"],
 blurb="A fetal bypass that should close at birth: a continuous machinery murmur and bounding pulses.",
 search="patent ductus arteriosus PDA preterm machinery murmur bounding pulses ibuprofen paracetamol indomethacin transcatheter device closure prostaglandin ductus dependent")

fact("lithium-toxicity", "Lithium Toxicity: A Narrow Window and a Long Tail",
 "Lithium toxicity explained: why dehydration, NSAIDs and ACE inhibitors tip levels over, the difference between acute and chronic toxicity, and the neurological damage that can persist.",
 "Lithium toxicity", "Lithium toxicity",
 "Lithium remains one of the most effective treatments in psychiatry and has one of the narrowest therapeutic windows in medicine. The difference between a therapeutic level and a toxic one is small, kidneys clear it entirely, and anything that reduces kidney perfusion can push a stable patient into toxicity.",
 "<h2>Why the window is so narrow</h2>\n"
 "<p>Lithium is handled by the kidney like sodium. When the body is sodium depleted or renal perfusion falls, the proximal tubule reabsorbs more sodium and more lithium along with it, and levels climb. There is no metabolism and no alternative route of elimination.</p>\n"
 "<p>Therapeutic levels are usually quoted as 0.6 to 0.8 mmol/L for maintenance, with toxicity typically above 1.2 to 1.5. Crucially, in chronic toxicity the level correlates poorly with how unwell the patient is: lithium distributes slowly into the brain, so someone can be severely affected with a level that looks only modestly raised.</p>\n"
 "<h2>What tips people over</h2>\n"
 "<ul><li><b>Dehydration:</b> gastroenteritis, hot weather, fever, reduced intake. A vomiting illness in someone on lithium is a reason to check a level.</li>"
 "<li><b>Non-steroidal anti-inflammatories,</b> including over-the-counter ibuprofen</li>"
 "<li><b>ACE inhibitors and angiotensin receptor blockers</b></li>"
 "<li><b>Thiazide diuretics</b></li>"
 "<li><b>Low-sodium diets</b></li>"
 "<li><b>Declining kidney function,</b> including from lithium itself over years</li>"
 "<li><b>Deliberate overdose</b></li></ul>\n"
 "<h2>Three patterns</h2>\n"
 "<ul><li><b>Acute:</b> an overdose in someone not previously taking it. Gastrointestinal symptoms dominate, neurological effects are delayed, and the outlook is relatively good because the brain has not had time to accumulate it.</li>"
 "<li><b>Acute on chronic:</b> an overdose in someone already taking lithium. More serious, because brain stores are already loaded.</li>"
 "<li><b>Chronic:</b> gradual accumulation in someone taking it as prescribed, usually after an intercurrent illness or drug interaction. This is the most dangerous, and levels can be deceptively unimpressive.</li></ul>\n"
 "<h2>Features</h2>\n"
 "<ul><li><b>Early:</b> coarse tremor (distinct from the fine physiological tremor lithium often causes), nausea, vomiting, diarrhoea, muscle weakness</li>"
 "<li><b>Moderate:</b> confusion, slurred speech, ataxia, myoclonic jerks, hyperreflexia, agitation</li>"
 "<li><b>Severe:</b> seizures, coma, hyperthermia, cardiovascular collapse, arrhythmia</li>"
 "<li><b>Renal:</b> nephrogenic diabetes insipidus with large volumes of dilute urine and consequent thirst, which worsens the dehydration and the toxicity</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Stop the lithium</b> and any contributing drug</li>"
 "<li><b>Intravenous sodium chloride 0.9 per cent</b> to restore volume and sodium, which is the main way of increasing lithium clearance</li>"
 "<li><b>Serial levels, electrolytes and renal function,</b> because a single level is not enough: levels may rise after presentation, particularly with slow-release preparations</li>"
 "<li><b>Whole bowel irrigation</b> after a large ingestion of a slow-release product. Activated charcoal does not bind lithium.</li>"
 "<li><b>Haemodialysis</b> for severe neurological features, kidney impairment that prevents clearance, or very high levels. Rebound rises after dialysis are common and often require a second session.</li>"
 "<li><b>Avoid diuretics</b> and avoid correcting sodium too quickly</li>"
 "<li><b>Involve the poisons information centre.</b> In Australia, 13 11 26.</li></ul>\n"
 "<h2>SILENT</h2>\n"
 "<p><b>Syndrome of irreversible lithium-effectuated neurotoxicity</b>: persistent cerebellar dysfunction, ataxia, dysarthria, nystagmus and sometimes cognitive impairment that continues for more than two months after lithium has cleared. It is uncommon but it is permanent in a proportion, and it is the strongest argument for treating toxicity early rather than watching a level.</p>\n"
 "<h2>Living with lithium safely</h2>\n"
 "<ul><li>Regular level, kidney function, calcium and thyroid monitoring</li>"
 "<li>Keep fluid and salt intake steady, and increase fluids in hot weather or illness</li>"
 "<li>Use paracetamol rather than anti-inflammatories, and check with a pharmacist before any new medicine</li>"
 "<li>Have a sick day plan: if you cannot keep fluids down, seek advice and have a level checked</li>"
 "<li>Carry a card stating you take lithium</li></ul>\n",
 [("Why is lithium toxicity so easy to develop?", "Because lithium is cleared entirely by the kidneys and handled like sodium. Dehydration, a low-salt diet, or drugs that reduce kidney perfusion all raise levels."),
  ("Which medicines interact with lithium?", "Non-steroidal anti-inflammatories including ibuprofen, ACE inhibitors, angiotensin receptor blockers and thiazide diuretics are the main ones."),
  ("What are the symptoms?", "Coarse tremor, nausea, vomiting and diarrhoea first, then confusion, slurred speech, unsteadiness and jerking, progressing to seizures and coma in severe cases."),
  ("Does the blood level tell you how serious it is?", "Not in chronic toxicity. Lithium moves slowly into the brain, so someone can be severely affected with a level that looks only modestly raised."),
  ("How is it treated?", "By stopping lithium and interacting drugs, giving intravenous saline to restore volume and clearance, and using haemodialysis for severe neurological features or very high levels."),
  ("Can it cause permanent damage?", "Yes. A small proportion develop persistent cerebellar problems with unsteadiness and slurred speech lasting beyond two months, which is why early treatment matters.")],
 [],
 [LI],
 [("Depression", "/depression/"), ("Chronic kidney disease", "/chronic-kidney-disease/"), ("Paracetamol overdose", "/paracetamol-overdose/")],
 groups=["Brain and nerves", "Other"],
 blurb="A narrow window, cleared only by the kidneys: a vomiting bug or a packet of ibuprofen can tip it over.",
 search="lithium toxicity therapeutic window dehydration NSAID ACE inhibitor thiazide chronic toxicity haemodialysis SILENT nephrogenic diabetes insipidus 13 11 26")
