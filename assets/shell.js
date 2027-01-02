/* Shared shell: theme, top bar, modals, hub rendering, game splash. No dependencies. */
(function () {
  "use strict";
  var root = document.documentElement;
  function get(k, d) { try { var v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } }
  function set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }

  // ---------- future puzzles stay locked: ?date= after today (Sydney) falls back to today ----------
  // Reviewers can open ?preview=1 once per device (remembered) to see future dates.
  (function () {
    try {
      var q = new URLSearchParams(location.search), d = q.get("date");
      if (q.get("preview") === "1") set("mw-preview", 1);
      if (q.get("preview") === "0") set("mw-preview", 0);
      if (!d || !/^\d{4}-\d{2}-\d{2}$/.test(d) || get("mw-preview", 0) === 1) return;
      var today = new Intl.DateTimeFormat("en-CA", { timeZone: "Australia/Sydney", year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date());
      if (d <= today) return;
      q.delete("date");
      history.replaceState(null, "", location.pathname + (q.toString() ? "?" + q.toString() : "") + location.hash);
      var nice = new Date(d + "T12:00:00").toLocaleDateString("en-AU", { weekday: "short", day: "numeric", month: "short" });
      document.addEventListener("DOMContentLoaded", function () {
        var m = document.querySelector("main") || document.body, n = document.createElement("p");
        n.className = "mw-locked"; n.setAttribute("role", "status");
        n.textContent = "🔒 That puzzle unlocks on " + nice + ". Here's today's instead.";
        m.insertBefore(n, m.firstChild);
        setTimeout(function () { n.classList.add("mw-locked-go"); }, 6000);
      });
    } catch (e) {}
  })();

  // ---------- mode: "medical" (default) or "normie" (no-medicine versions of some games) ----------
  // localStorage "mw-mode"; ?mode=normie / ?mode=medical sets and remembers it (deep links, Zebra Mail).
  // A remembered Normie choice only applies on the home page and game pages (NORMIE_PAGE). Fact sheets,
  // medicines, handouts and other health pages stay Medical unless the link itself says ?mode=normie.
  var NORMIE_PAGE = (function () {
    var p = location.pathname.replace(/index\.html$/, ""), seg = p.split("/")[1] || "";
    if (p === "/") return true;
    if (p !== "/" + seg + "/") return false; // only a section's own page, e.g. /wordemic/ (not /wordemic/archive/)
    if (/^(normie|arcade|weird|me|nightshift|days|basil-clover|stackulus|mergeon)$/.test(seg)) return true;
    return (window.MW_GAMES || []).some(function (g) { return String(g.path || "").replace(/\/$/, "") === seg; });
  })();
  var MODE_URL = null;
  // Normie mode frozen (24 Nov 2026): under 1% of plays. Everyone gets Medical; a saved Normie choice is cleared.
  // Normie puzzles stay in the repo, parked. To bring it back, restore the old MODE logic from git history.
  var NORMIE_FROZEN = true;
  var MODE = (function () {
    if (NORMIE_FROZEN) { try { if (get("mw-mode", "medical") !== "medical") set("mw-mode", "medical"); } catch (e) {} return "medical"; }
    var m = null; try { m = new URLSearchParams(location.search).get("mode"); } catch (e) {}
    if (m === "normie" || m === "medical") { set("mw-mode", m); MODE_URL = m; }
    if (MODE_URL) return MODE_URL;
    var v = get("mw-mode", "medical"); return v === "normie" && NORMIE_PAGE ? "normie" : "medical";
  })();
  var NORMIE = MODE === "normie";
  root.setAttribute("data-mode", MODE);
  window.MW_mode = function () { return MODE; };
  function mk(k) { return NORMIE ? "n-" + k : k; } // mode-aware site-wide keys (streak, badges, trophies)
  window.MW_key = mk;
  // Days back from day-number n to the most recent release day (weekStart may be one weekday or an array, e.g. [1, 4]).
  // weekStart can also change on a date (3 Dec 2026): { old: [1, 4], from: "2027-01-01", days: [0, 2, 4] } = Mon & Thu until 31 Dec, then Sun, Tue & Thu.
  function relDays(ws, n) {
    if (ws && ws.from) { var p = ws.from.split("-").map(Number), fn = Math.floor(Date.UTC(p[0], p[1] - 1, p[2]) / 864e5); return n >= fn ? ws.days : ws.old; }
    return Array.isArray(ws) ? ws : [ws == null ? 1 : ws];
  }
  function relBack(n, ws) {
    if (ws && ws.from) { for (var k = 0; k < 7; k++) { if (relDays(ws, n - k).indexOf(new Date((n - k) * 864e5).getUTCDay()) >= 0) return k; } return 0; }
    var wd = new Date(n * 864e5).getUTCDay(), a = relDays(ws, n); return Math.min.apply(null, a.map(function (r) { return (wd - r + 7) % 7; }));
  }
  // Text that changes with the schedule (e.g. Arrhythmix relday from 1 Jan 2027): g.switch = { from, relday, weeklyLine, ... }
  (function () { var t; try { t = new Intl.DateTimeFormat("en-CA", { timeZone: "Australia/Sydney", year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date()); } catch (e) { t = new Date().toISOString().slice(0, 10); }
    (window.MW_GAMES || []).forEach(function (g) { var sw = g.switch; if (sw && t >= sw.from) Object.keys(sw).forEach(function (k) { if (k !== "from") g[k] = sw[k]; }); }); })();
  // In Normie mode, games with a "normie" block swap their text and use "n-" prefixed store keys,
  // so every reader below (readStats, watchDone, extras, celebrate...) is mode-aware for free.
  if (NORMIE) (window.MW_GAMES || []).forEach(function (g) {
    if (!g.normie) return;
    var n = typeof g.normie === "object" ? g.normie : {};
    ["kind", "tagline", "quip", "helpQuip", "help", "weeklyLine", "monthlyLine", "relday"].forEach(function (f) { if (n[f] !== undefined) g[f] = n[f]; else if (f === "helpQuip") delete g.helpQuip; });
    if (g.store) { var st0 = {}; Object.keys(g.store).forEach(function (k) { st0[k] = g.store[k]; }); st0.stats = "n-" + g.store.stats; st0.day = "n-" + g.store.day; if (n.labels) st0.labels = n.labels; if (n.weekStart != null) st0.weekStart = n.weekStart; g.medStore = g.store; g.store = st0; }
    g.nmode = true;
  });
  // (Normie About text is merged in assets/about.js when it loads.)
  function setMode(m) {
    set("mw-mode", m);
    track("mode/" + m, "Switched to " + m + " mode");
    var u = new URL(location.href); u.searchParams.delete("mode"); u.searchParams.delete("date");
    if (!NORMIE_PAGE && m === "normie") u.searchParams.set("mode", "normie"); // health pages are Medical unless the link asks for Normie
    setTimeout(function () { location.replace(u.pathname + (u.search || "") + u.hash); }, 60);
  }
  window.MW_setMode = function (m) { if (NORMIE_FROZEN && m === "normie") return; setMode(m); };
  // arcade games (no daily puzzles): [path, name, mascot, tag line, accent, dark accent]. Home cards + "More games" box.
  var ARCADE = [["basil-clover", "Basil + Clover", "basil", "Basil kicks. Clover eats. Nothing is safe.", "#2B5E80", "#8EB8E8"], ["triagic", "Triagic", "triagic", "Run the ED triage desk before the chaos runs you.", "#B3261E", "#FF8A80"], ["mergeon", "Mergeon", "mergeon", "Merge microbes all the way up to a brain.", "#5E7A2E", "#A8C77A"]];
  // Mascot image: in Normie mode, games with normieMascot use the "day off" outfit (falls back to the normal one if missing).
  // Mascot emotions (assets/mascots/poses/<id>-<pose>.svg, made by _scripts/mascot_poses/poses.py) and signature moves (shell.css .mm-*).
  var POSED = ["allergy","arrhythmix","basil","comorbix","cryptogenic","dactylosis","deepdives","dental","dx","emergency","exercises","glimpsis","gphub","gpschool","grandrounds","gridectomy","immunisation","labelosis","layla","linkase","medicines","menshealth","mentalhealth","mergeon","morphemia","mythbusting","neurology","normie/comorbix","normie/cryptogenic","normie/dactylosis","normie/dx","normie/grandrounds","normie/gridectomy","normie/linkase","normie/morphemia","normie/norm","normie/suturix","normie/triviosis","normie/wordemic","normie/zebritis","nutrition","opacitis","ortho","panelysis","patients","pregnancy","research","satire","sensitosis","specialists","stackulus","stats","sudokrine","suturix","travel","triviosis","wordemic","zebritis"], MOVES = {"dx":"sleuth","wordemic":"multiply","comorbix":"sort","morphemia":"waggle","linkase":"slither","gridectomy":"slowmo","suturix":"abseil","triviosis":"headbang","zebritis":"prance","cryptogenic":"pounce","grandrounds":"flip","panelysis":"cape","arrhythmix":"drum","sudokrine":"owl","glimpsis":"camo","opacitis":"float","labelosis":"swim","sensitosis":"lookout","stackulus":"stomp","mergeon":"think","deepdives":"dive","dactylosis":"wiggle"}, PROPS = {"dx":"🔍","wordemic":"🔤","comorbix":"🗂️","morphemia":"🍯","linkase":"🔗","gridectomy":"☕","suturix":"🧵","triviosis":"💬","zebritis":"✨","cryptogenic":"🖊️","grandrounds":"🦇","panelysis":"🩸","arrhythmix":"🎵","sudokrine":"🌙","glimpsis":"👀","opacitis":"🫧","labelosis":"🏷️","sensitosis":"🔭","stackulus":"🧱","mergeon":"💡","deepdives":"🪨","dactylosis":"✋"}; // 26 Nov 2026: every mascot gets its own move and a little prop burst
  function mascImg(id, alt, w, cls, pose) {
    // page slugs that differ from mascot file names. Fridaemia is hosted by Layla, who has her own drawing.
    id = { cryptoplexy: "cryptogenic", "grand-rounds": "grandrounds", dxtective: "dx", fridaemia: "layla" }[id] || id;
    var g = (window.MW_GAMES || []).filter(function (x) { return x.id === id; })[0], std = "/assets/mascots/" + id + ".svg";
    var src = NORMIE && g && g.normieMascot ? "/assets/mascots/normie/" + id + ".svg" : std;
    if (pose) { var rel = src.slice(16, -4); if (POSED.indexOf(rel) >= 0) { std = src; src = "/assets/mascots/poses/" + rel + "-" + pose + ".svg"; } }
    return '<img' + (cls ? ' class="' + cls + '"' : "") + ' src="' + src + '"' + (src !== std ? " onerror=\"this.onerror=null;this.src='" + std + "'\"" : " onerror=\"this.remove()\"") + ' alt="' + (alt || "") + '" width="' + w + '" height="' + w + '" decoding="async"' + (cls === "mwx-masc" ? ' loading="lazy"' : "") + '>';
  }
  // Norm, the Normie host mascot. Hidden if the SVG is missing.
  // 22 Dec 2026 (owner): games added after the icon era (Fittula, Cluetaneous, Acrostasis) have a
  // mascot but no inline icon SVG, and the raw g.icon printed the string "undefined" in the badge.
  // One helper for every game badge: mascot first, icon next, nothing rather than a broken slot.
  function gIcon(g, w) {
    if (!g) return "";
    if (g.icon) return g.icon;
    if ((window.MW_MASCOTS && MW_MASCOTS[g.id]) || g.id === "toxiquest") return mascImg(g.id, "", w || 32);
    return "";
  }
  function normImg(cls, w) { return '<img class="' + cls + '" src="/assets/mascots/normie/norm.svg" alt="" width="' + w + '" height="' + w + '" onerror="this.remove()">'; }
  function modeSwitch() {
    if (NORMIE_FROZEN) return "";
    return '<div class="mw-mode" role="group" aria-label="Puzzle mode">' +
      [["medical", "\ud83e\ude7a", "Medical"], ["normie", "\ud83d\ude42", "Normie"]].map(function (o) {
        var norm = false;
        return '<button type="button" data-mode="' + o[0] + '" aria-pressed="' + (MODE === o[0]) + '" aria-label="' + o[2] + ' mode" title="' + o[2] + ' mode">' + (norm ? '<img class="mm-norm" src="/assets/mascots/normie/norm.svg" alt="" width="20" height="20" onerror="var s=this.nextSibling;if(s)s.hidden=false;this.remove()"><span aria-hidden="true" hidden>' : '<span aria-hidden="true">') + o[1] + '</span><span class="mm-t" aria-hidden="true">' + o[2] + "</span></button>";
      }).join("") + "</div>";
  }
  // Friendly fallback for a game script when the Normie file for today is missing.
  window.MW_noNormie = function (what) {
    return '<div class="mw-nonorm"><p><b>No Normie ' + (what || "puzzle") + ' today.</b> Try Medical instead.</p><button type="button" class="btn" onclick="MW_setMode(\'medical\')">\ud83e\ude7a Switch to Medical</button></div>';
  };

  // ---------- analytics: GoatCounter (cookie-free, no personal data) ----------
  (function () {
    var h = location.hostname;
    if (!/(^|\.)maladywise\.com$/.test(h) || document.querySelector("script[data-goatcounter]")) return;
    var sc = document.createElement("script"); sc.async = true; sc.src = "https://gc.zgo.at/count.js";
    sc.setAttribute("data-goatcounter", "https://maladywise.goatcounter.com/count");
    document.head.appendChild(sc);
  })();
  var sent = {};
  function track(name, title) {
    if (NORMIE && window.MW_curGame && MW_curGame.nmode && !/^mode\//.test(name)) { name = "normie/" + name; title = "(Normie) " + (title || name); }
    if (sent[name]) return; sent[name] = 1;
    (function go(n) {
      if (window.goatcounter && goatcounter.count) { try { goatcounter.count({ path: name, title: title || name, event: true }); } catch (e) {} }
      else if (n < 20) setTimeout(function () { go(n + 1); }, 500);
    })(0);
  }
  window.MW_track = track;
  function pageSlug() { var p = location.pathname.replace(/index\.html$/, "").replace(/^\/|\/$/g, ""); return p ? p.replace(/\//g, "-") : "home"; }
  // ---------- sharing: results end with the game's own link (?s=share), and every share is counted ----------
  function shareGame() { var g = window.MW_curGame; return (g && g.id) || location.pathname.split("/")[1] || "home"; }
  function shareURL(path) {
    var seg = location.pathname.split("/")[1] || "", g = window.MW_curGame;
    var p = path && path !== "/" ? path : (g && g.path ? "/" + String(g.path).replace(/^\/|\/$/g, "") + "/" : seg ? "/" + seg + "/" : "/");
    return "https://maladywise.com" + p + "?s=share";
  }
  // Swap a bare "maladywise.com" (or maladywise.com/<path>/) last line for the full share link.
  function fixShare(t) {
    if (typeof t !== "string") return t;
    var cr = window.MW_crowd, cg = window.MW_curGame; // today's solve rate (crowdRate), added above the link once
    if (cr && cg && cr.g === cg.id && cr.pct != null && t.indexOf("% of players") < 0 && /maladywise\.com/.test(t))
      t = t.replace(/(\n[^\n]*maladywise\.com[^\n]*\s*)$/, "\n" + (cr.pct <= 40 ? "Only " : "") + cr.pct + "% of players solved it today." + "$1");
    return t.replace(/(^|\n)[ \t]*(?:https?:\/\/)?(?:www\.)?maladywise\.com(\/[A-Za-z0-9\/_-]*)?(?:\?s=share)?\s*$/, function (m, nl, path) { return nl + shareURL(path); });
  }
  window.MW_shareText = fixShare;
  function shareCount() { track("share/" + shareGame(), "Share " + shareGame()); }
  try {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      var cbw = navigator.clipboard.writeText.bind(navigator.clipboard);
      navigator.clipboard.writeText = function (t) { var f = fixShare(t); if (f !== t || /maladywise\.com/.test(String(t))) shareCount(); return cbw(f); };
    }
    if (navigator.share) {
      var nsh = navigator.share.bind(navigator);
      navigator.share = function (o) {
        o = o || {}; var c = {}; for (var k in o) c[k] = o[k];
        if (c.text) c.text = fixShare(c.text);
        if (c.url && /^https:\/\/maladywise\.com\//.test(c.url) && c.url.indexOf("?") < 0) c.url += "?s=share";
        if (c.text && c.url && c.text.indexOf(c.url) >= 0) delete c.url; // link already in the text: don't paste it twice
        shareCount(); return nsh(c);
      };
    }
  } catch (e) {}
  // ---------- "Share this page" card (written by _scripts/share_block.py): native share, else copy the link ----------
  document.addEventListener("click", function (ev) {
    var b = ev.target && ev.target.closest && ev.target.closest("[data-mw-share]");
    if (!b) return;
    var c = document.querySelector('link[rel="canonical"]'), url = (c && c.href) || location.href.split("#")[0];
    if (navigator.share) { navigator.share({ title: document.title, url: url }).catch(function () {}); return; }
    var done = function () { b.textContent = "Link copied"; setTimeout(function () { b.textContent = "Share link"; }, 2000); };
    try { navigator.clipboard.writeText(url + (url.indexOf("?") < 0 ? "?s=share" : "")).then(done, function () { prompt("Copy this link", url); }); }
    catch (e) { prompt("Copy this link", url); }
  });
  // ---------- live counts (players online + games played today) ----------
  // Anonymous: a random ID that lives only in this tab's memory. No cookies, no storage, no personal data.
  var LIVE = { url: "https://mw-presence.onrender.com", id: Math.random().toString(36).slice(2, 12), last: null, MIN_ON: 5, MIN_TODAY: 10, MIN_SOLVED: 10, SHOW_N: 50 }; // SHOW_N (6 Dec 2026): below this, give the percentage without the headcount
  function liveGame() { return (window.MW_curGame && MW_curGame.id) || (location.pathname === "/" ? "home" : location.pathname.split("/")[1] || "home"); }
  var PRIVATE_PAGE = /^\/mental-health-check\//.test(location.pathname); // no live-player ping or event tracking on mental health self-checks
  // Once per day per browser, send the time zone so the stats page can show players by country (no IP, no location lookup).
  function liveTz() { try { var d = new Date().toLocaleDateString("en-CA", { timeZone: "Australia/Sydney" }); if (localStorage.getItem("mw-ccday") === d) return ""; localStorage.setItem("mw-ccday", d); return "&tz=" + encodeURIComponent(Intl.DateTimeFormat().resolvedOptions().timeZone || ""); } catch (e) { return ""; } }
  function livePing() { if (document.hidden || PRIVATE_PAGE) return; try { fetch(LIVE.url + "/ping?id=" + LIVE.id + "&g=" + encodeURIComponent(liveGame()) + "&p=" + encodeURIComponent(location.pathname) + liveTz(), { method: "POST", mode: "cors", keepalive: true }).catch(function () {}); } catch (e) {} }
  // Heat level for "games played today": today's count vs the usual pace for this time of day (server: d.heat).
  var HEAT = [ // [min ratio of the usual pace, emoji, Medical comment, Normie comment, colour band h0–h5] (20 levels, Nov 2026)
    [0, "\ud83e\udd97", "Awfully quiet in here. Not a soul about.", "Tumbleweeds", 0],
    [0.25, "\ud83e\udd10", "Anaemic. Pale, tired and short of players.", "Crickets", 0],
    [0.4, "\u2744\ufe0f", "Hypothermic. Warm blankets, stat.", "Sleepy start", 0],
    [0.55, "\ud83d\udca4", "Bradycardic but stable", "Slow and steady", 1],
    [0.7, "\ud83e\uded6", "Quiet in the waiting room", "Warming up", 1],
    [0.85, "\ud83d\udccb", "Low-normal. Keep an eye on it.", "Nearly there", 1],
    [0.95, "\ud83e\ude7a", "Within normal range", "Ticking along nicely", 2],
    [1.05, "\u2705", "Obs stable. Nothing to report.", "Right on track", 2],
    [1.2, "\ud83c\udf21\ufe0f", "Low-grade temperature", "Getting busy", 3],
    [1.4, "\ud83d\udc93", "Tachycardic", "Picking up speed", 3],
    [1.6, "\ud83e\udd75", "Running a fever", "Busy day", 3],
    [1.8, "\ud83d\udd25", "Inflamed", "On fire", 4],
    [2, "\ud83d\udd25\ud83d\udd25", "Febrile. Call a doctor.", "Double the usual", 4],
    [2.25, "\ud83d\udc89", "Febrile neutropaenia. Antibiotics within the hour.", "Seriously busy", 4],
    [2.5, "\ud83d\udd25\ud83d\udd25\ud83d\udd25", "Malignant hyperthermia. Get the dantrolene.", "Absolutely popping off", 5],
    [3, "\ud83d\udea8", "Code red", "Triple time", 5],
    [4, "\ud83d\udcdf", "MET call. All hands.", "Off the charts", 5],
    [5, "\u26a1", "Shockable rhythm. Stand clear.", "Is this real?", 5],
    [7, "\ud83d\ude91", "Trauma team activated", "Breaking the internet", 5],
    [8.5, "\ud83d\udfe4", "Code brown. Brace yourselves.", "Absolute chaos", 5],
    [10, "\ud83c\udf0b", "Mass casualty. Call everyone in.", "Legendary", 5]
  ];
  function heatHtml(d) {
    var n = d.today, num = "\ud83e\udde9 " + n.toLocaleString("en-AU"), h = d.heat, out; // 2 Dec 2026 (owner): puzzle icon + number, then the comment
    var rec = !!(h && h.best && h.best.n >= LIVE.MIN_TODAY && n > h.best.n); // record day: drop the heat comment so both chips fit on one line
    // Level = today's count v the usual pace for this time of day, up to 10x (back to the ratio system, 22 Nov 2026)
    if (!h || h.days < 3 || h.expect < 3) out = num; // not enough history yet
    else {
      var r = n / h.expect, k = 0;
      for (var i = 0; i < HEAT.length; i++) if (r >= HEAT[i][0]) k = i;
      out = '<span class="mw-heat h' + HEAT[k][4] + '" title="About ' + Math.round(r * 100) + '% of the usual pace for this time of day." aria-label="' + n + " puzzles solved today. " + HEAT[k][NORMIE ? 3 : 2] + '">' + num + (rec ? "" : ' <span class="mw-heat-c">' + HEAT[k][1] + " " + HEAT[k][NORMIE ? 3 : 2] + "</span>") + "</span>";
    // 15 Dec 2026 (owner): the emoji and comment live in their own span so the stylesheet can drop
    // them on a phone, where the date line has no room, and keep them on a desktop. The colour band
    // and the tooltip carry how busy the day is either way.
    }
    // New all-time daily record: Code purple shows as well, and stays for the rest of the day
    if (rec)
      out += ' <span class="mw-heat h6" title="Best day before today: ' + h.best.n.toLocaleString("en-AU") + '">\ud83c\udfc6 <small>' + (NORMIE ? "Record!" : "Code purple") + "</small></span>";
    return out;
  }
  function liveShow() {
    var d = LIVE.last; if (!d) return;
    var bits = [];
    // "N playing now" count hidden (26 Nov 2026)
    // Visitors-today chip removed (7 Dec 2026, owner): puzzles-done count only
    if (d.today >= LIVE.MIN_TODAY) bits.push(heatHtml(d));
    var homeOnly = /^\/(index\.html)?$/.test(location.pathname); // live counts show on the home page only (18 Nov 2026)
    if (hotSave(d) && homeOnly && window.MW_hotRedraw) window.MW_hotRedraw(); // re-sort "More daily puzzles" if the ranking moved
    var sv = homeOnly ? (d.solved || {}) : {};
    Array.prototype.forEach.call(document.querySelectorAll(".card[data-g]"), function (c) { var n = sv[c.getAttribute("data-g") + (NORMIE ? "-n" : "")] || 0, el = c.querySelector(".solvedn"); if (n < LIVE.MIN_SOLVED) { if (el) el.remove(); return; } if (!el) { el = document.createElement("span"); el.className = "solvedn"; var b = c.querySelector(".cfoot .play,.t3-tx small"); if (b) b.insertAdjacentElement("afterend", el); else return; } el.textContent = (n >= 1000 ? (Math.round(n / 100) / 10) + "k" : n) + " solved today"; });
    Array.prototype.forEach.call(document.querySelectorAll(".mw-live"), function (el) { if (!homeOnly) { el.hidden = true; el.innerHTML = ""; return; } el.innerHTML = bits.length ? '<a class="mw-live-a" href="/site-stats/" title="See games played over time">' + bits.join(" ") + "</a>" : ""; el.hidden = !bits.length; });
  }
  // Popularity over the last week and month (5 Dec 2026, owner): the grid is ordered by how
  // much each game is actually played, not by the fixed list order. Fetched once a Sydney day
  // and cached, so the order doesn't jump about while someone is reading the page.
  function histKey() { return "mw-hot-h" + (NORMIE ? "n" : "m"); }
  function histGet() { var o = get(histKey(), null); return o && o.d === sydToday() ? o : null; }
  function histFetch() {
    if (histGet() || PRIVATE_PAGE) return;
    try {
      fetch(LIVE.url + "/history?days=28", { mode: "cors" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
        var days = j && j.days; if (!days || !days.length) return;
        var m = {}, w = {}, td = sydToday();
        days.forEach(function (x) {
          var g = x && x.g; if (!g) return;
          var recent = x.d && dayNum(td) - dayNum(x.d) <= 7;
          Object.keys(g).forEach(function (k) {
            var isN = /-n$/.test(k), id = isN ? k.slice(0, -2) : k, n = Number(g[k]) || 0;
            if (isN !== NORMIE || !n) return;
            m[id] = (m[id] || 0) + n;
            if (recent) w[id] = (w[id] || 0) + n;
          });
        });
        set(histKey(), { d: td, m: m, w: w });
        if (window.MW_hotRedraw) window.MW_hotRedraw();
      }).catch(function () {});
    } catch (e) {}
  }
  function popRank() {
    var o = histGet(); if (!o) return null;
    var w = o.w || {}, m = o.m || {};
    var useW = Object.keys(w).reduce(function (a, k) { return a + w[k]; }, 0) >= 50; // a week only counts once it has some volume
    var c = useW ? w : m;
    return Object.keys(c).length ? c : null;
  }
  function liveStats() { if (document.hidden) return; try { fetch(LIVE.url + "/stats", { mode: "cors" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (d) { if (d) { LIVE.last = d; liveShow(); } }).catch(function () {}); } catch (e) {} }
  function liveDone(id, w) { try { fetch(LIVE.url + "/done?g=" + encodeURIComponent(id) + (w == null ? "" : "&w=" + (w ? 1 : 0)), { method: "POST", mode: "cors", keepalive: true }).catch(function () {}); } catch (e) {} }
  // After today's puzzle: how many players solved it today (shown once 10+ results are in)
  function crowdRate(g, win) {
    setTimeout(function () {
      fetch(LIVE.url + "/rate?g=" + encodeURIComponent(NORMIE ? g.id + "-n" : g.id), { mode: "cors" }).then(function (r) { return r.json(); }).then(function (d) {
        if (!d || d.n < LIVE.MIN_SOLVED) return;
        var pct = Math.round(d.w / d.n * 100), n = d.n.toLocaleString("en-AU"); window.MW_crowd = { g: g.id, pct: pct, win: win }; var old = document.querySelector(".mw-crowd"); if (old) old.remove();
        // 6 Dec 2026 (owner): hide the player count below LIVE.SHOW_N. "23% of today's 13 players"
        // tells people nobody is here, which costs more than the honesty gains. The percentage
        // is unchanged either way; only the headcount is withheld while it is small.
        var who = d.n >= LIVE.SHOW_N ? "today\u2019s " + n + " players" : "players today";
        var msg = win ? (pct <= 30 ? "Only " + pct + "% of " + who + " solved it. You\u2019re one of them. Show-off." : pct >= 85 ? pct + "% of " + who + " solved it. Solid, not special. Yet." : "You and " + pct + "% of " + who + " solved it.")
                      : (pct <= 40 ? "Only " + pct + "% of " + who + " got it. Tough one. Not just you." : pct + "% of " + who + " got it. Ouch. Tomorrow\u2019s yours.");
        var el = document.createElement("div"); el.className = "mw-crowd"; el.setAttribute("role", "status");
        el.innerHTML = '<span class="mw-crowd-bar"><i style="width:' + pct + '%"></i></span><span class="mw-crowd-t"></span><button type="button" aria-label="Close">\u00d7</button>';
        el.querySelector(".mw-crowd-t").textContent = msg;
        el.querySelector("button").onclick = function () { el.remove(); };
        // Sits in the answer panel and stays there (26 Nov 2026); floats briefly only if the page has no answer panel
        var anc = document.getElementById("mw-next-top") || document.querySelector(".mw-sharerow");
        if (anc && anc.offsetParent !== null) { el.classList.add("inl"); el.querySelector("button").remove(); anc.parentNode.insertBefore(el, anc); }
        else { document.body.appendChild(el); setTimeout(function () { el.classList.add("mw-crowd-out"); setTimeout(function () { el.remove(); }, 700); }, 6000); }
        track("crowd-rate/" + g.id, g.name + " solve rate shown");
      }).catch(function () {});
    }, 2600);
  }
  // ---------- popular today: per-mode finish counts for ordering "More daily puzzles" on the home page ----------
  // Cached as mw-hot-m / mw-hot-n: {d: Sydney day, c: {gameId: finishes}, t: total, y: {d, c, t} = previous day's last counts}
  var HOT_MIN = 10; // finishes needed before today's order (and the hot/cold badges) is used
  function hotKey() { return "mw-hot-" + (NORMIE ? "n" : "m"); }
  function hotSave(d) {
    if (!d || !d.solved || !/^\d{4}-\d{2}-\d{2}$/.test(d.day || "")) return false;
    var c = {}, t = 0;
    Object.keys(d.solved).forEach(function (k) {
      var n = Number(d.solved[k]) || 0, isN = /-n$/.test(k);
      if (isN !== NORMIE || !n) return;
      c[isN ? k.slice(0, -2) : k] = n; t += n;
    });
    var old = get(hotKey(), null), y = old && old.y;
    if (old && old.d && old.d !== d.day && old.t >= HOT_MIN) y = { d: old.d, c: old.c, t: old.t };
    var prev = JSON.stringify(old && old.d === d.day ? old.c : null);
    set(hotKey(), { d: d.day, c: c, t: t, y: y || null });
    return prev !== JSON.stringify(c);
  }
  // hotRank() removed 5 Dec 2026: the flame badges are gone, replaced by the game of the day.
  window.MW_liveShow = liveShow; window.MW_liveDone = liveDone;
  // Timed and extra games (Triagic, Fridaemia, Lunicorn, Toxiquest, Dx Gauntlet): count one finish a day per device,
  // and remember it so the home page can grey the tile out (mw-tdone = {gameId: Sydney day}).
  window.MW_timedDone = function (id) { var t = get("mw-tdone", {}) || {}, d = sydToday(); if (t[id] === d) return; t[id] = d; set("mw-tdone", t); liveDone(id); }; // MW_liveDone: lets extra games (Nomulous) count a finish
  setTimeout(function () { livePing(); liveStats(); histFetch(); }, 1200);
  setInterval(livePing, 30000); setInterval(liveStats, 60000);
  document.addEventListener("visibilitychange", function () { if (!document.hidden) { livePing(); liveStats(); } });
  // Fire a "finished" event the first time a game saves today's result as done.
  function watchDone(g) {
    if (!g || !g.store || !g.store.day) return;
    var pre = g.store.day, orig = Storage.prototype.setItem;
    Storage.prototype.setItem = function (k, v) {
      try {
        if (this === window.localStorage && typeof k === "string" && k.indexOf(pre) === 0 && /"done":true/.test(v)) {
          var prev = this.getItem(k);
          if (!prev || !/"done":true/.test(prev)) {
            var win = /"win":true/.test(v);
            // 28 Dec 2026 (owner): a give-up does not count towards the streak, daily medals, badges, 3 for 3 or the ward round.
            var gave = /"gaveUp":true/.test(v);
            track("finished/" + g.id, g.name + " finished");
            window.MW_justDone = Date.now();
            if (!g.store.weekly ? k === pre + sydToday() : true) liveDone(NORMIE ? g.id + "-n" : g.id, win); // Normie results counted separately (different puzzles)
            if (!g.store.weekly && k === pre + sydToday()) crowdRate(g, win);
            if (win) track("won/" + g.id, g.name + " won");
            if (!gave && !g.store.weekly && k === pre + sydToday()) markDay();
            if (!gave) logFinish(g, k, v);
            setTimeout(checkBadges, 1500);
            if (!gave) setTimeout(function () { lbSync(false); }, 2500);
            setTimeout(nlPrompt, 2600);
            (function (val, live) { setTimeout(function () { try { celebrate(g.id, JSON.parse(val)); if (live) afterLive(g, JSON.parse(val)); if (!gave) wardSweep(); } catch (x) {} }, 450); })(v, !gave && !g.store.weekly && k === pre + sydToday());
          }
        }
      } catch (e) {}
      return orig.apply(this, arguments);
    };
  }

  // ---------- overall daily streak (any daily game finished on the day it was live) ----------
  function markDay() { var d = get(mk("mw-days"), []), t = sydToday(); if (d.indexOf(t) < 0) { d.push(t); d = d.slice(-400); set(mk("mw-days"), d); } }
  // Games that count in the current mode (Normie mode: only Normie-capable games).
  function inMode(g) { return !NORMIE || !!g.nmode; }
  // Today's 3 (MW_START in games.js): live daily games in this mode, topped up from MW_ORDER. Shared by the home list and in-game "Next".
  // Dead since the Today's-3 rework: SPECIAL3, specialNow, timedG and DAY3 were left behind and
  // referenced only by each other. Removed 11 Dec 2026 (owner).
  // Release-day check for weekly and twice-weekly games (Arrhythmix): open only on their release days.
  function openToday(g) {
    var t = sydToday(); if (!g || !g.live || !inMode(g) || (g.from && g.from > t)) return false;
    // 8 Dec 2026 (owner): Lunicorn is a normal daily game, but only on the day of a full moon where the player is.
    if (g.moon) return !!(window.MW_FULLMOON && MW_FULLMOON(new Date()));
    var wk = g.weekly || (g.store && g.store.weekly); if (!wk) return true;
    if (g.allWeek) return true; // 28 Dec 2026 (owner): Cryptoplexy is weekly but sits in the run every day of its week
    var dn = Math.floor(Date.UTC(+t.slice(0, 4), +t.slice(5, 7) - 1, +t.slice(8, 10)) / 864e5);
    return relDays(g.store && g.store.weekStart, dn).indexOf(new Date(dn * 864e5).getUTCDay()) >= 0;
  }
  window.MW_sydToday = sydToday; // 8 Dec 2026: Lunicorn records its day under the same date key as the other daily games
  window.MW_openToday = openToday;
  // Game of the day (5 Dec 2026, owner): each weekday has one headline game, and it takes slot 3 of Today's 3,
  // after Dxtective and Wordemic. Sydney weekday, JS getDay (0 = Sun).
  // Sun Anatomegaly Full Body; Mon Arrhythmix; Tue none (Glimpsathon retired, owner 29 Dec 2026); Wed none (Super
  // Zebritis retired, owner 16 Dec 2026); Thu Super Comorbix; Fri none (Long Friday retired, owner 16 Dec 2026);
  // Sat Long Linkase.
  // 22 Dec 2026 (owner): the game of the day is now whatever is actually special today -- a Super
  // Thursday, an Einstein day -- rather than a fixed weekday table. If two are special, the quieter
  // one takes the slot, because that is where the slot does the most good. If nothing is special,
  // the old weekday table still applies, and if that day is blank we rotate through the games that
  // never otherwise get near the top, so every game gets its turn.
  var DAYGAME = ["labelosis", "arrhythmix", "", "", "comorbix", "", "linkase"];
  // 24 Dec 2026 (owner): a weekly special can now run on more than one day (Weekend Triviosis is
  // Saturday and Sunday), so special.dow takes a number or an array of them.
  // 2 Jan 2027 (owner): Abbrevix runs on the first of every month, not on a weekday, so a
  // special can now be dated by day of month (dom) as well as day of week (dow). A game can also
  // carry a second special, because Gridectomy already had Big Sunday and has kept it.
  function spDow(sp, dow, t) {
    if (!sp) return false;
    if (sp.dom) return !!t && +t.slice(8, 10) === sp.dom;
    if (typeof sp.dow === "number") return sp.dow === dow;
    return Array.isArray(sp.dow) && sp.dow.indexOf(dow) >= 0;
  }
  // The one active special for today, or null. Everything that used to test g.special directly
  // goes through this, so a second special is picked up everywhere at once.
  function spNow(g, t, dow) {
    // special2 is checked first: when the first of the month lands on a Sunday, Abbrevix beats
    // Big Sunday, because the grid built for that day is the Abbrevix one.
    var l = [g.special2, g.special];
    for (var i = 0; i < l.length; i++) {
      var sp = l[i];
      if (sp && spDow(sp, dow, t) && !(sp.from && t < sp.from)) return sp;
    }
    return null;
  }
  window.MW_spNow = spNow;
  function specialToday(g, t) {
    if (spNow(g, t, new Date(dayNum(t) * 864e5).getUTCDay())) return true;
    var E = (window.MW_EINSTEIN || {})[g.id];
    return !!(E && E.indexOf(t) >= 0);
  }
  function dayGameId() {
    var t = sydToday(), G = window.MW_GAMES || [], C = ((window.MW_POPULAR || {}).counts) || {};
    // Dxtective, Wordemic and Zebritis hold 1-3 already, so they can never be the game of the day:
    // the run dedupes, and handing them the slot would simply collapse it to three games.
    var TOP3 = { dx: 1, wordemic: 1, zebritis: 1 };
    var sp = G.filter(function (g) { return !g.archived && !TOP3[g.id] && openToday(g) && specialToday(g, t); });
    if (sp.length) {
      sp.sort(function (a, b) { return (C[a.id] || 0) - (C[b.id] || 0) || a.id.localeCompare(b.id); });
      return sp[0].id;
    }
    var fixed = DAYGAME[new Date(dayNum(t) * 864e5).getUTCDay()];
    if (fixed) return fixed;
    var tail = (window.MW_ORDER || []).slice(6); // the back half, which otherwise rarely gets reached
    return tail.length ? tail[dayNum(t) % tail.length] : "";
  }
  window.MW_dayGameId = dayGameId;
  window.MW_specialToday = specialToday; // exposed for testing the game-of-the-day pick
  // Today's run (4 Dec 2026): one fixed order (MW_ORDER in games.js). Home shows the first 3; Next walks the rest.
  // 5 Dec 2026 (owner): Dxtective, Wordemic, then the game of the day; topped up from MW_ORDER if one isn't open.
  // The whole day's run, in play order: Dxtective, Wordemic, the game of the day, then the rest of MW_ORDER.
  // 24 Dec 2026 (owner): the crossword run is gone. It lasted two days: splitting five games out of
  // the daily list made the home page longer, not simpler, and three of the five were brand new with
  // no audience. Gridectomy goes back to the daily run where it had always been, and the other four
  // go to Labs, which is where games live when they are not part of the daily habit.
  var LAB_G = { sensitosis: 1, fittula: 1, cluetaneous: 1, acrostasis: 1 }; // 28 Dec 2026 (owner): Cryptoplexy back in the daily run, weekly, after Sudokrine // 28 Dec 2026 (owner): Sensitosis to Labs; Sudokrine and Suturix to the daily run // 27 Dec 2026 (owner): Sudokrine is out of the daily run again // daily games moved to Labs (Beta): listed there, not in the game tiles
  function runOf(id) { return LAB_G[id] ? "labs" : "daily"; }
  function runGames() {
    var G = window.MW_GAMES || [], by = function (id) { return G.filter(function (x) { return x.id === id; })[0]; }, out = [];
    // 22 Dec 2026 (owner): Dxtective, Wordemic, Zebritis, then the game of the day, then the rest of
    // MW_ORDER (which is ranked by how commonly each game is played).
    ["dx", "wordemic", "zebritis", dayGameId()].concat(window.MW_ORDER || []).forEach(function (id) {
      var g = by(id); if (g && openToday(g) && !LAB_G[id] && out.indexOf(g) < 0) out.push(g);
    });
    return out;
  }
  window.MW_runGames = runGames;
  // 9 Dec 2026 (owner): the sweep celebration used every live non-weekly game, which included Lunicorn (open only on a
  // full moon) and the Labs games, so it could never fire. It now uses the same list the home page ticks off.
  function todayList() { return runGames().filter(function (g) { return !LAB_G[g.id] && g.store; }); }
  function startIds() { return runGames().slice(0, 3).map(function (g) { return { g: g, min: 4 }; }); }
  // Play order for Next / Stuck / Keep playing: today's 3 first (in order), then MW_ORDER.
  function playRank(id) { var i = runGames().map(function (g) { return g.id; }).indexOf(id); if (i >= 0) return i; i = (window.MW_ORDER || []).indexOf(id); return 100 + (i < 0 ? 99 : i); }
  // How-to lists (24 Nov 2026): show the first 3 rules; the rest sit behind "More rules" so players get to the game faster.
  function helpList(h) {
    var li = function (x) { return "<li>" + x + "</li>"; };
    if (h.length <= 4) return "<ol>" + h.map(li).join("") + "</ol>";
    return "<ol>" + h.slice(0, 3).map(li).join("") + '</ol><details class="mw-morerules"><summary>More rules (' + (h.length - 3) + ")</summary><ol start=\"4\">" + h.slice(3).map(li).join("") + "</ol></details>";
  }
  // Daily games still to play today in this mode, in play order (used by Glimpsathon's end screen, etc.).
  function nextUnplayed(exId) {
    var t = sydToday();
    return (window.MW_GAMES || []).filter(function (x) { if (x.id === exId || !openToday(x)) return false; var r = readStats(x); return !(r && r.done); })
      .sort(function (a, b) { return playRank(a.id) - playRank(b.id); });
  }
  window.MW_nextUnplayed = nextUnplayed;
  // "Keep playing" / "Take a break" lists (29 Nov 2026): match the home page, so no Labs games, and weekly games only on
  // their release day; about 5 games, today's unfinished first (in play order), then done ones to fill.
  var BREAK_LAB = { sudokrine: 1, stackulus: 1, nomulous: 1, gaslitis: 1, bunkemia: 1, sensitosis: 1, suturix: 1, cryptogenic: 1, dactylosis: 1, "dxtective-gauntlet": 1 };
  function breakList(exId, n) {
    var t = sydToday(), dw = new Date(t + "T12:00:00").getDay(), sk = get("mw-skip-" + t, []) || [];
    // 22 Dec 2026 (owner): stay in the run. This list feeds "Or try another" and the Keep playing
    // strip, so without this a crossword offered diagnostic cases and every daily game offered
    // crosswords, which is the mixing the separate runs exist to stop. No exId (the whole-day
    // list) means the daily run.
    var want = exId ? runOf(exId) : "daily";
    var gl = (window.MW_GAMES || []).filter(function (x) {
      if (!x.live || x.id === exId || !inMode(x) || BREAK_LAB[x.id] || (x.from && x.from > t)) return false;
      if (runOf(x.id) !== want) return false;
      if (x.weekly) { var ws = relDays(x.store && x.store.weekStart, Math.floor(Date.UTC(+t.slice(0, 4), +t.slice(5, 7) - 1, +t.slice(8, 10)) / 864e5)); if (ws.indexOf(dw) < 0) return false; }
      return true;
    }).map(function (x) { return { g: x, st: readStats(x), m: 0, sk: sk.indexOf(x.id) >= 0 }; });
    function rk(o) { return (o.st && o.st.done ? 5000 : 0) + (sk.indexOf(o.g.id) >= 0 ? 1000 : 0) + playRank(o.g.id); }
    gl.sort(function (a, b) { return rk(a) - rk(b); });
    // 25 Dec 2026 (owner): a skip settles the game for the day. It used only to push the game
    // down the order while still counting as something left to do, so "11 left today" included
    // games you had deliberately passed on and the day never closed.
    return { list: gl.slice(0, n || 5), left: gl.filter(function (o) { return !(o.st && o.st.done) && !o.sk; }).length };
  }
  function playedDays() {
    var seen = {}; get(mk("mw-days"), []).forEach(function (d) { seen[d] = 1; });
    (window.MW_GAMES || []).forEach(function (g) {
      if (!g.live || !g.store || g.store.weekly || !inMode(g)) return;
      var s = get(g.store.stats, null), t = get(g.store.day + sydToday(), null);
      if (t && t.done && !t.gaveUp) seen[sydToday()] = 1;
      if (s && s.last && s.streak) for (var i = 0; i < s.streak; i++) seen[new Date((dayNum(s.last) - i) * 864e5).toISOString().slice(0, 10)] = 1;
    });
    return seen;
  }
  var daysSoonP = null; // one shared fetch of data/days-soon.json per page (it was fetched twice on the home page)
  function daysSoon() { return daysSoonP || (daysSoonP = fetch("/data/days-soon.json", { cache: "no-cache" }).then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; })); }
  function threeRun() { // consecutive days (ending today or yesterday) with all of Today's 3 done
    var ff = get(mk("mw-3for3"), []) || [], set3 = {}, n = 0; ff.forEach(function (d) { set3[d] = 1; });
    var d = dayNum(sydToday()); if (!set3[sydToday()]) d--;
    while (set3[new Date(d * 864e5).toISOString().slice(0, 10)]) { n++; d--; }
    return n;
  }
  function siteStreak() {
    var seen = playedDays(), n = dayNum(sydToday()), k = seen[sydToday()] ? n : n - 1, c = 0;
    while (seen[new Date(k * 864e5).toISOString().slice(0, 10)]) { c++; k--; }
    return { n: c, today: !!seen[sydToday()] };
  }
  window.MW_siteStreak = siteStreak;

  // ---------- celebrations on finishing a puzzle ----------
  function esc2(x) { return String(x).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function quiet() { return root.getAttribute("data-motion") === "reduce" || (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches); }
  var SCENES = {
    dx: function (st) {
      if (!st.win) return null;
      var gold = st.revealed === 1;
      return { cls: "cb-dx" + (gold ? " gold" : ""), html: '<div class="cb-stamp">CASE<br>CLOSED</div><p class="cb-cap">' + (gold ? "First clue. Frankly suspicious." : (NORMIE ? "Solved on clue " : "Diagnosed on clue ") + st.revealed + ".") + "</p>" };
    },
    wordemic: function (st) { // 4 Dec 2026: letter tiles flip green (the ECG line belongs to Arrhythmix)
      if (!st.win) return null;
      var n = (st.guesses || []).length, gold = n <= 2, w = String((st.guesses || [])[n - 1] || "").toUpperCase().slice(0, 10), t = "";
      for (var k = 0; k < w.length; k++) t += '<i style="animation-delay:' + (k * 0.12).toFixed(2) + 's">' + w[k] + "</i>";
      return { cls: "cb-wde" + (gold ? " gold" : ""), html: '<div class="cb-tiles" style="--n:' + Math.max(5, w.length) + '">' + t + '</div><p class="cb-cap">' + (NORMIE ? (gold ? "Got it in " + n + ". Show-off." : "Cracked it in " + n + ".") : (gold ? "Got it in " + n + ". Show-off." : "Solved in " + n + ".")) + "</p>" };
    },
    comorbix: function (st) {
      if (!st.win) return null; var m = st.mistakes || 0;
      if ((st.solved || []).length >= 5) { // Super Comorbix (Thursdays, 5x5): bigger, five bars, gold stamp, a crown
        var cs = ["#E9C46A", "#2A9D8F", "#457B9D", "#9B5DE5", "#E76F51"];
        var sc = m ? (NORMIE ? ["Twenty-five sorted. " + m + " wobble" + (m > 1 ? "s" : "") + ", zero regrets.", "The big one, done. Have a lie down."] : ["Twenty-five terms, five groups, " + m + " slip" + (m > 1 ? "s" : "") + ". Consultant material.", "The big one, filed. Have a lie down."])
          : (NORMIE ? ["Twenty-five sorted. Not one wobble. Frankly alarming.", "Flawless Super. We are a little scared of you."] : ["Flawless Super. Twenty-five terms, zero slips. Ward round over.", "Not one mistake on the 5x5. The registrar is taking notes."]);
        return { cls: "cb-bars cb-super", ms: 3600, html: confetti(cs, 90) + '<div class="cb-crown" aria-hidden="true">\ud83d\udc51</div><div class="cb-stack">' + cs.map(function (c) { return '<i style="--c:' + c + '"></i>'; }).join("") + '</div><div class="cb-stamp">SUPER</div><p class="cb-cap">' + sc[Math.floor(Math.random() * sc.length)] + "</p>" };
      }
      return { cls: "cb-bars", html: confetti(["#E9C46A", "#2A9D8F", "#457B9D", "#9B5DE5"], 40) + '<div class="cb-stack"><i style="--c:#E9C46A"></i><i style="--c:#2A9D8F"></i><i style="--c:#457B9D"></i><i style="--c:#9B5DE5"></i></div><p class="cb-cap">' + (m ? (NORMIE ? "All sorted, with " : "Discharged, with ") + m + " slip" + (m > 1 ? "s" : "") + "." : NORMIE ? "All sorted. Not one mistake." : "Clean discharge. Not one mistake.") + "</p>" };
    },
    morphemia: function (st) {
      if (!st.win) return null;
      var hx = function (x, y, i) { return '<polygon class="hx" style="animation-delay:' + (i * .12) + 's" points="' + [0, 1, 2, 3, 4, 5].map(function (k) { var a = Math.PI / 3 * k + Math.PI / 6; return (x + 22 * Math.cos(a)).toFixed(1) + "," + (y + 22 * Math.sin(a)).toFixed(1); }).join(" ") + '"/>'; };
      var c = [[0, 0], [0, -38], [33, -19], [33, 19], [0, 38], [-33, 19], [-33, -19]];
      return { cls: "cb-hex", html: '<div class="cb-cap-top">\ud83c\udf93</div><svg class="cb-comb" viewBox="-70 -70 140 140" aria-hidden="true">' + c.map(function (p, i) { return hx(p[0], p[1], i); }).join("") + '</svg><p class="cb-cap">Genius. Go and tell someone.</p>' };
    },
    linkase: function (st) {
      if (!st.win) return null; var m = st.mistakes || 0;
      return { cls: "cb-chain", html: '<svg class="cb-links" viewBox="0 0 300 60" aria-hidden="true">' + [0, 1, 2, 3, 4].map(function (i) { return '<rect class="lk" style="--i:' + i + '" x="' + (8 + i * 56) + '" y="15" width="64" height="30" rx="15"/>'; }).join("") + '</svg><p class="cb-cap">' + (m ? "Chain held. " + m + " slip" + (m > 1 ? "s" : "") + "." : "Unbreakable. Not one slip.") + "</p>" };
    },
    gridectomy: function (st) {
      if (!st.win) return null; var gold = (st.t || 999) < 120 && !st.reveals, h = "";
      var order = []; for (var r = 4; r >= 0; r--) for (var c = 0; c < 5; c++) order.push([r, c]);
      order.forEach(function (rc, k) { h += '<i style="grid-row:' + (rc[0] + 1) + ";grid-column:" + (rc[1] + 1) + ";animation-delay:" + (k * 0.045).toFixed(3) + 's"></i>'; });
      return { cls: "cb-grid" + (gold ? " gold" : ""), html: '<div class="cb-blocks">' + h + '</div><p class="cb-cap">' + (gold ? "Under two minutes. Locked in." : "Grid locked. Lovely work.") + "</p>" };
    },
    suturix: function (st) {
      if (!st.win) return null;
      return { cls: "cb-sut", html: '<svg class="cb-wound" viewBox="0 0 300 80" aria-hidden="true"><path class="cut" d="M10 40 C 60 20, 100 60, 150 40 S 240 20, 290 40"/>' + [40, 85, 130, 175, 220, 260].map(function (x, i) { return '<path class="st" style="animation-delay:' + (.3 + i * .14) + 's" d="M' + (x - 8) + " 26 L" + (x + 8) + " 54 M" + (x + 8) + " 26 L" + (x - 8) + ' 54"/>'; }).join("") + '</svg><p class="cb-cap">' + (st.hints ? (NORMIE ? "Sewn up, with a little help." : "Closed, with a little help.") : NORMIE ? "Sewn up. Not a stitch out of place." : "Wound closed. Not a stitch out of place.") + "</p>" };
    },
    triviosis: function (st) {
      if (!st.win || st.score == null) return null; var s2 = st.score, gr = s2 === 10 ? "A+" : s2 >= 9 ? "A" : s2 >= 8 ? "B+" : s2 >= 7 ? "B" : "C";
      return { cls: "cb-exam" + (s2 === 10 ? " perfect" : ""), html: (s2 === 10 ? confetti(["#1F7A8C", "#5BC0D3", "#F2D36B", "#4A3480"], 40) : "") + '<div class="cb-card"><span>Exam result</span><b>' + s2 + '/10</b><em>' + gr + '</em></div><p class="cb-cap">' + (s2 === 10 ? "Perfect. Mortarboards in the air. \ud83c\udf93" : "Passed. The college approves.") + "</p>" };
    },
    grandrounds: function (st) {
      if (!st.done) return null;
      if (st.mode === "duo" && st.sb != null) {
        var nm = st.names || ["You", "Opponent"], a = st.sa || 0, b = st.sb || 0;
        if (a === b) return { cls: "cb-clap", html: '<div class="cb-claps">\ud83e\udd1d</div><p class="cb-cap">Dead heat, ' + a + " all. Rematch next Sunday.</p>" };
        var w = a > b ? nm[0] : nm[1];
        return { cls: "cb-pod", html: confetti(["#3B4C9B", "#93A5F2", "#F2D36B"], 40) + '<div class="cb-podium"><i class="p2"><span>2</span></i><i class="p1"><span>\ud83c\udfc6</span></i><i class="p3"><span>3</span></i></div><p class="cb-cap">' + esc2(w) + " wins, " + Math.max(a, b) + " to " + Math.min(a, b) + ".</p>" };
      }
      if (!st.win) return null;
      return { cls: "cb-clap", html: '<div class="cb-claps"><span>\ud83d\udc4f</span><span>\ud83d\udc4f</span><span>\ud83d\udc4f</span></div><p class="cb-cap">' + (st.sa || 0) + "/20. Applause from the back row.</p>" };
    },
    cryptogenic: function (st) {
      if (st.win === false || (st.hints || 0) >= 20) return null;
      var m = Math.floor((st.t || 0) / 60), sec = ("0" + ((st.t || 0) % 60)).slice(-2);
      return { cls: "cb-news", html: '<div class="cb-paper"><span class="mast">The Malady Wise Times</span><b>SOLVED</b><span class="sig">in ' + m + ":" + sec + (st.hints ? " \u00b7 " + st.hints + " hints" : " \u00b7 unaided") + "</span></div>" + '<p class="cb-cap">' + (st.hints ? "Signed, sealed, solved." : "Unaided. Hold the front page.") + "</p>" };
    },
    labelosis: function (st) {
      if (!st.win) return null; var n = st.score || 0, gold = (st.picks || []).length === n;
      return { cls: "cb-dx" + (gold ? " gold" : ""), html: '<div class="cb-stamp">ANATOMY<br>LABELLED</div><p class="cb-cap">' + (gold ? "Spot on. Textbook." : n + " right. Nicely dissected.") + "</p>" };
    },
    toxiquest: function (st) {
      if (!st.win) return null; var n = st.shown || 1, gold = n === 1;
      return { cls: "cb-dx" + (gold ? " gold" : ""), html: '<div class="cb-stamp">CASE<br>CLOSED</div><p class="cb-cap">' + (gold ? "First clue. Are you the toxicologist?" : "Culprit named on clue " + n + ".") + "</p>" };
    },
    panelysis: function (st) {
      if (!st.win) return null; var n = (st.picks || []).length;
      return { cls: "cb-dx" + (n === 1 ? " gold" : ""), html: (NORMIE ? '<div class="cb-stamp">CASE<br>CRACKED</div><p class="cb-cap">' + (n === 1 ? "First pick. Quiz-show energy." : "Case cracked on try " + n + ".") : '<div class="cb-stamp">RESULTS<br>REVIEWED</div><p class="cb-cap">' + (n === 1 ? "First pick. Pathologist energy." : "Diagnosed on try " + n + ".")) + "</p>" };
    },
    opacitis: function (st) {
      if (!st.win) return null; var n = (st.picks || []).length, gold = n === 1;
      return { cls: "cb-dx" + (gold ? " gold" : ""), html: '<div class="cb-stamp">REPORT<br>SIGNED</div><p class="cb-cap">' + (gold ? "First look. Lightbox legend." : "Read on try " + n + ".") + "</p>" };
    },
    dactylosis: function (st) {
      if (!st.win) return null; var n = (st.picks || []).length, gold = n === 1;
      return { cls: "cb-dx" + (gold ? " gold" : ""), html: '<div class="cb-stamp">WORD<br>READ</div><p class="cb-cap">' + (gold ? "First try. Fluent fingers." : "Read on try " + n + ".") + "</p>" };
    },
    glimpsis: function (st) {
      if (!st.win) return null; var n = (st.picks || []).length, gold = n === 1;
      return { cls: "cb-dx" + (gold ? " gold" : ""), html: '<div class="cb-stamp">SIGN<br>SPOTTED</div><p class="cb-cap">' + (gold ? "First glance. Eagle eyes." : "Spotted on try " + n + ".") + "</p>" };
    },
    arrhythmix: function (st) {
      if (!st.win) return null; var n = (st.picks || []).length, gold = n === 1;
      return { cls: "cb-ecg" + (gold ? " gold" : ""), html: '<svg class="cb-line" viewBox="0 0 400 120" preserveAspectRatio="none" aria-hidden="true"><path d="' + (NORMIE ? "M0 104 L50 96 L90 100 L140 78 L190 84 L240 52 L290 60 L340 24 L400 12" : "M0 70 L30 70 Q36.5 56 43 70 L56 70 L58 76 L62 15 L66 84 L69 70 L80 70 C90 54 98 52 108 70 L160 70 Q166.5 56 173 70 L186 70 L188 76 L192 15 L196 84 L199 70 L210 70 C220 54 228 52 238 70 L290 70 Q296.5 56 303 70 L316 70 L318 76 L322 15 L326 84 L329 70 L340 70 C350 54 358 52 368 70 L400 70") + '"/></svg><p class="cb-cap">' + (NORMIE ? (gold ? "Nailed the trend. First try." : "Nailed the trend on try " + n + ".") : gold ? "Read on the first try. Show-off." : "Rhythm read on try " + n + ".") + "</p>" };
    },
    sudokrine: function (st) {
      if (!st.win) return null; var gold = !st.hints, m = Math.floor((st.t || 0) / 60), sec = ("0" + ((st.t || 0) % 60)).slice(-2), h = "";
      for (var k = 0; k < 9; k++) h += '<i style="animation-delay:' + (k * 0.07).toFixed(2) + 's"></i>';
      var wb = st.wb ? " Word bonus" + (st.w ? ": " + String(st.w).replace(/[^A-Z]/g, "") : "") + "." : "";
      return { cls: "cb-skr" + (gold ? " gold" : ""), html: '<div class="cb-sgrid">' + h + '</div><p class="cb-cap">' + (NORMIE ? (gold ? "Grid complete in " + m + ":" + sec + ". No hints." : "Grid complete in " + m + ":" + sec + ".") : (gold ? "Perfect balance. " + m + ":" + sec + ", no hints." : "Homeostasis restored in " + m + ":" + sec + ".")) + wb + "</p>" };
    },
    zebritis: function (st) {
      if (st.uni) return { cls: "cb-run uni", html: '<div class="cb-trail"></div><div class="cb-runner">\ud83e\udd84</div><p class="cb-cap">A unicorn sighting. Mythical.</p>' };
      if (st.zeb || st.win) return { cls: "cb-run", html: '<div class="cb-runner">\ud83e\udd93</div><p class="cb-cap">' + (st.zeb ? "Stripes earned." : "Solid round.") + "</p>" };
      if (st.done) return { cls: "cb-run", html: '<div class="cb-runner">\ud83d\udc0e</div><p class="cb-cap">Mostly horses. Hunt for rarer answers tomorrow.</p>' }; // 4 Dec 2026: a low score isn't a loss
      return null;
    }
  };
  function confetti(cols, n) {
    var h = ""; for (var i = 0; i < (n || 36); i++) h += '<i class="cf" style="left:' + Math.round(Math.random() * 100) + "%;background:" + cols[i % cols.length] + ";animation-delay:" + (Math.random() * .5).toFixed(2) + "s;animation-duration:" + (1.4 + Math.random() * 1.1).toFixed(2) + "s;transform:rotate(" + Math.round(Math.random() * 360) + 'deg)"></i>';
    return '<div class="cf-wrap" aria-hidden="true">' + h + "</div>";
  }
  var Q = [], busy = false;
  var CB_MAX = 3000; // longest any celebration stays up (owner, 6 Dec 2026)
  function show(sc) {
    busy = true;
    var o = el('<div class="cb ' + sc.cls + (quiet() ? " still" : "") + '" role="status" aria-live="polite">' + sc.html + '<span class="cb-tap">Tap to skip</span></div>');
    var done = false;
    function bye() { if (done) return; done = true; o.classList.add("out"); setTimeout(function () { o.remove(); busy = false; if (Q.length) show(Q.shift()); }, 260); }
    try { var cap0 = o.querySelector(".cb-cap"), bub0 = o.querySelector(".cb-bub"); if (cap0 && bub0 && cap0.textContent.toLowerCase().indexOf(bub0.textContent.toLowerCase().replace(/[.!]+$/, "")) >= 0) { var M0 = window.MW_MASCOTS || {}, alt = null; Object.keys(M0).forEach(function (k) { var c = M0[k].cheer || []; if (!alt && c.indexOf(bub0.textContent) >= 0) { var opts = c.filter(function (x) { return cap0.textContent.toLowerCase().indexOf(x.toLowerCase().replace(/[.!]+$/, "")) < 0; }); if (opts.length) alt = opts[Math.floor(Math.random() * opts.length)]; } }); if (alt) bub0.textContent = alt; } } catch (e) {}
    o.addEventListener("click", bye); document.body.appendChild(o);
    // 6 Dec 2026 (owner): nothing sits longer than 3 seconds. The lose screen ran 4.8s and the
    // SUPER one 3.6s, which is a long time to be held on a screen you can't act on.
    setTimeout(bye, Math.min(sc.ms || (quiet() ? 1200 : 1700), CB_MAX));
  }
  function queue(sc) { if (!sc) return; if (busy) Q.push(sc); else show(sc); }
  // each mascot has a page at /mascots/<name>/ (names lower-cased, accents dropped: Inês -> ines)
  function mascUrl(m) { var n = String(m.name || ""); try { n = n.normalize("NFKD"); } catch (e) {} return "/mascots/" + n.replace(/[^\x00-\x7f]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "") + "/"; }
  function mascotHelp(g) {
    var m = window.MW_MASCOTS && MW_MASCOTS[g.id]; if (!m) return "";
    return '<div class="mw-masc-help"><a href="' + mascUrl(m) + '" aria-label="' + m.name + '\u2019s story">' + mascImg(g.id, "", 72) + '</a><div><p><b>Hi, I\u2019m <a href="' + mascUrl(m) + '">' + m.name + '</a>,</b> ' + (NORMIE && g.nmode && g.normieMascot ? "on my day off" : m.what) + '. Here\u2019s how ' + g.name + ' works.</p>' + (m.vibe && !(NORMIE && g.nmode && g.normieMascot) ? '<p class="mw-masc-vibe">' + m.vibe + ' <a href="' + mascUrl(m) + '">Read my story</a></p>' : '') + '</div></div>';
  }
  function mascotCheer(id, first) {
    var m = window.MW_MASCOTS && MW_MASCOTS[id]; if (!m) return "";
    var last = get("mw-cheer-" + id, -1), k = Math.floor(Math.random() * m.cheer.length); if (k === last) k = (k + 1) % m.cheer.length; set("mw-cheer-" + id, k); var line = m.cheer[k];
    var gg = (window.MW_GAMES || []).filter(function (x) { return x.id === id; })[0], NC = window.MW_NORMIE_CHEER;
    if (NORMIE && gg && gg.nmode && NC && NC.length) { var kn = get("mw-ncheer", -1), j = Math.floor(Math.random() * NC.length); if (j === kn) j = (j + 1) % NC.length; set("mw-ncheer", j); line = NC[j]; }
    return '<div class="cb-masc"><span class="cb-bub">' + line + '</span>' + mascImg(id, m.name, 96, "mm-" + (MOVES[id] || "hop"), first ? "surprised" : lpick(["happy", "celebrate", "wink"])) + (PROPS[id] ? '<span class="cb-prop" aria-hidden="true"><i>' + PROPS[id] + '</i><i>' + PROPS[id] + '</i><i>' + PROPS[id] + '</i></span>' : "") + '<span class="cb-mname">' + m.name + "</span></div>";
  }
  // Lose screen: every game gets one (win scenes above return null on a loss). Sassy at the player, never at patients.
  var LOSE = {
    big: ["Not today.", "Plot twist.", "Case unsolved.", "Oof.", "Well, that happened."],
    bigN: ["Not today.", "Plot twist.", "Oof.", "Well, that happened."],
    cap: ["The puzzle wins this round. It will be insufferable about it.", "A “learning opportunity”, which is what we call it when it goes badly.", "Good news: nobody saw. Bad news: we did.", "Your streak isn’t dead. It’s resting. Come back tomorrow.", "Tomorrow’s puzzle has already forgiven you.", "Even the setter got this one wrong the first time. Allegedly.", "Second opinion recommended. Ideally your own, tomorrow."],
    capN: ["The puzzle wins this round. It will be insufferable about it.", "Good news: nobody saw. Bad news: we did.", "Tomorrow’s puzzle has already forgiven you.", "Character building. Very character building.", "Your streak isn’t dead. It’s resting."],
    gave: ["Tapped out. Honest, at least.", "White flag received. The answers are waiting.", "Strategic retreat. Very dignified.", "Knowing when to stop is a clinical skill. Truly."],
    bub: ["Chin up. New one at midnight.", "I’d have got it. Probably.", "We go again tomorrow.", "Shake it off. I’ll be here.", "Happens to the best of us. Mostly me."]
  };
  // each game's own lose lines, in its mascot's voice (Medical); Normie keeps the general lines but the mascot's own bubble
  var LOSE_G = {
    dx: { big: ["Case cold."], cap: ["The culprit walked. Dex is updating her corkboard.", "Wrong suspect. The real diagnosis is laughing at you."], bub: ["Elementary. Next time.", "I’m adding this to the red string."] },
    wordemic: { big: ["Didn’t spread."], cap: ["Six guesses. Zero outbreak.", "This word was not contagious enough."], bub: ["Wash your hands of it. I won’t.", "Still going viral tomorrow."] },
    comorbix: { big: ["Mis-filed."], cap: ["Four groups, one mess. Octavia is stress-cleaning.", "Someone filed gout under toe problems again."], bub: ["I’ll just relabel everything.", "Breathe. Sort. Repeat."] },
    morphemia: { big: ["Wrong ward."], cap: ["Prefix, root, suffix, oops.", "Those word parts need better triage."], bub: ["Cup of tea, then again tomorrow.", "Nobody’s hurt. Just the word."] },
    linkase: { big: ["Chain broken."], cap: ["The link snapped. Cadi will hold a grudge.", "So close. One missing link."], bub: ["I’m not mad. I’m remembering.", "Tomorrow, I coil tighter."] },
    gridectomy: { big: ["Blank squares."], cap: ["Tess finished hers in pen an hour ago.", "Not every grid falls on the first go."], bub: ["I’ve had 147 years. You’ve got tomorrow.", "Slowly does it."] },
    suturix: { big: ["Wound reopened."], cap: ["Silk has fainted. Again.", "That knot won’t be making the textbook."], bub: ["Neater tomorrow, please.", "I can’t look. I’m looking."] },
    triviosis: { big: ["Wrong answer!"], cap: ["Echo will be repeating that one for days.", "Fun fact: that wasn’t it."], bub: ["Wrong answer! Wrong answer!", "I’ll remind you. Lovingly."] },
    zebritis: { big: ["Just a horse."], cap: ["You heard hooves and thought horses. Classic.", "The zebra slipped past you."], bub: ["I’m a horse. Definitely a horse.", "The weird ones are worth it."] },
    cryptogenic: { big: ["Code uncracked."], cap: ["Cipher has your pen. And the answer.", "The riddle remains a riddle."], bub: ["Meow. That means ‘try again’.", "It was hiding in plain sight."] },
    grandrounds: { big: ["Rounds ran over."], cap: ["Locum needs another vending machine coffee.", "The consultant has questions."], bub: ["It’s 3am somewhere. Rest.", "Back on the roster next week."] },
    panelysis: { big: ["Out of range."], cap: ["Ruby is reaching for the reference ranges.", "Surely that sample was haemolysed."], bub: ["Repeat the sample tomorrow.", "Darling, check the units."] },
    arrhythmix: { big: ["Missed a beat."], cap: ["Riff heard it go out of time.", "That rhythm got away from you."], bub: ["Back in time tomorrow.", "One, two, three, four… again."] },
    sudokrine: { big: ["Out of balance."], cap: ["The feedback loop has feedback for you.", "One number too many. Iris noticed."], bub: ["Logic first. Coffee second.", "Hoo. Let’s not do that again."] },
    glimpsis: { big: ["Missed it."], cap: ["The clue was right there. Mira saw it.", "Look closer. Then closer again."], bub: ["I blended in. Sorry.", "The detail always waits."] },
    opacitis: { big: ["Missed the shadow."], cap: ["Lumo saw straight through it. You didn’t. Yet.", "Not every film reads itself."], bub: ["No hiding it: that was a miss.", "I’ll glow brighter tomorrow."] },
    labelosis: { big: ["Mislabelled."], cap: ["Lottie is reaching for the label gun.", "Right structure, wrong jar."], bub: ["Mistakes grow back. Like legs.", "I’ll relabel. You relearn."] },
    sensitosis: { big: ["False negative."], cap: ["Sunny saw that coming from the lookout.", "The test called it wrong. So did you."], bub: ["Check your false-positive rate.", "I’m still on watch."] },
    dactylosis: { big: ["Fumbled."], cap: ["Digby’s hands are busier than yours.", "Close. Your fingers had other plans."], bub: ["Shake out those hands.", "Again! Again!"] }
  };
  function lpick(a) { return a[Math.floor(Math.random() * a.length)]; }
  function loseScene(id, st) {
    var m = window.MW_MASCOTS && MW_MASCOTS[id], G = LOSE_G[id], own = G && !NORMIE && Math.random() < 0.75;
    var cap = st.gaveUp ? lpick(LOSE.gave) : own ? lpick(G.cap) : lpick(NORMIE ? LOSE.capN : LOSE.cap);
    var masc = m ? '<div class="cb-masc cb-masc-sad"><span class="cb-bub">' + lpick(G && Math.random() < 0.75 ? G.bub : LOSE.bub) + "</span>" + mascImg(id, m.name, 96, "", lpick(["sad", "angry", "frustrated"])) + '<span class="cb-mname">' + m.name + "</span></div>" : "";
    return { cls: "cb-lose", ms: 4800, html: '<svg class="cb-x" viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="52"/><path d="M38 38 L82 82"/><path d="M82 38 L38 82"/></svg>' +
      '<div class="cb-big">' + (G && !NORMIE && Math.random() < 0.8 ? G.big[0] : lpick(NORMIE ? LOSE.bigN : LOSE.big)) + '</div><p class="cb-cap">' + cap + "</p>" + masc };
  }
  // Wordemic Long shares Wordemic's scenes and lose lines; only the mascot and copy differ.
  SCENES["wordemic-long"] = SCENES.wordemic;
  LOSE_G["wordemic-long"] = LOSE_G.wordemic;
  function celebrate(id, st) {
    if (!st) return; var f = SCENES[id];
    var sc0 = f ? f(st) : null; if (sc0 && st.win !== false) { sc0.html += mascotCheer(id, Array.isArray(st.guesses) ? st.guesses.length === 1 : /\bgold\b/.test(sc0.cls || "")); sc0.ms = (sc0.ms || 2600) + 2000; }
    if (!sc0 && st.done && st.win === false && !st.banked) sc0 = loseScene(id, st); // banked = stopped by choice (Morphemia 'Done for today'): no loss scene
    if (sc0 && st.done) { var rk = resultRank(id, st, sc0); sc0.html += '<p class="cb-rank">' + rk.icon + " " + rk.t + "-level result</p>"; sc0.ms = (sc0.ms || 2600) + 600; }
    queue(sc0);
    var g = (window.MW_GAMES || []).filter(function (x) { return x.id === id; })[0];
    if (g && st.win) { var t = sydToday(); if ((!g.weekly && !g.dailyLine || ((g.nmode ? window.MW_EINSTEIN_N : window.MW_EINSTEIN) || {})[g.id] && (((g.nmode ? MW_EINSTEIN_N : MW_EINSTEIN)[g.id]) || []).indexOf(t) >= 0) && diffFor(g, t, new Date(dayNum(t) * 864e5).getUTCDay()) === "Einstein") queue({ cls: "cb-ein", ms: 2200, html: '<svg class="cb-atom" viewBox="-60 -60 120 120" aria-hidden="true"><ellipse rx="52" ry="18"/><ellipse rx="52" ry="18" transform="rotate(60)"/><ellipse rx="52" ry="18" transform="rotate(120)"/><circle r="8" class="nuc"/></svg><p class="cb-cap">Einstein day, solved. Genuinely rare. Frame it.</p>' }); }
  }
  var BADGES = { 3: ["Intern", "\ud83e\ude7a"], 7: ["Registrar", "\ud83e\udd47"], 14: ["Fellow", "\ud83c\udf93"], 30: ["Consultant", "\ud83c\udfc6"], 100: ["Professor", "\ud83d\udc51"] };
  if (NORMIE) BADGES = { 3: ["Regular", "\u2b50"], 7: ["Enthusiast", "\ud83e\udd47"], 14: ["Expert", "\ud83c\udf93"], 30: ["Legend", "\ud83c\udfc6"], 100: ["Grandmaster", "\ud83d\udc51"] };
  function afterLive(g) {
    var t = sydToday(), sk = siteStreak().n, b = BADGES[sk];
    if (b && get(mk("mw-badge-" + sk), "") !== t && !get(mk("mw-badge-" + sk + "-got"), 0)) {
      set(mk("mw-badge-" + sk + "-got"), 1);
      queue({ cls: "cb-badge", ms: 2400, html: '<div class="cb-medal">' + b[1] + '</div><p class="cb-cap">\ud83d\udd25 ' + sk + "-day streak. Promoted to " + b[0] + ".</p>" });
    }
    // "3 for 3" (24 Nov 2026): all of today's 3 done. Logged in mw-3for3 (days) so the home page can show a run.
    var t3 = startIds(), t3done = t3.length === 3 && t3.every(function (o) { var r = readStats(o.g); return r && r.done && !r.gave; }), ff = get(mk("mw-3for3"), []) || [];
    if (t3done && ff.indexOf(t) < 0) {
      ff.push(t); set(mk("mw-3for3"), ff.slice(-400)); var run = threeRun();
      queue({ cls: "cb-wrc", ms: 2600, html: confetti(["#F59E0B", "#EA580C", "#DC2626", "#4A3480"], 40) + '<div class="cb-big">3 for 3 \ud83d\udd25</div><p class="cb-cap">' + (run > 1 ? run + " days running. Keep the fire going." : "Today\u2019s 3, done. Same again tomorrow?") + "</p>" });
    }
    // First finish ever: a gentle nudge to the next game
    if (false && get(mk("mw-days"), []).length === 1 && !get(mk("mw-firstnudge"), 0)) { /* 4 Dec 2026: dropped, the Next button does this job */ set(mk("mw-firstnudge"), 1); var nu = nextUnplayed(g.id)[0]; if (nu) queue({ cls: "cb-wrc", ms: 2200, html: '<div class="cb-big">Nice.</div><p class="cb-cap">Try another? ' + nu.name + " is next.</p>" }); }
  }
  // 9 Dec 2026 (owner): the sweep lived in afterLive, which only runs for daily games, so finishing on the weekly ECG
  // never triggered it. It is its own check now and runs after any finish, weekly included. mw-wrc keeps it to once a day.
  function wardSweep() {
    var t = sydToday(), daily = todayList();
    var all = daily.length > 1 && daily.every(function (x) { var r2 = readStats(x); return r2 && r2.done && !r2.gave; });
    if (!all || get(mk("mw-wrc"), "") === t) return;
    set(mk("mw-wrc"), t);
    queue({ cls: "cb-wrc", ms: 2600, html: confetti(["#4A3480", "#2E7D6B", "#B23A6F", "#B07A0C", "#2F5DA8", "#C2553A", "#1F7A8C"], 60) + '<div class="cb-big">' + (NORMIE ? "Clean<br>sweep" : "Ward round<br>complete") + '</div><p class="cb-cap">All ' + daily.length + " done. Go home. Hydrate.</p>" });
  }
  window.MW_celebrate = celebrate;
  window.MW_wardSweep = wardSweep;
  // Share hooks (22 Nov 2026): one short line on shared results so friends know what it is at a glance.
  (function () {
    var HOOK = { wordemic: "The daily word game for doctors", "wordemic-long": "The daily long word game for doctors", comorbix: "Daily grouping game for doctors", morphemia: "Word-building game for doctors", gridectomy: "Daily medical mini crossword", suturix: "Daily medical word search", sudokrine: "Sudoku with a medical twist", linkase: "Daily medical word chain", dxtective: "Daily diagnosis detective game", triviosis: "Daily medical trivia", cryptoplexy: "Medical cryptic crossword", zebritis: "Rarer answers score more", panelysis: "Daily blood test game", arrhythmix: "ECG reading game", glimpsis: "Spot the sign", opacitis: "X-ray reading game", "grand-rounds": "Sunday medical quiz", grandrounds: "Sunday medical quiz", sensitosis: "How good is that test?", anatomegaly: "Daily anatomy game", "dxtective-gauntlet": "Ten cases, no slips" };
    var HOOK_N = { wordemic: "Daily word game", comorbix: "Daily grouping game", morphemia: "Daily word-building game", gridectomy: "Daily mini crossword", suturix: "Daily word search", sudokrine: "Sudoku with a twist", linkase: "Daily word chain", dxtective: "Daily mystery game", triviosis: "Daily trivia, weird and wonderful", cryptoplexy: "Weekly cryptic crossword", zebritis: "Rarer answers score more" };
    var seg = location.pathname.split("/")[1] || "", hook = (NORMIE ? HOOK_N : HOOK)[seg];
    if (!hook) return;
    function add(t) { if (typeof t !== "string" || t.indexOf("maladywise") < 0 || t.indexOf(hook) >= 0) return t; var lines = t.split("\n"); lines.splice(1, 0, hook); return lines.join("\n"); }
    try { if (navigator.share) { var os = navigator.share.bind(navigator); navigator.share = function (d) { if (d && d.text) d = Object.assign({}, d, { text: add(d.text) }); return os(d); }; } } catch (e) {}
    try { if (navigator.clipboard && navigator.clipboard.writeText) { var ow = navigator.clipboard.writeText.bind(navigator.clipboard); navigator.clipboard.writeText = function (t) { return ow(add(t)); }; } } catch (e) {}
  })();

  // Result rank (22 Nov 2026): every finished puzzle gets a title from how well it went, on the result scene.
  // Quality 0-1 from whatever the game saves: score/max, clues used, guesses, mistakes, hints; else win/gold/lose.
  var RANKS = [["Med student", "\ud83d\udcda"], ["Intern", "\ud83e\ude7a"], ["Resident", "\ud83e\udd7c"], ["Registrar", "\ud83d\udcdf"], ["Fellow", "\ud83c\udf93"], ["Consultant", "\ud83c\udfc6"], ["Professor", "\ud83d\udc51"]];
  var RANKS_N = [["Rookie", "\ud83c\udf31"], ["Regular", "\u2b50"], ["Sharp", "\u2728"], ["Brainbox", "\ud83e\udde0"], ["Whiz", "\u26a1"], ["Mastermind", "\ud83d\udd2e"], ["Legend", "\ud83d\udc51"]];
  function resultQ(id, st, sc) {
    var cl = function (x) { return Math.max(0, Math.min(1, x)); }, mx = st.max || st.total || st.of || st.outOf;
    if (typeof st.score === "number" && mx) return cl(st.score / mx);
    if (st.win === false) return typeof st.score === "number" && st.score > 0 ? 0.15 : 0.05;
    var q = 0.6;
    if (typeof st.revealed === "number") q = 1 - (st.revealed - 1) / 6;
    else if (Array.isArray(st.guesses) && st.guesses.length) q = 1 - (st.guesses.length - 1) / 6;
    else if (typeof st.mistakes === "number") q = 1 - st.mistakes / 4;
    if (typeof st.hints === "number") q -= 0.08 * st.hints;
    if (st.reveals) q -= 0.25;
    if (sc && /\bgold\b/.test(sc.cls || "")) q = Math.max(q, 0.97);
    return cl(Math.max(q, 0.2));
  }
  function resultRank(id, st, sc) {
    var q = resultQ(id, st, sc), L = NORMIE ? RANKS_N : RANKS, cut = [0.15, 0.35, 0.5, 0.65, 0.8, 0.95], k = 0;
    for (var i = 0; i < cut.length; i++) if (q >= cut[i]) k = i + 1;
    var wd = new Date(sydToday() + "T12:00:00Z").getUTCDay(); if (k > 5 && !(wd === 5 || wd === 6 || wd === 0)) k = 5; // 4 Dec 2026: top rank only on Hard/Genius days (Fri-Sun)
    return { t: L[k][0], icon: L[k][1], k: k };
  }
  window.MW_rank = function (id, st) { return resultRank(id, st, null); };

  // Your ward (22 Nov 2026): game hosts join the first time you finish their game; section hosts join one per 5 solves.
  var WARD_SKIP = { nomulous: 1, triagic: 1, dartfrog: 1, dactylosis: 1, mergeon: 1 };
  function ward(st) {
    var M = window.MW_MASCOTS || {}, played = {}, out = [], N = st.mode === "normie";
    (st.rows || []).forEach(function (r) { if (r.played) played[r.g.id] = 1; });
    (window.MW_GAMES || []).forEach(function (g) {
      if (!g.live || !g.store || WARD_SKIP[g.id] || !M[g.id] || (N && !g.normie)) return;
      out.push({ id: g.id, name: M[g.id].name, got: !!played[g.id], how: "Finish " + g.name });
    });
    var hosts = ["deepdives"].concat(Object.keys(HOSTS).filter(function (k) { return !WARD_SKIP[k]; })), step = 5;
    hosts.forEach(function (k, i) { var need = (i + 1) * step; out.push({ id: k, name: k === "deepdives" ? (M.deepdives || {}).name || "Pebble" : HOSTS[k], got: st.solved >= need, how: need + " solves" }); });
    var have = out.filter(function (x) { return x.got; }).length, next = out.filter(function (x) { return !x.got && /solves$/.test(x.how); })[0];
    out.sort(function (a, b) { return b.got - a.got; }); // on shift first
    var tile = function (x) {
      return '<div class="mw-wd' + (x.got ? " got" : "") + '"><img src="/assets/mascots/' + x.id + '.svg" alt="" width="56" height="56" loading="lazy" data-nolink onerror="this.style.visibility=\'hidden\'"><b>' + (x.got ? esc2(x.name) : "???") + "</b><small>" + (x.got ? "On your ward" : esc2(x.how)) + "</small></div>";
    };
    var h = '<div class="me-ward">' + out.slice(0, 12).map(tile).join("") + "</div>" + (out.length > 12 ? '<details class="me-wmore"><summary>See the whole ward (' + out.length + ")</summary><div class=\"me-ward\">" + out.slice(12).map(tile).join("") + "</div></details>" : "");
    return { have: have, total: out.length, next: next ? (parseInt(next.how, 10) - st.solved) + " more solves until " + next.name + " joins." : "Full ward. Everyone’s on shift.", html: h };
  }
  window.MW_ward = ward;


  // ---------- My stats + badges (all from localStorage; /me/ renders it) ----------
  // Finish log: when + which puzzle date, so archive dives and night owls can be counted. Mode-aware (mk).
  function logFinish(g, k, v) {
    var L = get(mk("mw-log"), []);
    L.push({ g: g.id, d: k.slice(g.store.day.length), at: sydToday(), h: new Date().getHours(), w: /"win":true/.test(v) ? 1 : 0 });
    set(mk("mw-log"), L.slice(-600));
  }
  // 28 Dec 2026 (owner): no My stats badges for Labs games (Cryptic Crusader for Cryptoplexy, the five Stackulus badges).
  var BADGE_DEFS = [
    ["first", "🩸", "First Blood", "Solve your first puzzle."],
    ["hattrick", "🎩", "Hat-trick", "Finish three different games in one day."],
    ["fullward", "🏥", "Full Ward Round", "Finish every daily game in one day."],
    ["week", "📅", "Week Warrior", "Play seven days in a row."],
    ["month", "🩺", "Month on the Wards", "Play thirty days in a row."],
    ["century", "💯", "Centurion", "Solve 100 puzzles."],
    ["einstein", "⚛️", "Einstein", "Solve an Einstein-day puzzle (about one day in 50)."],
    ["unicorn", "🦄", "Unicorn Hunter", "Find a Zebritis unicorn: the single rarest answer."],
    ["superzeb", "🦓", "Five Prompts", "Finish a five-prompt Zebritis round."],
    ["sunday", "🦇", "Sunday Scholar", "Score 18 or more in Grand Rounds."],
    ["clean", "🧼", "Clean Sheet", "Solve Comorbix with zero mistakes."],
    ["hole", "⛳", "Hole in One", "Solve Wordemic in one or two guesses."],
    ["firstclue", "🔎", "First-clue Wonder", "Solve Dxtective on the first clue."],
    ["panel", "🧪", "Panel Beater", "Solve Panelysis on the first pick.", "medical"],
    ["rhythm", "🫀", "Rhythm Master", "Read the Arrhythmix ECG on the first pick.", "medical"],
    ["queen", "🐝", "Queen Bee", "Reach Genius in Morphemia."],
    ["maxbee", "👑", "Max Bee", "Reach Genius on a Morphemia Max Monday."],
    ["knowall", "🎓", "Know-it-all", "Score a perfect 10 in Triviosis."],
    ["speed", "⏱️", "Speed Surgeon", "Solve Gridectomy in under a minute, no reveals."],
    ["chain", "🔗", "Unbreakable", "Solve Linkase without a single strike."],
    ["mend", "🪡", "Invisible Mend", "Solve Suturix without a hint."],
    ["balance", "⚖️", "Hormone Balance", "Solve a Genius or Einstein Sudokrine (9x9) without a hint."],
    ["archive", "🗄️", "Archive Diver", "Finish five past puzzles in one day."],
    ["owl", "🦉", "Night Owl", "Finish a puzzle between midnight and 4am."],
    ["both", "☯️", "Both Sides", "Finish puzzles in both modes on the same day.", "global"],
    // progressive tiers: [id, icon, name, how, scope, metric, target]
    // Daily medals moved out of badges into their own My stats section (28 Dec 2026, owner): see MEDAL_T.
    ["s3", "🔥", "Three in a Row", "Play three days in a row.", "", "streak", 3],
    ["s14", "🗓️", "Fortnight Fanatic", "Play 14 days in a row.", "", "streak", 14],
    ["s60", "🧳", "Two-Month Locum", "Play 60 days in a row.", "", "streak", 60],
    ["s100", "🏅", "Hundred-Day Habit", "Play 100 days in a row.", "", "streak", 100],
    ["s200", "🪪", "Lifer", "Play 200 days in a row.", "", "streak", 200],
    ["s365", "🎖️", "Year on the Wards", "Play every day for a year.", "", "streak", 365],
    ["n10", "✅", "Ten Down", "Solve 10 puzzles.", "", "solved", 10],
    ["n25", "🧩", "Quarter Century", "Solve 25 puzzles.", "", "solved", 25],
    ["n50", "🎯", "Half-Century", "Solve 50 puzzles.", "", "solved", 50],
    ["n250", "🏆", "Two-Fifty Club", "Solve 250 puzzles.", "", "solved", 250],
    ["n500", "🌟", "Five Hundred Club", "Solve 500 puzzles.", "", "solved", 500],
    ["n1000", "👑", "Thousand Cases", "Solve 1,000 puzzles. Seek sunlight.", "", "solved", 1000],
    ["d10", "🪑", "Regular", "Play on 10 different days.", "", "days", 10],
    ["d50", "✈️", "Frequent Flyer", "Play on 50 different days.", "", "days", 50],
    ["d100", "🛋️", "Part of the Furniture", "Play on 100 different days.", "", "days", 100],
    ["d365", "🏛️", "Senior Partner", "Play on 365 different days.", "", "days", 365],
    ["e3", "🧠", "Triple Einstein", "Solve three Einstein-day puzzles.", "", "einstein", 3],
    ["e10", "🥇", "Nobel Shortlist", "Solve ten Einstein-day puzzles.", "", "einstein", 10],
    ["w5", "🏥", "Ward Regular", "Finish every daily game in a day, five times.", "", "fullward", 5],
    ["w25", "🦸", "Ward Boss", "Finish every daily game in a day, 25 times.", "", "fullward", 25],
    ["t5", "👖", "Smarty Pants", "Score a perfect 10 in Triviosis five times.", "", "perfect", 5],
    ["t20", "📚", "Walking Textbook", "Score a perfect 10 in Triviosis 20 times.", "", "perfect", 20],
    ["gr20", "🎓", "Grand Master", "Score 20 out of 20 in Grand Rounds.", "", "gr20", 1],
    ["allg", "🧭", "True Generalist", "Play every daily game at least once.", "", "allgames", 1],
    ["bull", "🎯", "Bullseye", "Solve Wordemic in one guess. Suspicious, but impressive.", "", "bull", 1],
    ["long", "📏", "Long Haul", "Solve a Wordemic Long.", "", "long", 1],
    ["long10", "🦒", "Long Legs", "Solve ten Wordemic Longs.", "", "long", 10],
    ["cat1", "🐈", "Blanket Biter", "Score 10,000 in Basil + Clover.", "global", "basil", 10000],
    ["cat2", "🛋️", "Bench Legend", "Beat all ten rounds of Basil + Clover.", "global", "basilwon", 1],
    // fun, weird and hard (added Nov 2026)
    ["lunch", "🥪", "Lunch Break Locum", "Finish a puzzle between 12 and 1pm."],
    ["rooster", "🐓", "Rooster Round", "Finish a puzzle between 4 and 6am. Go back to bed."],
    ["fri13", "🖤", "Friday the 13th", "Finish a puzzle on a Friday the 13th."],
    ["xmas", "🎄", "Christmas Shift", "Finish a puzzle on Christmas Day."],
    ["nye", "🎆", "New Year Rounds", "Finish a puzzle on New Year’s Day."],
    ["speedrun", "⚡", "Speed Round", "Finish five different games inside one clock hour."],
    ["time", "⏳", "Time Traveller", "Finish a puzzle that’s more than 30 days old."],
    ["comeback", "🔁", "Comeback Kid", "Lose a game, then win it the very next day."],
    ["overthink", "🤦", "So Close", "Lose a Wordemic on your sixth guess. Painful."],
    ["nine", "🐈‍⬛", "Nine Lives", "Lose nine puzzles. Still here. Respect.", "", "losses", 9],
    ["insom", "🌙", "Chronic Insomniac", "Finish ten puzzles between midnight and 4am.", "", "owl", 10],
    ["clock", "🕰️", "Round the Clock", "Finish puzzles in 12 different hours of the day.", "", "hours", 12],
    ["uni5", "🦄", "Unicorn Rancher", "Find five Zebritis unicorns.", "", "unicorns", 5],
    ["bee10", "🍯", "Beekeeper", "Reach Genius in Morphemia ten times.", "", "genius", 10],
    ["groundhog", "🦫", "Groundhog Day", "Play the same game on 50 different days.", "", "samegame", 50],
    ["perfweek", "💎", "Perfect Week", "Finish every daily game, every day, for seven days straight.", "", "wardrun", 7],
    // practice quizzes (/quizzes/): best scores in localStorage qk-best-<id>
    ["qz1", "📝", "Quiz Taster", "Finish any practice quiz.", "global", "qzdone", 1],
    ["qz5", "📚", "Swot", "Finish five different practice quizzes.", "global", "qzdone", 5],
    ["anat11", "🦴", "Anatomy Buff", "Finish every anatomy quiz.", "global", "anatdone", 17],
    ["perf20", "🎯", "Perfect 20", "Score 20 out of 20 on any practice quiz.", "global", "qzperfect", 1],
    ["ecg20", "💓", "ECG Ace", "Score 20 out of 20 on the ECG quiz.", "global", "ecgperfect", 1],
    ["toxdec", "🧪", "Toxicology December", "Read 20 Toxicology December pearls on the home page.", "global", "toxdec", 20],
    ["pearl30", "💡", "Pearl Diver", "Read the one-minute pearl on 30 different days.", "global", "pearls", 30],
    ["fullbody", "🧍", "Full Body Scan", "Score 20 out of 20 on every anatomy quiz.", "global", "anatperfect", 17],
    // secret badges: shown as ??? until found (b[7] = 1)
    ["sx_night", "🦇", "Pager Goes Off", "Found the hidden Night Shift game.", "global", "", 0, 1],
    ["sx_whisper", "🤫", "Mascot Whisperer", "Heard three mascots’ secrets.", "global", "", 0, 1],
    ["sx_table", "🐾", "Off the Table", "Let Basil knock something off the page.", "global", "", 0, 1],
    ["sx_stamp", "✅", "Clover Approved", "Got Clover’s stamp on a page.", "global", "", 0, 1],
    ["sx_cats", "📋", "Incident Report", "Saw both cats on duty at once.", "global", "", 0, 1],
    ["sx_keys", "⌨️", "Typo Cat", "Let Basil type a Wordemic guess.", "global", "", 0, 1],
    ["sx_konami", "🎮", "Cheat Code", "Typed march for the mascot parade.", "global", "", 0, 1],
    ["sx_codes", "🔐", "Code Breaker", "Found 10 secret codes.", "global", "codes", 10, 1],
    ["sx_codebook", "📖", "Codebook", "Found every secret code.", "global", "codes", 64, 1],
    ["sx_cookie", "🍪", "Cookie Monster", "Found five hidden cookies.", "global", "cookies", 5, 1],
    ["sx_jar", "🫙", "Cookie Jar", "Found 25 hidden cookies.", "global", "cookies", 25, 1],
    ["sx_owl", "🌙", "Graveyard Shift", "Saw the site’s night shift look.", "global", "", 0, 1],
    ["sx_code", "🚨", "Crash Call", "Called a code blue.", "global", "", 0, 1],
    ["sx_scrawl", "✍️", "Illegible", "Switched on doctor’s handwriting.", "global", "", 0, 1],
    ["sx_wait", "😴", "Waiting Room", "Sat so still that Kip fell asleep.", "global", "", 0, 1],
    ["sx_friday", "📠", "Friday Arvo", "Visited at 5 o’clock on a Friday.", "global", "", 0, 1],
    ["sx_console", "🔧", "Under the Hood", "Found the message in the console.", "global", "", 0, 1],
    ["sx_paws", "🐾", "Cat Person", "Called a cat by name.", "global", "", 0, 1],
    ["sx_cab", "🗝️", "Cabinet Keeper", "Opened the Cabinet of Curiosities.", "global", "", 0, 1],
    ["sx_da", "✏️", "Diabolically Clever", "Solved the hidden mini cryptic without peeking.", "global", "", 0, 1],
    ["sx_quiet", "🚨", "You Said It", "Said the Q word. The waiting room heard you.", "global", "", 0, 1],
    ["sx_moon", "🦄", "Moonstruck", "Played Lunicorn under a full moon.", "global", "", 0, 1],
    ["sx_bluemoon", "🔵", "Once in a Blue Moon", "Played the blue moon Lunicorn.", "global", "", 0, 1],
    ["sx_bloodmoon", "🔴", "Blood Moon", "Played the blood moon Lunicorn.", "global", "", 0, 1],
    ["tq10", "☣️", "Antidote Apprentice", "Closed 10 Toxiquest cases.", "global", "toxiq", 10],
    ["tq20", "🧪", "Poison Pro", "Closed 20 Toxiquest cases.", "global", "toxiq", 20],
    ["tq30", "🏆", "Toxicologist", "Closed all 30 Toxiquest cases.", "global", "toxiq", 30]
  ];
  // Daily medals (27 Dec 2026, owner; own section on My stats from 28 Dec 2026). Each day earns the highest
  // medal its count of finished daily-run puzzles reaches. Labs games and give-ups don't count.
  // [puzzles, icon, name, points, hidden until earned]
  var MEDAL_T = [[3, "\ud83e\udd49", "Bronze", 1], [6, "\ud83e\udd48", "Silver", 2], [9, "\ud83e\udd47", "Gold", 3], [12, "\ud83d\udca0", "Platinum", 4],
    [15, "\ud83d\udc8e", "Diamond", 5], [18, "\u2b1b", "Obsidian", 6, 1], [21, "\u2728", "Iridium", 7, 1]];
  window.MW_MEDALS = MEDAL_T;
  function medalOf(n) { var k = -1; for (var i = 0; i < MEDAL_T.length; i++) if (n >= MEDAL_T[i][0]) k = i; return k; }
  var QZ_ANAT = "bones brain cranial-nerves digestive-system head-and-neck heart lower-limb lungs muscles skull upper-limb eye ear dermatomes spine coronary-arteries circle-of-willis".split(" ");
  function myStats(mode) {
    var N = mode === "normie", P = N ? "n-" : "", today = sydToday(), tn = dayNum(today);
    function dstr(n) { return new Date(n * 864e5).toISOString().slice(0, 10); }
    var games = (window.MW_GAMES || []).filter(function (g) { return g.store && (!N || g.normie); });
    var keys = []; try { for (var i = 0; i < localStorage.length; i++) keys.push(localStorage.key(i)); } catch (e) {}
    function J(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }
    var rec = {}, logged = {}, days = {}, dayG = {};
    function hit(d, id) { days[d] = (days[d] || 0) + 1; (dayG[d] = dayG[d] || {})[id] = 1; }
    var log = get(P + "mw-log", []);
    log.forEach(function (x) { logged[x.g + "|" + x.d] = 1; hit(x.at, x.g); });
    var rows = games.map(function (g) {
      var base = g.medStore || g.store, sk = (N ? "n-" : "") + base.stats, dk = (N ? "n-" : "") + base.day, R = rec[g.id] = {};
      keys.forEach(function (k) { if (k && k.indexOf(dk) === 0 && /^\d{4}-\d\d-\d\d$/.test(k.slice(dk.length))) { var v = J(k); if (v && v.done && !v.gaveUp) R[k.slice(dk.length)] = v; } });
      Object.keys(R).forEach(function (d) { if (!base.weekly && !logged[g.id + "|" + d] && d <= today) hit(d, g.id); });
      var s = J(sk) || {}, ds = Object.keys(R), wins = ds.filter(function (d) { return R[d].win; }).length;
      var played = Math.max(s.played || 0, 0), sw = s.wins || 0, cur = s.streak || 0;
      if (!played && ds.length) { played = ds.length; sw = wins; }
      if (s.last && tn - dayNum(s.last) > (base.weekly ? 7 : 1)) cur = 0;
      var dk2 = today; if (base.weekly) { var ws0 = N && g.normie && g.normie.weekStart != null ? g.normie.weekStart : base.weekStart; dk2 = dstr(tn - relBack(tn, ws0)); }
      return { g: g, played: played, wins: sw, pct: played ? Math.round(sw / played * 100) : 0, streak: cur, best: Math.max(s.best || 0, cur), solved: wins, today: !!R[dk2], weekly: !!base.weekly };
    });
    get(P + "mw-days", []).forEach(function (d) { if (!days[d]) days[d] = 1; dayG[d] = dayG[d] || {}; });
    var dl = Object.keys(days).filter(function (d) { return days[d] > 0 && d <= today; }).sort(), best = 0, run = 0, prev = null;
    dl.forEach(function (d) { run = prev !== null && dayNum(d) - prev === 1 ? run + 1 : 1; prev = dayNum(d); if (run > best) best = run; });
    var k = days[today] ? tn : tn - 1, cur = 0; while (days[dstr(k)]) { cur++; k--; }
    var solved = rows.reduce(function (a, r) { return a + r.solved; }, 0);
    var playedToday = rows.filter(function (r) { return r.today; }).length;
    log.forEach(function (x) { if (x.at === today && !rows.some(function (r) { return r.g.id === x.g && r.today; })) { rows.forEach(function (r) { if (r.g.id === x.g) r.today = true; }); playedToday++; } });
    function any(id, f) { var R = rec[id] || {}; return Object.keys(R).some(function (d) { return f(R[d], d); }); }
    var daily = rows.filter(function (r) { return !r.weekly && r.g.live; }).map(function (r) { return r.g.id; });
    var dfrom = {}; rows.forEach(function (r) { if (r.g.from) dfrom[r.g.id] = r.g.from; }); // newer games only count from their launch day
    var EINS = (N ? window.MW_EINSTEIN_N : window.MW_EINSTEIN) || {};
    var zg = (window.MW_GAMES || []).filter(function (g) { return g.id === "zebritis"; })[0], zfrom = (zg && zg.special && zg.special.from) || "2026-10-28";
    var arch = {}; log.forEach(function (x) { var gg = rows.filter(function (r) { return r.g.id === x.g; })[0]; if (gg && !gg.weekly && x.d !== x.at) arch[x.at] = (arch[x.at] || 0) + 1; });
    var mdays = {}, ndays = {};
    function addAll(o, p) { get(p + "mw-days", []).forEach(function (d) { o[d] = 1; }); get(p + "mw-log", []).forEach(function (x) { o[x.at] = 1; }); }
    addAll(mdays, ""); addAll(ndays, "n-");
    var nAny = keys.some(function (q) { return /^n-[a-z]+-(day|week)-\d/.test(q || "") && /"done":true/.test(localStorage.getItem(q) || ""); }) || Object.keys(ndays).length > 0;
    var T = {
      first: solved >= 1,
      hattrick: Object.keys(dayG).some(function (d) { return Object.keys(dayG[d]).length >= 3; }),
      fullward: !!get(P + "mw-wrc", "") || (daily.length > 0 && Object.keys(dayG).some(function (d) { return daily.every(function (id) { return (dfrom[id] && d < dfrom[id]) || (rec[id] && rec[id][d]); }); })),
      week: best >= 7, month: best >= 30, century: solved >= 100,
      einstein: get(P + "mw-einstein", []).length > 0 || Object.keys(EINS).some(function (id) { return (EINS[id] || []).some(function (d) { return rec[id] && rec[id][d] && rec[id][d].win; }); }),
      unicorn: any("zebritis", function (v) { return v.uni; }),
      superzeb: any("zebritis", function (v, d) { return (v.picks && v.picks.length >= 5) || (d >= zfrom && new Date(dayNum(d) * 864e5).getUTCDay() === 3); }),
      sunday: any("grandrounds", function (v) { return (v.sa || 0) >= 18; }),
      cryptic: any("cryptogenic", function (v) { return (v.hints || 0) < 20; }),
      clean: any("comorbix", function (v) { return v.win && !v.mistakes; }),
      hole: any("wordemic", function (v) { return v.win && (v.guesses || []).length <= 2; }),
      firstclue: any("dx", function (v) { return v.win && v.revealed === 1; }),
      panel: any("panelysis", function (v) { return v.win && (v.picks || []).length === 1; }),
      rhythm: any("arrhythmix", function (v) { return v.win && (v.picks || []).length === 1; }),
      queen: any("morphemia", function (v) { return v.win || (v.rank || 0) >= 6; }),
      maxbee: any("morphemia", function (v, d) { return (v.win || (v.rank || 0) >= 6) && d >= "2026-11-16" && new Date(dayNum(d) * 864e5).getUTCDay() === 1; }),
      knowall: any("triviosis", function (v) { return v.score === 10; }),
      speed: any("gridectomy", function (v) { return v.win && (v.t || 999) < 60 && !v.reveals; }),
      chain: any("linkase", function (v) { return v.win && !v.mistakes; }),
      mend: any("suturix", function (v) { return v.win && !v.hints; }),
      balance: any("sudokrine", function (v, d) { return v.win && !v.hints && (v.d === "Genius" || v.d === "Einstein" || new Date(dayNum(d) * 864e5).getUTCDay() === 0 || ((EINS.sudokrine || []).indexOf(d) >= 0)); }),
      archive: Object.keys(arch).some(function (d) { return arch[d] >= 5; }),
      owl: log.some(function (x) { return x.h >= 0 && x.h < 4; }),
      tourist: nAny,
      both: Object.keys(mdays).some(function (d) { return ndays[d]; }),
      lunch: log.some(function (x) { return x.h === 12; }),
      rooster: log.some(function (x) { return x.h >= 4 && x.h < 6; }),
      fri13: Object.keys(days).some(function (d) { return d.slice(8) === "13" && new Date(dayNum(d) * 864e5).getUTCDay() === 5; }),
      xmas: Object.keys(days).some(function (d) { return d.slice(5) === "12-25"; }),
      nye: Object.keys(days).some(function (d) { return d.slice(5) === "01-01"; }),
      speedrun: (function () { var b = {}; log.forEach(function (x) { var k = x.at + "|" + x.h; (b[k] = b[k] || {})[x.g] = 1; }); return Object.keys(b).some(function (k) { return Object.keys(b[k]).length >= 5; }); })(),
      time: log.some(function (x) { return /^\d{4}-/.test(x.d || "") && dayNum(x.at) - dayNum(x.d) > 30; }),
      comeback: Object.keys(rec).some(function (id) { var R = rec[id]; return Object.keys(R).some(function (d) { var nx = R[dstr(dayNum(d) + 1)]; return !R[d].win && nx && nx.win; }); }),
      overthink: any("wordemic", function (v) { return !v.win && (v.guesses || []).length === 6; }),
      sx_night: !!get("mw-secret-nightshift", 0), sx_whisper: !!get("mw-secret-whisper", 0), sx_table: !!get("mw-secret-offtable", 0), sx_stamp: !!get("mw-secret-stamp", 0), sx_cats: !!get("mw-secret-cats", 0), sx_keys: !!get("mw-secret-keys", 0),
      sx_konami: !!get("mw-secret-konami", 0), sx_owl: !!get("mw-secret-nightmode", 0),
      sx_code: !!get("mw-secret-code", 0), sx_scrawl: !!get("mw-secret-scrawl", 0), sx_wait: !!get("mw-secret-wait", 0),
      sx_friday: !!get("mw-secret-friday", 0), sx_console: !!get("mw-secret-console", 0), sx_paws: !!get("mw-secret-paws", 0), sx_da: !!get("mw-secret-da", 0), sx_cab: !!get("mw-secret-cabinet", 0),
      sx_quiet: !!get("mw-secret-quiet", 0), sx_moon: !!get("mw-secret-lunicorn", 0), sx_bluemoon: !!get("mw-secret-lunicorn-blue", 0), sx_bloodmoon: !!get("mw-secret-lunicorn-blood", 0)
    };
    function cnt(id, f) { var R = rec[id] || {}; return Object.keys(R).filter(function (d) { return f(R[d], d); }).length; }
    var einN = get(P + "mw-einstein", []).length; Object.keys(EINS).forEach(function (id) { (EINS[id] || []).forEach(function (d) { if (rec[id] && rec[id][d] && rec[id][d].win) einN++; }); });
    var wardN = daily.length ? Object.keys(dayG).filter(function (d) { return daily.every(function (id) { return (dfrom[id] && d < dfrom[id]) || (rec[id] && rec[id][d]); }); }).length : 0;
    // Puzzles finished per day for the medals: the daily run only (Labs and unknown games out). Weeklies count:
    // Cryptoplexy on a Saturday is a puzzle you finished that day.
    var perDay = {}, knownG = {};
    games.forEach(function (g) { if (g.live) knownG[g.id] = 1; });
    Object.keys(dayG).forEach(function (d) { if (d > today) return; var n = Object.keys(dayG[d]).filter(function (id) { return !LAB_G[id] && knownG[id]; }).length; if (n) perDay[d] = n; });
    var tally = MEDAL_T.map(function () { return 0; }), mpts = 0;
    Object.keys(perDay).forEach(function (d) { var k = medalOf(perDay[d]); if (k >= 0) { tally[k]++; mpts += MEDAL_T[k][3]; } });
    var tN = perDay[today] || 0, tK = medalOf(tN), nxt = MEDAL_T[tK + 1];
    // 28 Dec 2026 (owner): never name a hidden tier (MEDAL_T[4] = 1) before it has been earned.
    // "2 more for Obsidian" gave the game away, so the nudge stops at the last open tier.
    if (nxt && nxt[4] && !tally[tK + 1]) nxt = null;
    var medals = { perDay: perDay, tally: tally, points: mpts, today: { n: tN, k: tK, next: nxt ? { name: nxt[2], icon: nxt[1], need: nxt[0] - tN } : null } };
    var od = get("mw-organdrop-stats", {}) || {}; // Organ Drop: { games, lines (most in one game), quad (four-line clears), best, daily (scored dailies finished) }
    var M = {
      // Daily goal ladder. The most puzzles finished in one day, counting the daily
      // run only: Labs sits outside the daily run and outside the streak, so it is
      // outside this too. Best-ever rather than today's count, or every badge would
      // un-earn itself overnight.
      goal: (function () { var b = 0; Object.keys(perDay).forEach(function (d) { if (perDay[d] > b) b = perDay[d]; }); return b; })(),
      streak: Math.max(best, cur), solved: solved, days: dl.length, einstein: einN, fullward: Math.max(wardN, get(P + "mw-wrc", "") ? 1 : 0),
      perfect: cnt("triviosis", function (v) { return v.score === 10; }),
      gr20: cnt("grandrounds", function (v) { return (v.sa || 0) >= 20; }),
      allgames: daily.length && daily.every(function (id) { return rows.some(function (r) { return r.g.id === id && r.played; }); }) ? 1 : 0,
      bull: cnt("wordemic", function (v) { return v.win && (v.guesses || []).length === 1; }),
      long: cnt("wordemic-long", function (v) { return v.win; }) + cnt("wordemic", function (v) { return v.win && ((v.guesses || [])[0] || "").length >= 7; }),
      basil: get("mw-basil-best2", 0) || 0, basilwon: get("mw-basil-won", 0) ? 1 : 0,
      losses: Object.keys(rec).reduce(function (a, id) { var R = rec[id]; return a + Object.keys(R).filter(function (d) { return R[d].done && R[d].win === false; }).length; }, 0),
      owl: log.filter(function (x) { return x.h >= 0 && x.h < 4; }).length,
      hours: (function () { var h = {}; log.forEach(function (x) { if (x.h != null) h[x.h] = 1; }); return Object.keys(h).length; })(),
      unicorns: cnt("zebritis", function (v) { return v.uni; }),
      genius: cnt("morphemia", function (v) { return v.win || (v.rank || 0) >= 6; }),
      samegame: Object.keys(rec).reduce(function (a, id) { return Math.max(a, Object.keys(rec[id]).length); }, 0),
      wardrun: (function () { if (!daily.length) return 0; var ok = Object.keys(dayG).filter(function (d) { return daily.every(function (id) { return (dfrom[id] && d < dfrom[id]) || (rec[id] && rec[id][d]); }); }).map(dayNum).sort(function (a, b) { return a - b; }); var b = 0, r = 0, p = null; ok.forEach(function (n) { r = p !== null && n - p === 1 ? r + 1 : 1; p = n; if (r > b) b = r; }); return b; })(),
      cookies: (get("mw-cookies", []) || []).length,
      codes: (get("mw-codes", []) || []).length,
      toxdec: (get("mw-toxdec", []) || []).length,
      toxiq: (function () { var t = get("mw-toxiquest", {}) || {}; return Object.keys(t).filter(function (k) { return t[k] > 0; }).length; })(),
      pearls: (get("mw-pearls", []) || []).length,
      qzdone: keys.filter(function (k) { return /^qk-best-/.test(k); }).length,
      anatdone: QZ_ANAT.filter(function (q) { return get("qk-best-anat-" + q, null) != null; }).length,
      qzperfect: keys.filter(function (k) { return /^qk-best-/.test(k) && +get(k, 0) >= 20; }).length,
      ecgperfect: +get("qk-best-ecg", 0) >= 20 ? 1 : 0,
      anatperfect: QZ_ANAT.filter(function (q) { return +get("qk-best-anat-" + q, 0) >= 20; }).length,
      odgames: od.games || 0, odlines: od.lines || 0, odquad: od.quad || 0, odbest: od.best || 0, oddaily: od.daily || 0
    };
    var NORMIE_BADGE = { od1: ["\ud83d\udc1a", "Dipped a Toe"], od2: ["\u2693", "Deckhand"], od3: ["\ud83c\udf0a", "Tidal Wave"], od4: ["\ud83d\udc0b", "Deep-Sea Legend"], od5: ["\ud83e\udded", "Daily Voyage"] };
    var badges = BADGE_DEFS.filter(function (b) { return !(b[4] === "medical" && N); }).map(function (b) {
      var got = b[5] ? (M[b[5]] || 0) >= b[6] : !!T[b[0]], prog = b[5] && !got && b[6] > 1 ? Math.min(M[b[5]] || 0, b[6]).toLocaleString("en-AU") + " of " + b[6].toLocaleString("en-AU") : "";
      var nb = N && NORMIE_BADGE[b[0]];
      if (b[7] && !got) return { id: b[0], icon: "\u2754", name: "???", how: "A secret. Keep poking around.", global: true, got: false, prog: "", metric: "", secret: true };
      return { id: b[0], icon: nb ? nb[0] : b[1], name: nb ? nb[1] : b[2], how: b[3], global: b[4] === "global", got: got, prog: prog, metric: b[5] || "" };
    });
    var nextShown = {}; badges.forEach(function (b) { if (!b.metric || b.got) return; if (nextShown[b.metric]) b.later = true; else nextShown[b.metric] = 1; }); // only the next tier of each ladder shows
    return { mode: N ? "normie" : "medical", rows: rows, days: days, solved: solved, cur: cur, best: Math.max(best, cur), today: playedToday, badges: badges, medals: medals };
  }
  window.MW_myStats = myStats;
  function seenKey(b, mode) { return (b.global || mode !== "normie" ? "" : "n-") + "mw-badges-seen"; }
  function markSeen(st) { st.badges.forEach(function (b) { if (!b.got) return; var k = seenKey(b, st.mode), s = get(k, []); if (s.indexOf(b.id) < 0) { s.push(b.id); set(k, s); } }); }
  window.MW_markBadges = markSeen;
  function badgeToast(list) {
    if (!list.length) return;
    if (busy || Q.length) { setTimeout(function () { badgeToast(list); }, 700); return; }
    var old = document.getElementById("mw-btoast"); if (old) old.remove();
    var txt = list.length === 1 ? "Badge unlocked: <b>" + esc2(list[0].name) + "</b>" : list.length + " badges unlocked: <b>" + list.slice(0, 2).map(function (b) { return esc2(b.name); }).join("</b>, <b>") + "</b>" + (list.length > 2 ? " and more" : "");
    var t = el('<div class="mw-btoast" id="mw-btoast" role="status" aria-live="polite"><a href="/me/"><span class="bt-ic" aria-hidden="true">' + (list.length === 1 ? list[0].icon : "🏅") + '</span><span>🏅 ' + txt + '<small>See your badges ›</small></span></a><button type="button" class="nl-x" aria-label="Dismiss">✕</button></div>');
    t.querySelector("button").onclick = function () { t.remove(); };
    document.body.appendChild(t);
    track("badge/" + list[0].id, "Badge " + list[0].name);
    setTimeout(function () { if (t.parentNode) { t.classList.add("out"); setTimeout(function () { t.remove(); }, 300); } }, 7000);
  }
  function checkBadges() {
    try {
      var st = myStats(MODE), fresh = st.badges.filter(function (b) { return b.got && get(seenKey(b, st.mode), []).indexOf(b.id) < 0; });
      markSeen(st); /* badge popup removed by request */
    } catch (e) {}
  }
  window.MW_checkBadges = checkBadges;

  // ---------- site leaderboard (28 Dec 2026, owner) ----------
  // Opt-in: nothing is sent until the player picks a name on My stats (mw-lb-name). pall = all-time medal points
  // (r = puzzles solved); pdaily = puzzles finished today (r = medal points today). A random browser ID keeps one row each.
  var LB_URL = "https://mw-presence.onrender.com";
  function lbId() { var id = get("mw-lb-id", ""); if (!/^[a-z0-9]{12,16}$/.test(id || "")) { id = ""; for (var i = 0; i < 14; i++) id += "abcdefghijklmnopqrstuvwxyz0123456789".charAt(Math.floor(Math.random() * 36)); set("mw-lb-id", id); } return id; }
  function lbSync(force) {
    var name = get("mw-lb-name", ""); if (!name) return Promise.resolve(null);
    var last = get("mw-lb-sent", 0) || 0, wait = 4 * 60 * 1000 - (Date.now() - last);
    if (!force && wait > 0) { if (!lbSync.t) lbSync.t = setTimeout(function () { lbSync.t = null; lbSync(false); }, wait + 500); return Promise.resolve(null); } // throttled: send once the window passes
    set("mw-lb-sent", Date.now());
    var st; try { st = myStats("medical"); } catch (e) { return Promise.resolve(null); }
    var m = st.medals, id = lbId(), posts = [];
    function post(b, sc, r) { return fetch(LB_URL + "/score?b=" + b + "&id=" + id + "&n=" + encodeURIComponent(name) + "&s=" + sc + "&r=" + r, { method: "POST", mode: "cors" }).then(function (x) { return x.json(); }).catch(function () { return null; }); }
    if (m.points > 0) posts.push(post("pall", m.points, st.solved));
    if (m.today.n > 0) posts.push(post("pdaily", m.today.n, m.today.k >= 0 ? MEDAL_T[m.today.k][3] : 0));
    return Promise.all(posts);
  }
  window.MW_lb = { url: LB_URL, id: lbId, sync: lbSync };

  // ---------- Zebra Mail nudge after finishing a game ----------
  function nlPrompt() {
    if (get("mw-nl-sub", 0) || document.getElementById("nl-after") || document.getElementById("newsletter")) return;
    var snooze = get("mw-nl-snooze", 0); if (snooze && Date.now() < snooze) return;
    var box = document.getElementById("game"); if (!box) return;
    var card = el(NL_HTML.replace('id="newsletter"', 'id="nl-after"').replace(/nl-email/g, "nl-email2").replace("<b>Get Zebra Mail \ud83e\udd93</b>", "<b>Enjoyed that? Get Zebra Mail \ud83e\udd93</b>").replace('<section class="nl"', '<section class="nl nl-after"'));
    var x = el('<button type="button" class="nl-x" aria-label="Not now">\u2715</button>');
    x.onclick = function () { set("mw-nl-snooze", Date.now() + 14 * 864e5); card.remove(); };
    card.insertBefore(x, card.firstChild);
    var strip = box.querySelector(".mwx"); if (strip) strip.parentNode.insertBefore(card, strip); else box.appendChild(card);
  }


  // ---------- sassy reply to swearing (no penalty) ----------
  window.MW_swear = function (raw) {
    var t = String(raw || "").toLowerCase().replace(/[^a-z ]+/g, " ").replace(/\s+/g, " ").trim(); if (!t) return "";
    var strong = /(^| )(fuck|motherf|shit|bullshit|cunt|wank|bollock|arsehole|asshole|dickhead|bellend|twat)/, weak = /^(piss|pissed|crap|arse|ass|damn|dammit|bloody|bugger|cock|dick|prick|tits|boobs|slut|whore|bitch|bastard|tosser|shite|feck|frig|frigging|wtf|omfg|stfu)$/;
    if (!strong.test(t) && !weak.test(t)) return "";
    var N = window.MW_mode && MW_mode() === "normie";
    var L = N ? ["Language! Someone’s nan plays this.", "Bold. Wrong, but bold.", "Swearing reduces pain. Not your score.", "It’s a word. Just not here.", "Rude. And not on the list.", "Save it for the traffic.", "We’ll pretend we didn’t see that.", "Feel better? Now try a real guess."]
      : ["Language! This is a medical facility.", "Wash your mouth out with chlorhexidine.", "Swearing raises pain tolerance. Not your score.", "Noted in your file under ‘behaviour’.", "The nurses heard that.", "Save it for the car park.", "Ah, the 3am night-shift vocabulary.", "Mouth like a surgeon. Score like a student.", "That’s not a diagnosis. That’s a mood."];
    try { if (window.goatcounter && goatcounter.count) {} } catch (e) {}
    return L[Math.floor(Math.random() * L.length)] + " (No guess used.)";
  };
  // ---------- challenge a friend (24 Nov 2026): Dxtective, Wordemic, Glimpsis ----------
  // After a win, "Challenge a friend" shares /<game>/?date=D&vs=N (N = clues, guesses or tries). A friend who opens it
  // sees "Your friend did it in N. Beat it?" above the game, and the head-to-head when they finish. Lower N is better.
  var CHAL = {
    dx: function (s) { return s.win ? s.revealed : 0; },
    wordemic: function (s) { return s.win ? (s.guesses || []).length : 0; },
    glimpsis: function (s) { return s.win ? (s.picks || []).length : 0; }
  };
  function chalUnit(id, n) { return id === "dx" ? "on clue " + n : id === "wordemic" ? "in " + n + " guess" + (n === 1 ? "" : "es") : "in " + n + " tr" + (n === 1 ? "y" : "ies"); }
  function chalDay() { var d = new URLSearchParams(location.search).get("date"); return /^\d{4}-\d\d-\d\d$/.test(d || "") ? d : sydToday(); }
  function chalState() { var g = window.MW_curGame; if (!g || !CHAL[g.id] || !g.store) return null; var st = get(g.store.day + chalDay(), null); return st && st.done ? st : null; }
  function chalVs() { var v = parseInt(new URLSearchParams(location.search).get("vs"), 10); return v > 0 && v < 20 ? v : 0; }
  function chalBanner() { // incoming challenge: a line above the game, updated with the result once finished
    var g = window.MW_curGame, vs = chalVs(); if (!g || !CHAL[g.id] || !vs) return;
    var b = document.getElementById("mw-chal"), main = document.querySelector("main"); if (!main) return;
    if (!b) { b = document.createElement("p"); b.id = "mw-chal"; b.className = "mw-chal"; main.insertBefore(b, main.firstChild); }
    var st = chalState(), me = st ? CHAL[g.id](st) : 0, txt;
    if (!st) txt = "\ud83c\udfaf A friend solved this " + g.name + " " + chalUnit(g.id, vs) + ". Can you beat it?";
    else if (!me) txt = "\ud83c\udfaf Your friend wins this one (" + chalUnit(g.id, vs) + "). Rematch tomorrow?";
    else txt = me < vs ? "\ud83c\udfc6 You beat your friend: " + me + " vs " + vs + "." : me === vs ? "\ud83e\udd1d Dead heat: " + me + " each." : "\ud83c\udfaf Your friend edges it: " + vs + " vs your " + me + ".";
    if (b.textContent !== txt) b.textContent = txt;
  }
  function chalButton(row) {
    var g = window.MW_curGame, st = chalState(); if (!g || !st || row.querySelector(".mw-chalbtn")) return;
    var n = CHAL[g.id](st); if (!n) return;
    var cb = document.createElement("button"); cb.type = "button"; cb.className = "btn mw-chalbtn"; cb.textContent = "\ud83c\udfaf Challenge a friend";
    cb.onclick = function () {
      var url = "https://maladywise.com/" + String(g.path).replace(/^\/|\/$/g, "") + "/?date=" + chalDay() + "&vs=" + n + (NORMIE ? "&mode=normie" : "");
      var txt = "I solved today\u2019s " + g.name + " " + chalUnit(g.id, n) + ". Can you beat it? \ud83c\udfaf";
      try { track("challenge/" + g.id, "Challenge sent " + g.name); } catch (e) {}
      if (navigator.share) { navigator.share({ text: txt, url: url }).catch(function () {}); return; }
      try { navigator.clipboard.writeText(txt + " " + url).then(function () { cb.textContent = "Link copied. Send it!"; }); } catch (e) { prompt("Copy this link", url); }
    };
    row.appendChild(cb);
  }
  // ---------- native share button next to every "Copy result" ----------
  function addShare(root) {
    Array.prototype.forEach.call((root || document).querySelectorAll('button[id$="-copy"]:not([data-mws])'), function (b) {
      b.setAttribute("data-mws", "1");
      if (!b.parentNode.classList.contains("mw-sharerow")) { var row = document.createElement("div"); row.className = "mw-sharerow"; b.parentNode.insertBefore(row, b); row.appendChild(b); }
      var pfx = b.id.slice(0, -5), pre = document.getElementById(pfx + "-share") || document.getElementById(pfx + "-sharetext");
      if (pre && window.HTMLCanvasElement && window.Blob) {
        var canPic = false; try { canPic = !!(navigator.canShare && navigator.canShare({ files: [new File([""], "a.png", { type: "image/png" })] })); } catch (e) {}
        // 20 Dec 2026 (owner): four buttons was too many on a phone. Where the device can share a
        // file, the main Share button sends the picture with the text, so there is no second button.
        b.setAttribute("data-mwcanpic", canPic ? "1" : "0");
        if (!canPic) {
        var pb = document.createElement("button"); pb.type = "button"; pb.className = b.className.replace(/\bsolid\b/, "") + " mw-pic"; pb.textContent = "Save picture";
        pb.onclick = function () { picShare(pre, pb); try { localStorage.setItem("mw-picnudge", "done"); } catch (e) {} var nn = document.querySelector(".mw-picnudge"); if (nn) nn.remove(); };
        b.parentNode.appendChild(pb);
        // one gentle nudge, on the player's 3rd finished game (and again on the 10th if they still haven't tried it)
        var nudge = function () { try {
          var seen = +(localStorage.getItem("mw-results-n") || 0) + 1, nd = localStorage.getItem("mw-picnudge");
          localStorage.setItem("mw-results-n", String(seen));
          if (nd !== "done" && (seen === 3 || seen === 10)) {
            var nu = document.createElement("p"); nu.className = "mw-picnudge"; nu.innerHTML = "📸 <b>Nice run.</b> Share it as a picture: it looks great on X, Instagram and the group chat.";
            b.parentNode.parentNode.insertBefore(nu, b.parentNode); pb.classList.add("mw-pic-hi");
          }
        } catch (e) {} };
        // count a finished game only when its share buttons are actually on screen (some games build the result panel early, hidden)
        if (window.IntersectionObserver) { var io = new IntersectionObserver(function (en) { if (en.some(function (x) { return x.isIntersecting; })) { io.disconnect(); nudge(); } }); io.observe(pb); }
        }
      }
      if (pre) { // one-tap "Post on X": opens X with the result text ready (works without the native share sheet)
        var xb = document.createElement("a"); xb.className = b.className.replace(/\bsolid\b/, "") + " mw-xpost"; xb.target = "_blank"; xb.rel = "noopener"; xb.textContent = "Post on \ud835\udd4f";
        xb.onclick = function () {
          var txt = pre.textContent.replace(/\s*(?:https?:\/\/)?(?:www\.)?maladywise\.com(\/\S*)?\s*$/, "").trim();
          xb.href = "https://x.com/intent/post?text=" + encodeURIComponent(txt + "\n\n@MaladyWise") + "&url=" + encodeURIComponent(shareURL());
          try { track("xpost/" + shareGame(), "Post on X " + shareGame()); } catch (e) {}
        };
        b.parentNode.appendChild(xb); xb.href = "https://x.com/intent/post"; xb.addEventListener("focus", xb.onclick); xb.addEventListener("mouseenter", xb.onclick);
      }
      try { chalButton(b.parentNode); chalBanner(); } catch (e) {}
      if (!pre || !navigator.share) { if (/^Copy/.test(b.textContent)) b.textContent = "Share result"; return; }
      var sb = document.createElement("button"); sb.type = "button"; sb.className = b.className + " mw-share"; sb.textContent = "Share"; b.hidden = true;
      sb.onclick = function () {
        if (b.getAttribute("data-mwcanpic") === "1") { picShare(pre, sb); return; }
        navigator.share({ text: pre.textContent.replace(/\s*(?:https?:\/\/)?(?:www\.)?maladywise\.com(\/\S*)?\s*$/, ""), url: shareURL() }).catch(function () {});
      };
      b.parentNode.insertBefore(sb, b.nextSibling);
    });
  }

  // ---------- picture share: draw the result ticket as a 1080x1350 PNG (fits X and Instagram), then share or save it ----------
  function picShare(pre, btn) {
    var tk = pre.previousElementSibling && pre.previousElementSibling._d ? pre.previousElementSibling : null;
    var d = tk ? tk._d : { title: document.title.split("|")[0].trim(), pill: "", big: "", ems: [], lines: pre.textContent.split("\n").slice(0, 6), acc: "#4A3480", url: "" };
    var old = btn.textContent; btn.textContent = "Making picture…"; btn.disabled = true;
    var fontsOk = document.fonts && document.fonts.load ? Promise.all([document.fonts.load("700 80px Lora"), document.fonts.load("600 40px Poppins")]).catch(function () {}) : Promise.resolve();
    fontsOk.then(function () {
      var W = 1080, H = 1350, c = document.createElement("canvas"); c.width = W; c.height = H; var x = c.getContext("2d");
      var acc = d.acc || "#4A3480", ink = "#2B2340", mut = "#6B6280", EM = '"Apple Color Emoji","Segoe UI Emoji","Noto Color Emoji",sans-serif';
      x.fillStyle = "#F4EFE6"; x.fillRect(0, 0, W, H);
      x.fillStyle = acc; x.globalAlpha = .12; x.beginPath(); x.arc(W - 60, 110, 260, 0, Math.PI * 2); x.fill(); x.beginPath(); x.arc(80, H - 80, 200, 0, Math.PI * 2); x.fill(); x.globalAlpha = 1;
      function rr(X, Y, w, h, r) { x.beginPath(); x.moveTo(X + r, Y); x.arcTo(X + w, Y, X + w, Y + h, r); x.arcTo(X + w, Y + h, X, Y + h, r); x.arcTo(X, Y + h, X, Y, r); x.arcTo(X, Y, X + w, Y, r); x.closePath(); }
      x.shadowColor = "rgba(43,35,64,.18)"; x.shadowBlur = 40; x.shadowOffsetY = 12; x.fillStyle = "#FFFFFF"; rr(70, 150, W - 140, H - 300, 44); x.fill(); x.shadowColor = "transparent";
      x.save(); rr(70, 150, W - 140, H - 300, 44); x.clip(); x.fillStyle = acc; x.fillRect(70, 150, W - 140, 22); x.restore();
      x.textAlign = "center"; x.fillStyle = mut; x.font = "600 30px Poppins,system-ui,sans-serif"; x.fillText("M A L A D Y   W I S E", W / 2, 105);
      function fit(t, f, max) { var s = f; x.font = s; while (x.measureText(t).width > max && /\d+px/.test(s)) { s = s.replace(/(\d+)px/, function (m, n) { return (n - 2) + "px"; }); x.font = s; } }
      // lay out title, theme pill, emoji rows and text lines as one block, centred in the card
      var items = [{ k: "t", t: d.title, f: "700 88px Lora,Georgia,serif", h: 100 }];
      // 20 Dec 2026 (owner): a one-line result left the middle of the card empty. The game's own
      // one-liner fills it and tells a stranger what the game actually is.
      var gk = window.MW_curGame && (window.MW_curGame.kind || window.MW_curGame.line);
      if (gk) items.push({ k: "s", t: gk, f: "500 36px Poppins,system-ui,sans-serif", h: 58 });
      if (d.pill) items.push({ k: "p", t: d.pill, f: "600 34px Poppins,system-ui,sans-serif", h: 90 });
      var ems = (d.big ? [d.big] : []).concat(d.ems || []), body = (d.lines || []).slice(0, 4);
      var es = ems.length <= 2 ? 120 : ems.length <= 4 ? 96 : Math.max(48, Math.floor(560 / ems.length) - 8);
      if (ems.length) items.push({ k: "gap", h: 30 });
      ems.forEach(function (ln) { items.push({ k: "e", t: ln, f: es + "px " + EM, h: es + 18 }); });
      if (body.length) items.push({ k: "gap", h: 26 });
      // A card showing only red squares sells failure. Give a losing result a line that invites
      // the reader in instead (20 Dec 2026, owner).
      var lost = /stumped|no luck|beaten|unsolved|better luck|out of (?:clues|guesses|lives)/i.test(body.join(" "));
      body.forEach(function (ln, i) { items.push({ k: "b", t: ln, f: i ? "500 36px Poppins,system-ui,sans-serif" : "700 50px Poppins,system-ui,sans-serif", h: i ? 56 : 70 }); });
      if (lost) items.push({ k: "s", t: "A new one every day at midnight.", f: "500 34px Poppins,system-ui,sans-serif", h: 62 });
      var tot = items.reduce(function (a, it) { return a + it.h; }, 0), top = 172, bot = H - 330;
      // 20 Dec 2026 (owner): a short result centred in this space left a lot of white above the
      // title, because the mascot already fills the lower right. Cap the top offset so the block
      // sits high and the mascot does the work underneath. Tall blocks are unaffected.
      var y = top + Math.min(90, Math.max(30, (bot - top - tot) / 2));
      items.forEach(function (it) {
        if (it.k === "gap") { y += it.h; return; }
        y += it.h; var base = y - (it.k === "p" ? 26 : it.k === "e" ? 14 : 18);
        fit(it.t, it.f, W - 240);
        if (it.k === "p") { var pw = x.measureText(it.t).width + 60; x.fillStyle = acc; x.globalAlpha = .14; rr(W / 2 - pw / 2, base - 44, pw, 62, 31); x.fill(); x.globalAlpha = 1; x.fillStyle = acc; }
        else if (it.k === "s") x.fillStyle = mut;
        else x.fillStyle = ink;
        x.fillText(it.t, W / 2, base);
      });
      // 20 Dec 2026 (owner): today's solve rate, printed in the empty band to the left of the
      // mascot. Only when the result block has finished high enough to leave room, so a tall
      // card is never overlapped, and only for the game actually on screen.
      var crp = window.MW_crowd, crg = window.MW_curGame;
      if (crp && crg && crp.g === crg.id && typeof crp.pct === "number" && y < 900) {
        var rx = 110, ry = 985, rw = 430;
        x.textAlign = "left";
        x.fillStyle = ink; x.font = "700 44px Poppins,system-ui,sans-serif"; x.fillText(crp.pct + "%", rx, ry);
        var pw2 = x.measureText(crp.pct + "%").width;
        x.fillStyle = mut; x.font = "500 30px Poppins,system-ui,sans-serif"; x.fillText("solved it today", rx + pw2 + 14, ry);
        x.fillStyle = acc; x.globalAlpha = .18; rr(rx, ry + 22, rw, 12, 6); x.fill(); x.globalAlpha = 1;
        x.fillStyle = acc; rr(rx, ry + 22, Math.max(12, Math.round(rw * crp.pct / 100)), 12, 6); x.fill();
        x.textAlign = "center";
      }
      var path = (d.url || shareURL()).replace(/^https?:\/\//, "").replace(/\?.*$/, "").replace(/\/$/, ""), cta = "Play free: " + path;
      fit(cta, "600 36px Poppins,system-ui,sans-serif", 640); var cw = Math.min(W - 200, x.measureText(cta).width + 90);
      x.fillStyle = acc; rr(W / 2 - cw / 2, H - 300, cw, 80, 40); x.fill(); x.fillStyle = "#FFFFFF"; x.fillText(cta, W / 2, H - 247);
      x.fillStyle = mut; x.font = "500 26px Poppins,system-ui,sans-serif"; x.fillText("Free daily medical puzzles", W / 2, H - 60);
      var gm = window.MW_curGame, mid = gm && gm.id, mi = new Image(), done1 = false;
      function finish() { if (done1) return; done1 = true; c.toBlob(after, "image/png"); }
      if (mid) { mi.onload = function () { try { x.drawImage(mi, W - 300, H - 525, 210, 210); } catch (e) {} finish(); }; mi.onerror = finish; mi.src = (NORMIE && gm.normieMascot ? "/assets/mascots/normie/" : "/assets/mascots/") + mid + ".svg"; setTimeout(finish, 2500); } else finish();
      function after(blob) {
        btn.textContent = old; btn.disabled = false; if (!blob) return;
        var g = window.MW_curGame, name = ((g && g.id) || "malady-wise") + "-result.png", file = null;
        try { file = new File([blob], name, { type: "image/png" }); } catch (e) {}
        var text = pre.textContent.replace(/\s*(?:https?:\/\/)?(?:www\.)?maladywise\.com(\/\S*)?\s*$/, "");
        if (file && navigator.canShare && navigator.canShare({ files: [file] })) { navigator.share({ files: [file], text: text + "\n" + shareURL() }).catch(function () {}); track("sharepic/" + shareGame(), "Share picture " + shareGame()); return; }
        var a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000);
        btn.textContent = "Saved ✓"; setTimeout(function () { btn.textContent = old; }, 2000); track("sharepic/" + shareGame(), "Save picture " + shareGame());
      }
    });
  }
  // ---------- share "ticket" card built from each game's share text ----------
  function ticketify() {
    Array.prototype.forEach.call(document.querySelectorAll('pre[id$="-share"]:not([data-tk]),pre[id$="-sharetext"]:not([data-tk])'), function (pre) {
      pre.setAttribute("data-tk", "1");
      var fx = fixShare(pre.textContent); if (fx !== pre.textContent) pre.textContent = fx;
      var lines = pre.textContent.replace(/\s+$/, "").split("\n"), url = "";
      if (/maladywise\.com(\/\S*)?\s*$/i.test(lines[lines.length - 1])) { url = lines.pop(); }
      var head = lines.shift() || "", parts = head.split(" \u00b7 "), title = parts.shift(), pill = parts.join(" \u00b7 ");
      var tm = title.match(/^(.*?#\d+(?: \(archive\))?)\s*(.*)$/); var big0 = ""; if (tm) { title = tm[1]; big0 = tm[2]; }
      var sc0 = ""; var pm = pill.match(/^(.*?)\s{2,}(\S.*)$/); if (pm) { pill = pm[1]; sc0 = pm[2]; }
      pill = pill.replace(/[^\x00-\x7F\u2019]+/g, "").trim();
      var g = window.MW_curGame, acc = g ? accentOf(g) : "#4A3480", body = "";
      if (big0) body += '<div class="em bigem">' + esc2(big0) + "</div>";
      var ems = [], texts = [];
      lines.forEach(function (ln) {
        ln = ln.trim(); if (!ln) return;
        if (/^[\u201c"]/.test(ln)) { texts.push('<div class="q">' + esc2(ln) + "</div>"); return; }
        var m = ln.match(/^([^A-Za-z0-9]+?)\s+([A-Za-z0-9].*)$/);
        if (m) { ems.push(m[1]); texts.push('<div class="sc">' + esc2(m[2]) + "</div>"); }
        else if (!/[A-Za-z0-9]/.test(ln)) ems.push(ln);
        else texts.push('<div class="sc">' + esc2(ln) + "</div>");
      });
      var q = texts.filter(function (t) { return t.indexOf('class="q"') >= 0; }).join("");
      var rest = texts.filter(function (t) { return t.indexOf('class="q"') < 0; }).join("");
      var emh = ems.length ? '<div class="em' + (ems.length === 1 && Array.from(ems[0].replace(/\s/g, "")).length <= 4 ? " bigem" : "") + '">' + ems.map(esc2).join("<br>") + "</div>" : "";
      if (sc0) rest += '<div class="sc">' + esc2(sc0) + "</div>";
      var tk = el('<div class="mw-ticket" style="--a:' + acc + '"><div class="t">' + esc2(title) + "</div>" + (pill ? '<div class="d">' + esc2(pill) + "</div>" : "") + q + body + emh + rest + (url ? '<div class="u">MALADYWISE.COM</div>' : "") + "</div>");
      tk._d = { title: title, pill: pill, big: big0, ems: ems.slice(), lines: lines.map(function (l) { return l.trim(); }).filter(function (l) { return l && /[A-Za-z0-9]/.test(l); }).map(function (l) { var m = l.match(/^([^A-Za-z0-9\u201c"]+?)\s+([A-Za-z0-9].*)$/); return m ? m[2] : l; }).concat(sc0 ? [sc0] : []), acc: acc, url: url };
      pre.parentNode.insertBefore(tk, pre); pre.classList.add("mw-sr");
    });
  }
  // Long answer options go one per row (4 Dec 2026): two columns of 3-line buttons look ragged.
  function oneCol() {
    var bs = document.querySelectorAll("#game button.opt, #game button.choice");
    var seen = []; for (var i = 0; i < bs.length; i++) { var p = bs[i].parentNode; if (seen.indexOf(p) < 0) seen.push(p); }
    seen.forEach(function (p) { var long = Array.prototype.some.call(p.children, function (b) { return (b.textContent || "").trim().length > 26; }); p.classList.toggle("mw-1col", long); });
  }
  if (window.MutationObserver) new MutationObserver(function () { ticketify(); addShare(); oneCol(); }).observe(document.documentElement, { childList: true, subtree: true });
  // Any mascot picture that isn't already a link or button links to that mascot's page (/mascots/<name>/).
  // Hosts: file name -> name (keep in step with data/mascot-cast.json). Game mascots come from MW_MASCOTS.
  var HOSTS = { nomulous: "Shelby", triagic: "Tilly", dartfrog: "Fizz", sherlock: "Sherlock", ortho: "Hugo", dental: "Kiri", emergency: "Zola", immunisation: "Tembi", menshealth: "Magnus", mentalhealth: "Otto", nutrition: "Fig", pregnancy: "Marisol", satire: "Quill", travel: "Yara", medicines: "Yuki", norm: "Norm", gphub: "Ines", gpschool: "Saga", specialists: "Percy", research: "Mei", mythbusting: "Ama", neurology: "Nalu", allergy: "Hana", exercises: "Jett", sleep: "Kip", layla: "Layla", stats: "Hazel", patients: "Pippa" };
  function linkMascots() {
    var imgs = document.querySelectorAll('img[src*="/assets/mascots/"]');
    for (var i = 0; i < imgs.length; i++) {
      var im = imgs[i]; if (im._ml) continue; im._ml = 1;
      if (im.hasAttribute("data-nolink") || im.closest("a,button,label,.cb,.mz-hero,canvas,[data-nolink],.tl-hid")) continue;
      var m = (im.getAttribute("src") || "").match(/\/assets\/mascots\/(?:normie\/)?([a-z0-9-]+)\.svg/); if (!m) continue;
      var g = window.MW_MASCOTS && MW_MASCOTS[m[1]], nm = g ? g.name : HOSTS[m[1]]; if (!nm) continue;
      var url = mascUrl({ name: nm }); if (url === location.pathname) continue;
      var a = document.createElement("a"); a.href = url; a.className = "masc-link"; a.title = "Meet " + nm; a.setAttribute("aria-label", "Meet " + nm);
      im.parentNode.insertBefore(a, im); a.appendChild(im);
    }
  }
  linkMascots();
  if (window.MutationObserver) { var mlT = 0; new MutationObserver(function () { if (!mlT) mlT = setTimeout(function () { mlT = 0; linkMascots(); }, 120); }).observe(document.documentElement, { childList: true, subtree: true }); }

  // ---------- add to home screen (PWA) ----------
  var installEvt = null;
  window.addEventListener("beforeinstallprompt", function (e) { e.preventDefault(); installEvt = e; var c = document.getElementById("mw-install"); if (c) c.hidden = false; });
  function standalone() { return (window.matchMedia && matchMedia("(display-mode: standalone)").matches) || navigator.standalone; }
  function isIOS() { return /iphone|ipad|ipod/i.test(navigator.userAgent); }
  // 5 Dec 2026 (owner): never hidden on a desktop that can't install. It sits on the one stats line
  // with the streak and My stats, and explains the steps by hand when there's no install prompt.
  function installChip() {
    if (standalone() || get("mw-install-x", 0)) return "";
    return '<span class="mw-install" id="mw-install"><button type="button" id="mw-install-go">\ud83d\udcf2 Add to home screen</button><button type="button" class="nl-x" id="mw-install-x" aria-label="Hide">\u2715</button></span>';
  }
  document.addEventListener("click", function (e) {
    var t = e.target.closest && e.target.closest("#mw-install-go, #mw-install-go2, #mw-install-x"); if (!t) return;
    if (t.id === "mw-install-go2") { var sc = t.closest(".scrim"); if (sc) sc.remove(); }
    if (t.id === "mw-install-x") { set("mw-install-x", 1); document.getElementById("mw-install").remove(); return; }
    if (installEvt) { installEvt.prompt(); installEvt.userChoice.then(function () { installEvt = null; var c = document.getElementById("mw-install"); if (c) c.remove(); }); }
    else if (isIOS()) modal("Add to home screen", "<ol><li>Tap the <b>Share</b> button in Safari (the square with an arrow).</li><li>Scroll down and tap <b>Add to Home Screen</b>.</li><li>Tap <b>Add</b>. Malady Wise now opens like an app.</li></ol>");
    else modal("Add to home screen", "<ol><li>Tap the <b>\u22ee</b> menu (top right in Chrome).</li><li>Tap <b>Add to home screen</b> or <b>Install app</b>.</li><li>Tap <b>Install</b>. Malady Wise now opens like an app.</li></ol>");
  });
  // One-time ask on a player's 3rd day of play (24 Nov 2026): home-screen players come back far more often.
  function installAsk() {
    if (standalone() || get("mw-install-x", 0) || get("mw-a2hs-asked", "")) return;
    var phone = /android|iphone|ipad|ipod|mobile/i.test(navigator.userAgent);
    if (!phone && !installEvt) return;
    if ((get(mk("mw-days"), []) || []).length < 3) return;
    set("mw-a2hs-asked", sydToday());
    modal("Three days in. Nice.", '<div class="mw-a2hs"><p>Add Malady Wise to your home screen and today\u2019s puzzles are one tap away, like an app. Free, no sign-up, no notifications.</p>' +
      '<div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:12px"><button type="button" class="btn solid" id="mw-install-go2">\ud83d\udcf2 Add to home screen</button><button type="button" class="btn" data-close>Not now</button></div></div>');
  }
  if ("serviceWorker" in navigator && (location.protocol === "https:" || location.hostname === "localhost")) {
    window.addEventListener("load", function () { navigator.serviceWorker.register("/sw.js").catch(function () {}); });
  }

  // ---------- theme + motion ----------
  var mq = window.matchMedia ? matchMedia("(prefers-color-scheme: dark)") : null;
  function applyTheme() {
    var t = get("mw-theme", "system");
    root.setAttribute("data-theme", t === "system" ? (mq && mq.matches ? "dark" : "light") : t);
    root.setAttribute("data-motion", get("mw-motion", "full"));
  }
  applyTheme();
  if (mq && mq.addEventListener) mq.addEventListener("change", applyTheme);

  // ---------- dates ----------
  // One formatter, result cached for 20s (5 Dec 2026): this is called hundreds of times a page and
  // building an Intl.DateTimeFormat each time cost ~325 ms of main thread on a throttled phone.
  var SYD_F = null, SYD_V = "", SYD_T = 0;
  function sydToday() {
    var now = Date.now();
    if (SYD_V && now - SYD_T < 20000) return SYD_V;
    try {
      if (!SYD_F) SYD_F = new Intl.DateTimeFormat("en-CA", { timeZone: "Australia/Sydney", year: "numeric", month: "2-digit", day: "2-digit" });
      SYD_V = SYD_F.format(new Date());
    } catch (e) { SYD_V = new Date().toISOString().slice(0, 10); }
    SYD_T = now;
    return SYD_V;
  }
  function dayNum(d) { var p = d.split("-").map(Number); return Math.floor(Date.UTC(p[0], p[1] - 1, p[2]) / 864e5); }
  function nice(d, opts) { return new Date(dayNum(d) * 864e5).toLocaleDateString("en-AU", Object.assign({ timeZone: "UTC" }, opts)); }
  var DIFF = ["Genius", "Easy", "Easy", "Medium", "Medium", "Hard", "Hard"];
  function diffFor(g, d, dow) { if (g.nmode) return (window.MW_EINSTEIN_N && (MW_EINSTEIN_N[g.id] || []).indexOf(d) >= 0) ? "Einstein" : DIFF[dow]; return (window.MW_EINSTEIN && (MW_EINSTEIN[g.id] || []).indexOf(d) >= 0) ? "Einstein" : DIFF[dow]; }
  var EIN = '<svg viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><ellipse cx="12" cy="12" rx="10" ry="4"/><ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(120 12 12)"/><circle cx="12" cy="12" r="1.8" fill="currentColor"/></svg>';
  var DIFFQ = { Einstein: "Roughly one day in 50. Bring everything you have.", Easy: "Warm-up lap. No excuses.", Medium: "Pay attention. This one bites.", Hard: "Coffee first. Then think.", Genius: "Good luck, professor." };
  // Home subtitle under the site line: keep each under ~38 characters so it fits one line on a 390px phone.
  var DAYQ = [
    "Genius day. Strong coffee advised.",
    "Easy start. The waiting room is full.",
    "Still easy. Enjoy it while it lasts.",
    "Hump day. The cases get cheekier.",
    "Medium. Pay attention, doctor.",
    "Hard mode. No phoning it in.",
    "Hard again. No locum to save you."
  ];
  var DAYQ_N = [
    "Genius day. Strong coffee advised.",
    "Easy start. Nobody\u2019s judging. Yet.",
    "Still easy. Enjoy it while it lasts.",
    "Hump day. The puzzles get cheekier.",
    "Medium. Pay attention.",
    "Hard mode. No phoning it in.",
    "Hard again. No excuses."
  ];
  function pickDay(a, d) { return a[dayNum(d) % a.length]; }
  var SOON = ["In theatre", "Still in the lab", "Awaiting ethics approval", "On the waitlist", "Pending review"];

  // ---------- icons ----------
  var I = { search: '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg>', menu: '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    back: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 18l-6-6 6-6"/></svg>',
    help: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M9.5 9a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6V14M12 17.5v.5"/></svg>',
    stats: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg>',
    archive: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="4" width="18" height="17" rx="2"/><path d="M3 9h18M8 2v4M16 2v4"/></svg>',
    gear: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-2.9 1.2V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-2.9-1.2l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1A1.7 1.7 0 0 0 3.1 15H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.2-2.9l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1A1.7 1.7 0 0 0 9 4.6V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 2.9 1.2l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0 .3 1.8"/></svg>',
    x: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>'
  };
  function accentOf(g) { return root.getAttribute("data-theme") === "dark" ? g.accentDark : g.accent; }
  function el(html) { var d = document.createElement("div"); d.innerHTML = html.trim(); return d.firstChild; }

  // ---------- modal ----------
  var PLAYROW = '<div class="mw-play-row"><button type="button" class="mw-play-go" data-close>Let\u2019s play \u203a</button></div>';
  function modal(title, html) {
    var s = el('<div class="scrim" role="dialog" aria-modal="true" aria-label="' + title + '"><div class="modal"><button class="icon-btn x" aria-label="Close">' + I.x + '</button><h2>' + title + '</h2>' + html + '</div></div>');
    function close() { s.remove(); document.removeEventListener("keydown", esc); }
    function esc(e) { if (e.key === "Escape") close(); }
    s.addEventListener("click", function (e) { if (e.target === s) close(); });
    s.querySelector(".x").onclick = close;
    [].forEach.call(s.querySelectorAll("[data-close]"), function (b) { b.onclick = close; });
    document.addEventListener("keydown", esc);
    document.body.appendChild(s); s.querySelector(".x").focus();
    return s;
  }
  function settings() {
    var t = get("mw-theme", "system"), m = get("mw-motion", "full");
    function seg(name, opts, cur) {
      return '<div class="seg" data-k="' + name + '">' + opts.map(function (o) {
        return '<button type="button" data-v="' + o[0] + '" aria-pressed="' + (o[0] === cur) + '">' + o[1] + "</button>";
      }).join("") + "</div>";
    }
    var s = modal("Settings. Fiddle away.",
      '<div class="opt"><span>Theme</span>' + seg("mw-theme", [["system", "Auto"], ["light", "Light"], ["dark", "Dark"]], t) + "</div>" +
      '<div class="opt"><span>Animations</span>' + seg("mw-motion", [["full", "On"], ["reduce", "Off"]], m) + "</div>" +
      '<a class="mw-melink" href="/me/">\ud83c\udfc5 My stats, streaks and badges \u203a</a>' +
      '<button type="button" class="mw-melink mw-fbbtn">\u26a0\ufe0f Report a problem with this page \u203a</button>');
    s.querySelector(".mw-fbbtn").onclick = function () { s.remove(); feedback("puzzle"); };
    Array.prototype.forEach.call(s.querySelectorAll(".seg"), function (g) {
      g.onclick = function (e) {
        var b = e.target.closest("button"); if (!b) return;
        set(g.getAttribute("data-k"), b.getAttribute("data-v")); applyTheme();
        Array.prototype.forEach.call(g.children, function (c) { c.setAttribute("aria-pressed", c === b); });
        if (window.MW_onTheme) window.MW_onTheme();
      };
    });
  }

  // ---------- learning minutes (26 Nov 2026) ----------
  // Visible, recently active time on any page, per Sydney day, in this browser only. Read by /me/.
  (function () {
    var act = Date.now(), T = 15;
    ["pointerdown", "keydown", "scroll", "touchstart"].forEach(function (e) { addEventListener(e, function () { act = Date.now(); }, { passive: true }); });
    setInterval(function () {
      if (document.hidden || Date.now() - act > 60000) return;
      var o = get("mw-time", {}) || {}, d = sydToday(); o[d] = (o[d] || 0) + T;
      var ks = Object.keys(o).sort(); while (ks.length > 400) delete o[ks.shift()];
      set("mw-time", o);
    }, T * 1000);
  })();

  // ---------- per-game stats readers ----------
  function readStats(g) {
    if (!g || !g.store) return null;
    var L = g.store.labels || ["1", "2", "3", "4", "5", "6", "X"];
    var s = get(g.store.stats, null) || { played: 0, wins: 0, streak: 0, best: 0, dist: L.map(function () { return 0; }) };
    var key = sydToday(); if (g.store.weekly) { var n = dayNum(key); key = new Date((n - relBack(n, g.store.weekStart)) * 864e5).toISOString().slice(0, 10); }
    var today = get(g.store.day + key, null);
    return { s: s, done: !!(today && today.done), win: !!(today && today.win), gave: !!(today && today.gaveUp), labels: L };
  }
  function statsModal(g) {
    var r = readStats(g);
    if (!r) { modal("Stats", "<p>No stats yet. Play something, doctor.</p>"); return; }
    var s = r.s, pct = s.played ? Math.round(s.wins / s.played * 100) : 0, max = Math.max.apply(null, (s.dist || [0]).concat([1]));
    modal(g.name + " stats" + ((g.store && g.store.distTitle) || ""),
      '<div class="mstats"><div><b>' + s.played + '</b><span>Played</span></div><div><b>' + pct + '</b><span>Win %</span></div><div><b>' + s.streak + '</b><span>Streak</span></div><div><b>' + s.best + '</b><span>Best</span></div></div>' +
      '<div class="mdist">' + (s.dist || []).map(function (n, i) { return '<div><span>' + r.labels[i] + '</span><i style="width:' + Math.max(8, Math.round(n / max * 100)) + '%">' + n + "</i></div>"; }).join("") + "</div>" +
      '<p style="margin:0;color:var(--muted);font-size:13px">Saved in this browser on this device. Clear your browser, lose your glory.</p>' +
      '<a class="mw-melink" href="/me/">\ud83c\udfc5 See all my stats and badges \u203a</a>');
  }


  // ---------- newsletter (Buttondown) ----------
  var NL_HTML = '<section class="nl" id="newsletter"><div class="nl-txt"><b>Get Zebra Mail \ud83e\udd93</b><span>The Weekly Dose: a quick, funny breakdown of the week in health and medicine, every Friday, with puzzles at the end. From an Australian GP. Unsubscribe any time.</span></div>' +
    '<form class="mw-nl" action="https://buttondown.com/api/emails/embed-subscribe/maladywise" method="post" target="_blank">' +
    '<label class="sr" for="nl-email">Email address</label><input id="nl-email" type="email" name="email" required placeholder="you@example.com" autocomplete="email">' +
    '<input type="hidden" name="embed" value="1"><button type="submit">Subscribe</button>' +
    '</form><p class="nl-msg" aria-live="polite"></p></section>';
  document.addEventListener("submit", function (e) {
    var f = e.target; if (!f.classList || !f.classList.contains("mw-nl") || !window.fetch) return;
    e.preventDefault();
    track("subscribe/" + pageSlug(), "Zebra Mail subscribe: " + pageSlug());
    var msg = f.parentNode.querySelector(".nl-msg"), btn = f.querySelector("button");
    btn.disabled = true; btn.textContent = "Sending\u2026";
    fetch(f.action, { method: "POST", mode: "no-cors", body: new FormData(f) }).then(function () {
      f.hidden = true; set("mw-nl-sub", 1); msg.textContent = "Nearly there. Check your inbox and tap the confirm link.";
    }).catch(function () { btn.disabled = false; btn.textContent = "Subscribe"; msg.textContent = "Couldn't reach the mail server. Try again in a minute."; });
  });
  window.MW_NL = NL_HTML;
  // Home page: one slim line instead of the full box (24 Nov 2026); hidden once this browser has subscribed. The after-game nudge stays the main ask.
  function nlSlim() {
    if (get("mw-nl-sub")) return "";
    return NL_HTML.replace('class="nl"', 'class="nl nl-slim"').replace(/<span>The Weekly Dose:[^<]*<\/span>/, "<span>Funny weekly health news, Fridays. Free.</span>").replace("<b>Get Zebra Mail \ud83e\udd93</b>", "<b>Zebra Mail \ud83e\udd93</b>");
  }

  // ---------- seasonal logo icon ----------
  // Each entry: [from, to, icon, title, flags]. MM-DD repeats yearly; YYYY-MM-DD is one-off. Later matches win.
  // flags: "soft" = sky events (moons, solstices) may replace it; "au" = Australian visitors only.
  var SEASONS = [
    ["10-24", "10-31", "halloween", "Happy Halloween"],
    ["11-13", "11-19", "movember", "Movember: grow a mo for men\u2019s health", "soft"], // 29 Nov 2026: one week, ending on International Men's Day
    ["11-01", "11-02", "muertos", "D\u00eda de Muertos (Mexico)"],
    ["2026-11-03", "", "melbcup", "Melbourne Cup. Think horses."], ["2027-11-02", "", "melbcup", "Melbourne Cup. Think horses."], ["2028-11-07", "", "melbcup", "Melbourne Cup. Think horses."],
    ["12-01", "12-20", "christmas", "Merry Christmas", "soft"], ["12-21", "12-26", "christmas", "Merry Christmas"],
    ["2026-12-05", "2026-12-12", "hanukkah", "Happy Hanukkah"], ["2027-12-27", "2027-12-30", "hanukkah", "Happy Hanukkah"], ["2028-12-13", "2028-12-20", "hanukkah", "Happy Hanukkah"],
    ["12-31", "12-31", "newyear", "Happy New Year"], ["01-01", "01-01", "newyear", "Happy New Year"],
    ["2027-02-06", "", "lunar", "Happy Lunar New Year"], ["2028-01-26", "", "lunar", "Happy Lunar New Year"],
    ["2027-02-20", "", "lantern", "Lantern Festival"], ["2028-02-09", "", "lantern", "Lantern Festival"],
    ["2027-02-08", "", "ramadan", "Ramadan begins"], ["2028-01-28", "", "ramadan", "Ramadan begins"],
    ["2027-02-09", "", "pancake", "Pancake Day"], ["2028-02-29", "", "pancake", "Pancake Day"],
    ["2028-02-29", "", "leapday", "Leap day: a bonus day"],
    ["02-14", "02-14", "valentine", "Happy Valentine\u2019s Day"],
    ["2027-03-10", "", "eid", "Eid al-Fitr: Eid Mubarak"], ["2028-02-27", "", "eid", "Eid al-Fitr: Eid Mubarak"],
    ["03-14", "03-14", "piday", "Pi Day: 3.14"],
    ["03-17", "03-17", "stpatrick", "Happy St Patrick\u2019s Day"],
    ["2027-03-21", "", "nowruz", "Happy Nowruz (Persian New Year)"], ["2028-03-20", "", "nowruz", "Happy Nowruz (Persian New Year)"],
    ["2027-03-22", "", "holi", "Happy Holi"], ["2028-03-11", "", "holi", "Happy Holi"],
    ["04-01", "04-01", "aprilfools", "April Fools\u2019 Day"],
    ["2027-03-26", "2027-03-29", "easter", "Happy Easter"], ["2028-04-14", "2028-04-17", "easter", "Happy Easter"],
    ["04-13", "04-15", "songkran", "Songkran: Thai New Year water fight"],
    ["04-22", "04-22", "earthday", "Earth Day"],
    ["05-04", "05-04", "starwars", "May the 4th be with you"],
    ["2027-05-17", "", "eid", "Eid al-Adha: Eid Mubarak"], ["2028-05-05", "", "eid", "Eid al-Adha: Eid Mubarak"],
    ["2027-05-20", "", "vesak", "Vesak"], ["2028-05-09", "", "vesak", "Vesak"],
    ["2027-06-25", "", "matariki", "Matariki: M\u0101ori New Year"], ["2028-07-14", "", "matariki", "Matariki: M\u0101ori New Year"],
    ["2027-07-04", "2027-07-11", "naidoc", "NAIDOC Week", "au"], ["2028-07-02", "2028-07-09", "naidoc", "NAIDOC Week", "au"],
    ["07-17", "07-17", "emoji", "World Emoji Day"],
    ["2027-08-02", "", "eclipse", "Total solar eclipse today (Spain, North Africa, Arabia)"], ["2028-07-22", "", "eclipse", "Total solar eclipse over Australia today"],
    ["08-12", "08-12", "meteor", "Perseid meteor shower peaks", "soft"],
    ["08-13", "08-16", "obon", "Obon (Japan)"],
    ["2027-09-15", "", "midautumn", "Mid-Autumn Festival: mooncake time"], ["2028-10-03", "", "midautumn", "Mid-Autumn Festival: mooncake time"],
    ["09-19", "09-19", "pirate", "Talk Like a Pirate Day. Arrr."],
    ["2027-10-29", "", "diwali", "Happy Diwali"], ["2028-10-17", "", "diwali", "Happy Diwali"],
    ["12-14", "12-14", "meteor", "Geminid meteor shower peaks", "soft"]
  ];
  var FMLIST = "2601031002 2602012209 2603031137 2604020211 2605011723 2605310845 2606292356 2607291435 2608280418 2609261648 2610260411 2611241453 2612240128 2701221217 2702202323 2703221043 2704202227 2705201058 2706190044 2707181544 2708170728 2709152303 2710151346 2711140325 2712131608 2801120402 2802101503 2803110105 2804091026 2805081948 2806070608 2807061810 2808050809 2809032347 2810031624 2811020917 2812020140 2812311648 2901300603 2902281710 2903300226 2904281036 2905271837 2906260322 2907251335 2908240151 2909221629 2910220927 2911210402 2912202246 3001191554 3002180619 3003191756 3004180319 3005171119 3006151840 3007150211 3008131044 3009112117 3010111046 3011100330 3012092240 3101081825 3102071246 3103090429 3104071721 3105070339 3106051158 3107041901 3108030145 3109010920 3109301857 3110300732 3111282318 3112281732 3201271252 3202260743 3203270046 3204251509 3205250237 3206231132 3207221851 3208210146 3209190930 3210181857 3211170641 3212162048 3301151306 3302140704 3303160137 3304141917 3305141042 3306122319 3307120928 3308101807 3309090220 3310081057 3311062031 3312060721 3401041946 3402031004 3403050209 3404031918 3405031215 3406020353 3407011744 3407310554 3408291649 3409280256 3410271242 3411252231 3412250854 3501232016 3502220853 3503232241 3504221320 3505220425 3506201937 3507201036 3508190100 3509171423 3510170235 3511151348 3512150032 3601131115".split(" "); // true full moons, UTC yymmddhhmm (PyEphem), 2026–2035; Lunicorn opens on the local day
  var mwFullNear = function(ms){var L=FMLIST,b=null;for(var i=0;i<L.length;i++){var s=L[i],t=Date.UTC(2000+ +s.slice(0,2),+s.slice(2,4)-1,+s.slice(4,6),+s.slice(6,8),+s.slice(8,10));if(b===null||Math.abs(t-ms)<Math.abs(b-ms))b=t;}if(b!==null&&Math.abs(b-ms)<16*864e5)return b;var SYN=29.530588853,EP=Date.UTC(2000,0,6,18,14)/864e5,k=Math.round((ms/864e5-EP)/SYN-0.5);return(EP+(k+0.5)*SYN)*864e5;}
  var FULLMOONS = "2026-11-25 2026-12-24 2027-01-22 2027-02-21 2027-03-22 2027-04-21 2027-05-20 2027-06-19 2027-07-19 2027-08-17 2027-09-16 2027-10-16 2027-11-14 2027-12-14 2028-01-12 2028-02-11 2028-03-11 2028-04-09 2028-05-09 2028-06-07 2028-07-07 2028-08-05 2028-09-04 2028-10-04 2028-11-02 2028-12-02 2029-01-01 2029-01-30 2029-03-01 2029-03-30 2029-04-28 2029-05-28 2029-06-26 2029-07-25 2029-08-24 2029-09-23 2029-10-22 2029-11-21 2029-12-21 2030-01-20 2030-02-18 2030-03-20 2030-04-18 2030-05-17 2030-06-16 2030-07-15 2030-08-13 2030-09-12 2030-10-11 2030-11-10 2030-12-10";
  var NEWMOONS = "2026-12-09 2027-01-08 2027-02-07 2027-03-08 2027-04-07 2027-05-06 2027-06-05 2027-07-04 2027-08-02 2027-09-01 2027-09-30 2027-10-30 2027-11-28 2027-12-28 2028-01-27 2028-02-25 2028-03-26 2028-04-25 2028-05-24 2028-06-23 2028-07-22 2028-08-20 2028-09-19 2028-10-18 2028-11-17 2028-12-16 2029-01-15 2029-02-13 2029-03-15 2029-04-14 2029-05-13 2029-06-12 2029-07-12 2029-08-10 2029-09-08 2029-10-08 2029-11-06 2029-12-06 2030-01-04 2030-02-03 2030-03-04 2030-04-03 2030-05-03 2030-06-01 2030-07-01 2030-07-30 2030-08-29 2030-09-27 2030-10-27 2030-11-25 2030-12-25";
  var SUPERMOONS = "2026-11-25 2026-12-24 2027-01-22 2028-01-12 2028-02-11 2028-03-11 2029-03-01 2029-03-30 2029-04-28 2030-04-18 2030-05-17 2030-06-16", BLUEMOONS = "2029-01-30 2029-03-30";
  var SOLSTICES = "2026-12-22 2027-06-22 2027-12-22 2028-06-21 2028-12-21 2029-06-21 2029-12-22 2030-06-21 2030-12-22", EQUINOXES = "2027-03-21 2027-09-23 2028-03-20 2028-09-22 2029-03-20 2029-09-23 2030-03-21 2030-09-23";
  function sky(t) {
    if (BLUEMOONS.indexOf(t) >= 0) return [t, "", "bluemoon", "Blue moon tonight (second full moon this month)"];
    if (SUPERMOONS.indexOf(t) >= 0) return [t, "", "supermoon", "Supermoon tonight"];
    if (FULLMOONS.indexOf(t) >= 0) return [t, "", "fullmoon", "Full moon tonight"];
    if (SOLSTICES.indexOf(t) >= 0) return [t, "", "solstice", t.slice(5, 7) === "06" ? "Solstice: shortest day (south), longest day (north)" : "Solstice: longest day (south), shortest day (north)"];
    if (EQUINOXES.indexOf(t) >= 0) return [t, "", "equinox", "Equinox: day and night about equal"];
    if (NEWMOONS.indexOf(t) >= 0) return [t, "", "newmoon", "New moon tonight"];
    return null;
  }
  function season() {
    var t = sydToday(), md = t.slice(5), hit = null;
    SEASONS.forEach(function (x) {
      var full = x[0].length > 5, a = x[0], b = x[1] || x[0], v = full ? t : md;
      if (v >= a && v <= b && (!/au/.test(x[4] || "") || inAU())) hit = x;
    });
    if (!hit || /soft/.test(hit[4] || "")) {
      var dt = new Date(t + "T12:00:00");
      var sk = sky(t) || (dt.getDay() === 5 && dt.getDate() === 13 ? [t, "", "friday13", "Friday the 13th"] : null);
      if (sk) hit = sk;
    }
    if (!hit) return "";
    var url = SEASON_LINKS[hit[2]], img = '<img class="season" src="/assets/season/' + hit[2] + '.svg" width="30" height="30" alt="' + hit[3] + '">';
    // hover note on every icon; a cause with its own site opens it in a new tab (the icon sits inside the logo link, so the click is caught below)
    return '<span class="season-w' + (url ? " season-go" : "") + '" data-tip="' + hit[3] + (url ? " \u2197" : "") + '"' + (url ? ' data-href="' + url + '" role="link" tabindex="0" aria-label="' + hit[3] + ' (opens ' + url.replace(/^https?:\/\/|\/$/g, "") + ')"' : "") + ">" + img + "</span>";
  }
  var SEASON_LINKS = { movember: "https://au.movember.com/", naidoc: "https://www.naidoc.org.au/", earthday: "https://www.earthday.org/" }; // 27 Nov 2026
  function seasonGo(e) {
    var w = e.target.closest && e.target.closest(".season-go"); if (!w) return;
    if (e.type === "keydown" && e.key !== "Enter" && e.key !== " ") return;
    e.preventDefault(); e.stopPropagation(); track("season-link/" + (w.querySelector("img").src.split("/").pop().replace(".svg", "")), "Season link");
    window.open(w.getAttribute("data-href"), "_blank", "noopener");
  }
  document.addEventListener("click", seasonGo, true); document.addEventListener("keydown", seasonGo, true);


  // ---------- Labs games: one shared bar at the foot of the page (8 Dec 2026, owner) ----------
  // Labs games aren't in MW_GAMES and have no archive strip, so the daily Next bar never built for them.
  // Keep in step with /labs/. Lunicorn left this list on 9 Dec 2026: it is a daily game now (full moons only), so
  // sending people there as "another Labs game" led to a locked page, and it made the count say six against five.
  var LABS_PAGES = [["sensitosis", "Sensitosis", "/sensitosis/"], ["fridaemia", "Fridaemia", "/fridaemia/"], ["gaslitis", "Gaslitis", "/lab/gaslitis-r8q/"],
    ["fittula", "Fittula", "/fittula/"], ["cluetaneous", "Cluetaneous", "/cluetaneous/"],
    ["acrostasis", "Acrostasis", "/acrostasis/"],
    ["dxtective-gauntlet", "Dx Gauntlet", "/dxtective-gauntlet/"],
    ["dactylosis", "Dactylosis", "/dactylosis/"]]; // 10 Dec 2026 (owner): every archived game moved to Labs
  // Labs games built on the daily-game engine already get Next / More / Skip and a Past puzzles list, so no second bar.
  var LABS_OWNBAR = { sensitosis: 1, suturix: 1, sudokrine: 1, cryptogenic: 1, dactylosis: 1 };
  // 9 Dec 2026 (owner): Labs games got a thin bar (next game, all Labs, home) while daily games got Next / More /
  // Skip. Same panel for both now. A Labs page says how it serves past days: window.MW_LABPAST = fn (the game shows
  // its own list, e.g. Bunkemia) or window.MW_LABDATED = true (the game reads ?date=, so the shell lists the dates).
  // 27 Dec 2026 (owner): a Labs game listed fourteen past days whether or not it
  // existed then, so a game launched today offered a fortnight of puzzles from
  // before it was born. Stop at the game's own start date when it has one.
  function labsPast(name, id) {
    var box = document.getElementById("mw-labspast"); if (!box) return;
    if (box.innerHTML) { box.innerHTML = ""; return; }
    var g = id ? (window.MW_GAMES || []).filter(function (x) { return x.id === id; })[0] : null;
    var from = g && g.from ? Date.parse(g.from) : null;
    var n = dayNum(sydToday()), h = "", k;
    for (k = 1; k <= 14; k++) {
      var ms = (n - k) * 864e5;
      if (from != null && ms < from) break;
      var d = new Date(ms).toISOString().slice(0, 10);
      h += '<a href="?date=' + d + '">' + nice(d, { weekday: "short", day: "numeric", month: "short" }) + "</a>";
    }
    box.innerHTML = h
      ? '<div class="mwx-past"><b>Past ' + esc2(name) + "</b>" + h + "</div>"
      : '<div class="mwx-past"><b>Past ' + esc2(name) + "</b><small>Today is the first one. Come back tomorrow.</small></div>";
  }
  function labsFoot() {
    var here = -1;
    LABS_PAGES.forEach(function (x, i) { if (location.pathname.indexOf(x[2]) === 0) here = i; });
    if (here < 0 || LABS_OWNBAR[LABS_PAGES[here][0]]) return;
    var main = document.querySelector("main"); if (!main || document.getElementById("mw-labsfoot")) return;
    var me = LABS_PAGES[here], t = sydToday(), skipK = "mw-labskip-" + t, skips = get(skipK, []) || [];
    var rest = LABS_PAGES.filter(function (x, i) { return i !== here; });
    var pool = rest.filter(function (x) { return skips.indexOf(x[0]) < 0; }); if (!pool.length) { pool = rest; set(skipK, []); }
    var nxt = pool[0];
    var past = typeof window.MW_LABPAST === "function" || window.MW_LABDATED === true;
    var html = '<div id="mw-labsfoot" class="mwx-nexttop mwx-lead"><div class="mwx-btns">' +
      (nxt ? '<a class="mwx-today" href="' + nxt[2] + '">Next: ' + nxt[1] + "<small>another Labs game</small></a>" : "") +
      (past ? '<button type="button" class="mwx-more2">More ' + me[1] + "<small>past days</small></button>" : "") +
      (nxt && rest.length > 1 ? '<button type="button" class="mwx-skip mwx-pill2">Skip next<small>' + nxt[1] + "</small></button>" : "") +
      '<a class="mwx-skip mwx-pill2" href="/labs/">All Labs<small>' + LABS_PAGES.length + " games</small></a>" +
      '<a class="mwx-skip mwx-pill2" href="/">Today\u2019s puzzles<small>the daily run</small></a>' +
      '</div><div id="mw-labspast"></div></div>';
    // 10 Dec 2026 (owner): straight under the game, not down past the share card and puzzles list
    var anchor = main.querySelector("p.how") || main.querySelector(".lb-vote") || main.querySelector(".mg-foot"), mgEnd = main.querySelector(".mg-end");
    // 27 Dec 2026 (owner): "the traffic lights are at the bottom of the screen".
    // A page with none of the anchors above fell all the way through to the footer,
    // so on Quantosis, Fittula, Cluetaneous and Acrostasis the way onward sat below
    // the share card and the page furniture, a scroll away from the answer. Every one
    // of those wraps its game in #game, so put the bar at the end of it. Inside
    // rather than after, so it is hidden along with the game while the splash is up
    // and does not offer a way out before you have started.
    var gameBox = main.querySelector("#game");
    if (anchor) anchor.insertAdjacentHTML("beforebegin", html);
    else if (gameBox) gameBox.insertAdjacentHTML("beforeend", html); // inside, so it is hidden with the game until you start
    else if (mgEnd) mgEnd.insertAdjacentHTML("afterend", html); // e.g. Dx Gauntlet: straight under the game
    else if ((anchor = main.querySelector("footer.site"))) anchor.insertAdjacentHTML("beforebegin", html); else main.insertAdjacentHTML("beforeend", html);
    var bar = document.getElementById("mw-labsfoot");
    var mb = bar.querySelector(".mwx-more2");
    if (mb) mb.onclick = function () { track("labs-past/" + me[0], me[1] + " past days"); if (typeof window.MW_LABPAST === "function") window.MW_LABPAST(); else labsPast(me[1], me[0]); };
    var sb = bar.querySelector("button.mwx-skip");
    if (sb) sb.onclick = function () { var l = get(skipK, []) || []; if (l.indexOf(nxt[0]) < 0) l.push(nxt[0]); set(skipK, l); track("labs-skip/" + nxt[0], "skip " + nxt[1]); bar.remove(); labsFoot(); };
  }
  // Deferred scripts run while readyState is "interactive", so the old "loading" test fired this before the game’s own
  // script had set MW_LABPAST / MW_LABDATED, and the past-days button never appeared.
  // 22 Dec 2026 (owner): the crossword run needs its own way onward. The three new games keep
  // their own archive rather than the shell's strip, so the shell's Next bar never built for
  // them and a run that could not continue was not a run. Same shape as the Labs bar.
  if (document.readyState === "complete") labsFoot(); else document.addEventListener("DOMContentLoaded", labsFoot);

  // ---------- top menu (window.MW_NAV, below): links and dropdown groups. Same menu on every page, games included (15 Dec 2026). ----------
  // Item flags: "au" = Australian visitors only; "medical" = hidden in Normie mode.
  window.MW_NAV = [
    { t: "Puzzles", tn: "Games", items: [
      { t: "Today’s puzzles", href: "/", d: "New every midnight" },
      { t: "Practice quizzes", href: "/quizzes/", d: "Anatomy, ECG, X-ray, words" },
      { t: "All games", href: "/medical-games/", d: "Every game, plus past puzzles" },
      { t: "Arcade", href: "/medical-games/", d: "Basil + Clover, Stackulus, Mergeon" },
      { t: "Puzzle friends", href: "/puzzle-friends/", d: "Daily games we like" }
    ] },
    { t: "For patients", medical: true, items: [
      { t: "Patients’ hub", href: "/patients/", d: "Pain, fatigue, ADHD and more" },
      { t: "Conditions", href: "/conditions/", d: "Plain-English fact sheets" },
      { t: "Medicines", href: "/medicines/", d: "What it does, what to watch" },
      { t: "Exercises", href: "/exercises/", d: "Printable rehab plans" },
      { t: "Printables", href: "/printables/", d: "Checklists and questionnaires" },
      { t: "Specialists", href: "/specialists/", d: "Newcastle + Hunter Region", au: true }
    ] },
    { t: "For doctors", medical: true, items: [
      { t: "Doctors’ hub", href: "/doctors/", d: "All clinician tools" },
      { t: "Deep dives", href: "/deep-dives/", d: "Evidence-dense topic reviews" },
      { t: "GP School", href: "/gp-school/", d: "Free, game-style GP training" },
      { t: "Tools", href: "/tools/", d: "Calculators, scribes and apps" },
      { t: "Zebra Atlas", href: "/rare-conditions/", d: "Rare conditions, ranked by rarity" },
      { t: "Clinical signs", href: "/signs/", d: "Eponymous signs, with diagrams" },
      { t: "Diagnostic criteria", href: "/criteria/", d: "Printable checklists, with sources" }
    ] },
    { t: "News", items: [
      { t: "Weekly Dose", href: "/zebra-mail/", d: "Zebra Mail: the week in health" },
      { t: "Health Calendar", href: "/days/", d: "Today and coming up" },
      { t: "Research", href: "/research/", d: "New studies and trials to watch" }
    ] }
  ];
  // Specialists directory is Newcastle/Hunter only: show the link to NSW/ACT time zone (closest a browser can tell without asking for location)
  var TZ_N = null;
  function myTz() { if (TZ_N === null) { try { TZ_N = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (e) { TZ_N = ""; } } return TZ_N; }
  function inLocal() { return myTz() === "Australia/Sydney"; }
  function inAU() { return /^Australia\//.test(myTz()) || /-AU$/i.test(navigator.language || ""); }
  function navHere(href) {
    var p = location.pathname.replace(/index\.html$/, "");
    if (href === "/") return p === "/" || /^\/(arcade|weird|basil|basil-clover|organ-drop|dropsy|stackulus|mergeon|me)\//.test(p);
    if (p.indexOf(href) === 0) return true;
    var F = window.MW_FACTS && MW_FACTS[p]; // condition fact sheets live at the root, e.g. /acne/
    return !!(F && F.k === "fact" && href === "/conditions/");
  }
  // Site-wide "Beta" tags (menu items and page titles). Switch off in one place: MW_HOME.beta = false in site.js.
  var BETA = !window.MW_HOME || MW_HOME.beta !== false;
  function betaTags() {
    if (!BETA) return;
    var path = location.pathname;
    // new games still in testing; each drops its Beta tag on its launch day (local date)
    var LAUNCH = { nomulous: "", toxiquest: "2026-12-01", stackulus: "", sudokrine: "", fridaemia: "2026-12-01", lunicorn: "", triagic: "2026-12-01" }; // 4 Dec 2026: archived, no launch dates
    var gm = path.match(/^\/(nomulous|triagic|lunicorn|fridaemia|toxiquest|stackulus|sudokrine)\//), dn = new Date();
    var today = dn.getFullYear() + "-" + ("0" + (dn.getMonth() + 1)).slice(-2) + "-" + ("0" + dn.getDate()).slice(-2);
    var betaGame = !!gm && !(LAUNCH[gm[1]] && today >= LAUNCH[gm[1]]);
    if (gm && !betaGame) return; // launched: no Beta tag
    if (!betaGame && (path === "/" || window.MW_curGame || /^\/(about|privacy|disclaimer|contact|normie|arcade)\//.test(path))) return;
    var h1 = document.querySelector("main h1, h1"); if (!h1 || h1.querySelector(".mw-beta") || document.querySelector(".beta")) return;
    h1.insertAdjacentHTML("beforeend", ' <i class="mw-beta" title="Still being built and checked. Spot something? Tell us via Contact.">Beta</i>');
  }
  function navHTML() {
    var n = 0;
    return MW_NAV.map(function (it) { // same menu in Medical and Normie
      if (!it.items) return '<a class="navlink' + (navHere(it.href) ? " on" : "") + '" href="' + it.href + '"' + (navHere(it.href) ? ' aria-current="page"' : "") + ">" + it.t + "</a>";
      var sub = it.items.filter(function (x) { return !(x.au && !inLocal()); }), on = sub.some(function (x) { return navHere(x.href); }), id = "mw-dd" + (n++);
      return '<div class="nav-dd' + (on ? " on" : "") + '"><button type="button" class="navlink nav-btn' + (on ? " on" : "") + '" aria-expanded="false" aria-controls="' + id + '">' + it.t +
        '<svg class="nav-car" viewBox="0 0 12 12" width="10" height="10" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></button>' +
        '<div class="nav-sub" id="' + id + '" role="group" aria-label="' + it.t + '">' + sub.map(function (x) { var h = navHere(x.href); return '<a href="' + x.href + '"' + (h ? ' class="on" aria-current="page"' : "") + "><b>" + x.t + (BETA ? ' <i class="mw-beta">Beta</i>' : "") + "</b>" + (x.d ? "<span>" + x.d + "</span>" : "") + "</a>"; }).join("") + "</div></div>";
    }).join("");
  }
  // Dropdowns: hover (desktop pointer), click/tap, keyboard (Enter/Space/ArrowDown open, Escape closes). In the phone menu they show as grouped lists.
  function navWire(bar) {
    var nav = bar.querySelector("#mw-nav"); if (!nav) return;
    var burger = bar.querySelector(".burger");
    function phone() { return burger && getComputedStyle(burger).display !== "none"; }
    function setOpen(dd, op) { if (!dd) return; dd.classList.toggle("open", op); dd.querySelector(".nav-btn").setAttribute("aria-expanded", op ? "true" : "false"); }
    function closeAll(except) { Array.prototype.forEach.call(nav.querySelectorAll(".nav-dd"), function (d) { if (d !== except) setOpen(d, false); }); }
    Array.prototype.forEach.call(nav.querySelectorAll(".nav-dd"), function (dd) {
      var btn = dd.querySelector(".nav-btn"), t = null;
      dd.addEventListener("mouseenter", function () { if (phone() || !(window.matchMedia && matchMedia("(hover: hover)").matches)) return; clearTimeout(t); if (!dd.classList.contains("open")) dd._ht = Date.now(); closeAll(dd); setOpen(dd, true); });
      dd.addEventListener("mouseleave", function () { if (phone()) return; clearTimeout(t); t = setTimeout(function () { setOpen(dd, false); }, 180); });
      btn.addEventListener("click", function (e) { e.preventDefault(); if (phone()) return; var op = !dd.classList.contains("open") || Date.now() - (dd._ht || 0) < 400; closeAll(dd); setOpen(dd, op); });
      dd.addEventListener("keydown", function (e) {
        var links = Array.prototype.slice.call(dd.querySelectorAll(".nav-sub a")), i = links.indexOf(document.activeElement);
        if (e.key === "Escape" && dd.classList.contains("open")) { setOpen(dd, false); btn.focus(); e.preventDefault(); }
        else if (e.key === "ArrowDown" && !phone()) { e.preventDefault(); if (!dd.classList.contains("open")) { closeAll(dd); setOpen(dd, true); } (links[i + 1] || links[0]).focus(); }
        else if (e.key === "ArrowUp" && i >= 0 && !phone()) { e.preventDefault(); if (i === 0) btn.focus(); else links[i - 1].focus(); }
      });
      dd.addEventListener("focusout", function (e) { if (!dd.contains(e.relatedTarget)) setOpen(dd, false); });
    });
    document.addEventListener("click", function (e) { if (!e.target.closest || !e.target.closest(".nav-dd")) closeAll(); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && nav.classList.contains("open")) { nav.classList.remove("open"); burger.setAttribute("aria-expanded", "false"); burger.focus(); } });
  }


  // ---------- site search (magnifier in the top bar; "/" key opens it). Index: data/search-index.json (_scripts/build_search.py) ----------
  var SIDX = null;
  function siteSearch(q0) {
    if (document.getElementById("mw-search")) return;
    var wrap = el('<div class="mw-search" id="mw-search" role="dialog" aria-modal="true" aria-label="Search Malady Wise"><div class="ms-box"><div class="ms-row">' + I.search +
      '<input type="text" id="ms-q" placeholder="Search conditions, medicines, games…" autocomplete="off" enterkeyhint="search" aria-label="Search"><button type="button" class="ms-x" aria-label="Close search">×</button></div>' +
      '<ul class="ms-res" id="ms-res" role="listbox"></ul><p class="ms-hint" id="ms-hint">Try “gout”, “iron”, “ADHD” or “crossword”.</p></div></div>');
    document.body.appendChild(wrap); root.classList.add("ms-open");
    var inp = wrap.querySelector("#ms-q"), res = wrap.querySelector("#ms-res"), hint = wrap.querySelector("#ms-hint"), sel = -1;
    function close() { wrap.remove(); root.classList.remove("ms-open"); document.removeEventListener("keydown", key); }
    wrap.addEventListener("click", function (e) { if (e.target === wrap || e.target.closest(".ms-x")) close(); });
    function norm(t) { return String(t || "").toLowerCase().normalize("NFKD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9]+/g, " ").trim(); }
    var SYN = { heart: "cardiac cardio", kidney: "renal", liver: "hepatic", sugar: "diabetes glucose", period: "menstrual", ozempic: "semaglutide glp", mounjaro: "tirzepatide glp", wordle: "wordemic", crossword: "gridectomy cryptoplexy", sudoku: "sudokrine", ecg: "arrhythmix", xray: "opacitis", rash: "glimpsis skin", stickers: "shop", merch: "shop", cat: "basil clover" };
    function score(e, toks) {
      var t = norm(e[1]), d = norm(e[3] + " " + e[0].replace(/[\/-]/g, " ")), sc = 0;
      for (var i = 0; i < toks.length; i++) {
        var w = toks[i], alt = (SYN[w] || "").split(" ").filter(Boolean), hit = 0;
        [w].concat(alt).forEach(function (x) {
          if (new RegExp("(^| )" + x).test(t)) hit = Math.max(hit, t.indexOf(x) === 0 ? 12 : 8);
          else if (t.indexOf(x) >= 0) hit = Math.max(hit, 5);
          else if (new RegExp("(^| )" + x).test(d)) hit = Math.max(hit, 3);
          else if (x.length > 3 && d.indexOf(x) >= 0) hit = Math.max(hit, 1);
        });
        if (!hit) return 0; sc += hit;
      }
      if (/^Mascot/.test(e[2])) sc -= 2;
      if (/^(Game|Section)/.test(e[2])) sc += 1;
      return sc;
    }
    function run() {
      var q = norm(inp.value); sel = -1;
      if (q.length < 2 || !SIDX) { res.innerHTML = ""; hint.hidden = false; return; }
      var toks = q.split(" "), out = SIDX.map(function (e) { return [score(e, toks), e]; }).filter(function (x) { return x[0] > 0; })
        .sort(function (a, b) { return b[0] - a[0] || a[1][1].length - b[1][1].length; }).slice(0, 12);
      hint.hidden = !!out.length; if (!out.length) { hint.hidden = false; hint.textContent = "Nothing found. Try a simpler word."; }
      res.innerHTML = out.map(function (x, i) { var e = x[1]; return '<li><a href="' + e[0] + '" role="option" data-i="' + i + '"><span class="ms-k">' + esc2(e[2]) + "</span><b>" + esc2(e[1]) + "</b><small>" + esc2(e[3]) + "</small></a></li>"; }).join("");
      try { if (q.length > 2) { clearTimeout(run._t); run._t = setTimeout(function () { track("search/" + q.replace(/ /g, "-").slice(0, 40), "Search"); }, 1500); } } catch (e) {}
    }
    function key(e) {
      var links = res.querySelectorAll("a");
      if (e.key === "Escape") { close(); return; }
      if (e.key === "ArrowDown" || e.key === "ArrowUp") { e.preventDefault(); if (!links.length) return; sel = (sel + (e.key === "ArrowDown" ? 1 : -1) + links.length) % links.length; links[sel].focus(); }
      if (e.key === "Enter" && document.activeElement === inp && links[0]) { e.preventDefault(); location.href = links[0].getAttribute("href"); }
    }
    document.addEventListener("keydown", key);
    inp.addEventListener("input", run);
    if (q0) inp.value = q0;
    setTimeout(function () { inp.focus(); }, 30);
    if (SIDX) run(); else fetch("/data/search-index.json", { cache: "no-cache" }).then(function (r) { return r.json(); }).then(function (j) { SIDX = j; run(); }).catch(function () { hint.textContent = "Search isn’t loading. Try again in a moment."; });
  }
  window.MW_search = siteSearch;
  document.addEventListener("keydown", function (e) {
    var tg = e.target && e.target.tagName;
    if (e.key === "/" && !/^(INPUT|TEXTAREA|SELECT)$/.test(tg) && !(e.target && e.target.isContentEditable) && !window.MW_curGame) { e.preventDefault(); siteSearch(); }
  });
  // ---------- top bar ----------
  function topBar(g, home) {
    var ARC = !g && /^\/(stackulus|mergeon|basil-clover)\//.test(location.pathname); // arcade games get the same back-arrow bar as the daily games
    var sub = window.MW_HOME ? "" : "<span>" + MW_SITE.sub + "</span>";
    var bar = el('<header class="bar"><div class="bar-in">' +
      // 15 Dec 2026 (owner): games keep the full site menu (logo + Puzzles / For patients / For doctors / News), not just a back arrow.
      '<a class="logo" href="' + (home || "/") + '">' + MW_SITE.name + season() + (g || ARC ? "" : sub) + "</a>" +
      '<nav class="tools" aria-label="Tools">' + modeSwitch() +
      (window.MW_NAV ? '<div class="navwrap" id="mw-nav"><button type="button" class="nav-search" data-a="search">' + I.search + '<span>Search the site</span></button>' + navHTML() +
        '<a class="subpill" href="#newsletter" data-a="sub">Subscribe</a></div><button class="icon-btn burger" data-a="menu" aria-label="Menu" aria-expanded="false" aria-controls="mw-nav">' + I.menu + "</button>" : "") +
      (g ? '<button class="icon-btn" data-a="help" aria-label="How to play">' + I.help + "</button>" +
           (g.extra ? "" : '<span class="mw-morewrap"><button class="icon-btn" data-a="more" aria-label="Stats and past puzzles" aria-expanded="false">' + I.stats + "</button>" + // 4 Dec 2026: stats and past puzzles share one button
           '<span class="mw-pop" hidden><button type="button" data-a="stats">' + I.stats + ' Your stats</button><button type="button" data-a="archive">' + I.archive + " Past puzzles</button></span></span>") : "") +
      (!g ? '<button class="icon-btn" data-a="search" aria-label="Search the site">' + I.search + "</button>" : "") +
      '<button class="icon-btn" data-a="settings" aria-label="Settings">' + I.gear + "</button></nav></div></header>");
    // 25 Dec 2026 (owner): "clicking Malady Wise does nothing". It is a link to the home page,
    // so on the home page the browser goes to the page you are already on and nothing moves.
    // There, send it to the top instead; everywhere else the link works as it always did.
    bar.addEventListener("click", function (e) {
      var lg = e.target.closest(".logo");
      if (lg) {
        var here = location.pathname.replace(/index\.html$/, "");
        var dest = lg.pathname.replace(/index\.html$/, "");
        if (here === dest && !location.search && !location.hash) {
          e.preventDefault();
          try { window.scrollTo({ top: 0, behavior: "smooth" }); } catch (x) { window.scrollTo(0, 0); }
        }
        return;
      }
      var mb = e.target.closest(".mw-mode [data-mode]");
      if (mb) { var nm = mb.getAttribute("data-mode"); if (nm !== MODE) { Array.prototype.forEach.call(mb.parentNode.children, function (c) { c.setAttribute("aria-pressed", c === mb); }); setMode(nm); } return; }
      var b = e.target.closest("[data-a]"); if (!b) return;
      var a = b.getAttribute("data-a");
      if (a === "menu") { var nv = document.getElementById("mw-nav"), op = nv.classList.toggle("open"); b.setAttribute("aria-expanded", op ? "true" : "false"); Array.prototype.forEach.call(nv.querySelectorAll(".nav-btn"), function (x) { x.setAttribute("aria-expanded", op ? "true" : "false"); }); }
      if (a === "sub") { var t = document.getElementById("newsletter"); if (t) { e.preventDefault(); var nv2 = document.getElementById("mw-nav"); if (nv2) nv2.classList.remove("open"); t.scrollIntoView({ behavior: "smooth", block: "center" }); var inp = t.querySelector("input[type=email]"); if (inp) setTimeout(function () { inp.focus({ preventScroll: true }); }, 400); } else { e.preventDefault(); location.href = "/#newsletter"; } }
      if (a === "settings") settings();
      if (a === "search") siteSearch();
      if (a === "more") { var pp = b.parentNode.querySelector(".mw-pop"), opn = pp.hidden; pp.hidden = !opn; b.setAttribute("aria-expanded", opn ? "true" : "false"); if (opn) setTimeout(function () { document.addEventListener("click", function cl(ev) { if (!ev.target.closest(".mw-morewrap")) { pp.hidden = true; b.setAttribute("aria-expanded", "false"); } document.removeEventListener("click", cl); }); }, 0); return; }
      if (a === "stats" || a === "archive") { var pp2 = bar.querySelector(".mw-pop"); if (pp2) pp2.hidden = true; }
      if (a === "stats") statsModal(g);
      if (a === "help") modal("How to play", mascotHelp(g) + helpList(g.help || []) + (g.helpQuip ? '<p style="margin:0;color:var(--muted)">' + g.helpQuip + "</p>" : "") + PLAYROW.replace("Let\u2019s play", "Back to the game"));
      if (a === "archive") { if (window.MW_openArchive) window.MW_openArchive(); }
    });
    document.body.insertBefore(bar, document.body.firstChild);
    root.removeAttribute("data-pre"); // headkit's inline theme script reserves the bar's space until now
    navWire(bar);
  }

  var CD_F = null;
  function countdown() {
    try {
      if (!CD_F) CD_F = new Intl.DateTimeFormat("en-GB", { timeZone: "Australia/Sydney", hour: "2-digit", minute: "2-digit", second: "2-digit", hour12: false });
      var p = CD_F.format(new Date()).split(":").map(Number);
      var left = 86400 - ((p[0] % 24) * 3600 + p[1] * 60 + p[2]);
      var h = Math.floor(left / 3600), m = Math.floor(left % 3600 / 60), sec = left % 60;
      return h ? h + "h " + m + "m" : m + "m"; // 4 Dec 2026: no leading zero, so the meta row fits one line
    } catch (e) { return "at midnight"; }
  }

  // ---------- hub ----------
  function wotw() { var a = document.getElementById("mw-wotw"); if (!a || !window.fetch) return;
    fetch("/words/current.json").then(function (r) { return r.json(); }).then(function (w) { a.href = "/words/#" + w.slug; a.innerHTML = '<span>\ud83d\udcd6 Word of the week</span><b></b><i></i>'; a.querySelector("b").textContent = w.word; a.querySelector("i").textContent = "literally \u2018" + w.literal + "\u2019 \u2192"; a.hidden = false; }).catch(function () {}); }
  var BAND2 = !/[?&]bandmasc=0/.test(location.search); // game symbol + mascot side by side on cards (?bandmasc=0 to compare without)
  function hub() { setTimeout(social, 0); setTimeout(function () { try { liveShow(); } catch (e) {} }, 50); 
    topBar(null);
    var today = sydToday(), dow = new Date(dayNum(today) * 864e5).getUTCDay();
    var main = document.getElementById("hub");
    function card(g) {
      var st = g.live ? readStats(g) : null;
      var status = !st ? "" : st.done ? (st.win ? "Solved. Smug. " : "Done. Humbled. ") + (st.s.streak ? "&middot; Streak <b>&#128293; " + st.s.streak + "</b>" : "") : st.s.streak ? "Streak <b>&#128293; " + st.s.streak + "</b>" : "";
      var btn = !g.live ? (g.from ? "From " + nice(g.from, { weekday: "short", day: "numeric", month: "short" }) : SOON[(MW_GAMES.indexOf(g) + dayNum(today)) % SOON.length]) : st && st.done ? "Review" : "Play";
      var tag = g.live ? "a" : "div", med = false; // medical-only games are filtered out of Normie mode entirely
      return "<" + tag + ' class="card' + (g.live ? "" : " soon") + (med ? " medonly" : "") + (g.featured ? " feature" : "") + (st && st.done ? " done" : "") + '" data-g="' + g.id + '" style="--accent:' + accentOf(g) + '"' + (g.live ? ' href="' + g.path + '"' : "") + ">" +
        '<div class="band' + (BAND2 && window.MW_MASCOTS && MW_MASCOTS[g.id] ? " band2" : "") + '">' + (BAND2 && window.MW_MASCOTS && MW_MASCOTS[g.id] ? (g.icon ? '<span class="b2i">' + g.icon + "</span>" : "") + mascImg(g.id, "", 64, "band-masc") : st && st.done && window.MW_MASCOTS && MW_MASCOTS[g.id] ? mascImg(g.id, "", 64, "band-masc") : g.icon) + (st && st.done ? '<span class="tick" aria-label="Done today">\u2713</span>' : "") + "</div>" +
        '<div class="cbody">' +
        '<h2 class="name">' + g.name + "</h2>" + (med ? '<span class="mw-medtag">\ud83e\ude7a Medical only</span>' : g.nmode ? '<span class="mw-npill">\ud83d\ude42 Normie</span>' : "") + (!g.weekly && !g.dailyLine && diffFor(g, today, dow) === "Einstein" && g.live ? '<span class="pill ein einc">' + EIN + " Einstein day</span>" : "") + (g.kind ? '<p class="kind">' + g.kind + "</p>" : "") + (g.weekly ? '<span class="pillrow">' + (g.relday && g.relday.indexOf("&") > 0 ? "" : '<span class="pill wk">Weekly</span>') + (g.relday ? '<span class="pill wk day">' + g.relday + "</span>" : "") + "</span>" : "") + (function (s) { return s && g.live ? '<span class="pill wk sup">' + s.short + "</span>" : ""; })(spNow(g, today, dow)) + '<p class="tag">' + g.tagline + "</p>" +
        '<div class="cfoot"><span class="play">' + btn + '</span><span class="status">' + status + "</span></div>" + "</div></" + tag + ">";
    }
    // Start here: today's 3 (MW_START in games.js), topped up from MW_ORDER if one is missing in this mode.
    function homeTop() {
      var H = window.MW_HOME || {}, line = (NORMIE ? H.taglineN : H.tagline) || (NORMIE ? "Free daily puzzles. No medicine required." : "Free daily medical puzzles, made by a GP.");
      return '<section class="mw-top" id="puzzles"><div class="mt-meta"><span class="mt-day">' + nice(today, { weekday: "short", day: "numeric", month: "short" }) + '</span><span class="pill daypill d-' + DIFF[dow] + '">' + DIFF[dow] + '</span><span class="nextin">New <b id="mw-count">' + countdown() + '</b></span>' +
        // 14 Dec 2026 (owner): the puzzle counter rides on the date line, pushed to the right.
        // 15 Dec 2026 (owner): the streak pill moved down to sit left of My stats above the grid.
        '<span class="mt-r"><span class="mw-live" hidden></span></span></div>' +
        // 18 Dec 2026 (owner): the tagline only lived in the footer and the search snippet, so nobody
        // who landed on the home page ever read it. It sits above the headline now.
        '<div class="mt-head"><h1>' + line + "</h1>" + (NORMIE ? normImg("mt-norm", 52) : '<a class="mt-cats" href="/basil-clover/" aria-label="Basil + Clover arcade game"><img src="/assets/mascots/basil.svg?v=2" alt="" width="54" height="70"><img src="/assets/mascots/clover.svg?v=1" alt="" width="52" height="68"></a>') + "</div>" +
        monthArc() +
        "</section>"; // the day's quip line and the Einstein badge count moved off the home page (24 Nov 2026; badges live on My stats)
    }
    // 13 Dec 2026 (owner): the small named icon row is gone and the hero button is now the first tile in the
    // puzzle grid, the same square as every game. One section, one heading, nothing repeated.
    // One tap into the whole run (4 Dec 2026): first unfinished game in play order; Next on each game walks the rest.
    // Monthly theme arcs. Toxicology December and Tropical January already run through the
    // puzzles themselves; this is the line that tells players the month has a shape.
    // 20 Dec 2026 (owner): added after we found the arc was invisible on the site.
    // 21 Dec 2026 (owner): all twelve months now have an arc, each anchored to real world health days
    // that month so the theme never looks arbitrary. Evergreen: the names stay and the content rotates
    // every few years. The href is the best landing page the site actually has for that theme.
    var MONTH_ARC = {
      1: { t: "\ud83e\udd93 Zebra February", d: "Rare diseases, odd presentations and the cases nobody forgets.", href: "/dxtective/" },
      2: { t: "\ud83e\udde0 Head to Toe March", d: "Brain, ears, eyes: the senses and the organ behind them.", href: "/anatomegaly/" },
      3: { t: "\ud83e\udd9f Outbreak April", d: "Vaccines, epidemics and the diseases we nearly beat.", href: "/conditions/" },
      4: { t: "\ud83e\ude7a The People Who Treat You", d: "Midwives, nurses, GPs, paramedics, and what each actually does.", href: "/doctors/" },
      5: { t: "\ud83c\udf7d\ufe0f Inside Out June", d: "Gut, food, blood and what goes in.", href: "/panelysis/" },
      6: { t: "\ud83d\ude91 Emergency July", d: "The first ten minutes: drowning, trauma, poisoning, resuscitation.", href: "/dxtective/" },
      7: { t: "\ud83e\uddb7 Bits We Ignore August", d: "Teeth, feet, skin and speech: the parts with no specialty glamour.", href: "/conditions/" },
      8: { t: "\ud83d\udc8a Pharmacy September", d: "What the drug does, what it also does, and what it does with the others.", href: "/medicines/" },
      9: { t: "\ud83d\ude34 Lights Out October", d: "Anaesthesia, sleep, pain and the end of life.", href: "/conditions/" },
      10: { t: "\u26a1 Pictures and Particles", d: "Imaging, radiation and resistance: medicine\u2019s machines.", href: "/opacitis/" },
      11: { t: "\ud83e\uddea Toxicology December", d: "A poisoning a day, all month.", href: "/toxiquest/" }
    };
    function monthArc() {
      if (NORMIE) return "";
      var a = MONTH_ARC[new Date().getMonth()]; if (!a) return "";
      // 21 Dec 2026 (owner): on the full-moon day (player's local date) the banner points to Lunicorn instead.
      if (window.MW_FULLMOON && MW_FULLMOON(new Date())) {
        // 22 Dec 2026 (owner): match the game's own heading (same rules as lunicorn/lunicorn.js mode()).
        var now = new Date(), ld = now.getFullYear() + "-" + ("0" + (now.getMonth() + 1)).slice(-2) + "-" + ("0" + now.getDate()).slice(-2);
        var SUPER = ["2026-11-25", "2026-12-24", "2027-01-22", "2028-02-11", "2028-03-11", "2029-03-01", "2029-04-28", "2030-04-18", "2030-05-17", "2030-06-16"];
        var near = function (L) { return L.some(function (e) { return Math.abs(Date.parse(e) - now.getTime()) < 1.5 * 864e5 && new Date(Date.parse(e)).toDateString() === now.toDateString(); }); };
        var ECL = ["2028-12-31T16:52Z", "2029-06-26T03:22Z", "2029-12-20T22:42Z", "2032-04-25T15:13Z", "2032-10-18T19:02Z", "2033-04-14T19:13Z", "2033-10-08T10:55Z"];
        var PART = ["2027-02-20T23:13Z", "2027-07-18T16:03Z", "2027-08-17T07:14Z", "2028-01-12T04:13Z", "2028-07-06T18:20Z"];
        var blueMo = false; for (var dd = 1; dd < now.getDate() - 1; dd++) if (MW_FULLMOON(new Date(now.getFullYear(), now.getMonth(), dd, 12))) blueMo = true; // an earlier full moon this month
        var lab = "\ud83e\udd84 Lunicorn: full moon today", si = SUPER.indexOf(ld);
        if (near(ECL)) lab = "\ud83d\udd34 Blood Moon Lunicorn today";
        else if (blueMo) lab = "\ud83d\udd35 Blue Moon Lunicorn today";
        else if (near(PART)) lab = "\ud83c\udf12 Eclipse Lunicorn today";
        else if (si >= 0) lab = "\ud83c\udf15 Supermoon Lunicorn: Ziggy goes " + (si % 2 ? "red" : "blue");
        return '<a class="mt-arc" href="/lunicorn/"><b>' + lab + '</b> <span>Ziggy\u2019s full-moon game, today only. Back to ' + (MONTH_ARC[new Date(now.getTime() + 864e5).getMonth()] || a).t.replace(/^\S+\s/, "") + ' tomorrow.</span></a>';
      }
      return '<a class="mt-arc" href="' + a.href + '"><b>' + a.t + '</b> <span>' + a.d + '</span></a>';
    }
    function playLeft() { var all = runGames(); return all.filter(function (g) { var r = readStats(g); return !(r && r.done); }); }
    function undone(list) { return list.filter(function (g) { var r = readStats(g); return !(r && r.done); }); }
    // tile 1 of a run's grid: start it, or carry on where you left off. One per run (22 Dec 2026).
    function playTileFor(list) {
      var left = undone(list);
      if (!list.length || !left.length) return "";
      var first = left.length === list.length;
      return '<a class="tl tl-play" href="' + left[0].path + '?play"><span class="tl-ic"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.2 19 12 8 18.8Z" fill="currentColor"/></svg></span>' +
        "<b>" + (first ? "Play all " + list.length : "Keep going") + "</b><small>" + (first ? "In order" : left.length + " left") + "</small></a>";
    }
    function playTile() { return playTileFor(runGames()); }

    // 9 Dec 2026 (owner): finishing the day used to end on "See you at midnight", which is a dead end and no reward.
    // Now a proper finish card: the sweep, how many days running, and three ways to keep playing.
    var ARCH_OK = ["anatomegaly", "arrhythmix", "comorbix", "cryptogenic", "cryptoplexy", "dx", "dxtective", "glimpsis",
      "grand-rounds", "gridectomy", "linkase", "morphemia", "opacitis", "panelysis", "sensitosis", "suturix", "triviosis",
      "wordemic", "zebritis"]; // games with an archive/ page (keep in step with the folders)
    function randomArchive() {
      var ids = ARCH_OK.filter(function (id) { return (window.MW_GAMES || []).some(function (g) { return g.id === id && g.live && inMode(g); }); });
      if (!ids.length) ids = ARCH_OK;
      return "/" + ids[Math.floor(Math.random() * ids.length)] + "/archive/";
    }
    function doneCard(n) {
      var run = threeRun(), sk = siteStreak().n;
      var sub = "All " + n + " done today." + (run > 1 ? " " + run + " days running." : sk > 1 ? " " + sk + "-day streak intact." : "");
      return '<div class="t3-done"><p class="t3-done-h">\u2705 ' + (NORMIE ? "Clean sweep" : "Ward round complete") + "</p>" +
        '<p class="t3-done-s">' + sub + "</p>" +
        '<div class="t3-done-b">' +
          '<a href="' + randomArchive() + '">\ud83d\uddc4\ufe0f Play a past puzzle</a>' +
          '<a href="/medical-games/#labs">\ud83e\uddea Labs</a>' +
          '<a href="/medical-games/#arcade">\ud83d\udd79\ufe0f Arcade</a>' +
        "</div>" +
        '<p class="t3-done-n">Five past puzzles in a day earns the Archive Diver badge.</p></div>';
    }

    function pearl() { // one-minute pearl (assets/pearls.js); December = Toxicology December. Medical mode only.
      var P = window.MW_PEARLS; if (!P || NORMIE) return "";
      var d = new Date(), dec = d.getMonth() === 11, doy = Math.floor((d - new Date(d.getFullYear(), 0, 0)) / 864e5);
      var p = dec ? P.december[(d.getDate() - 1) % P.december.length] : P.general[doy % P.general.length], key = today;
      var seen = get("mw-pearls", []) || []; if (seen.indexOf(key) < 0) { seen.push(key); set("mw-pearls", seen.slice(-400)); }
      if (dec) { var td = get("mw-toxdec", []) || []; if (td.indexOf(key) < 0) { td.push(key); set("mw-toxdec", td); } }
      return '<section class="mw-pearl' + (dec ? " tox" : "") + '" aria-labelledby="mw-pearl-h"><p class="mw-pearl-k">' + (dec ? "\ud83e\uddea Toxicology December \u00b7 Day " + d.getDate() + " of 31" : "\ud83d\udca1 One-minute pearl") + '</p>' +
        '<h2 id="mw-pearl-h">' + p[0] + "</h2><p>" + p[1] + "</p>" + (p[3] || p[2] ? '<p class="mw-pearl-l">' + (p[3] ? '<a href="' + p[3] + '">Read the fact sheet &rarr;</a>' : "") + (p[2] ? '<a href="' + p[2] + '">Test yourself &rarr;</a>' : "") + "</p>" : "") + "</section>";
    }
    function modeCta() { // bottom-of-home switch between Medical and Normie
      if (NORMIE_FROZEN) return "";
      return NORMIE
        ? '<a class="mw-modecta" href="/?mode=medical"><span>\ud83e\ude7a</span><b>Want the medical versions?</b> Switch back to Medical mode &rarr;</a>'
        : '<a class="mw-modecta" href="/?mode=normie"><span>\ud83d\ude42</span><b>Not a medical person?</b> Try Normie mode: the same daily games, zero medicine &rarr;</a>';
    }
    function homeBottom() {
      var H = window.MW_HOME; if (!H) return "";
      return H.sections.map(function (sec) {
        return '<section class="sec" id="' + sec.id + '"><div class="sec-head"><h2>' + sec.title + "</h2>" + (sec.note ? "<span>" + sec.note + "</span>" : "") + '</div><div class="' + (sec.items.every(function (it) { return it.ic; }) ? "tl-grid" : "sgrid") + '">' +
          sec.items.map(function (it) {
            // Items with a mascot render as puzzle-size tiles (27 Nov 2026), the rest as text cards.
            if (it.ic) return '<a class="tl" href="' + it.href + '" title="' + it.text.replace(/"/g, "&quot;") + '" style="--accent:' + (it.ac || "#5B3FA0") + '"><span class="tl-tag">' + it.tag + '</span><span class="tl-ic"><img src="' + it.ic + '" alt="" width="46" height="46" loading="lazy"></span><b>' + it.title + "</b><small>" + (it.k || "") + "</small></a>";
            return '<a class="scard" href="' + it.href + '"><span class="stag">' + it.tag + "</span><b>" + it.title + "</b><p>" + it.text + "</p></a>";
          }).join("") + "</div></section>";
      }).join("");
    }
function arcadeCards() { // the three arcade games, one card each (own "Arcade" row on the home grid)
      var dk = root.getAttribute("data-theme") === "dark";
      return ARCADE.map(function (a) {
        var m = a[0] === "basil-clover" ? '<span class="arc-m2"><img src="/assets/mascots/basil.svg?v=2" alt="" width="46" height="60"><img src="/assets/mascots/clover.svg?v=1" alt="" width="44" height="58"></span>' : '<img class="band-masc" src="/assets/mascots/' + a[0] + '.svg?v=1" alt="" width="64" height="64" decoding="async">';
        return '<a class="card house bonus arc" data-g="' + a[0] + '" href="/' + a[0] + '/" style="--accent:' + (dk ? a[5] : a[4]) + '"><div class="band">' + m + '</div><div class="cbody"><h2 class="name">' + a[1] + '</h2><p class="kind">Bonus arcade game</p><p class="tag">' + a[3] + '</p><div class="cfoot"><span class="play">Play</span></div></div></a>';
      }).join("");
    }
    function bonusCard() {
      return '<a class="card house bonus" href="/basil-clover/" style="--accent:' + (root.getAttribute("data-theme") === "dark" ? "#8EB8E8" : "#2B5E80") + '"><div class="band"><span style="display:inline-flex;align-items:flex-end;gap:0"><img src="/assets/mascots/basil.svg?v=2" alt="" width="38" height="50" style="width:38px;height:50px;object-fit:contain"><img src="/assets/mascots/clover.svg?v=1" alt="" width="36" height="47" style="width:36px;height:47px;object-fit:contain;margin-left:-5px"></span></div><div class="cbody"><h2 class="name">Basil + Clover</h2><p class="kind">Bonus arcade game</p><p class="tag">Basil kicks. Clover eats. Nothing is safe.</p><div class="cfoot"><span class="play">Play</span></div></div></a>';
    }
    // Health self-checks, near the top of the home page (Medical mode only).
    function healthLinks() {
      return ""; // paused: health check stays in Tools only (beta)
      if (NORMIE) return "";
      return '<nav class="mw-hc" aria-label="Health checks"><a class="mw-hc-main" href="/tools/health-check/"><span><small>What health checks do I need?</small><b>Health check by age</b></span><i aria-hidden="true">\u2192</i></a>' +
        '<a href="/mental-health-check/"><span><small>How are you going?</small><b>Mental health check</b></span><i aria-hidden="true">\u2192</i></a></nav>';
    }
    // Non-game links: a slim strip under the game sections.
    function house() {
      var h = MW_SITE.house, dk = root.getAttribute("data-theme") === "dark";
      var nf = window.MW_FACTS ? Object.keys(MW_FACTS).filter(function (k) { return MW_FACTS[k].k === "fact"; }).length : 0;
      // 27 Nov 2026: same tile size and icon box as the puzzle grid
      function it(href, ext, acc, svg, b, sm) { return '<a class="tl" href="' + href + '"' + (ext ? ' target="_blank" rel="noopener"' : "") + ' style="--accent:' + acc + '"><span class="tl-ic"><svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + svg + "</svg></span><b>" + b + "</b><small>" + sm + "</small></a>"; }
      return '<nav class="tl-grid mw-strip-t" aria-label="More from Malady Wise">' +
        (NORMIE ? "" : it("/quizzes/", 0, dk ? "#E59AB8" : "#B23A6F", '<path d="M10 10h28v22H22l-8 7v-7h-4z"/><path d="M20 18a4 4 0 1 1 5 4v2M25 28v.5"/>', "Practice quizzes", "Anatomy, ECG, X-ray")) +
        (NORMIE ? "" : it("/conditions/", 0, dk ? "#6FB7A8" : "#2E7D6B", '<path d="M14 6h16l8 8v28H14z"/><path d="M30 6v8h8M20 24h12M20 31h12"/>', "Health guides", (nf ? nf + " " : "") + "fact sheets")) +
        (h ? it(h.href, 1, dk ? h.accentDark : h.accent, '<path d="M8 20v8h6l14 9V11L14 20H8z"/><path d="M34 18a8 8 0 0 1 0 12M38 13a14 14 0 0 1 0 22"/>', h.name, "@MaladyWise on X") : "") +
        it("https://ko-fi.com/maladywise", 1, dk ? "#D9A066" : "#A8642A", '<path d="M8 18h26v10a10 10 0 0 1-10 10h-6A10 10 0 0 1 8 28z"/><path d="M34 20h3a5 5 0 0 1 0 10h-3M16 6c0 3 2 3 2 6M24 6c0 3 2 3 2 6"/>', "Buy me a coffee", "Free, no ads") + "</nav>";
    }
    // Game sections (MW_HOME.groups). Games not in any group land in "More puzzles" so nothing goes missing.
    var GROUPS = (window.MW_HOME && MW_HOME.groups) || [];
    function sections(skip) {
      var all = order().filter(function (g) { return skip.indexOf(g.id) < 0; }), used = {};
      var html = GROUPS.map(function (G) {
        var cards = all.filter(function (g) { return G.games && G.games.indexOf(g.id) >= 0; });
        cards.forEach(function (g) { used[g.id] = 1; });
        var extra = G.arcade ? arcadeCards() : "";
        if (!cards.length && !extra) return "";
        var cnt = cards.length + (extra ? ARCADE.length : 0);
        return '<section class="gsec' + (cnt <= 2 ? " sm" : "") + '" data-c="' + cnt + '" style="--n:' + (cnt <= 6 ? Math.max(3, cnt) : Math.ceil(cnt / 2)) + '" id="g-' + G.id + '"><div class="gsec-h"><h2>' + (NORMIE && G.tn ? G.tn : G.t) + "</h2><span>" + (NORMIE && G.dn ? G.dn : G.d || "") + '</span></div><div class="grid">' + cards.map(card).join("") + extra + "</div></section>";
      }).join("");
      var left = all.filter(function (g) { return !used[g.id]; });
      if (left.length) html += '<section class="gsec" id="g-more"><div class="gsec-h"><h2>More puzzles</h2><span>Fresh off the ward.</span></div><div class="grid">' + left.map(card).join("") + "</div></section>";
      // desktop layout: small sections (1-2 games) share a row; spans set so a row is always filled
      var sm = (html.match(/class="gsec sm"/g) || []).length, k = 0;
      html = html.replace(/class="gsec sm"/g, function () { var i = k++, full = sm - sm % 3, rest = sm % 3, span = i < full ? 2 : rest === 1 ? (sm === 1 ? 6 : 3) : 3; if (rest === 1 && sm > 1 && i >= full - 3) span = 3; return 'class="gsec sm" data-span="' + span + '"'; });
      return '<div class="gsecs">' + html + "</div>";
    }

    // Compact game tiles (new home layout): mascot, name, short kind, small tag. Today's 3 are skipped.
    function shortDay(r) { var d = r.split(/\s*[&,]\s*/).map(function (x) { return x.slice(0, 3); }); return d.join(d.length > 2 ? "\u00b7" : " + "); } // three days fit the tile tag only without the spaces
    function tile(g, chip) {
      var st = g.live ? readStats(g) : null, dn = st && st.done, sp = g.live && spNow(g, today, dow);
      var off = !!(g.live && (g.weekly || (g.store && g.store.weekly)) && !openToday(g)); // weekly game, not its day
      var tag = sp ? sp.short : g.weekly ? (g.relday ? shortDay(g.relday) : "Weekly") : g.live && !g.dailyLine && diffFor(g, today, dow) === "Einstein" ? EIN : !g.live ? "Soon" : "";
      var t = g.live ? "a" : "div";
      return "<" + t + ' class="tl' + (dn ? " done" : "") + (off ? " tl-off" : "") + (g.live ? "" : " soon") + '" data-g="' + g.id + '" style="--accent:' + accentOf(g) + '"' + (g.live ? ' href="' + g.path + '"' : "") + ">" +
        // 13 Dec 2026: the bare Einstein atom meant nothing on its own, so it carries a label now
        (tag ? '<span class="tl-tag"' + (tag === EIN ? ' title="Einstein day" aria-label="Einstein day"' : "") + ">" + tag + "</span>" : "") + '<span class="tl-ic">' + ((window.MW_MASCOTS && MW_MASCOTS[g.id]) || g.id === "toxiquest" ? mascImg(g.id, "", 46) : (g.icon || "")) + (dn ? '<span class="tick" aria-label="Done today">✓</span>' : "") + "</span>" +
        "<b>" + g.name + "</b><small>" + (g.kind || "") + "</small>" + (chip || "") + "</" + t + ">";
    }
    // Games the player has hidden (mw-hide-games). They move to the "Hidden games" section below Arcade and can be shown again.
    // 4 Dec 2026: the hide-games feature was removed. Every daily game shows in the one list.
    // 5 Dec 2026: Mergeon and Basil + Clover stay in the one list, pinned to the end, and never rank for a heat badge.
    function isPinned(id) { return (window.MW_PINNED || []).indexOf(id) > -1; }
    var LABSTAG = window.MW_LABSTAG || [];
    // the Labs tag already says these sit outside the run, so the line says what the game is
    var LABBLURB = { nomulous: "Eponyms", triagic: "Sort the waiting room", bunkemia: "Myth or medicine" };
    // 25 Dec 2026 (owner): "Move GP school and Mergeon to the end of the daily games list but
    // don't include in the daily run. Move nomulous, triagic and bunkemia to this section too
    // so they are visible but not part of the daily run. Put a labs label on them."
    // These are not in the grid's own list: Arcade was split out on 8 December and Labs games
    // belong to the Labs run, so they have to be added rather than sorted into place.
    // 26 Dec 2026 (owner): the chequered end-of-run tile is gone. These five just sit on the
    // end of the list, still outside the daily run.
    function afterRun() {
      if (NORMIE) return "";
      var out = "";
      // Labs games are not in MW_GAMES; they live in LABS_PAGES as [id, name, path].
      LABSTAG.forEach(function (id) {
        var lp = LABS_PAGES.filter(function (x) { return x[0] === id; })[0];
        if (!lp) return;
        out += '<a class="tl tl-lab tl-after" href="' + lp[2] + '"><span class="tl-ic">' +
          '<img src="/assets/mascots/' + id + '.svg" width="34" height="34" alt="" loading="lazy"></span>' +
          "<b>" + esc2(lp[1]) + "</b><small>" + (LABBLURB[id] || "Outside the daily run") + "</small></a>";
      });
      extraList().forEach(function (x) {
        // 26 Dec 2026 (owner): Mergeon is an arcade game sitting in this tail, so it says so,
        // the way the Labs games do.
        // 27 Dec 2026 (owner): Triagic joins it. It is a real-time shift with a random deck and a
        // personal best, not a daily puzzle, so it belongs here with Mergeon rather than in the
        // daily grid: it is on the home page and reachable, but out of the streak and the count.
        if (x[0] !== "mergeon" && x[0] !== "triagic") return;
        out += extraTile(x, (get("mw-tdone", {}) || {})[x[0]] === sydToday(),
          '<span class="tl-chip">Arcade</span>');
      });
      // GP School is not a puzzle at all, so it gets its own purple tile rather than a chip.
      out += '<a class="tl tl-after tl-gp" href="/gp-school/"><span class="tl-ic">' +
        '<img src="/assets/mascots/gpschool.svg" width="34" height="34" alt="" loading="lazy"></span>' +
        '<b>GP School</b><small>Free GP training</small></a>';
      return out;
    }

    function tiles(skip) {
      // 5 Dec 2026 (owner): weekly games (Arrhythmix and friends) stay on the grid every day, dimmed
      // and tagged with the days they run, instead of vanishing. Players asked where the ECG went.
      var list = order().filter(function (g) { return skip.indexOf(g.id) < 0; });
      // Popular today (24 Nov 2026): sort by today's finishes in this mode (live counts, cached on this device so the
      // page doesn't jump). Early in the day (under HOT_MIN finishes) use yesterday's ranking; with no data at all,
      // the old order with Zebritis first. Games this player has done still sink to the end.
      // Extra daily games (Nomulous) and open timed games (Triagic etc.) are in the same mix; with no data, timed games lead.
      var tdone = get("mw-tdone", {}) || {};
      var t3ids = startIds().map(function (o) { return o.g.id; });
      var items = timedList(true).filter(function (h) { return t3ids.indexOf(h[0]) < 0; }).map(function (h) { return { id: h[0], done: tdone[h[0]] === sydToday(), live: true, h: h }; })
        .concat(list.map(function (g) { return { id: g.id, done: !!(readStats(g) || {}).done, live: !!g.live, g: g, off: !!g.weekly && !relToday(g) }; }));
      // 8 Dec 2026 (owner): arcade games have their own section now, so they are no longer mixed into the daily grid.
      items.forEach(function (it, i) { it.i = i; });
      // 5 Dec 2026 (owner): order by how popular each game has been over the past week (or month
      // before a week has enough volume). No data yet: the fixed MW_ORDER play order.
      var pop = popRank(), pc = function (it) { return pop ? pop[it.id] || 0 : 0; };
      items.sort(function (a, b) {
        return (isPinned(a.id) - isPinned(b.id)) || (a.done - b.done) ||
               (pop ? pc(b) - pc(a) : 0) || (a.i - b.i);
      }); // Mergeon and Basil + Clover always last
      // 14 Dec 2026 (owner): then lift the game of the day to 4th, behind Dxtective, Wordemic and Wordemic Long.
      // Only while it is unplayed, so a finished one still sinks to the bottom with the rest.
      (function () {
        var d = dayGameId(); if (!d) return;
        var at = -1;
        for (var i = 0; i < items.length; i++) if (items[i].id === d) { at = i; break; }
        if (at > 3 && !items[at].done && !isPinned(items[at].id)) items.splice(3, 0, items.splice(at, 1)[0]);
      })();
      // 5 Dec 2026 (owner): the flame badges are gone. One badge only: the game of the day for this weekday.
      var BADGE = {}, dgid = dayGameId();
      if (dgid && items.some(function (it) { return it.id === dgid && it.live; })) BADGE[dgid] = ["\u2b50", "Game of the day", "gotd"];
      if (!items.length) return "";
      function chip(b) { return '<span class="tl-hot ' + b[2] + '" title="Today\u2019s headline puzzle">' + b[0] + " " + b[1] + "</span>"; }
      var all = runGames(), swept = all.length && !playLeft().length;
      return '<section class="tls" id="g-more" aria-labelledby="t3h"><div class="t3-head"><h2 id="t3h">Today\u2019s Puzzles</h2><span class="t3-right">' + streakPill() + '<a class="mw-mestat" href="/me/">\ud83c\udfc5 My stats</a></span></div>' +
        (swept ? doneCard(all.length) : "") +
        // 25 Dec 2026 (owner): a chequered flag closes the daily run. Everything after it -
        // the Labs games, Mergeon, Basil + Clover and GP School - is there to be seen and
        // played, but is not part of today's run and does not count towards finishing it.
        '<div class="tl-grid">' + playTile() + items.map(function (it) {
          var bd = BADGE[it.id], c = bd ? chip(bd) : "", h = it.g ? tile(it.g, c) : it.h ? timedTile(it.h, true, it.done, c) : extraTile(it.x, it.done, c);
          return bd ? h.replace('class="tl', 'class="tl tl-' + bd[2]) : h;
        }).join("") + hiddenTiles(false) + afterRun() + "</div></section>"; // closed timed games sit at the end with their HIDDEN stamp (24 Nov 2026)
    }
    // Daily games that aren't in MW_GAMES yet (Medical only). Shown at the end of the grid; can be hidden like the rest.
    var EXTRA = [["mergeon", "Mergeon", "mergeon", "Organ merge game", "#5E7A2E", "#A8C77A", "all", "Sea creature merge game"], ["triagic", "Triagic", "triagic", "ED triage game", "#B3261E", "#FF8A80", "all"], ["basil-clover", "Basil + Clover", "basil", "Cat chaos", "#2B5E80", "#8EB8E8", "all"]]; // 29 Nov 2026: arcade games are normal tiles now (Nomulous moved to Labs 26 Nov)
    function extraList() { return EXTRA.filter(function (x) { return !(NORMIE && x[6] !== "all"); }); }
    function extraTile(x, done, chip) {
      var dk = root.getAttribute("data-theme") === "dark";
      return '<a class="tl' + (done ? " done" : "") + '" data-g="' + x[0] + '" href="/' + x[0] + '/" style="--accent:' + (dk ? x[5] : x[4]) + '"><span class="tl-ic"><img src="/assets/mascots/' + x[2] + '.svg" alt="" width="46" height="46" data-nolink>' + (done ? '<span class="tick" aria-label="Done today">\u2713</span>' : "") + '</span><b>' + x[1] + (x[6] === "all" ? "" : ' <i class="mw-beta">Beta</i>') + "</b><small>" + ((NORMIE && x[7]) || x[3]) + "</small>" + (chip || "") +
        "</a>";
    }
    function arcadeRow() {
      // One slim row (24 Nov 2026) instead of a full section with tiles.
      return '<section class="arc-slim" id="g-arcade"><span class="rd-k">Arcade · play all day</span><div class="arc-l">' + ARCADE.map(function (a) {
        var dk = root.getAttribute("data-theme") === "dark", ic = a[0] === "basil-clover" ? '<img src="/assets/mascots/basil.svg?v=2" alt="" width="46" height="46">' : '<img src="/assets/mascots/' + a[0] + '.svg?v=1" alt="" width="26" height="26">';
        var sub = { "basil-clover": "Cat chaos", stackulus: "Block stacker", mergeon: "Organ merge" }[a[0]] || "Arcade";
        return '<a class="arc-a" data-g="' + a[0] + '" href="/' + a[0] + '/" style="--accent:' + (dk ? a[5] : a[4]) + '">' + ic + "<b>" + a[1] + "</b><small>" + sub + "</small></a>";
      }).join("") + "</div></section>";
    }
    // 8 Dec 2026 (owner): the timed-games block (hiddenOpen, TIMED, launched) went with Triagic's 4pm gate.
    // Toxiquest and Lunicorn are ordinary daily games now; Lunicorn gates on moon:true in games.js.
    function timedList(openOnes) { return []; } // 4 Dec 2026: timed games archived; Toxiquest is a normal daily game
    function timedTile(h, on, done, chip) {
      var dk = root.getAttribute("data-theme") === "dark", inner = '<span class="tl-ic">' + h[2] + (done ? '<span class="tick" aria-label="Done today">\u2713</span>' : "") + "</span><b>" + h[1] + (h[0] === "dxtective-gauntlet" || launched(h[0]) ? "" : ' <i class="mw-beta">Beta</i>') + "</b><small>" + (on ? h[6] : h[3]) + "</small>" + (chip || "") + (on ? "" : '<span class="tl-stamp">Hidden</span>');
      return on ? '<a class="tl' + (done ? " done" : "") + '" data-g="' + h[0] + '" href="/' + h[0] + '/" style="--accent:' + (dk ? h[5] : h[4]) + '">' + inner + "</a>" : '<div class="tl tl-hid" style="--accent:' + (dk ? h[5] : h[4]) + '" aria-label="' + h[1] + ', hidden: ' + h[3] + '">' + inner + "</div>";
    }
    // Open timed games are ranked with the other daily puzzles (tiles); closed (stamped Hidden) ones go in Hidden games.
    function hiddenTiles(openOnes) { return timedList(openOnes).map(function (h) { return timedTile(h, openOnes, false, ""); }).join(""); }
    // Read this week (Medical only): newest deep dive, research week, Weekly Dose (data/home-reads.json) + next health day.
    function readsSlot() { return NORMIE ? "" : '<section class="rds-slim" id="mw-reads" hidden><span class="rd-k">This week</span><span class="rs-l"></span></section>'; }
    // One slim line (24 Nov 2026): newest deep dive, the Weekly Dose and the next health day, replacing the card grid and the separate news box.
    function fillReads() {
      var box = document.getElementById("mw-reads"); if (!box) return;
      function lk(href, ic, t) { return '<a href="' + esc2(href) + '"><span aria-hidden="true">' + ic + "</span> " + esc2(t) + "</a>"; }
      var R = null, D = null, n = 0;
      function done() {
        if (++n < 2) return;
        var a = [];
        if (R && R.deep) a.push(lk(R.deep.href, "\ud83d\udc27", R.deep.title));
        if (R && R.dose) a.push(lk(R.dose.href, "\ud83d\uddde\ufe0f", (/weekly dose/i.test(R.dose.title) ? R.dose.title : "Weekly Dose: " + R.dose.title)));
        if (D) a.push(lk("/days/", "\ud83d\udcc5", D.name.replace(/\s*\([^()]+\)\s*$/, "") + ", " + nice(D.dates[today.slice(0, 4)].start, { day: "numeric", month: "short" })));
        if (!a.length) return;
        box.querySelector(".rs-l").innerHTML = a.join(""); box.hidden = false;
      }
      fetch("/data/home-reads.json", { cache: "no-cache" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) { R = j; done(); }).catch(done);
      daysSoon().then(function (j) {
        var yr = today.slice(0, 4);
        D = ((j && j.days) || []).filter(function (x) { var d = x.dates && x.dates[yr]; return d && d.start > today && x.kind !== "month" && (x.priority || 9) <= 2 && (x.tags || []).indexOf("sensitive") < 0 && inRegion(regionOf(x)); })
          .sort(function (a, b) { return a.dates[yr].start < b.dates[yr].start ? -1 : a.dates[yr].start > b.dates[yr].start ? 1 : (a.priority || 9) - (b.priority || 9); })[0] || null;
        done();
      }).catch(done);
    }
    // Today's dose (Medical only): 1 news item, 1 useful thing, 1 zebra, from data/today-dose.json (written by the morning task).
    // Hidden when the file is more than a day old, so a missed morning never shows stale news.
    function todaySlot() { return NORMIE ? "" : '<section class="mw-today" id="mw-today" hidden></section>'; }
    function fillToday() {
      var box = document.getElementById("mw-today"); if (!box) return;
      fetch("/data/today-dose.json", { cache: "no-cache" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
        if (!j || !j.date || dayNum(today) - dayNum(j.date) > 1 || dayNum(j.date) > dayNum(today)) return;
        function row(k, ic, lab, o) {
          if (!o || !o.t) return "";
          var ext = /^https?:/.test(o.href || "");
          return '<li class="td-' + k + '"><span class="td-ic" aria-hidden="true">' + ic + '</span><span><span class="rd-k">' + lab + "</span>" +
            (o.href ? '<a href="' + esc2(o.href) + '"' + (ext ? ' target="_blank" rel="noopener"' : "") + "><b>" + esc2(o.t) + "</b></a>" : "<b>" + esc2(o.t) + "</b>") +
            "<small>" + esc2(o.x || "") + (ext && o.src ? " <i>(" + esc2(o.src) + ")</i>" : "") + "</small></span></li>";
        }
        var h = row("news", "\ud83d\uddde\ufe0f", "In the news", j.news) + row("useful", "\ud83d\udee0\ufe0f", "Useful", j.useful) + row("zebra", "\ud83e\udd93", "Zebra", j.zebra);
        if (!h) return;
        box.innerHTML = '<div class="t3-head"><h2>Today\u2019s dose</h2><span>Fresh every morning</span></div><ul>' + h + "</ul>";
        box.hidden = false;
      }).catch(function () {});
    }
    // This week's health news (Medical only): the latest Weekly Dose, below the games, styled like the health-day box.
    function newsSlot() { return NORMIE ? "" : '<section class="hday mw-news" id="mw-news" hidden></section>'; }
    function fillNews(R) {
      var box = document.getElementById("mw-news"); if (!box || !R || !R.dose) return;
      box.innerHTML = '<span class="rd-k">\ud83d\uddde\ufe0f This week in health news</span><h2>' + esc2(R.dose.title) + "</h2><p>" + esc2(R.dose.text) +
        ' News, new research, what\u2019s in the media and the weird stuff.</p><p><a class="hday-go" href="' + esc2(R.dose.href) + '">Read this week\u2019s news \u2192</a> <a class="hday-off" href="/zebra-mail/">All issues</a></p>';
      box.hidden = false;
    }
    // Labs tiles (8 Dec 2026, owner): shown as ordinary puzzle tiles, in their own section below the daily grid.
    var LABS = [["sensitosis", "Sensitosis", "sensitosis", "/sensitosis/", "#7A2E5C", "#EBA0C5", "Test accuracy"], 
      ["fridaemia", "Fridaemia", "layla", "/fridaemia/", "#8A5A00", "#F2C46B", "The 5pm inbox"],
      ["gaslitis", "Gaslitis", "gaslitis", "/lab/gaslitis-r8q/", "#9A3B6B", "#EBA0C5", "Role reversal"],
      // 10 Dec 2026 (owner): the archived games moved to Labs
      ["fittula", "Fittula", "fittula", "/fittula/", "#2E6B7D", "#8FC6D8", "Fill-in, no clues"],
      ["cluetaneous", "Cluetaneous", "cluetaneous", "/cluetaneous/", "#7A4A80", "#D3A8DC", "One cryptic clue"],
      ["acrostasis", "Acrostasis", "acrostasis", "/acrostasis/", "#8A5A2B", "#E0B183", "Medical acrostic"],
      ["cryptogenic", "Cryptoplexy", "cryptogenic", "/cryptoplexy/", "#4A3480", "#CFC6E3", "Monthly cryptic"],
      ["dxtective-gauntlet", "Dx Gauntlet", "dx", "/dxtective-gauntlet/", "#4A3480", "#B9A6E8", "10 cases, no slips"],
      ["dactylosis", "Dactylosis", "dactylosis", "/dactylosis/", "#B4452F", "#F59A80", "Fingerspelling"]
    ];
    var ARCADE_T = [
      ["basil-clover", "Basil + Clover", "basil", "/basil-clover/", "#2B5E80", "#8EB8E8", "Cat chaos"],
      ["mergeon", "Mergeon", "mergeon", "/mergeon/", "#5E7A2E", "#A8C77A", "Organ merge"],
      ["stackulus", "Stackulus", "stackulus", "/stackulus/", "#4A3480", "#B9A6E8", "Block stacker"],
      ["triagic", "Triagic", "triagic", "/triagic/", "#B3261E", "#FF8A80", "ED triage"]
    ];
    // 22 Dec 2026 (owner): Crosswords, its own section with its own play button, above Arcade.
    // 24 Dec 2026 (owner): the home page now shows the whole site, not only the games.
    // Before this it held puzzles, arcade, Labs, GP School and the newsletter, and nothing else:
    // 454 fact sheets, 129 medicines, 94 quizzes, 62 signs, 24 printables and 23 deep dives were
    // reachable only through the menu. Labs alone took 738px of a 3,545px page for games getting
    // under 8 opens a day, so Arcade and Labs are now one line each and the space goes to the
    // sections below. Counts come from window.MW_COUNTS (_scripts/counts.py) so they cannot rot.
    function cnt(k) { var c = window.MW_COUNTS || {}; return c[k] || 0; }
    function cards(list) {
      return '<div class="hm-grid">' + list.map(function (x) {
        return '<a class="hm-c" href="' + x[0] + '"><b>' + x[1] + '</b><span>' + x[2] + "</span></a>";
      }).join("") + "</div>";
    }
    // 25 Dec 2026 (owner): "change Test what you know to Medical Quizzes - have squares for
    // each like the games but rotate through them". 26 Dec: five on desktop, six on a phone,
    // because a phone lays them out three to a row and six fills two rows cleanly while five
    // leaves a gap. Six are rendered and the last is hidden on wide screens, so the count
    // stays a CSS decision rather than a guess at the screen width in JS. The window moves on
    // by six a day, so a phone gets a wholly fresh set and a desktop never repeats one.
    // A fixed spread of accents for the quiz tiles, light and dark. Chosen to sit beside the
    // game tiles without repeating any one of them too closely.
    var QZ_HUE = [["#7A2E5C", "#EBA0C5"], ["#1F6F8B", "#7FC6DC"], ["#2E6B3A", "#8FD18A"],
                  ["#B5540C", "#F0A86A"], ["#4A3480", "#B9A6E8"], ["#8A5A00", "#F2C46B"],
                  ["#2B5E80", "#8EB8E8"], ["#5E7A2E", "#A8C77A"]];
    function hash32(t) { var h = 0, i; t = String(t || ""); for (i = 0; i < t.length; i++) { h = (h * 31 + t.charCodeAt(i)) >>> 0; } return h; }
    function dark() { try { return matchMedia("(prefers-color-scheme: dark)").matches; } catch (e) { return false; } }

    function quizRow() {
      if (NORMIE) return "";
      var all = window.MW_QUIZZES || [], n = cnt("quizzes");
      if (!all.length) return "";
      var SHOWN = 6;
      var day = Math.floor(Date.parse(sydToday() + "T00:00:00Z") / 864e5);
      var start = (day * SHOWN) % all.length;
      // Several quizzes legitimately share an organ (Brain and Dementia both use the
      // brain), and two of them landing side by side read as the same tile twice. Walk
      // the list from today's start and take the next quiz whose icon is not already in
      // this set, so a shown row never repeats an icon.
      var pick = [], used = {};
      for (var i = 0; i < all.length && pick.length < Math.min(SHOWN, all.length); i++) {
        var q = all[(start + i) % all.length];
        if (used[q.i]) continue;
        used[q.i] = 1;
        pick.push(q);
      }
      return '<section class="tls hm-sec" id="h-quiz"><div class="t3-head"><h2><a href="/quizzes/">Medical quizzes</a></h2><span>' +
        (n ? n + " quizzes" : "Quizzes") + ', untimed, with every answer explained.</span></div>' +
        '<div class="tl-grid qz-grid">' + (function () { var lastHue = -1; return pick.map(function (q, i) {
          // 28 Dec 2026 (owner): "put each organ on the quiz button within a square like the
          // daily puzzles". The icon sat bare; it now goes in the same .tl-ic rounded square the
          // game tiles use, tinted with an accent picked from the quiz's own name so a given
          // quiz always wears the same colour.
          // Step on if the hash lands on the colour the tile before it already took: two
          // identical squares side by side read as a mistake.
          var hi = hash32(q.u || q.n) % QZ_HUE.length;
          if (i && hi === lastHue) hi = (hi + 1) % QZ_HUE.length;
          lastHue = hi;
          var ac = QZ_HUE[hi];
          return '<a class="tl qz-tl' + (i >= 5 ? " qz-phone" : "") + '" href="' + q.u +
            '" style="--accent:' + (dark() ? ac[1] : ac[0]) + '">' +
            '<span class="tl-ic"><img src="' + q.i + '" width="40" height="40" alt="" loading="lazy"></span>' +
            // 2 Jan 2027 (owner): "add Quiz to the titles unless it won't fit on a single line".
            // The tile carries both names; fitQuizNames() measures and keeps the longer one
            // only when it fits, because whether it fits is a rendering question, not a
            // character count: "Lungs Quiz" fits and "Cholesterol Quiz" never will.
            '<b data-short="' + esc2(q.n) + '" data-long="' + esc2(/quiz(zes)?$/i.test(q.n) ? q.n : q.n + " Quiz") + '">' + esc2(/quiz(zes)?$/i.test(q.n) ? q.n : q.n + " Quiz") + "</b>" + (q.t ? "<small>" + esc2(q.t) + "</small>" : "") + "</a>";
        }).join(""); })() + "</div>" +
        '<a class="hm-all" href="/quizzes/">All ' + (n || "the") + " quizzes \u203a</a></section>";
    }
    // 25 Dec 2026 (owner): "make all the quiz names fit one line". Dropping "Quiz" and
    // shortening the longest topics gets most of the way; real words like Hyperthyroidism
    // are still wider than the 88px a tile gives on a small phone. Rather than abbreviate a
    // condition into something nobody searches for, the few that are still over are scaled
    // down to fit, no smaller than 9.5px.
    function fitQuizNames() {
      var ts = document.querySelectorAll(".qz-tl > b");
      Array.prototype.forEach.call(ts, function (b) {
        b.style.fontSize = "";
        var sh = b.getAttribute("data-short"), lg = b.getAttribute("data-long");
        if (lg) b.textContent = lg;  // start from the long name every time, so a wider window gets it back
        // 2 Jan 2027 (owner): try the name with "Quiz" on the end first. If it needs shrinking to
        // fit, drop back to the bare topic at full size - a readable "Cholesterol" beats a
        // squeezed "Cholesterol Quiz". Only then does the old shrink loop come into play.
        if (sh && sh !== b.textContent) {
          var box0 = b.parentNode.clientWidth - 14;
          if (box0 > 0 && b.scrollWidth > box0) b.textContent = sh;
        }
        var box = b.parentNode.clientWidth - 14;
        if (box <= 0) return;
        for (var px = 12; px >= 9.5 && b.scrollWidth > box; px -= 0.5) b.style.fontSize = px + "px";
      });
    }
    function lookupRow() {
      if (NORMIE) return "";
      var num = function (k, href, label) {
        var v = cnt(k); return v ? '<a class="hm-n" href="' + href + '"><b>' + v + "</b><span>" + label + "</span></a>" : "";
      };
      return '<section class="tls hm-sec" id="h-look"><div class="t3-head"><h2>Look it up</h2>' +
        "<span>Plain English, no jargon, free to print.</span></div>" +
        '<button type="button" class="hm-find" id="hm-find">' + I.search + "<span>Search a condition or medicine</span></button>" +
        '<div class="hm-nums">' + num("conditions", "/conditions/", "Conditions") +
        num("medicines", "/medicines/", "Medicines") + num("bloodtests", "/blood-tests/", "Blood tests") + "</div></section>";
    }
    // Row icons (27 Dec 2026, owner): a mark beside each heading in "For doctors
    // and students", so the rows scan at a glance instead of reading as a wall of
    // text. Inline so they inherit currentColor and work in dark mode, and
    // aria-hidden because the heading beside them already says what they are.
    var HM_IC = {
      deepdives: '<path d="M6 7l6 5 6-5"/><path d="M6 13l6 5 6-5"/>',
      tools: '<rect x="5" y="3" width="14" height="18" rx="2.2"/><path d="M8.2 7.2h7.6"/>' +
             '<circle cx="9.2" cy="12" r=".95" fill="currentColor" stroke="none"/>' +
             '<circle cx="12" cy="12" r=".95" fill="currentColor" stroke="none"/>' +
             '<circle cx="14.8" cy="12" r=".95" fill="currentColor" stroke="none"/>' +
             '<circle cx="9.2" cy="16.2" r=".95" fill="currentColor" stroke="none"/>' +
             '<circle cx="12" cy="16.2" r=".95" fill="currentColor" stroke="none"/>' +
             '<circle cx="14.8" cy="16.2" r=".95" fill="currentColor" stroke="none"/>',
      printables: '<path d="M7.5 9.5V4h9v5.5"/><rect x="4" y="9.5" width="16" height="6.5" rx="2"/>' +
                  '<path d="M7.5 14h9v6h-9z"/>',
      signs: '<path d="M2.8 12S6.4 6 12 6s9.2 6 9.2 6-3.6 6-9.2 6-9.2-6-9.2-6Z"/><circle cx="12" cy="12" r="2.8"/>',
      arcade: '<rect x="2.8" y="8.6" width="18.4" height="10.6" rx="3.4"/><path d="M7 13.9h3M8.5 12.4v3"/>' +
              '<circle cx="15.6" cy="13.2" r="1.05" fill="currentColor" stroke="none"/>' +
              '<circle cx="17.9" cy="15.5" r="1.05" fill="currentColor" stroke="none"/>',
      labs: '<path d="M10 3.2v6L4.8 18.4A1.9 1.9 0 0 0 6.5 21.2h11a1.9 1.9 0 0 0 1.7-2.8L14 9.2v-6"/>' +
            '<path d="M8.8 3.2h6.4"/><path d="M7.6 15.2h8.8"/>'
    };
    function hmIcon(k) {
      if (!HM_IC[k]) return "";
      return '<svg class="hm-ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" ' +
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + HM_IC[k] + "</svg>";
    }
    function doctorsRow() {
      if (NORMIE) return "";
      var rows = [["/deep-dives/", "Deep dives", cnt("deepdives") + " topics, twice a week", "deepdives"],
                  ["/tools/", "Calculators", cnt("tools") + " tools \u00b7 iron, eGFR, CHA\u2082DS\u2082-VASc", "tools"],
                  ["/printables/", "Printables", cnt("printables") + " one-page handouts and criteria", "printables"],
                  ["/signs/", "Clinical signs", cnt("signs") + " eponyms, drawn and explained", "signs"]];
      return '<section class="tls hm-sec" id="h-doc"><div class="t3-head"><h2>For doctors and students</h2>' +
        "<span>Evidence, tools and handouts you can use in a consult.</span></div><div class=\"hm-rows\">" +
        rows.map(function (x) {
          return '<a class="hm-r" href="' + x[0] + '">' + hmIcon(x[3]) + "<span><b>" + x[1] + "</b><small>" + x[2] + "</small></span></a>";
        }).join("") +
        '<a class="hm-r hm-r-hi" href="/gp-school/"><img src="/assets/mascots/gpschool.svg" alt="" width="34" height="34" loading="lazy"><span><b>GP School</b><small>Free, game-style GP training</small></span></a>' +
        "</div></section>";
    }
    function slimRow(id, href, title, note, ic) {
      return '<a class="hm-slim" id="' + id + '" href="' + href + '">' + hmIcon(ic) +
        "<span><b>" + title + "</b> " + note + "</span></a>";
    }
    function arcadeTiles() {
      var dk = root.getAttribute("data-theme") === "dark";
      return '<section class="tls" id="g-arcade"><div class="t3-head"><h2>Arcade</h2><span>Bonus games. Play all day.</span></div><div class="tl-grid">' +
        ARCADE_T.map(function (x) {
          return '<a class="tl" data-g="' + x[0] + '" href="' + x[3] + '" style="--accent:' + (dk ? x[5] : x[4]) + '"><span class="tl-ic"><img src="/assets/mascots/' + x[2] + '.svg" alt="" width="46" height="46" data-nolink></span><b>' + x[1] + '</b><small>' + x[6] + "</small></a>";
        }).join("") + "</div></section>";
    }
    // 22 Dec 2026 (owner): Labs gets a play button like the other runs. Labs games are not in
    // MW_GAMES and keep no stats, so this is simply "start at the first one" rather than a
    // streak-aware tile: there is no "left today" to count.
    function labsPlayTile() {
      if (!LABS.length) return "";
      return '<a class="tl tl-play" href="' + LABS[0][3] + '?play"><span class="tl-ic"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.2 19 12 8 18.8Z" fill="currentColor"/></svg></span>' +
        "<b>Play all " + LABS.length + "</b><small>In order</small></a>";
    }
    function labsTiles() {
      if (NORMIE) return "";
      var dk = root.getAttribute("data-theme") === "dark";
      return '<section class="tls" id="g-labs"><div class="t3-head"><h2>Labs</h2><span>Outside the daily run. No streak, no schedule. <a href="/labs/">About Labs \u203a</a></span></div><div class="tl-grid">' + labsPlayTile() + '' +
        LABS.map(function (x) {
          return '<a class="tl tl-lab" data-g="' + x[0] + '" href="' + x[3] + '" style="--accent:' + (dk ? x[5] : x[4]) + '"><span class="tl-ic"><img src="/assets/mascots/' + x[2] + '.svg" alt="" width="46" height="46" data-nolink></span><b>' + x[1] + '</b><small>' + x[6] + '</small><span class="tl-tag">Lab</span></a>';
        }).join("") + "</div></section>";
    }
    function gpsBanner() {
      return NORMIE ? "" : '<a class="gps-b" href="/gp-school/"><img src="/assets/mascots/gpschool.svg" alt="" width="64" height="64"><span><span class="rd-k">For doctors and students</span><b>GP School</b><small>Free, game-style GP training. Real-world patients, results and billing, with new cases every month.</small><span class="gps-go">Start your shift ›</span></span></a>';
    }

    function relToday(g) { // a weekly game's release day (same test as order())
      var DAYS = { Thursdays: 4, Saturdays: 6, Sundays: 0 }, dw = new Date(dayNum(sydToday()) * 864e5).getUTCDay();
      return !!(g.live && g.relday && (DAYS[g.relday] === dw || g.relday.indexOf(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"][dw]) >= 0)); // "Mon & Thu" too
    }
    function order() {
      var ORD = window.MW_ORDER || [], DAYS = { Thursdays: 4, Saturdays: 6, Sundays: 0 }, dw = new Date(dayNum(sydToday()) * 864e5).getUTCDay();
      // 22 Dec 2026 (owner): crosswords come out here too, not just out of runGames(). This is the
      // list the daily grid, the Keep playing strip and the progress count are all built from, so
      // leaving them in put every crossword in two sections at once.
      return MW_GAMES.filter(inMode).filter(function (g) { return !LAB_G[g.id] && !(g.moon && !openToday(g)); }).map(function (g, i) {
        var st = g.live ? readStats(g) : null, k = ORD.indexOf(g.id); k = k < 0 ? 100 + i : k;
        return { g: g, i: k, d: st && st.done ? 1 : 0, m: inMode(g) ? 0 : 1 };
      })
        .sort(function (a, b) { return a.m - b.m || a.d - b.d || a.i - b.i; }).map(function (x) { return x.g; });
    }
    function streakPill() {
      var sk = siteStreak();
      // 11 Dec 2026 (owner): the streak stands on its own. The "Play today to keep it" nudge is gone.
      // 13 Dec 2026 (owner): nothing to show before the first day. A "0-day streak" greets a first-time
      // visitor with their own failure, so the pill only appears once there is a streak to show.
      if (!sk.n) return "";
      return '<span class="mwstreak">\ud83d\udd25 <b>' + sk.n + '-day</b> streak</span>';
    }
    function progress() {
      var daily = MW_GAMES.filter(function (g) { return g.live && !g.weekly && inMode(g); }), n = daily.length;
      var d = daily.filter(function (g) { var st = readStats(g); return st && st.done; }).length;
      // 5 Dec 2026: one line of numbers. The visitor and puzzle counts drop in from the live stats.
      // 11 Dec 2026 (owner): the puzzle count and its comment sit to the right of the streak. It is a span
      // rather than a p because the parser hoists a block element out of the inline row.
      // 14 Dec 2026 (owner): the stats link and the puzzle counter moved up to the date line.
      var chip = installChip();
      if (!chip) return "";
      return '<div class="mwprog"><div class="mwline"><span class="mwline-r">' + chip + "</span></div></div>";
    }
    // Health days chip (data/health-days.json). Days and weeks only; months are background themes.
    // Region-specific events show only in that region: tag "au" or a name ending "(Australia)"/"(NSW)" = Australia (time zone or en-AU);
    // "(UK)", "(US)", "(NZ)", "(Canada)", "(Ireland)" (or tags uk/us/nz/ca/ie) = that country's time zones.
    // Normie mode: hidden unless the event has a "normie" field (true, or {name, blurb, link} overrides).
    var HD = null;
    function regionOf(x) {
      var t = x.tags || [], R = ["au", "uk", "us", "nz", "ca", "ie"]; if (t.indexOf("country") >= 0 && t.indexOf("au") < 0 && !/\((Australia|NSW|VIC|Victoria|QLD|Queensland|SA|WA|TAS|Tasmania|NT|ACT)\)\s*$/i.test(x.name || "")) return ""; // national days (St Patrick's, Waitangi, US Independence…) are for everyone
      for (var i = 0; i < R.length; i++) if (t.indexOf(R[i]) >= 0) return R[i];
      var m = (x.name || "").match(/\(([^()]+)\)\s*$/); if (!m) return "";
      var k = m[1].trim();
      if (/^(Australia|NSW|VIC|Victoria|QLD|Queensland|SA|WA|TAS|Tasmania|NT|ACT)$/i.test(k)) return "au";
      if (/^(UK|United Kingdom|England|Scotland|Wales|Northern Ireland)$/i.test(k)) return "uk";
      if (/^(US|USA|United States)$/i.test(k)) return "us";
      if (/^(NZ|New Zealand|Aotearoa)$/i.test(k)) return "nz";
      if (/^Canada$/i.test(k)) return "ca";
      if (/^Ireland$/i.test(k)) return "ie";
      return "";
    }
    function inRegion(r) {
      if (!r) return true;
      if (r === "au") return inAU();
      var tz = ""; try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (e) {}
      var TZ = { uk: /^Europe\/(London|Belfast|Guernsey|Isle_of_Man|Jersey)$/, ie: /^Europe\/Dublin$/, nz: /^Pacific\/(Auckland|Chatham)$/,
        us: /^(America\/(New_York|Chicago|Denver|Los_Angeles|Phoenix|Anchorage|Juneau|Sitka|Nome|Yakutat|Metlakatla|Adak|Boise|Detroit|Menominee|Indiana\/.+|Kentucky\/.+|North_Dakota\/.+)|Pacific\/Honolulu)$/,
        ca: /^America\/(Toronto|Vancouver|Edmonton|Winnipeg|Halifax|St_Johns|Regina|Moncton|Glace_Bay|Goose_Bay|Whitehorse|Dawson|Dawson_Creek|Fort_Nelson|Iqaluit|Rankin_Inlet|Resolute|Cambridge_Bay|Inuvik|Swift_Current|Atikokan|Creston|Blanc-Sablon|Nipigon|Thunder_Bay|Rainy_River|Yellowknife|Pangnirtung)$/ };
      if (tz) return !!(TZ[r] && TZ[r].test(tz));
      return new RegExp("-" + { uk: "GB", ie: "IE", nz: "NZ", us: "US", ca: "CA" }[r] + "$", "i").test(navigator.language || "");
    }
    function healthDay() {
      if (HD === null) {
        HD = false;
        // Small file (today-1 to today+35, written by _scripts/build_days.py); the full 466 KB list only if it's stale or missing.
        var full = function () { fetch("/data/health-days.json", { cache: "no-cache" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) { HD = (j && j.days) || []; healthDay(); }).catch(function () {}); };
        daysSoon()
          .then(function (j) { if (j && j.days && j.from <= today && today <= j.to) { HD = j.days; healthDay(); } else full(); }).catch(full);
        return;
      }
      var slot = document.getElementById("mw-hday"); if (!slot) return;
      slot.innerHTML = "";
      if (!HD || !HD.length) return;
      var yr = today.slice(0, 4);
      var on = HD.filter(function (x) {
        var d = x.dates && x.dates[yr]; if (!d) return false;
        if (!inRegion(regionOf(x))) return false;
        if (NORMIE && !x.normie) return false;
        return d.end ? d.start <= today && today <= d.end : d.start === today;
      }).map(function (x) { var n = NORMIE && typeof x.normie === "object" ? x.normie : {}, y = {}; for (var k in x) y[k] = x[k]; ["name", "blurb", "link", "icon"].forEach(function (f) { if (n[f]) y[f] = n[f]; }); return y; });
      if (!on.length) return;
      function sens(x) { return (x.tags || []).indexOf("sensitive") >= 0; }
      var normal = on.filter(function (x) { return !sens(x); }).sort(function (a, b) {
        var fa = a.kind === "month" ? 2 : a.kind === "day" || a.dates[yr].start === today ? 0 : 1, fb = b.kind === "month" ? 2 : b.kind === "day" || b.dates[yr].start === today ? 0 : 1; // months never lead
        return fa - fb || (a.priority || 9) - (b.priority || 9);
      });
      var lead = normal[0] || on.filter(sens)[0], first = lead.dates[yr].start === today, quiet = sens(lead) || (lead.priority || 9) >= 4; // priority 4+ = a small nod, never the main day
      var themed = !NORMIE && !quiet && lead.puzzle_theme && (lead.kind === "day" || first) && !/puzzle/i.test(lead.blurb || "");
      var one = function (t) { t = t || ""; var re = /[.!?](?=\s|$)/g, m; while ((m = re.exec(t))) { var w = t.slice(0, m.index).split(/\s+/).pop(); if (m[0] === "." && /^([A-Z]|Dr|Mr|Mrs|Ms|St|Prof|Sr|Jr|vs|etc|e\.g|i\.e|No|approx|c)$/.test(w)) continue; return t.slice(0, m.index + 1); } return t; }; // first sentence only (5 Dec 2026); skips initials and abbreviations like "L. L." or "Dr." (15 Dec 2026)
      var nm = function (x) { return esc2(regionOf(x) ? x.name.replace(/\s*\([^()]+\)\s*$/, "") : x.name); };
      // 16 Dec 2026 (owner): the list was empty on 63 days out of 90, so priority 5 now counts too, and
      // a month or week already under way fills in when the day itself has fewer than two others. It
      // stays off busy days, so Movember does not ride along for 30 days. Empty on 40 days out of 90.
      var pick = function (ongoing) {
        return normal.filter(function (x) { // several other days, most important first
          if (x === lead || (x.priority || 9) > 5) return false;
          var run = (x.kind === "month" || x.kind === "week") && dayNum(today) - dayNum(x.dates[yr].start) >= 7;
          return ongoing ? run : !run;
        });
      };
      var also = pick(false);
      if (also.length < 2) also = also.concat(pick(true));
      also = also.slice(0, 4);
      var html = quiet ? '<section class="hday quiet"><p><b>' + nm(lead) + ".</b> " + esc2(lead.blurb || "") + (lead.page && !NORMIE ? ' <a href="' + esc2(lead.page) + '">Fact sheet</a>' : "") + "</p></section>" :
        '<section class="hday' + (lead.icon ? " has-ic" : "") + '">' + (lead.icon ? '<img class="hday-ic" src="/assets/days/' + esc2(lead.icon) + '.svg" alt="" width="84" height="84">' : "") + '<span class="hday-k">Today\u2019s puzzle themes</span>' +
        // 16 Dec 2026 (owner): the other days are separate sentences, up to four, and run on from the
        // blurb in the same paragraph and the same colour rather than sitting on a muted line below.
        "<h2>" + nm(lead) + "</h2><p>" + esc2(lead.blurb || "") +
        (also.length ? ' <span class="hday-also">Also: ' + also.slice(0, 4).map(function (x) { return (x.page && !NORMIE ? '<a href="' + esc2(x.page) + '">' + nm(x) + "</a>" : nm(x)) + "."; }).join(" ") + "</span>" : "") + "</p>" +
        (lead.page && !NORMIE ? '<div class="hday-row"><span class="hday-btns"><a class="hday-go" href="' + esc2(lead.page) + '">Read our fact sheet</a></span></div>' : "") + "</section>";
      // Slim one-line version (24 Nov 2026) unless it's a headline day: a single day (not a week), today, priority 1-2.
      var headline = !quiet && lead.kind !== "week" && first && (lead.priority || 9) <= 2;
      if (!headline) {
        var go = lead.page && !NORMIE ? '<a href="' + esc2(lead.page) + '">Fact sheet ›</a>' : "";
        html = '<section class="hday-slim">' + (lead.icon ? '<img src="/assets/days/' + esc2(lead.icon) + '.svg" alt="" width="30" height="30">' : "") +
          '<span class="hs-t"><span class="rd-k hs-h">Today\u2019s puzzle themes</span><b>' + nm(lead) + "</b>" +
          // 16 Dec 2026 (owner): the other days sit inside the blurb's own line, so they run on
          // from it in the same colour instead of dropping to a muted line below.
          ((lead.blurb || also.length) ? '<span class="hs-b">' + esc2(one(lead.blurb || "")) +
          (also.length ? ' <span class="hs-also">Also: ' + also.slice(0, 4).map(function (x) { var t = nm(x) + (x.kind === "month" && !/month/i.test(x.name) ? " month" : ""); return (x.page && !NORMIE ? '<a href="' + esc2(x.page) + '">' + t + "</a>" : t) + "."; }).join(" ") + "</span>" : "") + "</span>" : "") + "</span>" +
          (go ? '<span class="hs-l">' + go + "</span>" : "") + "</section>";
      }
      slot.innerHTML = html;
    }

    var allg = document.getElementById("mw-allgames"); // static, crawlable list of every game (Medical only)
    if (allg) allg.parentNode.removeChild(allg);
    var shc = main.querySelector(".mw-sharecard"); // static "Share this page" card (share_block.py): keep it above the footer
    if (shc) shc.parentNode.removeChild(shc);
    var snav = document.querySelector(".static-nav"); // static hub links (static_nav.py): kept in the footer across redraws
    function draw() {
      // 5 Dec 2026: games come first. The health-day chip and the live site stats sit below them.
      main.innerHTML = homeTop() + '<div id="mw-hday" class="hday-slot"></div>' + healthLinks() +
        tiles([]) + progress() + homeBottom() + quizRow() + lookupRow() + doctorsRow() +
        // 25 Dec 2026 (owner): paired in one wrapper so they can sit side by side on a wide
        // screen. On their own they were full-width bars holding one short line of text.
        '<div class="hm-slims">' +
        slimRow('g-arcade', '/medical-games/#arcade', 'Arcade', 'Bonus games. Play all day.', 'arcade') +
        slimRow('g-labs', '/labs/', 'Labs', 'Experiments, outside the daily run.', 'labs') +
        '</div>' + modeCta() + nlSlim() +
        '<footer class="site"><p class="ft-base"><span class="ft-note">' + MW_SITE.footer + '</span> <span class="ft-links"><a href="/about/">About</a> <a href="/disclaimer/">Disclaimer</a> <a href="/privacy/">Privacy</a> <a href="/contact/">Contact</a></span></p></footer>';
      // measured before the web font arrives, Pharmacology was sized against the fallback
      // and then overflowed once Poppins loaded, so fit again when the fonts are ready
      try {
        fitQuizNames();
        window.addEventListener("resize", fitQuizNames);
        if (document.fonts && document.fonts.ready) document.fonts.ready.then(fitQuizNames);
      } catch (e) {}
      var fb = document.getElementById("hm-find");
      if (fb) fb.onclick = function () { try { siteSearch(""); } catch (e) { location.href = "/conditions/"; } };
      if (allg && !NORMIE) {
        main.insertBefore(allg, main.querySelector("footer.site"));
        // phones: the full list repeats the game sections above, so fold it behind one button (still in the page for search engines)
        if (!allg.querySelector(".mw-allg-tog") && window.matchMedia && matchMedia("(max-width: 760px)").matches) {
          allg.classList.add("mw-allg-shut");
          var tg = document.createElement("button"); tg.type = "button"; tg.className = "mw-allg-tog"; tg.setAttribute("aria-expanded", "false"); tg.textContent = "Show every game and quiz";
          tg.onclick = function () { var sh = allg.classList.toggle("mw-allg-shut"); tg.setAttribute("aria-expanded", sh ? "false" : "true"); tg.textContent = sh ? "Show every game and quiz" : "Hide the full list"; };
          var h2 = allg.querySelector("h2"); if (h2) h2.insertAdjacentElement("afterend", tg); else allg.insertBefore(tg, allg.firstChild);
        }
      }
      if (shc) main.insertBefore(shc, main.querySelector("footer.site"));
      if (snav) main.querySelector("footer.site").insertBefore(snav, main.querySelector("footer.site").firstChild);
      social(); try { fillReads(); } catch (e) {}
    }
    window.MW_hotRedraw = function () { // swap in a re-sorted "More daily puzzles" only when its order or badge changed
      var el = document.getElementById("g-more"); if (!el) return;
      var box = document.createElement("div"); box.innerHTML = tiles([]);
      var nu = box.firstElementChild; if (nu && nu.outerHTML !== el.outerHTML) el.parentNode.replaceChild(nu, el);
    };
    draw(); liveShow(); window.MW_onTheme = function () { draw(); healthDay(); liveShow(); };
    setTimeout(function () { try { installAsk(); } catch (e) {} }, 2500);
    healthDay();
    if (!window.MW_tick) window.MW_tick = setInterval(function () {
      var c = document.getElementById("mw-count"); if (!c) return;
      if (sydToday() !== today) { location.reload(); return; }
      c.textContent = countdown();
    }, 1000);
  }


  // ---------- in-game extras: "keep playing" strip + last 7 days open ----------
  // The "Keep playing" strip, shared by in-game extras and the quiz pages (21 Dec 2026). "base" is the
  // path prefix back to the site root: "../" inside a game folder, "/" from a quiz page.
  function keepStrip(exId, base, done) {
    var bl = breakList(exId, 99), others = bl.list;
    var left = bl.left, gs0 = readStats({ id: exId });
    var skNow = get("mw-skip-" + sydToday(), []) || [];
    if (!BREAK_LAB[exId] && !(gs0 && gs0.done) && skNow.indexOf(exId) < 0) left++; // count this game too until it's done or skipped
    var strip = el('<section class="mwx"><div class="mwx-head"><b>Keep playing</b><span>' + (left ? left + " left today" : "All done today. Show-off.") + '</span></div><div class="mwx-list">' +
      others.map(function (o) {
        var done = o.st && o.st.done;
        return '<a class="mwx-row' + (done ? " done" : o.sk ? " skipped" : "") + (o.m ? " medonly" : "") + '" href="' + base + '' + o.g.path + '?play" style="--ga:' + accentOf(o.g) + '"><span class="mwx-ic">' + gIcon(o.g, 32) + '</span><span class="mwx-nm">' + o.g.name + (o.m ? '<small class="mw-medtag">Medical only</small>' : "") + '</span><span class="mwx-st">' + (done ? (o.st.win ? "\u2713" : "Done") : o.sk ? "Skipped" : "\u203a") + "</span></a>";
      }).join("") + '</div><a class="mwx-all" href="../">All puzzles</a></section>');
    return strip;
  }

  function extras(g, box, today) {
    var arch = box.querySelector("details.archive");
    if (!arch) return;
    // 21 Dec 2026 (owner): show every puzzle left today, not the first five. The list is already
    // sorted with unfinished games first, so a long day simply gets a longer strip.
    var strip = keepStrip(g.id, "../");
    arch.parentNode.insertBefore(strip, arch);
    if (!document.getElementById("newsletter")) { var nl = el(NL_HTML); nl.classList.add("nl-game"); arch.parentNode.insertBefore(nl, arch.nextSibling); }
    // 2 Jan 2027 (owner): Keep playing and Past puzzles are always open under a game. Past puzzles
    // was a <details> the player could collapse; it is now pinned open and its summary is a plain
    // heading, not a toggle. The "Show N older" button stays: that is paging, not a dropdown.
    arch.open = true;
    arch.classList.add("open-always");
    arch.addEventListener("toggle", function () { if (!arch.open) arch.open = true; });
    var sum = arch.querySelector("summary");
    if (sum) {
      sum.textContent = "Past puzzles";
      sum.addEventListener("click", function (e) { e.preventDefault(); });
    }
    var expanded = false, obs;
    function limit() {
      if (obs) obs.disconnect();
      var rows = arch.querySelectorAll(".arow"), list = rows.length ? rows[0].parentNode : null;
      Array.prototype.forEach.call(rows, function (r, i) { r.hidden = !expanded && i >= 7; });
      var more = arch.querySelector(".mwx-more");
      if (list && rows.length > 7 && !expanded) {
        if (!more) { more = document.createElement("button"); more.type = "button"; more.className = "mwx-more"; more.onclick = function () { expanded = true; limit(); }; }
        more.textContent = "Show " + (rows.length - 7) + " older"; if (more.parentNode !== list || list.lastChild !== more) list.appendChild(more);
      } else if (more) more.remove();
      if (obs) obs.observe(arch, { childList: true, subtree: true });
    }
    obs = new MutationObserver(function () { expanded = false; limit(); nextUnsolved(); });
    limit();
    var nx = el('<div class="mwx-next" hidden></div>'); strip.insertBefore(nx, strip.querySelector(".mwx-list"));
    function rowDate(r) { return r.getAttribute("data-d") || r.getAttribute("data-w"); }
    var pageDay = sydToday(); // the day this page opened on, so passing midnight doesn't hide the buttons
    var stuckAt = Date.now();
    // 17 Dec 2026: the exit used to be on screen from the first second, and the three
    // worst-completed games were the three longest, so it is held back a minute.
    // 25 Dec 2026 (owner): Triviosis shows it from the start, so a player stuck on a question
    // can see the way out. g.earlyExit opts a game in.
    function stuckReady() { return g.earlyExit || Date.now() - stuckAt > 60000; }
    function nextUnsolved() {
      if (!g.store || !g.store.day) return;
      var rows = Array.prototype.slice.call(arch.querySelectorAll(".arow")), t = sydToday(), cur = (rows.filter(function (r) { return r.classList.contains("on"); })[0]);
      var curD = cur ? rowDate(cur) : (new URLSearchParams(location.search).get("date") || pageDay);
      if (!cur && g.store.weekly && /^\d{4}-\d\d-\d\d$/.test(curD)) { var cn = dayNum(curD); curD = new Date((cn - relBack(cn, g.store.weekStart)) * 864e5).toISOString().slice(0, 10); } // weekly: this week's release day
      var curSt = get(g.store.day + curD, null);
      var todo = rows.filter(function (r) { var d = rowDate(r); if (!d || d > t || d === curD) return false; var x = get(g.store.day + d, null); return !(x && x.done); });
      nx.hidden = true;
      var done = curSt && curSt.done, tb = document.getElementById("mw-next-top");
      // today's next unplayed game in this mode: today's 3 first, then MW_ORDER (skipped games last resort)
      var tday = sydToday(), skipK = "mw-skip-" + tday, skips = get(skipK, []) || [];
      // 22 Dec 2026 (owner): stay inside the run. Finishing a crossword used to hand you a
      // diagnostic case, which is the jolt the separate runs exist to avoid.
      var myRun = runOf(g.id);
      var left = MW_GAMES.filter(function (x) { if (x.id === g.id || !openToday(x) || runOf(x.id) !== myRun) return false; var r = readStats(x); return !(r && r.done); })
        .sort(function (a, b) { return playRank(a.id) - playRank(b.id); });
      var pool = left.filter(function (x) { return skips.indexOf(x.id) < 0; }); if (!pool.length) { pool = left; if (skips.length) set(skipK, []); }
      // daily games still to finish today, counted like the home page (this game included until today's is done)
      // 25 Dec 2026 (owner): a skip settles the game for the day, so it drops out of the count
      // as a finish does. "left" above is everything unfinished; pool is that minus skips.
      var gst = readStats(g), nLeft = pool.length + (openToday(g) && !(gst && gst.done) && skips.indexOf(g.id) < 0 ? 1 : 0);
      var sh0 = strip.querySelector(".mwx-head span"), ht = nLeft ? nLeft + " left today" : "All done today. Show-off."; if (sh0 && sh0.textContent !== ht) sh0.textContent = ht;
      var ng = pool[0];
      var r0 = todo[0], d0 = r0 ? rowDate(r0) : null;
      var stk = document.getElementById("mw-stuck");
      var th = '<div class="mwx-btns">' + (ng ? '<a class="mwx-today" href="../' + ng.path + '?play">Next: ' + ng.name + '<small>' + nLeft + ' left today</small></a>' : "") + (r0 ? '<button type="button" class="mwx-more2">More ' + g.name + '<small>' + todo.length + ' unsolved</small></button>' : "") +
        (ng && left.length > 1 ? '<button type="button" class="mwx-skip mwx-pill2">Skip next<small>' + ng.name + '</small></button>' : "") +
        (NORMIE && (g.normie || g.nmode) ? '<button type="button" class="mwx-mode mwx-pill2">' + (NORMIE ? "\ud83e\ude7a Medical version" : "\ud83d\ude42 Normie version") + '<small>of ' + g.name + '</small></button>' : "") + '</div>';
      // Before finishing (4 Dec 2026): the same Next / More / Skip buttons sit under the puzzle, for when you're stuck or bored.
      // 17 Dec 2026 (owner): they were there from the first second, so on a long game the way out was on
      // screen before the first question was answered. The three worst-completed games in the run are the
      // three longest ones. Hold the box back until they have had a go: a minute on the puzzle, or any
      // a minute on the puzzle. "Stuck or bored" takes a little while to happen.
      if (!done && (ng || r0) && stuckReady()) {
        if (!stk) { strip.insertAdjacentHTML("beforebegin", '<div id="mw-stuck" class="mwx-nexttop mwx-lead mwx-early"></div>'); stk = document.getElementById("mw-stuck"); }
        if (stk.getAttribute("data-h") !== th) {
          stk.innerHTML = th; stk.setAttribute("data-h", th);
          var et = stk.querySelector(".mwx-today"); if (et) et.onclick = function () { var l = get(skipK, []) || []; if (l.indexOf(g.id) < 0) l.push(g.id); set(skipK, l); track("stuck-skip/" + g.id, "stuck " + g.name); };
          var em = stk.querySelector(".mwx-more2"); if (em) em.onclick = function () { track("next-unsolved/" + g.id, g.name + " more (early)"); r0.click(); window.scrollTo({ top: 0, behavior: "smooth" }); };
          var es = stk.querySelector(".mwx-skip"); if (es) es.onclick = function () { var l = get(skipK, []) || []; if (l.indexOf(ng.id) < 0) l.push(ng.id); set(skipK, l); track("next-skip/" + ng.id, "skip " + ng.name); stk.setAttribute("data-h", ""); nextUnsolved(); };
          var eo = stk.querySelector(".mwx-mode"); if (eo) eo.onclick = function () { setMode(NORMIE ? "medical" : "normie"); };
        }
      } else if (stk) stk.remove();
      if (!done || (!ng && !r0)) { if (tb) tb.remove(); return; }
      // 6 Dec 2026 (owner): Toxiquest had no Next button because it has no .mw-sharerow, and this
      // bailed out before it could anchor anywhere else. Fall back to the share block, then the result.
      if (!tb) {
        var res = box.querySelector(".mw-sharerow") || box.querySelector('pre[id$="-share"],pre[id$="-sharetext"]') || box.querySelector(".result:not([hidden])");
        if (!res) return;
        // 9 Dec 2026 (owner, Toxiquest): when a game shows its answer in a result panel, put the bar straight
        // after that panel. Toxiquest's share row sits below the stuck box, so the bar landed a scroll away
        // from the answer and looked like it was missing.
        var rp = box.querySelector('[id$="-result"]:not([hidden])');
        if (rp && rp.offsetParent) {
          rp.insertAdjacentHTML("afterend", '<div id="mw-next-top" class="mwx-nexttop"></div>');
        } else {
          var anc = box.querySelector(".mw-ticket") || box.querySelector('pre[id$="-share"],pre[id$="-sharetext"]') || res;
          if (anc.compareDocumentPosition(res) & 2) anc = res;
          anc.insertAdjacentHTML("beforebegin", '<div id="mw-next-top" class="mwx-nexttop"></div>');
        }
        tb = document.getElementById("mw-next-top");
      }
      // 11 Dec 2026 (owner): order the answer panel as answer, then the solve rate, then the next
      // buttons, then sharing. The share row ships inside the result panel, so it sat between the
      // answer and everything else; move it below the next bar. The crowd bar already anchors just
      // above the next bar, so it lands straight under the answer once the share row is out of the way.
      try {
        var rpn = box.querySelector('[id$="-result"]:not([hidden])');
        var shr = rpn && rpn.querySelector(".mw-sharerow");
        if (shr && tb && tb.parentNode && !shr.hasAttribute("data-mwmoved")) {
          // 19 Dec 2026 (owner): "More <game>" starts the next puzzle without reloading the page, and
          // the row we moved out of the result panel survived that, so finishing a second puzzle left
          // two share rows on screen and two elements sharing one id. Clear the old one first.
          Array.prototype.forEach.call(document.querySelectorAll(".mw-sharerow[data-mwmoved]"), function (gone) {
            if (gone !== shr) gone.remove();
          });
          shr.setAttribute("data-mwmoved", "1");
          tb.parentNode.insertBefore(shr, tb.nextSibling);
        }
      } catch (e) {}
      // One clear next step (27 Nov 2026): the Next button leads; the full list folds behind "See all".
      if (ng && !strip.getAttribute("data-fold")) {
        strip.setAttribute("data-fold", "1"); strip.classList.add("mwx-fold");
        strip.insertAdjacentHTML("beforeend", '<button type="button" class="mwx-unfold">See all today\u2019s puzzles</button>');
        strip.querySelector(".mwx-unfold").onclick = function () { strip.classList.remove("mwx-fold"); this.remove(); };
      }
      function nudge() {
        // 17 Dec 2026 (owner): some games reveal the answers ABOVE the result panel (Comorbix puts
        // them in the grid), so anchoring on the result panel scrolled straight past them. A game
        // can mark its reveal with data-mwreveal and that wins.
        var t = document.querySelector('[data-mwreveal]') || document.querySelector('[id$="-result"]:not([hidden])') || document.getElementById("mw-next-top");
        if (!t) return;
        // 29 Dec 2026 (owner, Linkase): this scrolled every time, including on games whose whole
        // result already sat on screen, so finishing a short puzzle yanked the page down for no
        // reason. Scroll only when something that matters is actually off screen: the reveal
        // itself, or the Next bar under it. If the player can already see both, leave them alone.
        var vh = window.innerHeight || 0, r = t.getBoundingClientRect();
        var bar = document.getElementById("mw-next-top"), rb = bar ? bar.getBoundingClientRect() : null;
        var below = rb ? rb.bottom : r.bottom;
        if (r.top >= 0 && below <= vh) return;
        window.scrollTo({ top: r.top + window.scrollY - 76, behavior: "smooth" });
      }
      if (tb.getAttribute("data-h") === th) return;
      tb.innerHTML = th; tb.setAttribute("data-h", th); tb.classList.toggle("mwx-lead", !!ng);
      // 28 Dec 2026 (owner): on a long answer the Next / More / Skip bar can land just below the
      // fold, so it reads as missing. Once, on the puzzle the player has only just finished, bring
      // it into view. Guarded by data-mwscrolled so revisiting a solved puzzle never yanks the page,
      // and it does nothing when the bar is already on screen or the player has scrolled off it.
      try {
        if (window.MW_justDone && !tb.hasAttribute("data-mwscrolled")) {
          tb.setAttribute("data-mwscrolled", "1");
          // The game scrolls its own result panel into view first, smoothly, and that scroll
          // lands well after this code runs, so an early nudge just gets overridden. One late
          // attempt, after everything has settled, and only if the bar is still off the bottom.
          setTimeout(function () {
            var r = tb.getBoundingClientRect(), vh = window.innerHeight || 0;
            if (r.bottom <= vh) return;
            var y = r.bottom + (window.pageYOffset || window.scrollY || 0) - vh + 12;
            try { window.scrollTo({ top: y, behavior: "smooth" }); } catch (e) { window.scrollTo(0, y); }
          }, 1800);
        }
      } catch (e) {}
      if (window.MW_justDone && Date.now() - MW_justDone < 20000 && !tb.getAttribute("data-scrolled")) { tb.setAttribute("data-scrolled", "1"); setTimeout(function () { nudge(); }, 3400); } // no hunting for the Next button
      var mb = tb.querySelector(".mwx-more2"); if (mb) mb.onclick = function () { track("next-unsolved/" + g.id, g.name + " next unsolved"); tb.remove(); r0.click(); window.scrollTo({ top: 0, behavior: "smooth" }); };
      var tl = tb.querySelector(".mwx-today"); if (tl) tl.onclick = function () { track("next-today/" + g.id, g.name + " next today"); };
      var mo = tb.querySelector(".mwx-mode"); if (mo) mo.onclick = function () { setMode(NORMIE ? "medical" : "normie"); };
      var sk = tb.querySelector(".mwx-skip"); if (sk) sk.onclick = function () { var l = get(skipK, []) || []; if (l.indexOf(ng.id) < 0) l.push(ng.id); set(skipK, l); track("next-skip/" + ng.id, "skip " + ng.name); nextUnsolved(); };
    }
    nextUnsolved();
    window.addEventListener("storage", nextUnsolved);
    setInterval(nextUnsolved, 1500);
  }

  // ---------- game page ----------
  var ARCHIVES = { dx: 1, wordemic: 1, panelysis: 1, glimpsis: 1, opacitis: 1, sensitosis: 1, triviosis: 1, zebritis: 1, arrhythmix: 1, comorbix: 1, linkase: 1, labelosis: 1, grandrounds: 1, cryptogenic: 1, gridectomy: 1, suturix: 1, morphemia: 1 };
  function archiveLink(id) {
    if (!ARCHIVES[id] || NORMIE) return;
    var go = function () {
      var m = document.querySelector("main"); if (!m || m.querySelector(".mw-arch")) return;
      var pth = location.pathname.replace(/index\.html$/, "");
      m.insertAdjacentHTML("beforeend", '<p class="mw-arch"><a href="' + pth + 'archive/">Past puzzles and answers ›</a></p>');
    };
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", go); else go();
  }
  // ---------- Puzzle runs (5 Dec 2026, owner) ----------

  // Splash "not this one?" list (15 Dec 2026, owner): the rest of today's puzzles under the Play button, so the page isn't a dead end.
  function spMore(g) {
    if (BREAK_LAB[g.id] || g.archived) return "";
    var bl = breakList(g.id, 99), ls = bl.list.filter(function (o) { return openToday(o.g); }); if (!ls.length) return ""; bl.left = ls.filter(function (o) { return !(o.st && o.st.done) && !o.sk; }).length; // openToday: no Lunicorn off the full moon, no off-day weeklies, same as the home page
    return '<section class="mwx sp-more"><div class="mwx-head"><b>Or try another</b><span>' + (bl.left ? bl.left + " more today" : "All done today. Show-off.") + '</span></div><div class="mwx-list">' +
      ls.map(function (o) {
        var done = o.st && o.st.done;
        return '<a class="mwx-row' + (done ? " done" : "") + '" href="/' + o.g.path + '" style="--ga:' + accentOf(o.g) + '"><span class="mwx-ic">' + gIcon(o.g, 32) + '</span><span class="mwx-nm">' + o.g.name + '</span><span class="mwx-st">' + (done ? (o.st.win ? "\u2713" : "Done") : "\u203a") + "</span></a>";
      }).join("") + '</div><a class="mwx-all" href="/">All puzzles</a></section>';
  }
  function game(id) { setTimeout(social, 0); archiveLink(id);
    var g = MW_GAMES.filter(function (x) { return x.id === id; })[0] || (window.MW_XGAMES || []).filter(function (x) { return x.id === id; })[0]; window.MW_curGame = g; // MW_XGAMES: extra games (Dx Gauntlet, Toxiquest) with the normal game page, kept out of the daily lists
    var gbx = document.getElementById("game"); if (g && gbx && gbx.getAttribute("data-back")) g = Object.assign({}, g, { back: gbx.getAttribute("data-back") }); // e.g. Toxiquest case pages go back to the calendar
    watchDone(g);
    if (chalVs()) { var cbn = function () { try { chalBanner(); } catch (e) {} }; if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", cbn); else setTimeout(cbn, 0); }
    topBar(g);
    var today = sydToday(), dow = new Date(dayNum(today) * 864e5).getUTCDay();
    var st = readStats(g);
    var sp = document.getElementById("splash"), box = document.getElementById("game");
    var q = new URLSearchParams(location.search);
    function start() {
      sp.hidden = true; box.hidden = false; window.scrollTo(0, 0); if (window.MW_onPlay) try { MW_onPlay(); } catch (e) {}
      // 4 Dec 2026: no how-to pop-up on first visit (13 in a row was too many). One line of rules under the title instead; full rules behind the ? icon.
      if (g.help && !medOnly && !box.querySelector(".mw-rule1")) { var r1 = document.createElement("p"); r1.className = "mw-rule1"; // 21 Dec 2026 (owner): on a special day (Super Comorbix, say) the one-line rule still described the
      // ordinary game, so a 5x5 grid was introduced as "four groups of four". Same override the tagline uses.
      var _sp1 = spNow(g, today, dow); var h1 = _sp1 && _sp1.help1 ? _sp1.help1 : g.help[0];
      r1.innerHTML = "\ud83d\udca1 " + String(h1).replace(/<[^>]+>/g, "") + ' <button type="button" class="mw-rule1-more">How to play</button>'; var gt0 = box.querySelector(".gtitle") || box.querySelector("h1"); if (gt0 && gt0.tagName === "H1" && gt0.nextElementSibling && gt0.nextElementSibling.tagName === "P") gt0 = gt0.nextElementSibling; if (gt0) gt0.parentNode.insertBefore(r1, gt0.nextSibling); else box.insertBefore(r1, box.firstChild); r1.querySelector("button").onclick = function () { var hb = document.querySelector('[data-a="help"]'); if (hb) hb.click(); }; set("mw-seen-" + g.id, 1); }
    }
    if (g.id !== "dx" && box && !box.querySelector(".gtitle") && !box.hasAttribute("data-notitle")) {
      var gt = document.createElement("header"); gt.className = "gtitle";
      gt.style.setProperty("--ga", g.accent); gt.style.setProperty("--gad", g.accentDark);
      var _sp2 = spNow(g, today, dow); var spT = _sp2 && _sp2.tagline ? _sp2.tagline : g.tagline;
      // One line under the title, not two. The tagline and the rules line said the same thing on nine games
      // ("Find the hidden theme words" over "Find the theme words"), so where a rules line is coming, the
      // tagline is left to the splash and the home card. 10 Dec 2026 (owner).
      var hasRule = !!(g.help && g.help[0]) && !(NORMIE && !g.nmode);
      gt.innerHTML = "<h1>" + g.name + (g.nmode ? ' <span class="mw-npill">\ud83d\ude42 Normie</span>' : "") + "</h1>" + (hasRule ? "" : "<p>" + spT + "</p>");
      var hd = box.querySelector(".head");
      if (hd) hd.parentNode.insertBefore(gt, hd.nextSibling); else box.insertBefore(gt, box.firstChild);
    }
    // Medical-only games (no "normie" block) show their own "switch to Medical" note in Normie mode: no splash, no help pop-up.
    var medOnly = NORMIE && !g.nmode, medNote = "";
    extras(g, box, today);
    // About block + FAQ: text in /assets/about.js, fetched on game pages only (24 Nov 2026).
    function aboutBlock() {
      var ab = window.MW_ABOUT && MW_ABOUT[g.id], sab = document.getElementById("mw-about-static");
      // Static, crawlable About block in the page HTML (Medical text). Normie mode swaps in the Normie About, or hides it.
      if (sab) {
        if (NORMIE && sab.getAttribute("data-normie") !== "neutral") {
          var nab = g.nmode && window.MW_ABOUT_N && MW_ABOUT_N[g.id];
          // 1 Jan 2027: folded like the static Medical block, so Normie reads the same if it ever comes back.
          if (nab) sab.innerHTML = '<details class="mw-about-fold"><summary><h2>About ' + g.name + "</h2></summary><div class=\"mw-about-body\"><p>" + nab[0] + "</p>" + nab[1].map(function (q) { return "<details><summary>" + q[0] + "</summary><p>" + q[1] + "</p></details>"; }).join("") + "</div></details>";
          else sab.hidden = true;
        }
        ab = null;
      }
      if (ab) {
        (box.querySelector(".wrap") || box).appendChild(el('<section class="mw-about"><h2>About ' + g.name + '</h2><p>' + ab[0] + '</p>' + ab[1].map(function (q) { return "<details><summary>" + q[0] + "</summary><p>" + q[1] + "</p></details>"; }).join("") + "</section>"));
        var ld = { "@context": "https://schema.org", "@type": "FAQPage", mainEntity: ab[1].map(function (q) { return { "@type": "Question", name: q[0], acceptedAnswer: { "@type": "Answer", text: q[1] } }; }) };
        if (!g.nmode) { var sc = document.createElement("script"); sc.type = "application/ld+json"; sc.textContent = JSON.stringify(ld); document.head.appendChild(sc); }
      }
    }
    if (window.MW_ABOUT_N) aboutBlock();
    else { var abs = document.createElement("script"); abs.src = "/assets/about.js?v=6"; abs.async = true; abs.onload = function () { try { aboutBlock(); } catch (e) {} }; document.head.appendChild(abs); }
    if (medOnly || q.get("date") || q.get("play") !== null || sp.hasAttribute("data-skip")) { start(); return; }
    sp.style.setProperty("--accent", accentOf(g));
    var archNote = LABS_PAGES.some(function (x) { return x[0] === g.id; }) ? '<p class="mw-archived">\ud83e\uddea <b>Labs.</b> Not part of the daily run, and it won\u2019t touch your streak. <a href="/labs/">More Labs games \u203a</a> <a href="/">Today\u2019s games \u203a</a></p>' : g.archived ? '<p class="mw-archived">\ud83d\udce6 <b>Archived game.</b> No new puzzles, but past ones still work. <a href="/">Today\u2019s games \u203a</a></p>' : "";
    var einToday = (!g.weekly && !g.dailyLine || (((g.nmode ? window.MW_EINSTEIN_N : window.MW_EINSTEIN) || {})[g.id] || []).indexOf(today) >= 0) && diffFor(g, today, dow) === "Einstein";
    sp.innerHTML = '<div class="splash-in">' + archNote + medNote + (g.nmode ? '<span class="mw-npill">\ud83d\ude42 Normie mode</span>' : "") + (function (s) { return s && s.label ? '<span class="pill sup">' + s.label + "</span>" : ""; })(spNow(g, today, dow)) + (einToday ? '<span class="pill ein">' + EIN + " Einstein day</span>" : "") + '<div class="tile' + (einToday ? " ein" : "") + '">' + gIcon(g, 44) + "</div><h2 class=\"sp-title\">" + g.name + "</h2><p>" + g.tagline + "</p>" + spPrev(g.id) + (g.quip ? '<p class="meta">' + g.quip + "</p>" : "") +
      '<button class="big" type="button" id="mw-play">' + (st && st.done ? "Review" : "Play") + "</button>" +
      '<div class="meta"><b>' + nice(today, { weekday: "long", day: "numeric", month: "long", year: "numeric" }) + "</b><br>" + (g.dailyLine ? g.dailyLine : g.weekly ? (g.weeklyLine || "A new quiz every Monday. Ten questions, one theme.") : "Today: " + diffFor(g, today, dow) + ". " + DIFFQ[diffFor(g, today, dow)]) +
      (st && st.s.streak ? '<span class="sp-streak">Streak &#128293; ' + st.s.streak + "</span>" : "") + "</div><p class=\"mw-live\" hidden></p></div>" + spMore(g);
    sp.classList.add("has-more");
    document.getElementById("mw-play").onclick = start; liveShow();
    window.MW_onTheme = function () { sp.style.setProperty("--accent", accentOf(g)); };
  }



  // ---------- splash previews: a tiny, spoiler-free picture of each game under the tagline ----------
  function spPrev(id) {
    function cells(n, f) { var h = ""; for (var i = 0; i < n; i++) h += f(i); return h; }
    function t(c, x) { return '<i class="' + (c || "") + '">' + (x || "") + "</i>"; }
    var W = "w", Y = "y", G = "g", A = "a", K = "k", h = "";
    switch (id) {
      case "wordemic": h = '<div class="pv-grid c5">' + [K, Y, K, G, K].map(function (c) { return t(c); }).join("") + [G, K, G, G, Y].map(function (c) { return t(c); }).join("") + cells(5, function () { return t(); }) + "</div>"; break;
      case "comorbix": h = '<div class="pv-grid c4 wide">' + cells(4, function () { return t(A); }) + cells(8, function () { return t(); }) + "</div>"; break;
      case "morphemia": h = '<div class="pv-hex">' + cells(7, function (i) { return t(i === 3 ? A : ""); }) + "</div>"; break;
      case "linkase": h = '<div class="pv-chain">' + t(A) + "<b></b>" + t(A) + "<b></b>" + t() + "<b></b>" + t() + "</div>"; break;
      case "gridectomy": case "cryptogenic": var bl = id === "gridectomy" ? [4, 6, 18, 20] : [1, 3, 11, 13, 21, 23]; h = '<div class="pv-grid c5 sq">' + cells(25, function (i) { return t(bl.indexOf(i) >= 0 ? K + " blk" : (i < 5 ? A + " soft" : "")); }) + "</div>"; break;
      case "suturix": h = '<div class="pv-grid c6 sq ws">' + cells(18, function (i) { return t([1, 8, 15].indexOf(i) >= 0 ? A : ""); }) + "</div>"; break;
      case "triviosis": case "grandrounds": h = '<div class="pv-quiz"><b></b>' + cells(id === "triviosis" ? 4 : 0, function (i) { return t(i === 2 ? A : ""); }) + (id === "grandrounds" ? '<div class="pv-dots">' + cells(20, function (i) { return t(i < 6 ? A : ""); }) + "</div>" : "") + "</div>"; break;
      case "toxiquest": // 9 Dec 2026 (owner): it fell through to the generic grid, which read as a broken word board
      case "dx": h = '<div class="pv-clues">' + cells(3, function (i) { return '<b class="' + (i ? "" : "on") + '"><em>' + (i + 1) + "</em></b>"; }) + "</div>"; break;
      case "zebritis": h = '<div class="pv-meter"><b></b><span><i style="width:72%"></i></span><small>Rarer = more points</small></div>'; break;
      case "panelysis": h = '<div class="pv-lab">' + ["Na|138|", "K|5.9|▲", "Cr|210|▲", "Hb|128|"].map(function (r) { var c = r.split("|"); return "<p><span>" + c[0] + "</span><b>" + c[1] + "</b><em>" + c[2] + "</em></p>"; }).join("") + "</div>"; break;
      case "arrhythmix": h = '<svg class="pv-ecg" viewBox="0 0 220 50" aria-hidden="true"><path d="M0 30h20l5-6 5 6h8l4 4 6-30 6 40 4-14h22l5-6 5 6h8l4 4 6-30 6 40 4-14h22l5-6 5 6h8l4 4 6-30 6 40 4-14h12"/></svg>'; break;
      case "sudokrine": h = '<div class="pv-grid c4 sq">' + cells(16, function (i) { return t(i % 5 === 0 ? A : (i === 2 || i === 7 || i === 9 ? "soft n" : ""), i === 2 ? "3" : i === 7 ? "1" : i === 9 ? "4" : ""); }) + "</div>"; break;
      case "glimpsis": h = '<div class="pv-photo"><span></span><b></b></div>'; break;
      case "opacitis": h = '<div class="pv-photo scan"><span></span><b></b></div>'; break;
      case "labelosis": h = '<div class="pv-body"><svg viewBox="0 0 60 70" aria-hidden="true"><circle cx="30" cy="11" r="8"/><path d="M18 22h24l6 22h-6l-4-14v38h-6V48h-4v20h-6V30l-4 14h-6z"/></svg>' + cells(5, function (i) { return "<em>" + (i + 1) + "</em>"; }) + "</div>"; break;
      case "dxtective-gauntlet": h = '<div class="pv-clues">' + cells(5, function (i) { return '<b class="' + (i < 3 ? "on" : "") + '"><em>' + (i < 3 ? "\u2713" : i + 1) + "</em></b>"; }) + "</div>"; break;
      case "toxiquest": h = '<div class="pv-grid c5 sq">' + cells(10, function (i) { return t(i < 3 ? A : (i === 3 ? A + " soft" : ""), i < 3 ? "\u2605" : ""); }) + "</div>"; break;
      case "sensitosis": h = '<div class="pv-meter"><b></b><span><i style="width:85%"></i><u style="left:62%"></u></span><small>Your guess vs the real number</small></div>'; break;
      default: return "";
    }
    return '<div class="sp-prev" aria-hidden="true">' + h + "</div>";
  }

  // ---------- feedback: report puzzle errors, image licence problems, bugs ----------
  function feedback(pre, where) {
    var cats = [["puzzle", "Puzzle is wrong"], ["fact", "Fact or health info is wrong"], ["image", "Image licence or credit problem"], ["bug", "Something's broken"], ["idea", "Idea"], ["other", "Other"]];
    var page = location.pathname + location.search, d = "";
    try { d = new URLSearchParams(location.search).get("date") || ""; } catch (e) {}
    if (!d) page += " (" + sydToday() + ")";
    if (where) page = where;
    var s = modal("Report a problem", '<form class="mw-fb" novalidate><p class="mw-fbp">Spotted a wrong answer, a dodgy fact or an image that shouldn\u2019t be here? Tell us. We read every one.</p>' +
      '<label><span>What kind?</span><select name="cat">' + cats.map(function (c) { return '<option value="' + c[0] + '"' + (pre === c[0] ? " selected" : "") + ">" + c[1] + "</option>"; }).join("") + "</select></label>" +
      '<label><span>Where</span><input name="page" value="' + esc2(page) + (d ? "" : "") + '"></label>' +
      '<label><span>What\u2019s wrong?</span><textarea name="msg" rows="4" maxlength="2000" required placeholder="e.g. Today\u2019s answer should be X because\u2026"></textarea></label>' +
      '<label><span>Your email (optional, only if you want a reply)</span><input name="email" type="email" maxlength="120" autocomplete="email"></label>' +
      '<p class="mw-fbnote">For site problems only, not medical questions. Please don\u2019t include personal health details.</p>' +
      '<button type="submit" class="mw-fbsend">Send</button><p class="mw-fbmsg" aria-live="polite"></p></form>');
    var f = s.querySelector("form"), m = s.querySelector(".mw-fbmsg");
    f.onsubmit = function (e) {
      e.preventDefault();
      var o = { cat: f.cat.value, page: f.page.value, msg: f.msg.value.trim(), email: f.email.value.trim(), mode: MODE };
      if (!o.msg) { m.textContent = "Tell us what\u2019s wrong first."; f.msg.focus(); return; }
      var btn = f.querySelector(".mw-fbsend"); btn.disabled = true; m.textContent = "Sending\u2026";
      var mail = "mailto:maladywise@gmail.com?subject=" + encodeURIComponent("Malady Wise report: " + o.cat) + "&body=" + encodeURIComponent(o.page + "\n\n" + o.msg);
      fetch("https://mw-presence.onrender.com/fb", { method: "POST", body: JSON.stringify(o) }).then(function (r) {
        if (!r.ok) throw 0;
        f.innerHTML = '<p class="mw-fbp"><b>Thanks. Report received.</b> We fix errors fast, usually before tomorrow\u2019s puzzles.</p>'; track("feedback/" + o.cat, "Feedback " + o.cat);
      }).catch(function () { btn.disabled = false; m.innerHTML = 'Couldn\u2019t send just now. <a href="' + mail + '">Email it instead</a>.'; });
    };
  }

  window.MW_report = function (cat, where) { feedback(cat, where); };

  // ---------- footer: hub row (static_nav.py), follow links, one compact legal line ----------
  // Static pages ship <footer class="site"><nav class="static-nav">…</nav><p class="ft-base">note + links</p></footer>.
  // Here: pull a static-nav that sits outside the footer (the home page) into it, add the follow links
  // (edit MW_SITE.social to add more) and "Report a problem" at the end of the legal links.
  function social() {
    var f = document.querySelector("footer.site"), L = (window.MW_SITE && MW_SITE.social) || [];
    if (!f) return;
    var sn = document.querySelector(".static-nav");
    if (sn && !f.contains(sn)) f.insertBefore(sn, f.firstChild);
    var base = f.querySelector(".ft-base"), links = base && base.querySelector(".ft-links");
    if (!f.querySelector(".mw-fbl")) {
      var btn = '<button type="button" class="mw-fbl">Report a problem</button>';
      if (links) links.insertAdjacentHTML("beforeend", btn);
      else f.insertAdjacentHTML("beforeend", '<p class="ft-base"><span class="ft-links">' + btn + "</span></p>");
      f.querySelector(".mw-fbl").onclick = function () { feedback(); };
    }
    // Tagline (Nov 2026: "Curiosity is contagious.", replacing "Think like a doctor.")
    if (!f.querySelector(".ft-tag")) f.insertAdjacentHTML("afterbegin", '<p class="ft-tag"><a class="ft-brand" href="/"><b>Malady Wise</b></a> · Curiosity is contagious.</p>'); // 4 Dec 2026: the footer wordmark links home
    // 5 Dec 2026 (owner): the footer was a mess. Three rows now: brand and follow; every site link
    // in one wrapped line with no column headings; the legal links and one short legal line.
    if (!f.classList.contains("mwf")) {
      f.classList.add("mwf");
      var tag = f.querySelector(".ft-tag");
      if (tag) { var top = document.createElement("div"); top.className = "mwf-top"; top.appendChild(tag); f.insertBefore(top, f.firstChild); }
      var nav = f.querySelector(".static-nav");
      if (nav) {
        var A = {}; [].forEach.call(nav.querySelectorAll("a"), function (x) { A[x.getAttribute("href")] = x; });
        var L = [["/medical-games/", "Puzzles"], ["/quizzes/", ""], ["/days/", ""], ["/conditions/", ""],
                 ["/medicines/", ""], ["/blood-tests/", ""], ["/exercises/", ""], ["/tools/", ""],
                 ["/specialists/", ""], ["/gp-school/", "GP School"]];
        var row = document.createElement("nav"); row.className = "mwf-row"; row.setAttribute("aria-label", "Site");
        row.innerHTML = L.map(function (g) {
          var x = A[g[0]], t = g[1] || (x ? x.textContent : "");
          return t ? '<a href="' + g[0] + '">' + t + "</a>" : "";
        }).join("");
        nav.parentNode.replaceChild(row, nav);
      }
    }
    // Acknowledgement of Country (Newcastle: Awabakal and Worimi peoples), kept short.
    // 24 Dec 2026 (owner): the legal note, the legal links, Report a problem and the
    // Acknowledgement of Country run together as one paragraph, instead of four blocks
    // with a gap between each. The wording of each part is unchanged.
    if (!f.querySelector(".ft-ack")) {
      var b = f.querySelector(".ft-base");
      var ack = 'Made in Newcastle, on Awabakal and Worimi land. We pay our respects to Elders past and present.';
      if (b) { b.classList.add("ft-ack"); b.insertAdjacentHTML("beforeend", ' <span class="ft-made">' + ack + '</span>'); }
      else f.insertAdjacentHTML("beforeend", '<p class="ft-ack">' + ack + '</p>');
    }
  }
  // Auto search box for list pages (medicines, deep dives, …) that don't have one yet.
  function listSearch() {
    var main = document.querySelector("main.doc"); if (!main || document.getElementById("fs-q")) return;
    // 22 Dec 2026 (owner): a page of cards with a few short lists under it has nothing to filter,
    // and the box landed in the middle of it. data-nosearch opts a page out.
    if (main.hasAttribute("data-nosearch")) return;
    // 22 Dec 2026 (owner): the box now ships in the HTML, disabled (_scripts/list_search.py).
    // Creating it here pushed the whole page down once the script ran: 0.158 of layout shift on
    // /tropical/ alone. If it is already there we adopt it and nothing moves; if it is not (an old
    // page, or one the build script has not reached) we fall back to building it as before.
    var pre = main.querySelector("input.lsrch");
    // 21 Dec 2026 (owner): a hub split into sections (tropical, say) had its search box dropped under the
    // first heading and filtered that one list only. Now it sits above the first section and filters
    // every list on the page, hiding a heading when nothing under it matches.
    var uls = [].slice.call(main.querySelectorAll("ul.tx, ul.fslist")); if (!uls.length) return;
    var ul = uls[0], li = [];
    uls.forEach(function (u) { [].slice.call(u.children).forEach(function (x) { if (x.tagName === "LI") li.push(x); }); });
    if (li.length < 6) return;
    var nm = { "/medicines/": "Search medicines", "/deep-dives/": "Search deep dives" }[location.pathname] || "Search this list";
    var norm = function (t) { return String(t || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[‘’']/g, ""); };
    var box, no;
    if (pre) {
      box = pre; box.disabled = false;
      no = main.querySelector("p[data-lsrch-no]");
      if (!no) { no = document.createElement("p"); no.className = "meta"; no.hidden = true; no.textContent = "No match. Try another word."; ul.parentNode.insertBefore(no, ul.nextSibling); }
    } else {
      box = document.createElement("input"); box.type = "search"; box.className = "lsrch"; box.placeholder = nm; box.setAttribute("aria-label", nm); box.autocomplete = "off";
      no = document.createElement("p"); no.className = "meta"; no.hidden = true; no.textContent = "No match. Try another word.";
      var anchor = ul, prev = ul.previousElementSibling;
      while (prev && /^H[2-3]$/.test(prev.tagName)) { anchor = prev; prev = prev.previousElementSibling; }
      anchor.parentNode.insertBefore(box, anchor); ul.parentNode.insertBefore(no, ul.nextSibling);
    }
    var idx = li.map(function (x) { return norm(x.textContent + " " + (x.getAttribute("data-q") || "")); });
    box.addEventListener("input", function () {
      var w = norm(box.value).split(/\s+/).filter(Boolean), n = 0;
      li.forEach(function (x, i) { var ok = w.every(function (t) { return idx[i].indexOf(t) >= 0; }); x.hidden = !ok; if (ok) n++; });
      uls.forEach(function (u) {
        var any = [].slice.call(u.children).some(function (x) { return x.tagName === "LI" && !x.hidden; });
        u.hidden = !any; var h = u.previousElementSibling;
        if (h && /^H[2-3]$/.test(h.tagName)) h.hidden = !any;
      });
      no.hidden = n > 0;
    });
  }
  // "Babies and children" filter chip on the Conditions list (Nov 2026). Uses the groups in MW_FACTS; /conditions/#kids opens it filtered.
  function kidsChip() {
    return; // chip removed at the owner's request (19 Nov 2026)
    if (location.pathname !== "/conditions/" || !window.MW_FACTS) return;
    var ul = document.getElementById("fs-list"); if (!ul || document.querySelector(".mw-kidchip")) return;
    var F = window.MW_FACTS, kids = {};
    Object.keys(F).forEach(function (u) { if ((F[u].g || []).indexOf("Babies and children") >= 0) kids[u] = 1; });
    var n = Object.keys(kids).length; if (!n) return;
    var b = document.createElement("button"); b.type = "button"; b.className = "mw-kidchip"; b.setAttribute("aria-pressed", "false");
    b.innerHTML = "\ud83d\udc76 Babies and children <small>(" + n + ")</small>";
    var anchor = document.querySelector(".azbar") || document.getElementById("fs-q") || ul;
    anchor.insertAdjacentElement("afterend", b);
    function set(on) {
      b.setAttribute("aria-pressed", on ? "true" : "false");
      [].slice.call(ul.children).forEach(function (li) { var a = li.querySelector("a"); li.classList.toggle("mw-kidhide", on && !(a && kids[a.getAttribute("href")])); });
      var bar = document.querySelector(".azbar"); if (bar) bar.classList.toggle("mw-kidhide", on);
    }
    b.addEventListener("click", function () { var on = b.getAttribute("aria-pressed") !== "true"; set(on); try { history.replaceState(null, "", on ? "#kids" : location.pathname); } catch (e) {} });
    if (location.hash === "#kids") set(true);
  }
  // 9 Dec 2026 (owner): the Medicines list mixes prescription medicines, supplements and recreational drugs in one
  // A–Z. These chips filter by the data-g group on each item, and hide the A–Z bar while a filter is on because
  // the letters no longer line up. #supplements and #recreational open the list already filtered.
  var MED_G = [["supp", "Supplements and herbs", "supplements"], ["rec", "Recreational drugs", "recreational"]];
  function medGroups() {
    if (location.pathname !== "/medicines/") return;
    var ul = document.getElementById("med-list"); if (!ul || document.querySelector(".mw-gchips")) return;
    var li = [].slice.call(ul.children).filter(function (x) { return x.tagName === "LI"; });
    var have = {}; li.forEach(function (x) { have[x.getAttribute("data-g") || "rx"] = 1; });
    var sets = MED_G.filter(function (g) { return have[g[0]]; }); if (!sets.length) return;
    var h = '<div class="mw-gchips" role="group" aria-label="Filter by kind"><button type="button" data-g="" aria-pressed="true">All<small>' + li.length + "</small></button>";
    sets.forEach(function (g) {
      var n = li.filter(function (x) { return x.getAttribute("data-g") === g[0]; }).length;
      h += '<button type="button" data-g="' + g[0] + '" aria-pressed="false">' + g[1] + "<small>" + n + "</small></button>";
    });
    h += "</div>";
    var q = document.querySelector(".lsrch");
    (q || ul).insertAdjacentHTML(q ? "afterend" : "beforebegin", h);
    var box = document.querySelector(".mw-gchips");
    function set(g) {
      [].slice.call(box.children).forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-g") === g ? "true" : "false"); });
      li.forEach(function (x) { x.classList.toggle("mw-ghide", !!g && (x.getAttribute("data-g") || "rx") !== g); });
      var bar = document.querySelector(".azbar"); if (bar) bar.hidden = !!g;
      try { history.replaceState(null, "", g ? "#" + (sets.filter(function (s2) { return s2[0] === g; })[0] || [])[2] : location.pathname); } catch (e) {}
    }
    box.addEventListener("click", function (e) {
      var b = e.target.closest && e.target.closest("button[data-g]"); if (!b) return;
      set(b.getAttribute("aria-pressed") === "true" ? "" : b.getAttribute("data-g"));
    });
    sets.forEach(function (g) { if (location.hash === "#" + g[2]) set(g[0]); });
  }
  // 18 Dec 2026 (owner): /conditions/ rendered all 440 fact sheets at once, about 32,000px on a phone,
  // roughly 38 screens to reach the footer. Show a first page of them with a button for the rest.
  // Everything stays in the DOM, so search, the A–Z bar and crawlers are unaffected.
  function listFold() {
    if (!/^\/(conditions|medicines)\/$/.test(location.pathname)) return;
    var ul = document.querySelector("#fs-list, main.doc ul.tx"); if (!ul || ul.dataset.folded) return;
    var li = [].slice.call(ul.children).filter(function (e) { return e.tagName === "LI"; });
    if (li.length < 60) return;
    ul.dataset.folded = "1";
    var SHOW = 30;
    li.forEach(function (e, i) { if (i >= SHOW) e.classList.add("fs-fold"); });
    var btn = document.createElement("button");
    btn.type = "button"; btn.className = "mw-allg-tog"; btn.textContent = "Show all " + li.length + " \u2193";
    ul.parentNode.insertBefore(btn, ul.nextSibling);
    function openAll() {
      if (!ul.dataset.folded) return;
      delete ul.dataset.folded;
      li.forEach(function (e) { e.classList.remove("fs-fold"); });
      btn.parentNode.removeChild(btn);
    }
    btn.addEventListener("click", openAll);
    var q = document.getElementById("fs-q") || document.querySelector("main.doc .lsrch");
    if (q) q.addEventListener("input", openAll);                       // searching needs the whole list
    document.addEventListener("click", function (e) {                  // so does jumping to a letter
      if (e.target.closest && e.target.closest(".azbar a")) openAll();
    });
    if (location.hash) openAll();
  }

  // A–Z jump bar under the search box on the big alphabetical lists (Conditions, Medicines).
  function azBar() {
    if (!/^\/(conditions|medicines)\/$/.test(location.pathname)) return;
    var main = document.querySelector("main.doc"); if (!main || main.querySelector(".azbar")) return;
    var ul = main.querySelector("#fs-list, ul.tx"); if (!ul) return;
    var q = document.getElementById("fs-q") || main.querySelector(".lsrch");
    var first = {};
    [].slice.call(ul.children).forEach(function (li) {
      if (li.tagName !== "LI") return; var b = li.querySelector("b, strong"); var t = (b || li).textContent.trim();
      var L = t.normalize("NFD").charAt(0).toUpperCase(); if (!/[A-Z]/.test(L)) L = "#";
      if (!first[L]) { first[L] = li; li.id = li.id || "az-" + (L === "#" ? "0" : L.toLowerCase()); }
    });
    var h = '<nav class="azbar" aria-label="Jump to letter">' + (first["#"] ? '<a href="#az-0">#</a>' : "");
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ".split("").forEach(function (L) { h += first[L] ? '<a href="#' + first[L].id + '">' + L + "</a>" : '<span aria-hidden="true">' + L + "</span>"; });
    h += "</nav>";
    (q || ul).insertAdjacentHTML(q ? "afterend" : "beforebegin", h);
    var bar = main.querySelector(".azbar");
    if (q) q.addEventListener("input", function () { bar.hidden = !!q.value.trim(); });
  }
  // ---------- medicine pages: a one-page, branded print (Nov 2026) ----------
  // The print button (and Ctrl+P) lay the page out as a two-column A4 sheet, open the side-effect list,
  // drop the FAQ, sources and site chrome, then shrink the whole sheet just enough to fit one page.

  // Click-through slides (.mw-slides): one slide at a time, Back/Next buttons, arrow keys and swipe. Reader-paced.
  function slides() {
    document.querySelectorAll(".mw-slides").forEach(function (box) {
      var track = box.querySelector(".mws-track"), items = track.children, n = items.length, i = 0;
      var prev = box.querySelector(".mws-prev"), next = box.querySelector(".mws-next"), count = box.querySelector(".mws-count");
      function go(k) {
        i = Math.max(0, Math.min(n - 1, k));
        for (var j = 0; j < n; j++) items[j].hidden = j !== i;
        prev.disabled = i === 0; next.textContent = i === n - 1 ? "Start again" : "Next \u2192";
        count.textContent = (i + 1) + " of " + n;
      }
      prev.addEventListener("click", function () { go(i - 1); });
      next.addEventListener("click", function () { go(i === n - 1 ? 0 : i + 1); });
      box.addEventListener("keydown", function (e) { if (e.key === "ArrowRight") go(i + 1); if (e.key === "ArrowLeft") go(i - 1); });
      var x0 = null;
      track.addEventListener("touchstart", function (e) { x0 = e.touches[0].clientX; }, { passive: true });
      track.addEventListener("touchend", function (e) { if (x0 === null) return; var dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40) go(i + (dx < 0 ? 1 : -1)); x0 = null; });
      box.classList.add("mws-on"); go(0);
    });
  }
  function medPrint() { // one-page branded print for fact sheets and medicine guides: code in /assets/medprint.js (24 Nov 2026)
    if (!document.querySelector("main.doc")) return;
    var sc = document.createElement("script"); sc.src = "/assets/medprint.js?v=2"; sc.async = true;
    sc.onload = function () { try { window.MW_medPrintFn(); } catch (e) {} };
    document.head.appendChild(sc);
  }
  // ---------- health pages: honest authorship badge, newsletter box, today's puzzle card ----------
  // Fact sheets, medicines, handouts, deep dives, tools and compare pages. Pages are drafted with AI tools and
  // overseen by a GP; a page the GP has personally reviewed carries data-gp-reviewed="YYYY-MM-DD" on <body> (or <main>).
  var INFO_RX = /^\/(medicines|exercises|deep-dives|tools|compare)\/[^\/]+\/$/;
  var MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  function longDate(iso) { // "2026-11-08" -> "8 November 2026", "2026-11" -> "November 2026"
    var m = /^(\d{4})-(\d{2})(?:-(\d{2}))?/.exec(iso || ""); if (!m || +m[2] < 1 || +m[2] > 12) return "";
    return (m[3] ? +m[3] + " " : "") + MONTHS[+m[2] - 1] + " " + m[1];
  }
  function gpReviewed() {
    var n = document.querySelector("main[data-gp-reviewed]") || (document.body && document.body.hasAttribute("data-gp-reviewed") ? document.body : null);
    var v = n ? n.getAttribute("data-gp-reviewed") : ""; return /^\d{4}-\d{2}-\d{2}$/.test(v || "") ? v : "";
  }
  window.MW_gpReviewed = gpReviewed;
  function todayCard() { // the day's featured game (first of today's 3 still to play), plus the games hub
    var L = startIds(); if (!L.length) return "";
    var pick = L.filter(function (o) { var r = readStats(o.g); return !(r && r.done); })[0] || L[0], g = pick.g;
    return '<section class="mw-today" style="--ga:' + accentOf(g) + '"><a class="mwt-go" href="/' + g.path + '?play">' + mascImg(g.id, "", 48, "mwt-masc") +
      '<span class="mwt-tx"><small>Today’s puzzle</small><b>' + g.name + "</b><span>" + (g.kind || g.tagline || "") + " · about " + pick.min + ' min</span></span><span class="mwt-play">Play ›</span></a>' +
      '<a class="mwt-all" href="/medical-games/">All medical games ›</a></section>';
  }
  // tap a section mascot to make it wiggle
  document.addEventListener("click", function (e) {
    var im = e.target && e.target.closest && e.target.closest(".mw-sec-hero>img,.host>img");
    if (!im) return; im.classList.remove("mw-wig"); void im.offsetWidth; im.classList.add("mw-wig");
    setTimeout(function () { im.classList.remove("mw-wig"); }, 650);
  });
  function infoExtras() {
    var F = window.MW_FACTS || {}, p = location.pathname.replace(/index\.html$/, ""), me = F[p] || null;
    if (!me && !INFO_RX.test(p)) return;
    var main = document.querySelector("main"), h1 = main && main.querySelector("h1"); if (!h1) return;
    var ldEl = document.getElementById("mw-page-ld"), ld0 = null; try { ld0 = ldEl ? JSON.parse(ldEl.textContent) : null; } catch (e) {}
    var gp = gpReviewed(), upd = "";
    if (ld0) upd = ld0.dateModified || ld0.lastReviewed || "";
    if (!upd) { var mt = document.body.textContent.match(/(?:Reviewed|Updated)\s+(\d{1,2} )?([A-Z][a-z]+) (\d{4})/); if (mt && MONTHS.indexOf(mt[2]) >= 0) upd = mt[3] + "-" + ("0" + (MONTHS.indexOf(mt[2]) + 1)).slice(-2) + (mt[1] ? "-" + ("0" + mt[1].trim()).slice(-2) : ""); }
    if (!main.querySelector(".trust")) (h1.closest(".mw-sec-hero") || h1).insertAdjacentHTML("afterend", gp ? '<p class="trust gp">✔ Reviewed by an Australian GP on ' + longDate(gp) + "</p>"
      : '<p class="trust"><a href="/about/#how-we-make-pages">Made with AI tools and overseen by an Australian GP</a>' + (longDate(upd) ? " · Updated " + longDate(upd) : "") + "</p>");
    var foot = main.querySelector("footer.site"), anchor = main.querySelector(".print-url") || foot;
    if (me) {
      var rel = (me.r || []).filter(function (q) { return F[q]; });
      if (rel.length && anchor && !main.querySelector(".related")) anchor.insertAdjacentHTML("beforebegin", '<section class="related"><h2>Related</h2><ul>' + rel.map(function (q) { return '<li><a href="' + q + '"><span>' + { fact: "Fact sheet", drug: "Drug", tool: "Tool" }[F[q].k] + "</span>" + F[q].t + "</a></li>"; }).join("") + "</ul></section>");
      var pu = main.querySelector(".print-url"), qr = "/assets/qr/" + p.replace(/^\/|\/$/g, "").replace(/\//g, "-") + ".svg";
      if (pu) pu.insertAdjacentHTML("beforebegin", '<img class="print-qr" src="' + qr + '" alt="QR code for this page" width="72" height="72" onerror="this.remove()">');
      else if (foot) foot.insertAdjacentHTML("beforebegin", '<p class="print-url">maladywise.com' + p + '</p><img class="print-qr" src="' + qr + '" alt="QR code for this page" width="72" height="72" onerror="this.remove()">');
    }
    // JSON-LD: claim GP review only when the page carries data-gp-reviewed.
    var GP = { "@type": "Person", jobTitle: "General Practitioner", description: "Australian GP" };
    if (ldEl && ld0) {
      var ch = false;
      if (!gp && ld0.reviewedBy) { delete ld0.reviewedBy; ch = true; }
      if (!gp && ld0.lastReviewed) { if (!ld0.dateModified) ld0.dateModified = ld0.lastReviewed; delete ld0.lastReviewed; ch = true; }
      if (gp) { ld0.reviewedBy = GP; ld0.lastReviewed = gp; ch = true; }
      if (ch) ldEl.textContent = JSON.stringify(ld0);
    } else if (me && !ldEl) {
      var desc = (document.querySelector('meta[name="description"]') || {}).content || "";
      var ld = { "@context": "https://schema.org", "@type": "MedicalWebPage", name: (document.title || me.t).replace(/ \| Malady Wise$/, ""), url: "https://maladywise.com" + p, description: desc, inLanguage: "en-AU",
        audience: { "@type": "PeopleAudience", audienceType: me.k === "tool" ? "Clinicians" : "Patients" }, author: { "@type": "Organization", name: "Malady Wise", url: "https://maladywise.com/" } };
      if (gp) { ld.reviewedBy = GP; ld.lastReviewed = gp; } else if (upd) ld.dateModified = upd;
      var sc = document.createElement("script"); sc.type = "application/ld+json"; sc.id = "mw-page-ld"; sc.textContent = JSON.stringify(ld); document.head.appendChild(sc);
    }
    if (foot) {
      if (!document.querySelector(".mw-today")) { try { var tc = todayCard(); if (tc) foot.insertAdjacentHTML("beforebegin", tc); } catch (e) {} }
      if (!document.getElementById("newsletter")) { var nl = el(NL_HTML); nl.classList.add("nl-info"); foot.parentNode.insertBefore(nl, foot); }
    }
    if (foot) puzzlesPanel(foot);
  }
  function puzzlesPanel(foot) { // "Take a break: today's puzzles" box above the footer
    if (!window.MW_GAMES || !foot || document.querySelector(".mwx")) return;
      var bl = breakList("", 99), gl = bl.list, left2 = bl.left; // 5 Dec 2026 (owner): the whole day’s list, not the first five
      foot.insertAdjacentHTML("beforebegin", '<section class="mwx mwx-info"><div class="mwx-head"><b>Take a break: today’s puzzles</b><span>' + (left2 ? left2 + " to play today" : "All done today. Impressive.") + '</span></div><div class="mwx-list">' +
        gl.map(function (o) { var dn = o.st && o.st.done; return '<a class="mwx-row' + (dn ? " done" : "") + (o.m ? " medonly" : "") + '" href="/' + o.g.path + '?play" style="--ga:' + accentOf(o.g) + '">' + mascImg(o.g.id, "", 34, "mwx-masc") + '<span class="mwx-nm">' + o.g.name + (o.m ? '<small class="mw-medtag">Medical only</small>' : "") + '</span><span class="mwx-st">' + (dn ? "✓" : "›") + "</span></a>"; }).join("") +
        '</div><a class="mwx-all" href="/">All puzzles</a></section>');
  }
  // any other content page (mascots, blood tests, specialists, algorithms, research…): today's puzzle + the puzzles box,
  // so readers have somewhere to go next. Not on game pages, hubs or arcade pages, which have their own.
  function otherPagesPanel() {
    var p = location.pathname.replace(/index\.html$/, ""), foot = document.querySelector("main footer.site") || document.querySelector("footer.site");
    if (!foot || document.querySelector(".mwx, .t3s, .tls")) return;
    if (/^\/(|medical-games\/|normie\/|me\/|404\.html|search\/)$/.test(p)) return;
    var seg = p.split("/")[1] || "";
    if ((window.MW_GAMES || []).some(function (g) { return (g.path || "").replace(/\/$/, "") === seg; })) return;
    if (ARCADE.some(function (a) { return a[0] === seg; })) return;
    if (/^(cryptoplexy|da|night-shift|grand-rounds)$/.test(seg)) return;
    if (!document.querySelector(".mw-today")) { try { var tc = todayCard(); if (tc) foot.insertAdjacentHTML("beforebegin", tc); } catch (e) {} }
    puzzlesPanel(foot);
  }
  // arcade pages (Stackulus, Mergeon, Basil + Clover): a "more games" box above the footer
  function arcadeBox() {
    var p = location.pathname.split("/")[1] || "", foot = document.querySelector("footer.site");
    if (!foot || document.querySelector(".mwx-arcade") || !ARCADE.some(function (a) { return a[0] === p; })) return;
    var others = ARCADE.filter(function (a) { return a[0] !== p; });
    var gl = (window.MW_GAMES || []).filter(function (x) { return x.live && inMode(x) && !x.weekly; }).map(function (x) { return { g: x, st: readStats(x) }; });
    var left = gl.filter(function (o) { return !(o.st && o.st.done); });
    var pick = (left.length ? left : gl).slice(0, 4);
    foot.insertAdjacentHTML("beforebegin", '<section class="mwx mwx-info mwx-arcade"><div class="mwx-head"><b>More games</b><span>' + (left.length ? left.length + " puzzles left today" : "All today\u2019s puzzles done") + '</span></div><div class="mwx-list">' +
      others.map(function (a) { return '<a class="mwx-row" href="/' + a[0] + '/" title="' + a[3] + '">' + (a[2] === "basil" ? '<span class="arc-ic arc-ic2" aria-hidden="true"><img src="/assets/mascots/basil.svg?v=2" alt="" width="17" height="24" loading="lazy"><img src="/assets/mascots/clover.svg?v=1" alt="" width="16" height="23" loading="lazy"></span>' : '<img class="arc-ic" src="/assets/mascots/' + a[2] + '.svg?v=1" alt="" width="34" height="34" loading="lazy">') + '<span class="mwx-nm" style="white-space:normal;line-height:1.15">' + a[1] + '</span><span class="mwx-st">\u203a</span></a>'; }).join("") +
      pick.map(function (o) { var dn = o.st && o.st.done; return '<a class="mwx-row' + (dn ? " done" : "") + '" href="/' + o.g.path + '?play" style="--ga:' + accentOf(o.g) + '">' + mascImg(o.g.id, "", 34, "mwx-masc") + '<span class="mwx-nm">' + o.g.name + '</span><span class="mwx-st">' + (dn ? "\u2713" : "\u203a") + "</span></a>"; }).join("") +
      '</div><a class="mwx-all" href="/">All puzzles</a></section>');
  }
  // 404 page: search the fact sheets, medicines, tools, games and main sections (all from data already loaded).
  function notFound() {
    var q = document.getElementById("nf-q"), out = document.getElementById("nf-res"), none = document.getElementById("nf-none"); if (!q || !out) return;
    var norm = function (t) { return String(t || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[‘’']/g, ""); };
    var L = [], F = window.MW_FACTS || {}, K = { fact: "Fact sheet", drug: "Medicine", tool: "Tool" };
    Object.keys(F).forEach(function (u) { L.push([u, F[u].t, K[F[u].k] || "Page", (F[u].g || []).join(" ")]); });
    (window.MW_GAMES || []).forEach(function (g) { if (g.live && g.path) L.push(["/" + g.path, g.name, "Puzzle", (g.kind || "") + " " + (g.tagline || "")]); });
    [["/conditions/", "Conditions A–Z", "Section"], ["/medicines/", "Medicines", "Section"], ["/exercises/", "Exercise handouts", "Section"], ["/deep-dives/", "Deep dives", "Section"], ["/tools/", "Tools and calculators", "Section"], ["/compare/", "Compare", "Section"], ["/specialists/", "Specialists and allied health", "Section", "Newcastle Hunter"], ["/days/", "World health days", "Section"], ["/zebra-mail/", "Zebra Mail newsletter", "Section", "weekly dose"], ["/medical-games/", "Medical games", "Section", "quiz"], ["/medical-games/", "Arcade games", "Section"], ["/about/", "About Malady Wise", "Section"], ["/contact/", "Contact", "Section"]].forEach(function (x) { L.push([x[0], x[1], x[2], x[3] || ""]); });
    var idx = L.map(function (x) { return norm(x[1] + " " + x[3] + " " + x[0].replace(/[\/-]+/g, " ")); });
    function run() {
      var w = norm(q.value).split(/\s+/).filter(Boolean), hits = [];
      if (w.length) L.forEach(function (x, i) { if (w.every(function (t) { return idx[i].indexOf(t) >= 0; })) hits.push(x); });
      out.innerHTML = hits.slice(0, 12).map(function (x) { return '<li><a href="' + esc2(x[0]) + '"><span>' + esc2(x[2]) + "</span>" + esc2(x[1]) + "</a></li>"; }).join("");
      none.hidden = !(w.length && !hits.length);
    }
    q.addEventListener("input", run);
    // Start with the words from the missing address, if they find anything (e.g. /gout-diet/ -> "gout").
    var guess = norm(decodeURIComponent(location.pathname)).replace(/index\.html$/, "").split(/[\/_.-]+/).filter(function (t) { return t.length > 2 && !/^(html|www|page)$/.test(t); });
    for (var i = 0; i < guess.length; i++) { q.value = guess[i]; run(); if (out.children.length) return; }
    q.value = ""; run();
  }
  function page() { try { notFound(); } catch (e) {} var sab = document.getElementById("mw-about-static"); if (sab && NORMIE && sab.getAttribute("data-normie") !== "neutral") sab.hidden = true;
    social(); topBar(null, "/"); var slot = document.getElementById("nl-slot"); if (slot) slot.outerHTML = NL_HTML; infoExtras(); listSearch(); try { azBar(); listFold(); medGroups(); } catch (e) {} try { kidsChip(); } catch (e) {} try { medPrint(); } catch (e) {} try { slides(); } catch (e) {} try { betaTags(); } catch (e) {} weeklyDose(); try { arcadeBox(); } catch (e) {} try { otherPagesPanel(); } catch (e) {} }
  // Zebra Mail issues: card layout, a topic mascot beside every story, short headline + quieter detail (CSS in shell.css .wd)
  var WD_TOPICS = [
    [/heart|cardi|blood pressure|hypertens|ecg|stroke|cholesterol|statin/i, "arrhythmix"],
    [/x-?ray|scan|\bct\b|mri|ultrasound|radiolog|imaging|medical physics/i, "opacitis"],
    [/insulin|diabet|thyroid|hormone|menopaus|testoster|oestrogen|estrogen|endocrin|obesity|glp-1|semaglutide|tirzepatide/i, "sudokrine"],
    [/vaccin|virus|viral|bacteri|infect|pneumon|sepsis|\btb\b|tubercul|strep|dengue|flu\b|influenza|covid|measles|malaria|hiv|antibiotic|jab/i, "wordemic"],
    [/cancer|tumou?r|oncol|chemo|lymphoma|leuk|melanoma|carcinoma/i, "panelysis"],
    [/skin|psoria|eczema|derm|rash|acne/i, "glimpsis"],
    [/brain|neuron|neuro|dementia|alzheimer|parkinson|autis|adhd|migraine|epilep/i, "comorbix"],
    [/gene|dna|genom|crispr|cell\b|stem cell/i, "linkase"],
    [/anatom|bone|muscle|joint|tendon|knee|hip|spine/i, "labelosis"],
    [/test|screen|sensitiv|accura|diagnos/i, "sensitosis"],
    [/mushroom|weird|odd|rare|zebra|unicorn/i, "zebritis"]
  ];
  var WD_FALL = ["dx", "triviosis", "gridectomy", "suturix", "morphemia", "cryptogenic", "grandrounds"];
  var WD_SEC = [[/deep dive/i, "deepdives"], [/weekly dose|health news/i, "dx"], [/in the media/i, "sensitosis"], [/beyond humans/i, "cryptoplexy"], [/useful/i, "sudokrine"], [/research/i, "linkase"], [/coming up/i, "triviosis"], [/weird/i, "morphemia"], [/zebra/i, "zebritis"], [/spotlight/i, "opacitis"], [/satire/i, "morphemia"], [/puzzles/i, "gridectomy"]];
  function wdPick(txt, used) {
    for (var i = 0; i < WD_TOPICS.length; i++) if (WD_TOPICS[i][0].test(txt) && !used[WD_TOPICS[i][1]]) return WD_TOPICS[i][1];
    for (var j = 0; j < WD_TOPICS.length; j++) if (WD_TOPICS[j][0].test(txt)) return WD_TOPICS[j][1];
    for (var k = 0; k < WD_FALL.length; k++) if (!used[WD_FALL[k]]) return WD_FALL[k];
    return "dx";
  }
  function wdDecorate(m) {
    m.classList.add("wd");
    Array.prototype.forEach.call(m.querySelectorAll("h2:not(.wd-title)"), function (h) {
      for (var i = 0; i < WD_SEC.length; i++) if (WD_SEC[i][0].test(h.textContent)) { h.insertAdjacentHTML("afterbegin", mascImg(WD_SEC[i][1], "", 26, "wd-hm"));h.innerHTML = (h.innerHTML.replace(/(<img[^>]*>)\s*[\u{1F300}-\u{1FAFF}☀-➿]️?\s*/u, "$1")); break; }
    });
    var used = {};
    Array.prototype.forEach.call(m.querySelectorAll("li, h2:not(.wd-title) + p"), function (el) {
      if (el.closest(".mw-crumbs, nav")) return; // breadcrumb and menu items aren't stories
      var pu = el.parentElement; if (el.tagName === "LI" && pu && pu.previousElementSibling && pu.previousElementSibling.tagName === "H3") return; // sources: plain list
      el.innerHTML = el.innerHTML.replace(/Why it(?:'|’)s interesting:/, '<span class="why">Why it’s interesting</span>');
      Array.prototype.forEach.call(el.querySelectorAll("a"), function (a) { if (/^write-up$/i.test(a.textContent.trim())) a.className = "wu"; });
      var st = el.firstElementChild, story = false;
      if (st && st.tagName === "STRONG" && st.querySelector("a")) { st.classList.add("hl"); story = true; }
      else if (st && st.tagName === "STRONG") { st.classList.add("when"); st.textContent = st.textContent.replace(/:\s*$/, ""); }
      else if (el.tagName === "P" && st && st.tagName === "A") story = true;
      if (!story) { // dates and puzzle lines: the linked game's mascot, else a topic mascot
        var fa = el.querySelector("a"), gl = fa && /^\//.test(fa.getAttribute("href") || "") && Array.prototype.filter.call([fa], function (a) { return /^\/[a-z]+\//.test(a.getAttribute("href")) && !/^\/zebra-mail\//.test(a.getAttribute("href")); })[0];
        var gid = gl ? gl.getAttribute("href").split("/")[1] : "", gm = (window.MW_GAMES || []).filter(function (g) { return g.id === gid || String(g.path || "").split("/")[0] === gid; })[0];
        var mid = gm ? gm.id : wdPick(el.textContent.slice(0, 300), used); if (!gm) used[mid] = 1;
        el.classList.add("wd-story", "wd-small");
        el.innerHTML = mascImg(mid, "", 34, "wd-m") + '<div class="wd-tx">' + el.innerHTML + "</div>";
        return;
      }
      var hl = (st.textContent || ""), id = wdPick(hl + " " + el.textContent.slice(0, 300), used); used[id] = 1;
      var body = el.innerHTML.replace(st.outerHTML, "");
      el.classList.add("wd-story");
      el.innerHTML = mascImg(id, "", 44, "wd-m") + '<div class="wd-tx">' + st.outerHTML + '<div class="wd-d">' + body + "</div></div>";
    });
  }
  // Two-column layout (Nov 2026): each h2 + its list becomes a card; Weird and wonderful goes first.
  function wdGrid(m) {
    var hs = Array.prototype.filter.call(m.querySelectorAll("h2:not(.wd-title)"), function (h) { var n = h.nextElementSibling; return n && n.tagName === "UL"; });
    if (hs.length < 3 || m.querySelector(".wd-grid")) return;
    var grid = document.createElement("div"); grid.className = "wd-grid";
    hs[0].parentNode.insertBefore(grid, hs[0]);
    var secs = hs.map(function (h) { var sec = document.createElement("section"); sec.className = "wd-sec"; var ul = h.nextElementSibling; sec.appendChild(h); sec.appendChild(ul); return sec; });
    secs.sort(function (a, b) { return (/weird/i.test(b.textContent.slice(0, 60)) ? 1 : 0) - (/weird/i.test(a.textContent.slice(0, 60)) ? 1 : 0); });
    secs.forEach(function (sec) { grid.appendChild(sec); });
  }
  function weeklyDose() {
    var path = location.pathname;
    if (/^\/zebra-mail\/\d{4}-\d{2}-\d{2}\//.test(path)) { var m = document.querySelector("main"); if (m) { wdDecorate(m); wdGrid(m); } return; }
    if (!/^\/zebra-mail\/(index\.html)?$/.test(path)) return;
    var slot = document.getElementById("latest");
    if (!slot) return;
    if (slot.querySelector("ul, h2 ~ p")) { wdDecorate(slot); return; } // issue already inlined by the weekly build
    var first = slot.querySelector('a[href^="/zebra-mail/20"]') || document.querySelector("#issues a");
    if (!first || !window.fetch || !window.DOMParser) return;
    fetch(first.getAttribute("href")).then(function (r) { return r.ok ? r.text() : ""; }).then(function (html) {
      if (!html) return;
      var d = new DOMParser().parseFromString(html, "text/html"), src = d.querySelector("main"); if (!src) return;
      var h1 = src.querySelector("h1"), lede = src.querySelector(".lede"), box = document.createElement("div");
      box.className = "wd-latest";
      box.innerHTML = '<p class="wd-kick">Latest issue</p><h2 class="wd-title"><a href="' + first.getAttribute("href") + '">' + (h1 ? h1.textContent : "Latest issue") + "</a></h2>" + (lede ? '<p class="lede">' + lede.innerHTML + "</p>" : "");
      var node = src.querySelector("h2");
      while (node) {
        if (node.tagName === "H3" || (node.id === "nl-slot") || (node.querySelector && node.querySelector(".play-cta"))) break;
        var next = node.nextElementSibling; box.appendChild(document.importNode(node, true)); node = next;
      }
      box.insertAdjacentHTML("beforeend", '<p><a class="play-cta" href="' + first.getAttribute("href") + '">Open this issue, with sources ›</a></p>');
      slot.innerHTML = ""; slot.appendChild(box); wdDecorate(box);
    }).catch(function () {});
  }
  // ---------- secrets (Nov 2026). Flags live in localStorage "mw-secret-<id>"; badges show as ??? until found ----------
  // 1 Night Shift game: tap Locum (the bat) 3 times on any page where he isn't a link, or type "locum" anywhere.
  // 2 Mascot whispers: tap any unlinked mascot 3 times for its secret.
  // 3 Logo: tap the logo 3 times on the home page and Basil knocks something off the page.
  // 4 Konami code (keyboard) or type "march": the mascot parade.
  // 5 Cookie hunt: a tiny cookie hides on a few pages each day. One find per day counts.
  // 6 Night shift look: midnight to 4am (your time) the site goes dark and Locum clocks on.
  // 7 Type "codeblue": crash call. 8 Type "scrawl": doctor's handwriting for 15 s. 9 Sit idle 3 min: Kip falls asleep.
  // 14 Tap the footer tagline 5 times: the Cabinet of Curiosities, a clickable list of the typed secrets plus clues for the rest.
  // 13 (Nov 2026) The hidden For DA page (/da/) is now reached from a faint pencil link on the Cryptoplexy page (typing "astle" fired on "Newcastle", so it was removed).
  // 10 Friday 4:55 to 5:10pm: the Friday referral pill. 11 Browser console: a note and mw.ward().
  // 12 Type "basil": Basil knocks something off any page. Type "clove" (works on game keyboards too, e.g. as a Wordemic guess): Clover reviews the page and stamps it. Type "bothcats": chaos, then an incident report.
  // Secrets and easter eggs live in /assets/secrets.js (24 Nov 2026), loaded once the page is idle so first paint is lighter.
  (function () {
    function go() {
      var s = document.createElement("script"); s.src = "/assets/secrets.js?v=8"; s.async = true;
      s.onload = function () { try { window.MW_secrets(checkBadges, esc2, get, set, mwFullNear, root, sydToday); } catch (e) {} };
      document.head.appendChild(s);
    }
    function later() { if (window.requestIdleCallback) requestIdleCallback(go, { timeout: 2500 }); else setTimeout(go, 1200); }
    if (document.readyState === "complete") later(); else window.addEventListener("load", later);
  })();
  // Night shift look (stays here so the dark theme applies straight away): midnight to 4am the site goes dark.
  (function () {
    function flag(id) { set("mw-secret-" + id, 1); try { checkBadges(); } catch (e) {} }
    function pill(txt, ms) {
      var t = document.createElement("div"); t.className = "mw-secret-pill"; t.setAttribute("role", "status"); t.innerHTML = txt;
      document.body.appendChild(t); setTimeout(function () { t.classList.add("out"); setTimeout(function () { t.remove(); }, 400); }, ms || 3200); return t;
    }
    (function () {
      var hr = new Date().getHours();
      if (hr >= 4) return;
      if (get("mw-theme", "system") === "system") root.setAttribute("data-theme", "dark");
      root.classList.add("mw-night");
      flag("nightmode");
      // 13 Dec 2026 (owner): never pop over a game board, and never over a content page either. Someone
      // reading a fact sheet about their own infection at 1am does not need a bat telling them to go to bed.
      if (document.querySelector("#mrg, canvas, [data-game], .mg-page, main.game, main.doc")) return;
      if (!sessionStorage || sessionStorage.getItem("mw-night-seen")) return;
      try { sessionStorage.setItem("mw-night-seen", "1"); } catch (e) {}
      setTimeout(function () { pill('<img src="/assets/mascots/grandrounds.svg" alt="" width="28" height="28"> Night shift. Locum’s on. Go to bed soon.', 4200); }, 1200);
    })();
  })();
  // ---------- visible breadcrumb line on content pages (Home › Conditions › Gout) ----------
  // Drawn from the page's BreadcrumbList JSON-LD (added by _scripts/add_breadcrumbs.py), so the
  // two always agree. Content pages only (main.doc); game play screens keep JSON-LD only.
  (function () {
    function findList(o) {
      if (!o || typeof o !== "object") return null;
      if (o["@type"] === "BreadcrumbList") return o;
      var ks = Object.keys(o);
      for (var i = 0; i < ks.length; i++) { var r = findList(o[ks[i]]); if (r) return r; }
      return null;
    }
    function draw() {
      var main = document.querySelector("main.doc");
      if (!main || main.querySelector(".mw-crumbs")) return;
      var list = null, isGame = false;
      [].forEach.call(document.querySelectorAll('script[type="application/ld+json"]'), function (s) {
        try {
          var j = JSON.parse(s.textContent);
          if (j && j["@type"] === "WebApplication") isGame = true;
          if (!list) list = findList(j);
        } catch (e) {}
      });
      if (isGame || !list || !list.itemListElement || list.itemListElement.length < 2) return;
      var el = list.itemListElement, nav = document.createElement("nav"), ol = document.createElement("ol");
      nav.className = "mw-crumbs"; nav.setAttribute("aria-label", "Breadcrumb");
      el.forEach(function (it, i) {
        var li = document.createElement("li"), last = i === el.length - 1, name = i === 0 ? "Home" : it.name;
        var path = String(it.item || "").replace(/^https?:\/\/[^/]+/, "") || "/";
        if (last) { var sp = document.createElement("span"); sp.setAttribute("aria-current", "page"); sp.textContent = name; li.appendChild(sp); }
        else { var a = document.createElement("a"); a.href = path; a.textContent = name; li.appendChild(a); }
        ol.appendChild(li);
      });
      nav.appendChild(ol);
      // a hand-written "Parent › Page" line duplicates the crumbs: hide it
      var meta = main.querySelector(":scope > .meta");
      if (meta && meta.textContent.indexOf("›") >= 0) meta.hidden = true;
      main.insertBefore(nav, main.firstChild);
    }
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", draw); else draw();
  })();
  // ---------- long source lists: fold behind "Show all N sources" on screen (keeps long pages shorter on phones) ----------
  (function () {
    function fold() {
      Array.prototype.forEach.call(document.querySelectorAll("main ul.src"), function (ul) {
        var n = ul.children.length, h = ul.previousElementSibling;
        if (n <= 8 || ul.closest("details") || !h || !/^H[23]$/.test(h.tagName)) return;
        var d = document.createElement("details"), sm = document.createElement("summary");
        d.className = "src-fold"; sm.textContent = "Show all " + n + " " + h.textContent.trim().toLowerCase();
        ul.parentNode.insertBefore(d, ul); d.appendChild(sm); d.appendChild(ul);
      });
    }
    window.addEventListener("beforeprint", function () { Array.prototype.forEach.call(document.querySelectorAll("details.src-fold:not([open])"), function (d) { d.setAttribute("open", ""); d.setAttribute("data-print-open", ""); }); });
    window.addEventListener("afterprint", function () { Array.prototype.forEach.call(document.querySelectorAll("details[data-print-open]"), function (d) { d.removeAttribute("open"); d.removeAttribute("data-print-open"); }); });
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", fold); else fold();
  })();
  // 21 Dec 2026 (owner): type "zebra" anywhere and Ziggy marches across the bottom of the screen.
  // No caption, no sound, nothing to dismiss: she walks on, walks off, and that is the whole joke.
  // Works from the keyboard and from any text input (game answer boxes included).
  (function () {
    var buf = "", busy = 0;
    function march() {
      if (busy || document.querySelector(".mw-zig")) return;
      busy = 1;
      var d = document.createElement("div");
      d.className = "mw-zig";
      d.setAttribute("aria-hidden", "true");
      d.innerHTML = '<img src="/assets/mascots/zebritis.svg" width="96" height="96" alt="">';
      document.body.appendChild(d);
      setTimeout(function () { d.remove(); busy = 0; }, 7000);
    }
    function feed(ch) {
      buf = (buf + ch).slice(-8).toLowerCase();
      if (buf.indexOf("zebra") >= 0) { buf = ""; march(); }
    }
    document.addEventListener("keydown", function (e) {
      if (e.ctrlKey || e.metaKey || e.altKey) return;
      if (e.key && e.key.length === 1) feed(e.key);
    }, true);
    document.addEventListener("input", function (e) {
      var v = e.target && typeof e.target.value === "string" ? e.target.value : "";
      if (v && v.toLowerCase().slice(-8).indexOf("zebra") >= 0) march();
    }, true);
  })();

  // 21 Dec 2026 (owner): quiz pages get the same "Keep playing" strip under the questions, so a
  // quiz finishes somewhere rather than at a full stop. The quiz builder leaves an empty mount.
  (function () {
    function mount() {
      var m = document.getElementById("mw-keepplaying");
      if (!m || m.firstChild) return;
      // 25 Dec 2026 (owner): a game using this mount would otherwise list itself, because the
      // quiz pages it was built for are not in the run. data-game names the game to leave out.
      try { m.appendChild(keepStrip(m.getAttribute("data-game") || "", "/")); } catch (e) {}
    }
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", mount); else mount();
  })();

  window.MW = { hub: hub, game: game, modal: modal, page: page, feedback: feedback };
})();
