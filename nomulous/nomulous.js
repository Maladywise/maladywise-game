/* Nomulous: name the eponymous sign, test, triad or syndrome. ONE a day (owner, 8 Dec 2026; was five),
   the same for everyone that day. Most days ask "name it" (description -> eponym); every third day asks
   "what does it mean" (eponym -> meaning), unless the meaning would echo the name.
   Days walk through one fixed shuffled order, so nothing repeats until the whole bank has been used (255 entries = 255 days). */
(function () {
  var G = window.MG, $ = G.$, D = window.NOMULOUS || [];
  // 9 Dec 2026 (owner): ?date= plays an earlier day, the same way the daily games do, so the Labs panel can offer
  // past days. Future dates fall back to today. window.MW_LABDATED tells the panel to list them.
  var TODAY = G.localDay(new Date()), qd = new URLSearchParams(location.search).get("date");
  var DAY = /^\d{4}-\d{2}-\d{2}$/.test(qd || "") && qd <= TODAY ? qd : TODAY;
  window.MW_LABDATED = true;
  var r = G.rng("nomulous-" + DAY), KEY = "mw-nomulous-" + DAY;
  // Accuracy from the Sensitosis bank (sourced figures), matched on the first word of the name, e.g. "Murphy".
  var ACC = {};
  function key(n) { return String(n).normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[’']s?\b/g, "").replace(/[^a-z ]/g, " ").trim().split(/\s+/)[0]; }
  fetch("/sensitosis/tests.json").then(function (x) { return x.ok ? x.json() : {}; }).then(function (j) {
    var t = j.tests || {}; Object.keys(t).forEach(function (k) { var e = t[k]; if (e.kind === "sign" && e.sens) ACC[key(e.test)] = e; });
  }).catch(function () {});
  function acc(it) {
    var e = ACC[key(it[0])]; if (!e) return "";
    return '<p>&#128202; <b>How good is it?</b> Picks up ' + e.sens.v + "% of people with " + G.esc(e.condition) +
      (e.spec ? "; correctly clears " + e.spec.v + "% of people without it." : ".") + ' <a href="/sensitosis/">Play Sensitosis</a></p>';
  }
  var ORDER = G.shuffle(D, G.rng("nomulous-order-v1")), P = DAY.split("-").map(Number);
  var N = Math.floor(Date.UTC(P[0], P[1] - 1, P[2]) / 864e5), picks = [ORDER[N % ORDER.length]], idx = 0, score = 0, marks = [];
  // Link the person (or people) named at the start of the history line to Wikipedia
  function wlink(n) { return '<a href="https://en.wikipedia.org/wiki/Special:Search?search=' + encodeURIComponent(n) + '" target="_blank" rel="noopener">' + G.esc(n) + "</a>"; }
  function hist(h) {
    var i = h.indexOf(","), head = i > 0 ? h.slice(0, i) : "", rest = i > 0 ? h.slice(i) : h;
    if (!head || /^(Named|Described|From|An?|The|In)\b/.test(head)) return G.esc(h);
    var parts = head.split(/ and /), okp = parts.every(function (n) { return /^[A-ZÀ-Ž][^\s]*( [A-Za-zÀ-ž.’'-]+)+$/.test(n.trim()); });
    return okp ? parts.map(function (n) { return wlink(n.trim()); }).join(" and ") + G.esc(rest) : G.esc(h);
  }
  // "What does it mean?" only when the meaning doesn't repeat the eponym (e.g. Wernicke's triad → Wernicke encephalopathy would be a give-away).
  function echo(it) { var sur = it[0].split(/[’' –-]/)[0].toLowerCase(); return sur.length > 3 && it[3].toLowerCase().indexOf(sur) > -1; }
  var Q = picks.map(function (it) { return { it: it, type: N % 3 === 2 && !echo(it) ? "mean" : "name" }; }), LOG = [];
  var KIND = { sign: "Sign", test: "Test", triad: "Triad", syndrome: "Syndrome" };
  function same(it) { return it[1] === "triad" || it[1] === "syndrome" ? ["triad", "syndrome"] : ["sign", "test"]; }
  function toTop() { // after Next, bring the new question (or result) back into view, below the sticky header
    var el = document.getElementById("game"); if (!el) return;
    var y = el.getBoundingClientRect().top + window.pageYOffset - 90;
    if (window.pageYOffset > y) window.scrollTo({ top: Math.max(0, y), behavior: "smooth" });
  }
  function card() {
    var q = Q[idx], it = q.it, pool, opts, right;
    if (q.type === "name") {
      pool = D.filter(function (x) { return x !== it && same(it).indexOf(x[1]) > -1; });
      right = it[0]; opts = G.shuffle([right].concat(G.shuffle(pool, r).filter(function (x) { return x[3] !== it[3]; }).slice(0, 3).map(function (x) { return x[0]; })));
    } else {
      var seen = {}; seen[it[3]] = 1; pool = G.shuffle(D, r).map(function (x) { return x[3]; }).filter(function (m) { if (seen[m]) return false; seen[m] = 1; return true; });
      right = it[3]; opts = G.shuffle([right].concat(pool.slice(0, 3)));
    }
    $("nm-n").textContent = (idx + 1) + "/" + Q.length;
    $("nm-q").innerHTML = '<span class="mg-tag">' + KIND[it[1]] + '</span>' +
      (q.type === "name" ? '<p class="mg-case">' + G.esc(it[2]) + '</p><p class="mg-q">Whose name is on it?</p>'
        : '<p class="nm-name">' + G.esc(it[0]) + '</p><p class="mg-q">What does it point to?</p>') +
      '<div class="mg-opts">' + opts.map(function (o) { return '<button type="button">' + G.esc(o) + "</button>"; }).join("") + '</div><div id="nm-why"></div>';
    var bs = $("nm-q").querySelectorAll(".mg-opts button");
    Array.prototype.forEach.call(bs, function (b) {
      b.onclick = function () {
        var ok = b.textContent === right;
        Array.prototype.forEach.call(bs, function (x) { x.disabled = true; if (x.textContent === right) x.classList.add("ok"); });
        if (!ok) b.classList.add("no"); else score++;
        marks.push(ok ? "🟢" : "🔴"); $("nm-s").textContent = score; LOG[idx] = { it: it, ok: ok, pick: b.textContent, type: q.type };
        var fact = (window.NOMULOUS_FACTS || {})[it[0]];
        // 10 Dec 2026 (owner): emoji lines get a hanging indent (wrapped text lines up after the icon, not under it),
        // and the last question has no Finish button: the result is saved on answering and Share sits right here,
        // so the Next / More / Skip bar (shell.js, placed just under the game) is the next thing on screen.
        var last = idx + 1 >= Q.length;
        $("nm-why").innerHTML = '<div id="nm-result" class="result mg-why nm-one"><p><b>' + (ok ? "Named it." : "Not quite.") + " " + G.esc(it[0]) + ":</b> " + G.esc(it[3]) + "." + (q.type === "mean" ? " " + G.esc(it[2]) : "") + '</p><p class="nm-ln"><span class="nm-ic">&#128220;</span><span>' + hist(it[4]) + "</span></p>" + (fact ? '<p class="nm-ln"><span class="nm-ic">&#128161;</span><span>' + G.esc(fact) + "</span></p>" : "") + acc(it) + "</div>" +
          (last ? '<div class="nm-done"><span>Today: <b>' + score + "/" + Q.length + "</b> " + marks.join("") + '</span><button class="mg-sbtn" type="button" id="nm-share">Share</button></div>'
            : '<p style="text-align:right;margin-top:10px"><button class="big mg-next" type="button" id="nm-next">Next</button></p>');
        if (last) { record(); $("nm-share").onclick = shareIt; }
        else { $("nm-next").onclick = function () { idx++; card(); toTop(); }; $("nm-next").focus(); }
      };
    });
  }
  // 27 Dec 2026 (owner): Nomulous is a daily game like the rest, so it saves today's result
  // in the shared store the shell reads (SKEY / DKEY) as well as its own key. The shell needs
  // { done, win } under "nom-day-<date>" to tick the tile, count the day and hold the streak.
  var SKEY = "nom-stats", DKEY = "nom-day-";
  function dayNum(d) { var p = d.split("-").map(Number); return Math.floor(Date.UTC(p[0], p[1] - 1, p[2]) / 864e5); }
  // 28 Dec 2026 (owner): fill the past-days panel. Clicking a day replays it with ?date=,
  // which Nomulous already supports; a replayed day never touches the stats or the streak.
  var FIRST = "2026-12-08";
  function nice(d) {
    var p = d.split("-").map(Number), M = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
    return p[2] + " " + M[p[1] - 1];
  }
  function fillArchive() {
    var l = document.getElementById("nm-alist");
    if (!l) return;
    var first = Date.parse(FIRST), end = Date.parse(TODAY), list = [];
    for (var t = first; t <= end; t += 864e5) list.push(G.localDay(new Date(t)));
    list.reverse();
    l.innerHTML = list.map(function (dt) {
      var num = Math.round((Date.parse(dt) - first) / 864e5) + 1;
      var rec = G.get(DKEY + dt, null) || G.get("mw-nomulous-" + dt, null);
      var got = rec && (rec.done || rec.score != null);
      return '<button type="button" class="arow' + (dt === DAY ? " on" : "") + '" data-d="' + dt + '">' +
        "<span>#" + num + " \u00b7 " + nice(dt) + "</span>" +
        '<span class="badge' + (got ? " done" : "") + '">' + (got ? (rec.score > 0 ? "\u2713" : "\u2715") : "\u2013") + "</span></button>";
    }).join("");
    Array.prototype.forEach.call(l.querySelectorAll(".arow"), function (b) {
      b.onclick = function () {
        var d = b.getAttribute("data-d");
        location.href = d === TODAY ? location.pathname : location.pathname + "?date=" + d;
      };
    });
  }

  function record() {
    var first = !G.get(KEY, null), win = score > 0;
    G.set(KEY, { score: score, marks: marks.join("") });
    // The shell looks today's result up under the Sydney date, like every other daily game,
    // so the live day is stored under that even for a player in another time zone.
    var sd = DAY === TODAY && window.MW_sydToday ? window.MW_sydToday() : DAY;
    G.set(DKEY + sd, { done: true, win: win, score: score, of: Q.length, marks: marks.join("") });
    // Stats and the streak only move on the live day, and only the first time: a ?date= replay
    // of an older day must not inflate them, and neither must Play again.
    if (DAY === TODAY) {
      var st = G.get(SKEY, null) || { played: 0, wins: 0, streak: 0, best: 0, last: null, dist: [0, 0] };
      if (st.last !== DAY) {
        var yest = st.last && dayNum(DAY) - dayNum(st.last) === 1;
        st.played++; if (win) st.wins++;
        st.streak = win ? (yest ? st.streak + 1 : 1) : 0;
        st.best = Math.max(st.best, st.streak);
        st.dist[win ? 0 : 1]++; st.last = DAY; G.set(SKEY, st);
      }
    }
    if (first && window.MW_liveDone) window.MW_liveDone("nomulous"); // counts towards "popular today" on the home page (first finish of the day only)
    fillArchive();
    // 28 Dec 2026 (owner): scroll the answer up under the header so the Next / More / Skip bar
    // the shell puts beneath it is on screen, rather than a scroll below the fold.
    setTimeout(settle, 60);
  }

  function settle() {
    var card = document.getElementById("nm-result") || document.getElementById("nm-q");
    if (!card || !card.getBoundingClientRect) return;
    var hb = document.querySelector("header.bar");
    var pad = (hb && hb.getBoundingClientRect ? hb.getBoundingClientRect().height : 0) + 8;
    var y = card.getBoundingClientRect().top + (window.pageYOffset || window.scrollY || 0) - pad;
    if (y < 0) y = 0;
    try { window.scrollTo({ top: y, behavior: "smooth" }); }
    catch (e) { window.scrollTo(0, y); }
  }
  function shareIt() { G.share("Nomulous " + DAY + " 🏛️ " + score + "/" + Q.length + "\n" + marks.join("") + "\nName the sign. maladywise.com/nomulous/"); }
  // 28 Dec 2026 (owner): Nomulous uses the standard splash and #game sections now, like the rest
  // of the daily run, so the shell shows and hides them and runs MW_onPlay when Play is pressed.
  function start() { idx = 0; score = 0; marks = []; LOG = []; r = G.rng("nomulous-" + DAY); $("nm-s").textContent = 0; card(); }
  window.MW_onPlay = start;
  fillArchive();
  // 28 Dec 2026 (owner): opened from a Next button or a past day (?play / ?date=), the shell shows #game
  // straight away, before this script has loaded and set MW_onPlay, so the card stayed blank. Start it here.
  var gbox = document.getElementById("game");
  if (gbox && !gbox.hidden && !$("nm-q").innerHTML) start();
})();
