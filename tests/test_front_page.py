"""Checks for the front page: the 3.1 report, young-worker hiring out (scripts/build_site_3_1_live.py),
and for the corrected workbook (scripts/build_workbook_corrected.py).

Run: python tests/test_front_page.py
"""
import html
import os
import re

import pandas as pd

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
P = lambda *a: os.path.join(ROOT, *a)


def page_text(*rel):
    s = open(P(*rel), encoding="utf-8").read()
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", s, flags=re.S)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    return re.sub(r"\s+", " ", t).replace("−", "-")


def test_front_page_is_3_1():
    """Keti, 15 Dec 2026: "I want 3.1 live", with young-worker hiring out and the
    recursive self-improvement lens kept (scripts/build_site_3_1_live.py)."""
    s = open(P("docs", "index.html"), encoding="utf-8").read()
    v31 = open(P("docs", "v3.1", "index.html"), encoding="utf-8").read()
    assert s == v31.replace('src="../figures/', 'src="figures/').replace('href="../caic-framework.html"', 'href="caic-framework.html"')
    t = page_text("docs", "index.html")
    for phrase in ["Job growth kept pace with the nation", "Statistical appendix", "About this report",
                   "Mayor Aftab Pureval and County Clerk of Courts Pavan Parikh", "self-improvement"]:
        assert phrase in t, phrase


def test_young_worker_hiring_kept_separate():
    """At the author's word (15 Dec 2026): young-worker hiring is a separate topic, not part of the study."""
    s = open(P("docs", "index.html"), encoding="utf-8").read()
    t = page_text("docs", "index.html")
    for gone in ["entry door", "entry-door", "22-to-24", "Canaries", "Workforce Indicators", "QWI", "oung workers' hiring",
                 "fig02_hiring_test", "fig03_hires_by_age", "fig15_hiring_timing", "hiring test"]:
        assert gone not in s and gone not in t, gone
    for f in ("from-the-study-page.html", "from-report-3.1.md"):
        assert os.path.exists(P("separate-topics", "young-worker-hiring", f)), f


def test_one_finished_report():
    s = open(P("docs", "index.html"), encoding="utf-8").read()
    t = page_text("docs", "index.html")
    assert not re.search(r"version \d|\bversions\b|draft work", t, re.I)
    assert "../" not in s and "archive.html" not in s and "v3.1/" not in s and "v2.1/" not in s
    assert "About this report" in t
    for name in ["(Noah Smith)", "(Ezra Klein", "(Azeem Azhar)", "Smith argues", "Azhar argues"]:
        assert name not in t, name   # Outlook lenses named by idea only
    for src in re.findall(r'src="([^"]+)"', s):
        assert os.path.exists(P("docs", src)), src


def test_corrected_workbook():
    """The workbook with the corrected figures, and the companion note without version wording."""
    import openpyxl
    note = page_text("docs", "caic-framework.html")
    assert "version" not in note.lower() and "Keti Bakiri" in note
    wb = openpyxl.load_workbook(P("docs", "Cincinnati_AI_Labor_Market_Data.xlsx"))
    assert len(wb.sheetnames) == 27 and wb.sheetnames[1] == "Corrections"
    h4 = pd.read_csv(P("data", "h4_exposure_peers.csv")).set_index("cbsa")
    v = wb["Verification"]
    assert v["D17"].value == "%.4f" % h4.loc[17140, "lm_aioe"] == "0.0792"
    assert v["D18"].value == "%.4f" % h4.loc[0, "lm_aioe"] == "0.0948"
    assert wb["Summary_KeyFindings"]["B17"].value.startswith("=H4_Exposure_Peers!D")
    assert wb["AI_Adoption_Employers"]["J5"].value.startswith("TECHNOLOGY NAMED, AI NOT NAMED")
    assert "Comerica" in wb["AI_Adoption_Employers"]["I6"].value
    for ws in wb.worksheets:
        if ws.title in ("README", "Corrections", "Sources", "AI_Adoption_Employers") or ws.title.startswith("Summary"):
            for row in ws.iter_rows(values_only=True):
                for c in row:
                    if isinstance(c, str):
                        assert not re.search(r"\b(labour|Labour|programme|centre|optimisation|essentially at the national)", c), c
    # the workbook as first published stays for the archive page
    old = openpyxl.load_workbook(P("docs", "Cincinnati_AI_Labor_Market_Dataset.xlsx"))
    assert old["Verification"]["D17"].value == "0.0884"


def test_archive_copies_kept():
    v21 = page_text("docs", "v2.1", "index.html")
    assert "This is version 2.1" in v21 and "Most of its peers do" in v21     # 2.1 kept as published
    v1 = page_text("docs", "v1.0", "index.html")
    assert "98% of job openings exist only because someone leaves" in v1      # 1.0 kept as published
    assert "front page carries version 3.1" in v1
    assert "Statistical appendix" in page_text("docs", "v3.1", "index.html")


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for f in tests:
        f()
        print("ok", f.__name__)
    print("%d of %d passed" % (len(tests), len(tests)))
