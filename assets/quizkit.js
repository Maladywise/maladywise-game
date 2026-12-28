/* Quizkit: turns crawlable quiz markup into a playable multiple-choice quiz. Used by /anatomy-quiz/, /ecg-quiz/,
   /medical-terminology-quiz/. Markup (questions stay in the HTML so search engines and no-JS readers get a plain Q&A list):
   <section class="qk" data-id="brain" data-title="Brain anatomy quiz" data-emoji="🧠">
     <ol class="qk-list"><li class="qk-q" data-a="2"> <p class="qk-n">…</p> <h3 class="qk-p">Question</h3>
       [<figure class="qk-art">svg</figure>] [<div class="qk-ecg" data-ecg='{cfg}' data-seed="…">]
       <ol class="qk-opts"><li>A</li><li>B</li>…</ol>
       <details class="qk-ans"><summary>Show answer</summary><p><b>Answer: …</b> <span class="why">…</span></p></details></li></ol>
     [<div class="qk-more" hidden><a href="…">Another quiz</a>…</div>]  (end-screen links; falls back to the page's #more list)
   </section>
   data-a = index (0-based) of the correct option. ECG strips need /arrhythmix/ecg.js loaded first (window.ARX_ECG).
   Best scores: localStorage "qk-best-<id>"; hub cards with data-qk-best="<id>" show them. */
(function () {
  "use strict";
  function get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function put(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  function pick(a) { return a[Math.floor(Math.random() * a.length)]; }

  // 28 Dec 2026 (owner): "a traffic light system for quizzes, ie allow to go to next topic".
  // The games get a green Next / amber More / red Skip bar under the answer; quizzes had nothing
  // but a Try again button, so a finished quiz was a dead end. Same three buttons, same colours,
  // built from data/quiz-list.json so every quiz gets one without touching 79 pages. The next
  // topic is the one after this in the list, skip is the one after that, and both wrap round.
  var QLIST = null;
  function quizList() {
    if (QLIST) return Promise.resolve(QLIST);
    return fetch("/data/quiz-list.json").then(function (r) { return r.json(); }).then(function (j) {
      QLIST = Array.isArray(j) ? j : []; return QLIST;
    }).catch(function () { QLIST = []; return QLIST; });
  }
  function hereIs(list) {
    var here = location.pathname.replace(/\/+$/, "/") || "/";
    for (var i = 0; i < list.length; i++) if (list[i][0] === here) return i;
    return -1;
  }
  function trafficBar(box, pool, served) {
    quizList().then(function (list) {
      if (!list.length || box.querySelector(".qk-lights")) return;
      // 28 Dec 2026: the list began as top-level quizzes only, so the 31 sub-topic pages
      // (/anatomy-quiz/eye/ and friends) matched nothing and were sent to the top of the list,
      // out of the set the player was working through. Entries now carry their family, and a
      // sub-topic cycles within its own family before anything else.
      var i = hereIs(list);
      var fam = i >= 0 ? list[i][2] : "";
      var ring = fam ? list.filter(function (x) { return x[2] === fam; }) : list;
      if (ring.length < 2) ring = list;                 // a family of one: fall back to everything
      var j = -1, k;
      for (k = 0; k < ring.length; k++) if (i >= 0 && ring[k][0] === list[i][0]) j = k;
      var nxt = ring.length > 1 ? ring[(j + 1 + ring.length) % ring.length] : null;
      var skp = ring.length > 2 ? ring[(j + 2 + ring.length) % ring.length] : null;
      if (i < 0) { nxt = list[0]; skp = list[1] || null; }
      var more = pool > served;
      var h2 = '<div class="qk-lights">';
      if (nxt) h2 += '<a class="qkl go" href="' + nxt[0] + '"><b>Next: ' + esc(nxt[1]) + "</b><small>another topic</small></a>";
      h2 += '<button type="button" class="qkl mid"' + (more ? "" : " disabled") + '><b>More of this</b><small>' +
        (more ? "another " + served + " questions" : "no more written yet") + "</small></button>";
      if (skp) h2 += '<a class="qkl skip" href="' + skp[0] + '"><b>Skip to</b><small>' + esc(skp[1]) + "</small></a>";
      h2 += "</div>";
      // Sit the lights directly under the score buttons. Pages that already carry a long
      // "Try another quiz" list keep it below as the full index; the lights are the quick way on.
      var mr = box.querySelector(".qk-mr");
      if (mr) mr.insertAdjacentHTML("beforebegin", h2);
      else box.insertAdjacentHTML("beforeend", h2);
      var mid = box.querySelector(".qkl.mid");
      if (mid && more) mid.onclick = function () { location.hash = ""; location.reload(); };
    });
  }

  function h(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  var YES = ["Correct.", "Spot on.", "Nailed it.", "Textbook.", "Yes. Smug is allowed.", "Right first time.", "Correct. The examiners nod."];
  var NO = ["Not quite.", "Close, but no.", "Nope. Happens to the best of us.", "Not this time.", "Wrong, but now you know.", "Not quite. Rematch later."];
  function line(p) {
    return p === 1 ? "Perfect score. Frankly suspicious." : p >= 0.8 ? "Excellent. You could teach this." : p >= 0.6 ? "Solid pass. A little revision and you’re flying." :
      p >= 0.4 ? "Getting there. The explanations are a free lesson." : "Tough round. Read the answers, then have another go.";
  }

  function drawEcg(box) {
    if (!window.ARX_ECG || box.getAttribute("data-done")) return;
    try {
      var cfg = JSON.parse(box.getAttribute("data-ecg")), r = ARX_ECG.render(cfg, box.getAttribute("data-seed") || "qk");
      box.innerHTML = r.svg; box.setAttribute("data-done", "1");
      if (cfg.layout === "12") box.classList.add("twelve");
    } catch (e) { /* keep the text fallback */ }
  }

  function init(sec) {
    var qs = [].slice.call(sec.querySelectorAll(".qk-q"));
    if (!qs.length) return;
    var id = sec.getAttribute("data-id") || "quiz", title = sec.getAttribute("data-title") || document.title.split(" | ")[0];
    var emoji = sec.getAttribute("data-emoji") || "✅", more = sec.querySelector(".qk-more") || document.getElementById("more");
    var cur = 0, score = 0, marks = [];
    sec.classList.add("qk-on");
    [].forEach.call(sec.querySelectorAll(".qk-ecg[data-ecg]"), drawEcg);

    // 25 Dec 2026 (owner): say how big the bank is, so ten of sixty-two reads as a sample
    // rather than the whole quiz.
    var pool = +sec.getAttribute("data-banked") || qs.length;
    var bar = h("div", "qk-bar", '<span class="pos"></span><span class="trk"><i></i></span><span class="sc"></span>' +
      (pool > qs.length ? '<span class="qk-pool">' + qs.length + " of " + pool + "</span>" : ""));
    bar.setAttribute("aria-live", "polite");
    sec.insertBefore(bar, sec.querySelector(".qk-list"));

    qs.forEach(function (q, qi) {
      var ans = +q.getAttribute("data-a"), lis = [].slice.call(q.querySelectorAll(".qk-opts > li"));
      var why = q.querySelector(".qk-ans .why"), fb = h("div", "qk-fb"); fb.hidden = true; fb.setAttribute("aria-live", "polite");
      var next = h("button", "qk-next", qi === qs.length - 1 ? "See your score" : "Next question"); next.type = "button"; next.hidden = true;
      q.querySelector(".qk-opts").insertAdjacentElement("afterend", fb); fb.insertAdjacentElement("afterend", next);
      var btns = lis.map(function (li, i) {
        var b = h("button", "", '<span class="k">' + "ABCDEF".charAt(i) + "</span><span>" + li.innerHTML + "</span>"); b.type = "button";
        li.innerHTML = ""; li.appendChild(b);
        b.onclick = function () {
          if (q.getAttribute("data-done")) return; q.setAttribute("data-done", "1");
          var right = i === ans; if (right) score++; marks[qi] = right;
          btns.forEach(function (x, j) { x.disabled = true; if (j === ans) x.classList.add("ok"); else if (j === i) x.classList.add("no"); else x.classList.add("dim"); });
          fb.className = "qk-fb " + (right ? "ok" : "no");
          fb.innerHTML = "<b>" + (right ? pick(YES) : pick(NO) + " It’s " + btns[ans].lastChild.innerHTML + ".") + "</b>" + (why ? why.innerHTML : "");
          fb.hidden = false; next.hidden = false;
          var svg = q.querySelector("svg.ecg"); if (svg) svg.classList.add("show");
          upd(); try { next.focus({ preventScroll: true }); } catch (e) {}
        };
        return b;
      });
      next.onclick = function () { stopAuto(); if (qi < qs.length - 1) show(qi + 1, true); else end(); };
    });

    // auto-advance 3 seconds after an answer (paused while the pointer rests on the explanation); arrows move between questions
    var autoT = null, autoI = null, hold = false;
    function stopAuto() { clearTimeout(autoT); clearInterval(autoI); autoT = autoI = null; qs.forEach(function (q) { var b = q.querySelector(".qk-next"); if (b && b._lab) b.textContent = b._lab; }); }
    // 24 Dec 2026 (owner): "Remove all timed prompts to move to next page. Make it a manual
    // click." The Next button used to show a three-second countdown and move on by itself,
    // including onto the score page. It now waits for a tap. stopAuto() is kept because the
    // keyboard and click handlers still call it, and because an older page may be cached
    // mid-countdown. Timed animations on the score page are untouched.
    document.addEventListener("keydown", function (e) {
      if (!sec.classList.contains("qk-on") || sec.querySelector(".qk-end") || e.altKey || e.ctrlKey || e.metaKey) return;
      var tg = e.target && e.target.tagName; if (/^(INPUT|TEXTAREA|SELECT)$/.test(tg)) return;
      if (document.querySelectorAll("section.qk.qk-on").length > 1 && !sec.contains(document.activeElement) && sec.getBoundingClientRect().top > innerHeight) return;
      if (e.key === "ArrowRight") { e.preventDefault(); stopAuto(); if (cur < qs.length - 1) show(cur + 1, true); else if (marks.filter(function (m) { return m != null; }).length) end(); }
      else if (e.key === "ArrowLeft") { e.preventDefault(); stopAuto(); if (cur > 0) show(cur - 1, true); }
      else if (/^[a-fA-F1-6]$/.test(e.key)) { var k = /\d/.test(e.key) ? +e.key - 1 : "abcdef".indexOf(e.key.toLowerCase()); var b = qs[cur].querySelectorAll(".qk-opts button")[k]; if (b && !b.disabled) { e.preventDefault(); b.click(); } }
    });

    function upd() {
      var done = marks.filter(function (m) { return m != null; }).length;
      bar.querySelector(".pos").textContent = "Question " + Math.min(cur + 1, qs.length) + " of " + qs.length;
      bar.querySelector(".sc").textContent = "Score " + score;
      bar.querySelector("i").style.width = (100 * done / qs.length) + "%";
    }
    function show(i, scroll) {
      qs.forEach(function (q, j) { q.classList.toggle("cur", j === i); });
      cur = i; upd();
      if (scroll) { var top = bar.getBoundingClientRect().top; if (top < 60 || top > window.innerHeight * 0.5) scrollTo_(bar); }
    }
    function end() {
      var n = qs.length, p = score / n, k = "qk-best-" + id, best = +get(k) || 0;
      if (score > best) put(k, score);
      // Quiz log for /me/ (topic accuracy, trend). 26 Nov 2026
      try { var ql = JSON.parse(localStorage.getItem("mw-qlog") || "[]"); var dd; try { dd = new Intl.DateTimeFormat("en-CA", { timeZone: "Australia/Sydney" }).format(new Date()); } catch (e2) { dd = new Date().toISOString().slice(0, 10); }
        ql.push({ q: id, s: score, n: n, at: dd, h: new Date().getHours() }); localStorage.setItem("mw-qlog", JSON.stringify(ql.slice(-400))); } catch (e) {}
      stopAuto();
      var grid = qs.map(function (q, i) { return marks[i] == null ? "⬜" : marks[i] ? "🟩" : "🟥"; }).join("");
      var url = location.origin + location.pathname + (sec.id && document.querySelectorAll(".qk").length > 1 ? "#" + sec.id : "");
      var share = "Malady Wise " + title + ": " + score + "/" + n + " " + emoji + "\n" + grid + "\n" + url;
      var box = h("div", "qk-end");
      box.innerHTML = '<p class="qk-big">' + score + "/" + n + '</p><p class="qk-line">' + line(p) + '</p><p class="qk-grid" aria-label="' + score + " right, " + (n - score) + ' wrong">' + grid + "</p>" +
        '<p class="qk-bst">' + (score > best && best ? "New best! Previous best " + best + "/" + n + "." : best ? "Your best: " + Math.max(best, score) + "/" + n + "." : "") + "</p>" +
        '<button type="button" class="qk-btn sh">Share score</button><button type="button" class="qk-btn ghost again">' + (pool > qs.length ? "Another " + qs.length + " questions" : "Try again") + '</button><button type="button" class="qk-btn ghost rv">Review answers</button><p class="qk-copied" aria-live="polite"></p>';
      if (more) { var m = h("div", "qk-mr", "<b>" + (more.getAttribute("data-label") || "Try another quiz") + "</b>"); [].forEach.call(more.querySelectorAll("a"), function (a) { m.appendChild(a.cloneNode(true)); }); box.appendChild(m); }
      qs.forEach(function (q) { q.classList.remove("cur"); });
      bar.hidden = true;
      sec.querySelector(".qk-list").insertAdjacentElement("beforebegin", box);
      box.querySelector(".sh").onclick = function () {
        var msg = box.querySelector(".qk-copied");
        if (navigator.share) { navigator.share({ text: share }).catch(function () {}); return; }
        try { navigator.clipboard.writeText(share).then(function () { msg.textContent = "Copied. Paste it anywhere."; }, function () { msg.textContent = share; }); } catch (e) { msg.textContent = share; }
      };
      box.querySelector(".again").onclick = function () { location.hash = sec.id || ""; location.reload(); };
      box.querySelector(".rv").onclick = function () { sec.classList.add("rev"); this.hidden = true; };
      trafficBar(box, pool, qs.length);
      // 13 Dec 2026 (owner): block:"start" put the score under the sticky site header, so the panel
      // opened half cut off. Scroll by hand, allowing for whatever is pinned to the top.
      scrollTo_(box);
      try { if (window.gtag) gtag("event", "quiz_complete", { quiz: id, score: score, of: n }); } catch (e) {}
    }
    show(0, false);
    var hint = h("p", "qk-keys", "Tip: use \u2190 \u2192 to move between questions, or A to F to answer.");
    bar.insertAdjacentElement("afterend", hint);
  }

  function hub() {
    [].forEach.call(document.querySelectorAll("[data-qk-best]"), function (el) {
      var b = get("qk-best-" + el.getAttribute("data-qk-best")), n = el.getAttribute("data-qk-n");
      if (b != null) el.textContent = "Your best: " + b + (n ? "/" + n : "");
    });
  }
  function normieNote() {
    try {
      if (!(window.MW_mode && MW_mode() === "normie")) return;
      var h1 = document.querySelector("main h1"); if (!h1) return;
      var n = h("p", "qk-note", "Heads up: this one’s a medical quiz, Normie mode or not. Fancy something lighter? <a href=\"/\">Today’s Normie games</a>.");
      h1.insertAdjacentElement("afterend", n);
    } catch (e) {}
  }
  // Question banks (30 Nov 2026): a quiz with data-bank="/data/quizbank/<id>.json" mixes its own questions with past daily
  // Triviosis questions on the same topic and plays a fresh random set of up to 15 each time. Without JS, the fixed list stays.
  // 25 Dec 2026 (owner): "limit each quiz to 10 questions ... after the 10 you can run it back
  // and do 10 more if there are that many available."
  var PER_PLAY = 10;
  // Questions already served, per quiz, so a second round is new material rather than a reshuffle
  // of the same ten. Cleared and started again once the bank has been seen through.
  function seenKey(id) { return "qk-seen-" + id; }
  // qkey() returns a PAIR of fingerprints for the duplicate check, so it cannot be used as a
  // set member: indexOf on an array of arrays never matches and every question looked unseen.
  function skey(q) { return qkey(q)[0]; }
  function seenList(id) { try { return JSON.parse(get(seenKey(id)) || "[]") || []; } catch (e) { return []; } }
  function markSeen(id, keys, total) {
    var l = seenList(id).concat(keys);
    if (l.length >= total) l = [];           // been through the bank: start it again
    put(seenKey(id), JSON.stringify(l.slice(-400)));
  }
  function esc(t) { return String(t == null ? "" : t).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;" }[c]; }); }
  function sydToday() { try { return new Intl.DateTimeFormat("en-CA", { timeZone: "Australia/Sydney" }).format(new Date()); } catch (e) { return new Date().toISOString().slice(0, 10); } }
  function headroom() {
    // Height of whatever is pinned to the top right now (the site header, a sticky bar), plus a gap.
    var h = 0;
    [].forEach.call(document.querySelectorAll("header, .bar, [data-mw-sticky]"), function (el) {
      var cs = getComputedStyle(el);
      if (cs.position !== "sticky" && cs.position !== "fixed") return;
      var r = el.getBoundingClientRect();
      if (r.top <= 2 && r.height) h = Math.max(h, r.bottom);
    });
    return h + 12;
  }
  function scrollTo_(el) {
    try {
      var y = window.pageYOffset + el.getBoundingClientRect().top - headroom();
      window.scrollTo({ top: Math.max(0, y), behavior: "smooth" });
    } catch (e) { try { el.scrollIntoView(); } catch (e2) {} }
  }
  function shuffle(a) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function bankItem(q) {
    var opts = shuffle([q.a].concat(q.w)), ai = opts.indexOf(q.a), li = h("li", "qk-q");
    li.setAttribute("data-a", ai);
    if (q.lv) li.setAttribute("data-lv", q.lv);
    // 26 Dec 2026: a bank question can now carry a picture, so the imaging quizzes can draw on
    // past Opacitis rounds. The credit line is part of the question, not decoration: these
    // images are used under their licence and the attribution travels with them.
    var fig = "";
    if (q.img && q.img.url) {
      var cred = esc(q.img.author || q.img.source || "");
      if (q.img.licence) {
        cred += (cred ? " \u00b7 " : "") + (q.img.licence_url
          ? '<a href="' + esc(q.img.licence_url) + '" target="_blank" rel="noopener">' + esc(q.img.licence) + "</a>"
          : esc(q.img.licence));
      }
      if (q.img.page) cred += ' \u00b7 <a href="' + esc(q.img.page) + '" target="_blank" rel="noopener">source</a>';
      fig = '<figure class="qk-xr"><img src="' + esc(q.img.url) + '" alt="' + esc(q.img.alt || "") +
        '" loading="lazy" decoding="async" referrerpolicy="no-referrer">' +
        (cred ? "<figcaption>" + cred + "</figcaption>" : "") + "</figure>";
    }
    li.innerHTML = '<p class="qk-n"></p>' + (q.ctx ? '<p class="qk-case">' + esc(q.ctx) + "</p>" : "") +
      '<h3 class="qk-p">' + esc(q.q) + '</h3>' + fig + '<ol class="qk-opts" type="A">' + opts.map(function (o) { return "<li>" + esc(o) + "</li>"; }).join("") +
      '</ol><details class="qk-ans"><summary>Show answer</summary><p><b>Answer: ' + esc(q.a) + '.</b> <span class="why">' + esc(q.e || "") +
      (q.src ? ' <small class="qk-src">From <a href="' + esc(q.href || "/triviosis/archive/") + '">' + esc(q.src) + "</a>.</small>" : "") + "</span></p></details>";
    return li;
  }
  function qkey(li) {
    // Two fingerprints per question: the stem, and the text of the correct answer. Either colliding
    // means the player would be asked the same thing twice.
    function flat(t) { return String(t || "").replace(/<[^>]*>/g, " ").replace(/[^a-z0-9 ]/gi, "").replace(/\s+/g, " ").trim().toLowerCase(); }
    var stem = li.querySelector(".qk-p"), opts = li.querySelectorAll(".qk-opts > li"), ai = +li.getAttribute("data-a");
    var ans = opts && opts[ai] ? opts[ai] : null;
    // 26 Dec 2026: a case vignette or an image carries the question, and the stem above it is
    // deliberately generic - "What is the most likely diagnosis?" is the stem of dozens of
    // different cases. Fingerprinting the stem alone collapsed 32 cases into 19. Include the
    // vignette and the picture, so the fingerprint is the question as the player meets it.
    var ctx = li.querySelector(".qk-case"), img = li.querySelector("figure img");
    var who = flat(stem && stem.textContent) + " " + flat(ctx && ctx.textContent) +
      " " + (img ? img.getAttribute("src") || "" : "");
    return [who.trim(), flat(ans && ans.textContent)];
  }
  function dedupe(items) {
    var seenQ = {}, seenA = {}, out = [];
    items.forEach(function (li) {
      var k = qkey(li), q = k[0], a = k[1];
      if (q && seenQ[q]) return;
      if (a && a.length > 3 && seenA[a]) return;
      if (q) seenQ[q] = 1;
      if (a) seenA[a] = 1;
      out.push(li);
    });
    return out;
  }
  // Deal one round: unseen questions first, then shuffle, then the first ten.
  // 25 Dec 2026 (owner): "3 easy, 3 medium, 3 hard, 1 einstein or extra hard".
  // Each question carries a level 1-4 (data-lv, or lv in a bank file). A round is built
  // to this shape and served in it, so question 10 is always the hardest one going.
  // 26 Dec 2026 (owner): "make the easy med hard thing a rough guide". It was a quota, and a
  // quota it could not meet - every quiz holds fewer than nine easy questions, so three rounds
  // of three easy each was never going to work and the shape was being faked by borrowing.
  // IDEAL is now a preference, not a requirement: take what the quiz actually has at each level
  // up to the ideal, then spread the remaining slots across whatever is left, nearest level
  // first. The round still climbs from easiest to hardest and still ends on the hardest
  // question available; how many sit on each rung depends on what has been written.
  var IDEAL = { 1: 3, 2: 3, 3: 3, 4: 1 };
  // 26 Dec 2026 (owner): cap the einstein rung. Late in a bank the easier unseen questions run
  // out and a round could come back as ten einstein questions in a row - correct by the rules,
  // miserable to play. Three is enough of a sting.
  var MOST = { 1: 10, 2: 10, 3: 10, 4: 3 };
  function lvOf(q) { var v = +(q.getAttribute("data-lv") || 0); return v >= 1 && v <= 4 ? v : 2; }

  // Four shelves per level: the quiz's own unseen questions, borrowed unseen, its own seen,
  // then borrowed seen. A slot is filled from the first shelf that can supply it, so this
  // quiz's subject beats a borrowed one and a question never asked beats a repeat.
  function ladder(order, n, seen) {
    function shelves() { return { 1: [], 2: [], 3: [], 4: [] }; }
    var ownNew = shelves(), ownOld = shelves(), shNew = shelves(), shOld = shelves();
    order.forEach(function (q) {
      var isShared = !!q.getAttribute("data-shared"), isSeen = seen.indexOf(skey(q)) >= 0;
      (isShared ? (isSeen ? shOld : shNew) : (isSeen ? ownOld : ownNew))[lvOf(q)].push(q);
    });
    var fresh = [ownNew, shNew], stale = [ownOld, shOld];
    function count(group, lv) {
      var t = 0;
      group.forEach(function (sh) { t += sh[lv].length; });
      return t;
    }
    // Plan against the unseen questions, so the shape adapts as a player works through a bank
    // instead of asking for the same rungs every round and refilling them with repeats.
    function supply(lv) { return count(fresh, lv) || count(stale, lv); }
    // How many to ask at each level: the ideal where it exists, then share out the rest.
    var want = { 1: 0, 2: 0, 3: 0, 4: 0 }, left = {}, slots = 0, lv;
    for (lv = 1; lv <= 4; lv++) {
      left[lv] = supply(lv);
      want[lv] = Math.min(IDEAL[lv], left[lv]);
      left[lv] -= want[lv];
      slots += want[lv];
    }
    for (var guard = 0; slots < n && guard < 40; guard++) {
      var best = 0, bestD = 99;
      for (lv = 1; lv <= 4; lv++) {
        if (!left[lv] || want[lv] >= MOST[lv]) continue;
        // prefer the rung closest to where the ideal ran out, so the curve stays smooth
        var d = want[lv] < IDEAL[lv] ? 0 : want[lv] - IDEAL[lv] + 1;
        if (d < bestD) { bestD = d; best = lv; }
      }
      if (!best) break;
      want[best]++; left[best]--; slots++;
    }
    // The plan above counts unseen questions, which can be fewer than a full round late in a
    // bank. Top up from everything that exists so a round always deals ten where ten exist.
    for (lv = 1; lv <= 4; lv++) left[lv] = count(fresh, lv) + count(stale, lv) - want[lv];
    for (var g2 = 0; slots < n && g2 < 40; g2++) {
      var pick2 = 0;
      for (lv = 1; lv <= 4; lv++) {
        if (left[lv] <= 0 || want[lv] >= MOST[lv]) continue;
        if (!pick2 || want[lv] < want[pick2]) pick2 = lv;
      }
      if (!pick2) break;
      want[pick2]++; left[pick2]--; slots++;
    }
    var plan = [];
    for (lv = 1; lv <= 4; lv++) { for (var k = 0; k < want[lv]; k++) plan.push(lv); }
    // Fill order matters more than the plan does. An unseen question one rung away beats a
    // repeat on the exact rung, which is what stops round two asking the same things.
    // The cap has to hold here, not only in the plan. When the easier unseen questions run out,
    // the spread below is what reaches for a harder rung, and that is how a round of ten
    // einstein questions happened: the plan asked for easy ones and the fill substituted.
    var taken = { 1: 0, 2: 0, 3: 0, 4: 0 };
    function grab(group, lv) {
      if (lv < 1 || lv > 4) return null;
      if (taken[lv] >= MOST[lv]) return null;
      for (var i = 0; i < group.length; i++) {
        if (group[i][lv].length) { taken[lv]++; return group[i][lv].shift(); }
      }
      return null;
    }
    function from(group, lv, spread) {
      var q = grab(group, lv);
      if (q || !spread) return q;
      for (var d = 1; d <= 3; d++) {
        q = grab(group, lv - d) || grab(group, lv + d);
        if (q) return q;
      }
      return null;
    }
    var out = [];
    plan.forEach(function (lv) {
      var q = from(fresh, lv, false) || from(fresh, lv, true) ||
              from(stale, lv, false) || from(stale, lv, true);
      if (q) out.push(q);
    });
    out.sort(function (a, b) { return lvOf(a) - lvOf(b); });
    return out;
  }

  function deal(sec, list, all) {
    var id = sec.getAttribute("data-id") || "quiz";
    var seen = seenList(id), total = all.length;
    var fresh = [], old = [];
    shuffle(all).forEach(function (q) { (seen.indexOf(skey(q)) < 0 ? fresh : old).push(q); });
    var order = fresh.concat(old), n = Math.min(PER_PLAY, total);
    [].slice.call(list.querySelectorAll(".qk-q")).forEach(function (q) { if (q.parentNode) q.parentNode.removeChild(q); });
    var served = ladder(order, n, seen);
    served.forEach(function (q, i) { var lab = q.querySelector(".qk-n"); if (lab) lab.textContent = "Question " + (i + 1) + " of " + n; list.appendChild(q); });
    markSeen(id, served.map(skey), total);
    sec.setAttribute("data-banked", total);
  }

  // 25 Dec 2026 (owner): "You can use questions for different quizzes i.e. a liver question
  // might fit gastro but also alcohol." Rather than copy a question into every bank that
  // wants it, shared questions live once in _shared.json carrying their own topic tags, and
  // a quiz pulls in whichever match the tags on its section. One edit fixes it everywhere.
  var SHARED_URL = "/data/quizbank/_shared.json", sharedP = null;
  function sharedPool(tags) {
    if (!tags) return Promise.resolve([]);
    var want = tags.split(/\s*,\s*/).filter(Boolean);
    if (!want.length) return Promise.resolve([]);
    if (!sharedP) sharedP = fetch(SHARED_URL).then(function (r) { return r.json(); }).catch(function () { return { q: [] }; });
    return sharedP.then(function (b) {
      var today = sydToday();
      return (b.q || []).filter(function (q) {
        if (q.d && q.d > today) return false;
        var t = q.t || [];
        for (var i = 0; i < want.length; i++) if (t.indexOf(want[i]) >= 0) return true;
        return false;
      }).map(function (q) { var li = bankItem(q); li.setAttribute("data-shared", "1"); return li; });
    }).catch(function () { return []; });
  }

  function bank(sec, go) {
    var url = sec.getAttribute("data-bank"), list = sec.querySelector(".qk-list");
    if (!list || !window.fetch || !window.Promise) return go(sec);
    // 25 Dec 2026 (owner): a quiz with no bank file used to skip sampling entirely and ask all
    // of its questions. Every quiz is now ten a round, whether its pool is a bank or the page.
    var tags = sec.getAttribute("data-tags");
    if (!url) {
      var own0 = dedupe([].slice.call(list.querySelectorAll(".qk-q")));
      if (!tags) { if (own0.length) deal(sec, list, own0); return go(sec); }
      var t0 = setTimeout(function () { if (own0.length) deal(sec, list, own0); go(sec); }, 2500);
      return sharedPool(tags).then(function (sh) {
        clearTimeout(t0);
        var allq = dedupe(own0.concat(sh));
        if (allq.length) deal(sec, list, allq);
        go(sec);
      });
    }
    var done = false, t = setTimeout(function () { if (!done) { done = true; go(sec); } }, 2500); // slow network: play the fixed set
    fetch(url).then(function (r) { return r.json(); }).then(function (b) {
      if (done) return; done = true; clearTimeout(t);
      var today = sydToday(), own = [].slice.call(list.querySelectorAll(".qk-q"));
      // 25 Dec 2026: a bank question with no date is evergreen, not unreleased. The old test
      // required a date, so every question written straight into a bank rather than harvested
      // from a dated puzzle was silently dropped and never asked.
      var extra = (b.extra || []).filter(function (q) { return !q.d || q.d <= today; }).map(bankItem);
      // 13 Dec 2026 (owner): a round must never ask the same thing twice. The page's own questions and the
      // bank's are written separately, so the same fact can arrive from both in different words. Drop any
      // question whose wording or whose correct answer is already in the round.
      sharedPool(tags).then(function (sh) {
        deal(sec, list, dedupe(own.concat(extra, sh)));
        go(sec);
      });
    }).catch(function () { if (!done) { done = true; clearTimeout(t); go(sec); } });
  }
  function run() { [].forEach.call(document.querySelectorAll("section.qk"), function (sec) { bank(sec, init); }); hub(); normieNote(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", run); else run();
})();
