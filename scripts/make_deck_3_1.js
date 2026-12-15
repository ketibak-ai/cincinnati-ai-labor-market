// Build the version 3.1 presentation: output/AI_and_Greater_Cincinnati_3.1.pptx
// A copy of make_deck_3_0.js (kept as it was) with the 3.1 corrections to the hiring test and ranks.
// Native PowerPoint charts read from data/*.csv; speaker notes on every slide.
// Run: NODE_PATH=<folder holding node_modules with pptxgenjs> node scripts/make_deck_3_1.js
const fs = require("fs");
const path = require("path");
const pptxgen = require("pptxgenjs");
const ROOT = path.join(__dirname, "..");
const OUT = path.join(ROOT, "output", "AI_and_Greater_Cincinnati_3.1.pptx");
const APPLY = process.env.PPTX_SKILL ? require(path.join(process.env.PPTX_SKILL, "scripts", "apply_theme.js")).applyTheme : null;

// ---------- data ----------
function csv(f) {
  const t = fs.readFileSync(path.join(ROOT, "data", f), "utf8").replace(/\r/g, "").trim().split("\n");
  const split = (l) => { const o = []; let c = "", q = false; for (const ch of l) { if (ch === '"') q = !q; else if (ch === "," && !q) { o.push(c); c = ""; } else c += ch; } o.push(c); return o; };
  const h = split(t[0]);
  return t.slice(1).map((l) => { const v = split(l); const r = {}; h.forEach((k, i) => (r[k] = v[i])); return r; });
}
const n = (x) => Number(x);
const E = csv("h18_electricity_prices.csv").filter((r) => r.basis === "full service");
const elec = (a) => E.filter((r) => r.area === a).sort((x, y) => x.year - y.year).map((r) => +n(r.cents_per_kwh).toFixed(2));
const years = [...new Set(E.map((r) => r.year))].sort();
const G = csv("h17_exposure_by_group.csv").filter((r) => r.cbsa === "17140" && r.measure === "lm_aioe");
const gap = (g) => +n(G.find((r) => r.group === g).gap_pts).toFixed(1);
const C = csv("h19_access_counties.csv").map((r) => ({ c: r.county.replace(" County", ""), v: +(100 - 100 * n(r.broadband)).toFixed(1) })).sort((a, b) => b.v - a.v);
const M = csv("h19_access_metros.csv");
const cinM = M.find((r) => r.cbsa === "17140");
const S = csv("h20_school_ai_policies.csv");
const sc = (st, f) => S.filter((r) => (st === "OH" ? r.state === "OH" : r.state !== "OH") && f(r)).length;

// ---------- theme ----------
const THEME = {
  name: "Cincinnati River", headFontFace: "Cambria", bodyFontFace: "Calibri",
  colors: { dk1: "1B2A30", lt1: "FFFFFF", dk2: "0B3C49", lt2: "EEF3F4", accent1: "D9692B", accent2: "1186A0",
            accent3: "A3ABAE", accent4: "E3B23C", accent5: "5B7F8A", accent6: "2F4A53", hlink: "1186A0", folHlink: "5B7F8A" },
};
const HEX = { ink: "1B2A30", ink2: "52616A", grid: "DDE3E5", copper: "D9692B", teal: "1186A0", grey: "A3ABAE", river: "0B3C49", mist: "EEF3F4" };

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.33 x 7.5
pres.author = "Keti Bakiri"; pres.title = "AI and Greater Cincinnati: Work, Institutions and Daily Life";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
const K = pres.SchemeColor;
const FOOT = "AI and Greater Cincinnati  ·  Keti Bakiri  ·  Draft work";

pres.defineSlideMaster({
  title: "Title dark", background: { color: K.text2 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.8, y: 2.0, w: 11.7, h: 1.9, fontSize: 44, bold: true, color: K.background1, valign: "bottom", fontFace: "Cambria", align: "left" }, text: "" } },
    { placeholder: { options: { name: "body", type: "body", x: 0.8, y: 4.1, w: 11.7, h: 1.6, fontSize: 20, color: K.background2, valign: "top", align: "left" }, text: "" } },
  ],
});
pres.defineSlideMaster({
  title: "Section dark", background: { color: K.text2 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.8, y: 2.6, w: 11.7, h: 1.3, fontSize: 40, bold: true, color: K.background1, valign: "bottom", fontFace: "Cambria", align: "left" }, text: "" } },
    { placeholder: { options: { name: "body", type: "body", x: 0.8, y: 4.0, w: 11.7, h: 1.2, fontSize: 20, color: K.background2, valign: "top" }, text: "" } },
  ],
  slideNumber: { x: 12.2, y: 6.95, w: 0.6, h: 0.3, fontSize: 10, color: K.background2, align: "right" },
});
pres.defineSlideMaster({
  title: "Closing dark", background: { color: K.text2 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.8, y: 0.6, w: 11.7, h: 1.1, fontSize: 40, bold: true, color: K.background1, valign: "top", fontFace: "Cambria", align: "left" }, text: "" } },
    { placeholder: { options: { name: "body", type: "body", x: 0.8, y: 1.95, w: 11.7, h: 4.7, fontSize: 20, color: K.background2, valign: "top" }, text: "" } },
  ],
  slideNumber: { x: 12.2, y: 6.95, w: 0.6, h: 0.3, fontSize: 10, color: K.background2, align: "right" },
});
pres.defineSlideMaster({
  title: "Content", background: { color: K.background1 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.35, w: 12.1, h: 1.15, fontSize: 30, bold: true, color: K.text2, valign: "top", fontFace: "Cambria", align: "left" }, text: "" } },
    { text: { text: FOOT, options: { x: 0.6, y: 6.95, w: 8, h: 0.3, fontSize: 10, color: K.accent5, margin: 0 } } },
  ],
  slideNumber: { x: 12.1, y: 6.95, w: 0.6, h: 0.3, fontSize: 10, color: K.accent5, align: "right" },
});

let section = null;
function slide(master, sec) { if (sec && sec !== section) { pres.addSection({ title: sec }); section = sec; } return pres.addSlide({ masterName: master, sectionTitle: section }); }
function title(s, t) { s.addText(t, { placeholder: "title" }); }
function txt(s, t, o) { s.addText(t, Object.assign({ isTextBox: true, fontSize: 15, color: K.text1, valign: "top", margin: 0 }, o)); }
function source(s, t) { txt(s, "Source: " + t, { x: 0.6, y: 6.5, w: 12.1, h: 0.35, fontSize: 10, color: K.accent5 }); }
function stat(s, x, y, w, big, label, color) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h: 1.75, fill: { color: K.background2 }, line: { color: K.background2 }, rectRadius: 0.08, objectName: "stat card" });
  txt(s, big, { x: x + 0.25, y: y + 0.15, w: w - 0.5, h: 0.85, fontSize: 40, bold: true, color: color || K.accent1, fontFace: "Cambria", valign: "middle" });
  txt(s, label, { x: x + 0.25, y: y + 1.0, w: w - 0.5, h: 0.7, fontSize: 13, color: K.text1 });
}
function bullets(s, items, o) {
  s.addText(items.map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < items.length - 1 } })),
    Object.assign({ isTextBox: true, fontSize: 15, color: K.text1, valign: "top", paraSpaceAfter: 8, margin: 0 }, o));
}
const AX = { catAxisLabelColor: HEX.ink2, valAxisLabelColor: HEX.ink2, catAxisLabelFontSize: 12, valAxisLabelFontSize: 11,
  catAxisLabelFontFace: "+mn-lt", valAxisLabelFontFace: "+mn-lt", dataLabelFontFace: "+mn-lt", legendFontFace: "+mn-lt", titleFontFace: "+mn-lt",
  valGridLine: { color: HEX.grid, size: 0.75 }, catGridLine: { style: "none" }, catAxisLineShow: false, valAxisLineShow: false,
  dataLabelColor: HEX.ink, dataLabelFontSize: 11, legendFontSize: 12, legendColor: HEX.ink2 };

// ---------- 1. Title ----------
let s = slide("Title dark", "Opening");
title(s, "AI and Greater Cincinnati: Work, Institutions and Daily Life");
s.addText("Keti Bakiri  ·  Draft work, version 3.1  ·  December 2026\nThe 15-county metro compared with the region's 19 peer metros", { placeholder: "body" });
s.addNotes("This study asks how AI is affecting Greater Cincinnati: not just jobs, but firms, the region's capacity to build AI, household costs, digital access, schools, local government and hospitals. Every test was written down before its data were downloaded, and every number in this deck is reproduced by scripts and tests in the repository. Comparisons are with the 19 metros the Cincinnati Regional Chamber uses as its peers.");

// ---------- 2. The answer in one slide ----------
s = slide("Content", "Opening");
title(s, "No measurable AI effect on work here yet; the clearer changes are outside the labor market");
const cols = [
  ["Work", HEX.copper, ["No detectable narrowing of the entry door to exposed jobs here", "Young people's hiring fell everywhere, not only where AI is", "Exposed jobs are held mostly by women, graduates and the best-paid"]],
  ["Firms", HEX.teal, ["Assistants in production at 8 large employers; agents at 1", "AI use in the three states near the national 24%", "Builds less AI than it trains for: 16th of 20 on patents"]],
  ["Daily life", HEX.copper, ["Duke Energy Ohio household price +14% in 2023-25, twice the state and nation", "Access typical of peers, but 81-95% broadband across counties", "Data centers: 401 jobs, 250 MW under contract"]],
  ["Institutions", HEX.teal, ["8 of 16 large Ohio districts have a policy on the record", "No published staff AI policy for the City or 7 counties", "3 of 6 hospital systems use AI with patients"]],
];
cols.forEach(([h, c, items], i) => {
  const x = 0.6 + i * 3.08;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.75, w: 2.86, h: 4.55, fill: { color: K.background2 }, line: { color: K.background2 }, rectRadius: 0.08, objectName: h + " card" });
  s.addShape(pres.shapes.OVAL, { x: x + 0.25, y: 1.98, w: 0.36, h: 0.36, fill: { color: c }, line: { color: c }, objectName: h + " marker" });
  txt(s, h, { x: x + 0.75, y: 1.95, w: 1.9, h: 0.45, fontSize: 20, bold: true, color: K.text2, fontFace: "Cambria", valign: "middle" });
  bullets(s, items, { x: x + 0.25, y: 2.65, w: 2.4, h: 3.5, fontSize: 14 });
});
s.addNotes("The answer in brief: this research looks into whether AI is measurably changing work in Greater Cincinnati, and so far it is not. Hiring of young workers into AI-exposed industries has held up here, as far as the test can detect, while peer metros as a group lean the other way, and no named employer here attributes job cuts to AI, though 12 percent of firms in a Cleveland Fed survey of the wider district say AI is reducing their employment or hiring. The clearer changes are outside the labor market: data-center investment with few jobs, AI rules in schools and courts, no published AI rules yet in city and county governments, and AI in hospital care. On work, the test designed to catch AI reducing entry-level hiring finds nothing here, though it could miss an effect of the national size, and hiring of young people did fall across the board. On firms, assistants are common and agents mostly announced. In daily life, household electricity prices in Duke Energy Ohio's territory rose twice as fast as the state's, without this study attributing that to data centers. Institutions are moving unevenly: schools because Ohio required it, courts on their own, general governments not yet on the record.");

// ---------- Section: Economy (carried forward from 2.1) ----------
s = slide("Section dark", "Economy");
title(s, "The regional economy");
s.addText("Growth, projected openings and the labor force, against the peers", { placeholder: "body" });
s.addNotes("Before AI, the economy it arrives into. Version 1.0 called the region's growth its real fragility. Tested against the Chamber's own peer metros, that does not hold.");

s = slide("Content", "Economy");
title(s, "Job growth kept pace with the nation: the national rate, 10th of 20");
const GP = csv("h9_growth_peers.csv").map((r) => ({ a: r.cbsa === "0" ? "United States" : r.area.split(",")[0].split("-")[0], v: +n(r.growth_pct).toFixed(1), c: r.cbsa }))
  .sort((x, y) => y.v - x.v);
s.addChart(pres.charts.BAR, [{ name: "Job growth, Sept 2024 to Sept 2026", labels: GP.map((r) => r.a), values: GP.map((r) => r.v) }],
  Object.assign({ x: 0.6, y: 1.5, w: 7.7, h: 5.0, barDir: "bar", chartColors: GP.map((r) => (r.c === "17140" ? HEX.copper : r.c === "0" ? HEX.teal : HEX.grey)),
    showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: "0.0\"%\"", valAxisLabelFormatCode: "0\"%\"", showLegend: false, barGapWidthPct: 30,
    catAxisOrientation: "maxMin", showTitle: true, title: "Total nonfarm employment, September 2024 to September 2026", titleFontSize: 12, titleColor: HEX.ink2 },
    AX, { catAxisLabelFontSize: 9, catAxisLabelPos: "low", catAxisLabelFrequency: 1, dataLabelFontSize: 9 }));
const PS = csv("h9_projection_growth_share.csv");
stat(s, 8.7, 1.6, 4.0, "0.7%", "growth here and nationally; the peers' median was 0.2%, and seven lost jobs");
bullets(s, ["\"98% of openings are replacements\" is the projection method: 96.6% nationally, 99.1% for Ohio, 96.3-101.3% in other Ohio metros",
  "The labor force grew in 2024-25 (Census survey): population +10,400, older age mix -4,300, participation +17,300"], { x: 8.7, y: 3.6, w: 4.0, h: 2.8, fontSize: 13 });
source(s, "BLS Current Employment Statistics, same month, not seasonally adjusted; Ohio, BLS and ODJFS projections; ACS 1-year. Peers: the Chamber's 19.");
s.addNotes("Total employment rose 8,600, or 0.7 percent, in two years: the same as the nation, and 10th of 20 against the Chamber's own peers, whose median was 0.2 percent. The rule set in advance called growth slow only in the bottom quarter. The 98 percent replacement share of projected openings is a feature of how projections are made; it is 96.6 percent nationally. And the Census survey shows the labor force growing in 2024-25, with ageing a steady drag of about 4,000 workers a year. The fall in the monthly series is all after September 2025, in model-based figures due for revision in March 2027.");

// ---------- Section: Work ----------
s = slide("Section dark", "Work");
title(s, "Work");
s.addText("Hiring, the entry door, and who holds the jobs AI can do", { placeholder: "body" });
s.addNotes("First, work: the hiring test, what happened to young workers, and who holds the most exposed jobs.");

s = slide("Content", "Work");
title(s, "No detectable narrowing of the entry door here; peer metros as a group lean negative");
const H1 = csv("h1_ddd.csv").filter((r) => r.outcome === "HirN" && r.young === "A03" && r.grouping === "tercile");
const meas = [["lm_aioe", "Language-model exposure"], ["eloundou", "GPT exposure"], ["aei", "Observed AI use"], ["ms", "AI applicability"]];
const med = (v) => { v = v.slice().sort((a, b) => a - b); const k = v.length; return k % 2 ? v[(k - 1) / 2] : (v[k / 2 - 1] + v[k / 2]) / 2; };
const cinD = meas.map(([m]) => +n(H1.find((r) => r.cbsa === "17140" && r.measure === m).ddd).toFixed(3));
const peerD = meas.map(([m]) => +med(H1.filter((r) => r.p1 === "True" && r.measure === m).map((r) => n(r.ddd))).toFixed(3));
s.addChart(pres.charts.BAR, [{ name: "Greater Cincinnati", labels: meas.map((x) => x[1]), values: cinD }, { name: "Median of 18 peers", labels: meas.map((x) => x[1]), values: peerD }],
  Object.assign({ x: 0.6, y: 1.6, w: 7.9, h: 4.8, barDir: "col", barGrouping: "clustered", chartColors: [HEX.copper, HEX.grey], showValue: true, dataLabelPosition: "outEnd",
    dataLabelFormatCode: "+0.00;-0.00;0.00", valAxisLabelFormatCode: "0.00", showLegend: true, legendPos: "t", valAxisMinVal: -0.2, valAxisMaxVal: 0.1, barGapWidthPct: 60,
    showTitle: true, title: "Change in young workers' share of hires, exposed vs less-exposed industries (log points)", titleFontSize: 12, titleColor: HEX.ink2 }, AX));
txt(s, "How the test works", { x: 8.9, y: 1.7, w: 3.8, h: 0.4, fontSize: 18, bold: true, color: K.text2, fontFace: "Cambria" });
bullets(s, ["Hires aged 22-24 against 35-54", "Most exposed third of industries against least exposed", "2018-19 against 2023-25, on four exposure measures",
  "Every Cincinnati value is inside the range chance alone produces"], { x: 8.9, y: 2.25, w: 3.8, h: 3.8, fontSize: 15 });
source(s, "Census Quarterly Workforce Indicators; triple difference with a permutation test. Peers: the Chamber's 19 peer metros, 18 with hiring data (Detroit has none after 2021).");
s.addNotes("This is the test designed to catch the effect national research warns about: AI first showing up as fewer openings for young people in the jobs it can do. In Greater Cincinnati the change is close to zero on all four ways of measuring exposure, and inside what chance alone produces. In the typical peer metro it is negative on all four. So AI may be narrowing the entry door elsewhere; the test finds no sign of it here, but it could miss an effect of the national size. This is the most direct labor-market test in the study.");

s = slide("Content", "Work");
title(s, "The result survives the interest-rate checks, but one metro's test is imprecise");
s.addImage({ path: path.join(ROOT, "docs", "figures", "fig15_hiring_timing_3_1.png"), x: 0.6, y: 1.5, w: 7.4, h: 4.6 });
bullets(s, ["Rates: without information, finance and real estate the result is unchanged (+0.02 to +0.05; -0.03 on one measure); rate-sensitive, low-exposure industries show no young-worker decline",
  "Timing: the gap was lowest in 2021-22, before generative AI, and positive on three measures by 2025",
  "Precision: chance alone spans about 0.23 log points, so one metro's test reliably flags only a fall of about 17% to 23% or more",
  "Headcount version leans negative (-0.01 to -0.12): reported as mixed"], { x: 8.3, y: 1.6, w: 4.4, h: 4.8, fontSize: 13, paraSpaceAfter: 6 });
source(s, "Census Quarterly Workforce Indicators; 1,000-draw permutation test; peers: the Chamber's 19, 18 with hiring data.");
s.addNotes("Three checks a skeptical economist would ask for. First, the 2022-23 rate rises hit finance and tech, the most exposed industries, just as generative AI arrived. Remove information, finance and real estate and the result does not change, and the rate-sensitive industries with little exposure show no young-worker decline. Second, timing: the gap was lowest before generative AI and had turned positive on three of four measures by 2025, while the peer median fell. Third, precision: chance alone spans about a quarter of a log point, so a single metro's test can reliably detect only a relative fall of about 17 to 23 percent or more. The national estimate, 19 percent across occupations, would show up in this industry-level test at about 9 to 12 percent, so the test could miss it. What supports reading Cincinnati as favorable is the combination of estimates near zero on all four measures and a position near the favorable end of the peers on every one. The consistency of the peers' negative results shows a widespread pattern, but a national shock to young workers would look the same, so it does not prove AI caused it.");

s = slide("Content", "Work");
title(s, "Young people's hiring fell anyway, about as much where AI exposure is low");
s.addChart(pres.charts.BAR, [{ name: "Change in hires aged 22-24, 2018-19 to 2023-25", labels: ["Most exposed third", "Middle third", "Least exposed third"], values: [-9, -16, -11] }],
  Object.assign({ x: 0.6, y: 1.6, w: 7.4, h: 4.8, barDir: "col", chartColors: [HEX.copper], showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: "0\"%\"",
    valAxisLabelFormatCode: "0\"%\"", valAxisMinVal: -20, valAxisMaxVal: 0, showLegend: false, barGapWidthPct: 70,
    showTitle: true, title: "Change in new hires aged 22-24, by industries' AI exposure", titleFontSize: 12, titleColor: HEX.ink2 }, AX));
stat(s, 8.6, 1.8, 4.1, "-9% to -16%", "Fall in hires of 22-to-24-year-olds in every group of industries");
txt(s, "The fall is real. It is as large where AI can do little of the work, so it is not concentrated in AI-exposed work. Causes that act across the whole economy are the likelier explanation.", { x: 8.6, y: 3.9, w: 4.1, h: 2.2, fontSize: 16 });
source(s, "Census Quarterly Workforce Indicators, Greater Cincinnati (CBSA 17140).");
s.addNotes("Young people's hiring did fall: 9 percent in the most exposed industries, 16 percent in the middle third and 11 percent in the least exposed. That is the point: the fall is not concentrated where AI is. The test cannot rule AI out as one of several economy-wide causes. For workforce programs, the problem to solve is young people's hiring in general.");

s = slide("Content", "Work");
title(s, "The jobs most exposed to AI are held by women, graduates and the best-paid");
const grp = [["Graduate degree", "Graduate degree"], ["Pay fifth 5", "Best-paid fifth"], ["Bachelor's", "Bachelor's"], ["Women", "Women"], ["Black", "Black workers"],
  ["Men", "Men"], ["Hispanic", "Hispanic workers"], ["No college", "No college"], ["16-24", "Ages 16-24"], ["Pay fifth 1", "Lowest-paid fifth"]];
s.addChart(pres.charts.BAR, [{ name: "Gap", labels: grp.map((g) => g[1]), values: grp.map((g) => gap(g[0])) }],
  Object.assign({ x: 0.6, y: 1.55, w: 7.6, h: 4.9, barDir: "bar", chartColors: [HEX.copper], invertedColors: [HEX.teal], showValue: true, dataLabelPosition: "outEnd",
    dataLabelFormatCode: "+0;-0;0", valAxisLabelFormatCode: "+0;-0;0", valAxisMinVal: -25, valAxisMaxVal: 25, showLegend: false, barGapWidthPct: 45, catAxisOrientation: "maxMin", catAxisLabelPos: "low",
    showTitle: true, title: "Share highly exposed minus the share for all workers (points)", titleFontSize: 12, titleColor: HEX.ink2 }, AX));
stat(s, 8.7, 1.7, 4.0, "38%", "of the region's workers hold highly exposed jobs");
bullets(s, ["Same pattern in every peer metro", "The Black-White gap is the smallest of the 20 metros (-4.6 points)", "Exposure measures what AI can do in a job, not who will lose one"],
  { x: 8.7, y: 3.7, w: 4.0, h: 2.6, fontSize: 15 });
source(s, "ACS 1-year microdata 2024, employed people 16+, 80 replicate weights; Felten, Raj and Seamans language-model exposure, top third.");
s.addNotes("Using 2024 Census microdata, each worker's occupation is scored on language-model exposure. 38 percent of the region's workers with a scored occupation hold highly exposed jobs. Graduates are 22 points above that share, the best-paid fifth 19 points above, women 6 points above. Workers aged 16 to 24 and those without college are 17 to 18 points below. This is the same in every peer metro, and on a second measure based on observed use of an AI assistant. One Cincinnati-specific point: the gap between Black and White workers is the smallest of the 20 metros. The important caution: exposure is not harm. Treating exposure as risk would direct help to the people least in need of it.");

s = slide("Content", "Work");
title(s, "The region's exposure to AI is average, and its rise with pay is national");
const XP = csv("h4_exposure_peers.csv"); const xc = XP.find((r) => r.cbsa === "17140"), xu = XP.find((r) => r.cbsa === "0");
const xrank = (m) => XP.filter((r) => r.p1 === "True" && n(r[m]) > n(xc[m])).length + 1;
const hdr = (t) => ({ text: t, options: { bold: true, color: "FFFFFF", fill: { color: HEX.river } } });
s.addTable([[hdr("Measure"), hdr("Greater Cincinnati"), hdr("United States"), hdr("Rank of 20 (1 = most exposed)")]].concat(
  [["lm_aioe", "Language-model exposure (Felten et al.)"], ["eloundou", "GPT exposure (Eloundou et al.)"], ["aei", "Observed use (Anthropic)"], ["ms", "AI applicability (Microsoft)"]]
    .map(([m, l]) => [l, n(xc[m]).toFixed(3), n(xu[m]).toFixed(3), String(xrank(m))])),
  { x: 0.6, y: 1.65, w: 7.9, colW: [3.5, 1.5, 1.4, 1.5], fontSize: 14, color: HEX.ink, fontFace: "Calibri", border: { type: "solid", pt: 0.75, color: HEX.grid },
    fill: { color: "FFFFFF" }, rowH: 0.6, valign: "middle", margin: 0.08 });
bullets(s, ["High-exposure share close to the nation's wherever the line is drawn: 18.3% vs 18.7% at 0.30, 10.0% vs 10.3% at 0.40, 4.5% vs 4.1% at 0.50",
  "The best-paid jobs are the most exposed in all 33 metros examined; Cincinnati's gradient (1.03) is flatter than the nation's (1.20)"], { x: 0.6, y: 4.95, w: 7.9, h: 1.5, fontSize: 13 });
stat(s, 8.9, 1.7, 3.8, "3 of 4", "measures inside the middle half of the peers; the fourth just below", HEX.teal);
txt(s, "A national pattern visible in Cincinnati is not a Cincinnati finding. Version 1.0's \"exposure rises with pay\" is withdrawn as a local result.", { x: 8.9, y: 3.75, w: 3.8, h: 2.4, fontSize: 15 });
source(s, "BLS OEWS May 2025, detailed occupations; exposure measures as cited. Peers: the Chamber's 19.");
s.addNotes("Exposure, measured four ways, is average: just below the nation on every measure and inside the middle half of the peers on three of four. The share of jobs above a high-exposure line is close to the nation's wherever the line is drawn, which answers the question of whether 1.0's choice of a 0.40 cut mattered. Exposure rising with pay holds in every metro examined and nationally; Cincinnati's gradient is in fact flatter. That is a feature of the technology, not of the region.");

// ---------- Section: Firms ----------
s = slide("Section dark", "Firms and capability");
title(s, "Firms and capability");
s.addText("Adoption, agents, invention and the AI community", { placeholder: "body" });
s.addNotes("Second, firms: how widely they use AI, whether agents are at work, and whether the region builds AI or buys it.");

s = slide("Content", "Firms and capability");
title(s, "Firms use AI assistants widely; agents are mostly announced, not running");
s.addChart(pres.charts.BAR, [{ name: "Businesses using AI", labels: ["Ohio", "Kentucky", "Indiana", "United States"], values: [22.2, 23.2, 20.2, 23.7] }],
  Object.assign({ x: 0.6, y: 1.6, w: 6.4, h: 4.8, barDir: "col", chartColors: [HEX.copper, HEX.copper, HEX.copper, HEX.grey], showValue: true, dataLabelPosition: "outEnd",
    dataLabelFormatCode: "0.0\"%\"", valAxisLabelFormatCode: "0\"%\"", valAxisMinVal: 0, valAxisMaxVal: 30, showLegend: false, barGapWidthPct: 70,
    showTitle: true, title: "Share of businesses currently using AI", titleFontSize: 12, titleColor: HEX.ink2 }, AX));
stat(s, 7.5, 1.7, 2.5, "8", "employers with an AI assistant in production");
stat(s, 10.2, 1.7, 2.5, "1", "with AI agents in production (a vendor)", HEX.teal);
bullets(s, ["Only the firm's own record or a named executive counts", "Ten of the largest employers published nothing that could be found", "AI mentions in local annual reports: 1 (2020) to 9 (2025)"],
  { x: 7.5, y: 3.8, w: 5.2, h: 2.4, fontSize: 15 });
source(s, "Census Business Trends and Outlook Survey (state level; no metro estimate exists); employer register; SEC 10-K filings.");
s.addNotes("About 22 percent of Ohio businesses, 23 percent of Kentucky's and 20 percent of Indiana's report using AI, close to 24 percent nationally. There is no metro estimate. Among the region's large employers, eight have an assistant or other AI system in production on their own record or a named executive's. Only one, CBTS, a technology vendor, documents agents in production. The claim that agents are at work across the region's large employers does not meet the evidence rule.");

s = slide("Content", "Firms and capability");
title(s, "Who answers the survey decides the adoption rate");
const AE = csv("aei_state_overall.csv").filter((r) => r.month === "2026-05-01" && r.metric_id === "usage_per_capita_index");
const aev = (g) => n(AE.find((r) => r.geography === g).value);
stat(s, 0.6, 1.7, 3.85, "22%", "of Ohio businesses use AI: Census survey, all firms, state level", HEX.teal);
stat(s, 4.73, 1.7, 3.85, "79%", "of 58 tech leaders call AI a high priority: OhioX, \"a sample of convenience\"");
stat(s, 8.86, 1.7, 3.85, aev("Ohio").toFixed(2), "Ohio's per-person use of one AI assistant, against 1.00 nationally (Indiana " + aev("Indiana").toFixed(2) + ", Kentucky " + aev("Kentucky").toFixed(2) + ")", HEX.ink2);
bullets(s, ["OhioX's respondents: 38% at firms under 10 employees, 34% in technology and software, 5% (about three people) in Cincinnati",
  "The two figures describe different people: a survey of all businesses, and technology leaders who chose to answer",
  "No metro figure exists from any of these sources, and none is reported"], { x: 0.6, y: 3.85, w: 12.1, h: 2.5, fontSize: 16, paraSpaceAfter: 10 });
source(s, "Census BTOS (state); OhioX, 2026 State of AI Report (industry and advocacy); Anthropic Economic Index, April-May 2026 (industry).");
s.addNotes("Three sources, three answers, because they ask different people. The Census survey of all businesses puts Ohio's AI use at 22 percent. OhioX, the state's tech industry association, reports that 79 percent of Ohio organizations call AI a high priority, but that figure comes from 58 respondents, mostly small tech firms, only about three from Cincinnati, and the report itself calls it a sample of convenience. Anthropic's index of its own assistant's use puts Ohio at 0.59 of the national per-person rate. None is a Cincinnati figure.");

s = slide("Content", "Firms and capability");
title(s, "AI job postings are growing from a small base, placed mostly by national firms");
const EMP = {}; csv("job_postings_employers_oct2026.csv").forEach((r) => { (EMP[r.employer] = EMP[r.employer] || {})[r.query.replace(/"/g, "")] = r.postings; });
s.addTable([[hdr("Advertiser"), hdr("\"artificial intelligence\""), hdr("\"data analytics\"")]].concat(
  Object.entries(EMP).map(([e, v]) => [e, v["artificial intelligence"] || "—", v["data analytics"] || "—"])),
  { x: 0.6, y: 1.65, w: 7.2, colW: [3.2, 2.0, 2.0], fontSize: 14, color: HEX.ink, fontFace: "Calibri", border: { type: "solid", pt: 0.75, color: HEX.grid },
    fill: { color: "FFFFFF" }, rowH: 0.5, valign: "middle", margin: 0.08 });
const BPC = csv("bpc_metro_ai_postings.csv").find((r) => r.metro.startsWith("Cincinnati"));
stat(s, 8.2, 1.7, 4.5, "+" + BPC.ai_posting_growth_1yr_pct + "%", "AI-skill postings in the year to Sept 2026, 4th of 50 metros (" + BPC.ai_postings_added + " added; Lightcast via BPC)");
txt(s, "Postings naming AI tools: 7.8 per 100,000 residents aged 18-64, 13th of 20. Consultancies and staffing firms place most AI postings here; that describes who hires for AI work, not whether the region builds it.",
  { x: 8.2, y: 3.75, w: 4.5, h: 2.6, fontSize: 14 });
source(s, "CareerOneStop / National Labor Exchange, 30 Oct 2026, 25 miles (upper bounds: false positives, staffing re-posts); Bipartisan Policy Center dashboard (private data via third party).");
s.addNotes("Three posting measures, never combined. Growth in AI-skill postings was fast, fourth of the 50 largest-posting metros, from a small base. Postings naming AI tools per working-age resident rank 13th of 20. And the employers placing AI and data-analytics postings are mostly national consultancies and staffing firms; GE Aerospace is the one regional employer near the top. Version 1.0 read that as 'buying, not building'. The shift-share restates it: most of the computing-job gap is industry mix.");

s = slide("Content", "Firms and capability");
title(s, "The region trains for AI more than it invents it");
stat(s, 0.6, 1.7, 3.85, "16th", "of 20 on AI patents per resident");
stat(s, 4.73, 1.7, 3.85, "14th", "of 20 on university computing research");
stat(s, 8.86, 1.7, 3.85, "8th", "of 20 on computing and data graduates", HEX.teal);
s.addChart(pres.charts.BAR, [{ name: "Industry mix", labels: ["Computing-job shortfall"], values: [2839] }, { name: "Within industries", labels: ["Computing-job shortfall"], values: [2066] }],
  Object.assign({ x: 0.6, y: 3.75, w: 7.6, h: 2.6, barDir: "bar", barGrouping: "stacked", chartColors: [HEX.copper, HEX.teal], showValue: true, dataLabelPosition: "ctr",
    dataLabelFormatCode: "#,##0", dataLabelColor: "FFFFFF", valAxisLabelFormatCode: "#,##0", showLegend: true, legendPos: "b", barGapWidthPct: 40,
    showTitle: true, title: "4,906 fewer computing jobs than the national rate implies", titleFontSize: 12, titleColor: HEX.ink2 }, AX));
txt(s, "58% of the shortfall comes from which industries are here. Output per worker in exposed sectors grew 2.35% against 5.44% nationally: no sign yet of an AI productivity gain.",
  { x: 8.6, y: 3.9, w: 4.1, h: 2.4, fontSize: 15 });
source(s, "PatentsView; NSF HERD; IPEDS; QCEW shift-share; BEA. Ranks among Cincinnati and its 19 peers.");
s.addNotes("Capability is uneven. The region graduates computing and data students at an above-median rate, 8th of 20, but ranks 16th on AI patents and 14th on university computing research. It has about 4,900 fewer computing jobs than the national rate would imply; 58 percent of that gap is industry mix, the rest lower computing employment within industries. Output per worker in the most exposed sectors has grown more slowly than nationally. Where the region's graduates go to work is the next question worth answering.");

s = slide("Content", "Firms and capability");
title(s, "The public AI community is steady, and smaller than its peers'");
stat(s, 0.6, 1.7, 3.85, "35 of 36", "monthly meetings held by the main community group in three years");
stat(s, 4.73, 1.7, 3.85, "2,000+", "members reported by the organizer (not verified)", HEX.teal);
stat(s, 8.86, 1.7, 3.85, "7.8", "job postings naming AI tools per 100,000 residents aged 18-64 (13th)");
const aw = [["Event listings per resident", 15], ["Builder-network meetings", 10], ["Search interest in AI", 17]];
aw.forEach(([l, r], i) => {
  const y = 3.85 + i * 0.8;
  txt(s, l, { x: 0.6, y, w: 3.6, h: 0.55, fontSize: 15, valign: "middle" });
  for (let k = 1; k <= 20; k++) s.addShape(pres.shapes.OVAL, { x: 4.3 + (k - 1) * 0.31, y: y + 0.13, w: 0.24, h: 0.24, fill: { color: k === r ? HEX.copper : HEX.grid }, line: { color: k === r ? HEX.copper : HEX.grid }, objectName: "rank dot" });
  txt(s, `${r}th of 20`, { x: 10.6, y, w: 2.1, h: 0.55, fontSize: 15, bold: true, color: K.accent1, valign: "middle" });
});
source(s, "Meetup and Luma listings; AI Tinkerers chapter records; Google Trends; job postings. Rank 1 = highest per resident.");
s.addNotes("Awareness and participation are treated as early indicators, not as evidence of economic effects. The region's main group has met almost every month for three years. Compared like for like, the region ranks 15th, 10th and 17th of 20 on three measures of participation. Whether community activity predicts firm adoption is tentative across metros and untested over time.");

// ---------- Section: Daily life ----------
s = slide("Section dark", "Daily life");
title(s, "Daily life");
s.addText("Household electricity, data centers, and access to the tools", { placeholder: "body" });
s.addNotes("Third, the parts of daily life where AI's infrastructure and tools reach households.");

s = slide("Content", "Daily life");
title(s, "Duke Energy Ohio's household price rose twice as fast as Ohio's and the nation's");
s.addChart(pres.charts.LINE, [
  { name: "Duke Energy Ohio", labels: years, values: elec("Duke Energy Ohio") },
  { name: "Duke Energy Kentucky", labels: years, values: elec("Duke Energy Kentucky") },
  { name: "Ohio", labels: years, values: elec("Ohio") },
  { name: "United States", labels: years, values: elec("United States") },
], Object.assign({ x: 0.6, y: 1.55, w: 7.9, h: 4.9, chartColors: [HEX.copper, HEX.teal, HEX.ink2, HEX.grey], lineSize: 2, lineDataSymbol: "circle", lineDataSymbolSize: 6,
  valAxisMinVal: 8, valAxisMaxVal: 18, valAxisLabelFormatCode: "0\"¢\"", showLegend: true, legendPos: "t",
  showTitle: true, title: "Average residential price, full-service customers (cents per kWh)", titleFontSize: 12, titleColor: HEX.ink2 }, AX));
stat(s, 8.9, 1.7, 3.8, "+14.3%", "Duke Energy Ohio, 2023-2025 (Ohio +6.1%, US +7.3%)");
bullets(s, ["Meets the pre-registered rule: beats both by 2+ points", "Not attributed to data centers: capacity prices are set across the PJM grid", "About 60% of Duke Ohio households buy power elsewhere and are not in this line"],
  { x: 8.9, y: 3.7, w: 3.8, h: 2.7, fontSize: 14 });
source(s, "EIA Form 861, 2019-2025, revenue ÷ sales, nominal. Ohio Jan-Aug 2026 all-customer price: +13% on a year earlier (US +7%), EIA-861M.");
s.addNotes("Household electricity is where AI's infrastructure could reach every household. Duke Energy Ohio's full-service residential price rose 14.3 percent from 2023 to 2025, against 6.1 percent for Ohio and 7.3 percent nationally, which meets the rule set in advance. It is up 52 percent since 2019. The study does not attribute this to data centers: capacity prices are set across the whole PJM grid, and the region's own data-center load under contract is small. Whether large-load customers carry their share of grid costs is a question for regulators. Note that about 60 percent of Duke Ohio's residential customers buy their power from another supplier.");

s = slide("Content", "Daily life");
title(s, "Data centers bring investment and tax base, and few permanent jobs");
stat(s, 0.6, 1.7, 3.85, "+401", "data-center industry jobs since ChatGPT: 1,576 in 2022 to 1,977 in 2025 (six counties with published figures)");
stat(s, 4.73, 1.7, 3.85, "250 MW", "data-center load under contract with Duke Energy Ohio from 2028", HEX.teal);
stat(s, 8.86, 1.7, 3.85, "120", "jobs promised for the 250 MW Trenton campus by 2035 (0.48 per MW)");
bullets(s, ["A further 1,080 MW has been submitted to the grid operator but is not under contract",
  "Trenton granted a 75% property-tax abatement for 15 years; Ohio paused new sales-tax exemptions in May 2026; Warren County imposed a moratorium",
  "The roles named are facility managers, electricians and network technicians, not AI jobs"], { x: 0.6, y: 3.9, w: 12.1, h: 2.5, fontSize: 18, paraSpaceAfter: 14 });
source(s, "QCEW (NAICS 518210); Duke Energy Ohio filing to PJM, 29 Sept 2026; Prologis and City of Trenton agreements.");
s.addNotes("Data centers host AI, but locally they are an investment story, not a jobs story. Data-center industry employment rose by 401 in the counties with published data. The firm capacity number is 250 megawatts under contract, and the one public job commitment is 120 jobs for 250 megawatts. Public money has gone in through abatements and tax exemptions, and local resistance has followed.");

s = slide("Content", "Daily life");
title(s, "Data-center policy is unsettled at every level (as of 30 November 2026)");
const lvl = [["State", HEX.copper, ["New sales-tax exemptions frozen since May 2026", "House Bill 646 passed the House 93-0; the Senate version stalled in June over the exemption; no vote by 30 Nov", "SB 374 would end new awards from 1 Oct 2027"]],
  ["Governor-elect", HEX.teal, ["Amy Acton, from January 2027: a \"conditional moratorium\"", "Pay own power and water, no rate rises, union labor, brownfields, no NDAs, clawbacks", "Pledged a top-to-bottom review of JobsOhio"]],
  ["Local", HEX.copper, ["Trenton voters capped new data centers at 25 MW (79.7% yes, 3 Nov)", "At least 14 Ohio communities approved limits that day", "Warren County moratorium; Cincinnati zoning control to Feb 2027"]]];
lvl.forEach(([h, c, items], i) => {
  const x = 0.6 + i * 4.1;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.6, w: 3.85, h: 3.6, fill: { color: K.background2 }, line: { color: K.background2 }, rectRadius: 0.08, objectName: h + " card" });
  s.addShape(pres.shapes.OVAL, { x: x + 0.25, y: 1.82, w: 0.32, h: 0.32, fill: { color: c }, line: { color: c }, objectName: h + " marker" });
  txt(s, h, { x: x + 0.7, y: 1.78, w: 3.0, h: 0.42, fontSize: 18, bold: true, color: K.text2, fontFace: "Cambria", valign: "middle" });
  bullets(s, items, { x: x + 0.25, y: 2.4, w: 3.4, h: 2.75, fontSize: 13, paraSpaceAfter: 5 });
});
txt(s, "Nationally, 51% say new data centers are bad for the country and 63% would oppose one in their community (The Economist/YouGov, 28-31 Aug 2026).", { x: 0.6, y: 5.4, w: 12.1, h: 0.8, fontSize: 15, bold: true, color: K.text2 });
source(s, "Statehouse News Bureau, 23 Nov 2026; Signal Ohio, 28 Jul 2026; Acton campaign; Spectrum News, 4 Nov 2026; YouGov (commissioned polling).");
s.addNotes("As of 30 November: the state froze new data-center sales-tax exemptions in May; the main bill stalled in June over that exemption, and lame-duck talks had produced no vote. The governor-elect campaigned on a conditional moratorium tied to costs, union labor, siting and transparency, and on reviewing JobsOhio; several conditions need the legislature. Locally, Trenton voted to cap new data centers at 25 megawatts; whether that binds the Prologis campus already under way is unresolved. National opinion has turned against new data centers. For this region the firm numbers remain 250 megawatts and 120 promised jobs.");

s = slide("Content", "Daily life");
title(s, "Access to the tools is typical of peer metros, but uneven inside the region");
s.addChart(pres.charts.BAR, [{ name: "Households without broadband", labels: C.map((r) => r.c), values: C.map((r) => r.v) }],
  Object.assign({ x: 0.6, y: 1.5, w: 7.6, h: 5.0, barDir: "bar", chartColors: [HEX.copper], showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: "0\"%\"",
    valAxisLabelFormatCode: "0\"%\"", valAxisMinVal: 0, valAxisMaxVal: 22, showLegend: false, barGapWidthPct: 35, catAxisLabelFontSize: 11, catAxisOrientation: "maxMin",
    showTitle: true, title: "Households without a broadband subscription, by county", titleFontSize: 12, titleColor: HEX.ink2 }, AX));
stat(s, 8.7, 1.7, 4.0, (100 * n(cinM.broadband)).toFixed(1) + "%", "of the metro's households have broadband: 8th of 20 (4th to 13th allowing for survey error), inside the peers' normal range", HEX.teal);
bullets(s, ["Also normal on homes with no internet (4.7%) and no computer (3.1%)", "Rural edge counties trail the suburbs by up to 14 points", "About one home in ten has no computer in Brown, Franklin and Pendleton"],
  { x: 8.7, y: 3.7, w: 4.0, h: 2.6, fontSize: 15 });
source(s, "ACS 1-year 2025 (metros) and 5-year 2020-2024 (counties), tables B28001 and B28002.");
s.addNotes("Using AI tools needs a computer and a connection. Against its peers the region is in the normal range on all three measures, so by the rule set in advance there is no metro-level access gap. Inside the region the gap is wider: Warren and Boone counties are near 95 percent broadband, the rural edge near 81 to 84 percent. The gap to close is the rural edge.");

// ---------- Section: Institutions ----------
s = slide("Section dark", "Institutions");
title(s, "Institutions");
s.addText("Schools, local government, courts and hospitals", { placeholder: "body" });
s.addNotes("Fourth, institutions: whether the bodies that serve residents have rules for AI, and where AI already reaches patients.");

s = slide("Content", "Institutions");
title(s, "Schools moved fastest: Ohio required every district to adopt an AI policy");
const codes = [["Policy, text seen", (r) => r.code === "policy found" && r.established_by === "policy text seen", HEX.copper],
  ["Policy, reported", (r) => r.code === "policy found" && r.established_by !== "policy text seen", "E9A06F"],
  ["Guidance only", (r) => r.code === "guidance only", HEX.teal], ["None found", (r) => r.code === "none found", HEX.grey]];
s.addChart(pres.charts.BAR, codes.map(([nm, f]) => ({ name: nm, labels: ["Ohio (16 districts)", "Kentucky (3 districts)"], values: [sc("OH", f), sc("KY", f)] })),
  Object.assign({ x: 0.6, y: 1.55, w: 7.6, h: 3.6, barDir: "bar", barGrouping: "stacked", chartColors: codes.map((c) => c[2]), showValue: true, dataLabelPosition: "ctr",
    dataLabelColor: HEX.ink, dataLabelFormatCode: "0;;", showLegend: true, legendPos: "b", barGapWidthPct: 45, valAxisMaxVal: 16, catAxisOrientation: "maxMin",
    showTitle: true, title: "Regular districts with 5,000+ students, by AI policy status (Nov 2026)", titleFontSize: 12, titleColor: HEX.ink2 }, AX));
bullets(s, ["Text seen: Cincinnati Public Schools (Sept 2024), Lakota, Sycamore, Milford", "Reported: Hamilton City, Forest Hills, Princeton City, Lebanon", "None found: Fairfield City, Northwest, West Clermont, Springboro, Middletown, Little Miami"],
  { x: 0.6, y: 5.25, w: 7.6, h: 1.2, fontSize: 13, paraSpaceAfter: 3 });
stat(s, 8.7, 1.7, 4.0, "60%", "of students in the large Ohio districts attend one with a policy on the record");
txt(s, "\"None found\" after the deadline most likely means adopted but not published where a search finds it. It is still a gap: parents cannot read the rules. Kentucky requires no policy.", { x: 8.7, y: 3.75, w: 4.0, h: 2.6, fontSize: 15 });
source(s, "Federal district directory 2023; district policy manuals; Cincinnati Enquirer, 29 Jan 2026; meeting records. Two searches per district.");
s.addNotes("Ohio law required every public district to adopt an AI policy by 1 July 2026. Of the 16 large Ohio districts in the region, 8 have a policy on the record: for 4 the policy text was read, for 4 it comes from a news or meeting report. Two have guidance only. For six, nothing was found after the deadline. That most likely means a policy adopted but not posted where a search finds it, but parents still cannot read the rules. Cincinnati Public Schools wrote its own policy in 2024; most others adopted a model from a policy service. The three large Northern Kentucky districts have no policy found; Kentucky does not require one.");

s = slide("Content", "Institutions");
title(s, "Local governments budget for AI but have no published rules for staff; the courts moved first");
s.addTable([
  [{ text: "Body", options: { bold: true, color: "FFFFFF", fill: { color: HEX.river } } }, { text: "Staff AI policy", options: { bold: true, color: "FFFFFF", fill: { color: HEX.river } } },
   { text: "On the record", options: { bold: true, color: "FFFFFF", fill: { color: HEX.river } } }],
  ["City of Cincinnati", "None found", "$50,000 AI line and $300,000 capital for AI-assisted plans review; a task force asked for $200,000 for pilots"],
  ["Hamilton County", "None found", "911 plan to answer non-emergency calls with AI on hold after the call-takers' union objected"],
  ["Butler, Warren, Clermont, Boone, Kenton, Campbell", "None found", "Nothing found on AI"],
  ["Hamilton County Court of Common Pleas", { text: "Court rule", options: { bold: true, color: HEX.copper } }, "Local Rule 49: AI help in any filing must be disclosed and certified; sanctions for breach"],
], { x: 0.6, y: 1.65, w: 12.1, colW: [3.4, 1.9, 6.8], fontSize: 14, color: HEX.ink, fontFace: "Calibri", border: { type: "solid", pt: 0.75, color: HEX.grid },
  fill: { color: "FFFFFF" }, rowH: [0.5, 0.85, 0.85, 0.6, 0.85], valign: "middle", margin: 0.08 });
txt(s, "Outside the sample: Covington adopted an AI governance policy (Oct 2025); the Clermont County Municipal Court, Hamilton County Juvenile Court and a Campbell County family court have AI rules for filings.",
  { x: 0.6, y: 5.55, w: 12.1, h: 0.8, fontSize: 14, color: K.accent5 });
source(s, "City budgets FY2026-27 and FY2027; county and court sites; two web searches per body, 19 Nov 2026.");
s.addNotes("For the City of Cincinnati and the seven largest counties, no published policy on how staff may use AI was found. The City does budget for AI: 50,000 dollars in one line and 300,000 dollars of capital for AI-assisted plans review. Hamilton County's 911 centre put a plan to answer non-emergency calls with AI on hold after the union objected, the kind of decision that goes better with rules set in advance. The county's main trial court has a rule: anyone filing must disclose and certify AI help. Covington across the river has a full AI governance policy and is a local model.");

s = slide("Content", "Institutions");
title(s, "Three of the six large hospital systems use AI with patients on their own record");
const hosp = [["Bon Secours Mercy Health", "AI drafting of visit notes, physicians then nurses; an AI assistant for orthopedic patients", "In use", HEX.copper],
  ["The Christ Hospital", "AI lung-nodule detection in the health record; nodules tracked rose sixfold", "In use", HEX.copper],
  ["TriHealth", "Virtual nursing and AI cancer detection in hospital rooms; lung-nodule AI under study", "In use", HEX.copper],
  ["Cincinnati Children's", "AI research on heart tests, anxiety screening and imaging", "Research", HEX.teal],
  ["UC Health", "Press reports of AI in diagnosis; tool not named", "Not qualifying", HEX.grey],
  ["St. Elizabeth Healthcare", "Press reports of AI in diagnosis; tool not named", "Not qualifying", HEX.grey]];
hosp.forEach(([h, d, st, c], i) => {
  const x = 0.6 + (i % 3) * 4.1, y = 1.65 + Math.floor(i / 3) * 2.4;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 3.85, h: 2.2, fill: { color: K.background2 }, line: { color: K.background2 }, rectRadius: 0.08, objectName: h + " card" });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: x + 0.25, y: y + 0.22, w: 1.55, h: 0.36, fill: { color: c }, line: { color: c }, rectRadius: 0.1, objectName: h + " stage" });
  txt(s, st, { x: x + 0.25, y: y + 0.22, w: 1.55, h: 0.36, fontSize: 12, bold: true, color: c === HEX.grey ? HEX.ink : "FFFFFF", align: "center", valign: "middle" });
  txt(s, h, { x: x + 0.25, y: y + 0.7, w: 3.4, h: 0.4, fontSize: 16, bold: true, color: K.text2, fontFace: "Cambria" });
  txt(s, d, { x: x + 0.25, y: y + 1.12, w: 3.4, h: 1.0, fontSize: 13 });
});
source(s, "System announcements and named-executive interviews only (Becker's Hospital Review, WKRC, mercy.com, trihealth.com). None says how patients are told.");
s.addNotes("Only a system's own record or a named executive counts. On that rule, Bon Secours Mercy Health, The Christ Hospital and TriHealth use AI with patients today, mostly in writing up visits and reading scans, plus a patient assistant at Mercy. Cincinnati Children's reports AI research. For UC Health and St. Elizabeth, press reports mention AI in diagnosis without naming a tool, which does not qualify. None of the records says how patients are told or asked.");

s = slide("Content", "Institutions");
title(s, "The region's own organizations act on AI but do not measure its effects");
s.addTable([[hdr("Organization"), hdr("What exists"), hdr("What it measures")],
  ["Cincinnati Regional Chamber", "State of the Region 2026, the flagship report", "No mention of AI, automation, reskilling or upskilling"],
  ["REDI Cincinnati", "40-metro benchmark: \"only 3 percent\" in computer and math jobs (2022)", "Agrees with federal data: 2.94% (May 2025)"],
  ["Cincinnati AI Catalyst", "AI Blueprint for the region: 12 elements, six action teams", "No measured values found"],
  ["RUDI", "Greater Cincinnati AI Readiness Index, announced", "No results found; only a preview with sample data"],
  ["JobsOhio and ETA", "AI Ready Ohio: 2,000+ started or completed statewide; 1,500 certified in 2026", "Training delivered; no Cincinnati count; not its effect on jobs"],
], { x: 0.6, y: 1.6, w: 12.1, colW: [2.9, 5.0, 4.2], fontSize: 13, color: HEX.ink, fontFace: "Calibri", border: { type: "solid", pt: 0.75, color: HEX.grid },
  fill: { color: "FFFFFF" }, rowH: 0.72, valign: "middle", margin: 0.08 });
source(s, "Organizations' own publications; JobsOhio, 10 Sept 2026. Searches for RUDI and Catalyst results, 11 Dec 2026: \"none found\" is not \"none exists\".");
s.addNotes("Version 1.0's local-institutions finding, re-checked. The region convenes, trains and plans around AI. What none of its organizations publishes is a measure of what AI is doing to regional jobs. The Chamber's flagship report does not mention AI; REDI's computing-share benchmark agrees with federal data; the Catalyst's blueprint and RUDI's index publish no measured values. AI Ready Ohio reports statewide training counts only. Version 1.0's figure of about 1,209 Cincinnati certificates cannot be reconciled with the program's statewide count and is withdrawn.");

// ---------- Close ----------
s = slide("Content", "Close");
title(s, "What can and cannot be attributed to AI");
const att = [["AI reduced entry-level hiring in exposed industries here", "Not detected", HEX.grey], ["Young workers' hiring fell here", "Supported", HEX.copper],
  ["AI caused job losses here", "No named employer", HEX.grey], ["Most exposed workers are the better-educated and better-paid", "Supported", HEX.copper],
  ["AI agents are doing work at large employers", "Not supported", HEX.grey], ["Household electricity prices rose faster here", "Supported", HEX.copper],
  ["Data centers caused that rise", "Not tested", HEX.grey], ["Data centers create many permanent jobs", "Not supported", HEX.grey],
  ["Hospitals use AI with patients", "3 of 6 systems", HEX.copper], ["General governments govern staff AI use", "Not on the record", HEX.grey]];
att.forEach(([c, v, col], i) => {
  const x = 0.6 + (i % 2) * 6.15, y = 1.65 + Math.floor(i / 2) * 0.95;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 5.95, h: 0.8, fill: { color: K.background2 }, line: { color: K.background2 }, rectRadius: 0.06, objectName: "claim" });
  txt(s, c, { x: x + 0.2, y, w: 3.85, h: 0.8, fontSize: 14, valign: "middle" });
  txt(s, v, { x: x + 4.1, y, w: 1.75, h: 0.8, fontSize: 14, bold: true, color: col === HEX.grey ? HEX.ink2 : HEX.copper, valign: "middle" });
});
s.addNotes("This slide separates what the evidence supports from what it does not. Most importantly: no test here attributes job losses to AI, and the electricity rise is measured but not attributed. What is supported is that young people's hiring has fallen, that the most exposed workers are the better-off, that prices rose faster than comparators, and that half the large hospital systems use AI with patients.");

// ---------- Section: Outlook (interpretation, separate from findings) ----------
s = slide("Section dark", "Outlook");
title(s, "Outlook");
s.addText("Interpretation, kept separate from the findings: five lenses, the skeptics, and what to watch", { placeholder: "body" });
s.addNotes("Everything up to here is finding. What follows is interpretation, and it is labeled so.");

s = slide("Content", "Outlook");
title(s, "Four lenses, tested against the region's evidence");
const lens = [["Comparative advantage", HEX.copper, "People keep good jobs where AI is limited (compute, energy); 2025–26 data: AI replaces tasks, not jobs; bans on data centers would hurt growth", "Advantage here is in-person work at scale; exposed work sits in a few headquarters; local benefit runs through a tax base that abatements reduce"],
  ["The capacity to build", HEX.teal, "Growth is limited by the ability to build energy, housing and public capacity", "Cautious: 250 MW vs 3,150+ around Columbus, frozen exemptions, moratoria, a voter cap"],
  ["AI and workers", HEX.copper, "AI likelier takes some jobs, not most: \"the possibility we're least prepared for\"; early signs among young workers, national data unsettled", "Risk here is concentrated losses (HQ roles, entry jobs) with no local plan; no staff AI rules in general governments"],
  ["The exponential gap", HEX.teal, "Technology improves faster than institutions adapt: \"AI's harms move at machine speed, its gains at the pace of institutions\" (Dec 2026)", "Firms named AI fast (1 to 9 annual reports); schools moved only when required; city budgets without rules"]];
lens.forEach(([h, c, arg, here], i) => {
  const x = 0.6 + (i % 2) * 6.15, y = 1.55 + Math.floor(i / 2) * 2.55;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 5.95, h: 2.35, fill: { color: K.background2 }, line: { color: K.background2 }, rectRadius: 0.08, objectName: h + " card" });
  s.addShape(pres.shapes.OVAL, { x: x + 0.22, y: y + 0.22, w: 0.3, h: 0.3, fill: { color: c }, line: { color: c }, objectName: h + " marker" });
  txt(s, h, { x: x + 0.65, y: y + 0.15, w: 5.1, h: 0.45, fontSize: 15, bold: true, color: K.text2, fontFace: "Cambria", valign: "middle" });
  txt(s, arg, { x: x + 0.25, y: y + 0.68, w: 5.5, h: 0.75, fontSize: 12.5 });
  txt(s, "Here: " + here, { x: x + 0.25, y: y + 1.45, w: 5.5, h: 0.8, fontSize: 12.5, bold: true, color: K.accent5 });
});
source(s, "Commentary, 2021 to December 2026; writers credited in the report's Sources (section 13).");
s.addNotes("Each lens is used as a question the evidence answers. Comparative advantage: humans keep good jobs only if something limits AI; the 2025–26 data read so far show AI replacing tasks more than jobs, and bans on data centers would hurt growth. Here, the region's advantage is in-person work at scale, and its exposed work is concentrated in a few headquarters. The capacity to build: can the region build? Its record is cautious. AI and workers: the likely future is partial displacement, the case institutions are least prepared for, with early signs among young workers; here, no general government has rules for its own AI use. The exponential gap: harms arrive fast and gains slowly; here, firms named AI in their reports quickly while public bodies moved only when required. The skeptics: Acemoglu's modest-gains view fits the output data so far, and Autor's question, whether AI extends expertise or replaces it, is the one to ask of each deployment.");

s = slide("Content", "Outlook");
title(s, "A fifth lens: recursive self-improvement");
[["The argument", HEX.copper, ["AI has begun to speed up its own research; strong enough feedback means an intelligence explosion", "Anthropic's capability index: about 15 points a year before October 2025, 32 a year since", "Index past 300 by end-2028 in 69% of the main grid's 216 cases; 254 on the 2026 pace", "Authors: \"acceleration is a choice\"; the data cannot yet tell an explosion from a one-time step up"]],
 ["The counter-view", HEX.teal, ["Research spending rose more than fivefold (Jan-Sep 2025 to Jan-Sep 2026); technical staff about threefold (before vs after Oct 2025)", "The speedup fits more inputs and a one-time gain; ideas still get harder to find", "\"We do not yet see convincing evidence that AI is supplying its own research input\"", "A sudden burst is not ruled out"]]].forEach(([h, c, items], i) => {
  const x = 0.6 + i * 6.15;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.55, w: 5.95, h: 3.95, fill: { color: K.background2 }, line: { color: c, width: 2 }, rectRadius: 0.08, objectName: h + " card" });
  txt(s, h, { x: x + 0.3, y: 1.7, w: 5.3, h: 0.5, fontSize: 18, bold: true, color: c, fontFace: "Cambria" });
  bullets(s, items, { x: x + 0.3, y: 2.25, w: 5.4, h: 3.15, fontSize: 13, paraSpaceAfter: 6 });
});
txt(s, "Here: the lens changes the time frame, not the evidence. If it holds, a region ranked in the lower half on AI patents and research adopts that progress rather than shaping it. This study's data test neither reading.", { x: 0.6, y: 5.65, w: 12.1, h: 0.75, fontSize: 12.5, bold: true, color: K.accent5 });
source(s, "Anthropic Institute working paper 2026-04 (10 Dec 2026); counter-view 13 Nov 2026; credited in Sources (section 13). Anthropic makes Claude, used to prepare this study.");
s.addNotes("Recursive self-improvement is the argument that AI speeds up its own research. A December 2026 working paper from Anthropic's research institute finds the capability index's pace more than doubled after October 2025 and puts it past 300 by the end of 2028 in 69 percent of its main grid's cases, while saying the data cannot yet tell an explosion from a one-time step up and that pacing is a choice. Two economists fitted the same index to the company's spending and staff and found the speedup fits more inputs, not AI supplying its own research. This is an argument about the path ahead, not a finding of the study.");

s = slide("Content", "Outlook");
title(s, "Bull case and bear case: the same evidence, read two ways");
[["Bull case", HEX.teal, ["No detectable narrowing of the entry door; at the favorable end of peers on three of four measures", "Exposure average; job growth at the national rate", "Assistants at scale with no AI-attributed job cuts", "8th of 20 on computing graduates; a regular civic AI community", "Schools moved quickly; three hospital systems use AI in care"]],
 ["Bear case", HEX.copper, ["Later, not better: AI events, postings, patents and research rank in the lower half", "The test cannot rule out an effect as large as the national one; the headcount version leans negative", "Young people's hiring is already falling", "Output per worker in exposed sectors growing slowly", "Rising household power prices, voter caps, no staff AI rules"]]].forEach(([h, c, items], i) => {
  const x = 0.6 + i * 6.15;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.6, w: 5.95, h: 4.75, fill: { color: K.background2 }, line: { color: c, width: 2 }, rectRadius: 0.08, objectName: h + " card" });
  txt(s, h, { x: x + 0.3, y: 1.8, w: 5.3, h: 0.5, fontSize: 22, bold: true, color: c, fontFace: "Cambria" });
  bullets(s, items, { x: x + 0.3, y: 2.5, w: 5.4, h: 3.7, fontSize: 15, paraSpaceAfter: 8 });
});
source(s, "Interpretation of the findings in this deck. Marketplace (6 Jul 2026) reports no real evidence yet of AI eliminating entry-level jobs en masse.");
s.addNotes("The bull case: Greater Cincinnati shows, so far, no entry-door narrowing that the test can detect, at the favorable end of its peers on three of four measures, with average exposure, ordinary growth, wide assistant use and no AI-attributed cuts. The bear case: the region may show no effect because it is adopting later, not better; its AI activity, postings, patents and research rank in the lower half; the test is too imprecise to rule out an effect as large as the national one; young people's hiring is already falling. Marketplace's national reporting matches the evidence more than the alarm: no real evidence yet of mass entry-level elimination, alongside warnings that the training model for young workers could break. The leading indicators on the next slide say which case is unfolding.");

s = slide("Content", "Outlook");
title(s, "Leading indicators: what would show which case is happening");
s.addTable([[hdr("Indicator"), hdr("Bear signal"), hdr("Bull signal"), hdr("Next data")],
  ["Hiring test (Census QWI)", "Below the chance range (about -0.11) on two measures", "Stays inside the chance range", "Each quarter"],
  ["Young workers' hires, all industries", "Keeps falling", "Recovers toward 2018-19", "Each quarter"],
  ["Business AI use, Ohio (Census)", "Falls further behind the nation", "Closes the 1.5-point gap", "Biweekly"],
  ["Agents in production", "Still one case in a year", "Three or more large employers", "Annual reports, early 2027"],
  ["Duke Energy Ohio household price", "Keeps outpacing Ohio's", "No faster than Ohio's", "EIA, monthly"],
  ["Ohio data-center law; new administration", "Exemptions restored without conditions", "Cost and job conditions with predictable rules", "Dec 2026; Jan 2027 on"],
  ["Staff AI policies, City and counties", "Still none a year on", "City and Hamilton County publish one", "Mid-2027"],
], { x: 0.6, y: 1.55, w: 12.1, colW: [3.6, 3.0, 3.2, 2.3], fontSize: 13, color: HEX.ink, fontFace: "Calibri", border: { type: "solid", pt: 0.75, color: HEX.grid },
  fill: { color: "FFFFFF" }, rowH: 0.6, valign: "middle", margin: 0.08 });
source(s, "MONITORING.md describes how to update each indicator.");
s.addNotes("These are the indicators to watch, each with a signal for each case and the date the next data arrive. The most important is the quarterly hiring test: if Cincinnati's result falls below the chance range, about minus 0.11, on two measures, the bear case is arriving.");

s = slide("Closing dark", "Close");
title(s, "What follows for the region");
s.addText([
  { text: "Workforce: aim at young people's hiring in general, not only \"AI-exposed\" jobs", options: { bullet: true, breakLine: true } },
  { text: "City and counties: publish a staff AI policy before the budget lines grow", options: { bullet: true, breakLine: true } },
  { text: "School districts: post the adopted policy where parents can find it", options: { bullet: true, breakLine: true } },
  { text: "Hospitals: say how patients are told when AI listens to a visit or reads a scan", options: { bullet: true, breakLine: true } },
  { text: "Regulators: test whether large-load customers carry their share of grid costs", options: { bullet: true, breakLine: true } },
  { text: "Digital access: close the gap on the rural edge", options: { bullet: true } },
], { placeholder: "body", fontSize: 20, paraSpaceAfter: 14 });
s.addNotes("These are the author's judgments, separate from the findings. The common thread: the evidence for AI's local effects is thin where nobody publishes. Employers, governments, districts and hospitals that publish what they deploy, and what it does, would give the region the evidence it now lacks.");

s = slide("Content", "Close");
title(s, "How the study was done");
bullets(s, ["Geography: the 15-county Cincinnati metro (CBSA 17140); peers: the Chamber's 19 peer metros",
  "Every test registered before its data were seen; later changes logged with dates, including one correction",
  "Data: Census QWI, ACS 2024 microdata and 2025 tables, EIA 861, QCEW, BEA, IPEDS, HERD, PatentsView, BTOS, SEC filings, utility filings",
  "Registers of employers, schools, governments and hospitals: only an organization's own record or a named executive counts; \"none found\" is never \"none exists\"",
  "Every figure reproduced by scripts and three test suites (58 checks) in the repository",
  "Not measured: public attitudes, misinformation, fraud, privacy, mental health"], { x: 0.6, y: 1.7, w: 7.6, h: 4.7, fontSize: 16, paraSpaceAfter: 10 });
stat(s, 8.7, 1.7, 4.0, "20", "metros compared: Greater Cincinnati and its 19 peers");
stat(s, 8.7, 3.6, 4.0, "34", "schools, governments and hospital systems coded from their own records", HEX.teal);
txt(s, "58 checks reproduce every published figure from the data files.", { x: 8.7, y: 5.6, w: 4.0, h: 0.8, fontSize: 15, bold: true, color: K.text2 });
s.addNotes("Methods in one slide. The full report, the pre-registrations with their amendments, all data files with source links, and the tests are in the repository.");

// Without the external theme helper (PPTX_SKILL), write THEME's colour scheme and fonts into the
// file's theme XML directly, so scheme colours (K.*) render in the study's palette, not Office's.
async function applyThemeFallback(file, theme) {
  const JSZip = require("jszip");
  const zip = await JSZip.loadAsync(fs.readFileSync(file));
  const order = ["dk1", "lt1", "dk2", "lt2", "accent1", "accent2", "accent3", "accent4", "accent5", "accent6", "hlink", "folHlink"];
  const scheme = `<a:clrScheme name="${theme.name}">` + order.map((k) => `<a:${k}><a:srgbClr val="${theme.colors[k]}"/></a:${k}>`).join("") + "</a:clrScheme>";
  for (const name of Object.keys(zip.files).filter((f) => /^ppt\/theme\/theme\d+\.xml$/.test(f))) {
    let x = await zip.file(name).async("string");
    x = x.replace(/<a:clrScheme[\s\S]*?<\/a:clrScheme>/, scheme)
      .replace(/(<a:majorFont>\s*<a:latin typeface=")[^"]*/, "$1" + theme.headFontFace)
      .replace(/(<a:minorFont>\s*<a:latin typeface=")[^"]*/, "$1" + theme.bodyFontFace);
    zip.file(name, x);
  }
  fs.writeFileSync(file, await zip.generateAsync({ type: "nodebuffer", compression: "DEFLATE" }));
}

(async () => {
  await pres.writeFile({ fileName: OUT });
  if (APPLY) await APPLY(OUT, THEME); else await applyThemeFallback(OUT, THEME);
  console.log("wrote", OUT);
})();
