# /site-stats/: public "games played" stats. Live data from the presence server's /history endpoint
# (anonymous daily counts only). Linked from the "games played today" line on the home page and game pages.
import os as _os3, re as _re3
_SS_CSS = '''<style>
.ss-kpis{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin:14px 0 6px}
@media(min-width:600px){.ss-kpis{grid-template-columns:repeat(4,minmax(0,1fr))}}
.ss-k{background:var(--card,#fff);border:1px solid var(--line,#E7E0F2);border-radius:14px;padding:12px 14px}
.ss-k b{display:block;font:700 26px var(--title);color:var(--ink);font-variant-numeric:tabular-nums;line-height:1.15}
.ss-k span{font-size:12.5px;color:var(--muted)}
.ss-box{background:var(--card,#fff);border:1px solid var(--line,#E7E0F2);border-radius:14px;padding:12px 14px 10px;margin:10px 0 18px}
.ss-box svg{display:block;width:100%;height:auto;overflow:visible}
.ss-box .ax{font:17px var(--body);fill:var(--muted)}@media(min-width:600px){.ss-box .ax{font-size:12px}}
.ss-bar{fill:var(--brand,#4A3480)}.ss-bar.today{fill:#D69A00}
.ss-cap{font-size:12.5px;color:var(--muted);margin:6px 0 0}
.doc ul.ss-list{list-style:none;padding:0;margin:0;display:grid;gap:7px}
.ss-list li{display:grid;grid-template-columns:minmax(0,9em) minmax(0,1fr) auto;gap:10px;align-items:center;font-size:14px}
.ss-box h3{font:700 14px var(--body);margin:14px 0 8px;color:var(--ink)}.ss-box h3:first-child{margin-top:2px}
.ss-list span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ss-prog{height:10px;border-radius:5px;background:var(--line,#E7E0F2);overflow:hidden;margin:2px 0 0}.ss-prog i{display:block;height:100%;background:#D69A00;border-radius:5px}
.ss-leg{display:flex;align-items:center;gap:8px}.ss-leg i{flex:0 0 90px;height:8px;border-radius:4px;background:linear-gradient(90deg,rgb(214,202,240),rgb(74,52,128))}
.ss-todo{margin-top:12px}.ss-todo summary{cursor:pointer;font-weight:700;color:var(--ink)}.ss-todo small{color:var(--muted);font-weight:500}
.doc .ss-todo ul{list-style:none;padding:0;margin:0 0 6px;display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:3px 10px;font-size:13.5px}
.ss-todo li{color:var(--muted)}.ss-todo li.on{color:var(--ink);font-weight:600}
.ss-list a{text-decoration:none;color:var(--ink);font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ss-list i{display:block;height:10px;border-radius:5px;background:var(--brand,#4A3480);min-width:3px}
.ss-list em{font-style:normal;font-variant-numeric:tabular-nums;color:var(--muted);font-size:13px}
.ss-tabs{display:flex;gap:6px;margin:0 0 10px}
.ss-tabs button{font:600 13px var(--body);padding:6px 12px;border-radius:999px;border:1px solid var(--line);background:transparent;color:var(--ink);cursor:pointer}
.ss-tabs button[aria-pressed="true"]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
#ss-wait{color:var(--muted)}
</style>'''
_SS_JS = r'''<script>
(function () {
  var API = "https://mw-presence.onrender.com/history?days=", box = document.getElementById("ss");
  function nf(n) { return Math.round(n).toLocaleString("en-AU"); }
  function nice(d, o) { return new Date(d + "T00:00:00Z").toLocaleDateString("en-AU", Object.assign({ timeZone: "UTC" }, o || { day: "numeric", month: "short" })); }
  function gname(id) { var g = (window.MW_GAMES || []).filter(function (x) { return x.id === id; })[0]; return g ? [g.name, "/" + (g.path || id + "/")] : [id.charAt(0).toUpperCase() + id.slice(1), null]; }
  function bars(vals, labels, hl, h) {
    var W = 600, H = h || 160, max = Math.max.apply(null, vals.concat([1])), n = vals.length, bw = W / n, s = "";
    var step = Math.pow(10, Math.floor(Math.log10(max))), top = Math.ceil(max / step) * step;
    for (var t = 0; t <= 2; t++) { var y = H - H * t / 2; s += '<line x1="0" x2="' + W + '" y1="' + y + '" y2="' + y + '" stroke="var(--line)" stroke-width="1"/><text class="ax" x="' + W + '" y="' + (y - 3) + '" text-anchor="end">' + nf(top * t / 2) + "</text>"; }
    vals.forEach(function (v, i) { var bh = v / top * H; s += '<rect class="ss-bar' + (i === hl ? " today" : "") + '" x="' + (i * bw + bw * 0.12) + '" y="' + (H - bh) + '" width="' + Math.max(1, bw * 0.76) + '" height="' + Math.max(v ? 1 : 0, bh) + '" rx="' + Math.min(3, bw * 0.3) + '"><title>' + labels[i] + ": " + nf(v) + "</title></rect>"; });
    var every = Math.ceil(n / 5);
    labels.forEach(function (l, i) { if (i % every === 0 || i === n - 1) s += '<text class="ax" x="' + (i * bw + bw / 2) + '" y="' + (H + 15) + '" text-anchor="middle">' + l + "</text>"; });
    return '<svg viewBox="-2 -6 ' + (W + 4) + " " + (H + 24) + '" role="img" aria-label="Bar chart">' + s + "</svg>";
  }
  function list(obj) {
    var ks = Object.keys(obj).filter(function (k) { return obj[k] > 0 && k !== "home"; }).sort(function (a, b) { return obj[b] - obj[a]; }), max = ks.length ? obj[ks[0]] : 1;
    if (!ks.length) return '<p class="ss-cap">No games finished yet.</p>';
    return '<ul class="ss-list">' + ks.map(function (k) { var g = gname(k); return "<li>" + (g[1] ? '<a href="' + g[1] + '">' + g[0] + "</a>" : "<span>" + g[0] + "</span>") + '<i style="width:' + Math.max(2, obj[k] / max * 100) + '%"></i><em>' + nf(obj[k]) + "</em></li>"; }).join("") + "</ul>";
  }
  function render(j, span) {
    var D = j.days || [], first = D.findIndex(function (x) { return x.n > 0; });
    if (first > 0) D = D.slice(first);
    var T = D[D.length - 1] || { n: j.today || 0, g: {} }, Y = D[D.length - 2] || { n: 0 };
    var last7 = D.slice(-8, -1), avg = last7.length ? last7.reduce(function (a, x) { return a + x.n; }, 0) / last7.length : 0;
    var best = D.slice(0, -1).reduce(function (a, x) { return x.n > a.n ? x : a; }, { n: 0, d: "" });
    var total = D.reduce(function (a, x) { return a + x.n; }, 0);
    var wk = {}; D.slice(-7).forEach(function (x) { for (var k in x.g) wk[k] = (wk[k] || 0) + x.g[k]; });
    var h = '<div class="ss-kpis">' +
      '<div class="ss-k"><b>' + nf(T.n) + "</b><span>Games played today</span></div>" +
      '<div class="ss-k"><b>' + nf(Y.n) + "</b><span>Yesterday</span></div>" +
      '<div class="ss-k"><b>' + nf(avg) + "</b><span>Daily average, last 7 days</span></div>" +
      '<div class="ss-k"><b>' + nf(best.n) + "</b><span>Best day" + (best.d ? " (" + nice(best.d) + ")" : "") + "</span></div></div>";
    h += '<h2>Games played each day</h2><div class="ss-tabs" role="group" aria-label="Time span"><button type="button" data-d="30" aria-pressed="' + (span === 30) + '">30 days</button><button type="button" data-d="90" aria-pressed="' + (span === 90) + '">90 days</button><button type="button" data-d="365" aria-pressed="' + (span === 365) + '">1 year</button></div>';
    h += '<div class="ss-box">' + bars(D.map(function (x) { return x.n; }), D.map(function (x) { return nice(x.d); }), D.length - 1) + '<p class="ss-cap">Sydney days. Today so far in gold. ' + nf(total) + " games in this period.</p></div>";
    // Site visits (2 Dec 2026): page views (every page load) and visitors (each browser once a day, counted since 24 Nov)
    var PV = D.filter(function (x) { return x.pv > 0; });
    if (PV.length) {
      var vis = function (x) { var t = 0; for (var k in x.c || {}) t += x.c[k]; return t; }, pT = T.pv || 0, vT = vis(T), pTot = PV.reduce(function (a, x) { return a + x.pv; }, 0),
        p7 = D.slice(-8, -1).filter(function (x) { return x.pv > 0; }), pAvg = p7.length ? p7.reduce(function (a, x) { return a + x.pv; }, 0) / p7.length : 0;
      h += "<h2>Site visits</h2>" + '<div class="ss-kpis">' +
        '<div class="ss-k"><b>' + nf(pT) + "</b><span>Page views today</span></div>" +
        '<div class="ss-k"><b>' + (vT ? nf(vT) : "–") + "</b><span>Visitors today</span></div>" +
        '<div class="ss-k"><b>' + nf(pAvg) + "</b><span>Page views a day, last 7 days</span></div>" +
        '<div class="ss-k"><b>' + nf(pTot) + "</b><span>Page views in this period</span></div></div>" +
        '<div class="ss-box">' + bars(PV.map(function (x) { return x.pv; }), PV.map(function (x) { return nice(x.d); }), PV[PV.length - 1] === T ? PV.length - 1 : -1) +
        '<p class="ss-cap">Page views each day (every page load across the site). Visitors count each browser once a day.</p></div>';
    }
    h += "<h2>Today by game</h2>" + '<div class="ss-box">' + list(T.g || {}) + "</div>";
    h += "<h2>Last 7 days by game</h2>" + '<div class="ss-box">' + list(wk) + "</div>";
    var cc = {}, ccT = 0; D.forEach(function (x) { for (var k in x.c || {}) { cc[k] = (cc[k] || 0) + x.c[k]; ccT += x.c[k]; } }); // countries, 2 Dec 2026
    if (ccT) { var ck = Object.keys(cc).sort(function (a, b) { return cc[b] - cc[a]; });
      h += "<h2>Where players are from</h2>" + '<div class="ss-box">' + rows(ck.slice(0, 12).map(function (k) { return { l: flag(k) + " " + cname(k), c: cc[k], p: cc[k] / ccT * 100 }; }), true) +
        '<p class="ss-cap">' + ck.filter(function (k) { return k !== "ZZ"; }).length + " countries in this period. Each browser counts once a day, worked out from its time zone. No IP addresses stored.</p></div>"; }
    h += '<h2>Top pages (not games)</h2><div id="ss-pages"><p class="ss-cap">Loading…</p></div>';
    h += '<div id="ss-gc"></div>';
    if (j.hourDays) h += "<h2>When people play</h2>" + '<div class="ss-box">' + bars(j.hours.map(function (v) { return v / j.hourDays; }), j.hours.map(function (v, i) { return (i % 12 || 12) + (i < 12 ? "am" : "pm"); }), -1, 120) + '<p class="ss-cap">Average games finished per hour, Sydney time, over the last ' + j.hourDays + " days.</p></div>";
    h += '<h2>Around the world</h2><div id="ss-world"><p class="ss-cap">Loading…</p></div>';
    h += '<h2>All time</h2><div id="ss-all"><p class="ss-cap">Loading…</p></div>';
    h += '<h2>Hardest puzzles this week</h2><div class="ss-box" id="ss-hard"><p class="ss-cap">Loading…</p></div>';
    box.innerHTML = h;
    Array.prototype.forEach.call(box.querySelectorAll(".ss-tabs button"), function (b) { b.onclick = function () { load(+b.getAttribute("data-d")); }; });
    hardest(); allTime(); goat(span); topPg(span);
  }
  function flag(cc) { return /^[A-Z]{2}$/.test(cc) && cc !== "ZZ" ? String.fromCodePoint.apply(null, cc.split("").map(function (c) { return 127397 + c.charCodeAt(0); })) : "🌐"; }
  function cname(cc) { if (cc === "ZZ" || !cc) return "Unknown"; try { return new Intl.DisplayNames(["en-AU"], { type: "region" }).of(cc) || cc; } catch (e) { return cc; } }
  function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function rows(R, pct) { // [{l: label html, c: count, p: optional %}]
    if (!R.length) return '<p class="ss-cap">Nothing yet.</p>';
    var max = Math.max.apply(null, R.map(function (x) { return x.c; }));
    return '<ul class="ss-list">' + R.map(function (x) { return "<li><span>" + x.l + '</span><i style="width:' + Math.max(2, x.c / max * 100) + '%"></i><em>' + (pct && x.p !== undefined ? Math.round(x.p) + "%" : nf(x.c)) + "</em></li>"; }).join("") + "</ul>";
  }
  // GoatCounter (2 Dec 2026): visitors, top pages, where they came from, devices. The server holds the key; hidden if it isn't set up.
  var gcJ = {};
  function goat(span) {
    var el = document.getElementById("ss-gc"); if (!el) return;
    var days = span >= 365 ? 365 : span >= 90 ? 90 : 30;
    function sh(j) {
      if (!j || !j.ok) { el.innerHTML = ""; return; }
      function part(t, R, fn) { var tot = R.reduce(function (a, x) { return a + x.c; }, 0); return R.length ? "<h3>" + t + "</h3>" + rows(R.slice(0, 8).map(function (x) { return { l: fn ? fn(x) : esc(x.n), c: x.c, p: x.c / tot * 100 }; }), true) : ""; }
      el.innerHTML = "<h2>Visitors</h2>" + '<div class="ss-kpis"><div class="ss-k"><b>' + nf(j.visitors || 0) + "</b><span>Visitors, last " + days + " days</span></div>" +
        '<div class="ss-k"><b>' + nf((j.visitors || 0) / days) + "</b><span>Visitors a day, on average</span></div></div>" +
        '<div class="ss-box">' + part("Top pages", (j.pages || []).map(function (x) { return { n: x.n, c: x.c }; }), function (x) { return '<a href="' + esc(x.n) + '">' + esc(x.n === "/" ? "Home" : x.n) + "</a>"; }) +
        part("Countries", j.countries || []) + part("Where visitors came from", j.refs || [], function (x) { return esc(x.n || "Direct or unknown"); }) +
        part("Devices", j.sizes || []) + part("Browsers", j.browsers || []) + part("Systems", j.systems || []) + part("Languages", j.languages || []) +
        '<p class="ss-cap">From GoatCounter, a privacy-friendly counter with no cookies. Shares are of visitors in each list.</p></div>';
    }
    if (gcJ[days]) return sh(gcJ[days]);
    fetch("https://mw-presence.onrender.com/gc?days=" + days, { mode: "cors" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) { gcJ[days] = j; sh(j); }).catch(function () { el.innerHTML = ""; });
  }
  // World map (2 Dec 2026): all-time countries from the 365-day history, a heat map, "X of 195", and a tick-off list by continent.
  // Map outlines: Natural Earth (public domain) via world-atlas, projected to /site-stats/world.json.
  var UN = { Africa: "DZ AO BJ BW BF BI CV CM CF TD KM CG CD CI DJ EG GQ ER SZ ET GA GM GH GN GW KE LS LR LY MG MW ML MR MU MA MZ NA NE NG RW ST SN SC SL SO ZA SS SD TZ TG TN UG ZM ZW",
    Asia: "AF AM AZ BH BD BT BN KH CN CY GE IN ID IR IQ IL JP JO KZ KW KG LA LB MY MV MN MM NP KP OM PK PS PH QA SA SG KR LK SY TJ TH TL TR TM AE UZ VN YE",
    Europe: "AL AD AT BY BE BA BG HR CZ DK EE FI FR DE GR HU IS IE IT LV LI LT LU MT MD MC ME NL MK NO PL PT RO RU SM RS SK SI ES SE CH UA GB VA",
    "North America": "AG BS BB BZ CA CR CU DM DO SV GD GT HT HN JM MX NI PA KN LC VC TT US", "South America": "AR BO BR CL CO EC GY PY PE SR UY VE",
    Oceania: "AU FJ KI MH FM NR NZ PW PG WS SB TO TV VU" }; // 193 UN members plus the 2 observer states (Vatican City, Palestine) = 195
  var ALLC = []; for (var ct in UN) ALLC = ALLC.concat(UN[ct].split(" "));
  var worldG = null;
  function world(j) {
    var el = document.getElementById("ss-world"); if (!el) return;
    var cnt = {}, first = {}; ((j && j.days) || []).forEach(function (x) { for (var k in x.c || {}) if (x.c[k] > 0 && k !== "ZZ") { cnt[k] = (cnt[k] || 0) + x.c[k]; if (!first[k]) first[k] = x.d; } });
    var got = ALLC.filter(function (k) { return cnt[k]; }), extra = Object.keys(cnt).filter(function (k) { return ALLC.indexOf(k) < 0; }), max = 1;
    for (var k in cnt) max = Math.max(max, cnt[k]);
    var newest = Object.keys(first).sort(function (a, b) { return first[b] < first[a] ? -1 : first[b] > first[a] ? 1 : cnt[a] - cnt[b]; })[0];
    function col(n) { if (!n) return "var(--line,#E7E0F2)"; var t = Math.log(1 + n) / Math.log(1 + max), a = [214, 202, 240], b = [74, 52, 128]; return "rgb(" + a.map(function (v, i) { return Math.round(v + (b[i] - v) * t); }).join(",") + ")"; }
    function draw(w) {
      var s = '<svg viewBox="0 0 ' + w.w + " " + w.h + '" role="img" aria-label="World map of where players are from">';
      for (var c in w.p) s += '<path d="' + w.p[c] + '" fill="' + col(cnt[c]) + '" stroke="var(--card,#fff)" stroke-width=".6"><title>' + esc(cname(c === "_" ? "ZZ" : c)) + (cnt[c] ? ": " + nf(cnt[c]) : "") + "</title></path>";
      for (var d in w.dot) if (cnt[d]) s += '<circle cx="' + w.dot[d][0] + '" cy="' + w.dot[d][1] + '" r="3.2" fill="' + col(cnt[d]) + '" stroke="var(--card,#fff)" stroke-width=".8"><title>' + esc(cname(d)) + ": " + nf(cnt[d]) + "</title></circle>";
      var pc = got.length / ALLC.length * 100, h = '<div class="ss-kpis"><div class="ss-k"><b>' + got.length + " / " + ALLC.length + "</b><span>Countries reached" + (extra.length ? ", plus " + extra.length + " other territor" + (extra.length === 1 ? "y" : "ies") : "") + "</span></div>" +
        (newest ? '<div class="ss-k"><b>' + flag(newest) + " " + esc(cname(newest)) + "</b><span>Newest country (" + nice(first[newest]) + ")</span></div>" : "") + "</div>";
      h += '<div class="ss-box"><div class="ss-prog"><i style="width:' + Math.max(1, pc) + '%"></i></div><p class="ss-cap">' + Math.round(pc) + "% of the world’s 195 countries.</p>" + s + "</svg>" +
        '<p class="ss-cap ss-leg"><span>Fewer</span><i></i><span>More players</span></p>';
      h += '<details class="ss-todo"><summary>Countries to go: ' + (ALLC.length - got.length) + " left</summary>";
      for (var ct in UN) { var L = UN[ct].split(" ").map(function (k) { return [k, cname(k)]; }).sort(function (a, b) { return a[1].localeCompare(b[1]); }), n = L.filter(function (x) { return cnt[x[0]]; }).length;
        h += "<h3>" + ct + " <small>" + n + "/" + L.length + "</small></h3><ul>" + L.map(function (x) { var on = !!cnt[x[0]]; return '<li class="' + (on ? "on" : "") + '">' + (on ? "✅ " : "⬜ ") + flag(x[0]) + " " + esc(x[1]) + "</li>"; }).join("") + "</ul>"; }
      el.innerHTML = h + "</details></div>";
    }
    if (worldG) return draw(worldG);
    fetch("/site-stats/world.json").then(function (r) { return r.json(); }).then(function (w) { worldG = w; draw(w); }).catch(function () { el.innerHTML = ""; });
  }
  // Top non-game pages (2 Dec 2026): page loads by path, from the stats server (counted from 2 Dec 2026)
  var pgJ = {};
  function topPg(span) {
    var el = document.getElementById("ss-pages"); if (!el) return;
    var days = span >= 90 ? 90 : 30;
    function sh(j) {
      var games = {}; (window.MW_GAMES || []).forEach(function (g) { if (g.path) games[g.path.split("/")[0]] = 1; });
      var R = ((j && j.pages) || []).filter(function (x) { var seg = x[0].split("/")[1] || ""; return x[0] !== "/" && !games[seg] && !/^(basil-clover|stackulus|mergeon|sudokrine|nomulous|gaslitis|bunkemia|toxiquest|arcade|normie|weird|labs)$/.test(seg) && !/^\/(site-stats|games|labs)\/?$/.test(x[0]); }).slice(0, 15);
      if (!R.length) { el.innerHTML = '<p class="ss-cap">Counting started on 2 December 2026. Check back soon.</p>'; return; }
      var tot = R.reduce(function (a, x) { return a + x[1]; }, 0);
      el.innerHTML = '<div class="ss-box">' + rows(R.map(function (x) { var t = x[0].replace(/\/$/, "").split("/").pop().replace(/-/g, " "); t = t.charAt(0).toUpperCase() + t.slice(1);
        return { l: '<a href="' + esc(x[0]) + '">' + esc(t) + "</a>", c: x[1] }; }), false) + '<p class="ss-cap">Page loads in the last ' + days + " days, excluding games and the home page.</p></div>";
    }
    if (pgJ[days]) return sh(pgJ[days]);
    fetch("https://mw-presence.onrender.com/pages?days=" + days, { mode: "cors" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) { pgJ[days] = j; sh(j); }).catch(function () { el.innerHTML = '<p class="ss-cap">Couldn’t load right now.</p>'; });
  }
  // Hardest this week: lowest solve rate over 7 days (games with 20+ results). 26 Nov 2026
  var hardJ = null;
  function hardest() {
    var el = document.getElementById("ss-hard"); if (!el) return;
    function show(j) {
      var R = (j && j.rows) || [];
      if (!R.length) { el.innerHTML = '<p class="ss-cap">Not enough results yet this week.</p>'; return; }
      el.innerHTML = '<ul class="ss-list">' + R.slice(0, 5).map(function (x) { var g = gname(x.g), p = Math.round(x.w / x.n * 100);
        return "<li>" + (g[1] ? '<a href="' + g[1] + '">' + g[0] + "</a>" : "<span>" + g[0] + "</span>") + '<i style="width:' + Math.max(2, p) + '%"></i><em>' + p + "% solved</em></li>"; }).join("") +
        '</ul><p class="ss-cap">Share of finished games solved over the last 7 days, lowest first. Games with at least 20 results.</p>';
    }
    if (hardJ) return show(hardJ);
    fetch("https://mw-presence.onrender.com/hardest?days=7", { mode: "cors" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) { hardJ = j; show(j); })
      .catch(function () { el.innerHTML = '<p class="ss-cap">Couldn’t load this just now.</p>'; });
  }
  // All-time totals, busiest day ever and this month's favourite game (from the 365-day history). 26 Nov 2026
  var allJ = null;
  function allTime() {
    var el = document.getElementById("ss-all"); if (!el) return;
    function show(j) {
      world(j);
      var D = (j && j.days) || [], tot = 0, best = { n: 0, d: "" }, mon = {}, m0 = (j && j.day || "").slice(0, 7), act = 0;
      D.forEach(function (x) { tot += x.n; if (x.n) act++; if (x.n > best.n) best = x; if (x.d.slice(0, 7) === m0) for (var k in x.g) mon[k] = (mon[k] || 0) + x.g[k]; });
      var top = Object.keys(mon).filter(function (k) { return k !== "home"; }).sort(function (a, b) { return mon[b] - mon[a]; })[0], g = top ? gname(top) : null;
      el.innerHTML = '<div class="ss-kpis"><div class="ss-k"><b>' + nf(tot) + '</b><span>Games played since launch</span></div><div class="ss-k"><b>' + nf(best.n) + "</b><span>Busiest day ever" + (best.d ? " (" + nice(best.d, { day: "numeric", month: "short", year: "numeric" }) + ")" : "") + '</span></div>' +
        '<div class="ss-k"><b>' + nf(act ? tot / act : 0) + '</b><span>Average per day</span></div><div class="ss-k"><b>' + (g ? (g[1] ? '<a href="' + g[1] + '" style="color:inherit">' + g[0] + "</a>" : g[0]) : "–") + "</b><span>Most played this month" + (top ? " (" + nf(mon[top]) + ")" : "") + "</span></div></div>";
    }
    if (allJ) return show(allJ);
    fetch(API + 365, { mode: "cors" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) { allJ = j; show(j); }).catch(function () { el.innerHTML = '<p class="ss-cap">Couldn’t load this just now.</p>'; });
  }
  var cache = {};
  function load(span) {
    if (cache[span]) return render(cache[span], span);
    fetch(API + span, { mode: "cors" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) { if (!j) throw 0; cache[span] = j; render(j, span); })
      .catch(function () { box.innerHTML = '<p id="ss-wait">The stats server is waking up. Try again in a minute.</p>'; });
  }
  load(30);
})();
</script>'''
body = ('<p class="lede">How many Malady Wise puzzles get finished, every day. Live, anonymous counts: one tally when a puzzle is finished, never who finished it.</p>\n'
        + _SS_CSS + '<div id="ss"><p id="ss-wait">Loading the numbers…</p></div>\n' + _SS_JS +
        '<p class="meta">Counts come from finished daily puzzles (arcade games aren’t counted). Countries come from each browser’s time zone, and visitor numbers from GoatCounter. No cookies, names or personal data. Your own streaks and badges live on <a href="/me/">My stats</a>.</p>\n')
page("/site-stats/", "Malady Wise Stats: Games Played Every Day",
     "Live, anonymous stats for Malady Wise: daily medical puzzles finished today, each day for the past year, by game, and when people play.",
     "Games played", "Malady Wise stats", "Stats", [("Malady Wise", "/"), ("Games played", "/site-stats/")], body, [], [],
     [("All puzzles", "/medical-games/"), ("My stats", "/me/"), ("About", "/about/")], audience="Patient", about_type="WebPage")
_f3 = "site-stats/index.html"
if _os3.path.exists(_f3):
    _t3 = open(_f3, encoding="utf-8").read()
    _t3 = _re3.sub(r'<div class="fs-top">.*?</div>\n', "", _t3, count=1)
    _t3 = _re3.sub(r'<p class="meta"><em>Updated ([^.]+)\. For health professionals\.[^<]*</em></p>', r'<p class="meta">Updated \1.</p>', _t3)
    open(_f3, "w", encoding="utf-8").write(_t3)
