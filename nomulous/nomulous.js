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
  function toTop() { // after Next/Finish, bring the new question (or result) back into view, below the sticky header
    var el = !$("nm-game").hidden ? $("nm-game") : $("nm-end"); if (!el) return;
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
        $("nm-why").innerHTML = '<div class="mg-why nm-one"><p><b>' + (ok ? "Named it." : "Not quite.") + " " + G.esc(it[0]) + ":</b> " + G.esc(it[3]) + "." + (q.type === "mean" ? " " + G.esc(it[2]) : "") + '</p><p>&#128220; ' + hist(it[4]) + "</p>" + (fact ? '<p>&#128161; ' + G.esc(fact) + "</p>" : "") + acc(it) + "</div>" +
          '<p style="text-align:right;margin-top:10px"><button class="big mg-next" type="button" id="nm-next">' + (idx + 1 < Q.length ? "Next" : "Finish") + "</button></p>";
        $("nm-next").onclick = function () { idx++; if (idx < Q.length) card(); else end(); toTop(); };
        $("nm-next").focus();
      };
    });
  }
  var VERDICT = ["Anonymous. Back to the textbook.", "Named it. Your name goes on a sign."];
  function end() {
    var first = !G.get(KEY, null);
    G.set(KEY, { score: score, marks: marks.join("") });
    if (first && window.MW_liveDone) window.MW_liveDone("nomulous"); // counts towards "popular today" on the home page (first finish of the day only)
    $("nm-game").hidden = true; $("nm-end").hidden = false;
    $("nm-final").textContent = score + "/" + Q.length;
    $("nm-verdict").textContent = VERDICT[score];
    // Every answer, with what it means (25 Nov 2026)
    var rv = $("nm-review"); if (!rv) { rv = document.createElement("div"); rv.id = "nm-review"; rv.className = "nm-review"; $("nm-end").appendChild(rv); }
    rv.innerHTML = '<p class="mg-q" style="margin-top:14px">All the answers</p><ol class="nm-rv">' + LOG.map(function (x) {
      return "<li><b>" + (x.ok ? "🟢 " : "🔴 ") + G.esc(x.it[0]) + "</b>: " + G.esc(x.it[3]) + "." + (x.ok ? "" : " <small>(you said " + G.esc(x.pick) + ")</small>") + '<br><span class="nm-rd">' + G.esc(x.it[2]) + "</span></li>";
    }).join("") + "</ol>";
    $("nm-share").onclick = function () { G.share("Nomulous " + DAY + " 🏛️ " + score + "/" + Q.length + "\n" + marks.join("") + "\nName the sign. maladywise.com/nomulous/"); };
  }
  function start() { idx = 0; score = 0; marks = []; LOG = []; var rv0 = $("nm-review"); if (rv0) rv0.innerHTML = ""; r = G.rng("nomulous-" + DAY); $("nm-s").textContent = 0; $("nm-intro").hidden = true; $("nm-end").hidden = true; $("nm-game").hidden = false; card(); }
  var done = G.get(KEY, null);
  if (done) { $("nm-play").textContent = "Play again"; $("nm-best").innerHTML = "Today: <b>" + done.score + "/" + Q.length + "</b> " + (done.marks || ""); }
  $("nm-play").onclick = start; $("nm-again").onclick = start;
})();
