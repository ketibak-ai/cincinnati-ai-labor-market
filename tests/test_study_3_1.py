"""Regression tests for version 3.1, which corrects 3.0 after the review in reviews/critique-v3.0.md.

Each test recomputes a number 3.1 publishes from data/ (with no third-party libraries) and checks
that REPORT_3.1.md, the web page and the CAIC companion note carry it, and that the claims 3.1
withdraws are gone. The numbers 3.1 keeps from 3.0 stay covered by tests/test_study_3_0.py,
tests/test_study_2_1.py and tests/test_study.py; run all four.

Run:  python tests/test_study_3_1.py
"""
import csv
import math
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda f: os.path.join(ROOT, "data", f)
# Keti, 15 Dec 2026: young-worker hiring is its own study, later. Its text left REPORT_3.1.md
# and is kept whole here; the hiring checks below now read this file.
KEPT = ("separate-topics", "young-worker-hiring", "from-report-3.1.md")
CIN = "17140"
Z10, Z05, Z80 = 1.2815516, 1.9599640, 0.8416212  # as in scripts/analyze_review_3_1.py


def rows(f):
    with open(D(f), encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def text(*p):
    """The file with every run of whitespace collapsed to one space, so wrapped lines match."""
    return " ".join(open(os.path.join(ROOT, *p), encoding="utf-8").read().split())


def close(actual, expected, tol, what):
    assert abs(float(actual) - expected) <= tol, "%s: expected %s, got %s" % (what, expected, actual)


def median(v):
    v = sorted(v); k = len(v)
    return v[k // 2] if k % 2 else (v[k // 2 - 1] + v[k // 2]) / 2


def phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


H1 = [r for r in rows("h1_ddd.csv") if r["outcome"] == "HirN" and r["young"] == "A03" and r["grouping"] == "tercile"]
POWER = {r["measure"]: r for r in rows("h1_power_3_1.csv")}
MEAS = ("lm_aioe", "eloundou", "aei", "ms")


# ---------- F1: what the hiring test can detect ----------
def test_mde_recomputed_from_permutation_band():
    for m in MEAS:
        c = [r for r in H1 if r["cbsa"] == CIN and r["measure"] == m]
        assert len(c) == 1
        c = c[0]
        sd = (float(c["perm_p90"]) - float(c["perm_p10"])) / (2 * Z10)
        mde10 = (Z10 + Z80) * sd
        mde05 = (Z05 + Z80) * sd
        close(POWER[m]["sd"], sd, 1e-9, m + " permutation SD")
        close(POWER[m]["mde_one_sided_10"], mde10, 1e-9, m + " MDE, one-sided 10%")
        close(POWER[m]["mde_two_sided_5"], mde05, 1e-9, m + " MDE, two-sided 5%")
        # the published range is 17% to 23%
        assert 0.165 <= 1 - math.exp(-mde10) <= 0.185, m
        assert 0.215 <= 1 - math.exp(-mde05) <= 0.235, m
        # the 3.0 figure (about 11%) was the 50%-power threshold: half the chance band
        assert 0.10 <= 1 - math.exp(-(float(c["perm_p90"]) - float(c["perm_p10"])) / 2) <= 0.12, m


def test_peer_shifted_probabilities():
    expected = {"lm_aioe": 0.37, "eloundou": 0.15, "aei": 0.17, "ms": 0.10}
    for m in MEAS:
        est = float([r for r in H1 if r["cbsa"] == CIN and r["measure"] == m][0]["ddd"])
        peers = [float(r["ddd"]) for r in H1 if r["cbsa"] != CIN and r["measure"] == m and r["p1"] == "True"]
        assert len(peers) == 18, m
        p = 1 - phi((est - median(peers)) / float(POWER[m]["sd"]))
        close(p, expected[m], 0.005, m + " probability of Cincinnati's estimate if its true effect were the peer median")
        close(POWER[m]["p_at_least_as_high_if_peer_median"], p, 1e-9, m)


def test_report_states_corrected_threshold():
    t = text(*KEPT)
    for s in ("17% to 23%", "37%, 15%, 17%", "10%", "though the test can rule out only a large effect"):
        assert s in t, "REPORT_3.1.md should say %r" % s
    for s in ("more than about 11%", "AI has not narrowed the entry door", "imprecise below a fall of about 11%",
              "cannot rule out a modest effect", "falls to −0.05 or below", "falls to -0.05 or below"):
        assert s not in t, "REPORT_3.1.md still carries the withdrawn claim %r" % s
    page = text("docs", "v3.1", "index.html")
    assert "17&ndash;23%" not in page and "17% to 23%" not in page and "more than about 11%" not in page
    assert "fig02_hiring_test_3_1.png" in t and "fig02_hiring_test_3_1.png" not in page
    assert os.path.exists(os.path.join(ROOT, "docs", "figures", "fig02_hiring_test_3_1.png"))


def test_peer_rule_counts():
    """3.1 review F1: by the pre-registered rule (at or beyond -0.05, below the metro's own 10th
    percentile chance bound, on at least two measures) only a minority of peers show a narrowing."""
    hits, p1 = {}, set()
    for r in H1:
        if r["cbsa"] == CIN:
            continue
        hits.setdefault(r["cbsa"], 0)
        if r["p1"] == "True":
            p1.add(r["cbsa"])
        d = float(r["ddd"])
        if d <= -0.05 and r["perm_p10"] and d < float(r["perm_p10"]):
            hits[r["cbsa"]] += 1
    meet = {k for k, v in hits.items() if v >= 2}
    assert (len(hits), len(meet)) == (31, 9), (len(hits), len(meet))
    assert (len(p1), len(meet & p1)) == (18, 4)
    t = text(*KEPT)
    assert "9 of the 31 and 4 of the Chamber's 18 peers" in t and "only 4 of the 18 Chamber peers with hiring data" in t
    # on the primary measure alone, one Chamber peer meets the threshold and chance conditions
    prim = [r for r in H1 if r["cbsa"] != CIN and r["measure"] == "lm_aioe" and r["p1"] == "True"
            and float(r["ddd"]) <= -0.05 and r["perm_p10"] and float(r["ddd"]) < float(r["perm_p10"])]
    assert len(prim) == 1 and "On the primary measure alone, 1 of the 18 peers" in t
    assert "Most single peers, like Cincinnati" not in t and "full pre-registered rule" not in t
    for s in ("fell behind in most peers", "In most of the region's peer metros it fell behind",
              "The typical peer shows the pattern Cincinnati lacks", "unlike most of its peers"):
        assert s not in t, "REPORT_3.1.md still carries %r" % s


def test_cleveland_fed_cited():
    """3.1 review F2: the district survey is cited with its sample and dates."""
    t = text("REPORT_3.1.md")
    for s in ("Of 186 firms answering, 12% said it is reducing employment or hiring", "from 8% in 2025 to 23% in 2026",
              "29 October to 5 November 2026", "No named-employer evidence", "SORCE Insights"):
        assert s in t, s
    assert "identified but not re-read" not in t


# ---------- F2: industry measure against occupation measure ----------
def test_dilution_range():
    d = {r["measure"]: r for r in rows("h1_dilution_3_1.csv")}
    f = [float(d[m]["factor"]) for m in MEAS]
    close(min(f), 0.46, 0.005, "smallest dilution factor")
    close(max(f), 0.59, 0.005, "largest dilution factor")
    for m in MEAS:
        implied = 1 - math.exp(-(-math.log(1 - 0.19)) * float(d[m]["factor"]))
        close(d[m]["implied_industry_pct"], implied, 1e-9, m + " implied industry-level shortfall")
        assert 0.09 <= implied <= 0.12, m
        assert implied < float(POWER[m]["mde_one_sided_10_pct"]), "the national effect should sit below what the test detects"
    t = text(*KEPT)
    assert "9% to 12%" in t and "0.46" in t and "0.59" in t


# ---------- F4: peer rule and rank ranges ----------
def test_h17_rule_counts():
    r = rows("h17_peer_rule_3_1.csv")
    assert len(r) == 40
    iqr = sum(x["iqr_flag"] == "True" for x in r)
    wide = sum(float(x["gap_pts"]) < float(x["p10"]) or float(x["gap_pts"]) > float(x["p90"]) for x in r)
    assert iqr == 19, iqr
    assert wide == 7 == sum(x["p1090_flag"] == "True" for x in r), wide
    # Benjamini-Hochberg at q < 0.10, recomputed
    p = sorted((float(x["p_vs_median"]), i) for i, x in enumerate(r))
    n, k = len(p), 0
    for j, (pv, _) in enumerate(p, 1):
        if pv <= 0.10 * j / n:
            k = j
    assert k == sum(x["bh_flag"] == "True" for x in r) == 7
    both = sorted((x["measure"], x["group"]) for x in r if x["both_flag"] == "True")
    assert both == [("aei", "No college"), ("aei", "White"), ("lm_aioe", "No college"), ("lm_aioe", "White")], both
    t = text("REPORT_3.1.md")
    assert "19 of 40" in t and "7 of 40" in t
    # the text names both groups the data flag on both rules and both measures
    assert "Two differences hold on both measures" in t and "White workers a little less over-represented" in t


def test_h19_inside_wider_band():
    for x in rows("h19_peer_rule_3_1.csv"):
        c, lo, hi = float(x["cincinnati"]), float(x["peer_p10"]), float(x["peer_p90"])
        assert lo <= c <= hi, x["measure"]


def test_rank_ranges_published():
    r = {x["measure"]: x for x in rows("rank_ranges_3_1.csv")}
    assert (r["broadband"]["rank"], r["broadband"]["rank_p5"], r["broadband"]["rank_p95"]) == ("8", "4", "13")
    assert (r["no_internet"]["rank_p5"], r["no_internet"]["rank_p95"]) == ("5", "11")
    assert (r["no_computer"]["rank_p5"], r["no_computer"]["rank_p95"]) == ("13", "16")
    t = text("REPORT_3.1.md")
    for s in ("between 4th and 13th", "between 1st and 10th"):
        assert s in t, s


# ---------- F3, F5, F6: wording, structure, disclosure ----------
def test_report_structure_and_disclosure():
    t = text("REPORT_3.1.md")
    assert "The problem is general, not an AI problem." not in t
    assert "it is not concentrated in AI-exposed work" in text(*KEPT)
    assert "## About this report" in t and "## What version 3.1 changes" not in t
    assert "**What version 3.1 changes.**" in text("AUDIT.md")
    assert "what-version-3-1-changes" not in text("docs/v3.1/index.html")
    for s in ("Author.", "Funding.", "Review.", "AI tools.", "Corrections."):
        assert s in t, s
    assert "### The labor-market answer" in t and "Companion tracker" in t
    assert t.index("### The labor-market answer") < t.index("### Companion tracker") < t.index("## 5. Awareness")
    assert os.path.exists(os.path.join(ROOT, "REPORT_3.0.md")), "3.0 stays in the repository unchanged"


# ---------- F7: the CAIC companion note at the site root ----------
def test_caic_note_corrected():
    p = text("docs", "caic-framework.html")
    assert "98.0% of projected openings arising from churn" not in p
    assert "Byline not set" not in p
    assert "2.0% of openings down to growth" in p
    assert "Keti Bakiri" in p
    # the published 1.0 copy stays as it was
    assert "98.0% of projected openings arising from churn" in text("docs", "v1.0", "caic-framework.html")

# ---------- 3.1 page fixes (14 Dec): About at the end, card headlines wrap, peer counts named ----------
def test_about_is_last_and_page_fixes():
    t = text("REPORT_3.1.md")
    assert t.rindex("## ") == t.index("## About this report"), "About this report must be the last section"
    assert t.index("## About this report") > t.index("## 12. Sources")
    k = text(*KEPT)
    assert "leaves out Detroit" in k and "of 19 (itself and 18 peers)" in k and "leaves out Detroit" not in t
    page = open(os.path.join(ROOT, "docs", "v3.1", "index.html"), encoding="utf-8").read()
    big = re.search(r"\.big\{[^}]*\}", page).group(0)
    assert "nowrap" not in big, "card headlines must wrap, or long ones are cut off"
    assert "(18 in the hiring test" not in page
    assert page.index('id="about-this-report"') > page.index('id="12-sources"')


def test_outlook_lenses_named_by_idea():
    """Keti, 14 Dec 2026: lens writers are credited only in Sources, not in the text."""
    r = open(os.path.join(ROOT, "REPORT_3.1.md"), encoding="utf-8").read()
    body = r[r.index("## 9. "):r.index("## 12. Sources")]
    for name in ("Smith", "Klein", "Azhar", "Thompson"):
        assert name not in body, name
    for h in ("**Comparative advantage.**", "**The capacity to build.**",
              "**AI and workers.**", "**The exponential gap.**"):
        assert h in body, h
    src = r[r.index("## 12. Sources"):]
    for name in ("Noah Smith", "Ezra Klein", "Azeem Azhar", "Derek Thompson"):
        assert name in src, name
    assert "the-state-of-the-ai-economy" in src
    # Keti, 15 Dec 2026: recursive self-improvement lens, authors in Sources, Anthropic tie disclosed.
    assert "### Five lenses" in body and "**Recursive self-improvement.**" in body
    for name in ("Korinek", "Hermle", "Tonetti", "McCrory", "Imas", "Garicano"):
        assert name not in body, name
    assert "Anthropic makes Claude, the AI assistant used to prepare this study" in src
    assert "Alex Imas and Luis Garicano" in src
    deck = open(os.path.join(ROOT, "scripts", "make_deck_3_1.js"), encoding="utf-8").read()
    for name in ("Smith", "Klein", "Azhar", "Thompson"):
        assert name not in deck, name


def test_opening_summary_is_authors_text():
    """Keti, 14 Dec 2026: her four-paragraph opening summary, on the report and the page."""
    r = open(os.path.join(ROOT, "REPORT_3.1.md"), encoding="utf-8").read()
    page = open(os.path.join(ROOT, "docs", "v3.1", "index.html"), encoding="utf-8").read()
    gone = "has held up here relative to older workers, as far as the test can detect."
    assert gone in text(*KEPT) and gone not in r and gone not in page
    for line in ("However, the City of Cincinnati and the seven largest counties have no published AI rules yet.",
                 "The study affirms that the workers most exposed to AI are women, graduates and the best-paid.",
                 "One outlook we draw on argues that technology improves faster than institutions adapt."):
        assert line in r, line
        assert line in page, line
    assert page.count('<p class="lead') == 4

def test_chatgpt_baseline_labels():
    """Keti, 14 Dec 2026: 2022 reads as the year before ChatGPT; 2021-22 marked as the before period.
    The 3.1 charts are new files, so the 3.0 archive keeps its own charts."""
    r = open(os.path.join(ROOT, "REPORT_3.1.md"), encoding="utf-8").read()
    r30 = open(os.path.join(ROOT, "REPORT_3.0.md"), encoding="utf-8").read()
    page = open(os.path.join(ROOT, "docs", "v3.1", "index.html"), encoding="utf-8").read()
    k = open(os.path.join(ROOT, *KEPT), encoding="utf-8").read()
    for f in ("fig15_hiring_timing_3_1.png", "fig12_electricity_prices_3_1.png"):
        assert os.path.exists(os.path.join(ROOT, "docs", "figures", f)), f
    assert "fig12_electricity_prices_3_1.png" in r and "fig12_electricity_prices_3_1.png" in page
    assert "fig15_hiring_timing_3_1.png" in k and "fig15_hiring_timing_3_1.png" not in r + page
    for f in ("fig15_hiring_timing.png", "fig12_electricity_prices.png"):
        assert f in r30 and f not in r, f
    assert "rose by 401 since ChatGPT: from 1,576 in 2022, the last full year before it, to 1,977 in 2025." in r
    assert "before ChatGPT, and had turned positive" in k
    assert "2022–2025" not in r and "2022&ndash;25" not in page
    assert "adapt (2021)" not in r


def test_reads_as_final_with_no_version_talk():
    """Keti, 15 Dec 2026: the report, page and deck read as the final version; history stays in
    AUDIT.md and the repository. The archive link stays until she decides on it."""
    import html as _h
    r = open(os.path.join(ROOT, "REPORT_3.1.md"), encoding="utf-8").read()
    page = open(os.path.join(ROOT, "docs", "v3.1", "index.html"), encoding="utf-8").read()
    deck = open(os.path.join(ROOT, "scripts", "make_deck_3_1.js"), encoding="utf-8").read()
    ptext = _h.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"(?s)<(script|style).*?</\1>", "", page)))
    for label, t in (("report", r), ("page", ptext)):
        for bad in ("Version 1.0", "version 1.0", "Version 3.0", "version 3.", "versions 3.0", "Draft work",
                    "adopted in 3.1", "Every version", "carries forward", "supersedes"):
            assert bad not in t, (label, bad)
    body = deck.split("\n", 3)[-1]   # past the build comment at the top
    for bad in ("Version 1.0", "Version 3.0", "Draft work", "version 3.1", "version 1.0"):
        assert bad not in body, ("deck", bad)
    assert "archive.html" not in page and "v3.0/" not in page   # no links to earlier versions
    assert os.path.exists(os.path.join(ROOT, "docs", "archive.html"))        # but they are kept
    assert os.path.exists(os.path.join(ROOT, "docs", "v3.0", "index.html"))
    assert "Corrections are\n  logged with dates in `AUDIT.md`." in r



def test_section3_plain_and_statistical_appendix():
    """Keti, 15 Dec 2026: Section 3 reads for an educated non-statistician; the full statistical
    detail sits in its own appendix after Sources and before About, which stays last."""
    r = open(os.path.join(ROOT, "REPORT_3.1.md"), encoding="utf-8").read()
    assert "## 12. Methods in brief" not in r and "Methods in brief" not in r
    i_src, i_app, i_about = r.index("## 12. Sources"), r.index("## 13. Statistical appendix"), r.index("## About this report")
    assert i_src < i_app < i_about
    sec3 = r[r.index("## 3. Work"):r.index("## 4. Firms")]
    for jargon in ("log points", "permutation", "percentile of it", "replicate", "Benjamini", "interquartile", "```"):
        assert jargon not in sec3, jargon
    assert "Section 13" in sec3
    app = r[i_app:i_about]
    for s in ("### A1.", "### A2.", "### A3.", "### A4.", "### A5.", "### A6.",
              "SE = √( (4/80) × Σ_r (G_r − G)² )", "Nothing is extrapolated past its last data point."):
        assert s in app, s
    for s in ("### A7.", "QWI", "seed 20261114"):
        assert s not in app, s
    # the hiring test's statistics are kept whole for the separate study
    kept = open(os.path.join(ROOT, *KEPT), encoding="utf-8").read()
    for s in ("**The question.**", "**The answer.**", "**What the test can and cannot detect.**",
              "σ    = (p90 − p10) / (2 × 1.2816)", "seed 20261114", "σ = 0.244 / 2.563 = 0.095",
              "SE = √( (4/80) × Σ_r (D_r − D)² )", "| Census QWI, hires by age and industry |"):
        assert s in kept, s
    app = kept
    # every figure the appendix tables print comes from the data files
    pw = {x["measure"]: x for x in rows("h1_power_3_1.csv")}
    for m in MEAS:
        x = pw[m]
        assert "%.3f (%.1f%%)" % (float(x["mde_one_sided_10"]), 100 * float(x["mde_one_sided_10_pct"])) in app, m
        assert "%.3f (%.1f%%)" % (float(x["mde_two_sided_5"]), 100 * float(x["mde_two_sided_5_pct"])) in app, m
    dl = {x["measure"]: x for x in rows("h1_dilution_3_1.csv")}
    for m in MEAS:
        assert "| %.2f | %.1f%% |" % (float(dl[m]["factor"]), 100 * float(dl[m]["implied_industry_pct"])) in app, m
    acs = {x["measure"]: x for x in rows("h2b_acs.csv") if x["cbsa"] == CIN}
    for m in MEAS:
        x = acs[m]
        assert ("%+.3f (%.3f)" % (float(x["ddd"]), float(x["se"]))).replace("-", "−") in app, m
    # critic, 15 Dec: the study's reading of the decision rule is named as its reading
    assert "as this study reads it" in kept and "22 of the 31 other metros and 14 of the 18 Chamber peers" in app
    assert "no sampling error in the usual sense" not in app and "confidentiality noise" in app
    page = open(os.path.join(ROOT, "docs", "v3.1", "index.html"), encoding="utf-8").read()
    assert 'id="13-statistical-appendix"' in page and '<pre class="eq">' in page
    assert page.index('id="12-sources"') < page.index('id="13-statistical-appendix"') < page.index('id="about-this-report"')
    assert "methods-in-brief" not in page

def test_section3_terms_moved_and_explained():
    """Keti, 15 Dec 2026: no technical terms left in Section 3; each is explained in the appendix
    (A6, A13 before hiring left the study) in plain words, with the study's own numbers as examples."""
    r = open(os.path.join(ROOT, "REPORT_3.1.md"), encoding="utf-8").read()
    sec3 = r[r.index("## 3. Work"):r.index("## 4. Firms")]
    for jargon in ("90th", "percentile", "1.96", "standard error", "gradient"):
        assert jargon not in sec3, jargon
    assert "A6" in sec3 and "7 of 40" in sec3 and "19 of 40" in sec3
    i13, iab = r.index("### A6. Terms explained"), r.index("## About this report")
    a13 = r[i13:iab]
    assert r.index("### A5.") < i13 < iab
    kept = open(os.path.join(ROOT, *KEPT), encoding="utf-8").read()
    for term in ("**Change in logs (D).**", "**Chance range.**", "**What the test can detect.**"):
        assert term in kept and term not in a13, term
    for term in ("**Percentile.**", "**Median.**", "**Normal distribution.**", "**Standard error.**", "**1.96 standard errors.**",
                 "**Margin of error.**", "**Many tests at once.**", "**Outside the peers' range.**",
                 "**Rank range.**", "**Pay gradient.**"):
        assert term in a13, term
    g = {(x["measure"], x["group"]): x for x in rows("h17_exposure_by_group.csv") if x["cbsa"] == CIN}
    for grp, words in (("Women", "+6.2 points, standard error 0.70"), ("Hispanic", "−9.4 points, standard error 3.20"),
                       ("Black", "−3.4 points, standard error 2.36")):
        x = g[("lm_aioe", grp)]
        assert words in a13, grp
        assert "%.1f standard errors" % (abs(float(x["gap"])) / float(x["se"])) in a13, grp
    h = [x for x in rows("h1_ddd.csv") if x["cbsa"] == CIN and x["outcome"] == "HirN" and x["young"] == "A03"
         and x["grouping"] == "tercile" and x["measure"] == "lm_aioe"][0]
    assert "%.0fth percentile" % float(h["perm_pctile"]) in kept
    flat = " ".join(kept.split()).replace("−", "-")
    assert "from %+.3f to %+.3f" % (float(h["perm_p10"]), float(h["perm_p90"])) in flat
    page = open(os.path.join(ROOT, "docs", "v3.1", "index.html"), encoding="utf-8").read()
    assert 'id="a6-terms-explained"' in page and page.index('id="a6-terms-explained"') < page.index('id="about-this-report"')


def test_young_worker_hiring_kept_separate():
    """Keti, 15 Dec 2026: young-worker hiring is not part of the study; it becomes its own study
    later. It is out of the report and page, and kept whole, with its data and scripts."""
    import html as _h
    r = open(os.path.join(ROOT, "REPORT_3.1.md"), encoding="utf-8").read()
    page = open(os.path.join(ROOT, "docs", "v3.1", "index.html"), encoding="utf-8").read()
    ptext = _h.unescape(re.sub(r"<[^>]+>", " ", page))
    for gone in ("entry door", "entry-door", "22-to-24", "QWI", "Canaries", "hiring test", "Young workers' hiring",
                 "young people's hiring", "fig02_hiring_test", "fig03_hires_by_age", "fig15_hiring_timing", "Detroit"):
        assert gone not in r and gone not in ptext and gone not in page, gone
    kept = open(os.path.join(ROOT, *KEPT), encoding="utf-8").read()
    assert kept.count("<!-- From: ") >= 30 and "### The entry-door test" in kept and "### A3. The hiring test" in kept
    for f in ("scripts/analyze_hiring.py", "data/h1_ddd.csv", "data/h1_power_3_1.csv", "scripts/separate_hiring_3_1.py"):
        assert os.path.exists(os.path.join(ROOT, f)), f
    assert re.findall(r"(?m)^(\d+)\. \*\*", r[r.index("## Key findings"):r.index("## 1. ")]) == [str(i) for i in range(1, 14)]


def test_review_round_two_numbers_explained():
    """Keti, 15 Dec 2026, second round: each figure in Sections 2 and 3 says where it comes from,
    the region's numbers match the data, and the Cleveland Fed survey is labeled as its district."""
    r = open(os.path.join(ROOT, "REPORT_3.1.md"), encoding="utf-8").read()
    s2 = r[r.index("## 2."):r.index("## 3. Work")]
    for words in ("| Cincinnati, Ohio counties | 101,316 | 2,074 | 98.0% |", "| Ohio | 636,978 | 5,867 | 99.1% |",
                  "| United States | 17,461,800 | 591,760 | 96.6% |", "above 100% means the area is projected to lose jobs"):
        assert words in s2, words
    s3 = r[r.index("## 3. Work"):r.index("### Who holds the exposed jobs")]
    assert "How the numbers are made" in s3 and "33" not in s3
    for m in ("Felten", "Eloundou", "Anthropic", "Microsoft"):
        assert m in s3, m
    g = {x["cbsa"]: x for x in rows("h10_wage_gradient.csv")}
    c, us = g[CIN], g["0"]
    for v in (c["lm_aioe_q5"], c["lm_aioe_q1"], c["lm_aioe_gradient"], us["lm_aioe_gradient"]):
        assert ("%.2f" % float(v)).replace("-", "\u2212") in s3, v
    s4 = r[r.index("## 4. Firms"):r.index("## 5.")]
    assert "western Pennsylvania" in s4 and "publishes no figure for the Cincinnati metro" in s4
    for src in ("Anthropic Economic Index", "Microsoft Research"):
        assert src in r[r.index("## 12. Sources"):], src


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    bad = 0
    for t in tests:
        try:
            t(); print("ok  ", t.__name__)
        except AssertionError as e:
            bad += 1; print("FAIL", t.__name__, "-", e)
    print("\n%d of %d passed" % (len(tests) - bad, len(tests)))
    sys.exit(1 if bad else 0)
