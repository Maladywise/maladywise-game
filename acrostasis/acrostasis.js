/* Acrostasis: six clues a day; the first letters of the answers, read down, spell the day's word. */
(function () {
  "use strict";
  var script = document.currentScript, BASE = new URL(".", script.src).href, BUILD = "1";
  var root = document.getElementById("acr");
  if (!root) return;
  if (!document.querySelector("link[data-acr]")) {
    var l = document.createElement("link"); l.rel = "stylesheet"; l.href = BASE + "acrostasis.css?v=" + BUILD;
    l.setAttribute("data-acr", ""); document.head.appendChild(l);
  }
  root.innerHTML =
    '<div class="wrap">' +
    ' <div class="head"><span class="eyebrow" id="acr-eyebrow">Acrostasis</span><span class="badge" id="acr-badge" hidden></span></div>' +
    ' <p class="howto">Solve the clues. Their first letters spell today\u2019s word.</p>' +
    ' <div class="target" id="acr-target" aria-label="Today\u2019s word"></div>' +
    ' <div class="rows" id="acr-rows"></div>' +
    ' <div class="acts"><button class="btn" type="button" id="acr-check">Check</button><button class="btn" type="button" id="acr-give">Give up</button></div>' +
    ' <div class="msg" id="acr-msg" aria-live="polite"></div>' +
    ' <div class="payoff" id="acr-payoff" hidden></div>' +
    ' <div class="result" id="acr-result" hidden></div>' +
    ' <details class="archive" id="acr-archive"><summary>Past puzzles</summary><div class="alist" id="acr-alist"></div></details>' +
    "</div>";
  var $ = function (id) { return document.getElementById("acr-" + id); };

  function sydToday() { try { return new Intl.DateTimeFormat("en-CA", { timeZone: "Australia/Sydney", year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date()); } catch (e) { return new Date().toISOString().slice(0, 10); } }
  function dayNum(d) { var p = d.split("-").map(Number); return Math.floor(Date.UTC(p[0], p[1] - 1, p[2]) / 864e5); }
  function nice(d) { return new Date(dayNum(d) * 864e5).toLocaleDateString("en-AU", { weekday: "short", day: "numeric", month: "short", timeZone: "UTC" }); }
  function load(k, d) { try { var v = JSON.parse(localStorage.getItem(k)); return v || d; } catch (e) { return d; } }
  function put(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function say(t) { $("msg").textContent = t || ""; }

  var SKEY = "acr-stats";
  var stats = load(SKEY, { played: 0, wins: 0, streak: 0, best: 0, last: null });
  var today = sydToday(), date = today, P = null, st = null;
  function key() { return "acr-day-" + date; }

  function got(i) { return (st.ans[i] || "").toUpperCase() === P.rows[i].a; }

  function render() {
    var h = "";
    P.rows.forEach(function (r, i) {
      var v = (st.ans[i] || "").toUpperCase(), solved = got(i);
      var boxes = "";
      for (var k = 0; k < r.a.length; k++) {
        var ch = v[k] || "";
        boxes += '<i class="' + (k === 0 ? "first " : "") + (ch ? "on" : "") + '">' + ch + "</i>";
      }
      h += '<div class="row' + (solved ? " solved" : "") + '">' +
           '<div class="cl">' + r.clue + " <span class=\"len\">(" + r.a.length + ")</span></div>" +
           '<div class="bx">' + boxes + "</div>" +
           '<input class="in" data-i="' + i + '" type="text" autocomplete="off" autocapitalize="characters" spellcheck="false" aria-label="Answer ' + (i + 1) + '"' + (st.done ? " disabled" : "") + ">" +
           "</div>";
    });
    $("rows").innerHTML = h;
    var t = "";
    P.rows.forEach(function (r, i) { t += '<i class="' + (got(i) ? "on" : "") + '">' + (got(i) ? r.a[0] : "") + "</i>"; });
    $("target").innerHTML = t;
  }

  function finish(win) {
    st.done = true; st.win = win; put(key(), st);
    if (!win) P.rows.forEach(function (r, i) { st.ans[i] = r.a; });
    put(key(), st);
    if (date === today && stats.last !== today) {
      var yest = stats.last && dayNum(today) - dayNum(stats.last) === 1;
      stats.played++; if (win) stats.wins++;
      stats.streak = win ? (yest ? stats.streak + 1 : 1) : 0;
      if (stats.streak > stats.best) stats.best = stats.streak;
      stats.last = today; put(SKEY, stats);
    }
    render();
    var pay = $("payoff"); pay.hidden = false;
    pay.innerHTML = '<p class="word">' + P.target + "</p><p>" + P.payoff + "</p>";
    var r = $("result"); r.hidden = false;
    var share = "Acrostasis #" + P.number + "\n" + (win ? "\u2705 " + P.target : "\u274c") + "\nmaladywise.com/acrostasis/";
    r.innerHTML = '<div class="stats"><div><b>' + stats.played + "</b><span>Played</span></div><div><b>" + stats.wins + "</b><span>Solved</span></div>" +
      "<div><b>" + stats.streak + "</b><span>Streak</span></div><div><b>" + stats.best + "</b><span>Best</span></div></div>" +
      '<button class="btn" type="button" id="acr-share">Share</button>';
    var sb = document.getElementById("acr-share");
    if (sb) sb.addEventListener("click", function () {
      if (navigator.share) navigator.share({ text: share }).catch(function () {});
      else if (navigator.clipboard) navigator.clipboard.writeText(share).then(function () { say("Copied."); });
    });
  }

  $("rows").addEventListener("input", function (e) {
    var el = e.target.closest(".in"); if (!el || !P || !st || st.done) return;
    var i = +el.dataset.i;
    el.value = el.value.toUpperCase().replace(/[^A-Z]/g, "").slice(0, P.rows[i].a.length);
    st.ans[i] = el.value; put(key(), st);
    var v = el.value;
    render();
    // keep focus where the typing was: render() rebuilt the inputs
    var again = $("rows").querySelector('.in[data-i="' + i + '"]');
    if (again && !got(i)) { again.value = v; again.focus(); }
    else if (got(i)) {
      say("");
      var next = $("rows").querySelector(".row:not(.solved) .in");
      if (next) next.focus();
      if (P.rows.every(function (r, k) { return got(k); })) finish(true);
    }
  });
  $("check").addEventListener("click", function () {
    if (!P || !st || st.done) return;
    var n = P.rows.filter(function (r, i) { return got(i); }).length;
    say(n === 0 ? "Nothing right yet." : n + " of " + P.rows.length + " so far.");
  });
  $("give").addEventListener("click", function () { if (P && st && !st.done) finish(false); });

  function start(d) {
    date = d;
    fetch(BASE + "puzzles/" + d.slice(0, 7) + ".json", { cache: "no-cache" })
      .then(function (x) { return x.json(); })
      .then(function (list) {
        var hit = list.filter(function (x) { return x.date === d; })[0];
        if (!hit) { say("No puzzle for that day."); return; }
        P = hit;
        st = load(key(), null) || { ans: [], done: false, win: false };
        if (!Array.isArray(st.ans)) st.ans = [];
        $("eyebrow").textContent = (d === today ? "Acrostasis" : "Archive") + " \u00b7 #" + P.number + " \u00b7 " + nice(d);
        var b = $("badge"); b.hidden = false; b.className = "badge " + P.difficulty; b.textContent = P.difficulty;
        $("payoff").hidden = true; $("result").hidden = true;
        render();
        if (st.done) finish(st.win);
        else say(d === today ? "" : "Archive puzzle. Doesn't count towards your streak.");
        var a = $("alist");
        if (a) {
          a.innerHTML = list.filter(function (x) { return x.date <= today; }).reverse().map(function (x) {
            return '<button type="button" class="arow' + (x.date === date ? " on" : "") + '" data-d="' + x.date + '"><span>#' + x.number + " \u00b7 " + nice(x.date) + "</span><span>" + x.difficulty + "</span></button>";
          }).join("");
          a.onclick = function (e) { var btn = e.target.closest(".arow"); if (btn) start(btn.dataset.d); };
        }
      })
      .catch(function () { say("Couldn't load today's puzzle."); });
  }
  window.MW_openArchive = function () { var d = $("archive"); if (d) d.open = true; };
  start(today);
})();
