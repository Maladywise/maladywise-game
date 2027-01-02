# -*- coding: utf-8 -*-
# Condition quizzes, batch 10 (2 Jan 2027): blood tests.
#
# Chosen from the traffic rather than by taste. /blood-tests/ is the biggest reference page on the
# site at 6.8 opens a day and had neither a quiz nor a tool attached; the hub already has eighteen
# explainer pages for the quiz to send people to. Built as one half of a pair with the blood test
# decoder at /tools/blood-test-decoder/.
#
# The theme running through the questions is the one patients actually get wrong: a reference range
# is not a verdict. Out of range is often nothing, in range rules little out, and a handful of
# numbers need care the same day whatever else is going on.
from anat import Q
from conds import C

BLOODS = C("blood-tests", "Blood Tests", "\U0001FA78",
    "Free blood test quiz: what reference ranges really mean, ferritin and iron, potassium, sodium, HbA1c, CRP, TSH and the results that need same-day care.",
    "Twelve questions, easy to hard, on reading a blood test: what a normal range actually is, which numbers are urgent, and why a result inside the range can still be telling you something.",
    [
        Q("A \u201cnormal range\u201d on a blood test report is usually\u2026",
          "The middle 95% of results from a healthy group",
          ["The range in which nobody is ever ill", "A target set by the government", "The average of everyone tested that day"],
          "Which means about 1 in 20 perfectly healthy people fall outside it. Slightly out of range, on its own, is common and often means nothing."),
        Q("Why can the same result be flagged at one lab and not another?",
          "Laboratories set their own reference ranges and use different methods",
          ["Labs guess when they are busy", "Only private labs flag results", "The flag depends on who ordered the test"],
          "Australian labs have harmonised ranges for some tests, such as sodium and potassium, but not all. ALT upper limits run from about 30 to 55 U/L across Australian laboratories."),
        Q("Which iron result best reflects how much iron is stored in the body?",
          "Ferritin", ["Haemoglobin", "Serum iron", "Red cell count"],
          "Haemoglobin falls late, and serum iron swings with meals and time of day. Ferritin is the one that tracks stores."),
        Q("Why can ferritin look normal in someone who is genuinely low in iron?",
          "Ferritin rises with any inflammation or infection",
          ["Ferritin is only accurate in men", "Ferritin is unreliable after eating", "Ferritin only falls once anaemia is severe"],
          "It is an acute phase reactant. A chest infection or active arthritis can lift ferritin into the normal range while stores are empty, which is why it is read alongside CRP and the clinical picture."),
        Q("A potassium of 6.8 mmol/L should be treated as\u2026",
          "Urgent, needing same-day assessment",
          ["Normal for an adult", "Worth rechecking in three months", "Only a problem in children"],
          "It can cause dangerous heart rhythms. The recommended alert threshold is above 6.2. A falsely high result from a squeezed sample is common, so a repeat is routine, but nobody waits at home to find out."),
        Q("Low neutrophils together with a fever means\u2026",
          "Emergency assessment now, whatever the exact number",
          ["Wait and see for 48 hours", "A course of paracetamol at home", "Nothing, if the person feels well"],
          "Febrile neutropenia. The immune system cannot mount its usual response, and infection can move in hours. This is an emergency department presentation, not a GP appointment next week."),
        Q("What does a raised TSH usually suggest?",
          "An underactive thyroid", ["An overactive thyroid", "A healthy thyroid", "A thyroid tumour"],
          "TSH moves the opposite way to thyroid hormone. The pituitary shouts louder when the thyroid is not responding, so high TSH points to underactivity."),
        Q("An HbA1c of 6.9% falls into which range?",
          "The range used to diagnose diabetes", ["Completely normal", "The prediabetes range", "Too low to interpret"],
          "6.5% and over is the diagnostic range, and 5.7 to 6.4% is often called prediabetes. HbA1c reflects roughly the last three months, so one high reading is not a one-off."),
        Q("CRP and ESR both rise with inflammation. What do they tell you about its cause?",
          "Nothing \u2014 they show inflammation is present, not where or why",
          ["They identify the infection", "They distinguish cancer from infection", "They show which joint is affected"],
          "They are signals, not diagnoses. CRP rises and falls within days; ESR lags behind and its usual upper limit climbs with age."),
        Q("Someone has twenty tests and one comes back marginally out of range. The most likely explanation is\u2026",
          "Chance \u2014 with enough tests, something falls outside by luck alone",
          ["An early disease that has been caught", "A laboratory error", "A problem with the sample"],
          "If each test has a 1 in 20 chance of a false flag, twenty tests make one flag more likely than not. It is the main reason against testing without a question in mind."),
        Q("A result that sits comfortably inside the reference range means\u2026",
          "Less than people assume \u2014 plenty of illness sits inside the range",
          ["Nothing can be wrong", "The test does not need repeating ever", "Any symptoms must be imagined"],
          "Early kidney disease, low iron masked by inflammation and slow-onset thyroid disease can all read normal. A number inside the range does not override what is in front of you."),
        Q("Sodium is 117 mmol/L. What does that call for?",
          "Urgent assessment \u2014 severe hyponatraemia can cause seizures",
          ["Drinking more water", "A recheck in a month", "Reducing salt in the diet"],
          "Below 120 is on the recommended same-day alert list. Correcting it too quickly is itself dangerous, which is why it is managed in hospital and never by drinking more or less at home."),
    ],
    [
        ("What do I do if one of my results is flagged?",
         "Ask the doctor who ordered it. A flag means the number sits outside the range printed on that report, not that something is wrong. How far out, whether it is changing, and how you feel all matter more than the flag."),
        ("Which blood results need same-day care?",
         "Very low or high potassium, sodium or calcium, very low neutrophils, and very low or very high platelets. These are on the RCPA and AACB recommended alert list and laboratories are asked to phone them through. Low neutrophils with a fever needs emergency care at any level."),
        ("Can I interpret my own blood test online?",
         "You can understand what a test measures and which side of a typical range your number is on, which is what our blood test decoder does. Interpreting it is different: it depends on your history, medicines, symptoms and previous results."),
        ("Why was I asked to repeat a test?",
         "Usually because one reading is weak evidence. Samples can be affected by how blood was taken, how long it took to reach the lab, and what was happening to you that week. Repeating is normal practice, not a sign of bad news."),
    ],
    cta='<p class="qk-cta"><b>Want more?</b> Read the <a href="/blood-tests/">blood tests pages</a> or try the '
        '<a href="/tools/blood-test-decoder/">blood test decoder</a>, then have a go at today\u2019s '
        '<a href="/panelysis/">Panelysis</a> blood test puzzle.</p>')

CONDS10 = [BLOODS]
