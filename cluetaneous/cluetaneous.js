/* Cluetaneous: one cryptic clue a day, every answer medical.
   Puzzles in puzzles/YYYY-MM.json. The explanation afterwards is the point: a cryptic you
   cannot see the workings of teaches nothing. */
(function () {
  "use strict";
  var script = document.currentScript, BASE = new URL(".", script.src).href, BUILD = "1";
  var root = document.getElementById("clt");
  if (!root) return;
  if (!document.querySelector("link[data-clt]")) {
    var l = document.createElement("link"); l.rel = "stylesheet"; l.href = BASE + "cluetaneous.css?v=" + BUILD;
    l.setAttribute("data-clt", ""); document.head.appendChild(l);
  }
  root.innerHTML =
    '<div class="wrap">' +
    ' <div class="head"><span class="eyebrow" id="clt-eyebrow">Cluetaneous</span><span class="badge" id="clt-badge" hidden></span></div>' +
    ' <div class="card">' +
    '  <p class="kicker">Today\u2019s clue</p>' +
    '  <p class="clue" id="clt-clue"></p>' +
    '  <p class="enum" id="clt-enum"></p>' +
    '  <div class="boxes" id="clt-boxes"></div>' +
    '  <input class="entry" id="clt-entry" type="text" inputmode="latin" autocomplete="off" autocapitalize="characters" spellcheck="false" aria-label="Your answer">' +
    '  <div class="acts"><button class="btn" type="button" id="clt-hint">Hint</button><button class="btn go" type="button" id="clt-check">Check</button></div>' +
    ' </div>' +
    ' <div class="msg" id="clt-msg" aria-live="polite"></div>' +
    ' <div class="why" id="clt-why" hidden></div>' +
    ' <div class="result" id="clt-result" hidden></div>' +
    ' <details class="archive" id="clt-archive"><summary>Past clues</summary><div class="alist" id="clt-alist"></div></details>' +
    ' <details class="prim"><summary>How a cryptic clue works</summary>' +
    '  <p>Every cryptic clue is two clues in one: a straight <b>definition</b> at one end, and <b>wordplay</b> at the other that builds the same answer. The hard part is spotting where one stops.</p>' +
    '  <ul><li><b>Anagram</b> \u2014 words like <i>confused</i>, <i>shaken</i>, <i>rearranged</i> or <i>operated on</i> mean the letters are there but jumbled.</li>' +
    '  <li><b>Hidden</b> \u2014 the answer sits inside the clue, usually across a word break. <i>Partly</i>, <i>some of</i>, <i>concealing</i>.</li>' +
    '  <li><b>Double definition</b> \u2014 two plain meanings side by side, no wordplay at all.</li></ul></details>' +
    "</div>";
  var $ = function (id) { return document.getElementById("clt-" + id); };

  function sydToday() { try { return new Intl.DateTimeFormat("en-CA", { timeZone: "Australia/Sydney", year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date()); } catch (e) { return new Date().toISOString().slice(0, 10); } }
  function dayNum(d) { var p = d.split("-").map(Number); return Math.floor(Date.UTC(p[0], p[1] - 1, p[2]) / 864e5); }
  function nice(d) { return new Date(dayNum(d) * 864e5).toLocaleDateString("en-AU", { weekday: "short", day: "numeric", month: "short", timeZone: "UTC" }); }
  function load(k, d) { try { var v = JSON.parse(localStorage.getItem(k)); return v || d; } catch (e) { return d; } }
  function put(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function say(t) { $("msg").textContent = t || ""; }

  var SKEY = "clt-stats";
  var stats = load(SKEY, { played: 0, wins: 0, clean: 0, streak: 0, best: 0, last: null });
  var today = sydToday(), date = today, P = null, st = null;

  function key() { return "clt-day-" + date; }

  function boxes() {
    var v = ($("entry").value || "").toUpperCase().replace(/[^A-Z]/g, "");
    var h = "";
    for (var i = 0; i < P.enum; i++) {
      var shown = st.hinted && i === 0 ? P.answer[0] : (v[i] || "");
      h += '<i class="' + (shown ? "on" : "") + (st.hinted && i === 0 && !v[i] ? " hint" : "") + '">' + shown + "</i>";
    }
    $("boxes").innerHTML = h;
  }

  function finish(win) {
    st.done = true; st.win = win; put(key(), st);
    if (date === today && stats.last !== today) {
      var yest = stats.last && dayNum(today) - dayNum(stats.last) === 1;
      stats.played++;
      if (win) { stats.wins++; if (!st.hinted && st.tries <= 1) stats.clean++; }
      stats.streak = win ? (yest ? stats.streak + 1 : 1) : 0;
      if (stats.streak > stats.best) stats.best = stats.streak;
      stats.last = today; put(SKEY, stats);
    }
    $("entry").value = P.answer; boxes();
    $("entry").disabled = true; $("hint").disabled = true; $("check").disabled = true;
    var w = $("why"); w.hidden = false;
    w.innerHTML = '<p class="dev">' + ({ anag: "Anagram", hidden: "Hidden word", dd: "Double definition", charade: "Charade", container: "Container", rev: "Reversal" }[P.device] || "Wordplay") + "</p><p>" + P.why + "</p>";
    var r = $("result"); r.hidden = false;
    var share = "Cluetaneous #" + P.number + "\n" + (win ? (st.hinted ? "\u2705 with a hint" : "\u2705") : "\u274c") + "\nmaladywise.com/cluetaneous/";
    r.innerHTML = '<div class="stats"><div><b>' + stats.played + "</b><span>Played</span></div><div><b>" + stats.wins + "</b><span>Solved</span></div>" +
      "<div><b>" + stats.clean + "</b><span>No hint</span></div><div><b>" + stats.streak + "</b><span>Streak</span></div></div>" +
      '<button class="btn" type="button" id="clt-share">Share</button>';
    var sb = document.getElementById("clt-share");
    if (sb) sb.addEventListener("click", function () {
      if (navigator.share) navigator.share({ text: share }).catch(function () {});
      else if (navigator.clipboard) navigator.clipboard.writeText(share).then(function () { say("Copied."); });
    });
  }

  $("entry").addEventListener("input", function () {
    if (!P || !st) return;
    this.value = this.value.toUpperCase().replace(/[^A-Z]/g, "").slice(0, P.enum);
    boxes(); say("");
  });
  $("entry").addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); $("check").click(); } });
  $("hint").addEventListener("click", function () {
    if (!P || !st || st.done) return;
    st.hinted = true; put(key(), st); boxes();
    say(P.hint);
  });
  $("check").addEventListener("click", function () {
    if (!P || !st || st.done) return;
    var v = ($("entry").value || "").toUpperCase().replace(/[^A-Z]/g, "");
    if (v.length < P.enum) { say("That is " + v.length + " letters; the answer is " + P.enum + "."); return; }
    st.tries = (st.tries || 0) + 1; put(key(), st);
    if (v === P.answer) { finish(true); return; }
    if (st.tries >= 3) { say("Third miss. Here it is."); finish(false); return; }
    say(st.tries === 1 ? "Not it. Two more goes." : "Still not it. One more go.");
  });

  function start(d) {
    date = d;
    fetch(BASE + "puzzles/" + d.slice(0, 7) + ".json", { cache: "no-cache" })
      .then(function (x) { return x.json(); })
      .then(function (list) {
        var hit = list.filter(function (x) { return x.date === d; })[0];
        if (!hit) { say("No clue for that day."); return; }
        P = hit;
        st = load(key(), null) || { done: false, win: false, hinted: false, tries: 0 };
        $("eyebrow").textContent = (d === today ? "Cluetaneous" : "Archive") + " \u00b7 #" + P.number + " \u00b7 " + nice(d);
        var b = $("badge"); b.hidden = false; b.className = "badge " + P.difficulty; b.textContent = P.difficulty;
        $("clue").textContent = P.clue;
        $("enum").textContent = "(" + P.enum + ")";
        $("entry").value = ""; $("entry").disabled = false; $("hint").disabled = false; $("check").disabled = false;
        $("why").hidden = true; $("result").hidden = true;
        boxes();
        if (st.done) finish(st.win);
        else say(d === today ? "" : "Archive clue. Doesn't count towards your streak.");
        var a = $("alist");
        if (a) {
          a.innerHTML = list.filter(function (x) { return x.date <= today; }).reverse().map(function (x) {
            return '<button type="button" class="arow' + (x.date === date ? " on" : "") + '" data-d="' + x.date + '"><span>#' + x.number + " \u00b7 " + nice(x.date) + "</span><span>" + x.difficulty + "</span></button>";
          }).join("");
          a.onclick = function (e) { var btn = e.target.closest(".arow"); if (btn) start(btn.dataset.d); };
        }
      })
      .catch(function () { say("Couldn't load today's clue."); });
  }
  window.MW_openArchive = function () { var d = $("archive"); if (d) d.open = true; };
  start(today);
})();
