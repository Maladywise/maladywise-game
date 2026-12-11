# Dxtective answers without fact sheets, batch H (11 Dec 2026).
# Run: python3 _scripts/gen_sheets.py _scripts/sheets/dx_dec26h.py
HAE = ("Maurer M et al. The international WAO/EAACI guideline for the management of hereditary angioedema: 2021 revision and update. Allergy 2022;77:1961-90", "https://doi.org/10.1111/all.15214")
CUSH = ("Fleseriu M et al. Consensus on diagnosis and management of Cushing's disease: a guideline update. Lancet Diabetes Endocrinol 2021;9:847-75", "https://doi.org/10.1016/S2213-8587(21)00235-7")
PAP = ("Trapnell BC et al. Pulmonary alveolar proteinosis. Nat Rev Dis Primers 2019;5:16", "https://doi.org/10.1038/s41572-019-0066-3")
MH = ("Rosenberg H et al. Malignant hyperthermia: a review. Orphanet J Rare Dis 2015;10:93", "https://doi.org/10.1186/s13023-015-0310-1")
HIT = ("Hogan M, Berger JS. Heparin-induced thrombocytopenia: review of incidence, diagnosis and management. Vasc Med 2020;25:160-73", "https://doi.org/10.1177/1358863X19898253")
EL = ("Di Vito A et al. Encephalitis lethargica: what is still wrong? Int J Immunopathol Pharmacol 2023;37:3946320231154997", "https://doi.org/10.1177/03946320231154997")
BRBNS = ("Kozai L et al. Clinical characteristics of blue rubber bleb naevus syndrome in adults: a systematic scoping review. Scand J Gastroenterol 2023;58:1108-14", "https://doi.org/10.1080/00365521.2023.2214263")
CES = ("Ago E et al. Compliance with the cauda equina pathway: results of a closed-loop audit. Cureus 2021;13:e20843", "https://doi.org/10.7759/cureus.20843")

fact("hereditary-angioedema", "Hereditary Angioedema: Swelling That Antihistamines Will Not Touch",
 "Hereditary angioedema explained: recurrent swelling of the face, limbs, gut and airway from a C1 inhibitor fault, why adrenaline and steroids do not work, and the treatments that do.",
 "Hereditary angioedema", "Hereditary angioedema",
 "Recurrent attacks of deep swelling, without hives and without itch, affecting the face, limbs, genitals, gut and sometimes the airway. The usual allergy treatments do nothing, because this is not histamine. It is bradykinin, and the distinction is the difference between an effective treatment and watching someone suffocate.",
 "<h2>What goes wrong</h2>\n"
 "<p>C1 inhibitor is the brake on several plasma enzyme cascades, including the contact system. Without enough functional C1 inhibitor, kallikrein runs unchecked and generates bradykinin, a potent vasodilator that makes small vessels leak. Fluid moves into the deep dermis and submucosa, producing swelling that is not inflammatory, not allergic and not itchy.</p>\n"
 "<ul><li><b>Type 1,</b> about 85 per cent: not enough C1 inhibitor is made</li>"
 "<li><b>Type 2:</b> normal levels but the protein does not work</li>"
 "<li><b>Hereditary angioedema with normal C1 inhibitor,</b> including factor XII variants, which is harder to diagnose</li></ul>\n"
 "<p>Inheritance is autosomal dominant, so each child of an affected person has a 50 per cent chance, but around a quarter of cases are new mutations with no family history. Attacks usually begin in childhood and worsen around puberty.</p>\n"
 "<h2>What attacks look like</h2>\n"
 "<ul><li><b>No hives and no itch.</b> Allergic angioedema almost always comes with urticaria; this does not. That single observation separates them at the bedside.</li>"
 "<li><b>Slow onset over hours</b> and resolution over two to five days, against the minutes-to-hours course of an allergic reaction</li>"
 "<li><b>A prodrome</b> in many people: tingling, tightness, fatigue, mood change, or a non-itchy marbled rash called erythema marginatum, giving hours of warning</li>"
 "<li><b>Abdominal attacks:</b> swelling of the bowel wall causing severe colicky pain, vomiting and sometimes shock from fluid shift. These are repeatedly mistaken for surgical emergencies, and many people have had an unnecessary laparotomy before diagnosis.</li>"
 "<li><b>Laryngeal attacks,</b> which are the ones that kill. Historically mortality from airway attacks was high, and almost all deaths occurred in people who had not been diagnosed.</li>"
 "<li><b>Triggers:</b> dental work and surgery, trauma, infection, stress, oestrogen-containing contraception, pregnancy, and ACE inhibitors, which are contraindicated</li></ul>\n"
 "<h2>Why ordinary treatment fails</h2>\n"
 "<p>Adrenaline, antihistamines and corticosteroids have essentially no effect, because the mediator is bradykinin rather than histamine. Giving them and waiting is a common and dangerous error. Adrenaline is still given if there is genuine doubt, since anaphylaxis must not be missed, but it must not substitute for specific therapy.</p>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Every attack is treated, and treated early.</b> Current guidelines are explicit: all attacks that cause or could cause disability are treated, as soon as possible.</li>"
 "<li><b>On-demand options:</b> C1 inhibitor concentrate (plasma-derived or recombinant), icatibant (a bradykinin B2 receptor antagonist given subcutaneously), and ecallantide. People are trained to self-administer and carry two doses at all times.</li>"
 "<li><b>Long-term prophylaxis</b> for those with frequent or severe attacks: regular C1 inhibitor, lanadelumab (an antibody against kallikrein) or berotralstat (an oral kallikrein inhibitor). Attenuated androgens such as danazol are older options with substantial side effects.</li>"
 "<li><b>Short-term prophylaxis</b> before dental work, surgery or other predictable triggers</li>"
 "<li><b>Avoid ACE inhibitors entirely,</b> and review oestrogen-containing contraception</li>"
 "<li><b>An action plan, a medical alert and a letter for emergency departments,</b> because most staff will never have seen a case</li></ul>\n"
 "<h2>Get emergency help if</h2>\n"
 "<ul><li>There is any swelling of the tongue, throat or voice change: treat immediately and go to hospital, do not wait</li>"
 "<li>Breathing or swallowing becomes difficult</li>"
 "<li>Severe abdominal pain develops, which may be an attack rather than a surgical problem</li>"
 "<li>Swelling occurs for the first time without hives, or recurs without an explanation</li></ul>\n",
 [("What is hereditary angioedema?", "An inherited condition in which a shortage of working C1 inhibitor allows bradykinin to build up, causing recurrent attacks of deep swelling in the face, limbs, gut and airway."),
  ("How is it different from an allergic reaction?", "There are no hives and no itch, onset is over hours rather than minutes, and it lasts days. Antihistamines, steroids and adrenaline do not work on it."),
  ("Why do people get severe abdominal pain?", "Swelling of the bowel wall causes severe colicky pain and vomiting, which is often mistaken for a surgical emergency. Unnecessary operations before diagnosis are common."),
  ("What treatment actually works?", "C1 inhibitor concentrate or icatibant for attacks, given as early as possible, and long-term prophylaxis with regular C1 inhibitor, lanadelumab or berotralstat for frequent attacks."),
  ("Which medicines should be avoided?", "ACE inhibitors are contraindicated, and oestrogen-containing contraception often worsens attacks and should be reviewed."),
  ("Is it inherited?", "Yes, in an autosomal dominant pattern, so each child has a 50 per cent chance. About a quarter of cases are new mutations with no family history.")],
 [],
 [HAE],
 [("Anaphylaxis", "/anaphylaxis/"), ("Hives", "/hives/"), ("Rare conditions", "/rare-conditions/")],
 groups=["Skin", "Other"],
 blurb="Deep swelling with no hives and no itch: bradykinin, not histamine, so adrenaline and antihistamines do nothing.",
 search="hereditary angioedema HAE C1 inhibitor bradykinin icatibant lanadelumab berotralstat danazol erythema marginatum laryngeal attack ACE inhibitor")

fact("cushings-syndrome", "Cushing's Syndrome: Too Much Cortisol, Too Long",
 "Cushing's syndrome explained: weight around the trunk, purple stretch marks, thin skin and bruising, why most cases come from steroid tablets, and the tests that sort out the cause.",
 "Cushing's syndrome", "Cushing's syndrome",
 "Prolonged exposure to too much cortisol. It thins the skin, weakens muscle and bone, raises blood pressure and glucose, and redistributes fat to the trunk and face. By far the commonest cause is treatment with steroid medication; the rest come from a tumour somewhere making cortisol or ACTH.",
 "<h2>Features</h2>\n"
 "<p>Many individual features are common in the general population. What matters is the combination, and especially the ones that are relatively specific:</p>\n"
 "<ul><li><b>Relatively specific:</b> easy bruising without trauma, wide purple or red stretch marks over 1 cm, proximal muscle weakness (difficulty rising from a chair or climbing stairs without using the arms), facial plethora, and in children weight gain with slowing growth</li>"
 "<li><b>Less specific but common:</b> central weight gain with thin arms and legs, a rounded face, a fat pad between the shoulders, high blood pressure, diabetes or impaired glucose tolerance, osteoporosis and fragility fracture</li>"
 "<li><b>Skin:</b> thin skin, poor wound healing, acne, fungal infections</li>"
 "<li><b>Other:</b> irregular or absent periods, reduced libido, excess facial hair in women, depression, anxiety, irritability, insomnia and cognitive difficulty, which are frequently the most distressing part</li></ul>\n"
 "<h2>Causes</h2>\n"
 "<ul><li><b>Exogenous:</b> corticosteroid treatment, by any route. Tablets most often, but also high-dose inhaled steroids, topical steroids used extensively, and joint injections. This is the commonest cause by a wide margin and the first thing to ask about, including over-the-counter and imported preparations.</li>"
 "<li><b>Cushing's disease:</b> a pituitary adenoma making ACTH, which accounts for most endogenous cases</li>"
 "<li><b>Adrenal tumour</b> making cortisol directly, benign or malignant</li>"
 "<li><b>Ectopic ACTH,</b> most often from a small cell lung cancer or a carcinoid tumour. This typically produces rapid onset, marked weakness, low potassium and pigmentation rather than the classic body shape.</li></ul>\n"
 "<h2>How it is worked up</h2>\n"
 "<p>In two steps, and the order matters.</p>\n"
 "<p><b>Step one, is there too much cortisol:</b></p>\n"
 "<ul><li>Late-night salivary cortisol, which tests whether the normal overnight trough is preserved</li>"
 "<li>1 mg overnight dexamethasone suppression test</li>"
 "<li>24-hour urinary free cortisol</li>"
 "<li>At least two abnormal tests are usually required, because false positives are common in obesity, depression, alcohol use, poorly controlled diabetes, pregnancy and shift work: the so-called pseudo-Cushing states</li></ul>\n"
 "<p><b>Step two, where is it coming from:</b></p>\n"
 "<ul><li>Plasma ACTH: suppressed points to an adrenal source, normal or high to pituitary or ectopic</li>"
 "<li>Pituitary MRI, noting that small adenomas are common incidental findings and a lesion on MRI is not proof</li>"
 "<li>Inferior petrosal sinus sampling, which remains the reference standard for separating pituitary from ectopic ACTH</li>"
 "<li>CT of chest and abdomen, and functional imaging, when an ectopic source is suspected</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Exogenous:</b> reduce and withdraw the steroid slowly, never abruptly, because the adrenal glands will have become suppressed and need time to recover. A steroid emergency plan is needed during that period.</li>"
 "<li><b>Cushing's disease:</b> transsphenoidal surgery by an experienced pituitary surgeon is first line, with radiotherapy, medical therapy or bilateral adrenalectomy for persistent or recurrent disease</li>"
 "<li><b>Adrenal tumour:</b> adrenalectomy, with glucocorticoid replacement afterwards until the other gland recovers</li>"
 "<li><b>Medical therapy</b> with steroidogenesis inhibitors such as metyrapone, ketoconazole or osilodrostat, or pasireotide and cabergoline acting on the pituitary</li>"
 "<li><b>Treat the consequences:</b> blood pressure, glucose, bone density, clot prevention around surgery, and mental health, which often improves more slowly than the physical features</li></ul>\n"
 "<p>Cortisol excess carries a real excess mortality, mostly cardiovascular and infective, and the risk falls substantially once it is controlled.</p>\n",
 [("What is Cushing's syndrome?", "A condition caused by prolonged exposure to too much cortisol, producing central weight gain, thin skin, bruising, purple stretch marks, muscle weakness, high blood pressure and diabetes."),
  ("What is the commonest cause?", "Treatment with corticosteroid medication, by tablet, inhaler, cream or injection. Tumour causes are much less common."),
  ("Which features are most suggestive?", "Easy bruising, wide purple stretch marks, weakness getting out of a chair or climbing stairs, a flushed face, and in children weight gain with slowed growth."),
  ("How is it diagnosed?", "First by showing cortisol excess with late-night salivary cortisol, a dexamethasone suppression test or 24-hour urinary cortisol, then by measuring ACTH and imaging to find the source."),
  ("What is the difference between Cushing's syndrome and Cushing's disease?", "Cushing's syndrome is cortisol excess from any cause. Cushing's disease specifically means a pituitary tumour producing ACTH."),
  ("Can steroid tablets be stopped suddenly?", "No. The adrenal glands become suppressed, so steroids must be reduced slowly with a plan for illness, or there is a risk of adrenal crisis.")],
 [],
 [CUSH],
 [("Addison's disease", "/addisons-disease/"), ("Type 2 diabetes", "/type-2-diabetes/"), ("Osteoporosis", "/osteoporosis/")],
 groups=["Hormones"],
 blurb="Bruising, purple stretch marks and trouble getting out of a chair: usually the steroids, sometimes a tumour.",
 search="Cushing syndrome Cushing disease cortisol ACTH dexamethasone suppression test late night salivary cortisol pituitary adenoma ectopic ACTH striae proximal myopathy")

fact("pulmonary-alveolar-proteinosis", "Pulmonary Alveolar Proteinosis: Lungs Filling With Surfactant",
 "Pulmonary alveolar proteinosis explained: breathlessness with a crazy-paving CT pattern, an autoantibody that disables lung macrophages, and whole lung lavage.",
 "Pulmonary alveolar proteinosis", "Pulmonary alveolar proteinosis",
 "Surfactant, the material that stops the air sacs collapsing, is normally cleared by lung macrophages. In this condition the clearance fails and surfactant accumulates until the air sacs fill up. People become progressively breathless, their CT shows a distinctive crazy-paving pattern, and treatment can involve literally washing out a lung.",
 "<h2>The mechanism</h2>\n"
 "<p>Alveolar macrophages need granulocyte-macrophage colony-stimulating factor, GM-CSF, to mature and digest surfactant. Interrupt that signal and surfactant piles up.</p>\n"
 "<ul><li><b>Autoimmune, around 90 per cent:</b> autoantibodies against GM-CSF neutralise the signal. This is the form seen in adults, typically between 30 and 50, and more often in smokers and in men.</li>"
 "<li><b>Secondary:</b> where macrophage numbers or function are reduced, as in haematological malignancy, myelodysplasia, HIV, immunosuppression, or inhalation of silica, aluminium, titanium or indium dust</li>"
 "<li><b>Hereditary:</b> mutations in the GM-CSF receptor genes, presenting in children</li>"
 "<li><b>Congenital surfactant production disorders,</b> a separate group presenting in newborns</li></ul>\n"
 "<h2>How it presents</h2>\n"
 "<ul><li><b>Breathlessness on exertion,</b> slowly progressive over months</li>"
 "<li><b>Dry cough,</b> sometimes productive of thick, chunky material</li>"
 "<li><b>Fatigue and weight loss</b></li>"
 "<li><b>Clubbing</b> in some</li>"
 "<li><b>A striking mismatch:</b> the chest examination is often nearly normal while the imaging looks dramatic</li>"
 "<li><b>Secondary infection,</b> because the surfactant-laden alveoli are a good medium: Nocardia, mycobacteria and fungi appear more often than expected</li></ul>\n"
 "<h2>Investigation</h2>\n"
 "<ul><li><b>CT:</b> patchy ground-glass opacity with superimposed interlobular septal thickening, forming the <b>crazy-paving</b> pattern, often with sharp geographic borders between involved and spared lung. It is suggestive but not unique to this condition.</li>"
 "<li><b>Bronchoalveolar lavage:</b> opaque, milky fluid that settles into sediment on standing, with PAS-positive material. This is often enough to make the diagnosis.</li>"
 "<li><b>Serum anti-GM-CSF antibody,</b> which confirms the autoimmune form and has largely replaced lung biopsy</li>"
 "<li><b>Lung function:</b> restrictive pattern with a disproportionately reduced gas transfer, and desaturation on exertion</li>"
 "<li><b>Looking for a secondary cause,</b> including blood count and film, and an occupational dust history</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Whole lung lavage,</b> the mainstay: under general anaesthesia with a double-lumen tube, one lung is ventilated while the other is washed repeatedly with warmed saline, often 20 to 40 litres, until the returning fluid runs clear. The other lung is done at a later sitting. Most people improve substantially, and many need it repeated every one to several years.</li>"
 "<li><b>Inhaled GM-CSF,</b> which supplies the missing signal and has shown benefit in trials of the autoimmune form, with a better side-effect profile than the subcutaneous route</li>"
 "<li><b>Rituximab and plasma exchange</b> to remove the autoantibody, used in selected cases</li>"
 "<li><b>Treat the secondary cause</b> where there is one, and remove dust exposure</li>"
 "<li><b>Stop smoking,</b> vaccinate, and have a low threshold for investigating new fevers given the infection risk</li>"
 "<li><b>Lung transplantation</b> for advanced disease, although it can recur in the graft</li></ul>\n"
 "<p>Spontaneous remission occurs in a minority of autoimmune cases, so watchful waiting is reasonable where symptoms are mild.</p>\n",
 [("What is pulmonary alveolar proteinosis?", "A condition in which surfactant accumulates in the air sacs because lung macrophages cannot clear it, causing progressive breathlessness."),
  ("What causes it?", "In around 90 per cent of adults, autoantibodies against GM-CSF stop macrophages maturing. It can also be secondary to blood disorders or dust inhalation, or inherited."),
  ("What is crazy paving?", "A CT pattern of patchy ground-glass shadowing crossed by thickened septal lines, often with sharp geographic edges. It is characteristic of this condition though not unique to it."),
  ("How is it diagnosed?", "By the CT pattern plus milky bronchoalveolar lavage fluid, confirmed with a blood test for anti-GM-CSF antibodies, which has largely replaced lung biopsy."),
  ("What is whole lung lavage?", "Washing out one lung under anaesthesia with warmed saline, often 20 to 40 litres, while the other lung is ventilated. Most people improve substantially, and it may need repeating."),
  ("Is there a treatment other than lavage?", "Inhaled GM-CSF has shown benefit in the autoimmune form, and rituximab or plasma exchange are used in selected cases.")],
 [],
 [PAP],
 [("Quit smoking", "/quit-smoking/"), ("Pulmonary fibrosis", "/pulmonary-fibrosis/"), ("Cough", "/cough/")],
 groups=["Lungs and breathing"],
 blurb="Surfactant piling up in the air sacs, a crazy-paving CT, and a treatment that washes out a whole lung.",
 search="pulmonary alveolar proteinosis PAP GM-CSF autoantibody crazy paving whole lung lavage inhaled GM-CSF bronchoalveolar lavage milky surfactant")

fact("malignant-hyperthermia", "Malignant Hyperthermia: An Anaesthetic Emergency in the Genes",
 "Malignant hyperthermia explained: a runaway muscle reaction to certain anaesthetics, the rising carbon dioxide that signals it first, dantrolene, and why the whole family needs to know.",
 "Malignant hyperthermia", "Malignant hyperthermia",
 "An inherited sensitivity in which certain anaesthetic gases and the muscle relaxant suxamethonium trigger uncontrolled calcium release in skeletal muscle. Metabolism runs away, carbon dioxide and temperature climb, muscle breaks down. Before dantrolene, most episodes were fatal; now most are survivable, if recognised.",
 "<h2>What happens</h2>\n"
 "<p>Muscle contraction depends on calcium released from the sarcoplasmic reticulum through the ryanodine receptor, RYR1. In susceptible people, variants in RYR1 (most cases) or CACNA1S leave that channel liable to open uncontrollably when exposed to a trigger. Calcium floods the cytoplasm, the muscle contracts continuously, and the energy demand of pumping calcium back generates enormous heat and carbon dioxide.</p>\n"
 "<p>Inheritance is autosomal dominant with variable penetrance, which is why a person can have several uneventful anaesthetics before an episode occurs.</p>\n"
 "<h2>The triggers</h2>\n"
 "<ul><li><b>Volatile anaesthetic agents:</b> sevoflurane, desflurane, isoflurane, halothane</li>"
 "<li><b>Suxamethonium</b> (succinylcholine)</li>"
 "<li><b>Safe agents:</b> propofol and other intravenous anaesthetics, nitrous oxide, opioids, local anaesthetics, non-depolarising muscle relaxants. A completely trigger-free anaesthetic is entirely possible, which is why knowing in advance changes everything.</li></ul>\n"
 "<h2>Recognising it</h2>\n"
 "<p>The temperature rise, despite the name, is a late sign. The first clue is metabolic:</p>\n"
 "<ul><li><b>Rising end-tidal carbon dioxide</b> that does not respond to increased ventilation: the earliest and most reliable sign</li>"
 "<li><b>Unexplained tachycardia</b> and arrhythmias</li>"
 "<li><b>Masseter spasm</b> after suxamethonium, making the jaw difficult to open</li>"
 "<li><b>Generalised muscle rigidity,</b> which is highly specific</li>"
 "<li><b>Rapidly rising temperature,</b> which can climb more than 1 degree every five minutes</li>"
 "<li><b>Mixed acidosis, hyperkalaemia, dark urine</b> from myoglobin, and a very high creatine kinase afterwards</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ol><li><b>Stop the trigger,</b> change to a trigger-free technique and call for help</li>"
 "<li><b>Dantrolene,</b> 2.5 mg/kg intravenously, repeated as needed. It blocks calcium release at the ryanodine receptor and is the only specific treatment. Preparing it takes several people, which is why drills matter.</li>"
 "<li><b>Hyperventilate with 100 per cent oxygen</b> at high flows</li>"
 "<li><b>Active cooling</b> with cold fluids, surface cooling and cavity lavage</li>"
 "<li><b>Treat hyperkalaemia and arrhythmias.</b> Calcium channel blockers are avoided with dantrolene.</li>"
 "<li><b>Maintain urine output</b> to protect the kidneys from myoglobin</li>"
 "<li><b>Monitor in intensive care</b> for at least 24 hours, since recrudescence occurs</li></ol>\n"
 "<p>In Australia, the MH hotline and the state MH units provide 24-hour advice and coordinate testing.</p>\n"
 "<h2>Afterwards, and the family</h2>\n"
 "<ul><li><b>Refer to a malignant hyperthermia unit.</b> The reference test remains the in-vitro contracture test on a fresh muscle biopsy, with genetic testing used alongside.</li>"
 "<li><b>Test relatives.</b> A positive result in one person makes first-degree relatives 50 per cent likely to be susceptible. A negative genetic result in a family without an identified variant does not exclude susceptibility, so muscle testing may still be needed.</li>"
 "<li><b>Carry documentation</b> and ensure it is recorded in every medical record, with a medical alert</li>"
 "<li><b>Tell every anaesthetist and dentist,</b> before any procedure</li>"
 "<li><b>Related conditions:</b> some RYR1 variants also cause exertional rhabdomyolysis and heat stroke without any anaesthetic exposure, which is an active area of attention</li></ul>\n",
 [("What is malignant hyperthermia?", "An inherited reaction in which certain anaesthetic gases and the muscle relaxant suxamethonium cause uncontrolled calcium release in muscle, producing runaway metabolism, rigidity and a rapidly rising temperature."),
  ("What is the first sign?", "A rising end-tidal carbon dioxide that does not fall with increased ventilation. The temperature rise, despite the name, comes later."),
  ("What is the treatment?", "Stopping the trigger immediately and giving dantrolene, which blocks the calcium release, along with high-flow oxygen, active cooling and correction of potassium and acidosis."),
  ("Can you have a safe anaesthetic if you are susceptible?", "Yes. Propofol, nitrous oxide, opioids, local anaesthetics and non-depolarising relaxants are all safe, so a completely trigger-free anaesthetic is straightforward when it is known in advance."),
  ("Should my family be tested?", "Yes. It is inherited in an autosomal dominant pattern, so first-degree relatives have a 50 per cent chance of being susceptible and should be referred to a malignant hyperthermia unit."),
  ("Can it happen after previous uneventful anaesthetics?", "Yes. Penetrance is variable, and many people have had several normal anaesthetics before an episode occurs.")],
 [],
 [MH],
 [("Heatstroke", "/heatstroke/"), ("Benign acute childhood myositis", "/benign-acute-childhood-myositis/"), ("Rare conditions", "/rare-conditions/")],
 groups=["Other", "Bones and joints"],
 blurb="Rising carbon dioxide under anaesthesia, then rigidity and heat: dantrolene, and tell the whole family.",
 search="malignant hyperthermia RYR1 CACNA1S dantrolene suxamethonium volatile anaesthetic end-tidal CO2 masseter spasm rhabdomyolysis in vitro contracture test")

fact("heparin-induced-thrombocytopenia", "Heparin-Induced Thrombocytopenia: Low Platelets That Cause Clots",
 "Heparin-induced thrombocytopenia explained: a falling platelet count five to ten days into heparin that causes thrombosis rather than bleeding, the 4T score, and why platelet transfusion is the wrong move.",
 "Heparin-induced thrombocytopenia", "Heparin-induced thrombocytopenia",
 "An immune reaction to heparin that drops the platelet count and, counterintuitively, causes clotting rather than bleeding. Around half of untreated patients develop thrombosis, some losing limbs. The treatment is to stop the heparin and start a different anticoagulant, not to transfuse platelets.",
 "<h2>Why low platelets cause clots</h2>\n"
 "<p>Heparin binds platelet factor 4 and the complex can provoke an IgG antibody response. Those antibodies then cross-link receptors on the platelet surface, activating platelets massively. Activated platelets are consumed, so the count falls, while the activation itself generates thrombin and drives clot formation. The low count is a by-product; the thrombosis is the disease.</p>\n"
 "<h2>The pattern to recognise</h2>\n"
 "<ul><li><b>Timing:</b> platelet fall beginning 5 to 10 days after heparin exposure. Earlier if there has been heparin in the previous 100 days, when pre-existing antibodies can cause a drop within hours.</li>"
 "<li><b>Magnitude:</b> a fall of more than 50 per cent from baseline, typically to between 40 and 80 x 10^9/L. Counts below 20 are unusual and suggest another cause.</li>"
 "<li><b>Thrombosis:</b> new venous or arterial clot, including deep vein thrombosis, pulmonary embolism, limb ischaemia, stroke, myocardial infarction, or clotting of lines and dialysis circuits</li>"
 "<li><b>Skin lesions</b> at heparin injection sites, from necrosis</li>"
 "<li><b>Acute systemic reactions</b> within half an hour of an intravenous bolus: fever, rigors, chest pain, breathlessness</li>"
 "<li><b>Risk is higher</b> with unfractionated than low molecular weight heparin, after surgery (especially cardiac and orthopaedic) than in medical patients, and in women</li></ul>\n"
 "<h2>Scoring and testing</h2>\n"
 "<p>The <b>4T score</b> assesses Thrombocytopenia magnitude, Timing, Thrombosis, and oTher causes, giving a score out of 8. A low score has a high negative predictive value and effectively rules it out, so testing everyone with a low platelet count is unnecessary.</p>\n"
 "<ul><li><b>Immunoassay</b> for anti-PF4/heparin antibodies: sensitive but not specific, since many exposed patients develop antibodies without clinical disease</li>"
 "<li><b>Functional assay</b> such as serotonin release, which is the confirmatory test but is available in few laboratories and takes time</li>"
 "<li><b>Do not wait for results</b> before acting if suspicion is intermediate or high</li></ul>\n"
 "<h2>What to do</h2>\n"
 "<ul><li><b>Stop all heparin,</b> including flushes, heparin-bonded catheters and low molecular weight heparin</li>"
 "<li><b>Start a non-heparin anticoagulant at full treatment dose,</b> not prophylactic dose, even if there is no clot yet: the thrombotic risk persists for days. Options include argatroban, bivalirudin, danaparoid and fondaparinux, and direct oral anticoagulants are increasingly used in clinically stable patients.</li>"
 "<li><b>Do not give warfarin alone early.</b> Warfarin drops protein C before it anticoagulates and can precipitate venous limb gangrene or skin necrosis. It is started only once the platelet count has recovered, overlapping with the other agent.</li>"
 "<li><b>Do not transfuse platelets</b> for the count alone; it adds fuel to a prothrombotic process. Reserve it for serious bleeding.</li>"
 "<li><b>Image for thrombosis,</b> at minimum with lower limb ultrasound, since a clot may be clinically silent and changes the duration of treatment</li>"
 "<li><b>Document the allergy prominently</b> and avoid heparin in future, including in cardiac surgery, where specialist planning is needed</li></ul>\n"
 "<h2>A related phenomenon</h2>\n"
 "<p>Vaccine-induced immune thrombotic thrombocytopenia, described after adenoviral vector COVID-19 vaccines, involves the same anti-PF4 antibody mechanism without any heparin exposure, and is treated along similar lines with non-heparin anticoagulation and immunoglobulin. The parallel helped clarify the biology of both.</p>\n",
 [("What is heparin-induced thrombocytopenia?", "An immune reaction to heparin in which antibodies activate platelets, lowering the platelet count while causing clotting rather than bleeding."),
  ("When does it occur?", "Typically 5 to 10 days after starting heparin, or within hours if there has been heparin exposure in the previous 100 days."),
  ("Why do clots happen if platelets are low?", "Because the antibodies activate platelets en masse. The platelets are consumed, dropping the count, while the activation generates thrombin and drives clot formation."),
  ("What is the 4T score?", "A clinical score based on the degree of thrombocytopenia, its timing, the presence of thrombosis and other causes. A low score effectively rules the diagnosis out."),
  ("Should platelets be transfused?", "No, not for the count alone. It adds to a prothrombotic process. Transfusion is reserved for serious bleeding."),
  ("Why is warfarin not started straight away?", "Warfarin lowers protein C before it anticoagulates, which can cause venous limb gangrene or skin necrosis. It is started only after the platelet count recovers, overlapping with another anticoagulant.")],
 [],
 [HIT],
 [("Atrial fibrillation", "/atrial-fibrillation/"), ("Blood tests", "/blood-tests/"), ("Atypical presentations", "/atypical-presentations/")],
 groups=["Blood and nutrition", "Heart and lifestyle"],
 blurb="Platelets fall five days into heparin and the patient clots: stop it, and do not transfuse platelets.",
 search="heparin induced thrombocytopenia HIT platelet factor 4 PF4 antibody 4T score argatroban danaparoid fondaparinux serotonin release assay venous limb gangrene VITT")

fact("encephalitis-lethargica", "Encephalitis Lethargica: The Sleeping Sickness That Vanished",
 "Encephalitis lethargica explained: the epidemic of sleep and statue-like stillness after the First World War, the post-encephalitic parkinsonism that followed, and why its cause is still argued about.",
 "Encephalitis lethargica", "Encephalitis lethargica",
 "Between about 1917 and 1927 an epidemic swept the world in which people fell into prolonged sleep, or could not sleep at all, and many were left frozen in a parkinsonian state for decades. Perhaps a million people were affected. Then it stopped, and we still do not know for certain what it was.",
 "<h2>What people experienced</h2>\n"
 "<p>Constantin von Economo, a Viennese neurologist, described it in 1917 and recognised it as a distinct disease. The acute illness took several forms:</p>\n"
 "<ul><li><b>Somnolent-ophthalmoplegic:</b> the classic picture. Fever, headache, then overwhelming sleepiness progressing to a sleep from which patients could be roused but immediately fell back, often with double vision and eye movement palsies.</li>"
 "<li><b>Hyperkinetic:</b> the opposite. Severe insomnia, restlessness, chorea and agitation.</li>"
 "<li><b>Amyostatic-akinetic:</b> rigidity and immobility from the outset.</li>"
 "<li><b>Oculogyric crises:</b> involuntary sustained upward deviation of the eyes, often with distressing obsessional thoughts, lasting minutes to hours. This remains one of the most distinctive signs ever described.</li></ul>\n"
 "<p>Around a third died in the acute phase. Many of those who recovered seemed well for months or years and then developed <b>post-encephalitic parkinsonism</b>: rigidity, immobility, loss of spontaneous movement and speech. Some remained in that state for forty years.</p>\n"
 "<h2>Awakenings</h2>\n"
 "<p>Oliver Sacks described giving levodopa in 1969 to surviving patients at Beth Abraham Hospital in New York, who had been immobile for decades. Many awoke dramatically, speaking and moving, before complications and fluctuations largely closed the window again. The account became the book <i>Awakenings</i>. It is a genuine piece of medical history and also the clearest demonstration of how much intact personality can persist inside profound akinesia, which is the part clinicians most need to remember.</p>\n"
 "<h2>What caused it</h2>\n"
 "<p>This is still unsettled, and the honest answer is that nobody knows.</p>\n"
 "<ul><li><b>The influenza hypothesis:</b> the epidemic overlapped with the 1918 influenza pandemic, which made a link irresistible. But the timelines only partly overlap, cases preceded the pandemic in some places, and attempts to find influenza virus in preserved brain tissue have failed.</li>"
 "<li><b>A different virus,</b> possibly an enterovirus, with some evidence pointing that way and some against. The possibility of a coronavirus has been raised more recently.</li>"
 "<li><b>Post-infectious autoimmunity</b> is the leading current view: an immune response to a preceding infection attacking the basal ganglia and midbrain, which fits the pathology and the delayed parkinsonism. Antibodies against basal ganglia antigens have been found in modern cases resembling it.</li>"
 "<li><b>A relationship to streptococcal infection</b> has been proposed, along the lines of Sydenham chorea.</li></ul>\n"
 "<h2>Does it still happen</h2>\n"
 "<p>Sporadic cases resembling encephalitis lethargica are still reported, usually in young people, with sleep disturbance, movement disorder and psychiatric features. Many are now better explained as specific forms of autoimmune encephalitis, and several authors argue the historical label should be retired for sporadic cases and reserved for the epidemic itself. Treatment of those modern cases follows autoimmune encephalitis lines, with steroids, immunoglobulin and plasma exchange.</p>\n"
 "<p>The broader point survives the uncertainty: a pandemic infection can be followed years later by a neurological epidemic, and the connection is only visible if someone is looking. That is a live concern after any large-scale infection.</p>\n",
 [("What was encephalitis lethargica?", "An epidemic brain inflammation from around 1917 to 1927 causing profound sleepiness or insomnia, eye movement palsies and, in many survivors, a parkinsonian state lasting decades."),
  ("Was it caused by the 1918 flu?", "The link has never been proven. The timelines only partly overlap and influenza virus has not been found in preserved brain tissue. Post-infectious autoimmunity is the leading current explanation."),
  ("What is post-encephalitic parkinsonism?", "Rigidity and profound loss of spontaneous movement developing months or years after the acute illness, in which some patients remained immobile for forty years."),
  ("What were Awakenings?", "Oliver Sacks's account of giving levodopa in 1969 to long-immobile survivors, many of whom temporarily regained speech and movement before complications intervened."),
  ("What is an oculogyric crisis?", "A sustained involuntary upward deviation of the eyes lasting minutes to hours, often with distressing obsessional thoughts. It was one of the most distinctive features of the disease."),
  ("Does it still occur?", "Sporadic cases resembling it are reported, but most are now better classified as specific forms of autoimmune encephalitis and treated accordingly.")],
 [],
 [EL],
 [("Normal pressure hydrocephalus", "/normal-pressure-hydrocephalus/"), ("Lowering your dementia risk", "/dementia-prevention/"), ("Rare conditions", "/rare-conditions/")],
 groups=["Brain and nerves", "Infections"],
 blurb="A million people fell asleep after the First World War, and a century later we still cannot say why.",
 search="encephalitis lethargica von Economo sleeping sickness post-encephalitic parkinsonism oculogyric crisis Awakenings Oliver Sacks levodopa autoimmune encephalitis 1918 influenza")

fact("blue-rubber-bleb-naevus-syndrome", "Blue Rubber Bleb Naevus Syndrome: Skin Lesions and a Bleeding Gut",
 "Blue rubber bleb naevus syndrome explained: compressible blue skin lesions from birth, venous malformations through the bowel causing iron deficiency, and the sirolimus that changed treatment.",
 "Blue rubber bleb naevus syndrome", "Blue rubber bleb naevus syndrome",
 "Soft, compressible, blue-purple lesions on the skin, present from birth or early childhood, accompanied by similar venous malformations lining the gut. The skin lesions are the clue; the gut lesions are the problem, because they bleed slowly for years and cause iron deficiency anaemia that nobody can explain.",
 "<h2>What it is</h2>\n"
 "<p>A rare venous malformation syndrome, usually sporadic rather than inherited, caused in most cases by somatic activating mutations in the TEK gene, which encodes the TIE2 receptor on endothelial cells. Those mutations drive abnormal venous channel formation. Because the mutation is somatic, it is present only in the affected tissue, which is why it does not run in families.</p>\n"
 "<h2>The skin</h2>\n"
 "<ul><li>Soft, rubbery, blue to purple-black lesions, a few millimetres to several centimetres</li>"
 "<li><b>Compressible,</b> emptying with pressure and refilling slowly when released: the characteristic finding that gives the syndrome its name</li>"
 "<li>Present at birth or appearing in early childhood, and increasing in number with age</li>"
 "<li>Anywhere, with the trunk and limbs most often affected, and sometimes tender or sweaty over the lesion</li></ul>\n"
 "<h2>The gut</h2>\n"
 "<ul><li>Malformations occur anywhere from mouth to anus, most densely in the small bowel, which is precisely the part standard endoscopy cannot see</li>"
 "<li><b>Chronic slow bleeding,</b> producing iron deficiency anaemia often diagnosed years before the cause is found</li>"
 "<li><b>Acute bleeding, intussusception, volvulus or perforation</b> less commonly</li>"
 "<li>Lesions also occur in liver, spleen, muscle, joints, lung, brain and eye, and large malformations can cause a consumptive coagulopathy</li></ul>\n"
 "<p>A review of adult cases found anaemia to be near-universal and small bowel involvement the rule, with most patients having been investigated for obscure gastrointestinal bleeding before the skin lesions were connected to it.</p>\n"
 "<h2>Diagnosis</h2>\n"
 "<ul><li><b>Recognising the skin lesions</b> in someone with unexplained iron deficiency, which is the step that is usually missed. Looking at the skin of anyone with obscure gastrointestinal bleeding is worth the thirty seconds.</li>"
 "<li><b>Capsule endoscopy and device-assisted enteroscopy</b> to see the small bowel</li>"
 "<li><b>MRI</b> to map deeper and larger malformations</li>"
 "<li><b>Genetic testing</b> of affected tissue for TEK variants, where available</li>"
 "<li><b>Full blood count, iron studies and coagulation,</b> monitored long term</li></ul>\n"
 "<h2>Treatment</h2>\n"
 "<ul><li><b>Iron replacement,</b> oral or intravenous, and transfusion where needed. This is the backbone of day-to-day management.</li>"
 "<li><b>Sirolimus,</b> an mTOR inhibitor, which has transformed care: it reduces lesion size, bleeding and transfusion requirement in most treated patients and is now a first-line systemic option. It requires monitoring for immunosuppression, mouth ulcers and metabolic effects.</li>"
 "<li><b>Endoscopic therapy</b> with argon plasma coagulation, banding or sclerotherapy for accessible lesions</li>"
 "<li><b>Surgical resection</b> of heavily involved bowel segments, historically the mainstay but limited by the number of lesions and the risk of short bowel from repeated operations</li>"
 "<li><b>Sclerotherapy or laser</b> for troublesome skin lesions, usually for symptoms rather than appearance</li>"
 "<li><b>Multidisciplinary care</b> through a vascular anomalies service, which is where expertise in these conditions sits</li></ul>\n"
 "<h2>See a doctor if</h2>\n"
 "<ul><li>You have soft blue compressible skin lesions and unexplained anaemia</li>"
 "<li>You have been treated for iron deficiency repeatedly without a cause being found</li>"
 "<li>You pass black or bloody stools</li>"
 "<li>You develop sudden severe abdominal pain, which may mean obstruction</li></ul>\n",
 [("What is blue rubber bleb naevus syndrome?", "A rare condition with soft, compressible blue skin lesions and similar venous malformations through the gut, which bleed slowly and cause iron deficiency anaemia."),
  ("Is it inherited?", "Usually not. Most cases are sporadic and caused by somatic mutations in the TEK gene, present only in the affected tissue."),
  ("Why is it so often missed?", "Because the bleeding is slow and comes from the small bowel, which standard endoscopy cannot reach, and the skin lesions are not connected to the anaemia."),
  ("How is it treated?", "Iron replacement is the backbone. Sirolimus reduces lesion size and bleeding in most patients and is now a first-line systemic treatment, with endoscopic therapy or surgery for selected lesions."),
  ("What does a lesion look like?", "A soft, rubbery blue or purple-black bump that empties when pressed and refills slowly when the pressure is released."),
  ("Can it affect other organs?", "Yes. Lesions occur in liver, spleen, muscle, joints, lung, brain and eye, and large malformations can cause a clotting abnormality.")],
 [],
 [BRBNS],
 [("Iron deficiency", "/iron/"), ("Having an iron infusion", "/iron-infusion/"), ("Rare conditions", "/rare-conditions/")],
 groups=["Skin", "Gut"],
 blurb="Compressible blue skin lumps plus iron deficiency nobody can explain: the bleeding is in the small bowel.",
 search="blue rubber bleb naevus syndrome BRBNS Bean syndrome venous malformation TEK TIE2 small bowel bleeding iron deficiency capsule endoscopy sirolimus")

fact("cauda-equina-syndrome", "Cauda Equina Syndrome: The Back Pain That Cannot Wait",
 "Cauda equina syndrome explained: the red flags in back pain that mean urgent MRI, why saddle numbness and bladder change matter more than leg pain, and why hours count.",
 "Cauda equina syndrome", "Cauda equina syndrome",
 "The nerve roots fanning out below the end of the spinal cord are compressed, usually by a large central disc prolapse. The consequences, if it is not decompressed quickly, are permanent: incontinence, loss of sexual function and saddle numbness. It is uncommon, it hides inside ordinary back pain, and it is the reason the red flag questions exist.",
 "<h2>What is compressed</h2>\n"
 "<p>The spinal cord ends around the first or second lumbar vertebra. Below that, the lumbar and sacral nerve roots continue down as a bundle, the cauda equina or horse's tail. These roots supply the legs, the bladder, the bowel, the genitals and the saddle area. Compressing them affects all of those at once, which is what distinguishes it from the single-root compression of ordinary sciatica.</p>\n"
 "<p>Causes: large central disc prolapse (most), spinal stenosis, tumour, epidural abscess or haematoma, trauma, and rarely after spinal procedures.</p>\n"
 "<h2>The red flags</h2>\n"
 "<p>These are the symptoms worth memorising, because they are the whole diagnosis:</p>\n"
 "<ul><li><b>Bladder dysfunction:</b> difficulty starting, a weak stream, loss of the sensation of needing to go, not feeling the urine pass, and then overflow incontinence. Loss of sensation comes before retention, which is why asking about sensation matters more than asking about leaking.</li>"
 "<li><b>Saddle anaesthesia:</b> numbness or altered sensation of the inner thighs, buttocks, genitals and around the anus. Ask directly: does it feel normal when you wipe?</li>"
 "<li><b>Bowel: </b>loss of control, or loss of the sensation of needing to open the bowels</li>"
 "<li><b>Sexual dysfunction:</b> new loss of genital sensation or erectile function</li>"
 "<li><b>Bilateral sciatica,</b> or sciatica that changes to affect both legs</li>"
 "<li><b>Progressive leg weakness,</b> especially if bilateral</li>"
 "<li><b>New severe back pain in someone with cancer, immunosuppression, fever or intravenous drug use,</b> which raises tumour and abscess</li></ul>\n"
 "<h2>What happens next</h2>\n"
 "<ul><li><b>Urgent MRI of the whole lumbosacral spine,</b> not an X-ray and not a CT. This is the only test that answers the question, and it should happen within hours, out of hours if necessary.</li>"
 "<li><b>Post-void bladder scan</b> to measure residual volume, which supports the clinical picture but does not replace imaging</li>"
 "<li><b>Digital rectal examination</b> for anal tone and sensation, which is part of the assessment though not sensitive enough to exclude it</li>"
 "<li><b>Immediate referral to spinal surgery</b> if the MRI confirms compression</li></ul>\n"
 "<p>Audits of cauda equina pathways repeatedly show the same failures: red flags not asked about, MRI delayed until the next working day, and transfer arranged slowly. The pathway exists because every one of those steps has cost someone their continence.</p>\n"
 "<h2>Surgery and outcome</h2>\n"
 "<p>Decompression is performed as an emergency. There is longstanding debate about whether the threshold is 24 or 48 hours, but the practical position is that earlier is better and nobody benefits from waiting. Outcome depends heavily on the state at presentation:</p>\n"
 "<ul><li><b>Incomplete syndrome,</b> with altered sensation and bladder symptoms but preserved voiding: substantially better outcomes if decompressed promptly</li>"
 "<li><b>Complete syndrome,</b> with painless retention and overflow incontinence: recovery is much less likely, which is why the incomplete stage is the window that matters</li>"
 "<li>Even after successful surgery, some people have lasting bladder, bowel or sexual dysfunction, and need continence and sexual health support that is frequently not offered</li></ul>\n"
 "<h2>Go to an emergency department immediately if you have back pain and</h2>\n"
 "<ul><li>Numbness or tingling around the genitals, buttocks or inner thighs</li>"
 "<li>Difficulty passing urine, or not feeling it when you do</li>"
 "<li>Loss of bowel control, or not knowing when you need to go</li>"
 "<li>Numbness or weakness in both legs</li>"
 "<li>New loss of sexual sensation</li></ul>\n"
 "<p>Do not wait for a GP appointment, and do not wait until morning.</p>\n",
 [("What is cauda equina syndrome?", "Compression of the bundle of nerve roots below the end of the spinal cord, usually by a large central disc prolapse, affecting the legs, bladder, bowel and genital sensation together."),
  ("What are the red flag symptoms?", "Numbness around the genitals, buttocks and inner thighs, difficulty passing urine or not feeling it pass, loss of bowel control, sciatica in both legs, and new weakness in both legs."),
  ("Why does bladder sensation matter more than leaking?", "Because loss of sensation comes first. By the time there is painless retention and overflow incontinence, the syndrome is complete and recovery is much less likely."),
  ("What test is needed?", "An urgent MRI of the whole lumbosacral spine, within hours, including out of hours. X-ray and CT do not answer the question."),
  ("How quickly is surgery needed?", "As an emergency. There is debate about whether the threshold is 24 or 48 hours, but earlier decompression gives better outcomes and waiting helps nobody."),
  ("Can you recover fully?", "Many people do if decompressed while the syndrome is incomplete. Some are left with lasting bladder, bowel or sexual dysfunction, which needs ongoing support.")],
 [],
 [CES],
 [("Back pain", "/back-pain/"), ("Sciatica", "/sciatica/"), ("Types of incontinence", "/incontinence/")],
 groups=["Bones and joints", "Brain and nerves"],
 blurb="Back pain plus saddle numbness or bladder change: MRI within hours, not in the morning.",
 search="cauda equina syndrome red flags saddle anaesthesia urinary retention bilateral sciatica disc prolapse urgent MRI decompression incontinence back pain")
