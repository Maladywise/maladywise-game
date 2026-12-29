# -*- coding: utf-8 -*-
"""February 2027 Triviosis weekday quizzes (the Easy and Medium slots).

The Hard slots are filled from parked weekend quizzes and the weekends are generated,
so only Mon/Tue (Easy) and Thu (Medium) are written by hand.

    python3 _scripts/gen/trv_feb27.py          check only
    python3 _scripts/gen/trv_feb27.py --write  write into triviosis/quizzes.json
"""
import datetime, io, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = os.path.join(ROOT, "triviosis", "quizzes.json")


def Q(q, a, w1, w2, w3, e):
    return {"q": q, "a": a, "w": [w1, w2, w3], "e": e}


DAYS = []


def day(date, difficulty, theme, *questions):
    DAYS.append({"date": date, "number": 0, "difficulty": difficulty,
                 "theme": theme, "questions": list(questions)})


day("2027-02-04", "Medium", "World Cancer Day: finding it early",
    Q("World Cancer Day falls today. Australia's bowel cancer screening test is posted to people in which age range?",
      "45 to 74", "18 to 40", "Over 80 only", "Anyone who asks for one",
      "Free, in the post, every two years. Doing it cuts the chance of dying from bowel cancer by about 15 to 25 per cent."),
    Q("Cervical screening in Australia now looks first for which thing?",
      "Human papillomavirus", "Abnormal cells under a microscope", "Blood in the sample", "Bacteria",
      "HPV first, cytology second. It picks up more, which is why the interval stretched to five years."),
    Q("Breast screening by mammogram is offered free in Australia from what age?",
      "40, and actively invited from 50", "25", "65", "Only after a lump is found",
      "Invitations start at 50 and run to 74, but women from 40 can book one."),
    Q("Which of these is the single biggest preventable cause of cancer worldwide?",
      "Tobacco", "Mobile phones", "Artificial sweeteners", "Microwave ovens",
      "Tobacco is behind roughly a fifth of all cancer deaths. The other three are not causes at all."),
    Q("A mole that has changed shape, colour or size over a few months should be?",
      "Checked by a doctor", "Watched for another year", "Scraped off at home", "Covered with a plaster",
      "Change is the single most useful melanoma sign. Early melanoma is usually curable with surgery alone."),
    Q("Coughing up blood for more than a week in a long-term smoker needs?",
      "A chest X-ray and a prompt appointment", "Cough syrup", "A week of antibiotics", "Nothing unless it hurts",
      "It is often something benign, but lung cancer has to be excluded, and early is everything."),
    Q("Which vaccine prevents a cancer?",
      "HPV vaccine", "Tetanus vaccine", "Flu vaccine", "Whooping cough vaccine",
      "HPV vaccination prevents nearly all cervical cancer, plus many mouth, throat and anal cancers. Hepatitis B is the other."),
    Q("Unintentional weight loss of more than 5 per cent in six months should prompt?",
      "A medical review", "A bigger lunch", "Nothing, if the person feels fine", "A gym membership",
      "It is one of the few symptoms that raises the odds of cancer across many sites at once."),
    Q("Which statement about sunscreen and skin cancer is right?",
      "Regular use reduces melanoma risk", "It only prevents sunburn, not cancer", "It increases risk", "It makes no difference",
      "An Australian trial found daily use roughly halved melanoma rates over ten years of follow-up."),
    Q("Most cancers in Australia are diagnosed in people over which age?",
      "60", "20", "35", "90",
      "Age is the single strongest risk factor, which is why screening programmes are built around it."))

day("2027-02-08", "Easy", "Bones and breaks",
    Q("How many bones are in an adult human skeleton?",
      "206", "150", "320", "412",
      "Babies start with around 270. Some fuse as they grow, including the bones of the skull and the sacrum."),
    Q("Which is the longest bone in the body?",
      "The thigh bone", "The shin bone", "The upper arm bone", "The collarbone",
      "The femur. In an adult it is roughly a quarter of their height."),
    Q("Which bone sits inside a tendon rather than joining two bones?",
      "The kneecap", "The collarbone", "The shoulder blade", "The breastbone",
      "A sesamoid bone. It acts as a pulley, letting the thigh muscle straighten the knee with far less force."),
    Q("Which bone is most commonly broken in a fall onto an outstretched hand?",
      "The wrist end of the radius", "The hip", "The jaw", "The shoulder blade",
      "A Colles fracture. Common enough that it has a name and a standard plaster."),
    Q("What does a plaster cast actually do for a broken bone?",
      "Holds it still so it can knit", "Makes the bone grow back", "Kills germs", "Dissolves the break",
      "Bone heals itself. The cast stops the ends moving while it does."),
    Q("Which mineral makes bone hard?",
      "Calcium", "Iron", "Potassium", "Zinc",
      "Calcium, bound with phosphate. The body keeps a tight grip on blood calcium and will take it from bone if it must."),
    Q("Which activity builds bone strength best?",
      "Weight-bearing exercise like walking or lifting", "Swimming", "Cycling on the flat", "Stretching",
      "Bone responds to load. Swimming is excellent for the heart, but it does little for bone density."),
    Q("Bone marrow's main job is to?",
      "Make blood cells", "Store fat only", "Cushion joints", "Carry nerves",
      "Red marrow turns out red cells, white cells and platelets, in the millions, every second."),
    Q("Osteoporosis means?",
      "Bones have become thin and fragile", "Bones have grown too thick", "A bone infection", "A bone has healed crookedly",
      "Often silent until a fracture. A broken hip after a small fall is the classic first sign."),
    Q("Which vitamin does the body need to absorb calcium?",
      "Vitamin D", "Vitamin C", "Vitamin K", "Vitamin B12",
      "Mostly made in the skin from sunlight. Without it, calcium in the diet is poorly absorbed."))

day("2027-02-09", "Easy", "Dr Google: health advice online",
    Q("Safer Internet Day falls around now. Which is the best sign that a health website can be trusted?",
      "It says who wrote it, when, and what it is based on", "It looks professional", "It appears first in search results", "It has lots of shares",
      "Authorship, date and sources. Design and ranking say nothing about accuracy."),
    Q("A site selling a supplement also publishes an article saying you need it. That is?",
      "A conflict of interest", "Independent research", "Peer review", "A clinical trial",
      "Not automatically wrong, but the seller is not a neutral judge of whether you need the product."),
    Q("'Doctors hate this one trick' in a headline usually signals?",
      "An advertisement", "A major discovery", "A medical journal", "Government advice",
      "Real findings are dull in headline form. Outrage and secrecy are selling techniques."),
    Q("Which kind of study gives the strongest evidence that a treatment works?",
      "A randomised controlled trial", "A testimonial", "A case report", "A survey of users",
      "Randomising removes the biases that make almost anything look effective."),
    Q("Reading your symptoms online and landing on a frightening diagnosis is so common it has a name:",
      "Cyberchondria", "Nocebo", "Somatisation", "Health literacy",
      "Search results are ranked by interest, not by likelihood. The common things stay boring and unclicked."),
    Q("Which detail most often makes an online health claim misleading?",
      "A relative risk with no baseline risk", "A long reference list", "Technical language", "A named author",
      "'Doubles your risk' means little until you know whether the risk was 1 in 10 or 1 in a million."),
    Q("A health forum post describing a treatment that cured someone is?",
      "One person's experience, not evidence", "Proof the treatment works", "A clinical trial", "Peer-reviewed",
      "Most conditions improve on their own at some point, so single stories cannot separate cure from coincidence."),
    Q("The safest way to check a medicine interaction found online is to?",
      "Ask a pharmacist", "Trust the first result", "Ask in a forum", "Try it and see",
      "Pharmacists do this all day and it costs nothing to ask."),
    Q("An AI chatbot gives you confident health advice. The main risk is that it?",
      "Can be confidently wrong", "Is always out of date", "Cannot write clearly", "Will refuse to answer",
      "Fluent and wrong is a harder error to catch than obviously wrong."),
    Q("Which Australian service gives free registered-nurse advice by phone?",
      "healthdirect", "Triple zero", "Centrelink", "The Bureau of Meteorology",
      "1800 022 222, around the clock. Triple zero is for emergencies only."))

day("2027-02-11", "Medium", "Counting things: how we know what works",
    Q("A trial reports a drug cuts heart attacks from 2 per cent to 1 per cent. The relative risk reduction is?",
      "50 per cent", "1 per cent", "2 per cent", "99 per cent",
      "Halved in relative terms, one person in a hundred in absolute terms. Both are true and only one sounds impressive."),
    Q("What does a placebo group in a trial control for?",
      "Everything except the drug itself", "Only the drug's side effects", "The cost of treatment", "The dose",
      "Expectation, natural recovery and regression to the mean all affect the placebo group equally."),
    Q("Blinding in a trial means?",
      "Participants or assessors do not know who got what", "Participants cannot see", "The results are hidden", "The trial is secret",
      "It stops knowledge of the allocation colouring how symptoms are reported and measured."),
    Q("A test's sensitivity describes how well it?",
      "Picks up people who have the condition", "Rules out people who do not", "Predicts the future", "Measures severity",
      "Sensitive tests are good for ruling out. Specific tests are good for ruling in."),
    Q("Why can a very accurate test still give mostly false positives?",
      "Because the condition is rare", "Because the lab is careless", "Because the test is old", "Because of the weather",
      "If one in ten thousand has it, even a one per cent false positive rate swamps the true cases."),
    Q("A p-value of 0.05 means roughly?",
      "A result this extreme would happen 1 time in 20 by chance alone", "The treatment works 95 per cent of the time", "There is a 5 per cent error in the data", "95 per cent of patients improved",
      "It says nothing about how large or useful the effect is."),
    Q("Confounding is when?",
      "Another factor explains the apparent link", "The study is too small", "Participants drop out", "The data are mistyped",
      "The classic example: coffee drinkers once looked more prone to lung cancer, because more of them smoked."),
    Q("A systematic review differs from an ordinary review because it?",
      "Searches and appraises all the evidence by a set method", "Is written by a specialist", "Is longer", "Is published faster",
      "The method is declared in advance, so the author cannot quietly pick the studies that agree with them."),
    Q("Publication bias means?",
      "Studies showing an effect are more likely to be published", "Journals charge too much", "Authors write badly", "Readers only read abstracts",
      "Trial registration exists largely to make the missing negative studies visible."),
    Q("If a screening test finds harmless disease that would never have caused trouble, that is?",
      "Overdiagnosis", "A false positive", "Lead-time bias", "A type I error",
      "The diagnosis is correct. The problem is that treating it can only do harm."))

day("2027-02-15", "Easy", "Growing up: the first five years",
    Q("Most babies take their first steps between which ages?",
      "9 and 18 months", "4 and 6 months", "2 and 3 years", "6 and 9 months",
      "A wide, normal range. Not walking at all by 18 months is worth checking."),
    Q("The soft spot on a baby's head usually closes by about?",
      "18 months", "6 weeks", "5 years", "10 years",
      "The anterior fontanelle. It lets the skull flex during birth and the brain grow fast afterwards."),
    Q("Babies are recommended to sleep in which position?",
      "On their back", "On their front", "On their side", "Propped up on a pillow",
      "Back to sleep. The campaign cut sudden infant deaths by more than half in Australia."),
    Q("Which milestone usually comes first?",
      "Smiling at faces", "Saying two words together", "Walking", "Riding a tricycle",
      "A social smile by around six to eight weeks. Not smiling by three months is worth a look."),
    Q("Exclusive breastfeeding is recommended for about how long before solids start?",
      "Six months", "Six weeks", "Two years", "Three months",
      "Then solids alongside milk feeds. Waiting much past six months does not reduce allergy, and may increase it."),
    Q("Introducing peanut early to most babies, from around six months, does what to allergy risk?",
      "Reduces it", "Increases it sharply", "Makes no difference", "Causes asthma",
      "A reversal of the old advice. Delay turned out to be part of the problem."),
    Q("A two-year-old who does not use any single words should be?",
      "Assessed, including a hearing check", "Left for another year", "Given a tablet to copy from", "Told to try harder",
      "Hearing loss and glue ear are common and treatable causes of late talking."),
    Q("Losing a skill a child already had, such as words or walking, is?",
      "Always worth urgent review", "Normal in toddlers", "A growth spurt", "Caused by teething",
      "Regression is the single most important developmental red flag."),
    Q("Teething can cause which of these?",
      "Dribbling and sore gums", "A high fever", "Diarrhoea for a week", "A non-blanching rash",
      "Blaming a fever on teething is how serious infections get missed."),
    Q("Tummy time, while the baby is awake and watched, helps mainly with?",
      "Neck and shoulder strength", "Digestion", "Sleeping through the night", "Tooth development",
      "It also reduces the flat spot that back sleeping can leave on the head."))

day("2027-02-16", "Easy", "Sleep",
    Q("Most adults need how much sleep a night?",
      "7 to 9 hours", "4 to 5 hours", "10 to 12 hours", "It does not matter",
      "Teenagers need more, around 8 to 10. Needing far less than seven and feeling fine is genuinely rare."),
    Q("Which drink keeps people awake longest after it is drunk?",
      "Coffee", "Orange juice", "Milk", "Herbal tea",
      "Caffeine's half-life is about five hours, so an afternoon coffee is still working at bedtime."),
    Q("Alcohol before bed does what to sleep?",
      "Helps you fall asleep but wrecks the second half of the night", "Improves sleep quality", "Has no effect", "Prevents snoring",
      "It suppresses dreaming sleep early on, then fragments the night as it wears off."),
    Q("Loud snoring with pauses in breathing suggests?",
      "Sleep apnoea", "A blocked nose", "Nothing at all", "Dreaming",
      "Worth testing for. Treating it lowers blood pressure and daytime sleepiness."),
    Q("Which is the best first step for long-term insomnia?",
      "Cognitive behavioural therapy for insomnia", "Sleeping tablets", "A nightcap", "Going to bed earlier",
      "It outperforms tablets in the long run and has no hangover or dependence."),
    Q("Screens late at night affect sleep mainly by?",
      "Keeping the brain engaged and delaying bedtime", "Damaging the eyes", "Raising body temperature", "Drying the mouth",
      "Blue light matters a little. What you are doing on the screen matters more."),
    Q("Lying awake for 20 minutes or more, the usual advice is to?",
      "Get up, do something dull, and return when sleepy", "Stay in bed and try harder", "Check the time often", "Have a snack and scroll",
      "Staying in bed awake teaches the brain that bed is a place for being awake."),
    Q("Which shift pattern is hardest on the body clock?",
      "Rotating shifts that change direction often", "Permanent day shift", "A fixed early start", "A four-day week",
      "The clock shifts forwards more easily than backwards, which is why rotating clockwise is kinder."),
    Q("Napping during the day is?",
      "Fine if it is short and early", "Always harmful", "Essential for adults", "A sign of illness",
      "Twenty minutes before mid-afternoon. Long or late naps eat into the night's sleep pressure."),
    Q("Sleep is when the brain does which of these?",
      "Clears waste products and consolidates memory", "Shuts down completely", "Stops using energy", "Grows new skull bone",
      "Dreaming sleep is nearly as active as being awake, and memory is replayed and filed during the night."))

day("2027-02-18", "Medium", "The gut",
    Q("How long is the small intestine in an adult, roughly?",
      "6 metres", "1 metre", "20 metres", "30 centimetres",
      "Coiled into the abdomen, with a surface area, once folds and villi are counted, closer to a tennis court."),
    Q("Which part of the gut absorbs most water?",
      "The small intestine", "The stomach", "The oesophagus", "The rectum",
      "Around 8 litres a day pass through, most reabsorbed before the colon takes the rest."),
    Q("Coeliac disease is?",
      "An immune reaction to gluten that damages the small bowel", "An allergy to wheat protein", "A bacterial infection", "A food intolerance with no bowel damage",
      "The damage is the point. It is why testing must happen before gluten is cut out, not after."),
    Q("The commonest cause of a stomach ulcer is?",
      "Helicobacter pylori or anti-inflammatory medicines", "Spicy food", "Stress at work", "Too much coffee",
      "A discovery that won a Nobel Prize and made most ulcer surgery unnecessary."),
    Q("Which sign in someone with reflux needs prompt investigation?",
      "Difficulty swallowing", "Burping", "Symptoms after a big meal", "Relief from antacids",
      "Food sticking, weight loss, vomiting blood or anaemia all change reflux from nuisance to referral."),
    Q("Irritable bowel syndrome is diagnosed by?",
      "A recognised symptom pattern, with red flags excluded", "A blood test", "A biopsy", "An X-ray",
      "A positive diagnosis, not a label of last resort. It is real, common, and has treatments that work."),
    Q("Which bowel symptom most needs a same-week appointment?",
      "Blood in the stool with a change in habit", "Occasional bloating", "Wind after beans", "Mild heartburn",
      "Together they are the pattern that bowel cancer most often presents with."),
    Q("Most of the gut's bacteria live in which part?",
      "The large bowel", "The stomach", "The duodenum", "The oesophagus",
      "Stomach acid keeps numbers low higher up. The colon holds the overwhelming majority."),
    Q("The gut has its own nervous system, sometimes called?",
      "The second brain", "The vagal plexus", "The spinal reflex arc", "The parasympathetic cord",
      "Hundreds of millions of neurons. The gut keeps working even if its link to the brain is cut."),
    Q("Chronic constipation in an adult over 50, newly started, should prompt?",
      "A look for a cause, including bowel cancer", "More fibre and nothing else", "A long course of laxatives", "Reassurance alone",
      "New and persistent is the key phrase. Lifelong constipation is a different problem."))

day("2027-02-22", "Easy", "Teeth and the mouth",
    Q("How many teeth does an adult usually have, including wisdom teeth?",
      "32", "20", "24", "40",
      "Children have 20 baby teeth. The adult set comes through from about six years old."),
    Q("Tooth decay is caused by?",
      "Acid made by bacteria feeding on sugar", "Sugar touching the tooth directly", "Cold drinks", "Brushing too hard",
      "Which is why how often you eat sugar matters more than how much."),
    Q("Fluoride in drinking water does what?",
      "Reduces tooth decay", "Whitens teeth", "Prevents gum disease", "Replaces brushing",
      "Australian studies put the reduction in decay at roughly a quarter to a third."),
    Q("Bleeding gums when brushing usually mean?",
      "Gum inflammation from plaque", "You are brushing correctly", "A vitamin overdose", "Nothing at all",
      "Reversible at that stage. Left alone it can become periodontitis, which destroys the bone around the tooth."),
    Q("A knocked-out adult tooth should be?",
      "Put back in the socket or kept in milk, and seen urgently", "Washed in hot water and stored dry", "Thrown away", "Scrubbed clean with soap",
      "Minutes count. Handle it by the crown, never the root."),
    Q("How long should you wait to brush after vomiting or an acidic drink?",
      "About 30 minutes", "Brush immediately", "A full day", "Never brush after",
      "Enamel is softened by acid, and brushing straight away scrubs some of it away."),
    Q("A mouth ulcer that has not healed after three weeks should be?",
      "Checked by a dentist or doctor", "Ignored", "Treated with more mouthwash", "Covered with a plaster",
      "Most are harmless, but mouth cancer is far more survivable when it is caught early."),
    Q("Grinding teeth at night is called?",
      "Bruxism", "Trismus", "Halitosis", "Gingivitis",
      "Often linked to stress and to sleep apnoea. A splint protects the teeth while the cause is sorted."),
    Q("Which habit most raises the risk of mouth cancer?",
      "Smoking, especially with heavy drinking", "Chewing gum", "Drinking tea", "Eating spicy food",
      "Together, tobacco and alcohol multiply the risk rather than just adding to it."),
    Q("Dry mouth matters because saliva?",
      "Protects teeth and helps you swallow", "Only helps with taste", "Has no real role", "Causes decay",
      "Many common medicines dry the mouth, and decay often follows within a year or two."))

day("2027-02-23", "Easy", "Sun, skin and shade",
    Q("Which type of ultraviolet light mainly causes sunburn?",
      "UVB", "UVA", "Infrared", "Visible light",
      "UVA goes deeper and drives ageing and some cancers. Both matter, and both come through on a cloudy day."),
    Q("At what UV index is sun protection recommended in Australia?",
      "3 and above", "8 and above", "Only above 11", "Only in summer",
      "The index is published daily. In much of Australia it passes 3 for most of the year."),
    Q("Sunscreen should be reapplied how often while outdoors?",
      "Every two hours, and after swimming or sweating", "Once in the morning", "Only if you feel hot", "Every ten minutes",
      "Most people also apply far too little. An adult needs about a teaspoon per limb."),
    Q("SPF 50 blocks roughly what proportion of UVB compared with SPF 30's 97 per cent?",
      "98 per cent", "50 per cent", "99.9 per cent", "Exactly twice as much",
      "A small gain, which is why applying enough beats chasing a higher number."),
    Q("Which of these gives the most reliable sun protection?",
      "Shade and clothing", "Sunscreen alone", "A base tan", "Staying in the water",
      "A tan is damage, and water lets UV straight through to the skin."),
    Q("Most Australians get their vitamin D from?",
      "Sunlight on the skin", "Food", "Supplements", "Drinking water",
      "A few minutes on most days is enough for most people in summer. Longer is needed in southern winters."),
    Q("Which skin cancer is the most common in Australia?",
      "Basal cell carcinoma", "Melanoma", "Squamous cell carcinoma", "Merkel cell carcinoma",
      "By far the commonest, and rarely dangerous, but it keeps growing locally if left."),
    Q("Sunburn in childhood matters because it?",
      "Raises melanoma risk later in life", "Only hurts at the time", "Builds resistance", "Helps vitamin D stores",
      "Blistering sunburns before adulthood roughly double melanoma risk."),
    Q("Solariums, or tanning beds, in Australia are?",
      "Banned for commercial use", "Freely available", "Allowed with a doctor's note", "Only allowed in winter",
      "Banned since 2015 after the evidence on melanoma risk became undeniable."),
    Q("Which part of the body is most often missed when applying sunscreen?",
      "The ears", "The forearms", "The chest", "The shins",
      "Ears, the back of the neck and the tops of the feet. All common sites for skin cancer."))

day("2027-02-25", "Medium", "Kidneys and water",
    Q("How much blood do the kidneys filter in a day?",
      "About 180 litres", "About 5 litres", "About 20 litres", "About 1000 litres",
      "Nearly all of it is reabsorbed. Only one to two litres leaves as urine."),
    Q("eGFR on a blood test estimates?",
      "How well the kidneys filter", "How much urine is made", "Bladder capacity", "Salt intake",
      "Calculated from creatinine, age and sex. It falls gradually with age in most people."),
    Q("Which pair of conditions causes most kidney failure in Australia?",
      "Diabetes and high blood pressure", "Kidney stones and infections", "Gout and arthritis", "Asthma and reflux",
      "Both are usually silent in the kidney until a lot of function has gone."),
    Q("Protein in the urine matters because it?",
      "Signals kidney damage and raises cardiovascular risk", "Means too much protein was eaten", "Shows good filtration", "Indicates dehydration only",
      "It is one of the strongest predictors of both kidney decline and heart disease."),
    Q("Which common medicine combination can injure the kidney when someone is dehydrated?",
      "An ACE inhibitor, a diuretic and an anti-inflammatory", "Paracetamol and an antihistamine", "An inhaler and a statin", "Iron and vitamin C",
      "Sometimes called the triple whammy. Withholding them during a vomiting illness prevents a lot of harm."),
    Q("Classic renal colic pain is described as?",
      "Severe, in waves, from the loin to the groin", "A dull constant ache in the back", "Burning only on passing urine", "Pain relieved by lying still",
      "People with it cannot keep still, which is the opposite of peritonitis."),
    Q("Most kidney stones are made of?",
      "Calcium oxalate", "Uric acid", "Cystine", "Struvite",
      "Drinking enough to pass two to three litres of urine a day roughly halves the recurrence rate."),
    Q("How much water does a healthy adult actually need each day?",
      "Enough that urine stays pale, from drink and food", "Exactly 8 glasses", "At least 4 litres", "As little as possible",
      "Food provides around a fifth of it. The eight-glass rule has no good evidence behind it."),
    Q("Which hormone makes the kidney hold on to water?",
      "Antidiuretic hormone", "Insulin", "Thyroxine", "Adrenaline",
      "Also called vasopressin. Alcohol suppresses it, which is why a night out means a dry morning."),
    Q("Drinking far too much water too quickly can cause?",
      "Dangerously low blood sodium", "High blood sodium", "Kidney stones", "Nothing at all",
      "Water intoxication. It has killed people in endurance events and in drinking challenges."))

if __name__ == "__main__":
    import collections
    errs = []
    live = json.load(io.open(P, encoding="utf-8"))
    have = {d["date"]: d for d in live}
    themes = {d["theme"].strip().lower(): datetime.date.fromisoformat(d["date"]) for d in live}
    qtext = {}
    for d in live:
        for x in d["questions"]:
            qtext.setdefault(x["q"].strip().lower(), d["date"])
    WD = ["Easy", "Easy", "Hard", "Medium", "Hard", "Mixed", "Mixed"]
    for d in DAYS:
        dd = datetime.date.fromisoformat(d["date"])
        if d["date"] in have:
            errs.append("%s already filled" % d["date"])
        if d["difficulty"] != WD[dd.weekday()]:
            errs.append("%s difficulty %s should be %s" % (d["date"], d["difficulty"], WD[dd.weekday()]))
        t = d["theme"].strip().lower()
        if t in themes and (dd - themes[t]).days < 120:
            errs.append("%s theme repeats: %s" % (d["date"], d["theme"]))
        if len(d["questions"]) != 10:
            errs.append("%s %d questions" % (d["date"], len(d["questions"])))
        for x in d["questions"]:
            opts = [x["a"]] + x["w"]
            if len(x["w"]) != 3:
                errs.append("%s %d wrong options: %s" % (d["date"], len(x["w"]), x["q"][:40]))
            if len(set(o.strip().lower() for o in opts)) != len(opts):
                errs.append("%s duplicate options: %s" % (d["date"], x["q"][:40]))
            if not x.get("e"):
                errs.append("%s no explanation: %s" % (d["date"], x["q"][:40]))
            k = x["q"].strip().lower()
            if k in qtext:
                errs.append("%s question also on %s: %s" % (d["date"], qtext[k], x["q"][:40]))
            qtext[k] = d["date"]
    dup = [q for q, c in collections.Counter(x["q"].strip().lower() for d in DAYS for x in d["questions"]).items() if c > 1]
    for q in dup:
        errs.append("question written twice: %s" % q[:50])
    print("%d days, %d questions | problems: %d" % (len(DAYS), sum(len(d["questions"]) for d in DAYS), len(errs)))
    for e in errs[:20]:
        print("  " + e)
    if errs:
        sys.exit(1)
    if "--write" in sys.argv:
        live += DAYS
        live.sort(key=lambda x: x["date"])
        base = live[0]["number"]
        for i, x in enumerate(live):
            x["number"] = base + i
        io.open(P, "w", encoding="utf-8").write(json.dumps(live, ensure_ascii=False, indent=1) + "\n")
        print("written: %s to %s" % (DAYS[0]["date"], DAYS[-1]["date"]))
