/* Toxiquest (daily, from 4 Dec 2026): one poisoning mystery a day, played like Dxtective.
   A patient (one of our mascots) is unwell. Six clues, hardest first. Pick the culprit from the suspects;
   each wrong pick reveals the next clue. Solve on clue 1 = best score. Then the treating team's plan, recovery and a safety tip.
   Days: puzzles/YYYY-MM.json [{date, number, difficulty, case}]. Cases: bank.json {cases: {id: {...}}} (see its _about).
   Storage: tq-stats, tq-day-YYYY-MM-DD (shell watches tq-day- for "done"). Medical only. */
(function () {
  "use strict";
  var script = document.currentScript, BASE = new URL(".", script.src).href, BUILD = "7", OPEN = "2026-12-01";
  var root = document.getElementById("tq");
  if (!document.querySelector("link[data-tq]")) { var l = document.createElement("link"); l.rel = "stylesheet"; l.href = BASE + "tq.css?v=" + BUILD; l.setAttribute("data-tq", ""); document.head.appendChild(l); }
  root.innerHTML =
    '<div class="wrap">' +
    ' <div class="head"><span class="eyebrow" id="tq-eyebrow">Toxiquest</span><span class="badge" id="tq-badge" hidden></span></div>' +
    ' <section class="card" id="tq-card"></section>' +
    ' <ol class="clues" id="tq-clues"></ol>' +
    ' <div class="msg" id="tq-msg" aria-live="polite"></div>' +
    ' <p class="ask" id="tq-ask">Who’s the culprit?</p>' +
    ' <div class="sus" id="tq-sus"></div>' +
    ' <button type="button" class="btn ghost" id="tq-more">Show the next clue (costs a point)</button>' +
    ' <div class="result" id="tq-result" hidden></div>' +
    ' <p class="note" id="tq-nextday"></p>' +
    ' <details class="archive" id="tq-archive"><summary>Past cases</summary><div class="alist" id="tq-alist"></div></details>' +
    ' <p class="note">Fictional cases for learning, not medical advice. Poisons Information Centre 13 11 26 (Australia). Emergency 000.</p>' +
    "</div>";
  var $ = function (id) { return document.getElementById("tq-" + id); };

  function sydToday() { try { return new Intl.DateTimeFormat("en-CA", { timeZone: "Australia/Sydney", year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date()); } catch (e) { return new Date().toISOString().slice(0, 10); } }
  function dayNum(d) { var p = d.split("-").map(Number); return Math.floor(Date.UTC(p[0], p[1] - 1, p[2]) / 864e5); }
  function nice(d) { return new Date(dayNum(d) * 864e5).toLocaleDateString("en-AU", { weekday: "short", day: "numeric", month: "short", timeZone: "UTC" }); }
  function load(k, d) { try { var v = JSON.parse(localStorage.getItem(k)); return v || d; } catch (e) { return d; } }
  function put(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function pick(a) { return a[Math.floor(Math.random() * a.length)]; }
  var REAL = sydToday(), qd = new URLSearchParams(location.search).get("date");
  var today = (qd && /^\d{4}-\d{2}-\d{2}$/.test(qd)) ? qd : REAL;
  function isLive() { return today === REAL; }
  var SKEY = "tq-stats", stats = load(SKEY, { played: 0, wins: 0, streak: 0, best: 0, last: null, dist: [0, 0, 0, 0, 0, 0, 0] });
  var KEY, st, D = null, C = null, BANK = null;
  function loadDay() { KEY = "tq-day-" + today; st = load(KEY, { shown: 1, wrong: [], done: false, win: false }); }
  loadDay();

  var SASS = {
    wrong: ["Not guilty. The real culprit is still at large.", "Wrong suspect. They’re lawyering up.", "Bold accusation. Incorrect, but bold.", "That one has an alibi.", "Close, but the evidence disagrees."],
    win: ["Case closed on clue 1. Are you the toxicologist?", "Two clues. Frankly showing off.", "Three clues. Sharp detective work.", "Four clues. Steady and safe.", "Five clues. A nervous win, but a win.", "Last clue. A buzzer-beater."],
    lose: ["The poison wins today. The team cracked it, though.", "Out of clues. Read the plan: it’s a free lesson.", "Stumped. Even toxicologists ring a colleague."]
  };
  function say(t) { var m = $("msg"); m.textContent = t; m.classList.remove("pop"); void m.offsetWidth; if (t) m.classList.add("pop"); }
  // 5 Dec 2026: the mascot shows what is actually wrong, not a row of sleeping z's on every case.
  var MOODS = {
    sleepy:   ['<span class="mk zz" aria-hidden="true">z<b>z</b><i>z</i></span>', "asleep"],
    pain:     ['<span class="mk tears" aria-hidden="true"><b>\u25cf</b><i>\u25cf</i></span>', "in pain"],
    fever:    ['<span class="mk fev" aria-hidden="true">\u{1f321}\ufe0f</span>', "feverish"],
    sweaty:   ['<span class="mk drops" aria-hidden="true"><b>\u25cf</b><i>\u25cf</i></span>', "sweating"],
    agitated: ['<span class="mk jit" aria-hidden="true">\u2248</span>', "agitated"],
    confused: ['<span class="mk conf" aria-hidden="true">?<b>?</b></span>', "confused"],
    queasy:   ['<span class="mk qz" aria-hidden="true">\u301c</span>', "queasy"]
  };
  function moodMark(m) { var x = MOODS[m] || MOODS.queasy; return x[0]; }
  function moodWord(m) { return (MOODS[m] || MOODS.queasy)[1]; }
  // 5 Dec 2026: the sick drawing wore the same shut-eyed, contented face on every case. The mascots all
  // use one idiom for a closed eye (a lower-lid bowl plus a lash line) and one for the mouth (a short
  // quadratic curve), so both can be restyled here to match the case's mood. Drawings are shared between
  // cases, so this runs per case at render time rather than being baked into the art.
  var EYE_RE = /<path d="M([\d.]+) ([\d.]+) a([\d.]+) \3 0 0 0 ([\d.]+) 0z" fill="(#[0-9A-Fa-f]{6})"\/>\s*<path d="M([\d.]+) \2 h([\d.]+)" stroke="\5" stroke-width="([\d.]+)"[^>]*\/>/g;
  var MOUTH_RE = /<path d="M([\d.]+) ([\d.]+)q([-\d.]+) ([-\d.]+) ([-\d.]+) 0" fill="none" stroke="(#[0-9A-Fa-f]{6})" stroke-width="([\d.]+)"[^>]*\/>/g;
  function f(x) { return (Math.round(x * 10) / 10) + ""; }
  var CAP = ' stroke-linecap="round" stroke-linejoin="round"';
  function eyeFor(mood, cx, cy, r, ink, w) {
    if (mood === "pain")
      return '<path d="M' + f(cx - r) + " " + f(cy - r * .75) + " L" + f(cx) + " " + f(cy) + " L" + f(cx + r) + " " + f(cy - r * .75) +
        '" fill="none" stroke="' + ink + '" stroke-width="' + f(w) + '"' + CAP + "/>" +
        '<path d="M' + f(cx - r) + " " + f(cy + r * .75) + " L" + f(cx) + " " + f(cy) + " L" + f(cx + r) + " " + f(cy + r * .75) +
        '" fill="none" stroke="' + ink + '" stroke-width="' + f(w) + '"' + CAP + "/>";
    if (mood === "fever" || mood === "sweaty" || mood === "queasy")
      return '<path d="M' + f(cx - r * .62) + " " + f(cy) + " a" + f(r * .62) + " " + f(r * .62) + " 0 0 0 " + f(r * 1.24) + ' 0z" fill="' + ink + '"/>' +
        '<path d="M' + f(cx - r * 1.05) + " " + f(cy) + " h" + f(r * 2.1) + '" stroke="' + ink + '" stroke-width="' + f(w) + '" fill="none"' + CAP + "/>" +
        '<path d="M' + f(cx - r) + " " + f(cy - r * 1.05) + "q" + f(r) + " " + f(-r * .55) + " " + f(r * 2) + ' 0" fill="none" stroke="' + ink + '" stroke-width="' + f(w * .7) + '"' + CAP + "/>";
    if (mood === "agitated")
      return '<circle cx="' + f(cx) + '" cy="' + f(cy - r * .1) + '" r="' + f(r * .95) + '" fill="#fff" stroke="' + ink + '" stroke-width="' + f(w * .55) + '"/>' +
        '<circle cx="' + f(cx) + '" cy="' + f(cy - r * .1) + '" r="' + f(r * .4) + '" fill="' + ink + '"/>' +
        '<path d="M' + f(cx - r) + " " + f(cy - r * 1.6) + " L" + f(cx + r) + " " + f(cy - r * 1.2) + '" stroke="' + ink + '" stroke-width="' + f(w * .7) + '" fill="none"' + CAP + "/>";
    if (mood === "confused")
      return '<path d="M' + f(cx + r * .1) + " " + f(cy - r * .35) + " a" + f(r * .35) + " " + f(r * .35) + " 0 1 1 " + f(-r * .35) + " " + f(r * .35) +
        " a" + f(r * .8) + " " + f(r * .8) + " 0 1 1 " + f(r * 1.2) + " " + f(-r * .7) +
        '" fill="none" stroke="' + ink + '" stroke-width="' + f(w * .78) + '"' + CAP + "/>";
    return null;
  }
  function mouthFor(mood, x, y, span, ink, w) {
    var a = Math.abs(span), q = a / 4;
    if (mood === "pain")
      return '<ellipse cx="' + f(x + span / 2) + '" cy="' + f(y + 1) + '" rx="' + f(a * .42) + '" ry="' + f(a * .34) + '" fill="' + ink + '"/>';
    if (mood === "queasy" || mood === "fever" || mood === "sweaty")
      return '<path d="M' + f(x) + " " + f(y) + "q" + f(q / 2) + " " + f(-q) + " " + f(q * 2) + " 0q" + f(q / 2) + " " + f(q) + " " + f(q * 2) +
        ' 0" fill="none" stroke="' + ink + '" stroke-width="' + f(w) + '"' + CAP + "/>";
    if (mood === "agitated")
      return '<path d="M' + f(x) + " " + f(y) + " l" + f(q) + " " + f(-q * .6) + " l" + f(q) + " " + f(q * .6) + " l" + f(q) + " " + f(-q * .6) +
        " l" + f(q) + " " + f(q * .6) + '" fill="none" stroke="' + ink + '" stroke-width="' + f(w) + '"' + CAP + "/>";
    if (mood === "confused")
      return '<path d="M' + f(x + a * .15) + " " + f(y) + "q" + f(a * .35) + " " + f(-a * .3) + " " + f(a * .7) + ' 0" fill="none" stroke="' + ink + '" stroke-width="' + f(w) + '"' + CAP + "/>";
    return null;
  }
  function face(svg, mood) {
    if (!mood || mood === "sleepy") return svg;
    svg = svg.replace(EYE_RE, function (m, x0, cy, r, _w2, ink, _lx, _lw, sw) {
      var out = eyeFor(mood, parseFloat(x0) + parseFloat(r), parseFloat(cy), parseFloat(r), ink, parseFloat(sw));
      return out || m;
    });
    return svg.replace(MOUTH_RE, function (m, x, y, _dx, _dy, span, ink, w) {
      var out = mouthFor(mood, parseFloat(x), parseFloat(y), parseFloat(span), ink, parseFloat(w));
      return out || m;
    });
  }
  function art(i) {
    var a = C.art || (C.art_from && BANK[C.art_from] && BANK[C.art_from].art) || ["", ""];
    var svg = a[i] || a[0] || "";
    if (i === 0) svg = face(svg, C.mood);
    return '<svg viewBox="0 0 120 120" aria-hidden="true">' + svg + "</svg>";
  }

  // 25 Dec 2026 (owner): every answer gets somewhere to read more. Our own fact sheet where
  // one exists, otherwise the LITFL Toxicology Library. Built by _scripts/tox_links.py into
  // toxiquest/links.json, so the link improves as sheets are written without touching this.
  var TOXLINKS = null;
  try {
    fetch(new URL("links.json", document.currentScript ? document.currentScript.src : location.href).href)
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (o) { if (o) { TOXLINKS = o; var h = document.querySelector(".tq-src"); if (h && C) h.outerHTML = sourceLink(C); } })
      .catch(function () {});
  } catch (e) {}

  // 25 Dec 2026 (owner): the link reads as the last sentence of the explanation box rather
  // than as a separate line, the same as Dxtective's. Inline, so it has to be a span.
  function sourceLink(C) {
    var e = C && C.answer && TOXLINKS ? TOXLINKS[C.answer] : null;
    if (!e) return '<span class="tq-src"></span>';
    var own = e.k === "sheet";
    return '<span class="tq-src"> <a class="dx-sheet" href="' + e.u + '"' + (own ? "" : ' target="_blank" rel="noopener"') + '>' +
      (own ? "Read the fact sheet \u203a" : e.k === "litfl" ? "Read it on LITFL \u203a" : "Look it up in the LITFL Toxicology Library \u203a") +
      "</a></span>";
  }

  function render() {
    var solved = st.done && st.win;
    $("card").innerHTML = '<div class="chead"><span>' + esc(C.file || "Case file") + "</span></div>" +
      '<div class="pt"><div class="pic' + (solved ? " well" : " sick " + (C.mood || "queasy")) + '">' + art(solved ? 1 : 0) + (solved ? "" : moodMark(C.mood)) + "</div>" +
      '<p class="note1">' + esc(C.note) + "</p></div>";
    var n = st.done ? 6 : st.shown;
    $("clues").innerHTML = C.clues.slice(0, n).map(function (c, i) { return '<li class="' + (i === st.shown - 1 && !st.done ? "new" : "") + '"><span class="k">' + esc(c[0]) + "</span><p>" + esc(c[1]) + "</p></li>"; }).join("") +
      (n < 6 ? '<li class="lock"><span class="k">Clue ' + (n + 1) + '</span><p>' + (6 - n) + " more clue" + (6 - n === 1 ? "" : "s") + " hidden</p></li>" : "");
    $("sus").innerHTML = C.suspects.map(function (s) {
      var out = st.wrong.indexOf(s.n) >= 0, win = st.done && s.n === C.ans;
      return '<button type="button" data-n="' + s.n + '" class="' + (out ? "out" : "") + (win ? " win" : "") + '"' + (st.done || out ? " disabled" : "") + '><span class="n">' + s.n + "</span><span>" + esc(s.name) + "</span></button>";
    }).join("");
    $("ask").hidden = st.done; $("more").hidden = st.done || st.shown >= 6;
    renderResult();
  }
  function renderResult() {
    var r = $("result"); if (!st.done) { r.hidden = true; return; }
    var used = st.win ? st.shown : 7, stars = st.win ? (used <= 2 ? 3 : used <= 4 ? 2 : 1) : 0;
    var share = "Toxiquest #" + D.number + (isLive() ? "" : " (archive)") + " · " + D.difficulty + " ☠️ " + (st.win ? used + "/6" : "X/6") + "\n" + "🟥".repeat(Math.max(0, (st.win ? used : 6) - (st.win ? 1 : 0))) + (st.win ? "🟩" : "") + "\nmaladywise.com/toxiquest/";
    var pct = stats.played ? Math.round(stats.wins / stats.played * 100) : 0, max = Math.max.apply(null, stats.dist.concat([1]));
    r.hidden = false;
    // The countdown was hidden outright once the answer showed, leaving a live, ticking element at zero
    // height. It is worth reading at exactly that moment, so move it to the end of the page instead of
    // leaving it in the gap between the card and the Next button. 11 Dec 2026 (owner).
    var nd = $("nextday"); if (nd && nd.parentNode) nd.parentNode.appendChild(nd);
    r.innerHTML = '<p class="verdict ' + (st.win ? "ok" : "no") + '">' + (st.win ? "Case closed " + "★".repeat(stars) + "☆".repeat(3 - stars) : "Case unsolved") + "</p>" +
      '<h2 class="tq-ans">' + esc(C.answer) + (st.win ? ' <span class="tq-tick" aria-label="Correct">\u2713</span>' : "") + "</h2>" +
      '<p class="tox">' + esc(C.toxin) + "</p>" +
      '<div class="box"><p>' + C.win + sourceLink(C) + "</p></div>" +
      '<div class="box plan"><p class="lab">' + (C.team || "The treatment plan") + "</p><p>" + C.plan + "</p></div>" +
      '<details class="rmore"><summary>Stay safe, stats and share</summary>' +
      (C.tip ? '<div class="box tip"><p class="lab">Stay safe</p><p>' + esc(C.tip) + "</p></div>" : "") +
      '<div class="stats"><div><b>' + stats.played + '</b><span>Played</span></div><div><b>' + pct + '</b><span>Win %</span></div><div><b>' + stats.streak + '</b><span>Streak</span></div><div><b>' + stats.best + "</b><span>Best</span></div></div>" +
      '<div class="dist">' + stats.dist.map(function (c, i) { return "<div><span>" + (i < 6 ? i + 1 : "X") + '</span><i class="' + ((st.win ? used - 1 : 6) === i && isLive() ? "me" : "") + '" style="width:' + Math.max(8, Math.round(c / max * 100)) + '%">' + c + "</i></div>"; }).join("") + "</div>" +
      '<pre id="tq-share">' + esc(share) + '</pre><button class="btn" type="button" id="tq-copy">Copy result</button></details>';
    $("copy").onclick = function () { var b = this; try { navigator.clipboard.writeText(share).then(function () { b.textContent = "Copied"; }); } catch (e) {} };
  }
  function finish(win) {
    st.done = true; st.win = win; put(KEY, st);
    if (isLive() && stats.last !== today) {
      var yest = stats.last && dayNum(today) - dayNum(stats.last) === 1;
      stats.played++; if (win) stats.wins++;
      stats.streak = win ? (yest ? stats.streak + 1 : 1) : 0; stats.best = Math.max(stats.best, stats.streak);
      stats.dist[win ? st.shown - 1 : 6]++; stats.last = today; put(SKEY, stats);
    }
    say(win ? SASS.win[st.shown - 1] : pick(SASS.lose));
    render();
    // 5 Dec 2026: the celebration overlay sits on top for a few seconds, so scroll once it has gone,
    // and land the answer just under the sticky header rather than behind it.
    (function () {
      var tries = 0;
      function go() {
        if (document.querySelector("div.cb") && tries++ < 40) return setTimeout(go, 300);
        var el = $("result"); if (el) el.scrollIntoView({ behavior: "smooth", block: "start" });
      }
      setTimeout(go, 250);
    })();
  }
  $("sus").addEventListener("click", function (e) {
    var b = e.target.closest("button"); if (!b || b.disabled || st.done || !C) return;
    var n = +b.getAttribute("data-n");
    if (n === C.ans) { finish(true); return; }
    st.wrong.push(n);
    var why = C.why && C.why[n];
    if (st.shown >= 6) { put(KEY, st); finish(false); return; }
    st.shown++; put(KEY, st); render(); say((why ? why + " " : pick(SASS.wrong) + " ") + "Next clue unlocked.");
  });
  $("more").addEventListener("click", function () { if (st.done || st.shown >= 6) return; st.shown++; put(KEY, st); say(""); render(); });

  var cache = {};
  function month(m) { if (!cache[m]) cache[m] = fetch(BASE + "puzzles/" + m + ".json", { cache: "no-cache" }).then(function (r) { return r.ok ? r.json() : []; }).catch(function () { return []; }); return cache[m]; }
  function bank() { if (!bank.p) bank.p = fetch(BASE + "bank.json?v=" + BUILD).then(function (r) { return r.json(); }).then(function (j) { BANK = j.cases || {}; return BANK; }); return bank.p; }
  function prevMonth(m) { var p = m.split("-").map(Number); p[1]--; if (!p[1]) { p[1] = 12; p[0]--; } return p[0] + "-" + ("0" + p[1]).slice(-2); }
  function show(date) {
    today = date; loadDay(); D = null; C = null;
    return Promise.all([month(date.slice(0, 7)), bank()]).then(function (r) {
      D = r[0].filter(function (x) { return x.date === date; })[0] || null; C = D && BANK[D.case];
      if (!C) { ["sus", "more", "ask", "result"].forEach(function (k) { $(k).hidden = true; }); $("clues").innerHTML = ""; $("card").innerHTML = '<p class="empty">Today’s case is still being written up. Back tomorrow.</p>'; renderArchive(); return; }
      ["sus"].forEach(function (k) { $(k).hidden = false; });
      $("eyebrow").textContent = (isLive() ? "Toxiquest" : "Archive") + " · #" + D.number + " · " + nice(date);
      var bd = $("badge"); bd.hidden = false; bd.className = "badge " + D.difficulty; bd.textContent = D.difficulty;
      say(""); if (!isLive()) say(st.done ? "Archive case. Already done." : "Archive case. Doesn’t count towards your streak.");
      else if (st.done) say(st.win ? "Case closed. A new case at midnight." : "You’ve had your go. Back tomorrow.");
      render(); renderArchive();
    });
  }
  function renderArchive() {
    var m = REAL.slice(0, 7);
    Promise.all([prevMonth(m) < OPEN.slice(0, 7) ? Promise.resolve([]) : month(prevMonth(m)), month(m)]).then(function (ls) {
      var past = [].concat(ls[0], ls[1]).filter(function (x) { return x.date < REAL && x.date >= OPEN; }).reverse();
      var rows = past.map(function (x) { var s = load("tq-day-" + x.date, null), mk = !s || !s.done ? "" : s.win ? " · ✓" : " · ✗";
        return '<button type="button" class="arow' + (x.date === today ? " on" : "") + '" data-d="' + x.date + '"><span>#' + x.number + " · " + nice(x.date) + mk + '</span><span class="badge ' + x.difficulty + '">' + x.difficulty + "</span></button>"; }).join("");
      $("alist").innerHTML = (isLive() ? "" : '<button type="button" class="btn" id="tq-back">Back to today</button>') + (rows || '<p class="note">No past cases yet.</p>');
      Array.prototype.forEach.call($("alist").querySelectorAll(".arow"), function (b) { b.onclick = function () { show(b.getAttribute("data-d")); root.scrollIntoView({ behavior: "smooth" }); }; });
      if ($("back")) $("back").onclick = function () { show(REAL); root.scrollIntoView({ behavior: "smooth" }); };
    });
  }
  window.MW_openArchive = function () { var d = $("archive"); d.open = true; d.scrollIntoView({ behavior: "smooth", block: "start" }); };
  function tick() { var t = "A new case at midnight, Sydney time."; try { var p = new Intl.DateTimeFormat("en-GB", { timeZone: "Australia/Sydney", hour: "2-digit", minute: "2-digit", hour12: false }).format(new Date()).split(":").map(Number); var left = 1440 - ((p[0] % 24) * 60 + p[1]); t = "Next case in " + Math.floor(left / 60) + "h " + (left % 60) + "m."; } catch (e) {} $("nextday").textContent = t; }
  tick(); setInterval(tick, 60000);
  show(today);
})();
