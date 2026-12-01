# How the study is built

This file explains the design of the repository: how a question becomes a published number,
where each piece lives, and why it is built this way. It covers all versions. The newest work,
version 3.0, is on the local branch `v3.0` and in the private repository
[ketibak-ai/ai-and-greater-cincinnati-3.0](https://github.com/ketibak-ai/ai-and-greater-cincinnati-3.0);
versions 1.0 and 2.1 are public in
[ketibak-ai/cincinnati-ai-labor-market](https://github.com/ketibak-ai/cincinnati-ai-labor-market).

---

## 1. The idea in one paragraph

The study is a **pipeline with a rule at each end**. At the start, every test is written down
(what is measured, how, and what result would count as a finding) *before* its data are
downloaded. At the end, every number that appears in the report or the slides is re-computed by
an automated test from the project's own data files. Everything in between is plain scripts
that turn public source files into small result tables. Nothing is typed into the report by
hand that a script did not produce, and nothing is claimed that the plan did not allow.

---

## 2. The pipeline

```
 PLAN                 GET                  COMPUTE                     CHECK             PRESENT
 ────                 ───                  ───────                     ─────             ───────
 PREREGISTRATION      scripts/fetch_*  ──► raw/            ──►  scripts/build_*      tests/           REPORT_*.md
 (rules written            (downloads,      (source files,        scripts/analyze_* ─► test_study*.py ─► figures (make_figures*)
  before data)             manifests)        never committed)            │               (every          slides (make_deck*)
       │                                                                 ▼                published       site (build_site.py)
       │                                                          data/*.csv              number)         workbook (build_workbook*)
       │                                                          output/*_trace.txt
       │                                                                                                        │
       └──────────────── Amendments / Deviations tables: any change after the plan is logged with a date ◄─────┘
```

Five stages, in order:

| Stage | What happens | Where |
|---|---|---|
| **1. Plan** | Each hypothesis (H1–H22) gets a measure, a data source and a decision rule, dated before any value is seen | `PREREGISTRATION.md` (H1–H16), `PREREGISTRATION_3.0.md` (H17–H22) |
| **2. Get** | Scripts download public files and record each file's address, size, checksum and date | `scripts/fetch_*.py` → `raw/` (+ `raw/*manifest*.csv`) |
| **3. Compute** | Scripts read raw files, apply the plan's definitions and write small result tables, plus a plain-text log of every step | `scripts/build_*.py`, `scripts/analyze_*.py` → `data/*.csv`, `output/*_trace.txt` |
| **4. Check** | Tests read `data/` and assert every published figure; if a source or script changes and a number moves, a test fails and names it | `tests/test_study.py` (1.0, 16 checks), `test_study_2_1.py` (24), `test_study_3_0.py` (11) |
| **5. Present** | Charts, report, slides, website and workbook are built from the same `data/` files | `scripts/make_figures*.py`, `make_deck_3_0.js`, `build_site.py`, `build_workbook*.py`; `REPORT_*.md` |

---

## 3. The folders

| Folder / file | What it holds | Committed to git? |
|---|---|---|
| `PREREGISTRATION*.md` | The plan: questions, measures, rules, and dated amendments | Yes |
| `scripts/` | All code. The prefix says the stage (section 4) | Yes |
| `raw/` | Downloaded source files (Census, BLS, EIA, …), often hundreds of MB | **No** (`.gitignore`); re-download with the fetch scripts |
| `data/` | Result tables the scripts write, small CSVs (one row per metro, group, year …) | Yes |
| `output/` | Step-by-step logs (`*_trace.txt`), the PowerPoint, the Excel workbooks | Yes |
| `tests/` | The checks that every published number reproduces | Yes |
| `docs/` | The public website (GitHub Pages serves `docs/` on `main`) and its charts in `docs/figures/` | Yes |
| `REPORT_*.md` | The report text for each version | Yes |
| `AUDIT.md`, `CALCULATIONS.md`, `VERIFICATION.md` | How earlier claims were re-checked; worked calculations | Yes |
| `archive/` | Version 1.0 material | Yes |

**Why raw data are not committed:** they are large, they belong to their publishers, and they
can be fetched again exactly (the manifests record checksums). Committing them once added
454,000 lines to the history by accident; the rule since is to list large additions before any
commit.

---

## 4. Script naming

| Prefix | Job | Example |
|---|---|---|
| `fetch_` | Download and trim a public source; write a manifest | `fetch_pums_demog.py`: Census microdata for 18 states, kept to employed people and the needed columns |
| `parse_` | Turn an awkward source format into a table (1.0) | `parse_oes.py` |
| `build_` | Assemble an input dataset or a hand-coded register | `build_peers.py` (fixes the 19 peer metros), `build_institutions_register.py` (schools, governments, hospitals) |
| `collect_` | One-day collection from websites, done identically for every metro | `collect_l1_platform_listings.py` |
| `analyze_` | Run one hypothesis's test and apply its rule | `analyze_electricity.py` (H18) |
| `make_` | Draw charts or slides from `data/` | `make_figures_3_0.py`, `make_deck_3_0.js` |
| `verify_`, `trace_` | Cross-check numbers in documents against data | `trace_numbers.py` |

Each script starts with a docstring that names its hypothesis, its inputs and its outputs.

---

## 5. One number, end to end

How "Duke Energy Ohio's household price rose 14.3% in 2023–25" was produced:

1. **Plan.** `PREREGISTRATION_3.0.md`, H18: price = revenue ÷ sales for full-service residential
   customers; "faster than comparators" only if the 2023–25 rise beats both Ohio and the US by
   2+ points; no attribution to data centers. Written before any EIA file was opened.
2. **Get.** EIA Form 861 zips for 2019–2025 downloaded to `raw/eia/` (not committed).
3. **Compute.** `scripts/analyze_electricity.py` opens each year's `Sales_Ult_Cust` file, finds
   the columns by their header (the 2019 file has an extra column), keeps Part A (full service),
   and divides revenue by sales for Duke Energy Ohio, Duke Energy Kentucky, AEP Ohio and the
   Ohio, Kentucky and US totals. Writes `data/h18_electricity_prices.csv` and
   `output/h18_trace.txt`, which prints the rule's verdict.
4. **Amend.** The monthly file turned out not to split full-service customers, so that detail
   was logged in the Amendments table with its date.
5. **Check.** `tests/test_study_3_0.py::test_h18_prices_and_rule` recomputes 14.3%, 6.1% and 7.3%
   from the CSV and asserts the rule holds.
6. **Present.** `make_figures_3_0.py` draws `docs/figures/fig12_electricity_prices.png`;
   `REPORT_3.0.md` section 5 states the number with its cautions; `make_deck_3_0.js` reads the
   same CSV to draw the native PowerPoint chart on slide 12.

Every published number follows the same path, so any one can be traced back to its rule and its
source file.

---

## 6. The hypotheses and their scripts

| Area | Hypotheses | Main scripts | Result files |
|---|---|---|---|
| Hiring and the entry door | H1–H3, H2b | `fetch_qwi`, `build_industry_exposure`, `analyze_hiring`, `fetch_pums`, `analyze_acs_h2b` | `data/h1_*.csv`, `h2b_acs.csv`, `h3_earnings.csv` |
| Exposure level and pay gradient | H4, H10 | `analyze_exposure_peers` | `data/h4_*.csv`, `h10_wage_gradient.csv` |
| Adoption | H5 | `build_btos` (+ 10-K counts) | `data/btos_ai_use.csv`, `h5_10k_ai_mentions.csv` |
| Building or buying | H6 | `analyze_shift_share`, `build_capability_patents`, `_herd`, `_ipeds` | `data/h6_*.csv` |
| Output per worker | H7 | `analyze_output` | `data/h7_*.csv` |
| Data centers | H8 | `fetch_qcew_counties` (+ utility filings) | `data/h8_*.csv` |
| Job growth | H9 | `fetch_ces_peers`, `analyze_h9` | `data/h9_*.csv` |
| Awareness and participation | H12–H15 | `collect_l1_platform_listings`, `build_l2_chapter_meetings`, `build_event_census`, `analyze_awareness` | `data/awareness_like_for_like.csv`, `l1_*`, `l2_*`, `ai_events.csv` |
| Employers and AI agents | H16 | `build_agent_register` | `data/ai_agent_register*.csv` |
| Who holds exposed jobs | H17 | `fetch_pums_demog`, `analyze_who_exposed` | `data/h17_*.csv` |
| Electricity prices | H18 | `analyze_electricity` | `data/h18_*.csv` |
| Digital access | H19 | `analyze_access` | `data/h19_*.csv` |
| Schools, government, hospitals | H20–H22 | `build_institutions_register` | `data/h20_*`, `h21_*`, `h22_*.csv` |

Shared foundations used by many of these: `build_peers.py` (who the 19 peers are; written into
`data/peer_sets.csv`) and `data/cbsa_counties.csv` (which counties make up each metro).

---

## 7. Design decisions and why

| Decision | Why |
|---|---|
| **Pre-register every test** | So a result cannot be chosen after seeing it. Changes are allowed but logged with a date and "before or after seeing data" |
| **Compare with 19 fixed peers** | A number alone ("0.7% growth") means nothing; the same number against similar metros does. The Chamber's own peer list was used so the comparison cannot be accused of cherry-picking |
| **Rules in numbers** (e.g. "outside the peers' middle half", "≥ 5 points and ≥ 1.96 standard errors") | So "Cincinnati is different" has one meaning, decided in advance |
| **Replicate weights for survey data** | Census microdata are a sample; the 80 replicate weights give honest error bars for every group's share |
| **Metros from PUMAs (≥ 50% of tracts)** | Census microdata do not carry metro codes; this is a fixed, stated approximation |
| **Source grading in registers** (own record or named executive only) | Vendor claims and anonymous reports are excluded, so "Firm X uses AI agents" means the firm itself said so |
| **"None found", never "none exists"** | A web search can miss a policy; the wording says only what was checked (and a test enforces it) |
| **Exposure is not harm** | Exposure measures what AI *can* do in a job; the study never reports it as job loss |
| **Correlation is not attributed** | e.g. electricity prices rose, but the study does not blame data centers without a test that could show it |
| **Raw data out of git, results in** | Keeps the repository small and legal, while every result stays reproducible |
| **A test for every published number** | Reports drift from their data over edits; the tests catch it |

---

## 8. Where human judgment enters

Most of the pipeline is mechanical. Judgment enters in four places, each recorded:

1. **Writing the plan** (which measures, which rules): visible in the pre-registrations.
2. **Hand-coded registers** (employers, schools, governments, hospitals): each row carries its
   source link and grade in `scripts/build_*register*.py` and the matching `data/` file.
3. **Amendments**: every change after the plan, dated, in the pre-registration tables.
4. **The report's implications section**: labelled as the author's judgment, separate from the
   findings.

---

## 9. Versions and where they live

| Version | Git | Website | Report and slides |
|---|---|---|---|
| 1.0 | tag `v1.0` | `/v1.0/` on the live site | doc and slides published Nov 2026 |
| 2.1 | `main` (and branch `v2.1`) | the live site's front page | doc and slides published Nov 2026 |
| 3.0 | local branch `v3.0`; `main` of the private repository `ai-and-greater-cincinnati-3.0` | not on the public site; a private web page built by `scripts/build_page_3_0.py` | private doc and slides; `output/AI_and_Greater_Cincinnati_3.0.pptx` |

Switch between them in VS Code with the branch name at the bottom-left of the window.

---

## 10. Re-running version 3.0

From the project folder, in order (downloads take several minutes):

```
python scripts/fetch_pums_demog.py          # Census microdata, 18 states → raw/acs/
# EIA 861 zips → raw/eia/ and ACS summary tables → raw/acs/sf/ (addresses in PREREGISTRATION_3.0.md amendments)
python scripts/analyze_who_exposed.py       # H17
python scripts/analyze_electricity.py       # H18
python scripts/analyze_access.py            # H19
python scripts/build_institutions_register.py   # H20–H22
python tests/test_study_3_0.py              # must print "11 of 11 passed"
python scripts/make_figures_3_0.py          # charts → docs/figures/fig11–fig14
node scripts/make_deck_3_0.js               # PowerPoint → output/ (needs the pptxgenjs package)
python scripts/build_page_3_0.py            # private web page → output/page_3_0/ (publish to its claude.ai page)
```
