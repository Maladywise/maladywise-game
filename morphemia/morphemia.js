/* Morphemia: seven letters, build words, centre letter required. Medical words score double.
   Morphemia Max (Mondays): a puzzle with nine letters (8 outer) and "min": 5 plays on a round nine-letter hive.
   Puzzles in puzzles/YYYY-MM.json: {date, number, difficulty, centre, outer, words[], medical[], pangrams[], max} */
(function () {
  "use strict";
  var script = document.currentScript, BASE = new URL(".", script.src).href, BUILD = "22";
  // Normie mode: everyday letters from puzzles/normie/, stats under "n-" keys, no medical double-score words.
  var NORMIE = !!(window.MW_mode && MW_mode() === "normie"), PFX = NORMIE ? "n-" : "", PDIR = NORMIE ? "puzzles/normie/" : "puzzles/", NAME = NORMIE ? "Morphemia (Normie)" : "Morphemia";
  var root = document.getElementById("mph");
  if (!document.querySelector("link[data-mph]")) {
    var l = document.createElement("link"); l.rel = "stylesheet"; l.href = BASE + "morphemia.css?v=" + BUILD; l.setAttribute("data-mph", ""); document.head.appendChild(l);
  }
  var RANKS = NORMIE ? [["Beginner", 0], ["Good start", 2], ["Moving up", 8], ["Solid", 20], ["Great", 35], ["Amazing", 50], ["Genius", 70]] : [["Student", 0], ["Intern", 2], ["Resident", 8], ["Registrar", 20], ["Consultant", 35], ["Professor", 50], ["Genius", 70]];
  var TOP = NORMIE ? "Queen Bee" : "Head of Department";
  root.innerHTML =
    '<div class="wrap">' +
    ' <div class="head"><span class="eyebrow" id="mph-eyebrow">Morphemia</span><span class="badge" id="mph-badge" hidden></span></div>' +
    ' <div class="rank"><div class="rank-top"><span class="rank-name" id="mph-rank">' + RANKS[0][0] + '</span><span class="rank-score" id="mph-score">0 pts</span></div>' +
    '  <div class="bar"><i id="mph-bar" style="width:0"></i></div><div class="ticks" id="mph-ticks"></div></div>' +
    // 25 Dec 2026 (owner): order rebuilt. The hive is the game, so it comes first; the typing
    // cursor sits directly under it where you are looking, and the found-words list under that.
    // Previously the list and the cursor were above the hive, which left a tall empty gap
    // between them and pushed the hive most of a screen down.
    ' <div class="mw-hints" id="mph-hints" aria-live="polite" hidden></div>' +
    ' <div class="msg" id="mph-msg" aria-live="polite"></div>' +
    ' <div class="hive" id="mph-hive"></div>' +
    ' <div class="entry" id="mph-entry"></div>' +
    ' <form class="pk-form" id="mph-pkform" hidden><input id="mph-pkin" type="text" inputmode="text" autocapitalize="characters" autocomplete="off" autocorrect="off" spellcheck="false" enterkeyhint="go" maxlength="19" aria-label="Type a word with your phone keyboard, Enter to submit"></form>' +
    ' <div class="ctrls" id="mph-ctrls"><button class="btn" type="button" id="mph-del" aria-label="Delete last letter">Delete</button><button class="btn" type="button" id="mph-shuf" aria-label="Shuffle letters">&#8635;</button><button class="btn solid" type="button" id="mph-enter" aria-label="Submit word">Enter</button></div>' +
    ' <details class="found" id="mph-found" open><summary><span id="mph-fcount">You have found 0 words</span><span>&#9662;</span></summary><div class="words" id="mph-words"></div></details>' +
    ' <div class="mw-tools" id="mph-tools"><button class="pk-tog btn sm" type="button" id="mph-pktog" aria-pressed="false" aria-label="Use phone keyboard">\u2328\ufe0f Phone keyboard</button><button class="btn sm" type="button" id="mph-hint">\ud83d\udca1 Hint</button><button class="btn sm" type="button" id="mph-done2" hidden>\u2713 Done for today</button><button class="mw-giveup" type="button" id="mph-give">Give up and show answers</button></div>' +
    '<details class="legend"><summary id="mph-legs">' + (NORMIE ? "Long words earn bonuses." : "<b>Medical words</b> score double. Long words earn bonuses.") + ' <u>Scoring</u></summary><ul><li>4 letters: 1 point</li><li>5+ letters: 1 point per letter</li><li>8 letters: +8 bonus</li><li>9 letters: +10 bonus</li><li>10 letters: +12 bonus</li><li>11+ letters: +15 bonus</li><li>Pangram (all seven letters): +7 bonus</li>' + (NORMIE ? '<li id="mph-legt" hidden>Theme word: whole score doubled</li>' : "<li>Medical word: whole score doubled</li>") + '</ul></details>' +
    ' <div class="result" id="mph-result" hidden></div>' +
    ' <p class="note" id="mph-next"></p>' +
    ' <details class="archive" id="mph-archive"><summary>Past puzzles</summary><div class="alist" id="mph-alist"></div></details>' +
    "</div>";
  var $ = function (id) { return document.getElementById("mph-" + id); };

  function sydToday() { try { return new Intl.DateTimeFormat("en-CA", { timeZone: "Australia/Sydney", year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date()); } catch (e) { return new Date().toISOString().slice(0, 10); } }
  function dayNum(d) { var p = d.split("-").map(Number); return Math.floor(Date.UTC(p[0], p[1] - 1, p[2]) / 864e5); }
  function nice(d) { return new Date(dayNum(d) * 864e5).toLocaleDateString("en-AU", { weekday: "short", day: "numeric", month: "short", timeZone: "UTC" }); }
  function load(k, d) { try { var v = JSON.parse(localStorage.getItem(k)); return v || d; } catch (e) { return d; } }
  function put(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  var REAL = sydToday(), q = new URLSearchParams(location.search).get("date");
  var today = (q && /^\d{4}-\d{2}-\d{2}$/.test(q)) ? q : REAL;
  function isLive() { return today === REAL; }
  var SKEY = PFX + "mph-stats", stats = load(SKEY, { played: 0, wins: 0, streak: 0, best: 0, last: null, dist: [0, 0, 0, 0, 0, 0, 0] });
  var KEY, st, P = null, cur = "", outer = [];
  function loadDay() { KEY = PFX + "mph-day-" + today; st = load(KEY, { found: [], score: 0, done: false, win: false, rank: 0 }); }
  loadDay();

  function pick(a) { if (a.length < 2) return a[0]; var k = "mw-last-" + a[0].slice(0, 12), last; try { last = sessionStorage.getItem(k); } catch (e) {} var x, n = 0; do { x = a[Math.floor(Math.random() * a.length)]; } while (x === last && ++n < 8); try { sessionStorage.setItem(k, x); } catch (e) {} return x; }
  var SASS = {
    short: ["Four letters minimum. This isn't a text message.", "Too short. Four letters, please.", "Short. Even \u2018ache\u2019 has four letters.", "Needs at least four letters, doctor."],
    centre: ["Forgot the centre letter. It's the important one.", "Centre letter missing. It\u2019s compulsory.", "No centre letter. Like a consult with no history.", "Every word needs the middle letter."],
    bad: ["Those letters aren't on the tray.", "Off-menu letters detected.", "Not on the tray. Use what you\u2019ve got.", "Imported letters. Not allowed."],
    not: ["Not in our dictionary. Not even in Latin.", "Nice try. Not a word.", "Did you just invent a disease?", "That's not a word. Your spellcheck is crying.", "Not a word. Lovely sound, though.", "The dictionary declined that one.", "Made up. We can tell.", "That\u2019s not a word. That\u2019s a sneeze.", "Close to a word. Not a word.", "Not in the list. Some real words aren\u2019t either. Sorry."],
    dupe: ["Already found. Short-term memory check?", "Got that one already.", "Already banked.", "You found that earlier. Still counts once."],
    good: ["Good.", "Nice.", "Solid.", "Tidy.", "Yep.", "Lovely.", "Banked.", "Nice find.", "Sure.", "Good word.", "Keep going.", "Noted."],
    med: ["\u2695 Medical word. Double points.", "\u2695 Clinical. Double points.", "\u2695 Now we're talking. Double.", "\u2695 Proper medicine. Double.", "\u2695 That\u2019s on the syllabus. Double.", "\u2695 Medical. Your registrar approves. Double.", "\u2695 Clinical vocab. Double points."],
    pan: "PANGRAM! Every letter. Absolute show-off.",
    long: { 8: ["Eight letters. Someone\u2019s been reading.", "Eight letters. Bonus earned."], 9: ["Nine letters. Registrar vocabulary.", "Nine letters. Big word energy."], 10: ["Ten letters! The consultant is impressed.", "Ten letters. That\u2019s a whole diagnosis."], 11: ["Eleven-plus letters. Absolutely unhinged. Love it.", "That word has its own postcode."] },
    rank: function (r) { return "Promoted to " + r + "."; },
    genius: "Genius. Go and tell someone who will pretend to care.",
    ein: "\u269b\ufe0f Einstein day, Genius reached. Roughly a once-in-50-days achievement. Screenshot this."
  };
  var MK = NORMIE ? " \u2b50" : " \u2695";
  if (NORMIE) {
    SASS.med = ["\u2b50 Theme word. Double points.", "\u2b50 On theme. Double.", "\u2b50 Theme word! Double points.", "\u2b50 Bang on theme. Double.", "\u2b50 That fits today\u2019s theme. Double."];
    SASS.short = ["Four letters minimum. This isn't a text message.", "Too short. Four letters, please.", "Short. Even \u2018cake\u2019 has four letters.", "Needs at least four letters."];
    SASS.centre = ["Forgot the centre letter. It's the important one.", "Centre letter missing. It\u2019s compulsory.", "No centre letter. Like a sandwich with no filling.", "Every word needs the middle letter."];
    SASS.not = ["Not in our dictionary.", "Nice try. Not a word.", "Did you just invent a word?", "That's not a word. Your spellcheck is crying.", "Not a word. Lovely sound, though.", "The dictionary declined that one.", "Made up. We can tell.", "That\u2019s not a word. That\u2019s a sneeze.", "Close to a word. Not a word.", "Not in the list. Some real words aren\u2019t either. Sorry."];
    SASS.long = { 8: ["Eight letters. Someone\u2019s been reading.", "Eight letters. Bonus earned."], 9: ["Nine letters. Big vocabulary.", "Nine letters. Big word energy."], 10: ["Ten letters! The dictionary is impressed.", "Ten letters. That\u2019s practically a sentence."], 11: ["Eleven-plus letters. Absolutely unhinged. Love it.", "That word has its own postcode."] };
  }
  SASS.short5 = ["Max day: five letters minimum.", "Too short. Morphemia Max wants five or more.", "Five letters, please. It\u2019s Max day.", "Short. On Mondays the bar is five letters."];
  function say(t) { $("msg").textContent = t; }

  function letters() { return P.centre + P.outer; }
  var LONG = { 8: 8, 9: 10, 10: 12 };
  function longBonus(n) { return n >= 11 ? 15 : LONG[n] || 0; }
  function points(w) { var p = w.length === 4 ? 1 : w.length; p += longBonus(w.length); if (P.pangrams.indexOf(w) >= 0) p += 7; if (P.medical.indexOf(w) >= 0) p *= 2; return p; }
  // Daily target (26 Nov 2026): a realistic rank for today's difficulty; the scale still runs to Genius.
  function targetIdx() { var d = P && P.difficulty; return d === "Easy" ? 5 : d === "Medium" ? 4 : 3; }
  function rankIdx(score) { var pct = P.max ? score / P.max * 100 : 0, r = 0; RANKS.forEach(function (x, i) { if (pct >= x[1]) r = i; }); return r; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  // ---------- render ----------
  var ICON = { Easy: "\ud83d\udfe2", Medium: "\ud83d\udfe1", Hard: "\ud83d\udd34", Genius: "\ud83e\udde0", Einstein: "\u269b\ufe0f" };
  var POS7 = [[33.5, 35.5], [33.5, 4.5], [62, 20], [62, 51], [33.5, 66.5], [5, 51], [5, 20]], POS = POS7;
  // Nine-letter ring: centre plus eight round cells (cell 24% of the hive, ring radius 37%).
  var POS9 = [[38, 38]].concat([0, 1, 2, 3, 4, 5, 6, 7].map(function (k) { var a = (k * 45 - 90) * Math.PI / 180; return [+(38 + 37 * Math.cos(a)).toFixed(1), +(38 + 37 * Math.sin(a)).toFixed(1)]; }));
  function MIN() { return (P && P.min) || 4; }
  function isMax() { return !!(P && P.outer && P.outer.length === 8); }
  function drawHive() {
    var ls = [P.centre].concat(outer), nine = ls.length === 9;
    POS = nine ? POS9 : POS7; HW = nine ? 24 : 33; HH = nine ? 24 : 29; $("hive").classList.toggle("nine", nine);
    $("hive").innerHTML = ls.map(function (c, i) {
      return '<button type="button" class="hx' + (i === 0 ? " ctr" : "") + '" data-l="' + c + '" aria-label="' + (i === 0 ? "Centre letter " : "Letter ") + c + '" style="left:' + POS[i][0] + "%;top:" + POS[i][1] + '%">' + c + "</button>";
    }).join("") + '<svg class="trail" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true" focusable="false"><polyline id="mph-trail" points="" fill="none" vector-effect="non-scaling-stroke"/></svg>';
  }
  function drawEntry(shake) {
    var e = $("entry"), L = letters();
    e.innerHTML = cur.split("").map(function (c) { return '<span class="' + (c === P.centre ? "c" : L.indexOf(c) < 0 ? "x" : "") + '">' + c + "</span>"; }).join("") + '<span class="cursor"></span>';
    if (shake) { e.classList.remove("shake"); void e.offsetWidth; e.classList.add("shake"); }
    pkSync();
  }
  function render() {
    if (!P) return;
    var r = rankIdx(st.score), pct = Math.min(100, P.max ? st.score / P.max * 100 / 0.7 * 1 : 0);
    $("rank").textContent = st.found.length === P.words.length ? TOP : RANKS[r][0];
    var ti = targetIdx(), tp = Math.ceil(P.max * RANKS[ti][1] / 100), hit = r >= ti;
    $("score").textContent = st.score + " pts \u00b7 " + (hit ? "\u2705 Target hit \u00b7 " : "Target " + RANKS[ti][0] + " (" + tp + ") \u00b7 ") + "Genius " + Math.ceil(P.max * 0.7);
    $("bar").style.width = Math.min(100, st.score / (P.max * 0.7) * 100) + "%";
    $("ticks").innerHTML = RANKS.map(function (x, i) { return '<span class="' + (i <= r ? "on" : "") + (i === ti ? " tgt" : "") + '" title="' + x[0] + (i === ti ? " (today\u2019s target)" : "") + '"></span>'; }).join("");
    var nMed = st.found.filter(function (w) { return P.medical.indexOf(w) >= 0; }).length;
    $("fcount").textContent = "You have found " + st.found.length + " word" + (st.found.length === 1 ? "" : "s") + (nMed ? " \u00b7 " + nMed + (NORMIE ? " theme" : " medical") : "");
    var showAll = (!isLive() && st.reveal) || st.gaveUp;
    // 17 Dec 2026 (owner): when the words are revealed they sit above the result panel, so the
    // end-of-game scroll has to anchor here or it lands past them (same fix as Comorbix).
    if (showAll) $("found").setAttribute("data-mwreveal", "1"); else $("found").removeAttribute("data-mwreveal");
    hintUI();
    var list = (showAll ? P.words : st.found.slice().sort());
    $("words").innerHTML = list.map(function (w) {
      var cls = (P.medical.indexOf(w) >= 0 ? "med " : "") + (P.pangrams.indexOf(w) >= 0 ? "pan " : "") + (st.found.indexOf(w) < 0 ? "miss" : "");
      return '<span class="' + cls + '">' + w.toLowerCase() + (P.medical.indexOf(w) >= 0 ? MK : "") + "</span>";
    }).join("") || '<span class="miss">Nothing yet. The clock is ticking' + (NORMIE ? "" : ", doctor") + '.</span>';
    renderResult(nMed);
  }
  // hints: the first two letters and length of a word you haven't found (pangrams first, then medical, then the longest)
  function nextHint() {
    var H = st.hints || [], left = P.words.filter(function (w) { return st.found.indexOf(w) < 0 && H.indexOf(w) < 0; });
    left.sort(function (a, b) { var pa = P.pangrams.indexOf(a) >= 0, pb = P.pangrams.indexOf(b) >= 0, ma = P.medical.indexOf(a) >= 0, mb = P.medical.indexOf(b) >= 0;
      return (pb - pa) || (mb - ma) || (b.length - a.length); });
    return left[0] || null;
  }
  function hintUI() {
    var H = (st.hints || []).filter(function (w) { return st.found.indexOf(w) < 0; });
    $("hints").hidden = !H.length || st.gaveUp;
    $("hints").innerHTML = H.map(function (w) { return "<p>\ud83d\udca1 A " + w.length + "-letter " + (P.pangrams.indexOf(w) >= 0 ? "pangram" : P.medical.indexOf(w) >= 0 ? (NORMIE ? "theme word" : "medical word") : "word") + " starting <b>" + w.slice(0, 2).toUpperCase() + "\u2026</b></p>"; }).join("");
    $("tools").hidden = !!st.gaveUp;
    // 17 Dec 2026 (owner): after Give up the hive and its controls do nothing, and they pushed the
    // result and the Next button a full screen below the answers. Put the game away when it's over.
    if (st.gaveUp) ["entry", "hive", "ctrls", "pkrow", "pkform"].forEach(function (id) { var e = $(id); if (e) e.hidden = true; });
    $("hint").disabled = !nextHint() || H.length >= 3;
    // 4 Dec 2026: "Done for today" sits next to Hint (it was hidden under the keyboard), so players can bank the day and move on
    var d2 = $("done2"); d2.hidden = !(isLive() && !st.done && st.found.length);
    if (!d2._w) {
      d2._w = 1;
      d2.onclick = function () {
        if (!d2._sure) { d2._sure = 1; d2.textContent = "Bank " + rankNow() + "? Tap again"; setTimeout(function () { d2._sure = 0; d2.textContent = "\u2713 Done for today"; }, 3000); return; }
        d2._sure = 0; bankDay();
      };
    }
  }
  // rk used to be a local inside renderResult; the Done button needs it too.
  function rankNow() { return st.found.length === P.words.length ? TOP : RANKS[rankIdx(st.score)][0]; }

  function bankDay() {
    recordPlay(); st.done = true; st.win = false; st.banked = true; put(KEY, st);
    say("Banked: " + rankNow() + ". See you at midnight."); render();
  }

  function renderResult(nMed) {
    var r = $("result");
    // 17 Dec 2026 (owner): giving up with no words found left the result panel hidden, so the shared
    // Next bar had nothing to anchor to and the game ended with no result and no Next button at all.
    if (!st.found.length && !st.done) { r.hidden = true; return; }
    var rk = rankNow();
    var share = NAME + " #" + P.number + (isLive() ? "" : " (archive)") + " \u00b7 " + P.difficulty + " " + ICON[P.difficulty]  + "\nRank: " + rk + ((st.hints || []).length ? " \u00b7 \ud83d\udca1" + st.hints.length : "") + " \u00b7 " + st.found.length + " word" + (st.found.length === 1 ? "" : "s") + (NORMIE ? (P.theme ? " \u00b7 " + nMed + " \u2b50 theme" : "") : " \u00b7 " + nMed + " medical") + "\nmaladywise.com";
    r.hidden = false;
    r.innerHTML = '<pre id="mph-share">' + esc(share) + '</pre><div style="display:flex;gap:8px;flex-wrap:wrap"><button class="btn solid" type="button" id="mph-copy">Copy result</button>' +
      (!isLive() ? '<button class="btn" type="button" id="mph-reveal">' + (st.reveal ? "Hide answers" : "Reveal all answers") + "</button>" : "") +
      // "Done for today" (24 Nov 2026): most players stop before Genius, so let them bank the day. It counts as played
      // (streak, home tick, live count); Genius still counts as the win, and they can keep finding words afterwards.
      // 25 Dec 2026 (owner): there were two "Done for today" buttons, this one and the toolbar
      // one beside Hint, which only clicked this. One is enough, and the toolbar is where it is
      // seen; bankDay() below now holds the behaviour.
      "</div>" +
      (isLive() && st.done && !st.win && !st.gaveUp ? '<p class="mph-donenote" style="margin:8px 0 0;font-size:13px;opacity:.8">Banked as ' + rk + ". Keep going if you like: Genius still counts.</p>" : "");
    $("copy").onclick = function () {
      var b = this;
      function selx() { var rg = document.createRange(); rg.selectNodeContents($("share")); var w = getSelection(); w.removeAllRanges(); w.addRange(rg); b.textContent = "Selected. Copy it"; }
      try { navigator.clipboard.writeText(share).then(function () { b.textContent = "Copied"; }, selx); } catch (e) { selx(); }
    };
    if ($("reveal")) $("reveal").onclick = function () { st.reveal = !st.reveal; put(KEY, st); $("found").open = true; render(); };
  }
  function tick() {
    var t = "New letters at midnight, Sydney time.";
    try { var p = new Intl.DateTimeFormat("en-GB", { timeZone: "Australia/Sydney", hour: "2-digit", minute: "2-digit", hour12: false }).format(new Date()).split(":").map(Number);
      var left = 1440 - (p[0] * 60 + p[1]); t = "New letters in " + Math.floor(left / 60) + "h " + (left % 60) + "m. Go stretch your hamstrings."; } catch (e) {}
    $("next").textContent = t;
  }

  // ---------- play ----------
  function recordPlay() {
    if (!isLive() || stats.last === today) return;
    var yest = stats.last && dayNum(today) - dayNum(stats.last) === 1;
    stats.played++; stats.streak = yest ? stats.streak + 1 : 1; stats.best = Math.max(stats.best, stats.streak); stats.last = today; put(SKEY, stats);
  }
  var clearT;
  function fail(m) { say(m); drawEntry(true); var was = cur; clearTimeout(clearT); clearT = setTimeout(function () { if (cur === was) { cur = ""; drawEntry(); } }, 450); }
  function submit() {
    if (st.gaveUp) { say("Answers are out. New hive at midnight."); cur = ""; drawEntry(); return; }
    var w = cur; if (!P) return;
    var sw = window.MW_swear && MW_swear(w); if (sw) { fail(sw); return; }
    if (w.length < MIN()) { fail(MIN() === 5 ? pick(SASS.short5) : pick(SASS.short)); return; }
    var L = letters();
    if (w.split("").some(function (c) { return L.indexOf(c) < 0; })) { fail(pick(SASS.bad)); return; }
    if (w.indexOf(P.centre) < 0) { fail(pick(SASS.centre)); return; }
    if (st.found.indexOf(w) >= 0) { fail(pick(SASS.dupe)); return; }
    if (P.words.indexOf(w) < 0) { fail(pick(SASS.not)); return; }
    var before = rankIdx(st.score), pts = points(w);
    st.found.push(w); st.score += pts; cur = "";
    if (st.found.length === 1) recordPlay();
    var after = rankIdx(st.score), m;
    if (P.pangrams.indexOf(w) >= 0) m = SASS.pan;
    else if (w.length >= 8) m = pick(SASS.long[Math.min(w.length, 11)]) + (P.medical.indexOf(w) >= 0 ? MK + " Double." : "");
    else if (P.medical.indexOf(w) >= 0) m = pick(SASS.med);
    else m = pick(SASS.good);
    m += " +" + pts;
    if (after > before) {
      m = after === RANKS.length - 1 ? (P.difficulty === "Einstein" ? SASS.ein : SASS.genius) : m + " " + SASS.rank(RANKS[after][0]) + (before < targetIdx() && after >= targetIdx() ? " \ud83c\udfaf Today\u2019s target hit. Genius is the bonus round." : "");
      if (isLive()) {
        if (after > (st.rank || 0)) { stats.dist[after]++; if (st.rank) stats.dist[st.rank]--; put(SKEY, stats); }
        // Hitting today's target banks the day (27 Nov 2026): counts as played on the home page and live count; Genius stays the win.
        if (after >= targetIdx() && !st.done) { st.done = true; st.win = false; st.banked = true; }
        if (after === RANKS.length - 1 && !st.win) {
          st.done = true; st.win = true; stats.wins++; put(SKEY, stats);
          if (P.difficulty === "Einstein" && !(st.hints || []).length) { var tro = load(PFX + "mw-einstein", []); if (!tro.some(function (t) { return t.g === "morphemia" && t.d === today; })) { tro.push({ g: "morphemia", d: today }); put(PFX + "mw-einstein", tro); } }
        }
      }
      st.rank = after;
    }
    if (st.found.length === P.words.length) m = "Every word. " + TOP + ". Absolutely unhinged.";
    put(KEY, st); say(m); drawEntry(); render();
  }
  $("hint").onclick = function () { this.blur(); if (st.gaveUp) return; var w = nextHint(); if (!w) return; (st.hints = st.hints || []).push(w); put(KEY, st); say(""); render(); };
  $("give").onclick = function () {
    var b = this; b.blur(); if (st.gaveUp) return;
    if (!b._sure) { b._sure = 1; b.textContent = "Sure? Tap again"; b.classList.add("sure"); setTimeout(function () { b._sure = 0; b.textContent = "Give up and show answers"; b.classList.remove("sure"); }, 3000); return; }
    st.gaveUp = true; if (!st.found.length && isLive()) recordPlay();
    var was = st.done; st.done = true; if (!was) st.win = false;
    put(KEY, st); $("found").open = true; say("Here's every word. Missed ones are greyed out."); render();
  };
  function press(k) {
    if (!P) return;
    if (k === "enter") { submit(); return; }
    if (k === "back") { cur = cur.slice(0, -1); drawEntry(); return; }
    if (/^[A-Z]$/.test(k) && cur.length < 19) { if (clearT && $("entry").classList.contains("shake")) { clearTimeout(clearT); clearT = null; cur = ""; $("entry").classList.remove("shake"); } cur += k; say(""); drawEntry(); }
  }
  $("hive").addEventListener("click", function (e) { if (slid) { slid = false; return; } var b = e.target.closest(".hx"); if (b) { press(b.getAttribute("data-l")); b.blur(); } });

  // ---------- slide to spell ----------
  // Drag across hexes to build a word. Back onto the previous hex = undo. Re-enter a hex or pause ~350 ms on it = letter again.
  // Release submits if 4+ letters. Plain taps fall through to the click handler above (screen readers use click too).
  var HW = 33, HH = 29, DWELL = 350, JIT = 8, sl = null, slid = false;
  function hexEls() { return $("hive").querySelectorAll(".hx"); }
  function geo() { // re-measured on every move: the message line above can reflow mid-swipe
    var r = $("hive").getBoundingClientRect(); sl.rect = r;
    sl.c = POS.map(function (p) { return { x: r.left + (p[0] + HW / 2) / 100 * r.width, y: r.top + (p[1] + HH / 2) / 100 * r.height }; });
  }
  function hexAt(x, y) {
    var w = sl.rect.width, best = -1, bd = 1e9, i, d;
    if (sl.cur >= 0 && Math.hypot(x - sl.c[sl.cur].x, y - sl.c[sl.cur].y) < w * 0.17) return sl.cur; // hysteresis: stay put on jitter
    for (i = 0; i < POS.length; i++) { d = Math.hypot(x - sl.c[i].x, y - sl.c[i].y); if (d < bd) { bd = d; best = i; } }
    return bd < w * 0.14 ? best : -1;
  }
  function drawTrail(x, y) {
    var t = $("trail"); if (!t || !sl) return;
    var pts = sl.nodes.map(function (n) { return (POS[n][0] + HW / 2) + "," + (POS[n][1] + HH / 2); });
    if (pts.length && x != null) pts.push(((x - sl.rect.left) / sl.rect.width * 100).toFixed(1) + "," + ((y - sl.rect.top) / sl.rect.height * 100).toFixed(1));
    t.setAttribute("points", pts.join(" "));
    var els = hexEls(); for (var i = 0; i < els.length; i++) els[i].classList.toggle("on", sl.nodes.indexOf(i) >= 0);
  }
  function addHex(h, pulse) {
    if (cur.length >= 19) return;
    if (clearT && $("entry").classList.contains("shake")) { clearTimeout(clearT); clearT = null; cur = ""; $("entry").classList.remove("shake"); }
    cur += [P.centre].concat(outer)[h]; sl.nodes.push(h); say(""); drawEntry();
    if (pulse) { var b = hexEls()[h]; if (b) { b.classList.remove("pulse"); void b.offsetWidth; b.classList.add("pulse"); } }
  }
  function armDwell(x, y) {
    clearTimeout(sl.dw); sl.ax = x; sl.ay = y;
    var h = sl.cur; if (h < 0) return;
    sl.dw = setTimeout(function () {
      if (!sl || sl.cur !== h) return;
      if (!sl.on) startSlide(true); else addHex(h, true);
      drawTrail(sl.x, sl.y);
    }, DWELL);
  }
  function startSlide(pulse) {
    sl.on = true;
    try { $("hive").setPointerCapture(sl.id); } catch (x) {}
    addHex(sl.start, pulse);
  }
  function enterHex(h) {
    var n = sl.nodes, last = n[n.length - 1], j = n.length - 1;
    while (j >= 0 && n[j] === last) j--;
    if (j >= 0 && n[j] === h) { while (n.length && n[n.length - 1] === last) { n.pop(); cur = cur.slice(0, -1); } say(""); drawEntry(); }
    else addHex(h, false);
  }
  $("hive").addEventListener("pointerdown", function (e) {
    slid = false;
    if (!P || sl || (e.pointerType === "mouse" && e.button !== 0)) return;
    var b = e.target.closest(".hx"); if (!b) return;
    sl = { id: e.pointerId, start: Array.prototype.indexOf.call(hexEls(), b), cur: -1, on: false, nodes: [], x: e.clientX, y: e.clientY };
    geo(); sl.cur = sl.start;
    armDwell(e.clientX, e.clientY);
  });
  document.addEventListener("pointermove", function (e) {
    if (!sl || e.pointerId !== sl.id) return;
    sl.x = e.clientX; sl.y = e.clientY; geo();
    var h = hexAt(e.clientX, e.clientY);
    if (h !== sl.cur) {
      var was = sl.cur; sl.cur = h;
      if (!sl.on) { startSlide(false); if (h >= 0 && h !== was) enterHex(h); }
      else if (h >= 0) enterHex(h);
      armDwell(e.clientX, e.clientY);
    } else if (Math.hypot(e.clientX - sl.ax, e.clientY - sl.ay) > JIT) armDwell(e.clientX, e.clientY);
    if (sl.on) { e.preventDefault(); drawTrail(e.clientX, e.clientY); }
  }, { passive: false });
  function endSlide(e) {
    if (!sl || e.pointerId !== sl.id) return;
    var d = sl; clearTimeout(d.dw); sl = null;
    if (!d.on) return; // a plain tap: the click handler adds the letter
    slid = true;
    try { $("hive").releasePointerCapture(d.id); } catch (x) {}
    var t = $("trail"); if (t) t.setAttribute("points", "");
    Array.prototype.forEach.call(hexEls(), function (b) { b.classList.remove("on"); });
    if (e.type === "pointerup" && cur.length >= MIN()) submit();
  }
  document.addEventListener("pointerup", endSlide); document.addEventListener("pointercancel", endSlide);
  $("del").onclick = function () { press("back"); };
  $("enter").onclick = function () { press("enter"); };
  $("shuf").onclick = function () { for (var i = outer.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = outer[i]; outer[i] = outer[j]; outer[j] = t; } drawHive(); };
  document.addEventListener("keydown", function (e) {
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    var t = e.target && e.target.tagName; if (t === "INPUT" || t === "TEXTAREA") return;
    if (document.querySelector(".scrim")) return;
    var g = document.getElementById("game"); if (g && g.hidden) return;
    if (e.key === "Enter") { press("enter"); e.preventDefault(); }
    else if (e.key === "Backspace") press("back");
    else if (e.key === " ") { $("shuf").click(); e.preventDefault(); }
    else if (/^[a-zA-Z]$/.test(e.key)) press(e.key.toUpperCase());
  });

  // ---------- phone keyboard ----------
  // Real <input> so the phone's own keyboard (incl. glide typing) can be used. Mirrors `cur`; shared pref "mw-phonekb".
  var pkOn = false, pkComp = false, pkIn = $("pkin");
  try { pkOn = localStorage.getItem("mw-phonekb") === "1"; } catch (e) {}
  function pkSync() { if (pkOn && !pkComp && pkIn.value.toUpperCase() !== cur) pkIn.value = cur; }
  function pkApply(focus) {
    $("pkform").hidden = !pkOn; $("pktog").setAttribute("aria-pressed", pkOn ? "true" : "false");
    $("pktog").classList.toggle("on", pkOn); root.classList.toggle("pkon", pkOn);
    if (pkOn) { pkIn.value = cur; if (focus) pkIn.focus(); } else pkIn.blur();
  }
  function pkInput() {
    if (!P) { pkIn.value = ""; return; }
    var L = letters(), v = pkIn.value.toUpperCase().split("").filter(function (c) { return L.indexOf(c) >= 0; }).join("").slice(0, 19);
    if (clearT && $("entry").classList.contains("shake")) {
      clearTimeout(clearT); clearT = null; $("entry").classList.remove("shake");
      v = v.indexOf(cur) === 0 ? v.slice(cur.length) : v;
    }
    if (v !== cur) { cur = v; say(""); }
    drawEntry();
  }
  pkIn.addEventListener("input", pkInput);
  pkIn.addEventListener("compositionstart", function () { pkComp = true; });
  pkIn.addEventListener("compositionend", function () { pkComp = false; pkInput(); });
  $("pkform").addEventListener("submit", function (e) { e.preventDefault(); pkComp = false; pkInput(); press("enter"); pkSync(); });
  $("pktog").onclick = function () { pkOn = !pkOn; try { localStorage.setItem("mw-phonekb", pkOn ? "1" : "0"); } catch (e) {} pkApply(true); };
  $("entry").addEventListener("click", function () { if (pkOn) pkIn.focus(); });
  pkApply(false);

  // ---------- load ----------
  var cache = {};
  function month(m) {
    if (!cache[m]) cache[m] = fetch(BASE + PDIR + m + ".json", { cache: "no-cache" }).then(function (r) { return r.ok ? r.json() : []; }).catch(function () { return []; });
    return cache[m];
  }
  function prevMonth(m) { var p = m.split("-").map(Number); p[1]--; if (!p[1]) { p[1] = 12; p[0]--; } return p[0] + "-" + ("0" + p[1]).slice(-2); }
  var EIN = '<svg viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><ellipse cx="12" cy="12" rx="10" ry="4"/><ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(120 12 12)"/><circle cx="12" cy="12" r="1.8" fill="currentColor"/></svg>';
  function show(date) {
    today = date; loadDay(); cur = ""; P = null; say("");
    return month(date.slice(0, 7)).then(function (list) {
      P = list.filter(function (x) { return x.date === date; })[0] || null;
      var parts = root.querySelectorAll(".rank,.found,.entry,.hive,.ctrls,.legend,.pk");
      Array.prototype.forEach.call(parts, function (x) { x.hidden = !P; });
      if (!P) {
        $("result").hidden = true;
        if (NORMIE && window.MW_noNormie) $("msg").innerHTML = MW_noNormie("letters");
        else say("Today's letters are still in triage. Back tomorrow.");
        renderArchive(); return;
      }
      if (NORMIE) P.medical = P.theme ? P.theme.words : []; else if (!P.medical) P.medical = [];
      if (NORMIE) { $("legs").innerHTML = (P.theme ? "\u2b50 Today\u2019s theme: <b>" + P.theme.name + "</b>. Theme words score double. " : "") + "Long words earn bonuses. <u>Scoring</u>"; $("legt").hidden = !P.theme; }
      outer = P.outer.split("");
      root.classList.toggle("max", isMax());
      var gtp = document.querySelector(".gtitle p"); if (gtp) { if (!gtp.dataset.base) gtp.dataset.base = gtp.textContent; gtp.textContent = isMax() ? gtp.dataset.base.replace(/^Seven letters/, "Nine letters") : gtp.dataset.base; }
      $("eyebrow").textContent = (isLive() ? (isMax() ? "Morphemia Max" : "Morphemia") : "Archive") + " \u00b7 #" + P.number + " \u00b7 " + nice(date);
      var b = $("badge"); b.hidden = false; b.className = "badge " + P.difficulty; b.innerHTML = (P.difficulty === "Einstein" ? EIN : "") + P.difficulty;
      root.classList.toggle("einstein", P.difficulty === "Einstein");
      if (!isLive()) say("Archive puzzle. Doesn't count towards your streak.");
      drawHive(); drawEntry(); render(); renderArchive();
    });
  }
  function renderArchive() {
    var m = REAL.slice(0, 7);
    Promise.all([month(prevMonth(m)), month(m)]).then(function (ls) {
      var past = [].concat(ls[0], ls[1]).filter(function (x) { return x.date < REAL; }).reverse();
      var rows = past.map(function (x) {
        var s = load(PFX + "mph-day-" + x.date, null), mark = s && s.found && s.found.length ? " \u00b7 " + s.found.length + " words" : "";
        return '<button type="button" class="arow' + (x.date === today ? " on" : "") + '" data-d="' + x.date + '"><span>#' + x.number + " \u00b7 " + nice(x.date) + mark + '</span><span class="badge ' + x.difficulty + '">' + x.difficulty + "</span></button>";
      }).join("");
      var back = isLive() ? "" : '<button type="button" class="btn" id="mph-back">Back to today</button>';
      $("alist").innerHTML = back + (rows || "<p class=\"note\">No past puzzles yet. Today is #1. You\u2019re early.</p>");
      Array.prototype.forEach.call($("alist").querySelectorAll(".arow"), function (b) { b.onclick = function () { show(b.getAttribute("data-d")); root.scrollIntoView({ behavior: "smooth" }); }; });
      if ($("back")) $("back").onclick = function () { show(REAL); root.scrollIntoView({ behavior: "smooth" }); };
    });
  }
  window.MW_openArchive = function () { var d = $("archive"); d.open = true; d.scrollIntoView({ behavior: "smooth", block: "start" }); };
  tick(); setInterval(tick, 60000); show(today);
})();
