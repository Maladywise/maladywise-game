/* Fittula: daily medical fill-in. No clues; every word in the bank fits exactly one slot.
   Puzzles in puzzles/YYYY-MM.json: {date, number, difficulty, rows[] ('#' = block)}.
   The file holds only the solved grid: slots, bank and blanks are all derived here, so there
   is nothing to keep in step. */
(function () {
  "use strict";
  var script = document.currentScript, BASE = new URL(".", script.src).href, BUILD = "1";
  var NAME = "Fittula";
  var root = document.getElementById("ftl");
  if (!root) return;
  if (!document.querySelector("link[data-ftl]")) {
    var l = document.createElement("link"); l.rel = "stylesheet"; l.href = BASE + "fittula.css?v=" + BUILD;
    l.setAttribute("data-ftl", ""); document.head.appendChild(l);
  }
  root.innerHTML =
    '<div class="wrap">' +
    ' <div class="head"><span class="eyebrow" id="ftl-eyebrow">Fittula</span><span class="badge" id="ftl-badge" hidden></span></div>' +
    ' <div class="bar"><span class="timer" id="ftl-timer">0:00</span><span class="tools">' +
    '  <button class="btn sm" type="button" id="ftl-check">Check</button>' +
    '  <button class="btn sm" type="button" id="ftl-clear">Clear</button>' +
    '  <button class="btn sm" type="button" id="ftl-give">Give up</button></span></div>' +
    ' <p class="howto" id="ftl-howto">Tap a word, then tap where it goes.</p>' +
    ' <div class="grid" id="ftl-grid" role="grid" aria-label="Fill-in grid"></div>' +
    ' <div class="bank" id="ftl-bank" aria-label="Word bank"></div>' +
    ' <div class="msg" id="ftl-msg" aria-live="polite"></div>' +
    ' <div class="result" id="ftl-result" hidden></div>' +
    ' <p class="note" id="ftl-next"></p>' +
    ' <details class="archive" id="ftl-archive"><summary>Past puzzles</summary><div class="alist" id="ftl-alist"></div></details>' +
    "</div>";
  var $ = function (id) { return document.getElementById("ftl-" + id); };

  function sydToday() { try { return new Intl.DateTimeFormat("en-CA", { timeZone: "Australia/Sydney", year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date()); } catch (e) { return new Date().toISOString().slice(0, 10); } }
  function dayNum(d) { var p = d.split("-").map(Number); return Math.floor(Date.UTC(p[0], p[1] - 1, p[2]) / 864e5); }
  function nice(d) { return new Date(dayNum(d) * 864e5).toLocaleDateString("en-AU", { weekday: "short", day: "numeric", month: "short", timeZone: "UTC" }); }
  function fmt(s) { return Math.floor(s / 60) + ":" + ("0" + (s % 60)).slice(-2); }
  function load(k, d) { try { var v = JSON.parse(localStorage.getItem(k)); return v || d; } catch (e) { return d; } }
  function put(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function say(t) { $("msg").textContent = t || ""; }

  var SKEY = "ftl-stats";
  var stats = load(SKEY, { played: 0, wins: 0, streak: 0, best: 0, last: null });
  var today = sydToday(), date = today, P = null, st = null, sel = null, t0 = 0, tick = null;

  /* ---- deriving the puzzle from the solved grid ---- */
  function slots(rows) {
    var n = rows.length, out = [], r, c, s;
    for (r = 0; r < n; r++) {
      c = 0;
      while (c < rows[r].length) {
        if (rows[r][c] === "#") { c++; continue; }
        s = c; while (c < rows[r].length && rows[r][c] !== "#") c++;
        if (c - s >= 3) out.push({ dir: "a", r: r, c: s, len: c - s });
      }
    }
    for (c = 0; c < rows[0].length; c++) {
      r = 0;
      while (r < n) {
        if (rows[r][c] === "#") { r++; continue; }
        s = r; while (r < n && rows[r][c] !== "#") r++;
        if (r - s >= 3) out.push({ dir: "d", r: s, c: c, len: r - s });
      }
    }
    out.forEach(function (sl, i) {
      sl.i = i;
      sl.cells = [];
      for (var k = 0; k < sl.len; k++) sl.cells.push(sl.dir === "a" ? [sl.r, sl.c + k] : [sl.r + k, sl.c]);
      sl.word = sl.cells.map(function (x) { return rows[x[0]][x[1]]; }).join("");
    });
    return out;
  }
  function shuffled(list, seedStr) {
    // Deterministic per day, so the bank is the same order for everyone and across reloads.
    var h = 0, i;
    for (i = 0; i < seedStr.length; i++) h = (h * 31 + seedStr.charCodeAt(i)) >>> 0;
    var a = list.slice();
    for (i = a.length - 1; i > 0; i--) {
      h = (h * 1103515245 + 12345) >>> 0;
      var j = h % (i + 1), t = a[i]; a[i] = a[j]; a[j] = t;
    }
    return a;
  }

  /* ---- state ---- */
  function key() { return "ftl-day-" + date; }
  function blank() { return { placed: {}, done: false, win: false, t: 0 }; }

  function lettersAt() {
    // Map "r,c" -> letter, from every word currently placed.
    var m = {};
    Object.keys(st.placed).forEach(function (si) {
      var sl = P.slots[si], w = st.placed[si];
      sl.cells.forEach(function (cell, k) { m[cell[0] + "," + cell[1]] = w[k]; });
    });
    return m;
  }
  function fitsIn(sl, w) {
    if (w.length !== sl.len) return false;
    var m = lettersAt();
    for (var k = 0; k < sl.len; k++) {
      var cell = sl.cells[k], have = m[cell[0] + "," + cell[1]];
      if (have && have !== w[k]) return false;
    }
    return true;
  }
  function used() { var u = {}; Object.keys(st.placed).forEach(function (si) { u[st.placed[si]] = (u[st.placed[si]] || 0) + 1; }); return u; }

  /* ---- render ---- */
  function render() {
    var g = $("grid"), n = P.rows.length;
    g.style.setProperty("--n", n);
    var m = lettersAt(), html = "", r, c;
    for (r = 0; r < n; r++) {
      for (c = 0; c < P.rows[r].length; c++) {
        if (P.rows[r][c] === "#") { html += '<div class="cell blk"></div>'; continue; }
        var ch = m[r + "," + c] || "";
        var inSel = sel && sel.kind === "slot" && sel.sl.cells.some(function (x) { return x[0] === r && x[1] === c; });
        html += '<div class="cell' + (ch ? " on" : "") + (inSel ? " hl" : "") + '" data-r="' + r + '" data-c="' + c + '" role="button" tabindex="0">' + (ch ? "<b>" + ch + "</b>" : "") + "</div>";
      }
    }
    g.innerHTML = html;

    var u = used(), seen = {}, b = "";
    P.bank.forEach(function (w, i) {
      seen[w] = (seen[w] || 0) + 1;
      var isUsed = seen[w] <= (u[w] || 0);
      var on = sel && sel.kind === "word" && sel.i === i;
      b += '<button type="button" class="bw' + (isUsed ? " used" : "") + (on ? " on" : "") + '" data-i="' + i + '"' + (isUsed ? " disabled" : "") + ">" + w + "</button>";
    });
    $("bank").innerHTML = b;
    $("howto").hidden = st.done;
  }

  function place(sl, w) {
    st.placed[sl.i] = w; sel = null; put(key(), st); render();
    if (Object.keys(st.placed).length === P.slots.length) check(true);
  }
  function lift(sl) { delete st.placed[sl.i]; put(key(), st); render(); }

  function slotAt(r, c, prefer) {
    var hit = P.slots.filter(function (sl) { return sl.cells.some(function (x) { return x[0] === r && x[1] === c; }); });
    if (!hit.length) return null;
    if (prefer) { var p = hit.filter(function (sl) { return sl.len === prefer; }); if (p.length) return p[0]; }
    return hit[0];
  }

  /* ---- events ---- */
  $("grid").addEventListener("click", function (e) {
    if (!P || !st) return;
    var cell = e.target.closest(".cell"); if (!cell || cell.classList.contains("blk") || st.done) return;
    var r = +cell.dataset.r, c = +cell.dataset.c;
    if (sel && sel.kind === "word") {
      var w = P.bank[sel.i], sl = slotAt(r, c, w.length);
      if (!sl) return;
      if (sl.len !== w.length) { say(w + " is " + w.length + " letters; that slot takes " + sl.len + "."); return; }
      if (st.placed[sl.i]) { say("Something is already there. Tap it to take it out."); return; }
      if (!fitsIn(sl, w)) { say("That clashes with a letter already placed."); return; }
      say(""); place(sl, w);
      return;
    }
    var filled = P.slots.filter(function (sl2) { return st.placed[sl2.i] && sl2.cells.some(function (x) { return x[0] === r && x[1] === c; }); });
    if (filled.length) { lift(filled[filled.length - 1]); say("Taken out."); }
  });
  $("bank").addEventListener("click", function (e) {
    if (!P || !st) return;
    var w = e.target.closest(".bw"); if (!w || st.done) return;
    var i = +w.dataset.i;
    sel = (sel && sel.kind === "word" && sel.i === i) ? null : { kind: "word", i: i };
    say(sel ? "Now tap where " + P.bank[i] + " goes." : "");
    render();
  });
  $("clear").addEventListener("click", function () { if (!P || !st || st.done) return; st.placed = {}; sel = null; put(key(), st); render(); say(""); });
  $("check").addEventListener("click", function () { if (P && st) check(false); });
  $("give").addEventListener("click", function () {
    if (!P || !st || st.done) return;
    P.slots.forEach(function (sl) { st.placed[sl.i] = sl.word; });
    finish(false);
  });

  function check(auto) {
    if (!P || !st || st.done) return;
    var wrong = P.slots.filter(function (sl) { return st.placed[sl.i] !== sl.word; });
    if (!wrong.length) { finish(true); return; }
    if (auto) { say(wrong.length === 1 ? "One word is in the wrong place." : wrong.length + " words are in the wrong place."); return; }
    var placedN = Object.keys(st.placed).length;
    say(placedN === 0 ? "Nothing placed yet." : (placedN - wrong.length) + " of " + P.slots.length + " right so far.");
  }

  function finish(win) {
    st.done = true; st.win = win; st.t = Math.round((Date.now() - t0) / 1000);
    clearInterval(tick); put(key(), st);
    if (date === today && stats.last !== today) {
      var yest = stats.last && dayNum(today) - dayNum(stats.last) === 1;
      stats.played++; if (win) stats.wins++;
      stats.streak = win ? (yest ? stats.streak + 1 : 1) : 0;
      if (stats.streak > stats.best) stats.best = stats.streak;
      stats.last = today; put(SKEY, stats);
    }
    render(); result();
  }

  function result() {
    var r = $("result"); r.hidden = false;
    var pct = stats.played ? Math.round(stats.wins / stats.played * 100) : 0;
    var share = NAME + " #" + P.number + " \u00b7 " + P.difficulty + "\n" + (st.win ? "\u2705 " + fmt(st.t) : "\u274c") + "\nmaladywise.com/fittula/";
    r.innerHTML = '<p class="verdict">' + (st.win ? "Solved in " + fmt(st.t) + "." : "Grid revealed.") + "</p>" +
      '<div class="stats"><div><b>' + stats.played + "</b><span>Played</span></div><div><b>" + pct + "</b><span>Win %</span></div>" +
      "<div><b>" + stats.streak + "</b><span>Streak</span></div><div><b>" + stats.best + "</b><span>Best</span></div></div>" +
      '<button class="btn" type="button" id="ftl-share">Share</button>';
    var sb = document.getElementById("ftl-share");
    if (sb) sb.addEventListener("click", function () {
      if (navigator.share) navigator.share({ text: share }).catch(function () {});
      else if (navigator.clipboard) navigator.clipboard.writeText(share).then(function () { say("Copied."); });
    });
  }

  /* ---- boot ---- */
  function month(d) { return d.slice(0, 7); }
  function start(d) {
    date = d;
    fetch(BASE + "puzzles/" + month(d) + ".json", { cache: "no-cache" })
      .then(function (x) { return x.json(); })
      .then(function (list) {
        var hit = list.filter(function (x) { return x.date === d; })[0];
        if (!hit) { say("No puzzle for that day."); return; }
        P = hit; P.slots = slots(P.rows);
        P.bank = shuffled(P.slots.map(function (sl) { return sl.word; }), d);
        st = load(key(), null) || blank();
        if (typeof st.placed !== "object" || st.placed === null) st.placed = {};
        $("eyebrow").textContent = (d === today ? NAME : "Archive") + " \u00b7 #" + P.number + " \u00b7 " + nice(d);
        var b = $("badge"); b.hidden = false; b.className = "badge " + P.difficulty; b.textContent = P.difficulty;
        t0 = Date.now() - (st.t || 0) * 1000;
        clearInterval(tick);
        if (!st.done) tick = setInterval(function () { $("timer").textContent = fmt(Math.round((Date.now() - t0) / 1000)); }, 1000);
        else $("timer").textContent = fmt(st.t || 0);
        render();
        if (st.done) result();
        else say(d === today ? "" : "Archive grid. Doesn't count towards your streak.");
        archive(list);
      })
      .catch(function () { say("Couldn't load today's puzzle."); });
  }
  function archive(list) {
    var a = $("alist"); if (!a) return;
    a.innerHTML = list.filter(function (x) { return x.date <= today; }).reverse().map(function (x) {
      return '<button type="button" class="arow' + (x.date === date ? " on" : "") + '" data-d="' + x.date + '"><span>#' + x.number + " \u00b7 " + nice(x.date) + "</span><span>" + x.difficulty + "</span></button>";
    }).join("");
    a.onclick = function (e) { var btn = e.target.closest(".arow"); if (btn) start(btn.dataset.d); };
  }
  window.MW_openArchive = function () { var d = $("archive"); if (d) d.open = true; };
  start(today);
})();
