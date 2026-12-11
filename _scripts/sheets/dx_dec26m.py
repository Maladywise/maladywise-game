# Dxtective answers without fact sheets, batch M (11 Dec 2026).
# Run: python3 _scripts/gen_sheets.py _scripts/sheets/dx_dec26m.py
ARF = ("Carapetis JR et al. Acute rheumatic fever and rheumatic heart disease. Nat Rev Dis Primers 2016;2:15084", "https://doi.org/10.1038/nrdp.2015.84")
JEV = ("van den Hurk AF et al. The emergence of Japanese encephalitis virus in Australia in 2022: existing knowledge of mosquito vectors. Viruses 2022;14:1208", "https://doi.org/10.3390/v14061208")
FMF = ("Tufan A, Lachmann HJ. Familial Mediterranean fever, from pathogenesis to treatment: a contemporary review. Turk J Med Sci 2020;50:1591-610", "https://doi.org/10.3906/sag-2008-11")
CHOL = ("Memisoglu E, Sari R. Timing of cholecystectomy in recurrent attacks of acute cholecystitis. Ulus Travma Acil Cerrahi Derg 2022;28:508-12", "https://doi.org/10.14744/tjtes.2022.81908")
GRAV = ("Hoang TD et al. 2022 update on clinical management of Graves disease and thyroid eye disease. Endocrinol Metab Clin North Am 2022;51:287-304", "https://doi.org/10.1016/j.ecl.2021.12.004")
TAK = ("Maz M et al. 2021 ACR/Vasculitis Foundation guideline for the management of giant cell arteritis and Takayasu arteritis. Arthritis Rheumatol 2021;73:1349-65", "https://doi.org/10.1002/art.41774")
PSGN = ("Ong LT. Management and outcomes of acute post-streptococcal glomerulonephritis in children. World J Nephrol 2022;11:139-45", "https://doi.org/10.5527/wjn.v11.i5.139")
HCM = ("Ommen SR et al. 2024 AHA/ACC guideline for the management of hypertrophic cardiomyopathy. Circulation 2024;149:e1239-311", "https://doi.org/10.1161/CIR.0000000000001250")

fact("acute-rheumatic-fever", "Acute Rheumatic Fever: A Sore Throat That Attacks the Heart",
 "Acute rheumatic fever explained: an autoimmune response to strep throat or skin sores causing joint pain, carditis and chorea, the Jones criteria, and the monthly injections that prevent recurrence.",
 "Acute rheumatic fever", "Acute rheumatic fever",
 "An autoimmune reaction to group A streptococcal infection, two to four weeks later. Antibodies raised against the bacterium cross-react with the body's own tissue, attacking joints, heart, brain and skin. The joints recover. The heart valves may not, and the damage accumulates with each episode.",
 "<h2>Why it still matters in Australia</h2>\n"
 "<p>Acute rheumatic fever is rare in most of Australia and common in remote Aboriginal and Torres Strait Islander communities, where rates are among the highest recorded anywhere in the world. It is a disease of crowding, limited access to primary care and barriers to timely treatment of sore throats and skin sores, and the resulting rheumatic heart disease is one of the clearest markers of health inequity in the country.</p>\n"
 "<p>In northern Australia, skin sores and impetigo are believed to be at least as important a trigger as throat infection, which differs from the classic textbook account.</p>\n"
 "<h2>How it presents</h2>\n"
 "<ul><li><b>Arthritis,</b> the most common feature: migratory, affecting large joints one after another, exquisitely painful, and dramatically responsive to aspirin or naproxen. In Australia, aseptic monoarthritis and polyarthralgia are accepted in high-risk groups because the classic migratory pattern is often absent.</li>"
 "<li><b>Carditis,</b> the feature that matters: a new murmur of mitral or aortic regurgitation, heart failure or pericarditis. Echocardiography detects subclinical carditis that the stethoscope misses, which is why it is now part of the criteria.</li>"
 "<li><b>Sydenham chorea:</b> involuntary jerky movements, clumsiness, emotional lability and deteriorating handwriting, appearing weeks to months later and often attributed to behaviour first. It is diagnostic on its own.</li>"
 "<li><b>Erythema marginatum:</b> a fleeting pink rash with a serpiginous edge on the trunk, hard to see on darker skin</li>"
 "<li><b>Subcutaneous nodules</b> over bony prominences, uncommon</li>"
 "<li><b>Fever, raised inflammatory markers, prolonged PR interval</b> as minor criteria</li></ul>\n"
 "<h2>Diagnosis</h2>\n"
 "<p>The <b>Jones criteria</b>, revised to use separate thresholds for high-risk populations such as those in northern Australia, where lower thresholds are applied because the disease is so much more likely. Diagnosis requires evidence of preceding streptococcal infection, usually by antistreptolysin O or anti-DNase B titres, since the throat swab is often negative by the time symptoms appear.</p>\n"
 "<p>Echocardiography is performed in every suspected case, whether or not a murmur is heard.</p>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Penicillin</b> to eradicate the organism, even if the throat swab is negative</li>"
 "<li><b>Aspirin or naproxen</b> for the arthritis, which responds within a day or two</li>"
 "<li><b>Treatment of heart failure</b> where carditis is severe, occasionally with steroids, though these do not change long-term valve outcome</li>"
 "<li><b>Rest and monitoring,</b> usually with admission for the first episode</li>"
 "<li><b>Notification and registration</b> on a rheumatic heart disease register, which is what makes long-term follow-up possible</li></ul>\n"
 "<h2>The part that prevents the damage</h2>\n"
 "<p><b>Secondary prophylaxis:</b> intramuscular benzathine penicillin G every 21 to 28 days, for a minimum of ten years or until age 21, and longer or for life where there is established valve disease. Each further episode of rheumatic fever adds valve damage, so preventing recurrence is the entire game.</p>\n"
 "<p>The injections are painful and the schedule is demanding over years, often in young people who feel perfectly well. Adherence is the central clinical challenge, and it is better addressed with practical support, local delivery and pain management than with exhortation.</p>\n"
 "<p>No treatment given after an episode has been shown to alter whether rheumatic heart disease develops. Preventing the first episode, through prompt treatment of sore throats and skin sores and through housing and crowding, and preventing recurrences, is all we have. Group A streptococcal vaccines are in development.</p>\n",
 [("What causes acute rheumatic fever?", "An autoimmune reaction two to four weeks after a group A streptococcal infection of the throat or, in northern Australia, the skin. Antibodies cross-react with joints, heart, brain and skin."),
  ("What are the main features?", "Migratory arthritis of large joints, carditis with a new murmur, Sydenham chorea, a fleeting rash and subcutaneous nodules, with fever and raised inflammatory markers."),
  ("Why does it matter so much in Australia?", "Rates in remote Aboriginal and Torres Strait Islander communities are among the highest in the world, driven by crowding and barriers to timely treatment of sore throats and skin sores."),
  ("What is Sydenham chorea?", "Involuntary jerky movements with clumsiness, emotional lability and deteriorating handwriting, appearing weeks to months after the infection. It is diagnostic of rheumatic fever on its own."),
  ("What is secondary prophylaxis?", "Intramuscular benzathine penicillin every 21 to 28 days for at least ten years or until age 21, and longer with valve disease, to prevent further episodes and further valve damage."),
  ("Does treatment prevent heart damage?", "No treatment given after an episode has been shown to change whether rheumatic heart disease develops. Preventing the first episode and preventing recurrences is what works.")],
 [],
 [ARF],
 [("Rheumatic mitral stenosis", "/rheumatic-mitral-stenosis/"), ("Sore throat", "/sore-throat/"), ("Post-streptococcal glomerulonephritis", "/post-streptococcal-glomerulonephritis/")],
 groups=["Heart and lifestyle", "Babies and children"],
 blurb="A strep throat or skin sore, then joints, heart and chorea: the injections every month are what prevent the damage.",
 search="acute rheumatic fever Jones criteria Sydenham chorea erythema marginatum carditis benzathine penicillin secondary prophylaxis rheumatic heart disease Aboriginal Torres Strait Islander")

fact("japanese-encephalitis", "Japanese Encephalitis: A Mosquito Virus That Reached Southern Australia",
 "Japanese encephalitis explained: a flavivirus cycling between waterbirds, pigs and mosquitoes, the 2022 emergence across southeastern Australia, and the vaccine that prevents it.",
 "Japanese encephalitis", "Japanese encephalitis",
 "A mosquito-borne flavivirus that lives in waterbirds and amplifies in pigs. Most infections cause nothing at all, but a small fraction cause a severe brain infection that kills about a third of those affected and leaves many survivors with lasting damage. In 2022 it appeared across southeastern Australia for the first time.",
 "<h2>The transmission cycle</h2>\n"
 "<p>The virus cycles between wading waterbirds, which are the natural reservoir, and <i>Culex</i> mosquitoes. Pigs are amplifying hosts: they develop very high levels of virus in the blood and infect large numbers of mosquitoes. Humans and horses are dead-end hosts, becoming ill without passing it on.</p>\n"
 "<p>In Australia the key vector is <i>Culex annulirostris</i>, the common banded mosquito, which accounted for the great majority of field detections during earlier incursions into the Torres Strait and far north Queensland, feeds readily on both pigs and birds, and is widespread and often abundant.</p>\n"
 "<h2>The 2022 emergence</h2>\n"
 "<p>In early 2022 the virus was identified as the cause of stillborn and mummified piglets at piggeries in southeastern Australia. Human cases and infected piggeries were then found across four states, far south of anywhere it had previously been recorded in the country. The spread followed exceptional flooding and large mosquito populations, with waterbird movements likely carrying the virus inland.</p>\n"
 "<p>It prompted a national response, free vaccination for at-risk groups and a substantial change in how arboviral risk is assessed in southern Australia.</p>\n"
 "<h2>The illness</h2>\n"
 "<ul><li><b>Fewer than 1 in 100 infections cause symptoms.</b> Most people exposed never know.</li>"
 "<li><b>When it does cause disease:</b> fever, headache and vomiting, progressing over days to confusion, neck stiffness, seizures, movement disorders including parkinsonism, weakness and coma</li>"
 "<li><b>Incubation</b> 5 to 15 days</li>"
 "<li><b>Mortality</b> around 20 to 30 per cent in those who develop encephalitis</li>"
 "<li><b>Lasting neurological or psychiatric effects</b> in roughly a third to a half of survivors</li>"
 "<li><b>Children and older adults</b> are at highest risk of severe disease</li></ul>\n"
 "<h2>Diagnosis and treatment</h2>\n"
 "<ul><li><b>Serology</b> on blood and cerebrospinal fluid, with cross-reactivity against other flaviviruses including Murray Valley encephalitis and dengue needing careful interpretation</li>"
 "<li><b>PCR,</b> which has a narrow window as viraemia is brief</li>"
 "<li><b>MRI</b> showing changes in the thalamus, which is characteristic</li>"
 "<li><b>No antiviral treatment.</b> Care is supportive, in intensive care where needed, with management of seizures and raised intracranial pressure.</li></ul>\n"
 "<h2>Vaccination and prevention</h2>\n"
 "<ul><li><b>Safe and effective vaccines</b> are available, with Australian recommendations covering people living or working near piggeries and pork abattoirs, those in declared risk areas who spend substantial time outdoors, and travellers to endemic parts of Asia and the Pacific</li>"
 "<li><b>Mosquito avoidance:</b> repellent with DEET or picaridin, long loose clothing at dawn and dusk when <i>Culex</i> mosquitoes bite, insect screens, and mosquito coils outdoors</li>"
 "<li><b>Reduce breeding sites</b> around the house: pot plant saucers, buckets, blocked gutters, unused tyres and water tanks without screens</li>"
 "<li><b>Avoid camping near piggeries, wetlands and irrigation areas</b> in high-risk periods, and use a tent with intact screens</li>"
 "<li><b>Horses</b> can be vaccinated, and sick horses and pigs are a sentinel for human risk</li></ul>\n"
 "<h2>See a doctor urgently if</h2>\n"
 "<ul><li>You develop fever with severe headache, neck stiffness, confusion or a seizure</li>"
 "<li>Someone becomes unusually drowsy or confused after mosquito exposure in a risk area</li>"
 "<li>A child has a fever with vomiting and is not themselves</li></ul>\n",
 [("What is Japanese encephalitis?", "A mosquito-borne flavivirus that cycles between waterbirds and pigs. Most human infections cause no symptoms, but a small fraction cause severe brain inflammation."),
  ("How did it reach southern Australia?", "In early 2022 it appeared at piggeries across southeastern Australia after exceptional flooding and very large mosquito populations, with waterbird movements likely carrying it inland."),
  ("How likely is it to make you sick?", "Fewer than 1 in 100 infections cause symptoms. When encephalitis does occur, mortality is around 20 to 30 per cent and many survivors have lasting effects."),
  ("Is there a vaccine?", "Yes, safe and effective vaccines are available, recommended for people living or working near piggeries and pork abattoirs, those spending time outdoors in declared risk areas, and relevant travellers."),
  ("Can it spread from person to person?", "No. Humans and horses are dead-end hosts: they become ill but do not pass the virus on."),
  ("How can I reduce my risk?", "Use repellent, wear long loose clothing at dawn and dusk, use screens, remove standing water around the house, and consider vaccination if you are in a risk group.")],
 [],
 [JEV],
 [("Murray Valley encephalitis", "/ross-river-virus/"), ("Travel vaccines", "/travel-vaccines/"), ("Bites and stings", "/bites-and-stings/")],
 groups=["Infections", "Travel and outdoors"],
 blurb="A waterbird and pig virus that reached Victoria in 2022: mostly silent, occasionally devastating, and vaccine-preventable.",
 search="Japanese encephalitis JEV flavivirus Culex annulirostris piggery waterbirds 2022 Australia outbreak vaccine thalamus MRI mosquito")

fact("familial-mediterranean-fever", "Familial Mediterranean Fever: Attacks of Fever and Pain, Then Nothing",
 "Familial Mediterranean fever explained: short recurrent attacks of fever with abdominal or chest pain from MEFV gene variants, the amyloidosis it causes if untreated, and why colchicine is taken for life.",
 "Familial Mediterranean fever", "Familial Mediterranean fever",
 "The most common inherited autoinflammatory disease in the world. Short attacks of fever with severe abdominal, chest or joint pain come on over hours, last one to three days, and then disappear completely. Between attacks people are well, which is why so many are told nothing is wrong.",
 "<h2>The gene and the mechanism</h2>\n"
 "<p>MEFV encodes pyrin, a protein that helps regulate the inflammasome, the cellular machinery that activates interleukin-1 beta. Gain-of-function variants leave pyrin too easily triggered, so minor stimuli set off a burst of IL-1 driven inflammation of the serous membranes lining the abdomen, chest and joints.</p>\n"
 "<p>Inheritance is largely autosomal recessive, and it is concentrated in populations around the eastern Mediterranean: Armenian, Turkish, Arab, Sephardic Jewish and Italian ancestry, although it occurs worldwide. Next-generation sequencing has identified many variants of uncertain significance, which has complicated rather than simplified diagnosis.</p>\n"
 "<h2>The attacks</h2>\n"
 "<ul><li><b>Onset usually before 20,</b> often in early childhood</li>"
 "<li><b>Fever,</b> abrupt and often high</li>"
 "<li><b>Peritonitis</b> in most: severe abdominal pain with guarding and rebound, closely mimicking a surgical abdomen. Many patients have had an appendicectomy or laparotomy before diagnosis.</li>"
 "<li><b>Pleuritis:</b> one-sided sharp chest pain worse on breathing</li>"
 "<li><b>Arthritis,</b> usually a single large joint such as the knee or ankle</li>"
 "<li><b>Erysipelas-like erythema:</b> a tender red patch on the lower leg or foot, characteristic of the disease</li>"
 "<li><b>Duration one to three days,</b> then complete resolution. The brevity and the complete recovery are what distinguish it.</li>"
 "<li><b>Triggers</b> include stress, infection, menstruation, cold exposure and exertion, though many attacks have none</li></ul>\n"
 "<h2>The complication that drives treatment</h2>\n"
 "<p><b>AA amyloidosis.</b> Repeated inflammation raises serum amyloid A, which deposits in the kidneys and causes proteinuria, then nephrotic syndrome and kidney failure. Before colchicine, this was the main cause of death in familial Mediterranean fever, often in early adulthood. It can occur even in people whose attacks are mild or, rarely, absent.</p>\n"
 "<p>Preventing amyloidosis, not just preventing attacks, is the reason treatment is lifelong and the reason adherence matters even in people who feel well.</p>\n"
 "<h2>Diagnosis</h2>\n"
 "<ul><li><b>Clinical,</b> based on the pattern of short recurrent attacks with serositis, ancestry and family history</li>"
 "<li><b>Inflammatory markers</b> rise markedly during attacks and should normalise between them; persistent elevation suggests ongoing subclinical inflammation</li>"
 "<li><b>MEFV genetic testing,</b> which supports but does not exclude the diagnosis, since some patients have only one or no identified variant</li>"
 "<li><b>Serum amyloid A and urine protein</b> monitored long term</li>"
 "<li><b>A trial of colchicine</b> is sometimes used diagnostically</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Colchicine, lifelong,</b> which prevents or reduces attacks in around 90 per cent and, crucially, prevents amyloidosis. It is continued even in people who have become attack-free.</li>"
 "<li><b>Dose is titrated</b> to control attacks and normalise inflammatory markers; diarrhoea is the usual dose-limiting effect and often settles</li>"
 "<li><b>IL-1 antagonists</b> (anakinra, canakinumab) for the 5 to 10 per cent who are resistant to or intolerant of colchicine, now with experience in thousands of patients</li>"
 "<li><b>Do not stop colchicine in pregnancy;</b> it is considered safe and stopping risks attacks and amyloid progression</li>"
 "<li><b>Chronic features</b> beyond the attacks, including fatigue, chronic pain and anxiety, are increasingly recognised and deserve attention rather than dismissal</li></ul>\n",
 [("What is familial Mediterranean fever?", "An inherited autoinflammatory condition causing short recurrent attacks of fever with severe abdominal, chest or joint pain, lasting one to three days with complete recovery in between."),
  ("Who gets it?", "It is concentrated in people of Armenian, Turkish, Arab, Sephardic Jewish and Italian ancestry, though it occurs worldwide. It is usually inherited in an autosomal recessive pattern."),
  ("Why is it mistaken for appendicitis?", "Because the abdominal attacks cause severe pain with guarding and rebound tenderness, closely mimicking a surgical abdomen. Many patients have had an operation before diagnosis."),
  ("Why is treatment lifelong?", "Because repeated inflammation causes AA amyloidosis in the kidneys, which was the main cause of death before colchicine. Colchicine prevents it even in people whose attacks are mild."),
  ("What if colchicine does not work?", "Around 5 to 10 per cent are resistant or intolerant. Interleukin-1 antagonists such as anakinra and canakinumab are effective in that group."),
  ("Can colchicine be continued in pregnancy?", "Yes. It is considered safe and should not be stopped, since stopping risks attacks and progression of amyloid deposition.")],
 [],
 [FMF],
 [("Gout", "/gout/"), ("Acute appendicitis", "/acute-appendicitis/"), ("Chronic kidney disease", "/chronic-kidney-disease/")],
 groups=["Other", "Gut"],
 blurb="Three days of fever and a surgical-looking abdomen, then perfectly well: colchicine for life, to save the kidneys.",
 search="familial Mediterranean fever FMF MEFV pyrin inflammasome serositis peritonitis erysipelas-like erythema AA amyloidosis colchicine anakinra canakinumab")

fact("acute-cholecystitis", "Acute Cholecystitis: A Gallbladder That Cannot Empty",
 "Acute cholecystitis explained: a stone stuck in the gallbladder neck causing prolonged right upper abdominal pain and fever, Murphy's sign, and why surgery is now done early rather than later.",
 "Acute cholecystitis", "Acute cholecystitis",
 "A gallstone lodges in the neck of the gallbladder and will not come out. The gallbladder cannot empty, becomes distended and inflamed, and then infected. The difference from ordinary biliary colic is duration: colic eases within hours, cholecystitis does not.",
 "<h2>Colic or cholecystitis</h2>\n"
 "<ul><li><b>Biliary colic:</b> severe right upper or epigastric pain, often after a fatty meal, building over an hour and settling within a few hours as the stone falls back. No fever, no peritonism, normal inflammatory markers.</li>"
 "<li><b>Acute cholecystitis:</b> the same pain but persisting beyond six hours, with fever, local tenderness and raised white cells and CRP. The stone has not moved.</li></ul>\n"
 "<h2>Features</h2>\n"
 "<ul><li><b>Constant right upper quadrant pain,</b> often radiating to the right shoulder tip or between the shoulder blades</li>"
 "<li><b>Fever,</b> usually low grade</li>"
 "<li><b>Nausea and vomiting</b></li>"
 "<li><b>Murphy's sign:</b> pressing under the right costal margin while the patient breathes in causes them to catch their breath, as the inflamed gallbladder meets the examining hand</li>"
 "<li><b>Jaundice is not typical.</b> If present, suspect a stone in the common bile duct, cholangitis, or Mirizzi syndrome where a stone in the gallbladder neck compresses the duct.</li>"
 "<li><b>Older people and those with diabetes</b> may have remarkably few signs and present late with gangrene or perforation</li></ul>\n"
 "<h2>Investigation</h2>\n"
 "<ul><li><b>Ultrasound</b> first: gallstones, a thickened gallbladder wall, pericholecystic fluid and a sonographic Murphy's sign</li>"
 "<li><b>Bloods:</b> white cells and CRP raised; liver tests usually only mildly abnormal unless the bile duct is involved</li>"
 "<li><b>CT</b> where complications such as perforation or emphysematous cholecystitis are suspected</li>"
 "<li><b>MRCP</b> where common bile duct stones are suspected</li>"
 "<li><b>The Tokyo Guidelines</b> grade severity and guide whether and when to operate</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Nil by mouth, fluids, analgesia and antibiotics</b> initially</li>"
 "<li><b>Early laparoscopic cholecystectomy,</b> ideally within the same admission and traditionally within 72 hours of symptom onset. Early surgery gives shorter total hospital stay and fewer repeat admissions than delaying for six weeks.</li>"
 "<li><b>The timing rule has loosened.</b> Work from centres experienced in hepatobiliary surgery suggests laparoscopic cholecystectomy can be performed safely in recurrent attacks regardless of symptom duration or the number of previous episodes, with no excess of bile duct injury, wound infection or mortality.</li>"
 "<li><b>Percutaneous cholecystostomy,</b> a drain into the gallbladder, for people too unwell or too frail for surgery, with later cholecystectomy if appropriate</li>"
 "<li><b>ERCP</b> before or after surgery if there are duct stones</li></ul>\n"
 "<h2>Complications to know</h2>\n"
 "<ul><li><b>Empyema:</b> a gallbladder full of pus</li>"
 "<li><b>Gangrenous cholecystitis and perforation,</b> more common in older people, those with diabetes and those presenting late</li>"
 "<li><b>Emphysematous cholecystitis,</b> gas-forming infection of the wall, a surgical emergency</li>"
 "<li><b>Gallstone ileus,</b> where a stone erodes into the bowel and obstructs it</li>"
 "<li><b>Acalculous cholecystitis</b> without stones, in critically ill, ventilated or fasting patients, with a worse prognosis</li></ul>\n"
 "<h2>Go to an emergency department if</h2>\n"
 "<ul><li>Right upper abdominal pain lasts more than a few hours and is not settling</li>"
 "<li>There is pain with fever, chills or rigors</li>"
 "<li>You become jaundiced, or your urine darkens and stools pale</li>"
 "<li>Pain becomes generalised and the abdomen is rigid, which suggests perforation</li></ul>\n",
 [("What is acute cholecystitis?", "Inflammation of the gallbladder, almost always because a gallstone is stuck in its neck so it cannot empty. The pain lasts longer than ordinary biliary colic."),
  ("How is it different from biliary colic?", "Colic eases within a few hours and has no fever. Cholecystitis persists beyond about six hours with fever, local tenderness and raised inflammatory markers."),
  ("What is Murphy's sign?", "Pressing under the right ribcage while the patient breathes in causes them to catch their breath, as the inflamed gallbladder meets the examining hand."),
  ("Does it need surgery straight away?", "Early laparoscopic cholecystectomy during the same admission is now standard, giving shorter total hospital stay than delaying, and experienced centres operate safely even after recurrent attacks."),
  ("What if jaundice develops?", "Jaundice is not typical of simple cholecystitis and suggests a stone in the bile duct, cholangitis, or a stone compressing the duct. It needs urgent assessment."),
  ("Can it happen without gallstones?", "Yes. Acalculous cholecystitis occurs in critically ill, ventilated or fasting patients and carries a worse prognosis.")],
 [],
 [CHOL],
 [("Gallstones", "/gallstones/"), ("Acute appendicitis", "/acute-appendicitis/"), ("Reflux and heartburn", "/reflux/")],
 groups=["Gut"],
 blurb="Right upper pain that does not settle in six hours, plus fever: the stone has not moved.",
 search="acute cholecystitis gallstones Murphy sign biliary colic Tokyo guidelines laparoscopic cholecystectomy early surgery cholecystostomy empyema acalculous")

fact("graves-disease", "Graves' Disease: An Antibody That Switches the Thyroid On",
 "Graves' disease explained: an antibody that mimics TSH and drives the thyroid, the eye disease that follows its own course, and how to choose between tablets, radioiodine and surgery.",
 "Graves' disease", "Graves' disease",
 "An autoantibody binds the TSH receptor and switches the thyroid on permanently. It is the commonest cause of an overactive thyroid, it produces a goitre and sometimes a distinctive eye disease, and the choice between three quite different treatments is genuinely a shared decision.",
 "<h2>What it does</h2>\n"
 "<p>TSH receptor antibodies act as agonists, stimulating the thyroid continuously and independently of the pituitary. The gland grows and makes excess hormone. The same antibodies also bind receptors on fibroblasts behind the eye and in the shin, which is why the eye and skin manifestations occur in this form of hyperthyroidism and not in others.</p>\n"
 "<h2>Symptoms</h2>\n"
 "<ul><li><b>Weight loss despite a good appetite,</b> heat intolerance, excessive sweating</li>"
 "<li><b>Palpitations,</b> fast pulse, and atrial fibrillation, which may be the presenting problem in older people</li>"
 "<li><b>Tremor, anxiety, irritability, insomnia</b></li>"
 "<li><b>Frequent bowel motions</b> rather than true diarrhoea</li>"
 "<li><b>Muscle weakness,</b> particularly proximal, and fatigue</li>"
 "<li><b>Menstrual change and reduced fertility</b></li>"
 "<li><b>A diffuse smooth goitre,</b> sometimes with a bruit over it</li>"
 "<li><b>Apathetic hyperthyroidism</b> in older people: weight loss, atrial fibrillation and depression without the classic hyperactivity</li></ul>\n"
 "<h2>Thyroid eye disease</h2>\n"
 "<p>Affects around a quarter clinically and more on imaging. It runs its own course, which may not parallel the thyroid at all.</p>\n"
 "<ul><li>Gritty, watery, bulging eyes; lid retraction and lid lag; double vision from swollen muscles; and in severe cases optic nerve compression</li>"
 "<li><b>Smoking is the strongest modifiable risk factor,</b> increasing the risk several-fold and worsening the response to treatment. Stopping smoking is the single most useful intervention.</li>"
 "<li><b>Radioiodine can worsen it,</b> so it is avoided or covered with steroids in active eye disease</li>"
 "<li><b>Teprotumumab</b> and other targeted agents have changed the treatment of moderate to severe disease, alongside steroids, selenium in mild disease, and surgical decompression</li></ul>\n"
 "<h2>Diagnosis</h2>\n"
 "<ul><li><b>Suppressed TSH with raised free T4 and T3</b></li>"
 "<li><b>TSH receptor antibodies,</b> which confirm Graves' disease and distinguish it from toxic nodular goitre and thyroiditis</li>"
 "<li><b>Radionuclide uptake scan</b> where antibodies are negative: diffusely increased uptake in Graves', patchy in nodular disease, and absent in thyroiditis</li>"
 "<li><b>Ultrasound with Doppler</b> as an alternative, showing increased vascularity</li></ul>\n"
 "<h2>The three treatments</h2>\n"
 "<ul><li><b>Antithyroid drugs</b> (carbimazole, or propylthiouracil in the first trimester of pregnancy) for 12 to 18 months. Around half remain in remission afterwards. The important warning is <b>agranulocytosis</b>: any fever or sore throat means stopping the drug and having an urgent full blood count. Liver injury is a rarer risk, particularly with propylthiouracil.</li>"
 "<li><b>Radioiodine:</b> a single oral dose, highly effective, but most people become hypothyroid and need lifelong thyroxine. Avoided in pregnancy, breastfeeding and active eye disease, with radiation precautions afterwards.</li>"
 "<li><b>Surgery:</b> total thyroidectomy, which is definitive and immediate. Preferred for a large goitre, compressive symptoms, suspected cancer, severe eye disease or a need for rapid control, including in pregnancy. Risks are recurrent laryngeal nerve injury and hypoparathyroidism, both lower in high-volume hands.</li>"
 "<li><b>Beta blockers</b> for symptom control while waiting for any of these to work</li></ul>\n"
 "<p>There is no single right answer. Age, goitre size, eye disease, pregnancy plans, smoking, comorbidity and the person's own preferences all come into it.</p>\n"
 "<h2>Seek urgent care if</h2>\n"
 "<ul><li>You develop fever, mouth ulcers or a sore throat on carbimazole or propylthiouracil</li>"
 "<li>You become yellow, or develop dark urine and pale stools</li>"
 "<li>Vision blurs, colours look washed out or you develop double vision</li>"
 "<li>You become confused, very agitated or extremely hot with a racing pulse, which may be thyroid storm</li></ul>\n",
 [("What is Graves' disease?", "An autoimmune condition in which an antibody binds the TSH receptor and switches the thyroid on permanently, causing an overactive thyroid, a goitre and sometimes eye disease."),
  ("What are the symptoms?", "Weight loss with a good appetite, heat intolerance, sweating, palpitations, tremor, anxiety, insomnia, frequent bowel motions, muscle weakness and menstrual change."),
  ("Why do the eyes bulge?", "The same antibodies stimulate receptors on tissue behind the eye, causing swelling of the muscles and fat. Smoking increases the risk several-fold."),
  ("Which treatment should I choose?", "Antithyroid tablets, radioiodine or surgery are all reasonable, and the choice depends on goitre size, eye disease, pregnancy plans, age and preference. It is a shared decision."),
  ("What is the danger with carbimazole?", "Agranulocytosis, a sudden loss of white cells. Any fever, mouth ulcers or sore throat means stopping the drug and having an urgent blood count."),
  ("Does radioiodine affect the eyes?", "It can worsen active thyroid eye disease, so it is avoided or covered with corticosteroids in that situation, and stopping smoking is strongly advised.")],
 [],
 [GRAV],
 [("Underactive thyroid", "/underactive-thyroid/"), ("Atrial fibrillation", "/atrial-fibrillation/"), ("Quit smoking", "/quit-smoking/")],
 groups=["Hormones"],
 blurb="An antibody that mimics TSH: three good treatments, no single right answer, and stop smoking for the eyes.",
 search="Graves disease hyperthyroidism TSH receptor antibody goitre thyroid eye disease carbimazole propylthiouracil agranulocytosis radioiodine thyroidectomy teprotumumab")

fact("takayasu-arteritis", "Takayasu Arteritis: The Pulseless Disease",
 "Takayasu arteritis explained: inflammation of the aorta and its branches in young women, absent pulses and unequal blood pressures, and why imaging rather than biopsy makes the diagnosis.",
 "Takayasu arteritis", "Takayasu arteritis",
 "A large vessel vasculitis affecting the aorta and its main branches, almost always starting before the age of 40 and overwhelmingly in women. Inflammation thickens and narrows the arteries, so pulses disappear and blood pressures differ between arms. Its old name, pulseless disease, describes it well.",
 "<h2>Who it affects</h2>\n"
 "<ul><li>Onset typically between 15 and 40, which distinguishes it from giant cell arteritis, essentially a disease of over-50s</li>"
 "<li>Around 80 to 90 per cent are women</li>"
 "<li>Most common in Asia, particularly Japan, India and parts of South-East Asia, but it occurs worldwide</li></ul>\n"
 "<h2>Two phases</h2>\n"
 "<ul><li><b>Systemic phase:</b> fever, fatigue, weight loss, night sweats, muscle and joint aches, raised inflammatory markers. Non-specific, often lasting months, and frequently investigated as a fever of unknown origin or dismissed as a viral illness.</li>"
 "<li><b>Occlusive phase:</b> as arteries narrow,<ul>"
 "<li><b>Arm claudication:</b> aching and fatigue in the arms on use, particularly when working above the head</li>"
 "<li><b>Absent or weak pulses</b> and a difference in systolic blood pressure of more than 10 mmHg between the arms</li>"
 "<li><b>Bruits</b> over the carotid, subclavian or abdominal vessels</li>"
 "<li><b>Dizziness, visual disturbance, stroke</b> from carotid or vertebral involvement</li>"
 "<li><b>Hypertension,</b> often from renal artery stenosis, and notably hard to detect if the arm arteries are narrowed: blood pressure may need measuring in the legs</li>"
 "<li><b>Angina</b> from coronary ostial involvement, and <b>aortic regurgitation</b> from root dilatation</li></ul></li></ul>\n"
 "<p>The two phases overlap, and vascular damage can progress quietly while the person feels well.</p>\n"
 "<h2>Diagnosis</h2>\n"
 "<ul><li><b>Imaging is the diagnosis.</b> Biopsy is rarely possible, so the diagnosis rests on demonstrating vessel wall thickening and narrowing.</li>"
 "<li><b>CT angiography or MR angiography</b> of the aorta and branches, which shows wall thickening as well as luminal narrowing</li>"
 "<li><b>PET-CT</b> with FDG to show active inflammation, useful when markers are unhelpful</li>"
 "<li><b>Ultrasound</b> of the carotid and subclavian arteries</li>"
 "<li><b>Inflammatory markers,</b> which are imperfect: ESR and CRP can be normal with active disease, so imaging surveillance is used rather than markers alone</li>"
 "<li><b>Blood pressure in all four limbs</b> at every assessment</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<p>Current guidelines recommend starting a non-glucocorticoid immunosuppressive agent together with steroids from the outset, which differs from giant cell arteritis.</p>\n"
 "<ul><li><b>High-dose glucocorticoids</b> to induce remission, tapered over months</li>"
 "<li><b>A steroid-sparing agent from the start:</b> methotrexate, azathioprine, mycophenolate or leflunomide</li>"
 "<li><b>Biologics</b> for refractory disease: tocilizumab, or TNF inhibitors such as infliximab</li>"
 "<li><b>Antiplatelet therapy</b> where there is ischaemia</li>"
 "<li><b>Management of hypertension,</b> remembering that readings may be falsely low in affected limbs</li>"
 "<li><b>Revascularisation</b> by bypass or angioplasty, ideally when the disease is quiescent, because intervening during active inflammation leads to high rates of restenosis</li>"
 "<li><b>Long-term imaging surveillance,</b> since relapse is common and often silent</li>"
 "<li><b>Bone protection, cardiovascular risk management and pregnancy planning,</b> since most patients are young women</li></ul>\n"
 "<h2>See a doctor if</h2>\n"
 "<ul><li>Your arms ache and tire when working above your head</li>"
 "<li>Blood pressure differs noticeably between your arms, or a pulse cannot be felt</li>"
 "<li>You have unexplained fever, weight loss and raised inflammatory markers for weeks</li>"
 "<li>You are young with new high blood pressure that is difficult to explain</li></ul>\n",
 [("What is Takayasu arteritis?", "Inflammation of the aorta and its main branches, causing them to thicken and narrow. It almost always starts before 40 and affects women far more often than men."),
  ("Why is it called the pulseless disease?", "Because narrowing of the arteries to the arms makes pulses weak or absent and causes a difference in blood pressure between the two arms."),
  ("How is it diagnosed?", "By imaging rather than biopsy: CT or MR angiography showing vessel wall thickening and narrowing, with PET-CT used to show active inflammation."),
  ("How is it different from giant cell arteritis?", "Giant cell arteritis affects people over 50 and the branches of the carotid around the temples. Takayasu affects people under 40 and the aorta and its major branches."),
  ("What is the treatment?", "Glucocorticoids together with a steroid-sparing immunosuppressive from the outset, with tocilizumab or TNF inhibitors for refractory disease, and surgery when the disease is quiescent."),
  ("Can inflammatory markers be normal?", "Yes. ESR and CRP can be normal while disease is active, which is why imaging surveillance is used rather than relying on blood tests.")],
 [],
 [TAK],
 [("Giant cell arteritis", "/giant-cell-arteritis/"), ("Blood pressure", "/blood-pressure/"), ("Carotid artery dissection", "/carotid-artery-dissection/")],
 groups=["Heart and lifestyle", "Bones and joints"],
 blurb="A young woman with arm claudication and different blood pressures in each arm: image, do not biopsy.",
 search="Takayasu arteritis pulseless disease large vessel vasculitis aortic arch arm claudication blood pressure discrepancy CT angiography PET tocilizumab methotrexate")

fact("post-streptococcal-glomerulonephritis", "Post-Streptococcal Glomerulonephritis: Cola Urine After a Sore Throat",
 "Post-streptococcal glomerulonephritis explained: dark urine, puffy eyes and high blood pressure one to three weeks after strep throat or skin sores, and why most children recover completely.",
 "Post-streptococcal glomerulonephritis", "Post-streptococcal glomerulonephritis",
 "One to three weeks after a streptococcal throat infection, or three to six weeks after skin sores, immune complexes lodge in the kidney's filters. Urine turns the colour of cola, the face puffs up in the mornings and blood pressure rises. It is the commonest cause of acute glomerulonephritis in children, and most recover fully.",
 "<h2>What happens</h2>\n"
 "<p>Antigens from certain nephritogenic strains of group A streptococcus form immune complexes that deposit in the glomeruli, activating complement and causing inflammation. The filters leak blood and protein and the filtration rate falls, so salt and water are retained.</p>\n"
 "<p>The latent period matters diagnostically: in IgA nephropathy, blood in the urine appears <b>during</b> the sore throat, within a day or two. In post-streptococcal disease it comes one to three weeks <b>after</b>.</p>\n"
 "<h2>How it presents</h2>\n"
 "<ul><li><b>Visible haematuria:</b> urine the colour of cola, tea or smoke, which is what usually brings people in</li>"
 "<li><b>Oedema,</b> typically periorbital and worst in the morning, then ankles</li>"
 "<li><b>Hypertension,</b> from salt and water retention, which can be marked</li>"
 "<li><b>Reduced urine output</b> and malaise</li>"
 "<li><b>Nephrotic-range proteinuria</b> in a minority</li>"
 "<li><b>Subclinical disease</b> is common: many more children have microscopic haematuria and low complement than ever become unwell</li></ul>\n"
 "<p>Children between about 5 and 12 are most affected, and boys more than girls. In northern Australia it occurs in outbreaks associated with skin sores, in the same communities affected by acute rheumatic fever.</p>\n"
 "<h2>The complications of the acute phase</h2>\n"
 "<p>Almost all serious problems come from fluid overload rather than from kidney failure itself:</p>\n"
 "<ul><li><b>Pulmonary oedema</b> and congestive heart failure</li>"
 "<li><b>Hypertensive encephalopathy</b> with headache, vomiting, seizures or visual disturbance, which is the most dangerous acute complication</li>"
 "<li><b>Acute kidney injury</b> requiring dialysis in a small number</li></ul>\n"
 "<h2>Diagnosis</h2>\n"
 "<ul><li><b>Urine:</b> blood, protein and red cell casts, which indicate the bleeding is glomerular</li>"
 "<li><b>Low complement C3,</b> which is characteristic and should return to normal within eight weeks. Persistently low C3 suggests another diagnosis such as C3 glomerulopathy or lupus.</li>"
 "<li><b>Evidence of recent streptococcal infection:</b> antistreptolysin O after throat infection, anti-DNase B after skin infection, since ASO rises poorly with skin sores</li>"
 "<li><b>Renal function, electrolytes and albumin</b></li>"
 "<li><b>Biopsy is not routine,</b> and is reserved for atypical features: no evidence of streptococcal infection, C3 still low after eight weeks, persistent kidney impairment, or nephrotic syndrome that does not settle</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<p>Supportive, because the disease is self-limiting.</p>\n"
 "<ul><li><b>Salt and fluid restriction,</b> which is the mainstay</li>"
 "<li><b>Diuretics</b> for oedema and hypertension, usually frusemide</li>"
 "<li><b>Antihypertensives</b> if diuresis is insufficient</li>"
 "<li><b>Penicillin</b> to clear any remaining streptococcal infection, which limits spread to others but does not change the course of the nephritis</li>"
 "<li><b>Dialysis</b> occasionally, for severe fluid overload or kidney failure</li>"
 "<li><b>Steroids and immunosuppression are not used</b> except in the rare rapidly progressive form with crescents on biopsy</li></ul>\n"
 "<h2>Outlook</h2>\n"
 "<p>Urine output and blood pressure usually improve within a week, visible haematuria settles within weeks, and C3 normalises by eight weeks. <b>Microscopic haematuria can persist for one to two years and is not a cause for concern on its own.</b> Most children recover completely. A small proportion have persistent proteinuria, hypertension or reduced kidney function, which is more likely where there were crescents on biopsy or kidney impairment at presentation, so follow-up with blood pressure and urine checks is arranged for all.</p>\n",
 [("What causes post-streptococcal glomerulonephritis?", "Immune complexes formed after a group A streptococcal infection lodge in the kidney's filters, one to three weeks after a sore throat or three to six weeks after skin sores."),
  ("What are the symptoms?", "Urine the colour of cola or tea, puffiness around the eyes worst in the morning, raised blood pressure and reduced urine output."),
  ("How is it different from IgA nephropathy?", "In IgA nephropathy blood appears in the urine during the sore throat, within a day or two. In post-streptococcal disease it appears one to three weeks afterwards."),
  ("How is it treated?", "Supportively, with salt and fluid restriction, diuretics for oedema and blood pressure, and penicillin to clear the infection. Steroids are not used in the usual form."),
  ("Do children recover?", "Most recover completely. Urine output and blood pressure improve within a week and complement normalises by eight weeks, though microscopic blood can persist for a year or two."),
  ("What is the most dangerous complication?", "Hypertensive encephalopathy, with headache, vomiting, seizures or visual disturbance, caused by fluid overload rather than by the kidney failure itself.")],
 [],
 [PSGN],
 [("Acute rheumatic fever", "/acute-rheumatic-fever/"), ("Sore throat", "/sore-throat/"), ("Chronic kidney disease", "/chronic-kidney-disease/")],
 groups=["Kidneys and bladder", "Babies and children"],
 blurb="Cola-coloured urine and puffy eyes a fortnight after a sore throat: supportive care, and nearly all recover.",
 search="post-streptococcal glomerulonephritis APSGN cola urine haematuria periorbital oedema hypertension low C3 ASO anti-DNase B red cell casts skin sores")

fact("hypertrophic-cardiomyopathy", "Hypertrophic Cardiomyopathy: A Thickened Heart and a Young Athlete's Risk",
 "Hypertrophic cardiomyopathy explained: genetic thickening of the heart muscle, obstruction that worsens on standing, sudden death risk assessment, and the new myosin inhibitors.",
 "Hypertrophic cardiomyopathy", "Hypertrophic cardiomyopathy",
 "An inherited thickening of the heart muscle, usually from a fault in a sarcomere gene. It affects roughly 1 in 500 people, most of whom do well, but it is also a leading cause of sudden cardiac death in young people and athletes. Most of modern management is about identifying who is actually at risk.",
 "<h2>What is wrong</h2>\n"
 "<p>Variants in genes coding for the contractile proteins of the sarcomere, most often MYH7 and MYBPC3, cause the muscle to thicken and the fibres to become disorganised, with interstitial fibrosis. Inheritance is autosomal dominant with variable penetrance, so a family can contain severely affected people and people who never know.</p>\n"
 "<p>Two consequences matter: <b>obstruction</b> of outflow from the left ventricle in around two-thirds, and <b>electrical instability</b> from the disarray and scarring.</p>\n"
 "<h2>Symptoms</h2>\n"
 "<ul><li><b>Often none.</b> Many are found through a murmur, an abnormal ECG or family screening.</li>"
 "<li><b>Breathlessness on exertion,</b> the commonest symptom, from stiff ventricular filling</li>"
 "<li><b>Chest pain,</b> often with normal coronary arteries, from supply-demand mismatch in thickened muscle</li>"
 "<li><b>Palpitations</b> and atrial fibrillation, which is poorly tolerated because filling depends on atrial contraction</li>"
 "<li><b>Syncope or presyncope,</b> especially on exertion, which is a red flag</li>"
 "<li><b>A systolic murmur that gets louder on standing or with Valsalva,</b> because reduced filling worsens the obstruction. This is the opposite of aortic stenosis and is a useful bedside distinction.</li></ul>\n"
 "<h2>Diagnosis</h2>\n"
 "<ul><li><b>Echocardiography:</b> left ventricular wall thickness of 15 mm or more, or 13 mm with a family history, not explained by loading conditions</li>"
 "<li><b>ECG,</b> abnormal in the great majority, often before the echo is</li>"
 "<li><b>Cardiac MRI,</b> which measures thickness more accurately and shows late gadolinium enhancement, a marker of fibrosis that informs risk</li>"
 "<li><b>Exercise testing with blood pressure response,</b> and ambulatory monitoring for ventricular arrhythmia</li>"
 "<li><b>Genetic testing,</b> which enables cascade screening of relatives, the highest-yield part of care</li>"
 "<li><b>Exclude phenocopies:</b> Fabry disease, cardiac amyloidosis, athlete's heart and hypertensive heart disease, which can all look similar and are managed entirely differently</li></ul>\n"
 "<h2>Sudden death risk</h2>\n"
 "<p>Risk is stratified using established markers, and an implantable defibrillator is offered where it is high.</p>\n"
 "<ul><li>Family history of sudden death from hypertrophic cardiomyopathy</li>"
 "<li>Unexplained syncope</li>"
 "<li>Massive wall thickness, generally 30 mm or more</li>"
 "<li>Non-sustained ventricular tachycardia on monitoring</li>"
 "<li>Apical aneurysm, extensive late gadolinium enhancement, or reduced ejection fraction</li>"
 "<li>An abnormal blood pressure response to exercise</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Beta blockers</b> first line for symptoms, with verapamil or disopyramide as alternatives</li>"
 "<li><b>Avoid</b> dehydration, vasodilators, nitrates and diuretics in excess, all of which worsen obstruction</li>"
 "<li><b>Cardiac myosin inhibitors</b> such as mavacamten, a genuinely new class that reduces excessive contraction and improves symptoms and obstruction, now incorporated into guidelines</li>"
 "<li><b>Septal reduction therapy</b> for severe symptomatic obstruction: surgical myectomy, or alcohol septal ablation in selected patients, performed in experienced centres</li>"
 "<li><b>Anticoagulation</b> for atrial fibrillation, at a low threshold, as stroke risk is high regardless of the usual scoring systems</li>"
 "<li><b>Implantable defibrillator</b> for those at high risk of sudden death</li>"
 "<li><b>Exercise advice has changed.</b> Blanket prohibition of all vigorous exercise is no longer recommended; moderate exercise is beneficial, and decisions about competitive sport are individualised through shared decision-making.</li>"
 "<li><b>Family screening</b> with ECG and echocardiography, or genetic testing where a variant is known</li></ul>\n",
 [("What is hypertrophic cardiomyopathy?", "An inherited thickening of the heart muscle, usually from a fault in a sarcomere gene, affecting around 1 in 500 people. Most do well, but it can cause sudden cardiac death."),
  ("What are the symptoms?", "Often none. When present, breathlessness on exertion, chest pain, palpitations and fainting, especially during exercise, which is a warning sign."),
  ("How is the murmur distinguished from aortic stenosis?", "It gets louder on standing or with Valsalva, because less filling worsens the obstruction. Aortic stenosis does the opposite."),
  ("Who needs a defibrillator?", "Those at high risk, assessed on family history of sudden death, unexplained fainting, very thick walls, non-sustained ventricular tachycardia, scarring on MRI and the blood pressure response to exercise."),
  ("Can I still exercise?", "Blanket prohibition is no longer recommended. Moderate exercise is beneficial, and decisions about competitive sport are made individually with a specialist."),
  ("Should my family be tested?", "Yes. It is autosomal dominant, so first-degree relatives are offered ECG and echocardiography, or genetic testing where a variant has been identified.")],
 [],
 [HCM],
 [("CPVT", "/cpvt/"), ("Palpitations", "/palpitations/"), ("Fabry disease", "/fabry-disease/")],
 groups=["Heart and lifestyle"],
 blurb="A murmur that gets louder when you stand: 1 in 500 people, and the job is finding who is actually at risk.",
 search="hypertrophic cardiomyopathy HCM sarcomere MYH7 MYBPC3 outflow tract obstruction Valsalva murmur sudden cardiac death ICD mavacamten myectomy alcohol septal ablation")
