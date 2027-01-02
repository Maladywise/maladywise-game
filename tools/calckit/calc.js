/* Malady Wise calculators: pure functions, no DOM. Tested in Node by _scripts/calckit/test_calc.js.
   Sources are cited on each calculator page. */
(function (root) {
  "use strict";
  var DAY = 86400000;

  // ---------- dates (UTC, so daylight saving never shifts a day) ----------
  function parseDate(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "").trim());
    if (!m) return null;
    var t = Date.UTC(+m[1], +m[2] - 1, +m[3]);
    var d = new Date(t);
    if (d.getUTCMonth() !== +m[2] - 1 || d.getUTCDate() !== +m[3]) return null;
    return t;
  }
  function addDays(t, n) { return t + n * DAY; }
  function iso(t) { return new Date(t).toISOString().slice(0, 10); }
  function diffDays(a, b) { return Math.round((a - b) / DAY); }
  function todayUTC() { var n = new Date(); return Date.UTC(n.getFullYear(), n.getMonth(), n.getDate()); }

  // ---------- pregnancy dating ----------
  // LMP: Naegele's rule, EDD = LMP + 280 days, adjusted by (cycle length - 28) days.
  // Conception: EDD = conception + 266 days. IVF: EDD = transfer + 263 (day-3 embryo) or + 261 (day-5 embryo).
  // Due date known: start of pregnancy (gestational day 0) = EDD - 280.
  function dueDate(o) {
    var d = parseDate(o.date);
    if (d === null) return { error: "Enter a valid date." };
    var method = o.method || "lmp", edd, cyc = null;
    if (method === "lmp") {
      cyc = o.cycle == null || o.cycle === "" ? 28 : +o.cycle;
      if (!(cyc >= 20 && cyc <= 45) || Math.round(cyc) !== cyc) return { error: "Cycle length must be a whole number from 20 to 45 days." };
      edd = addDays(d, 280 + (cyc - 28));
    } else if (method === "conception") edd = addDays(d, 266);
    else if (method === "ivf3") edd = addDays(d, 263);
    else if (method === "ivf5") edd = addDays(d, 261);
    else if (method === "edd") edd = d;
    else return { error: "Unknown method." };
    var start = addDays(edd, -280);
    var today = o.today != null ? parseDate(o.today) : todayUTC();
    var ga = diffDays(today, start);
    var r = { edd: iso(edd), start: iso(start), cycle: cyc, gaDays: ga,
      weeks: Math.floor(ga / 7), days: ((ga % 7) + 7) % 7, daysToGo: diffDays(edd, today),
      trimester: ga < 0 ? 0 : ga < 98 ? 1 : ga < 196 ? 2 : 3,
      milestones: milestones(start, today) };
    if (method !== "edd" && d > today) r.warn = "That date is in the future. Check the date.";
    if (ga > 44 * 7) r.warn = "That date gives more than 44 weeks. Check the date.";
    return r;
  }
  // Australian timing (sources on the page): weeks [from, to) as gestational days
  var MILESTONES = [
    ["Dating ultrasound", 8 * 7, 14 * 7 + 6, "8 to 14 weeks"],
    ["NIPT blood test (optional, private cost)", 10 * 7, 14 * 7 - 1, "from 10 weeks"],
    ["Combined first trimester screening (optional)", 11 * 7, 13 * 7 + 6, "11 to 13 weeks"],
    ["Morphology (anatomy) ultrasound", 18 * 7, 20 * 7 + 6, "18 to 20 weeks"],
    ["Whooping cough vaccine", 20 * 7, 32 * 7 + 6, "ideally 20 to 32 weeks"],
    ["Glucose tolerance test for gestational diabetes", 24 * 7, 28 * 7 + 6, "24 to 28 weeks"],
    ["RSV vaccine (Abrysvo)", 28 * 7, 36 * 7 + 6, "28 to 36 weeks"],
    ["Full term begins", 37 * 7, 37 * 7, "37 weeks"],
    ["Due date", 280, 280, "40 weeks"]
  ];
  function milestones(start, today) {
    return MILESTONES.map(function (m) {
      var a = addDays(start, m[1]), b = addDays(start, m[2]);
      return { name: m[0], when: m[3], from: iso(a), to: iso(b),
        status: today > b ? "past" : today >= a ? "now" : "next" };
    });
  }

  // ---------- ovulation ----------
  // Ovulation is estimated on cycle day (cycle length - luteal length), e.g. day 14 of a 28-day cycle;
  // the fertile window is the 5 days before ovulation plus ovulation day (Wilcox 1995).
  function ovulation(o) {
    var d = parseDate(o.lmp);
    if (d === null) return { error: "Enter the first day of your last period." };
    var cyc = +o.cycle, lut = o.luteal == null || o.luteal === "" ? 14 : +o.luteal;
    if (!(cyc >= 21 && cyc <= 45) || Math.round(cyc) !== cyc) return { error: "Cycle length must be a whole number from 21 to 45 days." };
    if (!(lut >= 10 && lut <= 16) || Math.round(lut) !== lut) return { error: "Luteal phase must be 10 to 16 days." };
    var n = o.cycles || 3, out = [];
    for (var i = 0; i < n; i++) {
      var p = addDays(d, i * cyc), ov = addDays(p, cyc - lut - 1);
      out.push({ period: iso(p), ovulation: iso(ov), fertileFrom: iso(addDays(ov, -5)), fertileTo: iso(ov), nextPeriod: iso(addDays(p, cyc)) });
    }
    return { cycle: cyc, luteal: lut, ovDay: cyc - lut, cycles: out };
  }

  // ---------- BMI ----------
  function bmi(o) {
    var w = +o.kg, h = +o.cm;
    if (!(w >= 20 && w <= 350)) return { error: "Enter a weight from 20 to 350 kg." };
    if (!(h >= 100 && h <= 250)) return { error: "Enter a height from 100 to 250 cm." };
    var m = h / 100, b = Math.round(w / (m * m) * 10) / 10; // categorise on the shown 1-decimal value
    var cat = b < 18.5 ? "Underweight" : b < 25 ? "Healthy weight" : b < 30 ? "Overweight" : b < 35 ? "Obesity class I" : b < 40 ? "Obesity class II" : "Obesity class III";
    var asian = b < 18.5 ? "Underweight" : b < 23 ? "Healthy weight" : b < 27.5 ? "Increased risk" : "High risk";
    var r = { bmi: b, raw: w / (m * m), category: cat, asianCategory: asian,
      healthyFrom: Math.round(18.5 * m * m * 10) / 10, healthyTo: Math.round(24.9 * m * m * 10) / 10 };
    if (o.waist) {
      var wc = +o.waist, f = o.sex === "f";
      if (wc >= 40 && wc <= 250) r.waist = wc >= (f ? 88 : 102) ? "Greatly increased risk" : wc >= (f ? 80 : 94) ? "Increased risk" : "Not increased";
      r.whtr = wc >= 40 && wc <= 250 ? Math.round(wc / h * 100) / 100 : null;
    }
    return r;
  }
  function ftInToCm(ft, inch) { return ((+ft || 0) * 12 + (+inch || 0)) * 2.54; }
  function lbToKg(lb) { return (+lb || 0) * 0.45359237; }
  function stLbToKg(st, lb) { return lbToKg((+st || 0) * 14 + (+lb || 0)); }

  // ---------- eGFR ----------
  var UMOL_PER_MGDL = 88.4;
  // CKD-EPI 2021 (race-free): 142 x min(Scr/k,1)^a x max(Scr/k,1)^-1.200 x 0.9938^age x 1.012 [female]
  // k = 0.7 F / 0.9 M; a = -0.241 F / -0.302 M; Scr in mg/dL (Inker 2021, NEJM).
  function egfr2021(scrMg, age, female) {
    var k = female ? 0.7 : 0.9, a = female ? -0.241 : -0.302, x = scrMg / k;
    return 142 * Math.pow(Math.min(x, 1), a) * Math.pow(Math.max(x, 1), -1.2) * Math.pow(0.9938, age) * (female ? 1.012 : 1);
  }
  // CKD-EPI 2009 without the race term (what Australian laboratories report):
  // 141 x min(Scr/k,1)^a x max(Scr/k,1)^-1.209 x 0.993^age x 1.018 [female]; a = -0.329 F / -0.411 M (Levey 2009).
  function egfr2009(scrMg, age, female) {
    var k = female ? 0.7 : 0.9, a = female ? -0.329 : -0.411, x = scrMg / k;
    return 141 * Math.pow(Math.min(x, 1), a) * Math.pow(Math.max(x, 1), -1.209) * Math.pow(0.993, age) * (female ? 1.018 : 1);
  }
  function gStage(g) { return g >= 90 ? "G1" : g >= 60 ? "G2" : g >= 45 ? "G3a" : g >= 30 ? "G3b" : g >= 15 ? "G4" : "G5"; }
  function egfr(o) {
    var s = +o.scr, age = +o.age, unit = o.unit || "umol";
    if (!(age >= 18 && age <= 110)) return { error: "For adults 18 and over (age 18 to 110)." };
    if (o.sex !== "f" && o.sex !== "m") return { error: "Choose the sex used for the equation." };
    var mg = unit === "mg" ? s : s / UMOL_PER_MGDL;
    if (!(mg >= 0.1 && mg <= 25)) return { error: unit === "mg" ? "Enter creatinine from 0.1 to 25 mg/dL." : "Enter creatinine from 10 to 2200 µmol/L." };
    var f = o.sex === "f", e21 = egfr2021(mg, age, f), e09 = egfr2009(mg, age, f);
    return { scrMg: mg, scrUmol: mg * UMOL_PER_MGDL, egfr2021: Math.round(e21), egfr2009: Math.round(e09),
      raw2021: e21, raw2009: e09, stage2021: gStage(Math.round(e21)), stage2009: gStage(Math.round(e09)) };
  }

  // ---------- CHA2DS2-VASc and CHA2DS2-VA ----------
  // C heart failure 1, H hypertension 1, A2 age >=75 2, D diabetes 1, S2 stroke/TIA/thromboembolism 2,
  // V vascular disease 1, A age 65-74 1, Sc female sex 1 (VASc only).
  var AHA_RATE = [0, 1.3, 2.2, 3.2, 4.0, 6.7, 9.8, 9.6, 6.7, 15.2]; // adjusted stroke rate %/year, 2014 AHA/ACC/HRS
  function chads(o) {
    var age = +o.age;
    if (!(age >= 18 && age <= 120)) return { error: "Enter an age from 18 to 120." };
    var va = (o.chf ? 1 : 0) + (o.htn ? 1 : 0) + (age >= 75 ? 2 : age >= 65 ? 1 : 0) + (o.dm ? 1 : 0) + (o.stroke ? 2 : 0) + (o.vasc ? 1 : 0);
    var vasc = va + (o.sex === "f" ? 1 : 0);
    var adv = va === 0 ? "not" : va === 1 ? "consider" : "recommended";
    return { va: va, vasc: vasc, rate: AHA_RATE[vasc], advice: adv };
  }

  // ---- Blood test decoder (2 Jan 2027) ------------------------------------------------
  // Adult reference intervals, AACB/RCPA harmonised where a harmonised one exists (sodium,
  // potassium, calcium); otherwise the usual Australian adult interval, which genuinely varies
  // between laboratories - ALT upper limits run from 30 to 55 U/L across Australian labs. So the
  // tool never tells anyone their result is normal. It says which side of the usual adult range
  // a number sits on, says the lab's own range wins, and points at the explainer.
  //
  // "urgent" uses the RCPA/AACB recommended alert thresholds. These are deliberately one-way: the
  // tool will tell someone to seek care today, and will never tell them they do not need to.
  var BLOOD = [
    { id: "ferritin", name: "Ferritin", unit: "\u00b5g/L", bySex: true,
      low: { f: 30, m: 30 }, high: { f: 200, m: 300 },
      lowPage: "/blood-tests/low-ferritin/", highPage: "/blood-tests/high-ferritin/",
      note: "Ferritin rises with any inflammation, so a normal result does not always rule out low iron." },
    { id: "potassium", name: "Potassium", unit: "mmol/L", low: 3.5, high: 5.2,
      urgentLow: 2.8, urgentHigh: 6.2, highPage: "/blood-tests/high-potassium/",
      note: "A squeezed or slow-to-reach-the-lab sample can raise potassium falsely. A repeat is common." },
    { id: "sodium", name: "Sodium", unit: "mmol/L", low: 135, high: 145,
      urgentLow: 120, urgentHigh: 155, lowPage: "/blood-tests/low-sodium/" },
    { id: "calcium", name: "Calcium (albumin adjusted)", unit: "mmol/L", low: 2.10, high: 2.60,
      urgentLow: 1.70, urgentHigh: 3.20, highPage: "/blood-tests/high-calcium/" },
    { id: "tsh", name: "TSH", unit: "mIU/L", low: 0.4, high: 4.0,
      highPage: "/blood-tests/high-tsh/",
      note: "TSH moves the opposite way to thyroid hormone: a high TSH suggests an underactive thyroid." },
    { id: "alt", name: "ALT", unit: "U/L", bySex: true, low: null, high: { f: 35, m: 40 },
      highPage: "/blood-tests/high-alt/",
      note: "Upper limits differ more between Australian laboratories for ALT than for almost any other test." },
    { id: "bilirubin", name: "Bilirubin (total)", unit: "\u00b5mol/L", low: null, high: 20,
      highPage: "/blood-tests/high-bilirubin/" },
    { id: "crp", name: "CRP", unit: "mg/L", low: null, high: 5, highPage: "/blood-tests/high-crp/" },
    { id: "esr", name: "ESR", unit: "mm/hr", low: null, high: 20,
      highPage: "/blood-tests/high-esr/",
      note: "The usual upper limit rises with age, so an ESR that is high for a 30-year-old can be ordinary at 80." },
    { id: "platelets", name: "Platelets", unit: "\u00d710\u2079/L", low: 150, high: 400,
      urgentLow: 20, urgentHigh: 1000,
      lowPage: "/blood-tests/low-platelets/", highPage: "/blood-tests/high-platelets/" },
    { id: "neutrophils", name: "Neutrophils", unit: "\u00d710\u2079/L", low: 2.0, high: 7.5,
      urgentLow: 0.5, lowPage: "/blood-tests/low-neutrophils/",
      note: "Low neutrophils with a fever is an emergency, whatever the number." },
    { id: "b12", name: "Vitamin B12", unit: "pmol/L", low: 150, high: null,
      lowPage: "/blood-tests/low-b12/" },
    { id: "hba1c", name: "HbA1c", unit: "%", low: null, high: 5.7, bands: "hba1c",
      highPage: "/blood-tests/hba1c/" },
    { id: "egfr", name: "eGFR", unit: "mL/min/1.73m\u00b2", low: 60, high: null,
      lowPage: "/blood-tests/low-egfr/",
      note: "One low eGFR is not kidney disease. That needs results staying low for more than three months." },
    { id: "chol", name: "Total cholesterol", unit: "mmol/L", low: null, high: 5.5,
      highPage: "/blood-tests/high-cholesterol/",
      note: "The target depends on your overall heart risk, not on the number alone." },
    { id: "lpa", name: "Lipoprotein(a)", unit: "nmol/L", low: null, high: 125,
      lowPage: null, highPage: "/blood-tests/lipoprotein-a/",
      note: "Largely inherited and steady through life, so it is usually measured once." }
  ];
  function bloodTests() { return BLOOD.map(function (t) { return { id: t.id, name: t.name, unit: t.unit, bySex: !!t.bySex }; }); }
  function limit(v, sex) { return (v && typeof v === "object") ? (sex === "m" ? v.m : v.f) : v; }
  function bloodTest(o) {
    var t = null, i;
    for (i = 0; i < BLOOD.length; i++) if (BLOOD[i].id === o.test) t = BLOOD[i];
    if (!t) return { error: "Pick a test." };
    var v = parseFloat(o.value);
    if (!isFinite(v) || v < 0) return { error: "Enter the number from your report." };
    var sex = o.sex === "m" ? "m" : "f";
    var lo = limit(t.low, sex), hi = limit(t.high, sex);
    var r = { id: t.id, name: t.name, unit: t.unit, value: v, low: lo, high: hi,
              note: t.note || "", urgent: false, band: "in", page: null };
    if (t.urgentLow != null && v < t.urgentLow) r.urgent = true;
    if (t.urgentHigh != null && v > t.urgentHigh) r.urgent = true;
    if (lo != null && v < lo) { r.band = "low"; r.page = t.lowPage || null; }
    else if (hi != null && v > hi) { r.band = "high"; r.page = t.highPage || null; }
    // HbA1c is reported in bands rather than a reference interval, so it gets its own wording.
    if (t.bands === "hba1c") {
      r.band = v >= 6.5 ? "high" : v >= 5.7 ? "mid" : "in";
      r.page = t.highPage;
      r.hba1c = v >= 6.5 ? "In the range used to diagnose diabetes"
              : v >= 5.7 ? "In the range often called prediabetes"
              : "Below the prediabetes range";
    }
    return r;
  }

  var api = { parseDate: parseDate, addDays: addDays, iso: iso, diffDays: diffDays, todayUTC: todayUTC,
    dueDate: dueDate, MILESTONES: MILESTONES, ovulation: ovulation, bmi: bmi, ftInToCm: ftInToCm, lbToKg: lbToKg, stLbToKg: stLbToKg,
    egfr: egfr, egfr2021: egfr2021, egfr2009: egfr2009, gStage: gStage, UMOL_PER_MGDL: UMOL_PER_MGDL, chads: chads, AHA_RATE: AHA_RATE,
    BLOOD: BLOOD, bloodTests: bloodTests, bloodTest: bloodTest };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.MWCalc = api;
})(this);
