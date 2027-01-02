/* Zebritis: name a correct answer; the rarer it is, the more it scores. Five prompts a day from 1 Jan 2027, three before (Sydney time).
   Puzzles in puzzles/YYYY-MM.json: [{date, number, difficulty, prompts:[{q, a:[[name, tier, [synonyms]]...]}]}]
   Tiers in the data: 1 horse, 3 pony, 6 donkey, 10 zebra, 20 unicorn (one per prompt).
   Scoring is scaled 1-20 by rarity within each prompt (scaleP): the data unicorn scores 20; every other answer scores 1-19
   by its rarity rank (ties share the middle rank). Bands: horse 1-4, pony 5-8, donkey 9-13, zebra 14-17, unicorn 18-20.
   Live rarity: once a prompt has 500+ player answers that day, points come from real shares (see zApply).
   Ranked statistics prompts (optional): answer = [name, tier, [synonyms], "Wiki_Title" or null, rank, "value"?] and prompt "src" (short source line).
   Ties share a rank number. Never reorder a: saved picks are indices into it. */
(function () {
  "use strict";
  var script = document.currentScript, BASE = new URL(".", script.src).href, BUILD = "20", TRIES = 3, WIN = 24, CORE = 3;
  // 25 Dec 2026 (owner): January puzzles carry five prompts. Only the first CORE count
  // towards the score, the stars, the streak and the shared result; any beyond that are
  // bonus rounds, so the daily ask stays the same size it has been.
  function coreN() { return Math.min(CORE, P.prompts.length); }
  function hasBonus() { return P.prompts.length > coreN(); }
  var root = document.getElementById("zbr");
  // Normie mode: everyday prompts from puzzles/normie/, stats under "n-" keys (tracking prefixed "normie/" by the shell).
  var NORMIE = !!(window.MW_mode && MW_mode() === "normie"), PFX = NORMIE ? "n-" : "", PDIR = NORMIE ? "puzzles/normie/" : "puzzles/", FIRST = NORMIE ? "2026-10-24" : "2026-10-18";
  if (!document.querySelector("link[data-zbr]")) {
    var l = document.createElement("link"); l.rel = "stylesheet"; l.href = BASE + "zebritis.css?v=" + BUILD; l.setAttribute("data-zbr", ""); document.head.appendChild(l);
  }
  var TIER = {
    1: { e: "\ud83d\udc34", n: "Horse", m: ["Horse. Textbook, if a little predictable.", "Horse. Correct, and so is everyone else.", "Horse. The waiting room thanks you.", "Horse. Safe. Sensible. One point.", "Horse. Common things are common.", "Horse. Your GP supervisor would approve."] },
    3: { e: "\ud83d\udc0e", n: "Pony", m: ["Pony. Respectable.", "Pony. Off the beaten track, slightly.", "Pony. Registrar-level.", "Pony. A little less obvious. Nice.", "Pony. Good thinking.", "Pony. Above average."] },
    6: { e: "\ud83e\udecf", n: "Donkey", m: ["Donkey. Now we\u2019re talking.", "Donkey. Stubbornly obscure. Love it.", "Donkey. Consultant-level recall.", "Donkey. That\u2019s deep in the textbook.", "Donkey. Rare-ish. Lovely.", "Donkey. Someone stayed for the lecture."] },
    10: { e: "\ud83e\udd93", n: "Zebra", m: ["Zebra! Hoofbeats, but stripes.", "Zebra! Someone read the footnotes.", "Zebra! Frame it. Then go outside.", "Zebra! That\u2019s a case report.", "Zebra! The registrar is googling it.", "Zebra! Absolute stripes."] },
    20: { e: "\ud83e\udd84", n: "Unicorn", m: ["UNICORN! The single rarest answer. Mythical.", "Unicorn! Nobody else will get that. Probably.", "Unicorn! That\u2019s not a diagnosis, that\u2019s a legend.", "Unicorn! Write it up. Submit it. Retire.", "Unicorn! The textbook authors are taking notes."] }
  };
  var BANDK = function (v) { return v >= 18 ? 20 : v >= 14 ? 10 : v >= 9 ? 6 : v >= 5 ? 3 : 1; };
  (function () { for (var v = 1; v <= 20; v++) if (!TIER[v] || [1, 3, 6, 10, 20].indexOf(v) < 0) TIER[v] = TIER[BANDK(v)]; })();
  function scaleP(Q) { // data tiers -> scaled points (1-20), once per prompt
    if (!Q) return;
    (Q.prompts || []).concat(Q.spare ? [Q.spare] : []).forEach(function (x) {
      if (!x || x._scaled) return; x._scaled = 1;
      var t = x.a.map(function (a) { return a[1]; }), nu = t.filter(function (v) { return v < 20; }).length;
      var pts = t.map(function (v) {
        if (v >= 20) return 20;
        var lower = 0, eq = 0; t.forEach(function (w) { if (w < 20) { if (w < v) lower++; else if (w === v) eq++; } });
        var pr = nu > 1 ? (lower + (eq - 1) / 2) / (nu - 1) : 0;
        return Math.max(1, Math.min(19, Math.round(1 + 18 * pr)));
      });
      x.a.forEach(function (a, i) { a[1] = pts[i]; });
    });
  }
  var MISS = ["Not on our list. Try another.", "Hmm, not one we\u2019ve got. Another?", "Not on the list. Could be right, could be a guess. Try again.", "Nope. Think wider.", "Not on our list. Might be true, but not today.", "No match. Try a different angle.", "Not one of ours. Next.", "Not on the list. Think about mechanisms.", "No luck. Try another system.", "Not on our list. Spelling check?"];
  root.innerHTML =
    '<div class="wrap">' +
    ' <div class="head"><span class="eyebrow" id="zbr-eyebrow">Zebritis</span><span class="badge" id="zbr-badge"></span></div>' +
    ' <p class="legend"><span>\ud83d\udc34 1\u20134</span><span>\ud83d\udc0e 5\u20138</span><span>\ud83e\udecf 9\u201313</span><span>\ud83e\udd93 14\u201317</span><span>\ud83e\udd84 18\u201320</span></p>' +
    ' <div class="prog" id="zbr-prog"></div>' +
    ' <div class="zcard" id="zbr-card"></div>' +
    ' <div class="result" id="zbr-result" hidden></div>' +
    ' <p class="note" id="zbr-next"></p>' +
    ' <details class="archive" id="zbr-archive"><summary>Past puzzles</summary><div class="alist" id="zbr-alist"></div></details>' +
    "</div>";
  var $ = function (id) { return document.getElementById("zbr-" + id); };

  function sydToday() { try { return new Intl.DateTimeFormat("en-CA", { timeZone: "Australia/Sydney", year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date()); } catch (e) { return new Date().toISOString().slice(0, 10); } }
  function dayNum(d) { var p = d.split("-").map(Number); return Math.floor(Date.UTC(p[0], p[1] - 1, p[2]) / 864e5); }
  function nice(d) { return new Date(dayNum(d) * 864e5).toLocaleDateString("en-AU", { weekday: "short", day: "numeric", month: "short", timeZone: "UTC" }); }
  function load(k, d) { try { var v = JSON.parse(localStorage.getItem(k)); return v || d; } catch (e) { return d; } }
  function put(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function pick(a) { if (a.length < 2) return a[0]; var k = "mw-last-" + a[0].slice(0, 12), last; try { last = sessionStorage.getItem(k); } catch (e) {} var x, n = 0; do { x = a[Math.floor(Math.random() * a.length)]; } while (x === last && ++n < 8); try { sessionStorage.setItem(k, x); } catch (e) {} return x; }
  function cap(s) { return s.charAt(0).toUpperCase() + s.slice(1); }
  // ---------- ranks (optional 5th/6th answer elements) ----------
  function rk(a) { return typeof a[4] === "number" ? a[4] : null; }
  function isRanked(x) { return x.a.some(function (a) { return rk(a) !== null; }); }
  function joint(x, a) { var r = rk(a); return r !== null && x.a.filter(function (b) { return rk(b) === r; }).length > 1; }
  function rlab(x, a) { return (joint(x, a) ? "=" : "#") + rk(a); }
  function rsrc(x) { var s = x.src || String(x.note || "").split(/[:(]/)[0].trim(); return s.length > 90 ? s.slice(0, 88) + "\u2026" : s; }
  function rline(x, a) { return "Correct! " + (joint(x, a) ? "Joint #" : "#") + rk(a) + " on the list" + (a[5] ? " (" + a[5] + ")" : "") + " \u00b7 +" + a[1]; }

  var REAL = sydToday(), qd = new URLSearchParams(location.search).get("date");
  var day = (qd && /^\d{4}-\d{2}-\d{2}$/.test(qd)) ? qd : REAL;
  function isLive() { return day === REAL; }
  var SKEY = PFX + "zbr-stats", stats = load(SKEY, { played: 0, wins: 0, streak: 0, best: 0, last: null, dist: [0, 0, 0, 0, 0] });
  var KEY, st, P = null, cache = {};
  function loadDay() { KEY = PFX + "zbr-day-" + day; st = load(KEY, { i: 0, picks: [], tries: [], done: false, win: false }); }

  // ---------- matching ----------
  var STOP = /\b(the|a|an|disease|syndrome|sign|of|deficiency)\b/g;
  function norm(s) {
    return String(s).toLowerCase().replace(/[\u2019']/g, "").replace(/[\u00e0-\u00e5]/g, "a").replace(/[\u00e8-\u00eb]/g, "e").replace(/[\u00ec-\u00ef]/g, "i").replace(/[\u00f2-\u00f6]/g, "o").replace(/[\u00f9-\u00fc]/g, "u")
      .replace(/[^a-z0-9 ]+/g, " ").replace(/\s+/g, " ").trim();
  }
  function core(s) { var n = norm(s).replace(STOP, " ").replace(/\s+/g, " ").trim(); return n.length > 2 && /s$/.test(n) && !/ss$/.test(n) ? n.slice(0, -1) : n; }
  function lev(a, b) {
    if (Math.abs(a.length - b.length) > 2) return 9;
    var d = [], i, j; for (i = 0; i <= a.length; i++) d[i] = [i];
    for (j = 1; j <= b.length; j++) d[0][j] = j;
    for (i = 1; i <= a.length; i++) for (j = 1; j <= b.length; j++) d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    return d[a.length][b.length];
  }
  // spelling-tolerant key: drop medical endings and normalise sounds (toxoplasma ~ toxoplasmosis, neumonia ~ pneumonia)
  function phon(w) { return w.replace(/^pn/, "n").replace(/^ps/, "s").replace(/ph/g, "f").replace(/ae|oe/g, "e").replace(/y/g, "i").replace(/ck/g, "k").replace(/c(?=[aoult])/g, "k").replace(/c(?=[eiy])/g, "s").replace(/rh/g, "r").replace(/th/g, "t").replace(/kh/g, "k").replace(/qu/g, "kw").replace(/x/g, "ks").replace(/([a-z])\1+/g, "$1").replace(/our$/, "or").replace(/(is|iz)(e|ed|es|ing|ation)$/, "iz$2").replace(/([^aeiou])tre$/, "$1ter").replace(/ogue$/, "og"); } // US/UK: tumour = tumor, centre = center, -ise = -ize (ae/oe already folded)
  function stemw(w) { if (w.length < 6) return w; var r = w.replace(/(iasis|osis|ism|ical|ic|al|ae|ia|us|um|es|a|e|s)$/, ""); return r.length >= 4 ? r : w; }
  function key(s) { return norm(s).replace(STOP, " ").replace(/\s+/g, " ").trim().split(" ").map(function (w) { return stemw(phon(w)); }).join(""); }
  function lev2(a, b) { if (Math.abs(a.length - b.length) > 4) return 9; var d = [], i, j; for (i = 0; i <= a.length; i++) d[i] = [i]; for (j = 1; j <= b.length; j++) d[0][j] = j; for (i = 1; i <= a.length; i++) for (j = 1; j <= b.length; j++) d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); return d[a.length][b.length]; }
  // last "number-like" token: digits, Roman numerals or a single letter (Factor VII, Elizabeth II, Hepatitis B, HHV-6)
  function tailTok(s) {
    var t = String(s).toLowerCase().replace(/[^a-z0-9 ]+/g, " ").trim().split(/\s+/), w = t[t.length - 1] || "";
    if (t.length < 2 && !/\d/.test(w)) return null;
    var m = w.match(/(\d+)$/); if (m) return "n" + (+m[1]);
    if (/^[ivxlcdm]+$/.test(w) && w.length <= 6) { var R = { i: 1, v: 5, x: 10, l: 50, c: 100, d: 500, m: 1000 }, n = 0, k; for (k = 0; k < w.length; k++) { var c = R[w[k]], nx = R[w[k + 1]] || 0; n += c < nx ? -c : c; } return "n" + n; }
    if (w.length === 1) return "l" + w;
    return null;
  }
  function near(guess, prompt) {
    var gk = key(guess); if (gk.length < 4) return -1;
    var gt = tailTok(guess);
    var best = -1, bd = 9, pre = {};
    // a guess that is the start of several different answers (e.g. "Harry Potter") is ambiguous: no prefix shortcut
    prompt.a.forEach(function (ans, idx) { [ans[0]].concat(ans[2] || []).forEach(function (s) { var k = key(s); if (k.length > gk.length && k.indexOf(gk) === 0) pre[idx] = 1; }); });
    var ambig = Object.keys(pre).length > 1;
    prompt.a.forEach(function (ans, idx) {
      [ans[0]].concat(ans[2] || []).forEach(function (s) {
        var k = key(s); if (k.length < 4) return;
        var st = tailTok(s); if (gt && st && gt !== st) return;
        var d = lev2(gk, k); if (!ambig && (k.indexOf(gk) === 0 || gk.indexOf(k) === 0) && Math.min(gk.length, k.length) >= 5) d = Math.min(d, 2);
        var tol = k.length >= 10 ? 4 : k.length >= 6 ? 3 : 2;
        if (d <= tol && d < bd) { bd = d; best = idx; }
      });
    });
    return best;
  }
  function match(guess, prompt) {
    var g = core(guess), gs = g.replace(/ /g, ""); if (!g) return -1;
    // 2 Jan 2027 (owner): accept medical acronyms. Checked first and exactly, so "MS" scores the
    // answer it actually stands for here and nothing else; the fuzzy pass below never sees it.
    if (window.MW_acroHits) {
      var ex = MW_acroHits(guess);
      for (var e = 0; e < ex.length; e++) {
        var ce = core(ex[e]).replace(/ /g, "");
        for (var ai = 0; ai < prompt.a.length; ai++) {
          var names = [prompt.a[ai][0]].concat(prompt.a[ai][2] || []);
          for (var ni = 0; ni < names.length; ni++) {
            if (core(names[ni]).replace(/ /g, "") === ce) return ai;
          }
        }
      }
    }
    var best = -1, bestD = 9, ov = {}, gt = tailTok(guess);
    prompt.a.forEach(function (ans, idx) {
      [ans[0]].concat(ans[2] || []).forEach(function (s) {
        var c = core(s), cs = c.replace(/ /g, "");
        if (!c) return;
        if (c === g || cs === gs) { if (bestD > 0) { best = idx; bestD = 0; } return; }
        var ks = key(s), kg = key(guess);
        if (ks && ks === kg) { if (bestD > 0.5) { best = idx; bestD = 0.5; } return; }
        var st = tailTok(s); if (gt && st && gt !== st) return;
        var tol = cs.length >= 10 ? 2 : cs.length >= 5 ? 1 : 0, dd = lev(gs, cs);
        if (dd <= tol && dd < bestD) { best = idx; bestD = dd; return; }
        // word overlap: "orbital fracture" ~ "orbital floor fracture"; "duchenne muscular dystrophy" ~ "muscular dystrophy"
        var gw = g.split(" "), cw = c.split(" ");
        function inside(a, b) { return a.every(function (w) { return b.some(function (x) { return x === w || (w.length > 4 && lev(w, x) <= 1); }); }); }
        if ((gw.length >= 2 && inside(gw, cw)) || (cw.length >= 2 && cs.length >= 8 && inside(cw, gw))) { ov[idx] = 1; if (bestD > 1) { best = idx; bestD = 1.5; } }
      });
    });
    if (bestD === 1.5 && Object.keys(ov).length > 1) return -1;
    return best;
  }
  function sc3(s) { return s * 3 / coreN(); }
  function score() { return st.picks.slice(0, coreN()).reduce(function (t, p, i) { return t + (p >= 0 ? P.prompts[i].a[p][1] : 0); }, 0); }
  function bonusScore() { return st.picks.slice(coreN()).reduce(function (t, p, i) { var x = P.prompts[coreN() + i]; return t + (p >= 0 && x ? x.a[p][1] : 0); }, 0); }

  // ---------- render ----------
  function render(msg, bad) {
    if (!P) return;
    var n = st.bonus ? P.prompts.length : coreN();
    $("prog").innerHTML = P.prompts.slice(0, n).map(function (x, i) {
      var p = st.picks[i]; var t = i < st.picks.length ? (p >= 0 ? TIER[x.a[p][1]].e : "\u274c") : "";
      return '<span class="pip' + (i === st.i && !st.done ? " cur" : "") + (i < st.picks.length ? " done" : "") + (i >= coreN() ? " bonus" : "") + '">' + (t || i + 1) + "</span>";
    }).join("") + '<span class="tot">' + score() + " pts</span>";
    if (st.done && !st.bonus) { $("card").hidden = true; renderResult(); return; }
    if (st.bonus) { var rr = $("result"); if (rr) rr.hidden = true; }
    $("card").hidden = false; $("result").hidden = true;
    var i = st.i, x = P.prompts[i], answered = st.picks.length > i, tries = st.tries[i] || [];
    try { zStep(i); } catch (e) {}
    var h = '<p class="qn">Prompt ' + (i + 1) + " of " + n + '</p><h2 class="qt">' + esc(x.q) + "</h2>";
    if (!answered) {
      var left = TRIES - tries.length;
      h += '<form class="ask" id="zbr-form" autocomplete="off"><input id="zbr-in" type="text" inputmode="text" autocapitalize="off" autocorrect="off" spellcheck="false" placeholder="Type an answer" maxlength="60" aria-label="Your answer"><button type="submit" class="go">Submit</button></form>' + (NORMIE ? "" : '<p class="safe-note">Answers are counted anonymously. Please don\u2019t type patient details.</p>') +
        '<div class="zmeta"><span class="tries">' + Array(left + 1).join("\u25cf") + Array(tries.length + 1).join("\u25cb") + " " + left + (left === 1 ? " try" : " tries") + ' left</span>' + (P.spare && st.swap === undefined ? '<button type="button" class="link" id="zbr-swap">Swap prompt</button>' : "") + '<button type="button" class="link" id="zbr-skip">Give up</button></div>' +
        (pend ? '<div class="dym"><p>Did you mean <b>' + esc(cap(x.a[pend.i][0])) + '</b>?</p><button type="button" class="go" id="zbr-yes">Yes</button><button type="button" class="link" id="zbr-no">No, something else</button></div>' : "") +
                (tries.length ? '<p class="missed">Not on the list: ' + tries.map(esc).join(", ") + "</p>" : "") +
        (msg ? '<p class="say' + (bad ? " bad" : "") + '">' + esc(msg) + "</p>" : '<p class="hint">Any correct answer scores. Rarer answers score more.</p>');
    } else {
      var p = st.picks[i];
      h += p >= 0 ? '<div class="hit t' + BANDK(x.a[p][1]) + '"><span class="em">' + TIER[x.a[p][1]].e + '</span><div><b>' + esc(cap(x.a[p][0])) + '</b><span>' + esc(msg || TIER[x.a[p][1]].n + ". +" + x.a[p][1]) + "</span>" + (x._live && x.a[p]._sh != null ? '<span class="lv">Named by ' + (x.a[p]._sh < 0.01 ? "under 1" : Math.round(x.a[p]._sh * 100)) + "% of " + x._live + " players today</span>" : "") + (rk(x.a[p]) !== null ? '<span class="rkl">' + esc(rline(x, x.a[p])) + "</span>" : "") + "</div><i>+" + x.a[p][1] + "</i></div>"
        : '<div class="hit t0"><span class="em">\u274c</span><div><b>No score</b><span>' + esc(msg || "The list wins this round.") + "</span></div><i>+0</i></div>";
      if (tries.length) {
        var sent = (st.sug || {})[i] || [];
        h += '<div class="sug"><p>Think one of yours should count?</p>' + tries.map(function (t, k) {
          return sent.indexOf(k) >= 0 ? '<span class="sent">\u2713 ' + esc(t) + " \u00b7 thanks, we\u2019ll review it</span>" : '<button type="button" class="link" data-sug="' + k + '">Suggest \u201c' + esc(t) + '\u201d</button>';
        }).join("") + "</div>";
      }
      h += reveal(x, p) + '<button type="button" class="next" id="zbr-go">' + (i + 1 < n ? "Next prompt" : "See your score") + "</button>";
    }
    $("card").innerHTML = h;
    var inp = $("in"); if (inp && (bad || (msg === undefined && window.innerWidth > 700))) inp.focus();
  }
  function reveal(x, p) {
    if (isRanked(x)) return revealRanked(x, p);
    var tiers = [20, 10, 6, 3, 1];
    return '<details class="list"' + (p < 0 ? " open" : "") + '><summary>All answers</summary>' + tiers.map(function (t) {
      var items = x.a.filter(function (a) { return BANDK(a[1]) === t; });
      if (!items.length) return "";
      return '<div class="tier"><span class="th">' + TIER[t].e + " " + TIER[t].n + '</span><span class="ti">' + items.map(function (a) { return (x.a.indexOf(a) === p ? "<mark>" + esc(cap(a[0])) + "</mark>" : esc(cap(a[0]))) + " <small>" + a[1] + "</small>"; }).join(", ") + "</span></div>";
    }).join("") + "</details>";
  }
  function revealRanked(x, p) {
    var idx = x.a.map(function (a, i) { return i; });
    var on = idx.filter(function (i) { return rk(x.a[i]) !== null; }).sort(function (i, j) { return rk(x.a[i]) - rk(x.a[j]) || i - j; });
    var rest = idx.filter(function (i) { return rk(x.a[i]) === null; });
    function nm(i) { return i === p ? "<mark>" + esc(cap(x.a[i][0])) + "</mark>" : esc(cap(x.a[i][0])); }
    return '<details class="list"' + (p < 0 ? " open" : "") + '><summary>All answers, ranked</summary><ol class="rank">' + on.map(function (i) {
      var a = x.a[i];
      return '<li' + (i === p ? ' class="me"' : "") + '><span class="rn">' + rlab(x, a) + '</span><span class="rnm">' + esc(cap(a[0])) + (a[5] ? "<small>" + esc(a[5]) + "</small>" : "") + '</span><span class="pill t' + BANDK(a[1]) + '" title="' + TIER[a[1]].n + '">' + TIER[a[1]].e + " +" + a[1] + "</span></li>";
    }).join("") + "</ol>" + (rest.length ? '<p class="rest">Also accepted: ' + rest.map(nm).join(", ") + "</p>" : "") +
      (rsrc(x) ? '<p class="rsrc">Ranked: ' + esc(rsrc(x)) + "</p>" : "") + "</details>";
  }
  function renderResult() {
    var r = $("result"), s = score(), max = coreN() * 20;
    var em = P.prompts.slice(0, coreN()).map(function (x, i) { var p = st.picks[i]; return p >= 0 ? TIER[x.a[p][1]].e : "\u274c"; }).join("");
    var share = "Zebritis" + (NORMIE ? " (Normie)" : "") + " #" + P.number + (isLive() ? "" : " (archive)") + "\n" + em + " " + s + "/" + max + "\nmaladywise.com";
    var pct = stats.played ? Math.round(stats.wins / stats.played * 100) : 0;
    var verdict = P.prompts.some(function (x, i) { var p = st.picks[i]; return p >= 0 && x.a[p][1] >= 18; }) ? "A unicorn sighting. Mythical. Unbearable." : sc3(s) >= 45 ? "A dazzle of zebras. Unbearable." : sc3(s) >= 36 ? "Strong stripes. Consultant material." : sc3(s) >= 24 ? "Solid. A few stripes showing." : s >= 1 ? "Mostly horses. Safe, sensible, forgettable." : "Nothing on the list. Bold strategy.";
    r.hidden = false;
    r.innerHTML = '<p class="em-row">' + em + '</p><p class="score">' + s + "<span>/" + max + '</span></p><p class="verdict">' + esc(verdict) + "</p>" +
      '<div class="stats"><div><b>' + stats.played + '</b><span>Played</span></div><div><b>' + pct + '</b><span>Win %</span></div><div><b>' + stats.streak + '</b><span>Streak</span></div><div><b>' + stats.best + "</b><span>Best</span></div></div>" +
      '<pre id="zbr-share">' + esc(share) + '</pre><button class="btn solid" type="button" id="zbr-copy">Copy result</button>' +
      (hasBonus() && st.picks.length < P.prompts.length
        ? '<p class="zbr-bonus"><button class="btn" type="button" id="zbr-bonus">Bonus round \u00b7 ' + (P.prompts.length - coreN()) + ' more</button><small>Today is already done. These do not change your score or streak.</small></p>'
        : (hasBonus() ? '<p class="zbr-bonus"><small>Bonus rounds played \u00b7 ' + bonusScore() + ' extra points, not counted.</small></p>' : '')) +
      '<div class="review">' + P.prompts.map(function (x, i) {
        var p = st.picks[i];
        return '<div class="rv"><b>' + esc(x.q) + "</b><span>" + (p >= 0 ? TIER[x.a[p][1]].e + " " + esc(cap(x.a[p][0])) + " (+" + x.a[p][1] + (rk(x.a[p]) !== null ? " \u00b7 " + rlab(x, x.a[p]) : "") + ")" : "\u274c No score") + "</span>" + reveal(x, p).replace(" open", "") + "</div>";
      }).join("") + "</div>";
    $("copy").onclick = function () {
      var b = this;
      function selx() { var rg = document.createRange(); rg.selectNodeContents($("share")); var w = getSelection(); w.removeAllRanges(); w.addRange(rg); b.textContent = "Selected. Copy it"; }
      try { navigator.clipboard.writeText(share).then(function () { b.textContent = "Copied"; }, selx); } catch (e) { selx(); }
    };
  }
  function tick() {
    function f() {
      try {
        var v = {}; new Intl.DateTimeFormat("en-GB", { timeZone: "Australia/Sydney", hour: "2-digit", minute: "2-digit", second: "2-digit", hour12: false }).formatToParts(new Date()).forEach(function (x) { v[x.type] = +x.value; });
        var left = 86400 - ((v.hour % 24) * 3600 + v.minute * 60 + v.second);
        $("next").textContent = "New prompts in " + Math.floor(left / 3600) + "h " + Math.floor(left % 3600 / 60) + "m. Midnight, Sydney time.";
      } catch (e) { $("next").textContent = "New prompts every day at midnight, Sydney time."; }
    }
    f(); setInterval(f, 30000);
  }

  // ---------- play ----------
  function finish() {
    st.done = true; var s = score(), s3 = sc3(s); st.win = s3 >= WIN; st.uni = P.prompts.some(function (x, i) { var p = st.picks[i]; return p >= 0 && x.a[p][1] >= 18; }); st.zeb = P.prompts.some(function (x, i) { var p = st.picks[i]; return p >= 0 && BANDK(x.a[p][1]) === 10; }); put(KEY, st);
    if (isLive() && stats.last !== day) {
      var consecutive = stats.last && dayNum(day) - dayNum(stats.last) === 1;
      stats.played++; if (st.win) stats.wins++;
      stats.streak = consecutive ? stats.streak + 1 : 1; stats.best = Math.max(stats.best, stats.streak);
      stats.dist[s3 >= 45 ? 0 : s3 >= 36 ? 1 : s3 >= 24 ? 2 : s3 >= 1 ? 3 : 4]++; stats.last = day; put(SKEY, stats);
    }
  }
  function logAns(name) {
    if (isLive() && window.MW_track) MW_track("zebritis-answer/" + day + "/" + (st.i + 1) + "/" + norm(name).replace(/ /g, "-"), "Zebritis answer: " + P.prompts[st.i].q + " \u2192 " + name);
  }
  // ---------- live rarity (22 Nov 2026) ----------
  // Each player's one accepted answer per prompt is counted anonymously (one count per device per prompt; only list answers,
  // sent as their index, so nothing off the list can ever be counted). Once a prompt has ZMIN answers that day, its points
  // come from real shares: named by 2.5% or fewer = 20, each further 2.5% drops a point (min 1). Below ZMIN, the data tiers stand.
  var ZURL = "https://mw-presence.onrender.com", ZMIN = 500, zLive = {};
  function zId() { var k = "mw-zid", v = load(k, ""); if (!v) { v = Math.random().toString(36).slice(2, 12) + Math.random().toString(36).slice(2, 8); put(k, v); } return v; }
  function zKey(i) { return st.swap === i ? "s" : String(i); }
  // 24 Dec 2026 (owner): tell the server a prompt was SHOWN, so shown-vs-answered gives the drop-off
  // curve. zSend only fires on a scoring answer, which says how winnable a prompt was, not how far
  // people got. Sent once per prompt per page; the server dedupes per player per day as well.
  var zShown = {};
  function zStep(i) {
    if (!isLive() || zShown[i]) return;
    zShown[i] = 1;
    try { fetch(ZURL + "/zstep?d=" + day + "&m=" + (NORMIE ? "n" : "m") + "&p=" + zKey(i) + "&id=" + zId(), { method: "POST", mode: "cors", keepalive: true }).catch(function () {}); } catch (e) {}
  }
  function zSend(i, a) {
    if (!isLive()) return;
    try { fetch(ZURL + "/zpick?d=" + day + "&m=" + (NORMIE ? "n" : "m") + "&p=" + zKey(i) + "&a=" + a + "&id=" + zId(), { method: "POST", mode: "cors", keepalive: true }).catch(function () {}); } catch (e) {}
  }
  function zApply() {
    if (!P) return;
    P.prompts.forEach(function (x, i) {
      var c = zLive[zKey(i)]; if (!c) return;
      var tot = 0; for (var k in c) tot += c[k]; if (tot < ZMIN) return;
      x._live = tot;
      x.a.forEach(function (a, j) { var sh = (c[j] || 0) / tot; a._sh = sh; a[1] = Math.max(1, 20 - Math.floor(sh / 0.025 + 1e-9)); });
      if (st.pts && st.pts[i] != null && st.picks[i] >= 0) x.a[st.picks[i]][1] = st.pts[i];
    });
  }
  function zFetch(d) {
    try { fetch(ZURL + "/zcounts?d=" + d + "&m=" + (NORMIE ? "n" : "m"), { mode: "cors" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (o) { if (!o || d !== day || !P) return; zLive = o.c || {}; zApply(); if (!st.done || !isLive()) render(); }).catch(function () {}); } catch (e) {}
  }
  var pend = null;
  function lock(p, msg) { pend = null; st.picks[st.i] = p; st.pts = st.pts || {}; st.pts[st.i] = (P.prompts[st.i].a[p] || [0, 0])[1]; put(KEY, st); zSend(st.i, p); render(msg);
  } // 25 Dec 2026 (owner): no timed jump to the score; the player taps on.
  root.addEventListener("submit", function (e) {
    if (e.target.id !== "zbr-form") return; e.preventDefault();
    var inp = $("in"), g = (inp.value || "").trim(); if (!g || st.done) return;
    var sw = window.MW_swear && MW_swear(g); if (sw) { inp.value = ""; render(sw, true); return; }
    var x = P.prompts[st.i], tries = st.tries[st.i] = st.tries[st.i] || [];
    if (tries.some(function (t) { return core(t) === core(g); })) { render("You\u2019ve tried that one.", true); return; }
    var m = match(g, x);
    if (m >= 0) { logAns(x.a[m][0]); lock(m, pick(TIER[x.a[m][1]].m)); return; }
    var nr = near(g, x);
    if (nr >= 0) { pend = { i: nr, g: g }; render(); return; }
    var gw = core(g).split(" ").filter(Boolean), hits = x.a.filter(function (ans) { return [ans[0]].concat(ans[2] || []).some(function (t) { var tw = core(t).split(" "); return gw.length && gw.every(function (w) { return tw.indexOf(w) >= 0; }) && tw.length > gw.length; }); }).length;
    if (hits > 1) { render("That fits more than one answer. Be more specific (no try used).", true); return; }
    tries.push(g); put(KEY, st);
    if (tries.length >= TRIES) { logAns("none"); lock(-1, "Three strikes. Here\u2019s what we had."); }
    else { render(pick(MISS), true); var c = $("card"); c.classList.remove("shake"); void c.offsetWidth; c.classList.add("shake"); }
  });
  root.addEventListener("click", function (e) {
    var b = e.target.closest("button"); if (!b || !P) return;
    // the bonus button lives on the result, so it has to pass the done guard
    if (st.done && !st.bonus && b.id !== "zbr-bonus") return;
    if (b.dataset.sug) {
      var k = +b.dataset.sug, t = (st.tries[st.i] || [])[k]; if (t === undefined) return;
      st.sug = st.sug || {}; (st.sug[st.i] = st.sug[st.i] || []).push(k); put(KEY, st);
      if (window.MW_track) MW_track("zebritis-suggest/" + day + "/" + (st.i + 1) + "/" + norm(t).slice(0, 40).replace(/ /g, "-"), "Zebritis suggestion: " + P.prompts[st.i].q + " \u2192 " + norm(t).slice(0, 40));
      render(); return;
    }
    if (b.id === "zbr-yes" && pend) { var xx = P.prompts[st.i], pi = pend.i; pend = null; logAns(xx.a[pi][0]); lock(pi, pick(TIER[xx.a[pi][1]].m)); return; }
    if (b.id === "zbr-no" && pend) { var tr = st.tries[st.i] = st.tries[st.i] || []; tr.push(pend.g); pend = null; put(KEY, st); if (tr.length >= TRIES) { logAns("none"); lock(-1, "Three strikes. Here\u2019s what we had."); } else render(pick(MISS), true); return; }
    if (b.id === "zbr-swap" && P.spare && st.swap === undefined) { st.swap = st.i; st.tries[st.i] = []; P.prompts[st.i] = P.spare; pend = null; put(KEY, st); render("Swapped. Fresh prompt, same stakes."); return; }
    if (b.id === "zbr-skip") { logAns("none"); lock(-1, "Given up. No shame. Some shame."); return; }
    if (b.id === "zbr-bonus") { st.bonus = true; st.i = coreN(); put(KEY, st); render("Bonus round. Nothing at stake but pride."); window.scrollTo({ top: root.getBoundingClientRect().top + scrollY - 70, behavior: "smooth" }); return; }
    if (b.id === "zbr-go") {
      st.i++;
      var stop = st.bonus ? P.prompts.length : coreN();
      if (st.i >= stop) { st.i = stop - 1; if (st.bonus) { st.bonus = false; put(KEY, st); render(); return; } finish(); }
      put(KEY, st); render(); window.scrollTo({ top: root.getBoundingClientRect().top + scrollY - 70, behavior: "smooth" });
    }
  });

  // ---------- load ----------
  function month(d) { var m = d.slice(0, 7); if (!cache[m]) cache[m] = fetch(BASE + PDIR + m + ".json?v=" + BUILD, { cache: "no-cache" }).then(function (r) { return r.ok ? r.json() : []; }).catch(function () { return []; }); return cache[m]; }
  function show(d) {
    day = d; loadDay(); pend = null;
    month(d).then(function (list) {
      P = list.filter(function (x) { return x.date === d; })[0] || null; scaleP(P);
      if (!P) { $("card").hidden = false; $("card").innerHTML = NORMIE && window.MW_noNormie ? MW_noNormie("prompts") : '<p class="note">No prompts for this day. The zebras are resting.</p>'; $("prog").innerHTML = ""; $("result").hidden = true; renderArchive(); return; }
      if (P.spare && st.swap !== undefined && st.swap !== null) P.prompts[st.swap] = P.spare;
      $("eyebrow").textContent = (isLive() ? "Zebritis" : "Archive") + " \u00b7 #" + P.number + " \u00b7 " + nice(P.date);
      $("badge").textContent = P.difficulty || ""; $("badge").className = "badge" + (P.difficulty === "Einstein" ? " ein" : "");
      zLive = {}; render(); renderArchive(); zFetch(d);
    });
  }
  function renderArchive() {
    var days = [], n = dayNum(REAL), first = dayNum(FIRST);
    for (var k = n - 1; k >= first; k--) days.push(new Date(k * 864e5).toISOString().slice(0, 10));
    var rows = days.map(function (d) {
      var s = load(PFX + "zbr-day-" + d, null), mark = s && s.done ? " \u2713" : "";
      return '<button type="button" class="arow' + (d === day ? " on" : "") + '" data-d="' + d + '"><span>' + nice(d) + mark + "</span><span>#" + (dayNum(d) - first + 1) + "</span></button>";
    }).join("");
    var back = isLive() ? "" : '<button type="button" class="btn" id="zbr-back">Back to today</button>';
    $("alist").innerHTML = back + (rows || '<p class="note">No past puzzles yet. This is #1.</p>');
    Array.prototype.forEach.call($("alist").querySelectorAll(".arow"), function (b) { b.onclick = function () { show(b.getAttribute("data-d")); root.scrollIntoView({ behavior: "smooth" }); }; });
    if ($("back")) $("back").onclick = function () { show(REAL); root.scrollIntoView({ behavior: "smooth" }); };
  }
  window.MW_openArchive = function () { var d = $("archive"); d.open = true; d.scrollIntoView({ behavior: "smooth", block: "start" }); };
  window.MW_zbrMatch = match;
  tick(); show(day);
})();
