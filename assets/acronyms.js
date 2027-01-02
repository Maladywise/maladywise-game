/* Malady Wise: shared medical acronyms. 2 Jan 2027 (owner).
 *
 * Players type "MS" rather than "multiple sclerosis", and until now every game rejected it.
 * Dxtective was worse than rejecting it: isNonsense() throws out anything with no vowel, so MS,
 * PMR, COPD and HSP were binned as keyboard mash before they were ever compared to the answer.
 *
 * MW_ACRO maps an acronym to every term it can stand for. An acronym is only ever accepted when
 * one of ITS OWN expansions matches the answer the game is looking for, so the ambiguous ones are
 * safe: typing MS at a mitral stenosis case passes, and at a measles case it does not.
 *
 * Expansions are written in Australian spelling. The matcher folds US spellings in, so "anemia"
 * and "anaemia" both work without a second entry.
 *
 * window.MW_acroHits(text) -> array of expansions for a typed acronym, [] if not one
 * window.MW_isAcro(text)   -> true if the text is a known acronym (stops the nonsense check)
 * window.MW_acroMatch(guess, answers, same) -> true if the guess is an acronym for any answer.
 *   "same" is the game's own comparison function, so each game keeps its own spelling rules.
 */
(function () {
  var A = {
    // neurology
    ms: ["multiple sclerosis", "mitral stenosis"],
    mg: ["myasthenia gravis"],
    gbs: ["guillain-barre syndrome", "group b streptococcus"],
    cidp: ["chronic inflammatory demyelinating polyneuropathy"],
    tia: ["transient ischaemic attack"],
    sah: ["subarachnoid haemorrhage"],
    sdh: ["subdural haematoma"],
    edh: ["extradural haematoma", "epidural haematoma"],
    icb: ["intracerebral haemorrhage"],
    nph: ["normal pressure hydrocephalus"],
    psp: ["progressive supranuclear palsy"],
    msa: ["multiple system atrophy"],
    als: ["amyotrophic lateral sclerosis"],
    mnd: ["motor neurone disease"],
    cmt: ["charcot-marie-tooth disease"],
    rls: ["restless legs syndrome"],
    iih: ["idiopathic intracranial hypertension"],
    cjd: ["creutzfeldt-jakob disease"],
    pd: ["parkinson disease", "peritoneal dialysis"],
    ad: ["alzheimer disease", "atopic dermatitis"],
    dlb: ["dementia with lewy bodies"],
    ftd: ["frontotemporal dementia"],
    tn: ["trigeminal neuralgia"],
    // cardiology
    af: ["atrial fibrillation"],
    svt: ["supraventricular tachycardia"],
    vt: ["ventricular tachycardia"],
    vf: ["ventricular fibrillation"],
    mi: ["myocardial infarction", "mitral incompetence"],
    acs: ["acute coronary syndrome"],
    acomi: ["acute coronary occlusion myocardial infarction"],
    stemi: ["st elevation myocardial infarction"],
    nstemi: ["non st elevation myocardial infarction"],
    hf: ["heart failure"],
    hfref: ["heart failure with reduced ejection fraction"],
    hfpef: ["heart failure with preserved ejection fraction"],
    ihd: ["ischaemic heart disease"],
    pad: ["peripheral arterial disease"],
    aaa: ["abdominal aortic aneurysm"],
    dvt: ["deep vein thrombosis"],
    pe: ["pulmonary embolism"],
    vte: ["venous thromboembolism"],
    hocm: ["hypertrophic obstructive cardiomyopathy"],
    hcm: ["hypertrophic cardiomyopathy"],
    dcm: ["dilated cardiomyopathy"],
    ie: ["infective endocarditis"],
    lvh: ["left ventricular hypertrophy"],
    lbbb: ["left bundle branch block"],
    rbbb: ["right bundle branch block"],
    pots: ["postural orthostatic tachycardia syndrome"],
    wpw: ["wolff-parkinson-white syndrome"],
    htn: ["hypertension"],
    // respiratory
    copd: ["chronic obstructive pulmonary disease"],
    osa: ["obstructive sleep apnoea"],
    ild: ["interstitial lung disease"],
    ipf: ["idiopathic pulmonary fibrosis"],
    ards: ["acute respiratory distress syndrome"],
    cf: ["cystic fibrosis"],
    tb: ["tuberculosis"],
    rsv: ["respiratory syncytial virus"],
    cap: ["community acquired pneumonia"],
    pcp: ["pneumocystis pneumonia"],
    // gastro, liver
    ibd: ["inflammatory bowel disease"],
    ibs: ["irritable bowel syndrome"],
    uc: ["ulcerative colitis"],
    gord: ["gastro-oesophageal reflux disease"],
    gerd: ["gastro-oesophageal reflux disease"],
    masld: ["metabolic dysfunction associated steatotic liver disease"],
    nafld: ["non-alcoholic fatty liver disease"],
    pbc: ["primary biliary cholangitis"],
    psc: ["primary sclerosing cholangitis"],
    eoe: ["eosinophilic oesophagitis"],
    sibo: ["small intestinal bacterial overgrowth"],
    dgbi: ["disorders of gut-brain interaction"],
    gib: ["gastrointestinal bleed"],
    ugib: ["upper gastrointestinal bleed"],
    // renal, urology
    aki: ["acute kidney injury"],
    ckd: ["chronic kidney disease"],
    uti: ["urinary tract infection"],
    bph: ["benign prostatic hyperplasia", "benign prostatic enlargement"],
    esrf: ["end stage renal failure"],
    hus: ["haemolytic uraemic syndrome"],
    rta: ["renal tubular acidosis"],
    // endocrine, metabolic
    t1dm: ["type 1 diabetes"],
    t2dm: ["type 2 diabetes"],
    dm: ["diabetes mellitus"],
    dka: ["diabetic ketoacidosis"],
    hhs: ["hyperosmolar hyperglycaemic state"],
    pcos: ["polycystic ovary syndrome"],
    cah: ["congenital adrenal hyperplasia"],
    siadh: ["syndrome of inappropriate antidiuretic hormone secretion"],
    men: ["multiple endocrine neoplasia"],
    gdm: ["gestational diabetes"],
    // rheumatology, immunology
    ra: ["rheumatoid arthritis"],
    oa: ["osteoarthritis"],
    sle: ["systemic lupus erythematosus"],
    pmr: ["polymyalgia rheumatica"],
    gca: ["giant cell arteritis", "temporal arteritis"],
    as: ["ankylosing spondylitis", "aortic stenosis"],
    psa: ["psoriatic arthritis", "prostate specific antigen"],
    aps: ["antiphospholipid syndrome"],
    hsp: ["henoch-schonlein purpura", "iga vasculitis"],
    eds: ["ehlers-danlos syndrome"],
    heds: ["hypermobile ehlers-danlos syndrome"],
    hsd: ["hypermobility spectrum disorder"],
    mcas: ["mast cell activation syndrome"],
    crps: ["complex regional pain syndrome"],
    gpa: ["granulomatosis with polyangiitis"],
    egpa: ["eosinophilic granulomatosis with polyangiitis"],
    cppd: ["calcium pyrophosphate deposition disease", "pseudogout"],
    sjia: ["systemic juvenile idiopathic arthritis"],
    jia: ["juvenile idiopathic arthritis"],
    // haematology, oncology
    itp: ["immune thrombocytopenia"],
    ttp: ["thrombotic thrombocytopenic purpura"],
    dic: ["disseminated intravascular coagulation"],
    cml: ["chronic myeloid leukaemia"],
    cll: ["chronic lymphocytic leukaemia"],
    aml: ["acute myeloid leukaemia"],
    all: ["acute lymphoblastic leukaemia"],
    mds: ["myelodysplastic syndrome"],
    mgus: ["monoclonal gammopathy of undetermined significance"],
    hlh: ["haemophagocytic lymphohistiocytosis"],
    pnh: ["paroxysmal nocturnal haemoglobinuria"],
    nhl: ["non-hodgkin lymphoma"],
    hl: ["hodgkin lymphoma"],
    bcc: ["basal cell carcinoma"],
    scc: ["squamous cell carcinoma"],
    dlbcl: ["diffuse large b-cell lymphoma"],
    g6pd: ["glucose-6-phosphate dehydrogenase deficiency"],
    // infectious disease
    hiv: ["human immunodeficiency virus"],
    aids: ["acquired immunodeficiency syndrome"],
    hsv: ["herpes simplex virus"],
    vzv: ["varicella zoster virus"],
    ebv: ["epstein-barr virus"],
    cmv: ["cytomegalovirus"],
    hpv: ["human papillomavirus"],
    mrsa: ["methicillin resistant staphylococcus aureus"],
    vre: ["vancomycin resistant enterococcus"],
    esbl: ["extended spectrum beta-lactamase"],
    pid: ["pelvic inflammatory disease"],
    sti: ["sexually transmitted infection"],
    lgv: ["lymphogranuloma venereum"],
    arf: ["acute rheumatic fever"],
    rhd: ["rheumatic heart disease"],
    // obstetrics, gynaecology
    pph: ["postpartum haemorrhage"],
    pprom: ["preterm prelabour rupture of membranes"],
    prom: ["prelabour rupture of membranes"],
    iugr: ["intrauterine growth restriction"],
    fgr: ["fetal growth restriction"],
    hg: ["hyperemesis gravidarum"],
    hmb: ["heavy menstrual bleeding"],
    pmb: ["postmenopausal bleeding"],
    pcb: ["postcoital bleeding"],
    ohss: ["ovarian hyperstimulation syndrome"],
    // paediatrics
    sids: ["sudden infant death syndrome"],
    rds: ["respiratory distress syndrome"],
    nec: ["necrotising enterocolitis"],
    ddh: ["developmental dysplasia of the hip"],
    sufe: ["slipped upper femoral epiphysis"],
    scfe: ["slipped capital femoral epiphysis"],
    hie: ["hypoxic ischaemic encephalopathy"],
    scid: ["severe combined immunodeficiency"],
    sma: ["spinal muscular atrophy"],
    dmd: ["duchenne muscular dystrophy"],
    // mental health, neurodevelopment
    adhd: ["attention deficit hyperactivity disorder"],
    asd: ["autism spectrum disorder", "atrial septal defect"],
    ocd: ["obsessive compulsive disorder"],
    ptsd: ["post-traumatic stress disorder"],
    gad: ["generalised anxiety disorder"],
    mdd: ["major depressive disorder"],
    bpd: ["borderline personality disorder", "bronchopulmonary dysplasia"],
    fnd: ["functional neurological disorder"],
    // eyes, ENT, skin
    amd: ["age-related macular degeneration"],
    crao: ["central retinal artery occlusion"],
    crvo: ["central retinal vein occlusion"],
    bppv: ["benign paroxysmal positional vertigo"],
    om: ["otitis media"],
    ome: ["otitis media with effusion", "glue ear"],
    sjs: ["stevens-johnson syndrome"],
    ten: ["toxic epidermal necrolysis"],
    dress: ["drug reaction with eosinophilia and systemic symptoms"],
    hs: ["hidradenitis suppurativa"],
    // general and chronic
    mecfs: ["myalgic encephalomyelitis", "chronic fatigue syndrome"],
    cfs: ["chronic fatigue syndrome"],
    me: ["myalgic encephalomyelitis"],
    fm: ["fibromyalgia"],
    osteo: ["osteoarthritis"],
    fuo: ["fever of unknown origin"],
    pyo: ["pyrexia of unknown origin"],
    puo: ["pyrexia of unknown origin"],
    vtec: ["verotoxigenic escherichia coli"],
    ca: ["cancer", "carcinoma"],
    cva: ["cerebrovascular accident", "stroke"]
  };

  // Strip the junk and leave the letters, so "M.S.", "m s" and "ms" are one key.
  function key(t) {
    return String(t || "").toLowerCase().normalize("NFKD").replace(/[^a-z0-9]/g, "");
  }

  function hits(t) {
    var k = key(t);
    return (k && Object.prototype.hasOwnProperty.call(A, k)) ? A[k].slice() : [];
  }

  window.MW_ACRO = A;
  window.MW_acroHits = hits;
  window.MW_isAcro = function (t) { return hits(t).length > 0; };

  // same(a, b) is the game's own "these are the same answer" test. Without one, compare on
  // letters and digits alone, which still folds punctuation and spacing.
  window.MW_acroMatch = function (guess, answers, same) {
    var ex = hits(guess);
    if (!ex.length || !answers) return false;
    var list = [].concat(answers).filter(Boolean);
    var eq = same || function (a, b) { return key(a) === key(b); };
    for (var i = 0; i < ex.length; i++) {
      for (var j = 0; j < list.length; j++) {
        if (eq(ex[i], list[j])) return true;
      }
    }
    return false;
  };
})();
