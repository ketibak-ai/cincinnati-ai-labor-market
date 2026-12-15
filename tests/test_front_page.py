"""Checks for the front page: version 1.0 with its corrected figures (scripts/build_site_1_0_live.py).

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


def test_withdrawn_claims_gone():
    t = page_text("docs", "index.html")
    for phrase in ["almost no job creation", "exist only because someone leaves", "has shrunk by about 9,400",
                   "buying AI capability", "bought, not built", "Partly", "1,209", "nineteen facilities",
                   "D-minus", "$200,000", "announced no reductions", "no growth cushion", "already slowing",
                   "no Cincinnati-specific test is possible", "0.005", "0.088", "0.093", "labour",
                   "Byline not set"]:
        assert phrase not in t, phrase


def test_one_finished_report():
    s = open(P("docs", "index.html"), encoding="utf-8").read()
    assert "version" not in page_text("docs", "index.html").lower()
    assert "../" not in s and "archive.html" not in s and "v3.1/" not in s
    assert "Keti Bakiri" in s and "December 2026" in s


def test_corrected_figures_match_data():
    t = page_text("docs", "index.html")
    h4 = pd.read_csv(P("data", "h4_exposure_peers.csv")).set_index("cbsa")
    cin, us = h4.loc[17140], h4.loc[0]
    assert "%.3f" % cin.lm_aioe in t and "%.3f" % us.lm_aioe in t          # 0.079, 0.095
    assert "%.3f" % (us.lm_aioe - cin.lm_aioe) in t                       # 0.016
    assert "%.1f%%" % (cin.lm_aioe_cov * 100) in t                         # 97.5%
    g = pd.read_csv(P("data", "h10_wage_gradient.csv")).set_index("cbsa")
    for v in (g.loc[17140].lm_aioe_q1, g.loc[17140].lm_aioe_q5, g.loc[0].lm_aioe_q1, g.loc[0].lm_aioe_q5):
        assert ("%+.2f" % v) in t, v
    assert "a step of %.2f" % g.loc[0].lm_aioe_gradient in t and "%.2f" % g.loc[17140].lm_aioe_gradient in t
    pr = pd.read_csv(P("data", "h9_projection_growth_share.csv")).set_index("area")
    assert "%.1f%%" % pr.loc["United States"].replacement_share_pct in t   # 96.6%
    assert "%.1f%%" % pr.loc["Ohio"].replacement_share_pct in t            # 99.1%
    gr = pd.read_csv(P("data", "h9_growth_peers.csv"))
    metros = gr[gr.area != "United States"].sort_values("growth_pct", ascending=False).reset_index(drop=True)
    rank = metros.index[metros.cbsa == 17140][0] + 1
    assert "%dth of %d peer metros" % (rank, len(metros)) in t             # 10th of 20
    ss = pd.read_csv(P("data", "h6_shift_share.csv")).set_index("cbsa").loc[17140]
    assert "%d%% of that gap comes from" % round(100 * ss.industry_mix / ss.gap) in t   # 58%
    assert "%d%% from fewer computing jobs" % round(100 * ss.within_share_of_gap) in t   # 42%
    assert "%.2f" % ss.lq_actual in t                                      # 0.87


def test_leftovers_fixed():
    """At the author's word ("Fix leftovers first"): workbook, task force row, companion note."""
    import openpyxl
    s = open(P("docs", "index.html"), encoding="utf-8").read()
    assert 'href="Cincinnati_AI_Labor_Market_Data.xlsx"' in s and "27-sheet workbook" in s
    assert "Richardson" not in page_text("docs", "index.html")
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
    v1 = page_text("docs", "v1.0", "index.html")
    assert "98% of job openings exist only because someone leaves" in v1   # 1.0 kept as published
    assert "D-minus" in v1
    assert os.path.exists(P("docs", "v3.1", "index.html"))
    assert "Statistical appendix" in page_text("docs", "v3.1", "index.html")


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for f in tests:
        f()
        print("ok", f.__name__)
    print("%d of %d passed" % (len(tests), len(tests)))
