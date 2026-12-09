/* Fridaemia: the Friday 5pm results inbox. Open all day Friday, the player's local time.
   Eight results land at knock-off time. For each: ED now, call today, or Monday is fine. Same eight for everyone that week; no repeats until the whole bank is used. */
(function () {
  var G = window.MG, $ = G.$;
  var ED = "ed", CALL = "call", MON = "mon";
  var LABEL = { ed: "🚑 ED now", call: "📞 Call today", mon: "📅 Monday is fine" };
  // [result, patient context, right answer, why]. Teaching scenarios only: real decisions depend on the whole patient and local guidelines.
  var POOL = [
    ["High-sensitivity troponin 450 ng/L (normal under about 15).", "52-year-old man. Chest tightness this morning, now at home feeling ‘a bit off’.", ED, "A troponin that high after chest pain is a heart attack until proven otherwise. He needs an ECG and cardiology tonight, not a phone call."],
    ["Potassium 6.8 mmol/L. Sample not haemolysed.", "71-year-old with kidney disease, recently started spironolactone.", ED, "Potassium of 6.5 or more can stop the heart without warning. Send to ED for an ECG, monitoring and treatment. Stop the spironolactone."],
    ["INR 9.2.", "80-year-old on warfarin for AF. No bleeding, feels well.", CALL, "Very high INR without bleeding: withhold warfarin, give vitamin K (2.5 to 5 mg orally, or 1 mg IV) and recheck the INR the next day. Call tonight. ED only if bleeding or a fall."],
    ["Sodium 118 mmol/L.", "68-year-old on a thiazide. Family say she’s been muddled since yesterday.", ED, "Severe low sodium with confusion risks seizures. She needs ED for careful, monitored correction (too fast can cause brain damage)."],
    ["Sodium 131 mmol/L (was 134 last year).", "60-year-old on a thiazide. Feels completely well.", MON, "Mild, stable and symptom-free. Review the diuretic and recheck next week. Not a weekend problem."],
    ["Blood culture: gram-positive cocci in clusters.", "45-year-old you saw yesterday with fever. Sent home on oral antibiotics.", ED, "Clusters usually means Staphylococcus aureus. Staph in the blood always needs admission, IV antibiotics and a search for the source. Recall to ED tonight."],
    ["Corrected calcium 3.6 mmol/L.", "74-year-old with weight loss, thirst and constipation.", ED, "Calcium this high is dangerous (heart rhythm, kidneys, confusion) and often means cancer. ED for IV fluids and workup."],
    ["Neutrophils 0.3 × 10⁹/L.", "55-year-old on chemotherapy. Phoned in with a temperature of 38.4.", ED, "Fever plus neutropenia is febrile neutropenia: antibiotics within the hour. Straight to ED, don’t wait for a GP appointment."],
    ["Neutrophils 0.4 × 10⁹/L.", "34-year-old on clozapine. No fever, feels well.", CALL, "Clozapine plus low neutrophils needs action today: follow the clozapine monitoring protocol (usually stop it) and contact the treating team. Tell her to go to ED if any fever."],
    ["Glucose 28 mmol/L, blood ketones 3.8 mmol/L.", "19-year-old with type 1 diabetes. Vomiting since lunch.", ED, "High ketones, high sugar and vomiting is diabetic ketoacidosis. Needs IV fluids and insulin in hospital now."],
    ["HbA1c 8.1% (was 7.6%).", "58-year-old with type 2 diabetes. No symptoms.", MON, "Worth a medication review, but nothing changes over a weekend. Book a routine appointment."],
    ["Vitamin D 38 nmol/L.", "40-year-old office worker. Mild tiredness.", MON, "Low-ish vitamin D is common and never an emergency. Discuss at the next routine visit."],
    ["Ferritin 4 µg/L, haemoglobin 118 g/L.", "28-year-old with heavy periods. Bit tired, otherwise well.", MON, "Iron deficiency: important, but not urgent. Start iron and investigate the cause next week."],
    ["Lithium level 2.1 mmol/L (target 0.6–1.0).", "50-year-old on lithium. New tremor, diarrhoea and unsteadiness.", ED, "Lithium toxicity with symptoms can cause seizures and kidney damage. ED tonight: stop lithium, fluids, sometimes dialysis."],
    ["Platelets 8 × 10⁹/L.", "22-year-old with new bruises and tiny red spots on her legs.", ED, "Platelets under 10 with bleeding signs risk serious bleeding, including into the brain. ED tonight."],
    ["ALT 1,450 U/L.", "17-year-old who took ‘a handful’ of paracetamol yesterday after an argument.", ED, "Liver injury after paracetamol overdose. Acetylcysteine (the antidote) and assessment, including mental health, in ED now."],
    ["Urine culture: E. coli, sensitive to the antibiotic already prescribed.", "35-year-old with cystitis. Feeling better on day 2.", MON, "Right bug, right drug, getting better. Nothing to do. The best kind of result."],
    ["CK 15,000 U/L.", "26-year-old after his first marathon. Dark brown urine, aching legs.", ED, "Rhabdomyolysis with dark urine risks kidney failure. ED for IV fluids and kidney monitoring."],
    ["Positive pregnancy test (serum hCG).", "24-year-old who started isotretinoin for acne 2 months ago.", CALL, "Isotretinoin causes severe birth defects. Call today: stop it now and arrange urgent review. Not an ED problem. Pregnancy tests are required before and during isotretinoin for this reason."],
    ["Chest X-ray: new 2.5 cm mass in the right upper lobe.", "66-year-old smoker. Cough for 6 weeks, otherwise well.", CALL, "Not an emergency tonight, but don’t let it sit over the weekend. Call to explain, arrange CT and an urgent lung cancer referral."],
    ["Magnesium 0.38 mmol/L.", "62-year-old on a proton pump inhibitor. Palpitations and muscle cramps.", ED, "Very low magnesium with palpitations can trigger dangerous heart rhythms. ED for an ECG and IV magnesium."],
    ["Haemoglobin 128 g/L (range 115–165).", "45-year-old having routine bloods.", MON, "Normal. File it and go home."],
    ["Syphilis serology positive (new).", "29-year-old, 16 weeks pregnant. Routine antenatal bloods.", CALL, "Syphilis in pregnancy can infect the baby. Call today and arrange treatment within days with the antenatal and sexual health teams."],
    ["TSH 0.01 mU/L, free T4 mildly raised.", "38-year-old with mild palpitations, otherwise well.", CALL, "Overactive thyroid. Call to explain and start symptom control (often a beta blocker) and referral. ED only if very unwell, fast AF or a fever."],
    ["Creatinine 290 µmol/L (was 95 three months ago).", "75-year-old on an ACE inhibitor, diuretic and ibuprofen. Vomiting for 2 days.", ED, "Acute kidney injury: the ‘triple whammy’ plus dehydration. ED for fluids and monitoring. Stop all three medicines."],
    ["PSA 5.2 ng/mL.", "61-year-old, no urinary symptoms.", MON, "Raised but not urgent. Repeat and consider referral or MRI through normal channels next week."]
,
    ["Potassium 2.6 mmol/L.", "70-year-old on a thiazide and laxatives. Weak legs, palpitations.", ED, "Severe low potassium with symptoms can cause dangerous rhythms. ED for an ECG and IV replacement."],
    ["Potassium 3.2 mmol/L.", "55-year-old on a thiazide. Feels well.", MON, "Mild low potassium. Oral supplements or a dose review next week."],
    ["Potassium 5.6 mmol/L. Sample haemolysed.", "40-year-old, routine bloods, well.", MON, "Haemolysis falsely raises potassium. Repeat the test next week, collected carefully."],
    ["Sodium 126 mmol/L (was 135 a month ago).", "78-year-old started on sertraline 3 weeks ago. Mildly unsteady.", CALL, "SSRIs can cause SIADH in older people. Call today: stop or review the SSRI, fluid restrict, recheck in a day or two. ED if confused or vomiting."],
    ["Glucose 2.4 mmol/L on a lab sample taken this morning.", "Well 50-year-old, no diabetes. Sample sat in the courier van all day.", MON, "Delayed processing lets cells eat the glucose (pseudohypoglycaemia). Repeat with a proper sample."],
    ["Glucose 31 mmol/L, ketones 0.4 mmol/L.", "68-year-old with type 2 diabetes, thirsty, weeing a lot, drinking well.", CALL, "Very high sugar without ketones. Call today: fluids, medicine review, repeat tomorrow. ED if drowsy, vomiting or ketones rise (risk of HHS)."],
    ["HbA1c 6.6% (no previous result).", "52-year-old, no symptoms.", MON, "Diabetes range on one HbA1c. Confirm and start the conversation next week."],
    ["TSH 85 mU/L, free T4 very low.", "62-year-old, very slow, cold, puffy, now drowsy and confused.", ED, "Possible myxoedema coma: a medical emergency needing IV thyroid hormone and support."],
    ["TSH 7.2 mU/L, free T4 normal.", "35-year-old, tired, otherwise well.", MON, "Subclinical hypothyroidism. Repeat in 6 to 12 weeks with antibodies before treating."],
    ["Free T4 high, TSH suppressed.", "30-year-old, 6 weeks postpartum, palpitations, mild.", CALL, "Postpartum thyroiditis or Graves’. Call today for a beta blocker if symptomatic and arrange follow-up."],
    ["Haemoglobin 62 g/L (was 128 two months ago).", "70-year-old, black stools this week, dizzy.", ED, "A big drop with melaena means a GI bleed. ED for transfusion and scope."],
    ["Haemoglobin 98 g/L, MCV 72, ferritin 6.", "45-year-old man, no symptoms.", CALL, "Iron deficiency in a man means a GI bleed or cancer until proven otherwise. Call to arrange urgent scopes."],
    ["Haemoglobin 105 g/L, B12 90 pmol/L (low).", "58-year-old on metformin. Tingling feet.", CALL, "B12 deficiency with nerve symptoms. Call to start injections soon; nerve damage can become permanent."],
    ["White cell count 85 × 10⁹/L, blasts present.", "24-year-old with bruising and fever.", ED, "Possible acute leukaemia. Same-day haematology via ED."],
    ["Lymphocytes 6.2 × 10⁹/L, stable for 3 years.", "72-year-old, no symptoms.", MON, "Likely chronic lymphocytic leukaemia, slowly progressive. Routine haematology referral."],
    ["Platelets 950 × 10⁹/L.", "65-year-old, burning red fingers, no infection.", CALL, "Possible essential thrombocythaemia. Call: aspirin may be advised and urgent haematology referral."],
    ["Platelets 120 × 10⁹/L.", "Pregnant at 34 weeks, BP 130/80, well.", MON, "Mild gestational thrombocytopenia is common. Check the trend and BP at the next visit (sooner if BP rises or headache)."],
    ["Neutrophils 1.1 × 10⁹/L.", "Well 30-year-old of African heritage, previous results the same.", MON, "Benign ethnic neutropenia (Duffy-null). Nothing to do."],
    ["INR 1.4.", "On warfarin for a mechanical mitral valve, target 2.5 to 3.5.", CALL, "Subtherapeutic on a mechanical valve risks valve clots. Call today: dose increase and bridging per specialist advice."],
    ["INR 4.1, no bleeding.", "On warfarin for AF.", CALL, "Skip a dose or two, recheck in a few days. Call to adjust; vitamin K not usually needed at this level."],
    ["D-dimer 2.8 mg/L.", "40-year-old, sent home from a GP appointment with a sore calf.", CALL, "Raised D-dimer with a possible DVT needs a same-day or next-day ultrasound. Call today; anticoagulate if delay and high risk."],
    ["eGFR 22 (was 65 a month ago).", "80-year-old started on an NSAID for knee pain.", ED, "Acute kidney injury. ED or same-day review: stop the NSAID, check potassium, fluids."],
    ["eGFR 52, stable for 2 years.", "70-year-old with hypertension.", MON, "Stable CKD stage 3a. Routine monitoring, BP and ACR."],
    ["Urine ACR 45 mg/mmol.", "48-year-old with type 2 diabetes.", MON, "Significant albuminuria: SGLT2 inhibitor and ACE inhibitor discussion. Routine visit."],
    ["Urea 22, creatinine 160, normal last year.", "88-year-old, poor oral intake for a week, hot weather.", CALL, "Pre-renal kidney injury from dehydration. Call: fluids, hold diuretics and ACE inhibitors, recheck in 48 hours."],
    ["ALT 340, ALP normal.", "28-year-old, tired, dark urine, recent travel to India.", CALL, "Acute hepatitis (hepatitis A or E). Call today, check INR and hepatitis serology; ED if confused or INR rising."],
    ["ALT 62, GGT 110.", "50-year-old who drinks 4 beers a night.", MON, "Alcohol-related liver changes. Routine visit to talk about alcohol and check fibrosis."],
    ["Bilirubin 48, ALT normal, ALP normal.", "22-year-old, well, after fasting.", MON, "Likely Gilbert syndrome. Harmless."],
    ["Lipase 1,200 U/L.", "45-year-old, severe upper tummy pain to the back, vomiting.", ED, "Acute pancreatitis. ED for fluids and pain relief."],
    ["Calcium 2.85, PTH high.", "60-year-old, mild aches, no confusion.", MON, "Primary hyperparathyroidism, mild. Routine endocrine referral; check bones and kidneys."],
    ["Calcium 1.75 (corrected), tingling fingers and cramps.", "3 days after thyroid surgery.", ED, "Post-surgical hypoparathyroidism. ED for IV calcium if symptomatic."],
    ["Magnesium 0.62 mmol/L.", "50-year-old on a PPI, well.", MON, "Mildly low. Consider stopping the PPI or oral magnesium. Routine."],
    ["CK 1,800 U/L.", "55-year-old on a statin, mild muscle aches.", CALL, "Call today: stop the statin, check kidney function, recheck CK in a week."],
    ["CRP 190, white cells 18.", "75-year-old, fever, confused, sample from home visit.", ED, "Probable serious infection in an older person with confusion. ED."],
    ["CRP 12.", "35-year-old after a cold, well.", MON, "Mildly raised after a viral illness. Nothing to do."],
    ["ESR 95, CRP 60.", "74-year-old, new headache and jaw pain chewing.", ED, "Possible giant cell arteritis: start high-dose prednisolone today and same-day review to protect vision."],
    ["Troponin 18 ng/L (normal under 15), repeat 19.", "80-year-old with CKD, no chest pain, routine bloods.", MON, "Stable, mildly raised troponin in CKD is common. Not an acute MI pattern."],
    ["Troponin 2,400 ng/L.", "60-year-old who had chest pain 3 days ago, now pain-free.", ED, "A missed or late heart attack still needs cardiology assessment today."],
    ["BNP 1,800 pg/mL.", "78-year-old, ankles swelling, breathless walking to the letterbox, no breathlessness at rest.", CALL, "Likely heart failure. Call today to start a diuretic and arrange an echo; ED if breathless at rest."],
    ["Blood culture: gram-negative rods.", "68-year-old treated yesterday for UTI, now shaky and feverish.", ED, "Bacteraemia. ED for IV antibiotics."],
    ["Blood culture: coagulase-negative staph in 1 of 2 bottles.", "Well 45-year-old, no lines or implants.", MON, "Usually a skin contaminant. Repeat cultures only if clinically unwell."],
    ["Urine culture: no growth.", "30-year-old with burning on urination, treated with antibiotics 2 days ago, now better.", MON, "Fine. Stop antibiotics if the course is complete."],
    ["Urine culture: E. coli resistant to the prescribed antibiotic.", "Pregnant at 20 weeks, still has symptoms.", CALL, "UTI in pregnancy must be treated: call today to switch antibiotics. Fever or back pain means ED."],
    ["Throat swab: group A strep.", "8-year-old, sore throat, now fine on no antibiotics.", CALL, "Call to start penicillin to prevent rheumatic fever, especially in high-risk groups."],
    ["Chlamydia PCR positive.", "21-year-old, no symptoms.", CALL, "Call to treat (doxycycline 100 mg twice daily for 7 days) and arrange partner notification. Not urgent tonight."],
    ["Gonorrhoea PCR positive, culture pending.", "25-year-old with discharge.", CALL, "Call to arrange ceftriaxone injection plus azithromycin and partner notification."],
    ["HIV antibody/antigen positive (new).", "32-year-old, routine screen.", CALL, "Call to explain in person soon, confirm, and link to specialist care quickly. Don’t leave this over a weekend without contact."],
    ["Hepatitis B surface antigen positive.", "Pregnant at 12 weeks.", CALL, "Call to arrange viral load and specialist care; the baby needs vaccine and immunoglobulin at birth."],
    ["Pertussis PCR positive.", "Unvaccinated 6-week-old baby, coughing fits, pauses in breathing.", ED, "Whooping cough in a young infant can cause apnoea and death. ED now."],
    ["COVID-19 PCR positive.", "78-year-old, mild symptoms day 2, on several medicines.", CALL, "Call today: antivirals (check interactions) can reduce severe outcomes in high-risk people."],
    ["Influenza A positive.", "29-year-old, healthy, day 4, improving.", MON, "No antivirals needed for healthy adults after 48 hours. Nothing to do."],
    ["Stool: Campylobacter.", "35-year-old, diarrhoea now settled.", MON, "Usually self-limiting. Antibiotics only if severe or immunocompromised."],
    ["Stool: Shiga toxin-producing E. coli.", "5-year-old, bloody diarrhoea, passing less urine.", ED, "Risk of haemolytic uraemic syndrome. ED for bloods and kidney monitoring. Avoid antibiotics and antidiarrhoeals."],
    ["Faecal occult blood (bowel screening kit) positive.", "62-year-old, no symptoms.", CALL, "Call to explain and arrange a colonoscopy within 30 days. Not an emergency."],
    ["Pap/cervical screen: HPV 16 positive, high-grade changes.", "34-year-old.", CALL, "Call to explain and refer for colposcopy. Not an ED problem."],
    ["Mammogram: suspicious 2 cm mass.", "55-year-old.", CALL, "Call to explain and arrange urgent breast assessment. Don’t leave a cancer suspicion unexplained over the weekend."],
    ["CT abdomen: 5.8 cm abdominal aortic aneurysm, not leaking.", "72-year-old, no pain.", CALL, "Call to arrange vascular surgery review soon. ED immediately if new pain, collapse or back pain."],
    ["Chest X-ray: small left pleural effusion.", "78-year-old with known heart failure, comfortable.", MON, "Likely heart failure related. Review diuretic at the next visit."],
    ["Chest X-ray: right-sided pneumothorax, 3 cm.", "Tall 22-year-old with chest pain yesterday.", ED, "A sizeable pneumothorax needs ED assessment for aspiration or a drain."],
    ["CT head: chronic subdural haematoma.", "84-year-old on apixaban, increasingly confused.", ED, "Needs neurosurgical assessment and anticoagulation reversal. ED now."],
    ["Ultrasound: 7 mm gallstones, no inflammation.", "45-year-old with occasional pain after fatty meals.", MON, "Symptomatic gallstones: routine surgical referral."],
    ["Ultrasound: thickened gallbladder wall, pericholecystic fluid.", "50-year-old, fever and right upper pain since yesterday.", ED, "Acute cholecystitis. ED for antibiotics and surgical review."],
    ["Pelvic ultrasound: no intrauterine pregnancy, hCG 2,100.", "26-year-old, 6 weeks since last period, mild pain.", ED, "Possible ectopic pregnancy. ED for urgent gynaecology review."],
    ["Bone density T-score −3.1.", "68-year-old woman, no fractures.", MON, "Osteoporosis: start treatment at a routine visit."],
    ["ECG (from a pharmacy check): new AF, rate 92.", "70-year-old, no symptoms.", CALL, "New AF: call today to start stroke-risk assessment and anticoagulation discussion."],
    ["ECG: QTc 560 ms.", "35-year-old on methadone and a new antibiotic, palpitations.", ED, "Very long QT risks torsades. ED for monitoring; stop QT-prolonging drugs."],
    ["Holter: 3 runs of non-sustained VT.", "55-year-old with previous heart attack, dizzy spells.", CALL, "Call today and arrange urgent cardiology. ED if fainting or ongoing palpitations."],
    ["Lithium 0.4 mmol/L (target 0.6 to 1.0).", "Stable patient.", MON, "Low level: check adherence, adjust at the next visit."],
    ["Digoxin 3.4 nmol/L.", "82-year-old, nausea, seeing yellow, pulse 44.", ED, "Digoxin toxicity with symptoms. ED; digoxin antibodies may be needed."],
    ["Vancomycin trough 32 mg/L.", "Home IV antibiotics patient, creatinine rising.", CALL, "Call today: hold the next dose, check kidney function, adjust with the hospital team."],
    ["Paracetamol level 160 mg/L at 6 hours.", "17-year-old with overdose, at home, tummy upset.", ED, "Above the treatment line. ED for acetylcysteine now."],
    ["Ferritin 1,400, transferrin saturation 78%.", "45-year-old man, tired, aching joints.", CALL, "Likely haemochromatosis. Call to arrange HFE gene test and venesection referral. Not urgent tonight."],
    ["Prolactin 2,800 mU/L.", "28-year-old, no periods, headaches, vision problems.", CALL, "Possible pituitary tumour pressing on the optic nerves. Call to arrange urgent MRI and visual fields; ED if vision is worsening quickly."],
    ["Cortisol 9am: 40 nmol/L.", "50-year-old, tired, dizzy, salt craving, darker skin.", ED, "Very low morning cortisol with symptoms suggests adrenal insufficiency. ED: hydrocortisone, risk of crisis."],
    ["Testosterone 6 nmol/L.", "45-year-old man, low libido, sample taken at 4pm.", MON, "Repeat as a fasting morning sample before acting."],
    ["PSA 48 ng/mL.", "76-year-old with new back pain.", CALL, "Possible metastatic prostate cancer. Call today: urgent urology and imaging. ED if leg weakness or bladder problems (cord compression)."],
    ["CA-125 410 U/mL.", "62-year-old with bloating and early fullness.", CALL, "Possible ovarian cancer. Call to arrange urgent imaging and gynaecology oncology referral."],
    ["Coeliac serology (tTG IgA) strongly positive.", "25-year-old with bloating.", MON, "Refer for gastroscopy; keep eating gluten until then."],
    ["Pregnancy test (serum hCG) positive.", "38-year-old on methotrexate for psoriasis.", CALL, "Methotrexate is teratogenic. Call today: stop it, start folic acid 5 mg, arrange urgent review."],
    ["Vitamin D 18 nmol/L.", "Housebound 85-year-old, frequent falls.", MON, "Severe deficiency. Start replacement next week; falls risk review."],
    ["Lead level 2.1 µmol/L.", "2-year-old who chews old window sills.", CALL, "Very high lead in a child. Call today to remove exposure and refer urgently."],
    ["Ammonia high.", "Known cirrhosis, more confused today, sleepy.", ED, "Hepatic encephalopathy. ED: lactulose, look for triggers (infection, bleeding)."],
    ["Urine drug screen positive for benzodiazepines.", "Patient who was given diazepam in ED last week.", MON, "Explained. Nothing to do."],
    ["Fasting glucose 6.4 mmol/L.", "40-year-old, overweight, well.", MON, "Impaired fasting glucose (prediabetes). Lifestyle conversation at a routine visit."],
    ["Cholesterol: LDL 6.8 mmol/L.", "30-year-old, father had a heart attack at 45.", MON, "Likely familial hypercholesterolaemia. Routine visit to start a statin and family testing."],
    ["Hb 168 g/L, haematocrit 0.52.", "55-year-old smoker, headaches.", CALL, "High red cell mass. Call to arrange JAK2 testing and review; ED if neurological symptoms."],
    ["Sodium 152 mmol/L.", "90-year-old in a nursing home, drowsy, not drinking.", ED, "Severe high sodium from dehydration with drowsiness. ED for careful fluids."],
    ["Bicarbonate 12, anion gap 24.", "19-year-old with type 1 diabetes, vomiting, sample from this morning.", ED, "Likely DKA. ED now: insulin and fluids."],
    ["Urine: protein 3+, blood 2+.", "8-year-old, puffy face, cola-coloured urine, BP 140/95.", ED, "Nephritic syndrome with high BP in a child. ED today."],
    ["Swab from a leg ulcer: MRSA.", "Well 70-year-old, ulcer healing, no spreading redness.", MON, "Colonisation, not infection. No antibiotics needed if healing."],
    ["Sputum: Mycobacterium tuberculosis on PCR.", "35-year-old with cough for 2 months, lives with young children.", CALL, "Call today: TB service, start treatment, contact tracing (especially the children). Not usually an ED problem."],
    ["Carboxyhaemoglobin 18%.", "34-year-old with headaches. Her partner and kids have them too. Gas heater on all week.", ED, "Carbon monoxide poisoning. ED for high-flow oxygen, and get the whole household out and checked tonight. Turn the heater off."],
    ["Blood film: fragmented red cells (schistocytes), platelets 22 × 10⁹/L.", "31-year-old, bruising, new confusion this afternoon.", ED, "Suspect TTP: a blood emergency treated with urgent plasma exchange. ED now. Don’t give platelets."],
    ["Blood culture: gram-negative diplococci.", "19-year-old seen this morning with fever and aches, sent home.", ED, "Likely meningococcus. Recall to ED immediately for IV antibiotics; close contacts need clearance antibiotics."],
    ["Malaria film: Plasmodium falciparum, 3% of red cells.", "26-year-old, back from Papua New Guinea 10 days ago, fevers.", ED, "Falciparum can turn severe within hours. ED now for IV artesunate assessment."],
    ["Ultrasound: no blood flow to the left testis.", "15-year-old, sudden testicular pain this afternoon.", ED, "Torsion. Surgery within about 6 hours saves the testis. ED now, nil by mouth."],
    ["CT KUB: 6 mm stone blocking the right ureter, swollen kidney.", "48-year-old, now shivering with a fever of 38.9 °C.", ED, "An infected, blocked kidney needs urgent drainage plus IV antibiotics. ED now."],
    ["ECG: type 1 Brugada pattern.", "29-year-old who fainted while resting yesterday. Brother died suddenly at 32.", ED, "Brugada with unexplained fainting and family sudden death risks fatal arrhythmia. ED and cardiology tonight. Treat any fever promptly."],
    ["Staging CT: large pulmonary embolism at the split of the pulmonary arteries.", "66-year-old having cancer staging, ‘a bit puffed’.", ED, "An incidental large PE still needs urgent anticoagulation and assessment of heart strain. ED now."],
    ["MRI spine: metastasis pressing on the spinal cord at T8.", "72-year-old with prostate cancer, legs weaker this week.", ED, "Spinal cord compression. Dexamethasone and urgent oncology or surgery decide whether he walks again. ED now."],
    ["Haemoglobin 58 g/L (was 131 last month).", "70-year-old on aspirin and ibuprofen, black stools for 3 days.", ED, "Upper GI bleed until proven otherwise. ED for transfusion and endoscopy. Stop the ibuprofen."],
    ["INR 3.0 (in range).", "82-year-old on warfarin who fell this morning, hit her head, now has a headache.", ED, "A head strike on an anticoagulant needs a CT head, even with an in-range INR. ED now."],
    ["Glucose 42 mmol/L, sodium 151, osmolality 345.", "79-year-old with type 2 diabetes, drowsy and not drinking.", ED, "Hyperosmolar hyperglycaemic state. ED for slow IV fluids and monitoring. It can be deadlier than DKA."],
    ["Blood culture: Listeria monocytogenes.", "29-year-old, 30 weeks pregnant, fever 2 days ago.", ED, "Listeria in pregnancy can harm the baby. ED for IV amoxicillin and fetal monitoring."],
    ["Chest X-ray: free air under the diaphragm.", "68-year-old with sudden severe tummy pain this morning.", ED, "A perforated bowel or ulcer. ED now, nil by mouth, surgical review."],
    ["Home ECG monitor: complete heart block, rate 34.", "84-year-old, dizzy and tired for a week.", ED, "Third-degree block with symptoms needs monitoring and usually a pacemaker. ED now."],
    ["Full blood count: haemoglobin 82, platelets 40, neutrophils 0.9.", "67-year-old, tired and bruising, no fever.", CALL, "All three cell lines are low. Call today for urgent haematology review this week. ED tonight if fever or bleeding."],
    ["Ultrasound: DVT in the left femoral vein.", "52-year-old, swollen calf after a long drive, not breathless.", CALL, "Call today and start a blood thinner (e.g. apixaban) tonight. ED if chest pain or breathlessness."],
    ["Serum hCG 48, then 52 two days later.", "28-year-old, 6 weeks since last period, no pain or bleeding.", CALL, "A flat hCG with no pregnancy seen means an ectopic is possible. Call today, refer to the early pregnancy unit, and ED if pain, bleeding or fainting."],
    ["Measles IgM positive.", "22-year-old with a rash, back from Bali, works in childcare.", CALL, "Call today and notify public health. Isolate until 4 days after the rash; contacts may need vaccine or immunoglobulin."],
    ["Skin biopsy: melanoma, 1.2 mm thick.", "58-year-old, mole removed last week.", CALL, "Call to explain and arrange wider excision and specialist review. Urgent, but not an emergency."],
    ["Ultrasound: new 3 cm liver lesion.", "64-year-old, bowel cancer treated 2 years ago.", CALL, "Possible metastasis. Call today, arrange CT and oncology review."],
    ["Hepatitis A IgM positive.", "31-year-old cook with jaundice, feels okay.", CALL, "Call today: public health notification, exclusion from food handling, vaccine for close contacts within 2 weeks."],
    ["INR 1.2.", "61-year-old on warfarin for a mechanical mitral valve.", CALL, "A low INR with a mechanical mitral valve risks clotting on the valve. Call today: start enoxaparin bridging and adjust warfarin."],
    ["Phenytoin level 110 µmol/L (target 40–80).", "45-year-old, slightly unsteady, no falls, no vomiting.", CALL, "Toxic level. Call today to withhold doses and recheck. ED if confused, falling or vomiting."],
    ["Echo: severe aortic stenosis (valve area 0.8 cm²).", "77-year-old breathless walking uphill, no fainting.", CALL, "Symptomatic severe AS needs prompt cardiology review for valve replacement. Call to arrange; avoid heavy exertion. ED if fainting or chest pain."],
    ["Strongyloides serology positive.", "50-year-old born in Vietnam, starting high-dose prednisolone on Monday.", CALL, "Steroids can trigger fatal hyperinfection. Call today: treat with ivermectin before the steroids start."],
    ["Potassium 5.9 mmol/L, not haemolysed.", "66-year-old on an ACE inhibitor, well, normal ECG.", CALL, "Call today: stop potassium-raising medicines and supplements, cut back high-potassium foods, repeat in 1–2 days."],
    ["Hepatitis C RNA positive (new).", "38-year-old, well, normal liver tests.", MON, "Curable with 8–12 weeks of tablets. Call next week to discuss treatment and testing contacts."],
    ["Faecal calprotectin 1,200 µg/g.", "24-year-old with loose stools for 6 weeks, no blood, eating well.", MON, "Suggests bowel inflammation such as Crohn’s. Refer to gastroenterology next week. Sooner if bleeding, weight loss or night symptoms."],
    ["Skin biopsy: basal cell carcinoma.", "70-year-old, small spot on the back.", MON, "Slow-growing. Plan excision in the coming weeks."],
    ["Thyroid ultrasound: 1.8 cm nodule, TI-RADS 5.", "44-year-old, normal thyroid tests.", MON, "Needs a fine needle biopsy, arranged next week. Not an emergency."],
    ["Trichomonas PCR positive.", "27-year-old with discharge.", MON, "Treat with metronidazole, plus partner treatment. Monday is fine."],
    ["Haemoglobin 92 g/L, ferritin 9.", "29-year-old, 28 weeks pregnant, tired.", MON, "Iron deficiency in pregnancy. Start iron or arrange an infusion next week."],
    ["Urine culture: E. coli.", "74-year-old with a long-term catheter, no fever or new symptoms.", MON, "Catheters are almost always colonised. No antibiotics without symptoms."],
    ["Lipoprotein(a) 250 nmol/L.", "45-year-old with a family history of early heart attacks.", MON, "A lifelong inherited risk. Tighten other risk factors (LDL, blood pressure, smoking) at the next visit."],
    ["Uric acid 0.52 mmol/L.", "50-year-old, no gout ever.", MON, "High urate without gout or kidney stones usually doesn’t need medicine."],
    ["ANA positive 1:160, speckled.", "36-year-old, well, tested for tiredness.", MON, "A low-titre positive ANA is common in healthy people. Only follow up if symptoms of autoimmune disease."],
    ["Vitamin B12 180 pmol/L (borderline), active B12 normal.", "55-year-old, no nerve symptoms.", MON, "Normal active B12 makes true deficiency unlikely. Recheck in a few months."],
    ["Chest X-ray: old healed rib fractures.", "60-year-old, no history of injury mentioned.", MON, "Worth asking about falls, alcohol and bone health at the next visit, and screening for safety at home."],
    ["MRI knee: degenerative tear of the medial meniscus.", "58-year-old with knee aches, no locking.", MON, "Common with age. Physio and exercise work as well as keyhole surgery."],
    ["CT chest: 4 mm lung nodule.", "45-year-old non-smoker.", MON, "Tiny nodules in low-risk people usually need no follow-up scan."],
    ["Ultrasound: simple 3 cm kidney cyst.", "62-year-old, scanned for back pain.", MON, "Simple cysts are harmless and need no follow-up."],
    ["Ultrasound: fatty liver.", "48-year-old, ALT mildly raised.", MON, "Check a fibrosis score (FIB-4), weight, diabetes and alcohol at the next visit."],
    // 9 Dec 2026 (owner): 150 more results. The bank of 160 gave 32 days at five a day, so it would have come
    // round again on 10 January. 310 results is 62 days. The deal stays even: 50 ED, 50 call, 50 Monday.
    ["Blood film: blasts with Auer rods.", "61-year-old sent for bloods after two weeks of bruising and fatigue.", ED, "Auer rods mean acute myeloid leukaemia. This is a same-day haematology admission, not a Monday referral. Ring the haematology registrar and send her in."],
    ["Troponin 95 ng/L, repeat 310 ng/L.", "67-year-old with two days of exertional chest heaviness. Comfortable now.", ED, "A rising troponin is an acute coronary syndrome whatever he feels like at this minute. ED tonight for antiplatelets, anticoagulation and a cardiology bed."],
    ["Potassium 7.4 mmol/L. Nurse reports a wide QRS on the practice ECG.", "78-year-old on ramipril and spironolactone, unwell with diarrhoea.", ED, "Potassium this high with ECG changes is minutes-to-hours dangerous. Call an ambulance, give calcium if you have it, and do not let him drive himself."],
    ["Sodium 112 mmol/L.", "74-year-old, increasingly drowsy over three days. On sertraline and a thiazide.", ED, "Profound hyponatraemia with drowsiness is a seizure risk. Correction has to be slow and monitored, which means hospital, not home."],
    ["Blood culture: Candida species.", "58-year-old with a long-term central line, low-grade fevers.", ED, "Candidaemia carries high mortality and seeds the eyes and heart valves. The line usually has to come out. Admit tonight."],
    ["CT head: subarachnoid blood.", "44-year-old scanned after a sudden severe headache three days ago. Feels better now.", ED, "Feeling better after a subarachnoid haemorrhage means nothing; rebleeding is the risk. Straight to a neurosurgical centre, do not send home to wait."],
    ["Ultrasound: free fluid in the pelvis, no intrauterine pregnancy, hCG 3,400.", "29-year-old with six weeks of amenorrhoea and one-sided pain.", ED, "Free fluid with that hCG and an empty uterus is a ruptured ectopic until proven otherwise. Ambulance to ED, nil by mouth."],
    ["Platelets 6 × 10⁹/L.", "35-year-old with bleeding gums and a petechial rash on the shins.", ED, "Single-figure platelets with mucosal bleeding risks intracranial haemorrhage. ED tonight for haematology and treatment."],
    ["ALT 3,200 U/L, INR 2.4, bilirubin 90.", "24-year-old, unwell for a week, now nauseated and vague.", ED, "A raised INR with that ALT means the liver is failing, not just inflamed. Any confusion makes it acute liver failure. Transfer to a liver unit tonight."],
    ["Ammonia 180 µmol/L.", "62-year-old with cirrhosis. Daughter says he has been muddled since yesterday.", ED, "Encephalopathy with that ammonia needs admission: find the precipitant (bleed, infection, constipation, diuretics) and treat it."],
    ["Salicylate 680 mg/L.", "19-year-old, took tablets last night, now with ringing ears and fast breathing.", ED, "Severe salicylate poisoning. Needs alkalinisation and often dialysis. Ambulance now; the hyperventilation is compensating and will not last."],
    ["Digoxin 5.1 nmol/L.", "82-year-old vomiting for two days. Pulse 38 and irregular.", ED, "Digoxin toxicity with bradycardia and vomiting needs monitoring and often digoxin-specific antibody. ED tonight."],
    ["Carbamazepine 92 µmol/L (target 20–50).", "47-year-old, unsteady and seeing double since a dose increase.", ED, "Toxic level with neurological signs. He needs observation and possibly charcoal or dialysis. Not a phone-call problem."],
    ["Clozapine patient: neutrophils 0.1 × 10⁹/L, temperature 38.6.", "38-year-old on clozapine, feels shivery.", ED, "Clozapine-induced agranulocytosis with fever is a medical emergency. Stop clozapine, ambulance to ED for IV antibiotics within the hour."],
    ["CK 48,000 U/L, creatinine 210 µmol/L.", "26-year-old after a first gym session, dark urine since.", ED, "Rhabdomyolysis with acute kidney injury. Needs aggressive IV fluids and monitoring of potassium. ED tonight."],
    ["Chest X-ray: widened mediastinum.", "59-year-old with sudden tearing chest pain radiating to the back.", ED, "That history with that film is aortic dissection until excluded. Ambulance with pre-alert; do not arrange an outpatient CT."],
    ["CT abdomen: perforated sigmoid diverticulitis with free gas.", "66-year-old with two days of left iliac fossa pain, now feverish.", ED, "Free gas means perforation. Nil by mouth, IV antibiotics, surgical admission tonight."],
    ["ECG from a pharmacy check: ST elevation in V2 to V4.", "55-year-old who went in for a blood pressure check and mentioned indigestion.", ED, "Anterior ST elevation is a STEMI whatever he calls the symptom. Ambulance with pre-alert for primary PCI. Time is muscle."],
    ["Echo: large pericardial effusion with diastolic collapse of the right ventricle.", "48-year-old, breathless, blood pressure 95/70.", ED, "That is tamponade. She needs pericardiocentesis, not an outpatient cardiology slot. Ambulance now."],
    ["CT: 6.5 cm abdominal aortic aneurysm with surrounding stranding.", "73-year-old who has had vague back pain for a day.", ED, "Stranding around an aneurysm suggests it is leaking. Vascular surgery tonight, ambulance, no oral intake."],
    ["MRI lumbar spine: cauda equina compression at L4/5.", "41-year-old with back pain, numb inner thighs and poor urinary stream.", ED, "Cauda equina syndrome is a surgical emergency measured in hours. Ring the on-call spinal unit and send her in now."],
    ["Dengue NS1 positive, platelets 42 × 10⁹/L.", "31-year-old back from Bali, now with gum bleeding.", ED, "Dengue with falling platelets and bleeding is entering the critical phase. Admit for fluid monitoring; avoid NSAIDs and aspirin."],
    ["Meningococcal PCR positive on blood.", "20-year-old seen yesterday with fever and a headache, sent home.", ED, "Meningococcal disease kills within hours. Recall by ambulance, give benzylpenicillin before transfer if you have it, and notify public health tonight."],
    ["Potassium 6.2 mmol/L.", "64-year-old on haemodialysis who missed Friday's session.", ED, "Missed dialysis with hyperkalaemia needs dialysis, not dietary advice. Ring the renal unit and send him in."],
    ["Osmolar gap 38, bicarbonate 8.", "52-year-old found drowsy; an empty bottle of radiator fluid beside him.", ED, "An osmolar gap with a metabolic acidosis is toxic alcohol poisoning until disproven. Ambulance; he needs an antidote and probably dialysis."],
    ["Bilirubin 395 µmol/L.", "Four-day-old baby, breastfeeding poorly, jaundiced to the thighs.", ED, "Bilirubin at that level in a newborn risks kernicterus. Straight to the children's ED for phototherapy and possible exchange transfusion."],
    ["Sodium 153 mmol/L. Weight down 14% from birth.", "Six-day-old, first baby, feeding every two hours but unsettled.", ED, "Hypernatraemic dehydration from feeding difficulty. Needs careful rehydration in hospital; correcting it too fast causes cerebral oedema."],
    ["Glucose 2.1 mmol/L.", "Three-year-old, off food with a viral illness, now floppy.", ED, "Hypoglycaemia in a small child needs glucose and a cause found. Ambulance, and give something sugary while you wait if he can swallow."],
    ["White cells 64 × 10⁹/L with blasts. Platelets 28.", "Six-year-old with leg pains and bruises for a fortnight.", ED, "Childhood leukaemia. Paediatric oncology tonight, with care about tumour lysis and infection on the way."],
    ["Platelets 68 × 10⁹/L, ALT 190, urate high.", "33-year-old at 34 weeks, upper abdominal pain, BP 162/105.", ED, "That is HELLP. Obstetric emergency: ambulance to the birthing unit, not the GP couch. Delivery is the treatment."],
    ["Urine protein 3+ and BP 168/112.", "29-year-old at 33 weeks with a headache and flashing lights.", ED, "Pre-eclampsia with neurological symptoms. Magnesium and delivery planning are hospital jobs. Ambulance to the maternity unit now."],
    ["Carboxyhaemoglobin 31%.", "Family of four with headaches and nausea; an unflued gas heater at home.", ED, "Severe carbon monoxide poisoning. All of them need high-flow oxygen and assessment, and the house needs the gas supply shut off tonight."],
    ["Tacrolimus 28 µg/L (target 5–8), creatinine 240.", "49-year-old kidney transplant recipient, recently given a course of clarithromycin.", ED, "Calcineurin inhibitor toxicity from a CYP3A4 inhibitor. Transplant unit tonight; the graft is at risk."],
    ["Haemoglobin 55 g/L.", "22-year-old with sickle cell disease, pale and breathless, abdomen tender.", ED, "Could be splenic sequestration or an aplastic crisis. Either way, urgent transfusion and haematology input. Ambulance."],
    ["Sputum smear: acid-fast bacilli seen.", "40-year-old coughing blood for three weeks, living in a shared hostel.", ED, "Smear-positive TB with haemoptysis needs isolation, treatment and contact tracing. Arrange admission and notify public health tonight."],
    ["Free T4 very high, TSH undetectable.", "56-year-old with fever 38.9, AF at 150 and agitation.", ED, "That is thyroid storm. Mortality is high without treatment. Ambulance to ED for beta blockade, thionamide and supportive care."],
    ["Sodium 119, potassium 6.4, glucose 3.0, 9am cortisol 28 nmol/L.", "37-year-old with months of fatigue, now vomiting and faint on standing.", ED, "Addisonian crisis. Needs IV hydrocortisone and saline immediately. Give hydrocortisone before transfer if you have it."],
    ["Lactate 6.4 mmol/L, CRP 240.", "70-year-old sent for bloods this morning with a cough. Now confused by phone.", ED, "A raised lactate with confusion and infection is sepsis. Ambulance with a sepsis pre-alert."],
    ["Venous gas: pH 7.11, bicarbonate 7, glucose 26.", "23-year-old with type 1 diabetes who stopped her pump yesterday.", ED, "Diabetic ketoacidosis with a severe acidosis. ED for fluids and an insulin infusion. Do not try to manage this at home."],
    ["Full blood count: haemoglobin 68, white cells 1.2, platelets 18.", "54-year-old who has been taking her weekly methotrexate daily by mistake.", ED, "Methotrexate toxicity causing pancytopenia. Stop the drug, admit tonight for folinic acid rescue and supportive care."],
    ["Theophylline 190 µmol/L.", "68-year-old with COPD, vomiting, heart rate 140 and jittery.", ED, "Theophylline toxicity causes arrhythmias and seizures. ED for monitoring; levels can rise further after absorption."],
    ["CT head: acute middle cerebral artery infarct.", "72-year-old whose speech went odd two hours ago and has nearly recovered.", ED, "Within the thrombolysis window, and a near-recovery can still deteriorate. Stroke unit by ambulance now, with a pre-alert."],
    ["Blood culture: Streptococcus gallolyticus (bovis).", "69-year-old with a few weeks of night sweats.", ED, "Bacteraemia needs admission and an echo for endocarditis. It also means a colonoscopy later: this organism travels with bowel cancer."],
    ["Paracetamol 190 mg/L at 8 hours.", "17-year-old who took tablets last night and told nobody until now.", ED, "Well above the treatment line. Start acetylcysteine and send her in; also assess the overdose itself, not only the bloods."],
    ["Ultrasound: no flow in the right testis.", "15-year-old with three hours of severe scrotal pain and vomiting.", ED, "Testicular torsion. The window to save the testis is about six hours. Ring the on-call urologist and send him now, nil by mouth."],
    ["Blood film: schistocytes, platelets 14, creatinine 320.", "45-year-old with bruising and dark urine for three days.", ED, "Thrombotic microangiopathy. Needs urgent haematology and often plasma exchange. Admit tonight; this deteriorates fast."],
    ["INR 7.8. Passing black stools since yesterday.", "79-year-old on warfarin and recently started on an antibiotic.", ED, "Over-anticoagulation with a gastrointestinal bleed. Ambulance, reversal with prothrombin complex, and endoscopy."],
    ["Chest X-ray: large right pneumothorax with the trachea pushed left.", "25-year-old, tall and thin, sudden breathlessness this afternoon.", ED, "Mediastinal shift means tension. Ambulance with a pre-alert; this needs decompression, not an outpatient clinic."],
    ["CT: pulmonary embolism with right heart strain.", "61-year-old with a swollen calf and breathlessness on the stairs.", ED, "Right heart strain marks a submassive PE. Admit tonight for anticoagulation and monitoring, not a community clinic."],
    ["Serum calcium 3.95 mmol/L (corrected).", "68-year-old with known myeloma, drowsy and vomiting.", ED, "Hypercalcaemic crisis. IV fluids and bisphosphonate in hospital tonight; at that level the kidneys and heart are both at risk."],
    ["INR 5.6, no bleeding.", "77-year-old on warfarin for AF, otherwise well.", CALL, "Above 4.5 without bleeding: withhold warfarin, consider a small oral dose of vitamin K, recheck tomorrow. A phone call tonight, not a trip to ED."],
    ["INR 1.1.", "63-year-old with a mechanical mitral valve.", CALL, "Subtherapeutic with a mechanical valve is a clot risk. Ring tonight, bridge with low molecular weight heparin and arrange daily INRs."],
    ["Potassium 3.0 mmol/L.", "70-year-old on indapamide, feels fine.", CALL, "Low enough to matter on a diuretic, especially if also on digoxin. Phone tonight: replace potassium, review the diuretic, recheck in a few days."],
    ["Sodium 129 mmol/L (was 138 three weeks ago).", "74-year-old started on sertraline last month. No symptoms.", CALL, "SSRI-induced hyponatraemia, falling but asymptomatic. Call tonight to stop the drug and recheck in two days. Warn about confusion or a fall."],
    ["Urine culture: ESBL-producing E. coli, resistant to the prescribed antibiotic.", "68-year-old treated for a urinary infection two days ago, improving.", CALL, "She is getting better despite the sensitivities, but it is worth a call to check she really is, and to have a plan if she is not. Arrange a review."],
    ["Chlamydia PCR positive on a self-collected swab.", "26-year-old at 14 weeks of pregnancy.", CALL, "Needs treating in pregnancy with azithromycin, and partner notification. Ring tonight so treatment starts tomorrow, not next week."],
    ["Syphilis RPR 1:64, treponemal test positive.", "30-year-old at 20 weeks.", CALL, "Congenital syphilis is preventable and the treatment window matters. Contact the maternity and sexual health teams tonight."],
    ["Pertussis PCR positive on a nasopharyngeal swab.", "8-year-old with a three-week cough. A two-week-old baby at home.", CALL, "The child is a modest problem; the newborn is the urgent one. Call tonight to arrange prophylaxis for the household and notify public health."],
    ["Lithium 1.5 mmol/L.", "58-year-old, no tremor, no diarrhoea, feels normal.", CALL, "Above range without symptoms. Phone tonight: hold the next dose, push fluids, recheck in the morning, and ask what changed (dehydration, an NSAID, a new ACE inhibitor)."],
    ["Clozapine patient: neutrophils 1.3 × 10⁹/L, no fever.", "42-year-old on clozapine for eight years.", CALL, "In the amber range. Ring tonight, follow the monitoring protocol, arrange a repeat count tomorrow and tell him to go to ED with any fever."],
    ["TSH 0.02 mU/L, free T4 high.", "64-year-old on amiodarone for a year. No symptoms yet.", CALL, "Amiodarone-induced thyrotoxicosis can be slow then sudden. Call tonight, arrange endocrine advice and a review this week rather than leaving it."],
    ["HbA1c 13.8%, glucose 24 mmol/L, ketones 0.5.", "44-year-old with three months of thirst and 8 kg of weight loss.", CALL, "Markedly uncontrolled but not ketoacidotic. Phone tonight, start treatment and arrange same-week diabetes review. Tell him to go to ED if he vomits."],
    ["eGFR 27 mL/min (was 62 four months ago).", "71-year-old on an ACE inhibitor and a recently added diuretic, feels well.", CALL, "A big fall without symptoms. Ring tonight: hold the nephrotoxics, push fluids, recheck in 48 hours and arrange renal advice."],
    ["Potassium 5.9 mmol/L, not haemolysed. Creatinine stable.", "66-year-old on perindopril and spironolactone, no symptoms.", CALL, "Not quite ED without ECG changes, but it needs acting on tonight: stop the spironolactone, dietary advice, repeat tomorrow."],
    ["Ferritin 2,100 µg/L, transferrin saturation 68%.", "52-year-old with joint aches and fatigue.", CALL, "That pattern suggests haemochromatosis with a high iron burden. Not an emergency, but ring tonight to arrange genetic testing and liver assessment promptly."],
    ["Haemoglobin 94 g/L.", "31-year-old at 36 weeks of pregnancy.", CALL, "Anaemia this close to delivery changes the birth plan. Call tonight so iron (possibly intravenous) is started and the maternity team knows."],
    ["Bile acids 62 µmol/L.", "34-year-old at 33 weeks with relentless itching, worse at night.", CALL, "Obstetric cholestasis carries a stillbirth risk and changes the timing of delivery. Ring the maternity unit tonight."],
    ["Serum hCG 1,900, then 2,100 two days later. Ultrasound: nothing seen.", "27-year-old with light bleeding and no pain.", CALL, "A plateauing hCG with an empty uterus is a pregnancy of unknown location. Needs early pregnancy unit follow-up, and clear safety-netting tonight about pain or faintness."],
    ["CT chest: 9 mm spiculated nodule in the left upper lobe.", "63-year-old smoker, scanned after a cough.", CALL, "Spiculated and that size in a smoker needs a respiratory referral and probably a PET, not a wait-and-see letter. Call tonight and get the referral moving."],
    ["Mammogram: BI-RADS 4 lesion, 1.4 cm.", "54-year-old who found a lump herself.", CALL, "She knows something was found. Ring tonight rather than leaving her to a letter, and book the breast clinic."],
    ["PSA 16 ng/mL, normal examination.", "61-year-old with no urinary symptoms.", CALL, "High enough to need urology, not a repeat in six months. Call tonight, arrange MRI and referral."],
    ["CA-125 96 U/mL.", "57-year-old with three months of bloating.", CALL, "Bloating plus a raised CA-125 after menopause is an ovarian cancer pathway until excluded. Phone tonight and refer this week."],
    ["Skin biopsy: squamous cell carcinoma, incompletely excised, on the ear.", "70-year-old outdoor worker.", CALL, "Incomplete excision on the ear needs definitive surgery, and the ear is a higher-risk site. Ring tonight and refer."],
    ["Colonoscopy histology: high-grade dysplasia in a removed polyp.", "59-year-old, bowel screening.", CALL, "Not cancer, but it changes the surveillance interval and sometimes needs further surgery. Call tonight and get gastroenterology to plan it."],
    ["Urine ACR 140 mg/mmol, eGFR 38.", "57-year-old with diabetes, no symptoms.", CALL, "Heavy proteinuria with reduced function. Phone tonight to start or maximise an ACE inhibitor and an SGLT2 inhibitor, and refer to renal."],
    ["Urine microscopy: red cell casts. Creatinine 180.", "38-year-old with ankle swelling and frothy urine.", CALL, "Red cell casts mean glomerulonephritis. That needs a nephrologist within days, not weeks. Ring tonight and refer."],
    ["ANCA positive (PR3), creatinine rising.", "61-year-old with a few months of sinus symptoms and now haemoptysis.", CALL, "Possible ANCA-associated vasculitis, which can destroy kidneys in weeks. Call tonight; this needs urgent rheumatology or renal review."],
    ["Hepatitis C RNA positive.", "29-year-old at 12 weeks of pregnancy.", CALL, "Needs specialist input, and the baby needs follow-up testing. Phone tonight so the maternity team can plan, and be careful how you break it."],
    ["Tacrolimus 2.0 µg/L (target 5–8).", "44-year-old kidney transplant recipient who ran out of tablets for four days.", CALL, "Subtherapeutic levels risk rejection. Ring tonight, restart the correct dose and tell the transplant unit so they can arrange review."],
    ["QTc 510 ms (was 430).", "66-year-old started on citalopram and a macrolide this week.", CALL, "A long QT with two culprit drugs risks torsades. Phone tonight: stop the offenders, check potassium and magnesium, repeat the ECG."],
    ["Prolactin 4,400 mU/L.", "34-year-old with headaches and, she now mentions, bumping into door frames.", CALL, "That prolactin plus a possible visual field defect suggests a macroprolactinoma pressing on the chiasm. Ring tonight and arrange urgent MRI and endocrine review."],
    ["Strongyloides serology positive (ordered before immunosuppression).", "52-year-old due to start high-dose prednisolone on Monday.", CALL, "Steroids can turn this into disseminated hyperinfection, which kills. Call tonight and delay the steroid until ivermectin is arranged."],
    ["Varicella IgG negative.", "30-year-old at 16 weeks whose nephew developed chickenpox two days ago.", CALL, "Non-immune and exposed in pregnancy: varicella immunoglobulin works best within 96 hours. Phone tonight, not Monday."],
    ["Thyroid function: TSH 0.04, free T4 upper normal.", "28-year-old at 9 weeks with vomiting.", CALL, "Often gestational thyrotoxicosis from hCG rather than Graves', but it needs sorting out now. Call tonight and arrange maternity and endocrine review."],
    ["Newborn screening: abnormal result, repeat requested.", "Nine-day-old, feeding well.", CALL, "The parents will have been contacted and will be frightened. Ring tonight, explain what a repeat does and does not mean, and make sure the sample happens tomorrow."],
    ["Group A streptococcus from a wound swab, patient febrile.", "48-year-old with a red, painful leg after gardening.", CALL, "Invasive group A strep can progress quickly. Call tonight, review in person, and tell her to go to ED if the pain outruns the appearance."],
    ["Hepatitis B surface antigen positive on antenatal screening.", "35-year-old at 11 weeks of pregnancy.", CALL, "Perinatal transmission is preventable with birth-dose vaccine and immunoglobulin, and sometimes antivirals. Phone tonight so the plan is in the notes."],
    ["HIV viral load 4,200 copies/mL (previously undetectable).", "41-year-old on treatment for six years.", CALL, "A rebound means adherence problems or resistance, and transmission risk. Ring tonight, ask gently about missed doses and contact the HIV service."],
    ["Warfarin INR 4.9.", "71-year-old started on trimethoprim three days ago for a urinary infection.", CALL, "A classic interaction. Call tonight: hold warfarin, change the antibiotic if you can, recheck in 24 to 48 hours."],
    ["Methotrexate monitoring: MCV 109, platelets 92.", "63-year-old on weekly methotrexate for rheumatoid arthritis.", CALL, "Early marrow suppression. Phone tonight, hold the next dose, check folate is being taken and arrange repeat bloods this week."],
    ["Blood culture: Staphylococcus epidermidis in 1 of 4 bottles.", "55-year-old with a prosthetic hip and a week of malaise.", CALL, "Usually a contaminant, but not with a prosthesis in place. Ring tonight, arrange repeat cultures before any antibiotic and discuss with the orthopaedic team."],
    ["Faecal occult blood positive. Haemoglobin 101 g/L, ferritin 8.", "62-year-old, no symptoms.", CALL, "Positive screening with iron-deficiency anaemia is a different animal from a positive test alone. Call tonight and refer on the two-week pathway."],
    ["Thyroid ultrasound: 2.2 cm nodule, TI-RADS 4.", "47-year-old who noticed a lump while shaving.", CALL, "Needs a fine-needle aspirate, not a repeat scan in a year. Ring tonight so the biopsy is booked this week."],
    ["Vitamin B12 95 pmol/L with hypersegmented neutrophils.", "68-year-old vegan with new pins and needles in the feet.", CALL, "Neurological signs make this urgent: the damage can become permanent. Call tonight and start intramuscular B12 this week, before folate."],
    ["Sodium 128 mmol/L with urine sodium 60 and low osmolality.", "70-year-old with a new cough and weight loss.", CALL, "SIADH, and that history raises small-cell lung cancer. Ring tonight: fluid restriction, chest imaging and a prompt referral."],
    ["Rubella IgG negative.", "28-year-old, two days postpartum.", CALL, "Not urgent for her, but she needs MMR before discharge or at the postnatal check, and no pregnancy for a month afterwards. Phone tonight so it is not missed."],
    ["Measles IgG negative.", "6-year-old whose classmate was diagnosed with measles yesterday.", CALL, "Post-exposure vaccine works within 72 hours. Call tonight so it happens tomorrow, and check the rest of the household."],
    ["Anti-D not yet given. Blood group O negative.", "25-year-old at 11 weeks with light bleeding yesterday.", CALL, "Anti-D after a sensitising event should be within 72 hours. Ring tonight and arrange it at the early pregnancy unit tomorrow."],
    ["Glucose 23 mmol/L, ketones 0.4, bicarbonate normal.", "61-year-old on an SGLT2 inhibitor, newly unwell with a chest infection.", CALL, "Not acidotic now, but SGLT2 inhibitors can cause euglycaemic ketoacidosis during illness. Phone tonight: hold the drug while unwell and give clear ED rules."],
    ["Sodium 131, potassium 2.9, bicarbonate 34.", "48-year-old who has been drinking a litre of liquorice tea a day for a month.", CALL, "A mineralocorticoid picture from glycyrrhizin. Call tonight: stop the tea, replace potassium, recheck this week and check the blood pressure."],
    ["Total cholesterol 6.1 mmol/L, LDL 3.9.", "49-year-old, no cardiovascular disease, blood pressure normal.", MON, "Worth a risk calculation and a conversation, neither of which improves by happening on a Friday night. Book a routine appointment."],
    ["Triglycerides 3.2 mmol/L on a non-fasting sample.", "45-year-old who had fish and chips two hours before the blood test.", MON, "Mildly raised and not fasted. Repeat fasting at a routine visit. Nothing about this evening changes it."],
    ["HbA1c 5.9%.", "52-year-old with a family history of diabetes.", MON, "Normal, just at the top end. Discuss lifestyle and a repeat in a year at a routine review."],
    ["TSH 5.6 mU/L, free T4 normal. Thyroid antibodies negative.", "58-year-old, no symptoms.", MON, "Subclinical hypothyroidism. Repeat in six to eight weeks; most mild elevations settle on their own. Not a weekend matter."],
    ["ALT 47 U/L.", "46-year-old with fatty liver on a scan last year.", MON, "Mildly raised and expected with fatty liver. Review risk factors and recheck at a routine appointment."],
    ["GGT 102 U/L, ALT and ALP normal.", "54-year-old who drinks most nights.", MON, "An isolated GGT is usually alcohol or an enzyme inducer. A conversation worth having properly, in daylight, with time."],
    ["Ferritin 340 µg/L, transferrin saturation 38%.", "50-year-old with no symptoms.", MON, "Ferritin is an acute phase reactant and the saturation is normal. Repeat at a routine visit; no action tonight."],
    ["Vitamin B12 215 pmol/L, no symptoms.", "61-year-old on metformin.", MON, "Borderline, and metformin lowers B12 over years. Check active B12 or methylmalonic acid at the next routine visit."],
    ["Folate 6.8 nmol/L (borderline low).", "33-year-old with a limited diet, full blood count normal.", MON, "Borderline folate with a normal blood count. Diet advice and a supplement at a routine review."],
    ["Vitamin D 54 nmol/L.", "39-year-old who asked for the test after reading about it.", MON, "That is sufficient. No action needed; a routine appointment is more than enough to say so."],
    ["Corrected calcium 2.58 mmol/L.", "57-year-old, no symptoms. PTH not yet done.", MON, "Marginally raised. Repeat with PTH at a routine visit. Hypercalcaemia matters above about 3.0, or with symptoms."],
    ["Magnesium 0.73 mmol/L.", "62-year-old on a proton pump inhibitor.", MON, "Just below range and asymptomatic. Worth knowing on long-term PPIs, worth acting on next week."],
    ["Urate 0.49 mmol/L.", "44-year-old with no history of gout.", MON, "Asymptomatic hyperuricaemia is not treated. Mention it at a routine review alongside alcohol, weight and diuretics."],
    ["ESR 30 mm/h, CRP normal.", "81-year-old with no symptoms.", MON, "ESR rises with age and the CRP is normal. Without symptoms of giant cell arteritis or polymyalgia, this is a routine recheck."],
    ["CRP 9 mg/L.", "35-year-old a week after a cold.", MON, "Trivially raised after a viral illness. Nothing to do tonight, and probably nothing to do at all."],
    ["ANA positive 1:80, homogeneous.", "29-year-old tested because of tiredness. No rash, no joint swelling.", MON, "Around one in five healthy adults has a low-titre ANA. Without clinical features this needs a conversation, not a rheumatologist."],
    ["Rheumatoid factor weakly positive.", "60-year-old with no joint swelling, tested for aches.", MON, "Weakly positive rheumatoid factor without synovitis means very little. Discuss at a routine visit and examine the joints properly."],
    ["Platelets 455 × 10⁹/L.", "41-year-old recovering from pneumonia a fortnight ago.", MON, "Reactive thrombocytosis after infection. Repeat in six weeks at a routine appointment."],
    ["Lymphocytes 4.6 × 10⁹/L.", "38-year-old two weeks after glandular fever.", MON, "Reactive lymphocytosis post-viral. Repeat in a couple of months; nothing to do tonight."],
    ["Eosinophils 0.8 × 10⁹/L.", "27-year-old with hay fever and eczema.", MON, "Mild eosinophilia fits the atopy. Worth a travel and medication history at a routine visit, not now."],
    ["MCV 102 fL, haemoglobin normal.", "53-year-old who drinks daily.", MON, "Macrocytosis without anaemia, most likely alcohol. Check B12, folate and thyroid at a routine appointment, and have the drinking conversation."],
    ["Haemoglobin 133 g/L (male range 135–175).", "68-year-old, feels well, no bleeding.", MON, "A whisker below range and he feels fine. Repeat at a routine visit with iron studies if it falls further."],
    ["White cells 3.3 × 10⁹/L, neutrophils 1.7, unchanged for five years.", "36-year-old of West African background.", MON, "Benign ethnic neutropenia. Stable for years and clinically irrelevant. No action, and no more repeat counts."],
    ["INR 2.5.", "74-year-old on warfarin for AF, target 2.0 to 3.0.", MON, "In range. Someone has sent you a normal result. Routine recall interval."],
    ["eGFR 56 mL/min, unchanged for three years.", "83-year-old on no nephrotoxic drugs.", MON, "Stable mild reduction in an 83-year-old is close to expected. Annual monitoring; nothing tonight."],
    ["Urine ACR 2.4 mg/mmol.", "55-year-old with diabetes.", MON, "Normal. File it, and recall in a year."],
    ["Urine dipstick: leucocytes positive, nitrites negative. Culture: no significant growth.", "67-year-old, no urinary symptoms.", MON, "Sterile pyuria without symptoms. Do not treat. Worth a routine look at the broader picture if it persists."],
    ["Urine culture: E. coli 10⁸, no symptoms.", "79-year-old nursing home resident, well, sent 'routinely'.", MON, "Asymptomatic bacteriuria. Treating it does not help and breeds resistance. The real lesson is not to send the sample."],
    ["PSA 2.3 ng/mL.", "66-year-old with mild nocturia.", MON, "Within the expected range for his age. Routine review of the urinary symptoms; nothing urgent in the number."],
    ["Chest X-ray: hyperinflated lung fields.", "70-year-old with known COPD, stable.", MON, "Describes the COPD you already know about. Routine, and useful mainly as a baseline."],
    ["Chest X-ray: calcified granuloma, 6 mm, right mid zone.", "48-year-old born overseas, no symptoms.", MON, "Calcification means old and healed. No follow-up imaging needed. Reassure at a routine appointment."],
    ["CT abdomen: 1.4 cm adrenal nodule with imaging features of an adenoma.", "59-year-old scanned for abdominal pain.", MON, "A small adenoma. Needs hormonal screening at a routine visit, not a Friday night phone call."],
    ["Pelvic ultrasound: simple 3.2 cm ovarian cyst.", "31-year-old with occasional pelvic discomfort.", MON, "Simple cysts under 5 cm before menopause usually resolve. Repeat scan in three months; routine."],
    ["Pelvic ultrasound: 4 cm intramural fibroid.", "42-year-old with normal periods.", MON, "Incidental and asymptomatic. No action beyond saying so at a routine appointment."],
    ["Thyroid ultrasound: 7 mm nodule, TI-RADS 2.", "45-year-old scanned for neck discomfort.", MON, "Benign appearance and too small to biopsy. No follow-up imaging. Reassure routinely."],
    ["MRI lumbar spine: disc bulge at L4/5, no nerve compression.", "39-year-old with six weeks of back pain, no red flags.", MON, "The scan matches a lot of pain-free people the same age. Routine review, and the treatment is movement, not the report."],
    ["X-ray knee: moderate joint space narrowing and osteophytes.", "64-year-old with a year of knee pain.", MON, "Osteoarthritis, as expected. Routine appointment for exercise, weight and analgesia. The image changes nothing tonight."],
    ["X-ray hand: osteoarthritis at the base of the thumb.", "58-year-old seamstress with a painful grip.", MON, "First carpometacarpal osteoarthritis. A splint and hand therapy, arranged routinely."],
    ["DEXA: T-score −1.6 at the hip.", "62-year-old postmenopausal woman.", MON, "Osteopenia, not osteoporosis. Calcium, vitamin D, resistance exercise and a fracture risk calculation at a routine visit."],
    ["Echo: mild mitral regurgitation, normal ventricular function.", "57-year-old scanned after a murmur was heard.", MON, "Mild and asymptomatic. Routine review with a repeat echo in a few years."],
    ["ECG: sinus bradycardia, rate 49.", "24-year-old triathlete, entirely well.", MON, "Physiological in a trained athlete. No action, and no cardiology referral."],
    ["ECG: first-degree AV block, PR 230 ms.", "66-year-old, no symptoms.", MON, "Isolated first-degree block needs no treatment. Mention it routinely and review the AV-nodal drugs at leisure."],
    ["Holter: 480 ventricular ectopics in 24 hours (under 1% of beats).", "50-year-old aware of occasional thumps.", MON, "A low ectopic burden with no structural disease. Reassure, reduce the caffeine, routine follow-up."],
    ["Spirometry: FEV1/FVC 0.68, 14% reversibility.", "34-year-old with a cough at night.", MON, "Suggests asthma. Starting an inhaled steroid is a weekday job with education and technique checks."],
    ["Sleep study: apnoea–hypopnoea index 7 per hour.", "46-year-old whose partner complains of snoring.", MON, "Mild sleep apnoea. Weight, alcohol and sleep position first. Routine review."],
    ["Coeliac serology negative.", "29-year-old who has been gluten-free for six months.", MON, "The test is unreliable off gluten, so this neither confirms nor excludes anything. Needs a proper plan at a routine visit."],
    ["Helicobacter pylori breath test positive.", "37-year-old with indigestion, no alarm features.", MON, "Needs eradication, prescribed properly with an explanation of the triple therapy. Monday's job."],
    ["Stool: Blastocystis hominis.", "32-year-old with mild intermittent bloating.", MON, "Commonly found in people with no symptoms and treatment rarely helps. Discuss routinely rather than reaching for an antibiotic."],
    ["Wound swab: mixed skin flora.", "55-year-old with a healing surgical wound, no redness.", MON, "Colonisation, not infection. No antibiotic, no call. File it."],
    ["Semen analysis: 12 million/mL, 28% motility.", "34-year-old after a year of trying.", MON, "Abnormal and important, but the conversation needs both partners and time. Book a proper appointment, not a Friday phone call."],
  ];
  // 9 Dec 2026 (owner): ?date= plays an earlier day, the same way the daily games do, so the Labs panel can offer
  // past days. Future dates fall back to today. window.MW_LABDATED tells the panel to list them.
  function now() {
    var p0 = new URLSearchParams(location.search), q = p0.get("t"), d0 = p0.get("date"); // testing: ?t=open
    if (/^\d{4}-\d{2}-\d{2}$/.test(d0 || "")) {
      var a0 = d0.split("-").map(Number), dt = new Date(a0[0], a0[1] - 1, a0[2], 17, 0, 0, 0), nw = new Date();
      if (dt <= nw) return dt;
    }
    return q === "open" ? (function () { var d = new Date(); while (d.getDay() !== 5) d.setDate(d.getDate() - 1); d.setHours(17, 0, 0, 0); return d; })() : new Date();
  }
  window.MW_LABDATED = true;
  // 8 Dec 2026 (owner): open every day. No Friday test and no launch-date gate; the inbox keeps its 5pm flavour.
  var T = now(), DN = Math.floor(Date.UTC(T.getFullYear(), T.getMonth(), T.getDate()) / 864e5), r = G.rng("fridaemia-" + DN);
  // Fixed order (22 Nov 2026): each result is used once before any repeats. Results are dealt ED / call / Monday in turn,
  // so every week gets a mix; the 20-week cycle restarts after the whole bank is used. Append new rows at the end of POOL.
  var ORDER = (function () {
    var o = G.rng("fridaemia-order-v1"), by = { ed: [], call: [], mon: [] }, out = [];
    POOL.forEach(function (x) { by[x[2]].push(x); });
    ["ed", "call", "mon"].forEach(function (k) { by[k] = G.shuffle(by[k], o); });
    while (by.ed.length || by.call.length || by.mon.length) ["ed", "call", "mon"].forEach(function (k) { if (by[k].length) out.push(by[k].shift()); });
    return out;
  })();
  // 8 Dec 2026 (owner): back to five results a day. The bank of 162 then runs 32 days before it comes round again.
  var PER = 5, BLOCKS = Math.floor(ORDER.length / PER);
  var SET = G.shuffle(ORDER.slice((DN % BLOCKS) * PER, (DN % BLOCKS) * PER + PER), r), idx = 0, score = 0, marks = [];
  var KEY = "mw-fridaemia-" + (T.getFullYear() + "-" + ("0" + (T.getMonth() + 1)).slice(-2) + "-" + ("0" + T.getDate()).slice(-2));

  var LOG = [];
  function card() {
    var c = SET[idx];
    $("fr-n").textContent = (idx + 1) + "/" + SET.length;
    $("fr-q").innerHTML = '<span class="mg-tag">Result ' + (idx + 1) + " of " + SET.length + '</span><p class="fr-res">' + G.esc(c[0]) + '</p><p class="mg-case">' + G.esc(c[1]) + '</p><p class="mg-q">It’s 5pm Friday. What now?</p><div class="mg-opts">' +
      [ED, CALL, MON].map(function (k) { return '<button type="button" data-k="' + k + '">' + LABEL[k] + "</button>"; }).join("") + '</div><div id="fr-why"></div>';
    var btns = $("fr-q").querySelectorAll("button[data-k]");
    Array.prototype.forEach.call(btns, function (b) {
      b.onclick = function () {
        var ok = b.getAttribute("data-k") === c[2];
        Array.prototype.forEach.call(btns, function (x) { x.disabled = true; if (x.getAttribute("data-k") === c[2]) x.classList.add("ok"); });
        if (!ok) b.classList.add("no");
        if (ok) score++; marks.push(ok ? "🟢" : "🔴"); LOG.push({ c: c, pick: b.getAttribute("data-k"), ok: ok });
        $("fr-s").textContent = score;
        $("fr-why").innerHTML = '<p class="mg-why"><b>' + (ok ? "Safe call." : "Not quite: " + LABEL[c[2]] + ".") + "</b> " + G.esc(c[3]) + '</p><p style="text-align:right;margin-top:10px"><button class="big mg-next" type="button" id="fr-next">' + (idx + 1 < SET.length ? "Next result" : "Clock off") + "</button></p>";
        $("fr-next").onclick = function () { idx++; if (idx < SET.length) card(); else end(); };
        $("fr-next").focus();
      };
    });
  }
  var VERDICT = ["You’ve clocked off. So has your registration.", "The coroner would like a word.", "Rough weekend ahead. Check your phone.", "Half the inbox is on fire.", "Safe-ish. Sleep with the phone on.", "Solid. A quiet weekend, probably.", "Very safe. Your practice manager approves.", "Nearly perfect. One small wobble.", "Flawless. Zero calls from ED all weekend."];
  function end() {
    G.set(KEY, { score: score, marks: marks.join("") }); if (window.MW_timedDone) window.MW_timedDone("fridaemia");
    $("fr-game").hidden = true; $("fr-end").hidden = false;
    $("fr-final").textContent = score + "/" + SET.length;
    $("fr-verdict").textContent = VERDICT[Math.round(score / SET.length * 8)];
    var rv = $("fr-review"); if (!rv) { rv = document.createElement("div"); rv.id = "fr-review"; rv.className = "fr-rev"; $("fr-end").appendChild(rv); }
    rv.innerHTML = '<p class="mg-q" style="margin-top:14px">Your inbox, result by result</p>' + LOG.map(function (x, i) {
      return '<details class="fr-rv' + (x.ok ? " ok" : " no") + '"' + (x.ok ? "" : " open") + '><summary><span>' + (x.ok ? "&#9989;" : "&#10060;") + "</span> " + G.esc(x.c[0]) + "</summary>" +
        '<p class="mg-case">' + G.esc(x.c[1]) + "</p><p><b>Safe call:</b> " + LABEL[x.c[2]] + (x.ok ? "" : "<br><b>You said:</b> " + LABEL[x.pick]) + '</p><p class="mg-why">' + G.esc(x.c[3]) + "</p></details>";
    }).join("");
    $("fr-share").onclick = function () { G.share("Fridaemia 📥 " + score + "/" + SET.length + "\n" + marks.join("") + "\nThe 5pm inbox. maladywise.com/fridaemia/"); };
  }
  function start() { idx = 0; score = 0; marks = []; LOG = []; $("fr-s").textContent = 0; $("fr-intro").hidden = true; $("fr-end").hidden = true; $("fr-game").hidden = false; card(); }

  var done = G.get(KEY, null);
  if (done) { $("fr-play").textContent = "Play again"; $("fr-best").innerHTML = "Today’s inbox: <b>" + done.score + "/" + PER + "</b> " + (done.marks || ""); }
  $("fr-play").onclick = function () { if (!$("fr-play").disabled) start(); };
  $("fr-again").onclick = function () { location.reload(); };
})();
