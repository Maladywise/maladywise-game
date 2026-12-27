/* Quantosis: one slider, one number. One question a day.
   Bank: questions.json {questions: {id: {subject, q, cat, scale, v, lo, hi, says, note, src, checked}}}
   Days: puzzles/YYYY-MM.json [{date, number, difficulty, ids:[...]}]; a missing day is generated from the date.
   SCALES: every question in a scale uses the SAME min/max, whatever its answer, so the bar never hints at it.
   Scoring: full marks inside lo-hi, falling to zero at FADE of the slider's full range beyond the band.
   Because the fade is a fraction of the range, a 0-100 question and a 0-20 one mark the same way. */
(function () {
  "use strict";
  var script = document.currentScript, BASE = new URL(".", script.src).href, BUILD = "3";
  var N = 1, FADE = 0.35, FADE_EINSTEIN = 0.2;
  var root = document.getElementById("qnt");
  if (!root) return;

  // The shell builds the Next / More / Skip bar and the past-days list for Labs
  // pages. MW_LABDATED says this game reads ?date=, so the shell can list past
  // days itself rather than the game keeping its own archive.
  window.MW_LABDATED = true;

  var SCALES = {
    per100:     { min: 0,  max: 100, step: 1,   unit: " in 100", lab: ["0", "50", "100"] },
    pct:        { min: 0,  max: 100, step: 1,   unit: "%",       lab: ["0%", "50%", "100%"] },
    gapyears:   { min: 0,  max: 20,  step: 0.1, unit: " years",  lab: ["0", "10", "20"] },
    delayyears: { min: 0,  max: 20,  step: 0.1, unit: " years",  lab: ["0", "10", "20"] },
    lifeexp:    { min: 40, max: 90,  step: 1,   unit: " years",  lab: ["40", "65", "90"] },
    yearsgained:{ min: 0,  max: 20,  step: 0.5, unit: " years",  lab: ["0", "10", "20"] },
    nnt:        { min: 1,  max: 200, step: 1,   unit: " people", lab: ["1", "100", "200"] },
    litres:     { min: 0,  max: 250, step: 5,   unit: " litres", lab: ["0", "125", "250"] },
    millions:   { min: 0,  max: 40,  step: 0.5, unit: " million",lab: ["0", "20", "40"] },
    year:       { min: 1600, max: 2000, step: 1, unit: "",       lab: ["1600", "1800", "2000"] }
  };
  var CATLABEL = { tests: "Test", resus: "Resus", equity: "Equity", global: "Global", effect: "Does it work?", body: "Body" };

  if (!document.querySelector("link[data-qnt]")) {
    var l = document.createElement("link");
    l.rel = "stylesheet"; l.href = BASE + "quantosis.css?v=" + BUILD;
    l.setAttribute("data-qnt", ""); document.head.appendChild(l);
  }

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function hash(s) { var h = 2166136261; for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; }
  function rng(seed) {
    var a = hash(seed);
    return function () { a = (a + 0x6D2B79F5) | 0; var t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  }
  function shuffle(arr, r) { var a = arr.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function sydney(d) {
    try { return new Date(d.toLocaleString("en-US", { timeZone: "Australia/Sydney" })); } catch (e) { return d; }
  }
  function iso(d) {
    return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0");
  }
  var qs = new URLSearchParams(location.search);
  var TODAY = qs.get("date") || iso(sydney(new Date()));
  var KEY = "qnt-" + TODAY;

  function load() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
  function save(s) { try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) {} }

  var DATA = null, DAY = null, S = load();

  function fmt(v, sc) {
    var n = sc.step < 1 ? Math.round(v * 10) / 10 : Math.round(v);
    return n + sc.unit;
  }
  function scoreOf(guess, q, einstein) {
    var sc = SCALES[q.scale], range = sc.max - sc.min;
    var fade = (einstein ? FADE_EINSTEIN : FADE) * range;
    var off = guess < q.lo ? q.lo - guess : guess > q.hi ? guess - q.hi : 0;
    if (off <= 0) return 100;
    if (off >= fade) return 0;
    return Math.round(100 * (1 - off / fade));
  }

  function pickDay() {
    var ids = Object.keys(DATA.questions).sort();
    var r = rng("quantosis|" + TODAY);
    // Spread categories: take the non-test questions first when the day's draw hits them,
    // so a day is rarely five sensitivity questions in a row.
    var byCat = {}; ids.forEach(function (id) { var c = DATA.questions[id].cat; (byCat[c] = byCat[c] || []).push(id); });
    var cats = Object.keys(byCat).sort();
    var out = [], used = {};
    cats.forEach(function (c) { if (c !== "tests" && out.length < N) { var p = shuffle(byCat[c], r)[0]; if (p && !used[p]) { used[p] = 1; out.push(p); } } });
    var rest = shuffle(ids.filter(function (i) { return !used[i]; }), r);
    while (out.length < N && rest.length) out.push(rest.shift());
    return { date: TODAY, number: Math.floor((Date.parse(TODAY) - Date.parse("2026-12-27")) / 86400000) + 1, difficulty: "", ids: shuffle(out, r) };
  }

  function render() {
    var i = S.i || 0;
    if (i >= DAY.ids.length) return done();
    var id = DAY.ids[i], q = DATA.questions[id], sc = SCALES[q.scale];
    var ans = (S.ans || {})[id];
    var start = sc.min + (sc.max - sc.min) / 2;
    var val = ans ? ans.guess : (S.live != null ? S.live : start);
    var dots = DAY.ids.length < 2 ? "" : DAY.ids.map(function (x, k) {
      var a = (S.ans || {})[x];
      return '<span class="qnt-dot' + (k === i ? " on" : "") + (a ? " did" : "") + '"></span>';
    }).join("");

    var body =
      (dots ? '<div class="qnt-dots">' + dots + "</div>" : "") +
      '<div class="qnt-card">' +
      '  <span class="qnt-cat">' + esc(CATLABEL[q.cat] || q.cat) + (DAY.ids.length > 1 ? " &middot; " + (i + 1) + " of " + DAY.ids.length : "") + "</span>" +
      '  <h2 class="qnt-subj">' + esc(q.subject) + "</h2>" +
      '  <p class="qnt-q">' + esc(q.q) + "</p>" +
      '  <output class="qnt-val" id="qnt-val">' + fmt(val, sc) + "</output>" +
      '  <input type="range" class="qnt-range" id="qnt-range" min="' + sc.min + '" max="' + sc.max + '" step="' + sc.step + '" value="' + val + '"' +
      (ans ? " disabled" : "") + ' aria-label="' + esc(q.q) + '">' +
      '  <div class="qnt-ends"><span>' + esc(sc.lab[0]) + "</span><span>" + esc(sc.lab[1]) + "</span><span>" + esc(sc.lab[2]) + "</span></div>";

    if (!ans) {
      body += '  <button type="button" class="qnt-btn" id="qnt-go">Lock it in</button>';
    } else {
      var pts = ans.score, hit = pts === 100;
      body +=
        '  <div class="qnt-reveal' + (hit ? " hit" : pts >= 50 ? " near" : " off") + '">' +
        '    <p class="qnt-truth"><b>' + fmt(q.v, sc) + "</b>" +
        (q.lo !== q.hi ? ' <span class="qnt-band">(' + fmt(q.lo, sc) + " to " + fmt(q.hi, sc) + ")</span>" : "") + "</p>" +
        '    <p class="qnt-pts">' + (hit ? "Inside the band." : "You said " + fmt(ans.guess, sc) + ".") + " <b>" + pts + "/100</b></p>" +
        '    <p class="qnt-says">' + esc(q.says) + "</p>" +
        (q.note ? '    <p class="qnt-note">' + esc(q.note) + "</p>" : "") +
        '    <p class="qnt-src">' + (q.src || []).map(function (s) {
              return '<a href="' + esc(s[1]) + '" target="_blank" rel="noopener">' + esc(s[0]) + "</a>";
            }).join(" &middot; ") + (q.checked ? ' <span class="qnt-checked">Checked ' + esc(q.checked) + "</span>" : "") + "</p>" +
        "  </div>" +
        (DAY.ids.length < 2
          ? '  <p class="qnt-solo">' + esc(verdict(pts)) + '</p>' +
            '  <button type="button" class="qnt-btn" id="qnt-share">Share</button>'
          : '  <button type="button" class="qnt-btn" id="qnt-next">' + (i + 1 >= DAY.ids.length ? "See your score" : "Next") + "</button>");
    }
    body += "</div>";
    root.innerHTML = body;

    var range = document.getElementById("qnt-range"), out = document.getElementById("qnt-val");
    if (range && !ans) {
      range.addEventListener("input", function () {
        out.textContent = fmt(parseFloat(range.value), sc);
        S.live = parseFloat(range.value); save(S);
      });
    }
    var go = document.getElementById("qnt-go");
    if (go) go.addEventListener("click", function () {
      var g = parseFloat(range.value);
      S.ans = S.ans || {};
      S.ans[id] = { guess: g, score: scoreOf(g, q, DAY.difficulty === "Einstein") };
      S.live = null; save(S); render();
    });
    var nx = document.getElementById("qnt-next");
    if (nx) nx.addEventListener("click", function () { S.i = i + 1; S.live = null; save(S); render(); });
    if (ans && DAY.ids.length < 2) wireShare(ans.score);
  }

  function verdict(avg) {
    return avg >= 85 ? "Calibrated. You know what you don't know."
      : avg >= 60 ? "Decent. The band caught you more than the number did."
      : avg >= 35 ? "Ballpark, mostly. Which is the point of the exercise."
      : "The numbers are stranger than they look. That's why we ask.";
  }

  function wireShare(avg) {
    var sh = document.getElementById("qnt-share");
    if (!sh) return;
    sh.addEventListener("click", function () {
      var bars = DAY.ids.map(function (id) {
        var s2 = ((S.ans || {})[id] || {}).score || 0;
        return s2 === 100 ? "\uD83D\uDFE3" : s2 >= 50 ? "\uD83D\uDFE1" : "\u26AA";
      }).join("");
      var txt = "Quantosis " + TODAY + "\n" + bars + " " + avg + "/100\nmaladywise.com/quantosis/";
      if (navigator.share) navigator.share({ text: txt }).catch(function () {});
      else if (navigator.clipboard) { navigator.clipboard.writeText(txt); sh.textContent = "Copied"; }
    });
  }

  function done() {
    var tot = 0, rows = DAY.ids.map(function (id) {
      var q = DATA.questions[id], a = (S.ans || {})[id] || { score: 0 }, sc = SCALES[q.scale];
      tot += a.score;
      return '<li><span class="qnt-rs">' + a.score + "</span>" + esc(q.subject) +
        '<em>' + fmt(q.v, sc) + "</em></li>";
    }).join("");
    var avg = Math.round(tot / DAY.ids.length);
    var line = verdict(avg);
    root.innerHTML =
      '<div class="qnt-card qnt-end">' +
      '  <span class="qnt-cat">Quantosis &middot; ' + esc(TODAY) + "</span>" +
      '  <p class="qnt-score"><b>' + avg + "</b><span>/100</span></p>" +
      '  <p class="qnt-line">' + esc(line) + "</p>" +
      '  <ul class="qnt-list">' + rows + "</ul>" +
      '  <button type="button" class="qnt-btn" id="qnt-share">Share</button>' +
      '  <p class="qnt-foot">Figures are rounded from published sources, linked on every reveal. Studies vary, so treat them as ballpark. General education, not personal medical advice.</p>' +
      "</div>";
    wireShare(avg);
  }

  fetch(BASE + "questions.json?v=" + BUILD).then(function (r) { return r.json(); }).then(function (d) {
    DATA = d;
    return fetch(BASE + "puzzles/" + TODAY.slice(0, 7) + ".json?v=" + BUILD)
      .then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; });
  }).then(function (days) {
    var found = days && days.filter(function (x) { return x.date === TODAY; })[0];
    DAY = found && found.ids && found.ids.every(function (i) { return DATA.questions[i]; }) ? found : pickDay();
    render();
  }).catch(function () {
    root.innerHTML = '<div class="qnt-card"><p>Couldn\u2019t load today\u2019s questions. Try again in a moment.</p></div>';
  });
})();
