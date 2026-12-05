# Extra depth for medicine pages that were under 500 words (5 Dec 2026).
# Merged in by med() in gen_sheets.py: "good" items are appended to Good to know,
# "faq" items to Common questions (and so to the FAQ structured data).
# Keep every claim checkable against the page’s own sources. Australian spelling.

EXTRA = {

    # ---------------- supplements and herbals ----------------
    "lysine": {
        "good": [
            "Cold sores are triggered more by sunlight, illness, stress and tiredness than by anything you eat.",
            "Most outbreaks settle on their own in 7 to 10 days, treated or not.",
            "If you get more than about six outbreaks a year, ask your GP about daily suppressive antiviral tablets rather than a supplement.",
        ],
        "faq": [
            ("Should I avoid arginine-rich foods like nuts and chocolate?", "There’s no good human evidence that cutting them down prevents outbreaks. The arginine theory comes from laboratory work, not trials in people."),
            ("How much lysine is in food?", "A normal diet with meat, fish, eggs or dairy already supplies several grams a day, which is why a deficiency is very unusual in Australia."),
            ("When should I see a doctor about cold sores?", "If an outbreak spreads to the eye, lasts more than two weeks, keeps coming back, or you have a weakened immune system."),
            ("Is a cold sore the same as genital herpes?", "They are different members of the same virus family. HSV-1 usually causes cold sores and HSV-2 genital herpes, but either can appear in either place."),
            ("Can I spread it to other people?", "Yes, most easily while the blister is weeping. Avoid kissing, sharing cups or towels, and oral sex until it has crusted over and healed."),
        ],
    },

    "olive-leaf-extract": {
        "good": [
            "Claims about antioxidants and \"immune support\" are allowed on AUST L labels without the product having to prove it works.",
            "If you’re taking it for blood pressure, check your readings at home rather than assuming it’s doing something.",
            "Bitterness varies a lot between brands; the liquid extracts are the hardest to get down.",
        ],
        "faq": [
            ("Is olive leaf extract the same as olive oil?", "No. Olive oil comes from the fruit, olive leaf extract from the leaves, and they contain different compounds. The heart evidence for a Mediterranean diet is about the oil and the overall diet, not leaf extract."),
            ("Can I take it with blood pressure tablets?", "Tell your doctor if you do. Any added blood-pressure-lowering effect could make you dizzy, particularly when standing up."),
            ("Will it stop me catching a cold?", "There’s no trial evidence that it does. Flu vaccination, hand washing and staying home when sick are what’s actually been shown to work."),
        ],
    },

    "evening-primrose-oil": {
        "good": [
            "Seed oils high in GLA (evening primrose, borage, blackcurrant) have all been tested for eczema, and none of them beat placebo.",
            "Breast pain that comes and goes with your cycle is common and usually settles; a well-fitted supportive bra helps more than most supplements.",
            "Stop it about two weeks before planned surgery because of the bleeding risk.",
        ],
        "faq": [
            ("Why is it still sold for eczema if it doesn’t work?", "Complementary medicines in Australia are listed (AUST L) on safety and quality, not on proof that they work for the condition on the label."),
            ("Does it help cyclical breast pain?", "Trials don’t show a clear benefit over placebo. If the pain is bothering you, see your GP: there are treatments that do work."),
            ("Is it safe in pregnancy?", "It isn’t recommended. There’s little safety data, and some older reports raised concerns about use near term."),
        ],
    },

    "saw-palmetto": {
        "good": [
            "Prostate symptoms that come on quickly, or come with blood in the urine or trouble passing urine at all, need a doctor the same day, not a supplement.",
            "Saw palmetto does not appear to change PSA results, unlike finasteride and dutasteride, which roughly halve them.",
            "Proven options for an enlarged prostate (tamsulosin, finasteride, dutasteride, or the two combined) are on the PBS and usually cost less.",
        ],
        "faq": [
            ("Does saw palmetto shrink the prostate?", "No. The best trials, including the large US CAMUS trial, found it no better than placebo for symptoms even at triple the usual dose."),
            ("Does it cause the sexual side effects finasteride can?", "It’s generally well tolerated and those effects are not a recognised problem with it, which is part of its appeal."),
            ("Could my symptoms be something else?", "Yes. Waking at night to pass urine can also come from diabetes, heart failure, sleep apnoea or simply drinking late. Worth sorting out properly."),
        ],
    },

    "elderberry": {
        "good": [
            "Most elderberry products are syrups or gummies with added sugar; check the label if you have diabetes.",
            "Raw or unripe elderberries, leaves and bark are toxic and cause vomiting. Only use commercially prepared products.",
            "A cold lasting more than 10 days, or getting worse after improving, is worth a GP visit.",
        ],
        "faq": [
            ("Does elderberry shorten a cold?", "A few small trials suggest symptoms may ease a day or so sooner, but they’re small, mostly industry-funded, and not strong enough to rely on."),
            ("Can I take it instead of the flu vaccine?", "No. Vaccination is the only thing shown to prevent influenza and its complications."),
            ("Is elderberry safe for children?", "Prepared syrups are generally well tolerated, but doses for young children aren’t well established. Check with your pharmacist."),
        ],
    },

    "bacopa": {
        "good": [
            "Trials that found an effect generally ran for 12 weeks; nothing suggests a useful short-term boost before an exam.",
            "Stomach upset is the usual reason people stop; taking it with food helps.",
            "Memory that’s genuinely getting worse, rather than ordinary forgetfulness, deserves assessment rather than a supplement.",
        ],
        "faq": [
            ("Does bacopa actually improve memory?", "Some small trials show a modest improvement on word-recall tests after about 12 weeks. Whether that makes any difference in daily life is unknown."),
            ("Is it the same as brahmi?", "Brahmi is the common name, though confusingly it’s also used for a different plant (gotu kola). Check the botanical name Bacopa monnieri on the label."),
            ("Can I take it with my antidepressant?", "Ask your pharmacist first. Bacopa has mild effects on acetylcholine and can add to the sedative effect of other medicines."),
        ],
    },

    "echinacea": {
        "good": [
            "Echinacea products differ enormously: different species, different plant parts, different extracts. Trial results don’t transfer between them.",
            "If you have hay fever or react to daisies, ragweed or chrysanthemums, you’re more likely to react to echinacea.",
            "Zinc lozenges started within 24 hours have slightly better evidence than echinacea, though they taste unpleasant.",
        ],
        "faq": [
            ("Does echinacea prevent colds?", "Cochrane reviews found any benefit is small at best and inconsistent across trials. It may slightly reduce the chance of catching a cold, but not reliably."),
            ("Should I take it all winter?", "There’s no good evidence for long-term use, and no safety data for taking it for months on end."),
            ("Can I take it if I have an autoimmune condition?", "Caution is usually advised, since it’s marketed as stimulating the immune system. Check with your doctor."),
        ],
    },

    "peppermint-oil": {
        "good": [
            "Enteric-coated capsules are designed to open in the intestine; chewing or crushing them causes heartburn and defeats the point.",
            "Peppermint oil is one of the few complementary products with genuine trial support in irritable bowel syndrome.",
            "New bowel symptoms after about age 50, weight loss, bleeding or anaemia need investigating before they’re put down to IBS.",
        ],
        "faq": [
            ("How does it help IBS?", "It relaxes the smooth muscle of the bowel wall, which eases cramping pain. Trials show a modest but real benefit over placebo."),
            ("Why does it give me heartburn?", "The same muscle-relaxing effect loosens the valve at the top of the stomach. Enteric-coated capsules taken before food reduce this."),
            ("Can I just drink peppermint tea instead?", "The tea contains far less oil and hasn’t been tested for IBS. It’s pleasant, but it isn’t the same treatment."),
        ],
    },

    "valerian": {
        "good": [
            "Valerian smells strongly of old socks. That’s normal, not a sign the product has gone off.",
            "Cognitive behavioural therapy for insomnia (CBT-i) outperforms every sleep medicine and supplement in the long run, and there are free Australian online programs.",
            "Don’t drive if it makes you drowsy the next morning.",
        ],
        "faq": [
            ("Does valerian help you sleep?", "Reviews are mixed. People often report sleeping better, but objective measures mostly show little difference from placebo."),
            ("How long before bed should I take it?", "Trials typically used it 30 minutes to two hours before bed, often for several weeks rather than as a one-off."),
            ("Can I take it with sleeping tablets or alcohol?", "Avoid combining them. The sedative effects add up, and the combination makes falls and next-day drowsiness more likely."),
        ],
    },

    "ginkgo": {
        "good": [
            "Standardised extracts (often labelled EGb 761) are what most trials used; unstandardised products may contain very little.",
            "Stop ginkgo about two weeks before surgery or a dental extraction.",
            "Ginkgo seeds are a different thing entirely and are toxic raw.",
        ],
        "faq": [
            ("Does ginkgo prevent dementia?", "No. The large GEM and GuidAge trials followed thousands of older adults for years and found no reduction in dementia."),
            ("Does it help tinnitus?", "Cochrane found no convincing benefit for tinnitus in people whose main complaint is the ringing itself."),
            ("Is the bleeding risk real?", "Case reports describe bleeding, especially alongside blood thinners or regular anti-inflammatories. The overall risk looks small, but it’s worth respecting."),
        ],
    },

    "apple-cider-vinegar": {
        "good": [
            "Always dilute it. Neat vinegar damages tooth enamel and can burn the throat or oesophagus.",
            "Gummies contain very little acetic acid, so even the small effects studied in liquid vinegar may not apply.",
            "If you’re using it for reflux, be aware it’s acidic and can make reflux worse.",
        ],
        "faq": [
            ("Does apple cider vinegar help weight loss?", "Trials are small, short and inconsistent. Any difference found is a kilogram or two at most, and nothing like the marketing suggests."),
            ("Does it lower blood sugar?", "Small studies show a modest blunting of the blood sugar rise after a meal. It is not a substitute for diabetes treatment, and it won’t change your HbA1c much."),
            ("Can it dissolve kidney stones or 'detox' the liver?", "No. The liver and kidneys do their own detoxing, and nothing you drink dissolves a stone."),
        ],
    },

    "glucosamine": {
        "good": [
            "Most products are made from shellfish, so check the label if you have a shellfish allergy.",
            "Trials ran for months, so if you’re going to try it, give it a fair trial and then stop if nothing changes.",
            "Losing a few kilograms, and strengthening the muscles around the joint, beat every supplement tested for knee osteoarthritis.",
        ],
        "faq": [
            ("Does glucosamine work for knee arthritis?", "Independent trials, including the large US GAIT trial, found it no better than placebo for pain overall. Industry-funded trials look more favourable."),
            ("Does it rebuild cartilage?", "No. There’s no good evidence it changes the joint structure."),
            ("Is it worth taking with chondroitin?", "The combination has been tested and didn’t outperform placebo either, except possibly in a subgroup with more severe pain, which hasn’t been confirmed."),
        ],
    },

    "ginger": {
        "good": [
            "Ginger is one of the few things with reasonable evidence for nausea in pregnancy, and it’s generally considered safe there.",
            "Capsules, crystallised ginger, ginger tea and fresh ginger all work; most trials used around 1 g a day in divided doses.",
            "Persistent vomiting, especially in pregnancy, needs medical review rather than more ginger.",
        ],
        "faq": [
            ("Does ginger help morning sickness?", "Yes, modestly. Reviews find it reduces nausea, though it has less effect on vomiting itself."),
            ("Does it help motion sickness?", "Results are mixed. Hyoscine or an antihistamine taken before travel works more reliably."),
            ("Does it help arthritis pain?", "Some trials show a small reduction in knee osteoarthritis pain, but less than standard anti-inflammatories."),
        ],
    },

    "garlic": {
        "good": [
            "Odourless or aged preparations may contain much less allicin, the compound most of the research is about.",
            "Garlic can thin the blood a little; stop it about two weeks before surgery.",
            "Blood pressure is worth measuring at home over a week rather than judging by how you feel.",
        ],
        "faq": [
            ("Does garlic lower blood pressure?", "Meta-analyses suggest a small reduction, a few mmHg, in people whose blood pressure is already high. That’s real but much smaller than medication."),
            ("Does it lower cholesterol?", "Effects in trials are small and inconsistent, and nothing like what a statin does."),
            ("Does garlic prevent colds?", "One small trial suggested fewer colds, but it has never been convincingly repeated."),
        ],
    },

    "coq10": {
        "good": [
            "Statin muscle aches are common, but most people who stop a statin because of them turn out to tolerate a re-challenge or a different statin.",
            "Ubiquinol products cost more than ubiquinone; there’s no clear evidence they work better.",
            "Taking it with a fatty meal improves absorption.",
        ],
        "faq": [
            ("Does CoQ10 fix statin muscle aches?", "Trials are mixed and the better-quality ones mostly show no benefit over placebo. Don’t stop a statin on your own: talk to your GP about a dose change or a different one."),
            ("Does it help heart failure?", "One trial (Q-SYMBIO) suggested a benefit, but it hasn’t been confirmed and it isn’t part of standard treatment."),
            ("Does it help migraine?", "There’s some evidence for migraine prevention, though weaker than for riboflavin or standard preventers."),
        ],
    },

    "milk-thistle": {
        "good": [
            "The most important thing for a fatty liver is weight, alcohol and exercise, not a capsule.",
            "Abnormal liver tests should be explained rather than treated blind; ask your GP what’s behind them.",
            "Milk thistle can affect how some medicines are broken down, so mention it before starting anything new.",
        ],
        "faq": [
            ("Does milk thistle protect the liver?", "Reviews of hepatitis and alcohol-related liver disease trials found no convincing effect on liver tests, complications or survival."),
            ("Does it help a hangover?", "No. There’s no good trial evidence, and nothing undoes the effect of alcohol except not drinking it."),
            ("Is it the same as silymarin?", "Silymarin is the standardised extract from milk thistle seeds and is what most products and trials use."),
        ],
    },

    "ashwagandha": {
        "good": [
            "Australia’s TGA and several overseas regulators have flagged reports of liver injury linked to ashwagandha products.",
            "Stop it and see a doctor if you develop yellow skin or eyes, dark urine, severe tiredness or unexplained nausea.",
            "It’s not recommended in pregnancy.",
        ],
        "faq": [
            ("Does ashwagandha reduce stress?", "Small trials report lower scores on stress and anxiety questionnaires, but they’re short, often industry-funded and use different extracts, so the evidence is weak."),
            ("Does it raise testosterone or build muscle?", "A few small studies suggest small changes. Nothing is established well enough to rely on."),
            ("Can it affect my thyroid?", "It may raise thyroid hormone levels. Be careful if you have thyroid disease or take thyroxine."),
        ],
    },

    "cranberry": {
        "good": [
            "Cranberry juice drinks are mostly sugar and water; the trials with any benefit used concentrated capsules or unsweetened juice.",
            "Burning on passing urine with fevers, shivers or back pain means a possible kidney infection, which needs antibiotics, not cranberry.",
            "Vaginal oestrogen has much better evidence than cranberry for recurrent UTIs after menopause.",
        ],
        "faq": [
            ("Does cranberry prevent urinary tract infections?", "Cochrane found a modest reduction in recurrent UTIs in women who get them often, and in children. It does not help everyone, and effects are small."),
            ("Can it treat an infection I already have?", "No. Once an infection has started, cranberry does nothing. See your GP."),
            ("Can I take it with warfarin?", "Check with your doctor. There are reports of cranberry raising INR."),
        ],
    },

    # ---------------- prescription medicines ----------------
    "tamsulosin": {
        "good": [
            "Tell your eye surgeon you take it, or have ever taken it, before cataract surgery: it causes floppy iris syndrome, and they’ll plan around it.",
            "Dizziness on standing is most likely in the first few days and after a dose increase.",
            "It eases symptoms but doesn’t shrink the prostate, so symptoms usually return if you stop.",
        ],
        "faq": [
            ("How long before it works?", "Most men notice a difference within a few days to two weeks. If nothing has changed by four weeks, it’s worth reviewing."),
            ("Why do I ejaculate less?", "Tamsulosin relaxes the muscle at the bladder neck, so semen can go backwards into the bladder. It’s harmless, though it can affect fertility."),
            ("Can women take it?", "It’s sometimes used off-label to help pass a kidney stone or for urinary retention, though it isn’t approved for that in Australia."),
        ],
    },

    "mesalazine": {
        "good": [
            "Different brands release the drug in different parts of the bowel, so don’t swap brands without asking.",
            "Suppositories and enemas work better than tablets for disease confined to the rectum, and many people do best on both.",
            "Long-term mesalazine may lower bowel cancer risk in ulcerative colitis, which is one reason to keep taking it when you’re well.",
        ],
        "faq": [
            ("Do I keep taking it when I feel fine?", "Yes. It’s a maintenance treatment, and stopping it is one of the commonest reasons for a flare."),
            ("Does it work for Crohn’s disease?", "Much less well than for ulcerative colitis. Guidelines no longer recommend it as a mainstay in Crohn’s."),
            ("Why do I need blood tests?", "To check kidney function, since rare kidney inflammation is the main concern with long-term use."),
        ],
    },

    "ondansetron": {
        "good": [
            "Constipation and headache are the common trade-offs, and the constipation can be stubborn after a few days of regular use.",
            "Wafers dissolve on the tongue and are useful when you can’t keep tablets down.",
            "It blocks nausea but doesn’t treat the cause; persistent vomiting still needs a diagnosis.",
        ],
        "faq": [
            ("Is ondansetron safe in pregnancy?", "It’s widely used for severe pregnancy sickness. Studies suggest at most a very small increase in cleft lip; the risk of not keeping fluids down can be greater. Discuss it with your doctor."),
            ("Why does it need an ECG sometimes?", "It can lengthen the QT interval on the ECG. That matters if you take other QT-prolonging medicines, have heart disease, or have low potassium or magnesium."),
            ("Does it help gastro in children?", "A single dose in the emergency department reduces vomiting and the need for a drip. It isn’t usually continued at home."),
        ],
    },

    "vedolizumab": {
        "good": [
            "Because it acts mainly in the gut, it carries less risk of serious body-wide infection than many other biologics.",
            "It works slowly. Many people need 10 to 14 weeks before judging whether it’s helping, and steroids are often used to bridge that gap.",
            "Keep your vaccinations up to date, and have the flu vaccine each year. Live vaccines generally need to be avoided.",
        ],
        "faq": [
            ("How is it given?", "As a drip into a vein at the start, then usually every eight weeks. A subcutaneous injection form is available for maintenance in some settings."),
            ("Does it raise the risk of PML?", "No cases of progressive multifocal leukoencephalopathy have been linked to vedolizumab, which is one of its advantages over gut-nonselective drugs."),
            ("What if it stops working?", "Dose intervals can sometimes be shortened, or your team may switch you to a different class. Tell them early rather than waiting."),
        ],
    },

    "upadacitinib": {
        "good": [
            "It’s a tablet, not an infusion or injection, which suits some people and not others.",
            "It often works quickly: many people notice a difference within two to four weeks.",
            "Shingles is the most common notable side effect; ask about the non-live shingles vaccine before starting if you’re eligible.",
        ],
        "faq": [
            ("Why the warnings about heart attacks and cancer?", "A safety trial of a different JAK inhibitor in older rheumatoid arthritis patients with heart risk factors found more heart events, clots and cancers. Regulators applied the warning to the whole class, so suitability depends on your age, smoking history and heart risk."),
            ("What blood tests will I need?", "Full blood count, liver tests and lipids, before starting and regularly after."),
            ("Can I take it in pregnancy?", "No. Effective contraception is needed during treatment and for a period afterwards: your specialist will advise how long."),
        ],
    },

    "hydroxychloroquine": {
        "good": [
            "Eye checks matter: retinal damage is rare, dose-related, and usually silent until it’s advanced, which is why screening is done before symptoms appear.",
            "Dose is based on your actual body weight, and keeping below about 5 mg per kg a day keeps the eye risk low.",
            "It’s slow. Three to six months is a fair trial before deciding it isn’t working.",
        ],
        "faq": [
            ("How often do I need eye tests?", "A baseline check within the first year, then usually annually after five years of treatment, or sooner if you’re on a higher dose or have kidney disease."),
            ("Is it safe in pregnancy?", "Yes, and it’s usually continued, because lupus flares are riskier than the medicine."),
            ("Does it still have a role in COVID?", "No. Large randomised trials found no benefit for treating or preventing COVID-19."),
        ],
    },

    "prazosin": {
        "good": [
            "The first dose can drop your blood pressure sharply, so it’s usually taken at bedtime and started low.",
            "For nightmares in PTSD it’s used off-label in Australia; evidence is mixed, with some trials positive and one large one negative.",
            "Get up slowly from bed or a chair for the first week or two.",
        ],
        "faq": [
            ("Why take it at night?", "It reduces the chance of fainting from the first-dose blood pressure drop, and it suits the nightmare indication."),
            ("How is it different from tamsulosin?", "Tamsulosin is more selective for the prostate and bladder neck, so it affects blood pressure less. Prazosin acts more widely."),
            ("Does it cause floppy iris syndrome too?", "It can. Tell your eye surgeon before cataract surgery."),
        ],
    },

    "duodart": {
        "good": [
            "The combination suits men with a larger prostate; for a smaller prostate, an alpha blocker alone often does the job.",
            "Dutasteride roughly halves PSA, so your doctor doubles the result when interpreting it. Make sure any new doctor knows you take it.",
            "Men taking dutasteride shouldn’t donate blood until six months after stopping, because of the risk to a pregnant recipient.",
        ],
        "faq": [
            ("How long until it helps?", "The tamsulosin part works within days; the dutasteride part takes 6 to 12 months to shrink the prostate."),
            ("Can I stop the tamsulosin part later?", "Some men can, once the dutasteride has had time to work. Ask your doctor rather than stopping on your own."),
            ("Will it affect my sex life?", "Reduced libido, erection problems and reduced ejaculate are the recognised side effects. Most are reversible on stopping, though a minority report persistent symptoms."),
        ],
    },

    "budesonide-ibd": {
        "good": [
            "Most of it is broken down by the liver before it reaches the rest of the body, which is why it causes fewer steroid side effects than prednisolone.",
            "Fewer doesn’t mean none: long or repeated courses still affect bone density and blood sugar.",
            "Don’t drink grapefruit juice with it, as that raises blood levels.",
        ],
        "faq": [
            ("How long is a course?", "Usually about eight weeks, then tapered. It isn’t meant for long-term maintenance."),
            ("Which part of the bowel does it treat?", "Entocort is designed to release in the last part of the small bowel and right colon (typical Crohn’s); Cortiment releases along the colon for ulcerative colitis."),
            ("Do I need to carry a steroid card?", "For longer courses, yes. The body’s own steroid production can be suppressed, so it shouldn’t be stopped abruptly."),
        ],
    },

    "varenicline": {
        "good": [
            "Set a quit date and start the tablets one to two weeks before it, so the dose is built up by the time you stop.",
            "It’s the most effective single stop-smoking medicine in head-to-head trials, roughly doubling to tripling quit rates.",
            "Quitline (13 7848) plus medication works better than either alone.",
        ],
        "faq": [
            ("Does it cause depression or suicidal thoughts?", "The large EAGLES trial found no increase in serious neuropsychiatric events compared with placebo, and the old boxed warning was removed. Still tell your doctor if your mood changes."),
            ("What’s the commonest side effect?", "Nausea, in about a third of people. Taking it with food and a full glass of water helps, and it usually settles."),
            ("How long do I take it for?", "Usually 12 weeks, sometimes extended another 12 weeks if you’ve quit and want extra protection against relapse."),
        ],
    },


    "benzodiazepines": {
        "good": [
            "Risk rises steeply with age: falls, hip fractures, confusion and car crashes are all more common in older people taking them.",
            "Never combine them with opioids without your doctor knowing; together they suppress breathing.",
            "If you have been taking one for months, don’t stop suddenly. Withdrawal can cause seizures, and a slow taper over weeks to months is safer.",
        ],
        "faq": [
            ("How quickly does dependence develop?", "Physical dependence can appear within two to four weeks of regular daily use, which is why short courses are the rule."),
            ("Are they useful for long-term anxiety?", "No. They work quickly but lose effect, and psychological therapy and antidepressants do better over months and years."),
            ("Can I drive on them?", "Not until you know how they affect you, and not at all in the hours after a dose. They are detectable in roadside testing in some circumstances and impair driving measurably."),
        ],
    },

    "green-tea-extract": {
        "good": [
            "Drinking green tea is not the same as taking a concentrated extract; the liver injury reports involve high-dose supplements, not the drink.",
            "Taking it with food, rather than on an empty stomach, appears to lower the liver risk.",
            "Stop it and see a doctor for yellow skin or eyes, dark urine, pale stools, or unexplained nausea and tiredness.",
        ],
        "faq": [
            ("Does green tea extract help weight loss?", "Any effect in trials is tiny, around half a kilogram to a kilogram, and not reliably reproduced."),
            ("How much caffeine is in it?", "It varies widely; some products are decaffeinated and others are not. Check the label if you are caffeine-sensitive."),
            ("Who should avoid it?", "Anyone with liver disease, anyone already on medicines that affect the liver, and people who are pregnant or breastfeeding."),
        ],
    },

    "naltrexone": {
        "good": [
            "It blocks opioid painkillers, so tell any doctor, dentist or paramedic treating you that you take it.",
            "Because it blocks opioids, tolerance falls. A relapse after stopping naltrexone carries a high overdose risk.",
            "You need to be off opioids for about 7 to 10 days before starting, or it will trigger withdrawal.",
        ],
        "faq": [
            ("How well does it work for alcohol?", "It reduces heavy drinking days and cravings. It works best alongside counselling, and it does not make you sick if you drink, unlike disulfiram."),
            ("Do I have to be abstinent to start it?", "Not for alcohol. Many people start while still drinking and cut down from there."),
            ("What is low-dose naltrexone?", "A much smaller dose used off-label for chronic pain and fatigue conditions. The evidence is early and far weaker than for its approved uses."),
        ],
    },

    "thiopurines": {
        "good": [
            "A TPMT or NUDT15 test before starting shows whether you break the drug down slowly and need a lower dose.",
            "They work slowly: 8 to 12 weeks before you can judge the effect, so steroids often cover the gap.",
            "Sun protection matters. These drugs raise the risk of skin cancer, so use SPF50+ daily and have your skin checked.",
        ],
        "faq": [
            ("Why do I need blood tests so often?", "To catch a drop in white cells or a rise in liver enzymes early. Usually weekly to fortnightly at first, then every three months."),
            ("What is the lymphoma risk?", "Slightly raised, but the absolute risk stays low (roughly a few extra cases per 10,000 people a year). Your team weighs it against the risk of uncontrolled disease."),
            ("Can I take them in pregnancy?", "They are generally continued, as a flare is usually the bigger risk. Discuss it with your specialist before conceiving."),
        ],
    },

    "il-12-23-biologics": {
        "good": [
            "Most people start with an infusion and then move to injections they can do at home.",
            "These are among the better-tolerated biologics for inflammatory bowel disease, with low rates of serious infection.",
            "Screening for tuberculosis and hepatitis B happens before you start, and vaccinations are brought up to date.",
        ],
        "faq": [
            ("How long before I know if it is working?", "Often 8 to 16 weeks. Ustekinumab in particular can be slow."),
            ("Do they work if a TNF blocker has failed?", "Yes, they are commonly used after anti-TNF failure, though response rates are a little lower than in people who have not tried a biologic."),
            ("Can I still have vaccines?", "Non-live vaccines, yes, and they are encouraged. Live vaccines are generally avoided while on treatment."),
        ],
    },

    "selenium": {
        "good": [
            "Australia and New Zealand have relatively low soil selenium, but a normal diet still provides enough for almost everyone.",
            "Two or three Brazil nuts can supply a whole day’s requirement, so eating a handful daily plus a supplement can tip you into excess.",
            "Hair loss, brittle nails, a garlic smell on the breath and nausea suggest too much.",
        ],
        "faq": [
            ("Does selenium prevent cancer?", "No. The large SELECT trial found no reduction in prostate cancer, and the vitamin E arm suggested possible harm."),
            ("Does it help thyroid disease?", "There is some evidence it lowers thyroid antibody levels in autoimmune thyroiditis, but no clear effect on how you feel or on thyroid function."),
            ("How much is too much?", "The upper level for adults is 400 micrograms a day from all sources. Supplements typically contain 50 to 150."),
        ],
    },

    "berberine": {
        "good": [
            "It is often marketed as \u201cnature’s Ozempic\u201d. It is not: GLP-1 medicines produce far larger effects and have been tested properly.",
            "It interacts with a lot of medicines, including metformin, statins, ciclosporin and some blood thinners.",
            "Avoid it in pregnancy and breastfeeding, and never give it to newborns.",
        ],
        "faq": [
            ("Does berberine lower blood sugar?", "Small trials, mostly from one region and of modest quality, suggest it lowers HbA1c somewhat. The evidence is not strong enough to replace metformin."),
            ("Does it cause weight loss?", "Any effect is small, a kilogram or two at most, and nothing like a GLP-1 medicine."),
            ("What are the common side effects?", "Diarrhoea, constipation, cramping and nausea, which is why doses are usually split across the day."),
        ],
    },

    "zolpidem": {
        "good": [
            "Complex sleep behaviours (sleepwalking, sleep driving, sleep eating, with no memory of it) are rare but real, and are a reason to stop immediately.",
            "Risk goes up sharply with alcohol or other sedatives.",
            "Take it only when you can stay in bed for a full night; a middle-of-the-night dose leaves you impaired in the morning.",
        ],
        "faq": [
            ("How long can I take it?", "It’s intended for short-term use, generally no more than two to four weeks. Tolerance and dependence build with longer use."),
            ("Is it safer than a benzodiazepine?", "Not meaningfully. It works on the same receptor system and carries similar risks of falls, confusion and dependence, particularly in older people."),
            ("What works better long term?", "Cognitive behavioural therapy for insomnia. It outperforms sleeping tablets beyond a few weeks and the benefit lasts after it stops."),
        ],
    },
}
