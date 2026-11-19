// Build the version 3.0 presentation: output/AI_and_Greater_Cincinnati_3.0.pptx
// Native PowerPoint charts read from data/*.csv; speaker notes on every slide.
// Run: NODE_PATH=<folder holding node_modules with pptxgenjs> node scripts/make_deck_3_0.js
const fs = require("fs");
const path = require("path");
const pptxgen = require("pptxgenjs");
const ROOT = path.join(__dirname, "..");
const OUT = path.join(ROOT, "output", "AI_and_Greater_Cincinnati_3.0.pptx");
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
s.addText("Keti Bakiri  ·  Draft work  ·  November 2026\nThe 15-county metro compared with the region's 19 peer metros", { placeholder: "body" });
s.addNotes("This study asks how AI is affecting Greater Cincinnati: not just jobs, but firms, the region's capacity to build AI, household costs, digital access, schools, local government and hospitals. Every test was written down before its data were downloaded, and every number in this deck is reproduced by scripts and tests in the repository. Comparisons are with the 19 metros the Cincinnati Regional Chamber uses as its peers.");

// ---------- 2. The answer in one slide ----------
s = slide("Content", "Opening");
title(s, "AI is arriving in Greater Cincinnati through institutions and bills faster than through jobs");
const cols = [
  ["Work", HEX.copper, ["No sign that AI narrowed the entry door to exposed jobs here", "Young people's hiring fell everywhere, not only where AI is", "Exposed jobs are held mostly by women, graduates and the best-paid"]],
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
s.addNotes("The one-sentence answer: so far AI shows up in Greater Cincinnati less in who gets hired than in what institutions decide and what households pay. On work, the test designed to catch AI reducing entry-level hiring finds nothing here, though hiring of young people did fall across the board. On firms, assistants are common and agents mostly announced. In daily life, household electricity prices in Duke Energy Ohio's territory rose twice as fast as the state's, without this study attributing that to data centers. Institutions are moving unevenly: schools because Ohio required it, courts on their own, general governments not yet on the record.");

// ---------- Section: Work ----------
s = slide("Section dark", "Work");
title(s, "Work");
s.addText("Hiring, the entry door, and who holds the jobs AI can do", { placeholder: "body" });
s.addNotes("First, work: the hiring test, what happened to young workers, and who holds the most exposed jobs.");

s = slide("Content", "Work");
title(s, "The entry door to AI-exposed work has not narrowed here; in most peer metros it has");
const H1 = csv("h1_ddd.csv").filter((r) => r.outcome === "HirN" && r.young === "A03" && r.grouping === "tercile");
const meas = [["lm_aioe", "Language-model exposure"], ["eloundou", "GPT exposure"], ["aei", "Observed AI use"], ["ms", "AI applicability"]];
const med = (v) => { v = v.slice().sort((a, b) => a - b); const k = v.length; return k % 2 ? v[(k - 1) / 2] : (v[k / 2 - 1] + v[k / 2]) / 2; };
const cinD = meas.map(([m]) => +n(H1.find((r) => r.cbsa === "17140" && r.measure === m).ddd).toFixed(3));
const peerD = meas.map(([m]) => +med(H1.filter((r) => r.p1 === "True" && r.measure === m).map((r) => n(r.ddd))).toFixed(3));
s.addChart(pres.charts.BAR, [{ name: "Greater Cincinnati", labels: meas.map((x) => x[1]), values: cinD }, { name: "Median of 19 peers", labels: meas.map((x) => x[1]), values: peerD }],
  Object.assign({ x: 0.6, y: 1.6, w: 7.9, h: 4.8, barDir: "col", barGrouping: "clustered", chartColors: [HEX.copper, HEX.grey], showValue: true, dataLabelPosition: "outEnd",
    dataLabelFormatCode: "+0.00;-0.00;0.00", valAxisLabelFormatCode: "0.00", showLegend: true, legendPos: "t", valAxisMinVal: -0.2, valAxisMaxVal: 0.1, barGapWidthPct: 60,
    showTitle: true, title: "Change in young workers' share of hires, exposed vs less-exposed industries (log points)", titleFontSize: 12, titleColor: HEX.ink2 }, AX));
txt(s, "How the test works", { x: 8.9, y: 1.7, w: 3.8, h: 0.4, fontSize: 18, bold: true, color: K.text2, fontFace: "Cambria" });
bullets(s, ["Hires aged 22-24 against 35-54", "Most exposed third of industries against least exposed", "2018-19 against 2023-25, on four exposure measures",
  "Every Cincinnati value is inside the range chance alone produces"], { x: 8.9, y: 2.25, w: 3.8, h: 3.8, fontSize: 15 });
source(s, "Census Quarterly Workforce Indicators; triple difference with a permutation test. Peers: the Chamber's 19 peer metros.");
s.addNotes("This is the test designed to catch the effect national research warns about: AI first showing up as fewer openings for young people in the jobs it can do. In Greater Cincinnati the change is close to zero on all four ways of measuring exposure, and inside what chance alone produces. In the typical peer metro it is negative on all four. So AI may be narrowing the entry door elsewhere; there is no sign of it here. This is the most direct labor-market test in the study.");

s = slide("Content", "Work");
title(s, "Young people's hiring fell anyway, about as much where AI exposure is low");
s.addChart(pres.charts.BAR, [{ name: "Change in hires aged 22-24, 2018-19 to 2023-25", labels: ["Most exposed third", "Middle third", "Least exposed third"], values: [-9, -16, -11] }],
  Object.assign({ x: 0.6, y: 1.6, w: 7.4, h: 4.8, barDir: "col", chartColors: [HEX.copper], showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: "0\"%\"",
    valAxisLabelFormatCode: "0\"%\"", valAxisMinVal: -20, valAxisMaxVal: 0, showLegend: false, barGapWidthPct: 70,
    showTitle: true, title: "Change in new hires aged 22-24, by industries' AI exposure", titleFontSize: 12, titleColor: HEX.ink2 }, AX));
stat(s, 8.6, 1.8, 4.1, "-9% to -16%", "Fall in hires of 22-to-24-year-olds in every group of industries");
txt(s, "The fall is real. Because it is as large where AI can do little of the work, it points to the general hiring slowdown, not to AI.", { x: 8.6, y: 3.9, w: 4.1, h: 2.2, fontSize: 16 });
source(s, "Census Quarterly Workforce Indicators, Greater Cincinnati (CBSA 17140).");
s.addNotes("Young people's hiring did fall: 9 percent in the most exposed industries, 16 percent in the middle third and 11 percent in the least exposed. That is the point: the fall is not concentrated where AI is. For workforce programs, the problem to solve is young people's hiring in general.");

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
stat(s, 8.86, 1.7, 3.85, "7.8", "job postings naming AI tools per 100,000 residents (13th)");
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
stat(s, 0.6, 1.7, 3.85, "+401", "data-center industry jobs, 2022-2025 (six counties with published figures)");
stat(s, 4.73, 1.7, 3.85, "250 MW", "data-center load under contract with Duke Energy Ohio from 2028", HEX.teal);
stat(s, 8.86, 1.7, 3.85, "120", "jobs promised for the 250 MW Trenton campus by 2035 (0.48 per MW)");
bullets(s, ["A further 1,080 MW has been submitted to the grid operator but is not under contract",
  "Trenton granted a 75% property-tax abatement for 15 years; Ohio paused new sales-tax exemptions in May 2026; Warren County imposed a moratorium",
  "The roles named are facility managers, electricians and network technicians, not AI jobs"], { x: 0.6, y: 3.9, w: 12.1, h: 2.5, fontSize: 18, paraSpaceAfter: 14 });
source(s, "QCEW (NAICS 518210); Duke Energy Ohio filing to PJM, 29 Sept 2026; Prologis and City of Trenton agreements.");
s.addNotes("Data centers host AI, but locally they are an investment story, not a jobs story. Data-center industry employment rose by 401 in the counties with published data. The firm capacity number is 250 megawatts under contract, and the one public job commitment is 120 jobs for 250 megawatts. Public money has gone in through abatements and tax exemptions, and local resistance has followed.");

s = slide("Content", "Daily life");
title(s, "Access to the tools is typical of peer metros, but uneven inside the region");
s.addChart(pres.charts.BAR, [{ name: "Households without broadband", labels: C.map((r) => r.c), values: C.map((r) => r.v) }],
  Object.assign({ x: 0.6, y: 1.5, w: 7.6, h: 5.0, barDir: "bar", chartColors: [HEX.copper], showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: "0\"%\"",
    valAxisLabelFormatCode: "0\"%\"", valAxisMinVal: 0, valAxisMaxVal: 22, showLegend: false, barGapWidthPct: 35, catAxisLabelFontSize: 11, catAxisOrientation: "maxMin",
    showTitle: true, title: "Households without a broadband subscription, by county", titleFontSize: 12, titleColor: HEX.ink2 }, AX));
stat(s, 8.7, 1.7, 4.0, (100 * n(cinM.broadband)).toFixed(1) + "%", "of the metro's households have broadband: 8th of 20, inside the peers' normal range", HEX.teal);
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

// ---------- Close ----------
s = slide("Content", "Close");
title(s, "What can and cannot be attributed to AI");
const att = [["AI reduced entry-level hiring in exposed industries here", "Not supported", HEX.grey], ["Young workers' hiring fell here", "Supported", HEX.copper],
  ["AI caused job losses here", "No evidence", HEX.grey], ["Most exposed workers are the better-educated and better-paid", "Supported", HEX.copper],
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
  "Every figure reproduced by scripts and three test suites in the repository",
  "Not measured: public attitudes, misinformation, fraud, privacy, mental health"], { x: 0.6, y: 1.7, w: 7.6, h: 4.7, fontSize: 16, paraSpaceAfter: 10 });
stat(s, 8.7, 1.7, 4.0, "20", "metros compared: Greater Cincinnati and its 19 peers");
stat(s, 8.7, 3.6, 4.0, "34", "schools, governments and hospital systems coded from their own records", HEX.teal);
txt(s, "51 checks reproduce every published figure from the data files.", { x: 8.7, y: 5.6, w: 4.0, h: 0.8, fontSize: 15, bold: true, color: K.text2 });
s.addNotes("Methods in one slide. The full report, the pre-registrations with their amendments, all data files with source links, and the tests are in the repository.");

(async () => {
  await pres.writeFile({ fileName: OUT });
  if (APPLY) await APPLY(OUT, THEME);
  console.log("wrote", OUT);
})();
