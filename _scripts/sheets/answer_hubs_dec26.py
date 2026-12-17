# Answer-style hub pages (4 Dec 2026): pages that match how people ask search engines and AI assistants
# ("free medical word games", "daily medical quiz", "free ECG practice"). Run: python3 _scripts/gen_sheets.py _scripts/sheets/answer_hubs_dec26.py

def _list(items):
    return '<ul class="mw-allg-l">' + "".join('<li><a href="%s">%s</a>: <span>%s</span></li>' % (u, n, d) for n, u, d in items) + "</ul>"

body = ("<p class=\"lede\">Five free daily word games built from medical vocabulary. New puzzles every day at midnight, Sydney time. No sign-up, no app, no ads.</p>\n"
 "<h2>The games</h2>\n" + _list([
  ("Wordemic", "/wordemic/", "guess the five-letter medical word in six tries."),
  ("Wordemic Long", "/wordemic-long/", "the same game with a longer word, eight to ten letters, with extra tries."),
  ("Comorbix", "/comorbix/", "sixteen medical terms hide four groups of four, with lookalike red herrings."),
  ("Gridectomy", "/gridectomy/", "a five-by-five medical mini crossword."),
  ("Linkase", "/linkase/", "a word chain where each medical word links to the next."),
  ("Morphemia", "/morphemia/", "make as many words as you can from seven letters; medical words score double."),
 ]) +
 "<h2>Who they suit</h2>\n<p>Medical, nursing and allied health students learning terminology, clinicians wanting a five-minute break, and anyone who likes word puzzles with a twist. Early-week puzzles use everyday health words; Sundays get clinical.</p>\n"
 "<h2>How they differ from general word games</h2>\n<p>Every answer is a real medical or health word, and most puzzles explain the answer when you finish, so you learn something each day. Spelling is Australian/British, with US spellings accepted where you type an answer.</p>\n")
page("/medical-word-games/", "Free Medical Word Games (Daily)", "Free daily medical word games: a five-letter guessing game, a grouping game, a mini crossword, a word chain and a word-building game.",
     "Free medical word games", "Medical word games", "Games", [("Malady Wise", "/"), ("Medical games", "/medical-games/"), ("Medical word games", "/medical-word-games/")],
     # 17 Dec 2026 (owner): the one approved exception to the no-trademarked-game-names rule. It is the
     # phrase people actually search, and only this FAQ question uses it. Nowhere else on the site.
     body, [("Is there a medical version of Wordle?", "Yes. Wordemic is a free daily medical word game: guess the five-letter medical word in six tries."),
            ("Are these games free?", "Yes. Free in your browser, with no sign-up, no download and no ads.")],
     [], [("All games", "/medical-games/"), ("Quizzes", "/quizzes/")], audience="Patient", about_type="WebPage")

body = ("<p class=\"lede\">Fourteen free daily medical games and quizzes, from diagnosis puzzles to X-rays, ECGs, blood tests and toxicology. Play them in order from the home page, one after another, ending with Triviosis.</p>\n"
 "<h2>Daily quizzes</h2>\n" + _list([
  ("Triviosis", "/triviosis/", "ten medical trivia questions a day on one theme, every answer explained."),
  ("Dxtective", "/dxtective/", "six clues, one diagnosis: guess it in as few clues as you can."),
  ("Toxiquest", "/toxiquest/", "a daily poisoning mystery: six clues, eight suspects, then the treatment plan."),
  ("Glimpsis", "/glimpsis/", "spot the diagnosis from one clinical photo."),
  ("Opacitis", "/opacitis/", "read one real X-ray, CT or MRI and name the finding."),
  ("Panelysis", "/panelysis/", "read a fictional patient's blood test results and pick the diagnosis."),
  ("Anatomegaly", "/anatomegaly/", "name the highlighted structure on an anatomy diagram."),
  ("Zebritis", "/zebritis/", "name members of a medical list; the rarer your answer, the more it scores."),
  ("Arrhythmix", "/arrhythmix/", "an ECG puzzle on set days each week."),
 ]) +
 "<h2>Practise any time</h2>\n<p>Not daily: the <a href=\"/quizzes/\">quiz library</a> has anatomy, ECG, X-ray, CT, MRI, ultrasound, pharmacology and condition quizzes with a fresh mix each play.</p>\n")
page("/daily-medical-quiz/", "Daily Medical Quiz: Free Questions Every Day", "Free daily medical quizzes for students, nurses and doctors: trivia, diagnosis cases, clinical photos, X-rays, blood tests, ECGs and a poisoning mystery.",
     "Daily medical quiz", "Daily medical quiz", "Games", [("Malady Wise", "/"), ("Medical games", "/medical-games/"), ("Daily medical quiz", "/daily-medical-quiz/")],
     body, [("Is there a free daily medical quiz?", "Yes. Triviosis is ten free medical trivia questions a day, and Dxtective is a free daily diagnosis case."),
            ("Who are these quizzes for?", "Medical, nursing and allied health students, clinicians and curious members of the public. Difficulty rises from Monday to Sunday.")],
     [], [("All games", "/medical-games/"), ("Quizzes", "/quizzes/")], audience="Patient", about_type="WebPage")

body = ("<p class=\"lede\">Two free ways to practise reading ECGs: a puzzle on set days each week, and a practice quiz you can play any time.</p>\n"
 "<h2>Practise</h2>\n" + _list([
  ("Arrhythmix", "/arrhythmix/", "one computer-drawn 12-lead ECG or rhythm strip; name the rhythm in three tries. Mondays and Thursdays to December 2026, then Tuesdays, Thursdays and Sundays."),
  ("ECG quiz", "/ecg-quiz/", "practise ECG basics and common rhythms, with a new mix each play."),
 ]) +
 "<h2>What you can practise</h2>\n<p>Sinus rhythms, atrial fibrillation and flutter, heart blocks, bundle branch blocks, ST elevation patterns, high potassium, long QT, pacemakers, and rarer findings such as Brugada and WPW patterns on harder days.</p>\n")
page("/ecg-practice/", "Free ECG Practice: Quizzes and Puzzles", "Free ECG practice: a regular ECG puzzle and an ECG quiz you can play any time, from sinus rhythm and AF to heart block, STEMI patterns and high potassium.",
     "Free ECG practice", "ECG practice", "Games", [("Malady Wise", "/"), ("Medical games", "/medical-games/"), ("ECG practice", "/ecg-practice/")],
     body, [("Where can I practise reading ECGs for free?", "Arrhythmix is a free ECG puzzle on set days each week, and the ECG quiz is free to play any time.")],
     [], [("ECG quiz", "/ecg-quiz/"), ("All games", "/medical-games/")], audience="Clinician", about_type="WebPage")
