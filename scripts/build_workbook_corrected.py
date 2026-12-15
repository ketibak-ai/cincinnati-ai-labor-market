"""Build the workbook the front page links to.

Starts from the workbook published with the study in November 2026
(docs/Cincinnati_AI_Labor_Market_Dataset.xlsx, kept unchanged for the archive
page docs/v1.0/) and writes docs/Cincinnati_AI_Labor_Market_Data.xlsx with:

* a Corrections sheet that lists every figure later work corrected
  (AUDIT.md Part I: C3, C4, C6 to C11) and where it now sits;
* six sheets of corrected figures copied from the tested data files
  (data/h4_*, h10_*, h6_*, h9_*);
* the language-model exposure means (Summary_KeyFindings B17:B18) as live
  formulas over H4_Exposure_Peers, and the corrected wage step beside the
  code-join quintiles in Summary_WageGradient;
* the Kroger and Fifth Third rows recoded (C4, C3);
* American spelling in the text cells.

Run from the repository root:  python3 scripts/build_workbook_corrected.py
"""
import csv
import os
import re

import openpyxl
from openpyxl.styles import Font

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
SRC = P("docs", "Cincinnati_AI_Labor_Market_Dataset.xlsx")
OUT = P("docs", "Cincinnati_AI_Labor_Market_Data.xlsx")
BOLD = Font(bold=True)

wb = openpyxl.load_workbook(SRC)


def put(ws, ref, before, after):
    """Replace a cell value, asserting the old value so a rerun on a changed
    source fails loudly instead of editing the wrong cell."""
    cur = ws[ref].value
    assert cur == before or (before is not None and isinstance(cur, str) and cur.startswith(before)), (ws.title, ref, cur)
    ws[ref].value = after


# ---------------------------------------------------------------- data sheets
def add_csv_sheet(name, path, title, note):
    ws = wb.create_sheet(name)
    ws["A1"], ws["A1"].font = title, BOLD
    ws["A2"] = note
    with open(P("data", path), newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    for j, h in enumerate(rows[0], 1):
        ws.cell(4, j, h).font = BOLD
    for i, r in enumerate(rows[1:], 5):
        for j, v in enumerate(r, 1):
            try:
                v = float(v)
                v = int(v) if v.is_integer() and abs(v) > 1 else v
            except ValueError:
                v = {"True": True, "False": False}.get(v, v)
            ws.cell(i, j, v)
    return ws, rows


h4, h4rows = add_csv_sheet(
    "H4_Exposure_Peers", "h4_exposure_peers.csv",
    "Employment-weighted AI exposure, Cincinnati, the nation and 32 peer metros",
    "Scores carried from 2010 to 2018 occupation codes with the BLS crosswalk. "
    "lm_aioe is the Felten-Raj-Seamans language-model score (mean 0, sd 1); _cov is the share of employment matched. "
    "cbsa 0 is the United States. Source: data/h4_exposure_peers.csv.")
h10, h10rows = add_csv_sheet(
    "H10_Wage_Gradient", "h10_wage_gradient.csv",
    "Exposure in the lowest- and best-paid fifths of jobs, Cincinnati, the nation and 32 peer metros",
    "q1 is the lowest-paid fifth of employment, q5 the best-paid. gradient = q5 minus q1. "
    "Exposure rises with pay in every metro. Source: data/h10_wage_gradient.csv.")
add_csv_sheet(
    "H6_Shift_Share", "h6_shift_share.csv",
    "Computer and math jobs: how much of the gap is industry mix",
    "gap = actual share minus national share. industry_mix is the part the metro's industries explain; "
    "within_industry is the rest. Cincinnati (cbsa 17140): 57.9% industry mix, 42.1% within industries. "
    "Source: data/h6_shift_share.csv.")
add_csv_sheet(
    "H9_Growth_Peers", "h9_growth_peers.csv",
    "Payroll job growth, September 2024 to September 2026, 20 metros",
    "BLS Current Employment Statistics, seasonally adjusted. Cincinnati grew 0.74%, 10th of 20; the nation grew 0.72%. "
    "Source: data/h9_growth_peers.csv.")
add_csv_sheet(
    "H9_Projection_Shares", "h9_projection_growth_share.csv",
    "Share of projected openings that come from growth",
    "Projected openings are growth plus exits plus transfers. The replacement share is about 96% to 101% everywhere, "
    "because of how projections are built. It does not describe local churn. Source: data/h9_projection_growth_share.csv.")
add_csv_sheet(
    "H9_Labor_Force", "h9_labor_force_decomposition.csv",
    "Change in the Cincinnati labor force, split into population, age mix and participation",
    "Labor force estimates for the MSA. The labor force rose in both windows. Source: data/h9_labor_force_decomposition.csv.")


def row_of(rows, cbsa):
    for i, r in enumerate(rows[1:], 5):
        if r[0] == cbsa:
            return i
    raise KeyError(cbsa)


cin4, us4 = row_of(h4rows, "17140"), row_of(h4rows, "0")
cin10, us10 = row_of(h10rows, "17140"), row_of(h10rows, "0")

# ------------------------------------------------------------ summary sheets
ws = wb["Summary_KeyFindings"]
put(ws, "A2", "Column B holds live formulas referencing OEWS_Occupations.",
    "Column B holds live formulas referencing OEWS_Occupations, and for rows 17 and 18 H4_Exposure_Peers. "
    "Column D gives source and interpretation.")
put(ws, "A17", "Employment-weighted mean LM-AIOE, Cincinnati MSA",
    "Employment-weighted mean LM-AIOE, Cincinnati MSA (crosswalk)")
put(ws, "A18", "Employment-weighted mean LM-AIOE, National",
    "Employment-weighted mean LM-AIOE, National (crosswalk)")
ws["B17"] = f"=H4_Exposure_Peers!D{cin4}"
ws["B18"] = f"=H4_Exposure_Peers!D{us4}"
put(ws, "D17", "Generative-AI exposure of the local occupation mix",
    "Language-model exposure of the local occupation mix. Scores carried to 2018 codes with the BLS crosswalk, "
    "97.5% of employment matched. Column K of OEWS_Occupations holds the older code-only join.")
put(ws, "D18", "Comparison point. Cincinnati sits essentially at the national average.",
    "Comparison point. Cincinnati sits 0.016 below the nation, close to average.")

ws = wb["Summary_Exposure"]
put(ws, "A13", "Panel B. Generative-AI exposure quartile (LM-AIOE, national thresholds)",
    "Panel B. Generative-AI exposure quartile (LM-AIOE, national thresholds, code-only join, 82.9% of employment matched)")

ws = wb["Summary_WageGradient"]
put(ws, "E4", "Employment-weighted LM-AIOE", "Employment-weighted LM-AIOE (code-only join)")
ws["A13"], ws["A13"].font = "Language-model exposure by pay, crosswalk scores (from H10_Wage_Gradient)", BOLD
for j, h in enumerate(["Area", "Lowest-paid fifth", "Best-paid fifth", "Step up"], 1):
    ws.cell(14, j, h).font = BOLD
for r, (label, src) in enumerate([("Cincinnati MSA", cin10), ("United States", us10)], 15):
    ws.cell(r, 1, label)
    for j, col in enumerate("CDE", 2):
        ws.cell(r, j, f"=H10_Wage_Gradient!{col}{src}")
ws["A17"] = ("Exposure rises with pay in all 33 metros and the nation. Cincinnati's step (1.03) is smaller "
             "than the nation's (1.20).")

ws = wb["Verification"]
put(ws, "C17", "Employment-weighted mean LM-AIOE, Cincinnati", "Employment-weighted mean LM-AIOE, Cincinnati (crosswalk)")
put(ws, "D17", "0.0884", f"{float(h4rows[cin4 - 4][3]):.4f}")
put(ws, "C18", "Employment-weighted mean LM-AIOE, National", "Employment-weighted mean LM-AIOE, National (crosswalk)")
put(ws, "D18", "0.0931", f"{float(h4rows[us4 - 4][3]):.4f}")

ws = wb["OEWS_Occupations"]
put(ws, "A2", "Cincinnati MSA, Ohio, Kentucky and National.",
    ws["A2"].value + " The AIOE columns J to M join scores by 6-digit code only (82.9% of Cincinnati employment matched). "
    "The headline language-model figures use the BLS crosswalk instead: see H4_Exposure_Peers.")

# ------------------------------------------------------------- employer rows
ws = wb["AI_Adoption_Employers"]
put(ws, "J5", "PARTIAL. ", "TECHNOLOGY NAMED, AI NOT NAMED. " + ws["J5"].value[len("PARTIAL. "):])
put(ws, "I6", "None announced in connection with AI",
    "Merger-related layoffs after the Comerica acquisition (1 February 2026). None reported in Cincinnati. "
    "None announced in connection with AI.")

# ------------------------------------------------------------------- README
ws = wb["README"]
put(ws, "B16", "AIOE is keyed to 2010 SOC",
    ws["B16"].value + " The headline language-model figures carry the scores across with the BLS crosswalk "
    "instead (97.5% matched); see Corrections.")
r = ws.max_row + 2
ws.cell(r, 1, "CORRECTED FIGURES").font = BOLD
ws.cell(r + 1, 1, "Corrections")
ws.cell(r + 1, 2, "Every figure later work corrected, its corrected value and the sheet that holds it. Corrected 15 December 2026.")
ws.cell(r + 2, 1, "H4_ to H9_ sheets")
ws.cell(r + 2, 2, "Corrected figures copied from the tested data files in the repository's data folder.")

# ------------------------------------------------------------ Corrections
cs = wb.create_sheet("Corrections", 1)
cs["A1"], cs["A1"].font = "Corrected figures", BOLD
cs["A2"] = ("Later checks corrected these figures and claims. Each row gives the figure as first compiled, the corrected "
            "figure and the sheet that holds it. The full log is AUDIT.md in the repository.")
for j, h in enumerate(["Item", "As first compiled", "Corrected", "Sheet", "Log"], 1):
    cs.cell(4, j, h).font = BOLD
ROWS = [
    ("Language-model exposure, Cincinnati and nation", "0.0884 and 0.0931 (code-only join, 82.9% matched)",
     "0.0792 and 0.0948 (BLS crosswalk, 97.5% matched). Gap 0.016, not 0.005. Still close to average.",
     "Summary_KeyFindings B17:B18, H4_Exposure_Peers", "C6"),
    ("Exposure rises with pay", "Read as a Cincinnati finding",
     "Seen in all 33 metros and the nation. Cincinnati's step 1.03 is smaller than the nation's 1.20.",
     "Summary_WageGradient rows 13 to 17, H10_Wage_Gradient", "C11"),
    ("Computer and math jobs", "13% below the metro's size; capability bought, not built",
     "57.9% of the gap is industry mix, 42.1% within industries.", "H6_Shift_Share", "C10"),
    ("Job growth", "Almost no job creation",
     "0.74% from September 2024 to September 2026, 10th of 20 metros. The nation grew 0.72%.", "H9_Growth_Peers", "C7"),
    ("Projected openings that replace workers", "98.0% read as churn",
     "97.95% for the Ohio counties. 96.6% for the nation and 99.1% for Ohio. The share comes from how projections are built.",
     "H9_Projection_Shares", "C8"),
    ("Labor force", "Read as shrinking", "A fall is not established. The labor force rose in both windows.",
     "H9_Labor_Force", "C9"),
    ("Kroger AI attribution", "Partial", "Technology named, AI not named.", "AI_Adoption_Employers J5", "C4"),
    ("Fifth Third workforce action", "None announced",
     "Merger-related layoffs after the Comerica acquisition. Not attributed to AI. None reported in Cincinnati.",
     "AI_Adoption_Employers I6", "C3"),
]
for i, row in enumerate(ROWS, 5):
    for j, v in enumerate(row, 1):
        cs.cell(i, j, v)
for col, w in zip("ABCDE", (38, 44, 70, 44, 6)):
    cs.column_dimensions[col].width = w

put(wb["README"], "A33", "Verification", "Verification")  # guard: README layout as expected

# ------------------------------------------------------------ spelling
SPELL = {"Labour": "Labor", "labour": "labor", "labelled": "labeled", "Standardised": "Standardized",
         "standardised": "standardized", "optimisation": "optimization", "personalisation": "personalization",
         "programme": "program", "centres": "centers", "centre": "center", "modelled": "modeled"}
RAW = {"OEWS_Occupations", "CES_History", "LAUS_History", "QCEW_Counties", "AEI_State_SOC", "AEI_State_Overall",
       "JobPostings_Cincinnati", "JobPostings_Employers", "BPC_Metro_AI_Postings", "Projections_OH_Cincinnati",
       "OEWS_MajorGroups"}
spelled = []
pat = re.compile(r"\b(" + "|".join(SPELL) + r")\b")
for w in wb.worksheets:
    rows = w.iter_rows(max_row=3) if w.title in RAW else w.iter_rows()
    for row in rows:
        for c in row:
            v = c.value
            if isinstance(v, str) and not v.startswith(("=", "http")) and pat.search(v):
                c.value = pat.sub(lambda m: SPELL[m.group(1)], v)
                spelled.append(f"{w.title}!{c.coordinate}")

wb.save(OUT)
print(f"wrote {os.path.relpath(OUT, ROOT)}: {len(wb.sheetnames)} sheets; spelling fixed in {len(spelled)} cells: {', '.join(spelled)}")
