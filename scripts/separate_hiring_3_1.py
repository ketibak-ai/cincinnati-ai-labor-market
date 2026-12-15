"""Take young-worker hiring out of REPORT_3.1.md and keep it whole as a separate topic.

At the author's word (15 Dec 2026): "Should not be part of the study. It needs to be its own
separate study ... I need that out of 3.1 too." Every removed piece goes, unchanged, to
separate-topics/young-worker-hiring/from-report-3.1.md, for the separate study. The data,
scripts and tests behind the hiring test stay in the repository.

Run once:  python scripts/separate_hiring_3_1.py   (then python scripts/build_site_3_1.py)
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORT = os.path.join(ROOT, "REPORT_3.1.md")
KEPT = os.path.join(ROOT, "separate-topics", "young-worker-hiring", "from-report-3.1.md")

s = open(REPORT, encoding="utf-8").read()
if "### The entry-door test" not in s:
    sys.exit("REPORT_3.1.md has no hiring test left; nothing to do.")
removed = []


def ws(phrase):
    """A regex for a phrase whose spaces may be line breaks in the wrapped markdown."""
    return r"\s+".join(re.escape(w) for w in phrase.split())


def cut(where, pattern, replacement="", keep=True):
    global s
    ms = list(re.finditer(pattern, s, flags=re.S))
    assert len(ms) == 1, "not found exactly once (%d): %s" % (len(ms), where)
    m = ms[0]
    if keep:
        removed.append((where, m.group(0)))
    s = s[:m.start()] + replacement + s[m.end():]


# ---- opening summary and key findings
cut("opening summary, one sentence",
    ws("What we observe is that hiring of young workers into AI-exposed industries has held up here relative to older workers, as far as the test can detect.") + r"\s+")
cut("key findings 2 and 3", r"2\. \*\*No detectable narrowing of the entry door.*?(?=4\. \*\*The region's exposure)")
kf0, kf1 = s.index("## Key findings"), s.index("## 1. ")
n = [0]


def renum(m):
    n[0] += 1
    return "%d. **" % n[0]


s = s[:kf0] + re.sub(r"(?m)^\d+\. \*\*", renum, s[kf0:kf1]) + s[kf1:]
assert n[0] == 13, n[0]

# ---- section 1
cut("section 1, measured outcomes", re.escape("(hiring, employment, prices, household access)"), "(employment, prices, household access)", keep=False)
cut("section 1, peers",
    ws("Michigan's hiring data end in 2021, so the hiring test uses 18 of them and leaves out Detroit. Two further sets, one chosen by population and one by industry structure, were fixed by rule in advance and used to check the central result."),
    "Two\nfurther sets, one chosen by population and one by industry structure, were fixed by rule in\nadvance; together they hold 32 metros besides Cincinnati.")
cut("research on early-career workers", r"\*\*Early-career workers\.\*\*.*?as far as public data allow\.\n\n")

# ---- section 3
cut("section 3 title", re.escape("## 3. Work: hiring, exposure and who holds exposed jobs"),
    "## 3. Work: exposure and who holds exposed jobs", keep=False)
cut("section 3, the entry-door test, its checks and young people's hiring",
    r"### The entry-door test\n.*?(?=### How exposed is the region\?)")
cut("section 3 note", re.escape("Section 13 (A13)\nexplains the test."), "Section 13 (A6)\nexplains the test.", keep=False)

# ---- section 8
cut("attribution table, three hiring rows",
    r"\| AI has reduced entry-level hiring in exposed industries here \|.*?\| Young workers' hiring has fallen here \|[^\n]*\n")

# ---- section 9
cut("not completed: hire rates", r"- \*Hire rates\.\*.*?not separated out\.\n")
cut("not completed: industry-versus-occupation gap", r"- \*The exact size of the industry-versus-occupation gap\.\*.*?when the file is present\.\n")

# ---- outlook
cut("comparative advantage, young workers",
    r" " + ws("In August 2025 he doubted a widely cited finding of losses among young workers, suspecting specification search, since workers in their 30s to 50s in the same exposed jobs kept gaining."))
cut("comparative advantage, entry-level hiring",
    r" " + ws("In December 2026 he added an explanation for slow entry-level hiring that others have proposed but, he says, no one he knows has tested: employers unsure how to use new workers alongside AI hold back."))
cut("AI and workers, young workers",
    r" " + ws("A second writer's reporting from") + r".*?" + ws('but little was clear.'))
cut("AI and workers, entry-level work", re.escape("(corporate roles at a few headquarters, entry-level work)"),
    "(corporate roles at a few headquarters)", keep=False)
cut("reporting on the ground, Marketplace", ws("Marketplace's reporting matches the evidence here more than the alarm.") + r".*?" + ws("(16 December 2025).") + r"\s")
cut("bull case, opening",
    ws("Greater Cincinnati shows, so far, no narrowing of entry-level hiring in exposed work that the test can detect, and it sits at the favorable end of its peers on three of four measures. Its exposure is average"),
    "Greater Cincinnati's exposure is average")
cut("bear case, opening", ws("The region may show no AI effect on hiring because it is adopting later, not better:"),
    "The region may be adopting\nlater, not better:")
cut("bear case, hiring test",
    r" " + ws("The hiring test cannot rule out an effect as large as the national one, and the headcount measure leans negative. Young workers' hiring is already falling, whatever the cause."))
cut("bear case, closing", ws("the entry-door effect may still arrive,"), "AI's effects on work may still\narrive,")
cut("leading indicators, two hiring rows", r"\| Hiring test \(Census QWI\) \|[^\n]*\n\| Young workers' hires, all industries \|[^\n]*\n")
cut("implications, workforce boards and colleges", r"- \*\*Workforce boards and colleges:\*\*.*?already best placed\.\n")

# ---- sources
cut("sources, Census hiring data", re.escape("Quarterly Workforce Indicators; "))
cut("sources, early-career research", r" " + ws('Brynjolfsson, Chandar and Chen, "Canaries in the Coal Mine?" (Stanford Digital Economy Lab, 2025; revised 2026).'))
cut("sources, Marketplace on new graduates", r" \[“Why college grads are struggling to find work”\]\([^)]*\) \(30 June 2025\);")
cut("sources, Marketplace on the trades", r" \[“AI pushes people toward skilled trades”\]\([^)]*\) \(16 December 2025\);")
cut("sources, Marketplace on entry-level jobs", r" \[“As AI changes entry-level jobs, how can we prep young people\?”\]\([^)]*\) \(6 July 2026\);")
cut("sources, comparative advantage post on young workers", r" \[“AI and jobs, again”\]\([^)]*\) \(30 August 2025\),")
cut("sources, comparative advantage post on entry-level hiring", r", \[“Roundup #92”\]\([^)]*\) \(10 December 2026\)")
cut("sources, AI and workers posts on young workers", r" Derek Thompson, \[“Young People Face a Hiring Crisis\..*?\(25 February 2026; partly paid\)\.")

# ---- statistical appendix
cut("A1, Michigan", r" " + ws("Michigan's hiring data end in 2021, so the hiring test uses 31 of them and 18 of the Chamber's 19."))
cut("A1, data", re.escape("Census QWI (hiring), "))
cut("A1, data vintages row", r"\| Census QWI, hires by age and industry \|[^\n]*\n")
cut("A2 title", re.escape("### A2. Scoring jobs and industries for exposure"), "### A2. Scoring jobs for exposure", keep=False)
cut("A2, industry exposure", r"\*\*Industry exposure\.\*\*.*?`data/industry_exposure_naics3\.csv`\.\n\n")
cut("A3 to A9, the hiring test and the occupation test", r"### A3\. The hiring test.*?(?=### A10\.)")
cut("A11, cut point", ws("an occupation above the top-third cut point used in A9."),
    "an occupation in the top third of exposure, cut at national May\n  2022 employment.", keep=False)
cut("A11, standard errors", ws("Standard errors use the 80 replicate weights and the formula in A9."),
    "Standard errors use the survey's 80 replicate weights, by the\n  Census Bureau's successive-difference formula:\n\n"
    "```\nSE = √( (4/80) × Σ_r (G_r − G)² )      G = the gap; r = 1 … 80 replicate estimates\n```\n", keep=False)
cut("A12, hiring-test limits",
    r"- \*\*One metro is a small sample of industries\.\*\*.*?(?=- \*\*Peers are not independent\.\*\*)")
cut("A12, approximations",
    ws("- **Approximations.** The power and peer-median figures read the chance range as normal (A6). The dilution factor uses 2025 occupation weights and assumes the effect grows in step with exposure (A7). Survey metros"),
    "- **Approximations.** Survey metros", keep=True)
cut("A12, census noise, rule, check not run",
    r"- \*\*Census noise\.\*\*.*?(?=- \*\*Exposure is not displacement\.\*\*)")
cut("A13, change in logs", r"\*\*Change in logs \(D\)\.\*\*.*?(?=\*\*Percentile\.\*\*)")
cut("A13, median example", r" " + ws("On language-model exposure, the median of the 18 Chamber peers is −0.022, so 9 peers lie below it and 9 above."))
cut("A13, chance range, detection, normal distribution, peer-median check",
    r"\*\*Chance range\.\*\*.*?(?=\*\*Standard error\.\*\*)",
    "**Normal distribution.** The familiar bell-shaped curve. The rank ranges (A4) redraw each\n"
    "metro's estimate from a curve of this shape around its published figure.\n\n")
cut("A13, more than twice its standard error", r"\*\*More than twice its standard error\.\*\*.*?(?=\*\*Margin of error\.\*\*)")
cut("A13, formula pointer", re.escape("(formula in A9)"), "(formula in A4)", keep=False)

# ---- renumber the appendix parts that stay: A10-A13 become A3-A6
app = s.index("## 13. Statistical appendix")
head, tail = s[:app], s[app:]
for old, new in (("A10", "A3"), ("A11", "A4"), ("A12", "A5"), ("A13", "A6")):
    tail = re.sub(r"\b%s\b" % old, new, tail)
s = head + tail
for a in ("A7", "A8", "A9", "A10", "A11", "A12", "A13"):
    assert not re.search(r"\b%s\b" % a, s), "a reference to a removed appendix part is left: " + a

for gone in ("entry door", "entry-door", "22-to-24", "22 to 25", "Canaries", "Workforce Indicators", "QWI",
             "hiring test", "Young workers' hiring", "young people's hiring", "fig02_hiring_test", "fig03_hires_by_age",
             "fig15_hiring_timing", "chance range"):
    assert gone not in s, "hiring material left in REPORT_3.1.md: " + gone

open(REPORT, "w", encoding="utf-8").write(s)
os.makedirs(os.path.dirname(KEPT), exist_ok=True)
with open(KEPT, "w", encoding="utf-8") as fh:
    fh.write("# Young-worker hiring: material taken out of the 3.1 report\n\n"
             "Kept whole for a separate study, at the author's word (15 December 2026). Each part is\n"
             "copied unchanged from REPORT_3.1.md as it stood before the cut, with where it came from.\n"
             "Figures are in docs/figures/; data, scripts and tests stay in the repository.\n")
    for where, frag in removed:
        fh.write("\n\n<!-- From: %s -->\n\n%s" % (where, frag.strip("\n")))
    fh.write("\n")
print("REPORT_3.1.md: young-worker hiring taken out |", len(removed), "parts kept in", os.path.relpath(KEPT, ROOT))
