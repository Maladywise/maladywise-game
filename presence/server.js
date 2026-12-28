// Malady Wise presence counter.
// - Players online: pages send an anonymous ping every ~30s with a random per-tab ID held in memory (no cookies, no storage).
//   We count IDs seen in the last 75s. Nothing is written to disk; IPs are only used briefly for rate limiting.
// - Basil + Clover and Organ Drop leaderboards: all-time and today's daily challenge. Stores a chosen name, score, round and a random
//   per-browser game ID (so a player's best replaces their old score). Top 200 kept per board.
// - Sudokrine daily (sdaily): today's fastest solve times in whole seconds. Lower is better (an ascending board).
// - Site leaderboard (28 Dec 2026): pall = all-time medal points (a medal a day: Bronze 1 ... Iridium 7), r = puzzles solved;
//   pdaily = puzzles finished today, r = medal points today. Opt-in: only browsers that chose a name post.
// - Feedback: visitors report puzzle errors, image licence problems and bugs (POST /fb); owner reads them with the admin key.
// - Specialists tags: visitors suggest tags from a fixed list; shown only after 3 visitors agree and the owner approves.
// - Page attention (Sydney day): each ping adds 1 to that day's count for the page's first path segment
//   (about 30 seconds of a visible tab). Only the segment is stored, never the ID. /hubrank sums the last N days;
//   the weekly hubs workflow uses it to put the most-used hubs in the top menu.
// - Games played today (Sydney time): pages send one "done" when a puzzle is finished. Daily totals live in Render Key Value.
//   /history?days=N returns daily totals, per-game counts, per-page opens (o) and the 28-day hourly pattern for the public /site-stats/ page.
// - Zebritis live rarity: /zpick counts one list answer per device per prompt; /zcounts returns a day's counts.
const http = require("http");
const crypto = require("crypto");
const { createClient } = require("redis");
const TZCC = (() => { try { return require("./tzcc.json"); } catch (e) { return {}; } })(); // IANA time zone -> country code, from tzdata zone.tab

const PORT = process.env.PORT || 10000;
const ALLOWED = /^https?:\/\/(localhost(:\d+)?|127\.0\.0\.1(:\d+)?|([a-z0-9-]+\.)?maladywise\.com)$/i;
const WINDOW = 75 * 1000;

const seen = new Map();          // id -> { t, g }
const ipHits = new Map();        // ip -> { n, t }  (rate limit, in memory only)
let kv = null, memDay = "", memCount = 0, memGames = {};

if (process.env.REDIS_URL) {
  kv = createClient({ url: process.env.REDIS_URL });
  kv.on("error", (e) => console.error("kv", e.message));
  kv.connect().catch((e) => { console.error("kv connect", e.message); kv = null; });
}

function sydDay() { return new Intl.DateTimeFormat("en-CA", { timeZone: "Australia/Sydney" }).format(new Date()); }
function clean(s, n) { return String(s || "").toLowerCase().replace(/[^a-z0-9-]/g, "").slice(0, n); }
function limited(ip, max) {
  const now = Date.now(), r = ipHits.get(ip) || { n: 0, t: now };
  if (now - r.t > 60 * 60 * 1000) { r.n = 0; r.t = now; }
  r.n++; ipHits.set(ip, r); return r.n > max;
}
setInterval(() => {
  const cut = Date.now() - WINDOW;
  for (const [k, v] of seen) if (v.t < cut) seen.delete(k);
  const hcut = Date.now() - 60 * 60 * 1000;
  for (const [k, v] of ipHits) if (v.t < hcut) ipHits.delete(k);
}, 15000).unref();

async function today() {
  const d = sydDay();
  if (kv && kv.isReady) {
    try { const v = await kv.get("played:" + d); return Number(v || 0); } catch (e) {}
  }
  return memDay === d ? memCount : 0;
}
async function solvedToday() {
  const d = sydDay();
  if (kv && kv.isReady) {
    try { const h = await kv.hGetAll("games:" + d); const o = {}; for (const k in h) o[k] = Number(h[k] || 0); return o; } catch (e) {}
  }
  return memDay === d ? Object.assign({}, memGames) : {};
}
// ---------- "heat" of today's games-played count, relative to the usual pace for this time of day ----------
// expect = average, over up to 28 previous days, of games finished by this time of day (hourly counts, or the
// day total x share of the day elapsed for days with no hourly data). bestPrev = best whole day before today.
function sydHour() { return Number(new Intl.DateTimeFormat("en-AU", { timeZone: "Australia/Sydney", hour: "numeric", hourCycle: "h23" }).format(new Date())) % 24; }
function sydMinute() { return new Date().getUTCMinutes(); }
function dayAgo(i) { return new Intl.DateTimeFormat("en-CA", { timeZone: "Australia/Sydney" }).format(new Date(Date.now() - i * 864e5)); }
let heatCache = { t: 0, v: null };
let popCache = { t: 0, k: 0, v: null };
async function heat() {
  if (Date.now() - heatCache.t < 5 * 60 * 1000 && heatCache.v) return heatCache.v;
  let v = null;
  if (kv && kv.isReady) {
    try {
      const h = sydHour(), frac = (h + sydMinute() / 60) / 24;
      let sum = 0, n = 0, best = { n: 0, day: "" }; const past = [];
      for (let i = 1; i <= 120; i++) {
        const d = dayAgo(i), tot = Number(await kv.get("played:" + d) || 0);
        if (tot > best.n) best = { n: tot, day: d };
        if (i > 28 || !tot) continue;
        const hr = await kv.hGetAll("playedh:" + d);
        let upto;
        if (hr && Object.keys(hr).length) {
          upto = 0; for (const k in hr) { const kh = Number(k); if (kh < h) upto += Number(hr[k]); else if (kh === h) upto += Number(hr[k]) * sydMinute() / 60; }
        } else upto = tot * frac;
        sum += upto; n++; past.push(Math.round(upto));
      }
      v = { expect: n ? Math.round(sum / n * 10) / 10 : 0, days: n, best, past }; // past = games by this time of day on each of the last 28 days (for the percentile heat level)
    } catch (e) { v = null; }
  }
  heatCache = { t: Date.now(), v }; return v;
}

// ---------- public history for /site-stats/: daily totals, per-game counts and hourly pattern (all anonymous counts) ----------
let histCache = { t: 0, k: "", v: null };
const hardCache = {};
// GoatCounter summary for /site-stats/ (2 Dec 2026). Needs GOATCOUNTER_TOKEN (read-only API key) in Render's environment; never in the repo.
// Cached 30 min per span so the public page never hits GoatCounter's rate limit.
const gcCache = {};
async function goat(days) {
  const tok = process.env.GOATCOUNTER_TOKEN || "", site = process.env.GOATCOUNTER_SITE || "maladywise";
  if (!tok) return { ok: false, why: "no token" };
  const c = gcCache[days]; if (c && Date.now() - c.t < 30 * 60 * 1000) return c.v;
  const end = new Date(), start = new Date(end.getTime() - days * 864e5), base = "https://" + site + ".goatcounter.com/api/v0/stats/";
  const iso = (d) => d.toISOString().slice(0, 19) + "Z", qs = "?start=" + iso(start) + "&end=" + iso(end);
  const get = async (path, extra) => { const r = await fetch(base + path + qs + (extra || ""), { headers: { Authorization: "Bearer " + tok, "Content-Type": "application/json" } }); if (!r.ok) { let b = ""; try { b = (await r.text()).replace(/\s+/g, " ").slice(0, 120); } catch (e) {} throw new Error(path + " " + r.status + " " + b); } return r.json(); };
  const pick = (j) => ((j && j.stats) || []).map((x) => ({ n: x.name || x.id || "", c: x.count || 0 })).filter((x) => x.c > 0);
  try {
    const out = { ok: true, days };
    const tot = await get("total"); out.visitors = tot.total || 0;
    const parts = [["countries", "locations"], ["refs", "toprefs"], ["browsers", "browsers"], ["systems", "systems"], ["sizes", "sizes"], ["languages", "languages"]];
    for (const [k, path] of parts) { try { out[k] = pick(await get(path, "&limit=10")); } catch (e) { out[k] = []; } }
    try { const h = await get("hits", "&limit=10"); out.pages = ((h && h.hits) || []).filter((x) => !x.event).map((x) => ({ n: x.path, t: x.title || "", c: x.count || 0 })); } catch (e) { out.pages = []; }
    gcCache[days] = { t: Date.now(), v: out }; return out;
  } catch (e) { return { ok: false, why: String(e.message || e).slice(0, 200) }; }
}
// Zebritis rarity data (4 Dec 2026): counts of GoatCounter events under a prefix (zebritis-answer/, zebritis-suggest/, normie/...).
// Public and read-only: the key stays in Render's environment. Cached 6 hours.
const evCache = {};
async function goatEvents(prefix, days) {
  const tok = process.env.GOATCOUNTER_TOKEN || "", site = process.env.GOATCOUNTER_SITE || "maladywise";
  if (!tok) return { ok: false, why: "no token" };
  const ck = prefix + "|" + days, c = evCache[ck]; if (c && Date.now() - c.t < 6 * 3600 * 1000) return c.v;
  const api = "https://" + site + ".goatcounter.com/api/v0/", H = { headers: { Authorization: "Bearer " + tok, "Content-Type": "application/json" } };
  const nap = (ms) => new Promise((ok) => setTimeout(ok, ms));
  const getj = async (u) => { let r; for (let t = 0; t < 6; t++) { await nap(250); r = await fetch(api + u, H); if (r.status !== 429) break; await nap(1500 * (t + 1)); } if (!r.ok) { let b = ""; try { b = (await r.text()).slice(0, 120); } catch (e) {} throw new Error(u.split("?")[0] + " " + r.status + " " + b); } return r.json(); };
  try {
    const ids = {}; let after = 0, scanned = 0; const evs = [];
    for (let guard = 0; guard < 200; guard++) {
      const j = await getj("paths?Limit=200&limit=200" + (after ? "&After=" + after + "&after=" + after : "")), before = after;
      for (const x of j.paths || []) { scanned++; after = x.id; // cursor = last id on the page (pages may not be in ascending order)
        const pth = String(x.path || "").replace(/^\//, ""); if (x.event && evs.length < 5) evs.push(pth); if (pth.indexOf(prefix) === 0) ids[x.id] = x.path; }
      if (!(j.paths || []).length || after === before) break; // page until empty (the "more" flag is unreliable)
    }
    const end = new Date(), start = new Date(end.getTime() - days * 864e5), iso = (d) => d.toISOString().slice(0, 13) + ":00:00Z";
    const list = Object.keys(ids), counts = {};
    for (let i = 0; i < list.length; i += 50) {
      const chunk = list.slice(i, i + 50), q = chunk.map((id) => "&include_paths=" + id).join("");
      const j = await getj("stats/hits?limit=100&start=" + iso(start) + "&end=" + iso(end) + q);
      for (const h of j.hits || []) if (h.count) counts[String(h.path).replace(/^\//, "")] = h.count;
    }
    const v = { ok: true, prefix, days, scanned, matched: list.length, sampleEvents: evs, n: Object.keys(counts).length, counts };
    evCache[ck] = { t: Date.now(), v }; return v;
  } catch (e) { return { ok: false, why: String(e.message || e).slice(0, 200) }; }
}
async function history(days) {
  const key = String(days);
  if (Date.now() - histCache.t < 10 * 60 * 1000 && histCache.k === key && histCache.v) return histCache.v;
  const out = { days: [], hours: new Array(24).fill(0), hourDays: 0 };
  if (kv && kv.isReady) {
    try {
      for (let i = days - 1; i >= 0; i--) {
        const d = dayAgo(i), tot = Number(await kv.get("played:" + d) || 0);
        const g = await kv.hGetAll("games:" + d), games = {};
        for (const k in g) games[k] = Number(g[k] || 0);
        const pv = Number(await kv.get("pv:" + d) || 0);
        const oh = await kv.hGetAll("opens:" + d), o = {};
        for (const k in oh || {}) o[k] = Number(oh[k] || 0);
        const ch = await kv.hGetAll("cc:" + d), c = {};
        for (const k in ch || {}) c[k] = Number(ch[k] || 0);
        out.days.push({ d, n: tot, g: games, pv, o, c });
        if (i > 0 && i <= 28) { const hr = await kv.hGetAll("playedh:" + d); if (hr && Object.keys(hr).length) { out.hourDays++; for (const k in hr) out.hours[Number(k) % 24] += Number(hr[k] || 0); } }
      }
    } catch (e) {}
  } else if (memDay) out.days.push({ d: memDay, n: memCount, g: Object.assign({}, memGames) });
  histCache = { t: Date.now(), k: key, v: out };
  return out;
}
let memViews = {}, memViewsDay = "";
async function addView(g) {
  if (!g) return;
  const d = sydDay();
  if (memViewsDay !== d) { memViewsDay = d; memViews = {}; }
  memViews[g] = (memViews[g] || 0) + 1;
  if (kv && kv.isReady) {
    try { await kv.hIncrBy("views:" + d, g, 1); await kv.expire("views:" + d, 60 * 60 * 24 * 40); } catch (e) {}
  }
}
// Top pages (2 Dec 2026): one hit per page load, by path, for the "Top pages" list on /site-stats/. Paths only, no IDs or IPs.
async function addPageHit(path) {
  if (!/^\/[a-z0-9\-\/]{0,90}$/.test(path)) return;
  const d = sydDay();
  if (kv && kv.isReady) { try { await kv.hIncrBy("pages:" + d, path, 1); await kv.expire("pages:" + d, 60 * 60 * 24 * 400); } catch (e) {} }
}
const pagesCache = {};
async function topPages(days) {
  const c = pagesCache[days]; if (c && Date.now() - c.t < 10 * 60 * 1000) return c.v;
  const out = {};
  for (let i = 0; i < days; i++) {
    const d = new Intl.DateTimeFormat("en-CA", { timeZone: "Australia/Sydney" }).format(new Date(Date.now() - i * 864e5));
    let h = null; if (kv && kv.isReady) { try { h = await kv.hGetAll("pages:" + d); } catch (e) {} }
    for (const k in h || {}) out[k] = (out[k] || 0) + Number(h[k] || 0);
  }
  const v = Object.keys(out).sort((a, b) => out[b] - out[a]).slice(0, 150).map((k) => [k, out[k]]);
  pagesCache[days] = { t: Date.now(), v }; return v;
}
// page views: one per page load (each tab load gets a new random id; first ping = one view)
let memPv = 0, memPvDay = "";
// game/page opens (24 Nov 2026): one per tab per page, counted on the first ping for that page (opens:<day> hash).
// With games:<day> (finishes) this gives a real opened -> finished rate per game. Kept 400 days.
async function addOpen(g) {
  if (!g || !kv || !kv.isReady) return;
  const d = sydDay();
  try { await kv.hIncrBy("opens:" + d, g, 1); await kv.expire("opens:" + d, 60 * 60 * 24 * 400); } catch (e) {}
}
// Countries (24 Nov 2026): each browser sends its time zone once per Sydney day; counted per country, no IPs stored.
let memCc = {}, memCcDay = "";
async function addCountry(tz) {
  const cc = TZCC[tz] || (/^[A-Za-z_]+\/[A-Za-z_\-]+$/.test(tz || "") ? "ZZ" : ""); if (!cc) return;
  const d = sydDay();
  if (memCcDay !== d) { memCcDay = d; memCc = {}; }
  memCc[cc] = (memCc[cc] || 0) + 1;
  if (kv && kv.isReady) { try { await kv.hIncrBy("cc:" + d, cc, 1); await kv.expire("cc:" + d, 60 * 60 * 24 * 400); } catch (e) {} }
}
async function visitorsToday() { // 2 Dec 2026: browsers seen today (each counts once a day, from the time-zone ping)
  const d = sydDay(); let h = null;
  if (kv && kv.isReady) { try { h = await kv.hGetAll("cc:" + d); } catch (e) {} } else if (memCcDay === d) h = memCc;
  let t = 0; for (const k in h || {}) t += Number(h[k] || 0); return t;
}
async function addPageView() {
  const d = sydDay();
  if (memPvDay !== d) { memPvDay = d; memPv = 0; }
  memPv++;
  if (kv && kv.isReady) { try { await kv.incr("pv:" + d); await kv.expire("pv:" + d, 60 * 60 * 24 * 400); } catch (e) {} }
}
async function hubRank(days) {
  const out = {};
  for (let i = 0; i < days; i++) {
    const d = new Intl.DateTimeFormat("en-CA", { timeZone: "Australia/Sydney" }).format(new Date(Date.now() - i * 864e5));
    let h = null;
    if (kv && kv.isReady) { try { h = await kv.hGetAll("views:" + d); } catch (e) {} }
    else if (d === memViewsDay) h = memViews;
    for (const k in h || {}) out[k] = (out[k] || 0) + Number(h[k] || 0);
  }
  return out;
}
async function addDone(g, w) {
  const d = sydDay();
  if (memDay !== d) { memDay = d; memCount = 0; memGames = {}; }
  memCount++; memGames[g] = (memGames[g] || 0) + 1;
  if (kv && kv.isReady) {
    try {
      await kv.incr("played:" + d); await kv.expire("played:" + d, 60 * 60 * 24 * 400);
      await kv.hIncrBy("playedh:" + d, String(sydHour()), 1); await kv.expire("playedh:" + d, 60 * 60 * 24 * 400);
      if (g) { await kv.hIncrBy("games:" + d, g, 1); await kv.expire("games:" + d, 60 * 60 * 24 * 400); }
      if (g && (w === "0" || w === "1")) { // solve rate: finishes that reported win/loss, and wins
        await kv.hIncrBy("fin2:" + d, g, 1); await kv.expire("fin2:" + d, 60 * 60 * 24 * 400);
        if (w === "1") { await kv.hIncrBy("wins:" + d, g, 1); await kv.expire("wins:" + d, 60 * 60 * 24 * 400); }
      }
    } catch (e) {}
  }
}

// ---------- Basil + Clover leaderboards ----------
const BAD = /(fuck|fuk|shit|cunt|nigg|fag|bitch|whore|slut|rape|nazi|hitler|dick|cock|puss|wank|twat|retard|kike|spic|chink|paki|porn|penis|vagina|anal|cum|tits|boob|sex)/i;
const memLB = {};
function lbAnon(b) { return b && b.charAt(0) === "p" ? "Anonymous doctor" : b && b.charAt(0) === "o" ? "Anonymous surgeon" : b && b.charAt(0) === "s" ? "Anonymous owl" : b && b.charAt(0) === "m" ? "Anonymous medic" : "Anonymous cat"; }
function lbName(s, b) { let n = String(s || "").replace(/[^A-Za-z0-9 '\-\.]/g, "").replace(/\s+/g, " ").trim().slice(0, 14); if (!n || BAD.test(n.replace(/[^a-z]/gi, ""))) n = lbAnon(b); return n; }
// boards: all, daily (Kitchen), vall, vdaily (Stage 2: the Vet), oall, odaily (Organ Drop: endless and the daily challenge),
// sdaily (Sudokrine: today's fastest times; s = seconds, r = 1 Medical or 2 Normie),
// mdaily, mall (Mergeon: today's daily run and best daily run of all time; r = top piece level 0-10)
// Basil + Clover stages 4-10 (Beach, Ward, Hell, Bath Time, Christmas, Easter, Halloween): s4all/s4daily ... s10all/s10daily (Nov 2026)
const STAGE_BOARDS = [4, 5, 6, 7, 8, 9, 10].reduce((a, n) => a.concat(["s" + n + "all", "s" + n + "daily"]), []);
const BOARDS = ["all", "daily", "vall", "vdaily", "fall", "fdaily", "oall", "odaily", "sdaily", "mdaily", "mall", "ndaily", "nall", "pall", "pdaily"].concat(STAGE_BOARDS);
const DAILY_BOARDS = ["daily", "vdaily", "fdaily", "odaily", "sdaily", "mdaily", "ndaily", "pdaily"].concat(STAGE_BOARDS.filter(b => /daily$/.test(b)));
const ASC_BOARDS = ["sdaily"]; // lower score is better
function lbAsc(b) { return ASC_BOARDS.indexOf(b) >= 0; }
function lbBoard(x) { return BOARDS.indexOf(x) >= 0 ? x : "all"; }
function lbKey(b) { return DAILY_BOARDS.indexOf(b) >= 0 ? "lb:" + b + ":" + sydDay() : /^s\d+all$/.test(b) ? "lb:" + b : b === "vall" ? "lb:vall" : b === "fall" ? "lb:fall" : b === "oall" ? "lb:oall" : b === "mall" ? "lb:mall" : b === "nall" ? "lb:nall" : b === "pall" ? "lb:pall" : "lb:all"; }
// score sanity caps. Basil + Clover: r = round. Organ Drop: r = level (a level is 10 lines; a four-line clear is 800 x level, plus drop points)
// Hard per-board ceilings on top of the shape checks below (score s, round/level r). The live boards couldn't be read
// when these were set, so they come from each game's scoring rules with generous headroom; rejected posts are logged
// ("score rejected") so they can be tuned from real play. Override without a code change: SCORE_MAX='{"oall":[3000000,200]}'.
const SCORE_MAX = Object.assign({
  all: [10000000, 500], daily: [5000000, 500], vall: [10000000, 500], vdaily: [5000000, 500], fall: [10000000, 500], fdaily: [5000000, 500], // Basil + Clover
  oall: [10000000, 300], odaily: [5000000, 300],                                              // Stackulus
  mdaily: [2000000, 10], mall: [2000000, 10], ndaily: [2000000, 10], nall: [2000000, 10],     // Mergeon (n = Normie)
  sdaily: [7200, 2],                                                                            // Sudokrine (seconds)
  pall: [20000, 100000], pdaily: [24, 7],                                                     // Site leaderboard. pdaily: at most one puzzle per game in the run, and 7 is the top medal.
  //                                                                                          pall is capped dynamically in lbValid by days elapsed, which a fixed number cannot do.
}, STAGE_BOARDS.reduce((o, b) => (o[b] = /daily$/.test(b) ? [5000000, 500] : [10000000, 500], o), {}), (() => { try { return JSON.parse(process.env.SCORE_MAX || "{}"); } catch (e) { console.error("SCORE_MAX is not valid JSON; ignoring it"); return {}; } })());
const LB_EPOCH = "2026-09-01"; // first daily puzzles; the ceiling for all-time medal points grows from here
const scoreHits = new Map();     // per-IP-hash timestamps of recent /score posts (memory only)
const SCORE_PER_MIN = 10;
const RATE_SALT = crypto.randomBytes(16).toString("hex"); // per-process; rate limiting works even without TAG_SALT
function scoreRateOk(ip) {
  const h = crypto.createHash("sha256").update(RATE_SALT + ip).digest("hex").slice(0, 16), now = Date.now();
  const L = (scoreHits.get(h) || []).filter((t) => now - t < 60000);
  if (L.length >= SCORE_PER_MIN) { scoreHits.set(h, L); return false; }
  L.push(now); scoreHits.set(h, L); return true;
}
setInterval(() => { const now = Date.now(); for (const [k, L] of scoreHits) if (!L.some((t) => now - t < 60000)) scoreHits.delete(k); }, 60000).unref();
function lbPlausible(b, s, r) { const m = SCORE_MAX[b]; return !m || (s <= m[0] && r <= m[1]); }
function lbValid(b, s, r, raw) {
  if (!Number.isFinite(s) || !Number.isFinite(r) || !lbPlausible(b, s, r)) return false;
  // 28 Dec 2026 (owner): anti-cheat for the site leaderboard. The browser posts its own numbers,
  // so the only real defence is refusing anything that could not have happened. A medal is worth at
  // most 7 points and you can win one a day, so all-time points cannot beat 7 a day since the first
  // puzzles went up; the daily board cannot beat one puzzle per game in the run.
  if (b === "pall") {
    const days = Math.max(1, Math.floor((Date.now() - Date.parse(LB_EPOCH)) / 864e5) + 1);
    return /^\d{1,5}$/.test(String(raw || "")) && s >= 1 && r >= 0 && s <= days * 7 && r <= days * 24;
  }
  if (b === "pdaily") return /^\d{1,5}$/.test(String(raw || "")) && s >= 1 && r >= 0; // caps in SCORE_MAX
  if (b === "sdaily") return /^\d{1,5}$/.test(String(raw || "")) && s >= 20 && s <= 7200 && (r === 1 || r === 2); // 20 s to 2 h, whole seconds
  if (b === "mdaily" || b === "mall" || b === "ndaily" || b === "nall") return /^\d{1,7}$/.test(String(raw || "")) && s > 0 && s <= 2000000 && r >= 0 && r <= 10; // Mergeon: r = top piece level
  if (b.charAt(0) === "o") return s > 0 && r >= 1 && r <= 999 && s <= 4000 * r * r && s <= 50000000;
  return s > 0 && r >= 1 && r <= 500 && s <= 6000 * r * r && s <= 50000000;
}
async function lbTop(b, me) {
  const key = lbKey(b), top = b.charAt(0) === "p" ? 24 : 9; // site leaderboard shows the top 25
  if (kv && kv.isReady) {
    try {
      const rows = lbAsc(b) ? await kv.zRangeWithScores(key, 0, top) : await kv.zRangeWithScores(key, 0, top, { REV: true });
      if (!rows.length) return [];
      const meta = await kv.hmGet(key + ":m", rows.map((r) => r.value));
      return rows.map((r, i) => { let m = {}; try { m = JSON.parse(meta[i] || "{}"); } catch (e) {} return { n: m.n || lbAnon(b), s: r.score, r: m.r != null ? m.r : 1, me: !!me && r.value === me }; });
    } catch (e) { console.error("lbTop", e.message); }
  }
  const m = memLB[key] || {};
  return Object.entries(m).sort((a, b2) => lbAsc(b) ? a[1].s - b2[1].s : b2[1].s - a[1].s).slice(0, top + 1).map(([id, v]) => ({ n: v.n, s: v.s, r: v.r, me: id === me }));
}
async function lbRank(b, me) { // 1-based position of this browser on a board, or 0
  if (!me) return 0;
  const key = lbKey(b);
  if (kv && kv.isReady) { try { const k = lbAsc(b) ? await kv.zRank(key, me) : await kv.zRevRank(key, me); const n = await kv.zCard(key); return k == null ? { rank: 0, of: n } : { rank: k + 1, of: n }; } catch (e) { return 0; } }
  const m = memLB[key] || {}; if (!m[me]) return { rank: 0, of: Object.keys(m).length };
  const ids = Object.keys(m).sort((a, b2) => lbAsc(b) ? m[a].s - m[b2].s : m[b2].s - m[a].s); return { rank: ids.indexOf(me) + 1, of: ids.length };
}
// 28 Dec 2026 (owner): the second half of the leaderboard anti-cheat. Ceilings stop an absurd
// score; this stops a plausible one appearing out of nowhere. All-time points can only grow by
// 7 a day, so compare against what this browser last posted and how long ago. Fails open: if the
// store is unreachable the post is allowed, because a working board matters more than a tight one.
async function lbGrowthOk(b, id, s) {
  if (b !== "pall") return true;
  try {
    if (!(kv && kv.isReady)) return true;
    const key = lbKey(b);
    const cur = await kv.zScore(key, id);
    if (cur == null) return true;                       // first post from this browser: ceilings cover it
    if (s <= cur) return true;                          // not a climb
    const raw = await kv.hGet(key + ":m", id);
    let m = {}; try { m = JSON.parse(raw || "{}"); } catch (e) {}
    const since = m.t ? (Date.now() - m.t) / 864e5 : null;
    if (since == null) return true;                     // no timestamp yet: allow, and one gets written below
    return (s - cur) <= Math.ceil(since) * 7 + 7;       // 7 points a day, plus a day's grace
  } catch (e) { return true; }
}

async function lbAdd(b, id, n, s, r) {
  const key = lbKey(b), ttl = DAILY_BOARDS.indexOf(b) >= 0 ? 60 * 60 * 24 * 3 : 0, asc = lbAsc(b);
  const better = (cur) => cur == null || (asc ? s < cur : s > cur);
  if (kv && kv.isReady) {
    try {
      const cur = await kv.zScore(key, id);
      if (better(cur)) { await kv.zAdd(key, { score: s, value: id }); await kv.hSet(key + ":m", id, JSON.stringify({ n, r, t: Date.now() })); }
      else { const old = await kv.hGet(key + ":m", id); let m = {}; try { m = JSON.parse(old || "{}"); } catch (e) {} m.n = n; await kv.hSet(key + ":m", id, JSON.stringify(m)); }
      const extra = asc ? await kv.zRange(key, 200, -1) : await kv.zRange(key, 0, -201); // drop the worst beyond the top 200
      if (extra.length) { await kv.zRem(key, extra); await kv.hDel(key + ":m", extra); }
      if (ttl) { await kv.expire(key, ttl); await kv.expire(key + ":m", ttl); }
      return;
    } catch (e) { console.error("lbAdd", e.message); }
  }
  const m = memLB[key] = memLB[key] || {};
  if (better(m[id] ? m[id].s : null)) m[id] = { n, s, r }; else m[id].n = n;
  const ids = Object.keys(m);
  if (asc && ids.length > 200) ids.sort((a, b2) => asc ? m[a].s - m[b2].s : m[b2].s - m[a].s).slice(200).forEach((x) => { delete m[x]; });
}

// ---------- Specialists: visitor-suggested practical tags (fixed list, no free text, moderated) ----------
// A tag needs 3 different visitors (by hashed IP) and owner approval before it shows. IPs are never stored, only a salted hash.
const TAGS = ["wc", "park", "pram", "interp", "fees", "ah"];
const ADMIN = process.env.TAG_ADMIN_KEY || "";
const SALT = process.env.TAG_SALT || "";
if (SALT.length < 8) console.error("ERROR: TAG_SALT is not set (or under 8 characters). Specialists tag votes are switched off until it is set in Render.");
let tagCache = null, tagCacheT = 0;
const memTag = { v: {}, pend: new Set(), ok: {}, no: new Set(), names: {} };
function ipHash(ip) { // null when there's no salt: never hash IPs with a salt that lives in the code
  if (SALT.length < 8) { console.error("ERROR: refusing to hash a visitor IP: TAG_SALT is not set"); return null; }
  return crypto.createHash("sha256").update(SALT + ip).digest("hex").slice(0, 16);
}
function adminKey(req, q) { return req.headers["x-admin-key"] || q.get("k"); } // header preferred; ?k= still works for old tools
function pidOk(p) { return /^[a-z0-9]{3,60}$/.test(p); }
function isAdmin(k) { const a = Buffer.from(String(k || "")), b = Buffer.from(ADMIN); return ADMIN.length >= 16 && a.length === b.length && crypto.timingSafeEqual(a, b); }
function tagName(s) { return String(s || "").replace(/[^A-Za-z0-9 '&(),.\-–]/g, "").replace(/\s+/g, " ").trim().slice(0, 80); }
async function tagAdd(p, t, h, n) {
  const k = p + "|" + t;
  if (kv && kv.isReady) {
    if (await kv.sIsMember("tg:no", k)) return;
    const ok = (await kv.hGet("tg:ok", p) || "").split(",");
    if (ok.indexOf(t) >= 0) return;
    await kv.sAdd("tg:v:" + k, h); await kv.expire("tg:v:" + k, 180 * 86400);
    if (n) await kv.hSet("tg:names", p, n);
    if (await kv.sCard("tg:v:" + k) >= 3) await kv.sAdd("tg:pend", k);
    return;
  }
  if (memTag.no.has(k)) return;
  (memTag.v[k] = memTag.v[k] || new Set()).add(h); if (n) memTag.names[p] = n;
  if (memTag.v[k].size >= 3 && !(memTag.ok[p] || []).includes(t)) memTag.pend.add(k);
}
async function tagOk() {
  if (tagCache && Date.now() - tagCacheT < 60000) return tagCache;
  const out = {};
  if (kv && kv.isReady) { const h = await kv.hGetAll("tg:ok"); for (const p in h) { const l = h[p].split(",").filter(Boolean); if (l.length) out[p] = l; } }
  else for (const p in memTag.ok) if (memTag.ok[p].length) out[p] = memTag.ok[p];
  tagCache = out; tagCacheT = Date.now(); return out;
}
async function tagQueue() {
  const rows = [];
  if (kv && kv.isReady) {
    for (const k of await kv.sMembers("tg:pend")) { const [p, t] = k.split("|"); rows.push({ p, t, n: await kv.hGet("tg:names", p) || p, c: await kv.sCard("tg:v:" + k) }); }
  } else for (const k of memTag.pend) { const [p, t] = k.split("|"); rows.push({ p, t, n: memTag.names[p] || p, c: memTag.v[k].size }); }
  const approved = await tagOk(), names = {};
  for (const p in approved) names[p] = (kv && kv.isReady ? await kv.hGet("tg:names", p) : memTag.names[p]) || p;
  return { pending: rows, approved, names };
}
async function tagSet(p, t, v) {
  const k = p + "|" + t; tagCache = null;
  if (kv && kv.isReady) {
    await kv.sRem("tg:pend", k);
    const cur = (await kv.hGet("tg:ok", p) || "").split(",").filter(Boolean).filter((x) => x !== t);
    if (v === "1") cur.push(t);
    if (v === "0") await kv.sAdd("tg:no", k);
    if (v === "2") await kv.del("tg:v:" + k);
    if (cur.length) await kv.hSet("tg:ok", p, cur.join(",")); else await kv.hDel("tg:ok", p);
    return;
  }
  memTag.pend.delete(k); const cur = (memTag.ok[p] || []).filter((x) => x !== t);
  if (v === "1") cur.push(t); if (v === "0") memTag.no.add(k); if (v === "2") delete memTag.v[k];
  memTag.ok[p] = cur;
}

// ---------- Feedback / error reports (puzzle errors, image licence issues, bugs) ----------
// Stored in Redis list fb:list (newest first, max 500). No IPs stored. Owner reads them on /tag-review/.
const FB_CATS = ["puzzle", "fact", "image", "bug", "idea", "other"];
const memFb = [];
function fbClean(s, n) { return String(s || "").replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/g, "").slice(0, n); }
function readBody(req, max) { return new Promise((res) => { let b = "", over = false; req.on("data", (c) => { if (over) return; b += c; if (b.length > max) { over = true; b = ""; } }); req.on("end", () => res(over ? null : b)); req.on("error", () => res(null)); }); }
async function fbAdd(o) {
  const row = JSON.stringify(o);
  if (kv && kv.isReady) { await kv.lPush("fb:list", row); await kv.lTrim("fb:list", 0, 499); return; }
  memFb.unshift(row); memFb.length = Math.min(memFb.length, 500);
}
async function fbList() { const L = kv && kv.isReady ? await kv.lRange("fb:list", 0, 499) : memFb.slice(); return L.map((x) => { try { return JSON.parse(x); } catch (e) { return null; } }).filter(Boolean); }
async function fbDone(id) {
  if (kv && kv.isReady) { const L = await kv.lRange("fb:list", 0, 499); for (const x of L) { if (x.indexOf('"id":"' + id + '"') >= 0) { await kv.lRem("fb:list", 1, x); break; } } return; }
  const i = memFb.findIndex((x) => x.indexOf('"id":"' + id + '"') >= 0); if (i >= 0) memFb.splice(i, 1);
}


// ---------- Zebritis live rarity ----------
// One count per device per prompt per day: the device's random ID is hashed and only kept 3 days for de-duplication.
// Only an answer's list index is stored (the client sends it only for answers on the list), never typed text.
const zMem = new Map(), zSeen = new Set(); let zCache = new Map();
function zDayOk(d) { if (!/^\d{4}-\d{2}-\d{2}$/.test(d)) return false; const t = Date.parse(d + "T00:00:00Z"), n = Date.parse(sydDay() + "T00:00:00Z"); return Math.abs(t - n) <= 864e5; }
async function zAdd(d, m, p, a, id) {
  const h = crypto.createHash("sha256").update("zb|" + id).digest("hex").slice(0, 16), uk = "zbu:" + d + ":" + m + ":" + p + ":" + h, ck = "zb:" + d + ":" + m + ":" + p;
  if (kv && kv.isReady) {
    const fresh = await kv.set(uk, "1", { NX: true, EX: 3 * 86400 }); if (!fresh) return;
    await kv.hIncrBy(ck, String(a), 1); await kv.expire(ck, 400 * 86400); zCache.delete(d + m); return;
  }
  if (zSeen.has(uk)) return; zSeen.add(uk);
  const o = zMem.get(ck) || {}; o[a] = (o[a] || 0) + 1; zMem.set(ck, o); zCache.delete(d + m);
}
// 24 Dec 2026 (owner): which prompt people quit on. zAdd only fires on a SCORING answer, so its
// counts measure how winnable each prompt was, not how far anyone got (they are not even monotonic).
// zStep records that a prompt was SHOWN, deduped per player per prompt per day, so shown-vs-answered
// gives the real drop-off curve. Zebritis is the most-opened game on the site and only about a third
// of opens finish, and it goes from 3 prompts to 5 on 1 Jan 2027, so this needs answering first.
async function zStep(d, m, p, id) {
  const h = crypto.createHash("sha256").update("zb|" + id).digest("hex").slice(0, 16);
  const uk = "zsu:" + d + ":" + m + ":" + p + ":" + h, ck = "zst:" + d + ":" + m;
  if (kv && kv.isReady) {
    const fresh = await kv.set(uk, "1", { NX: true, EX: 3 * 86400 }); if (!fresh) return;
    await kv.hIncrBy(ck, String(p), 1); await kv.expire(ck, 400 * 86400); return;
  }
  if (zSeen.has(uk)) return; zSeen.add(uk);
  const o = zMem.get(ck) || {}; o[p] = (o[p] || 0) + 1; zMem.set(ck, o);
}
async function zSteps(d, m) {
  const ck = "zst:" + d + ":" + m;
  if (kv && kv.isReady) { try { const h = await kv.hGetAll(ck); const o = {}; for (const k in h || {}) o[k] = Number(h[k] || 0); return o; } catch (e) { return {}; } }
  return zMem.get(ck) || {};
}
async function zCounts(d, m) {
  const ck = d + m, hit = zCache.get(ck); if (hit && Date.now() - hit.t < 30000) return hit.v;
  const out = {};
  for (const p of ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "s"]) {
    let h = null;
    if (kv && kv.isReady) { try { h = await kv.hGetAll("zb:" + d + ":" + m + ":" + p); } catch (e) {} } else h = zMem.get("zb:" + d + ":" + m + ":" + p) || null;
    if (h && Object.keys(h).length) { out[p] = {}; for (const k in h) out[p][k] = Number(h[k] || 0); }
  }
  zCache.set(ck, { t: Date.now(), v: out }); return out;
}

const server = http.createServer(async (req, res) => {
  const origin = req.headers.origin || "";
  if (ALLOWED.test(origin)) { res.setHeader("Access-Control-Allow-Origin", origin); res.setHeader("Vary", "Origin"); }
  res.setHeader("Cache-Control", "no-store");
  const url = new URL(req.url, "http://x");
  const ip = (req.headers["x-forwarded-for"] || req.socket.remoteAddress || "").split(",")[0].trim();
  if (req.method === "OPTIONS") { res.setHeader("Access-Control-Allow-Methods", "GET, POST"); res.setHeader("Access-Control-Allow-Headers", "Content-Type, X-Admin-Key"); res.writeHead(204); return res.end(); }
  try {
    if (url.pathname === "/ping") {
      const id = clean(url.searchParams.get("id"), 24);
      if (id && !limited(ip, 400)) { const g = clean(url.searchParams.get("g"), 24); const prev = seen.get(id), fresh = !prev; seen.set(id, { t: Date.now(), g }); await addView(g); if (fresh) { await addPageView(); await addPageHit(String(url.searchParams.get("p") || "").toLowerCase().replace(/index\.html$/, "").slice(0, 92)); } const tz = String(url.searchParams.get("tz") || "").slice(0, 40); if (tz) await addCountry(tz); if (g && (!prev || prev.g !== g)) await addOpen(g); }
      res.writeHead(204); return res.end();
    }
    if (url.pathname === "/done" && req.method === "POST") {
      if (!limited(ip, 60)) await addDone(clean(url.searchParams.get("g"), 24), url.searchParams.get("w"));
      res.writeHead(204); return res.end();
    }
    if (url.pathname === "/zpick" && req.method === "POST") {
      const q = url.searchParams, d = q.get("d") || "", m = q.get("m") === "n" ? "n" : "m", p = String(q.get("p") || ""), a = Number(q.get("a")), id = clean(q.get("id"), 24);
      if (zDayOk(d) && /^([0-9]|s)$/.test(p) && Number.isInteger(a) && a >= 0 && a < 100 && id.length >= 8 && !limited("zb" + ip, 120)) await zAdd(d, m, p, a, id);
      res.writeHead(204); return res.end();
    }
    if (url.pathname === "/zstep" && req.method === "POST") {
      const q = url.searchParams, d = q.get("d") || "", m = q.get("m") === "n" ? "n" : "m", p = String(q.get("p") || ""), id = clean(q.get("id"), 24);
      if (zDayOk(d) && /^([0-9]|s)$/.test(p) && id.length >= 8 && !limited("zs" + ip, 120)) await zStep(d, m, p, id);
      res.writeHead(204); return res.end();
    }
    if (url.pathname === "/zsteps") {
      const q = url.searchParams, d = q.get("d") || "", m = q.get("m") === "n" ? "n" : "m";
      res.writeHead(200, { "Content-Type": "application/json" });
      return res.end(JSON.stringify({ d, m, shown: /^\d{4}-\d{2}-\d{2}$/.test(d) ? await zSteps(d, m) : {}, answered: /^\d{4}-\d{2}-\d{2}$/.test(d) ? await zCounts(d, m) : {} }));
    }
    if (url.pathname === "/zcounts") {
      const q = url.searchParams, d = q.get("d") || "", m = q.get("m") === "n" ? "n" : "m";
      res.writeHead(200, { "Content-Type": "application/json" });
      return res.end(JSON.stringify({ d, m, c: /^\d{4}-\d{2}-\d{2}$/.test(d) ? await zCounts(d, m) : {} }));
    }
    if (url.pathname === "/rate") { // today's solve rate for one game: {g, n: finishes with a result, w: wins}
      const g = clean(url.searchParams.get("g"), 24), d = sydDay(); let n = 0, w = 0;
      if (g && kv && kv.isReady) { try { n = Number(await kv.hGet("fin2:" + d, g) || 0); w = Number(await kv.hGet("wins:" + d, g) || 0); } catch (e) {} }
      res.writeHead(200, { "Content-Type": "application/json", "Cache-Control": "no-store" });
      return res.end(JSON.stringify({ g, n, w, day: d }));
    }
    if (url.pathname === "/pages") {
      const days = [7, 30, 90].indexOf(Number(url.searchParams.get("days"))) >= 0 ? Number(url.searchParams.get("days")) : 30;
      res.writeHead(200, { "Content-Type": "application/json" });
      return res.end(JSON.stringify({ days, pages: await topPages(days) }));
    }
    if (url.pathname === "/hubrank") {
      const days = Math.max(1, Math.min(35, Number(url.searchParams.get("days")) || 28));
      res.writeHead(200, { "Content-Type": "application/json" });
      return res.end(JSON.stringify({ days, hubs: await hubRank(days) }));
    }
    if (url.pathname === "/hardest") { // solve rate per game over the last N days (finishes that reported win/loss), hardest first. 26 Nov 2026
      const days = Math.max(1, Math.min(30, Number(url.searchParams.get("days")) || 7)), tot = {};
      if (Date.now() - (hardCache.t || 0) < 10 * 60 * 1000 && hardCache.k === days) { res.writeHead(200, { "Content-Type": "application/json" }); return res.end(hardCache.v); }
      if (kv && kv.isReady) {
        try {
          for (let i = 0; i < days; i++) {
            const d = dayAgo(i), f = await kv.hGetAll("fin2:" + d) || {}, w = await kv.hGetAll("wins:" + d) || {};
            for (const g in f) { if (/-n$/.test(g)) continue; const t = tot[g] = tot[g] || { g, n: 0, w: 0 }; t.n += Number(f[g] || 0); t.w += Number(w[g] || 0); }
          }
        } catch (e) {}
      }
      const rows = Object.values(tot).filter((x) => x.n >= 20).sort((a, b) => a.w / a.n - b.w / b.n);
      const body = JSON.stringify({ days, rows, day: sydDay() });
      hardCache.t = Date.now(); hardCache.k = days; hardCache.v = body;
      res.writeHead(200, { "Content-Type": "application/json" });
      return res.end(body);
    }
    // 22 Dec 2026 (owner): games opened per game over the last N days, most played first.
    // Drives the home page run order (assets/popular.json, refreshed nightly). Opens rather
    // than finishes, so a long game is not punished for being long. Cached 10 min.
    if (url.pathname === "/popular") {
      const days = Math.max(1, Math.min(90, Number(url.searchParams.get("days")) || 28)), tot = {};
      if (Date.now() - (popCache.t || 0) < 10 * 60 * 1000 && popCache.k === days) { res.writeHead(200, { "Content-Type": "application/json" }); return res.end(popCache.v); }
      if (kv && kv.isReady) {
        try {
          for (let i = 0; i < days; i++) {
            const o = await kv.hGetAll("opens:" + dayAgo(i)) || {};
            for (const g in o) { if (/-n$/.test(g)) continue; tot[g] = (tot[g] || 0) + Number(o[g] || 0); }
          }
        } catch (e) {}
      }
      const rows = Object.keys(tot).map((g) => ({ g, n: tot[g] })).sort((a, b) => b.n - a.n || a.g.localeCompare(b.g));
      const body = JSON.stringify({ days, rows, day: sydDay() });
      popCache.t = Date.now(); popCache.k = days; popCache.v = body;
      res.writeHead(200, { "Content-Type": "application/json" });
      return res.end(body);
    }
    if (url.pathname === "/gc") {
      const days = [7, 30, 90, 365].indexOf(Number(url.searchParams.get("days"))) >= 0 ? Number(url.searchParams.get("days")) : 30;
      res.writeHead(200, { "Content-Type": "application/json" });
      return res.end(JSON.stringify(await goat(days)));
    }
    if (url.pathname === "/gcev") {
      const prefix = String(url.searchParams.get("prefix") || "zebritis-answer/").slice(0, 60);
      if (!/^(normie\/)?zebritis-(answer|suggest)\//.test(prefix)) { res.writeHead(400, { "Content-Type": "application/json" }); return res.end('{"ok":false,"why":"prefix must start with zebritis-answer/ or zebritis-suggest/"}'); }
      const days = Math.max(1, Math.min(400, Number(url.searchParams.get("days")) || 120));
      res.writeHead(200, { "Content-Type": "application/json" });
      return res.end(JSON.stringify(await goatEvents(prefix, days)));
    }
    if (url.pathname === "/history") {
      const days = Math.max(7, Math.min(365, Number(url.searchParams.get("days")) || 90));
      res.writeHead(200, { "Content-Type": "application/json" });
      return res.end(JSON.stringify(Object.assign({ day: sydDay(), today: await today() }, await history(days))));
    }
    if (url.pathname === "/stats") {
      const cut = Date.now() - WINDOW, by = {}; let n = 0;
      for (const v of seen.values()) if (v.t >= cut) { n++; if (v.g) by[v.g] = (by[v.g] || 0) + 1; }
      res.writeHead(200, { "Content-Type": "application/json" });
      return res.end(JSON.stringify({ online: n, games: by, today: await today(), heat: await heat(), solved: await solvedToday(), visitors: await visitorsToday(), day: sydDay() }));
    }
    if (url.pathname === "/top") {
      const b = lbBoard(url.searchParams.get("b"));
      res.writeHead(200, { "Content-Type": "application/json" });
      const me = clean(url.searchParams.get("id"), 16);
      return res.end(JSON.stringify({ rows: await lbTop(b, me), day: sydDay(), board: b, me: b.charAt(0) === "p" ? await lbRank(b, me) : undefined }));
    }
    if (url.pathname === "/score" && req.method === "POST") {
      const q = url.searchParams, b = lbBoard(q.get("b")), id = clean(q.get("id"), 16);
      const s = Math.floor(Number(q.get("s"))), r = Math.floor(Number(q.get("r")));
      const ok = id.length >= 6 && lbValid(b, s, r, q.get("s"));
      if (!ok && id.length >= 6) console.warn("score rejected", JSON.stringify({ b, s: q.get("s"), r: q.get("r") }));
      const grew = ok ? await lbGrowthOk(b, id, s) : true;
      if (!grew) console.warn("score rejected (jump)", JSON.stringify({ b, id: id.slice(0, 6), s }));
      if (ok && grew && scoreRateOk(ip) && !limited("lb" + ip, 40)) await lbAdd(b, id, lbName(q.get("n"), b), s, r);
      res.writeHead(200, { "Content-Type": "application/json" });
      return res.end(JSON.stringify({ ok, rows: await lbTop(b, id), day: sydDay(), board: b, me: b.charAt(0) === "p" ? await lbRank(b, id) : undefined }));
    }
    if (url.pathname === "/tags") {
      res.writeHead(200, { "Content-Type": "application/json" });
      return res.end(JSON.stringify(await tagOk()));
    }
    if (url.pathname === "/tag" && req.method === "POST") {
      const q = url.searchParams, p = clean(q.get("p"), 60).replace(/-/g, ""), t = q.get("t");
      const ok = pidOk(p) && TAGS.includes(t);
      const xf = (req.headers["x-forwarded-for"] || "").split(",").map((x) => x.trim()).filter(Boolean);
      const rip = req.headers["cf-connecting-ip"] || req.headers["true-client-ip"] || xf[xf.length - 1] || req.socket.remoteAddress || "";
      const h = ok ? ipHash(rip) : null;
      if (h && !limited("tg" + rip, 30)) await tagAdd(p, t, h, tagName(q.get("n")));
      res.writeHead(200, { "Content-Type": "application/json" }); return res.end(JSON.stringify({ ok: ok && !!h }));
    }
    if (url.pathname === "/tagq" || url.pathname === "/tagset") {
      const q = url.searchParams;
      if (limited("ta" + ip, 300) || !isAdmin(adminKey(req, q))) { res.writeHead(403); return res.end(); }
      if (url.pathname === "/tagset" && req.method === "POST") {
        const p = clean(q.get("p"), 60).replace(/-/g, ""), t = q.get("t"), v = q.get("v");
        if (pidOk(p) && TAGS.includes(t) && ["0", "1", "2"].includes(v)) await tagSet(p, t, v);
      }
      res.writeHead(200, { "Content-Type": "application/json" }); return res.end(JSON.stringify(await tagQueue()));
    }
    if (url.pathname === "/fb" && req.method === "POST") {
      const xf = (req.headers["x-forwarded-for"] || "").split(",").map((x) => x.trim()).filter(Boolean);
      const rip = req.headers["cf-connecting-ip"] || req.headers["true-client-ip"] || xf[xf.length - 1] || req.socket.remoteAddress || "";
      if (limited("fb" + rip, 12)) { res.writeHead(429); return res.end(); }
      const body = await readBody(req, 6000); let o = null; try { o = JSON.parse(body || ""); } catch (e) {}
      if (!o || !fbClean(o.msg, 2000).trim()) { res.writeHead(400); return res.end(); }
      await fbAdd({ id: crypto.randomBytes(6).toString("hex"), at: new Date().toISOString(), cat: FB_CATS.includes(o.cat) ? o.cat : "other", page: fbClean(o.page, 300), msg: fbClean(o.msg, 2000), email: fbClean(o.email, 120), mode: fbClean(o.mode, 10) });
      res.writeHead(200, { "Content-Type": "application/json" }); return res.end('{"ok":true}');
    }
    if (url.pathname === "/fbq" || url.pathname === "/fbdone") {
      const q = url.searchParams;
      if (limited("ta" + ip, 300) || !isAdmin(adminKey(req, q))) { res.writeHead(403); return res.end(); }
      if (url.pathname === "/fbdone" && req.method === "POST") await fbDone(clean(q.get("id"), 20));
      res.writeHead(200, { "Content-Type": "application/json" }); return res.end(JSON.stringify(await fbList()));
    }
    if (url.pathname === "/" || url.pathname === "/health") { res.writeHead(200, { "Content-Type": "text/plain" }); return res.end("ok"); }
    res.writeHead(404); res.end();
  } catch (e) { res.writeHead(500); res.end(); }
});
server.listen(PORT, () => console.log("presence on " + PORT));
