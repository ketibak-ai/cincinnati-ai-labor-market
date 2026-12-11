# Critique of version 3.1: AI and Greater Cincinnati: Work, Institutions and Daily Life

| | |
|---|---|
| Version reviewed | 3.1 (`REPORT_3.1.md`, `PREREGISTRATION_3.0.md` with its 11 December 2026 amendment row, `docs/index.html`, `docs/caic-framework.html`) |
| Commit | `5122ec8` on branch `study-3.1` ("Version 3.1: fix the critical and major findings of the 3.0 review", 11 December 2026) |
| Date of review | 11 December 2026 |
| Standard | Brookings Metro policy report (see `.claude/agents/research-critic.md`) |
| Reviewer | `research-critic` agent, second run |
| Read | `REPORT_3.1.md` (all), the diff against `REPORT_3.0.md`, `AUDIT.md` (Version 3.1 section), `CALCULATIONS.md` (3.1 rows), `README.md` (3.1 section), `PREREGISTRATION_3.0.md` (amendments), `docs/index.html`, `docs/caic-framework.html`, `scripts/analyze_review_3_1.py`, `scripts/make_figures_3_1.py`, `tests/test_study_3_1.py`, `data/h1_power_3_1.csv`, `data/h1_dilution_3_1.csv`, `data/h17_peer_rule_3_1.csv`, `data/h19_peer_rule_3_1.csv`, `data/rank_ranges_3_1.csv`, `data/h1_ddd.csv`, `data/h17_exposure_by_group.csv`, `data/h1_hires_by_age_group_cincinnati.csv`, `output/review_3_1_trace.txt`, figure 2 (3.1), the text of the 3.1 deck (extracted from the slide XML) |
| Not read | Raw files that are gitignored; the staffing-pattern and population files that could not be downloaded from this environment (listed in `REPORT_3.1.md` section 9) |
| Tests | `tests/test_study.py` 16 of 16, `tests/test_study_2_1.py` 24 of 24, `tests/test_study_3_0.py` 18 of 18, `tests/test_study_3_1.py` 9 of 9. All 67 pass. |

## Verdict

Version 3.1 fixes the one critical problem in 3.0. The power of the hiring test is now computed
correctly (17% to 23% at 80% power), the entry-door finding no longer states a null, and the
report adds an honest "suggestive, not firm" reading of Cincinnati's position. It would still
not pass a Brookings Metro editor today, for two reasons. First, the contrast with peers ("it fell
behind in most peers", "the typical peer shows the pattern Cincinnati lacks") is stronger than the
study's own rule supports: only 4 of the Chamber's 18 peers with data meet the registered
definition of a narrowing entry door, and on the primary measure Cincinnati cannot be told apart
from the peer median. Second, the opening claim that "no employer attributes job cuts to AI" now
sits beside a Cleveland Fed survey, published within the report's information date, in which 12%
of Fourth District firms say AI is reducing employment or hiring. The "About this report" section
has the right structure; its placeholders must be filled, and one outside reader found, before
release. These changes take days, not months.

## What already meets the bar

- The power calculation is done the right way, stored in `data/h1_power_3_1.csv`, documented in
  `CALCULATIONS.md` and checked by `tests/test_study_3_1.py:50-65`.
- The report states plainly that Cincinnati's favorable position is "suggestive, not firm" and gives
  the probability under the peer median (`REPORT_3.1.md:268-272`). Few regional studies do this.
- The industry-versus-occupation gap is sized, labeled an approximation, and the exact version is
  listed as not completed with the reason (`REPORT_3.1.md:273-279`, `:732-735`).
- The peer-rule change is logged as a dated amendment that says it was made after every value was
  seen (`PREREGISTRATION_3.0.md:153`). Both rules' results are kept.
- Version 3.0 stays as published, and every 3.1 change is listed in `AUDIT.md`.
- Figure 2 is retitled as the 3.0 review asked and shows Cincinnati's chance range.
- The "About this report" section covers author, affiliation, funding, review, AI tools and
  corrections, the six items the 3.0 review asked for.

## Findings

| ID | Severity | Type | Dimension | Summary | Status |
|---|---|---|---|---|---|
| F1 | Major | Inference | Benchmarks and causal claims | The contrast with peers is stronger than the study's own rule supports | New (residual of 3.0 F1) |
| F2 | Major | Inference | Currency and coverage | "No employer attributes job cuts to AI" omits a Cleveland Fed survey published before the information date | New |
| F3 | Moderate | Inference | Uncertainty | "Rule out" is stated with the detection threshold, not with an interval | New |
| F4 | Moderate | Method | Measurement validity | The dilution estimate mixes scales, populations and stock with flow | Residual of 3.0 F2 |
| F5 | Moderate | Method | Uncertainty and benchmarks | Chance rate for the new peer rule is understated; ranks on other survey data still carry no range | Residual of 3.0 F4 |
| F6 | Moderate | Error | Measurement | "One difference holds on both measures": the data show two | New |
| F7 | Moderate | Presentation | Disclosure | Placeholders are unguarded and already on the built web page; the deck has no disclosure; no outside reader yet | Residual of 3.0 F6 |
| F8 | Moderate | Presentation | Policy relevance (CAIC) | The CAIC note is still a 1.0 derivative that contradicts 3.x findings | Residual of 3.0 F7 |
| F9 | Moderate | Presentation | Question and scope | Still one report with 15 numbered findings | Residual of 3.0 F5 |
| F10 | Moderate | Inference | Causal claims | "No sign yet of an AI productivity gain" | Open (3.0 F8) |
| F11 | Moderate | Measurement | Coverage | Data-center jobs counted in NAICS 518210 only | Open (3.0 F9) |
| F12 | Moderate | Currency | Literature | Benchmark number updated, but no engagement with work that reads the evidence differently | Partly fixed (3.0 F10) |
| F13 | Moderate | Method | Uncertainty | Chance band omits QWI error and keeps its loose label | Open (3.0 F11) |
| F14 | Moderate | Coverage | Selection bias | Job-posting measures unchanged | Open (3.0 F12) |
| F15 | Moderate | Method | Measurement | Institutional registers: one coder, no verification contact | Open (3.0 F13) |
| F16 | Moderate | Presentation | Literature | Outlook leans on commentary read second-hand | Open (3.0 F14) |
| F17 | Moderate | Method | Reproducibility | No pinned environment, one-command rebuild, CI or archived release | Open (3.0 F15) |
| F18 | Moderate | Method | Measurement | Electricity price comparison: partial coverage, nominal, one window | Open (3.0 F16) |
| F19 | Minor | Presentation | Benchmarks | Peer counts still shift (18, 19, 31, 32, 33) | Open (3.0 F17) |
| F20 | Minor | Presentation | Benchmarks | "38% highly exposed" still has no benchmark | Open (3.0 F18) |
| F21 | Minor | Presentation | Provenance | Several "as of" dates | Open (3.0 F19) |
| F22 | Minor | Presentation | Consistency | Small wording and pointer errors | New |

Counts for 3.1: Critical 0, Major 2, Moderate 16, Minor 4.

---

### F1. The contrast with peers is stronger than the study's own rule supports

- **Severity / type / dimension:** Major / Inference / Benchmarks and causal claims
- **Where:**
  - `REPORT_3.1.md:6`: "hiring of young workers into AI-exposed industries has held up here, as far
    as the test can detect, while it fell behind in most peers".
  - `REPORT_3.1.md:62`: "In most of the region's peer metros it fell behind."
  - `REPORT_3.1.md:250`: "**The typical peer shows the pattern Cincinnati lacks.**"
  - `REPORT_3.1.md:826-827` (bull case): "no narrowing ... that the test can detect, unlike most of
    its peers".
  - Figure 2 title: "Most peer metros show a narrowing entry door."
  - The same opening sentence on `docs/index.html`.
- **Problem:** These sentences set Cincinnati against its peers. A policymaker will read Cincinnati
  as an outlier that escaped what the others suffered. The evidence is weaker than that. "Fell
  behind" here means only that the estimate is below zero. By the study's own registered rule
  (a fall of at least 0.05, outside the chance range, on at least two measures) most peers show no
  narrowing either. And on the primary measure, Cincinnati sits in the middle of the peers. The
  report's own limits paragraph says the position is "suggestive, not firm" (`:270`), but the
  summary, the key finding, the subhead, the figure title and the bull case do not carry that.
- **Evidence:** From `data/h1_ddd.csv` (new hires, ages 22-24, terciles), applying the registered
  rule to each comparison metro with its own permutation band:

  | Measures meeting the rule | 0 | 1 | 2 | 3 | 4 |
  |---|---|---|---|---|---|
  | Comparison metros (of 31) | 8 | 14 | 3 | 5 | 1 |

  Nine of 31 comparison metros, and 4 of the 18 Chamber peers with data, meet the rule on two or
  more measures. On the primary measure (language-model exposure), 1 of 31 metros falls below its
  own 10th-percentile chance bound, where chance alone would put about 3 (10% of 31). The Chamber
  peer median on that measure is −0.022, short of the −0.05 threshold, and Cincinnati ranks 14th
  from the bottom of 19. `data/h1_power_3_1.csv` gives a 37% chance of an estimate as high as
  Cincinnati's if its true change were the peer median. The peer pattern is strong only on the
  Microsoft measure (23 of 31 below their own bound). What is solid is the pooled picture: signs
  lean negative across metros, and the pooled ACS test finds 8% to 13% (`:251-254`). That describes
  the peers as a group. It does not show that Cincinnati differs from them.
- **Fix:**
  1. Opening sentence: "...has shown no change the test can detect. Across peer metros as a group,
     the same measure leans negative; Cincinnati sits at the favorable end on three of four
     measures, but on the primary measure it cannot be told apart from the typical peer."
  2. Key finding 2, second sentence: "Across the peer metros taken together the change leans
     negative, but only 4 of the Chamber's 18 peers meet this study's own definition of a narrowing
     entry door."
  3. Subhead at `:250`: "Taken together, the peers lean negative." Add the 9 of 31 and 4 of 18
     counts beside the sign counts.
  4. Figure 2 title: "Taken together, peer metros lean negative. Neither Cincinnati nor most single
     peers show a change the test can detect." Shade each peer's own band, or say in the subtitle
     that most grey dots also lie inside their own chance range.
  5. Bull case: replace "unlike most of its peers" with "at the favorable end of its peers on three
     of four measures".
  6. Add a check to `tests/test_study_3_1.py` that recomputes the 9 of 31 and 4 of 18 counts.

### F2. "No employer attributes job cuts to AI" omits regional Fed evidence

- **Severity / type / dimension:** Major / Inference / Currency of the literature and coverage
- **Where:** `REPORT_3.1.md:6` ("no employer attributes job cuts to AI"); `:701` ("**No
  evidence**: no employer statement attributes a cut to AI"); `:741-742` ("The Cleveland Fed's
  survey of Fourth District firms was identified but not re-read, and no figure from it is used").
- **Problem:** The claim rests on public statements by named employers and, as section 9 says, on
  no layoff notices. The Federal Reserve Bank of Cleveland, whose district includes Cincinnati,
  published survey results on 23 November 2026, before the report's information date of
  30 November. Its firms report AI reducing employment or hiring at a non-trivial rate. A Fed
  regional economist reading the summary would raise this first. The absence of a named-employer
  statement is real, but the sentence reads as a statement about the region's employers in general.
- **Evidence:** Hillier, Huettner and Isler, "SORCE Insights: 2026 Update on Employment Conditions
  and Outlook for Fourth District Firms", Cleveland Fed District Data Brief, 23 November 2026
  (survey fielded 29 October to 5 November 2026; AI question n = 186). As read from the brief's
  web page: 12% of firms said AI is reducing employment or hiring, 10% that it is increasing
  employment, 52% that it is transforming their workforce and 51% no impact (several answers
  allowed); the share citing AI automation as an important factor restraining hiring plans rose
  from 8% to 23%; in the March and September 2026 surveys over 85% reported no change in overall
  staffing from AI. The Cleveland District section of the Beige Book of 25 November 2026 reports
  firms "using AI to limit hiring amid soft demand". These are district figures, not metro figures,
  self-reported by a non-random panel, and the numbers above should be confirmed against the PDF.
- **Fix:**
  1. Opening sentence: "no named employer here has attributed a job cut to AI; in a Cleveland Fed
     survey of the wider district in late 2026, 12% of firms said AI was reducing their employment
     or hiring."
  2. Attribution row at `:701`: "**No named-employer evidence**; district survey evidence of some
     reduced hiring (Cleveland Fed, November 2026)."
  3. Read the brief in full, add it to section 4 next to the Census BTOS figures with its sample,
     dates and geography, and add it to the vintage table and the leading indicators (the 23% figure
     is a natural bear-case signal).
  4. Remove `:741-742` or replace it with what was read.

### F3. "Rule out" is stated with the detection threshold, not an interval

- **Severity / type / dimension:** Moderate / Inference / Uncertainty and power
- **Where:** `REPORT_3.1.md:59-60` ("though the test can rule out only a large effect");
  `:63-65`; `:698` ("cannot detect a fall smaller than about 17% to 23%").
- **Problem:** The minimum detectable effect describes the design before the data are seen. What
  the data rule out depends on the estimate. For a reader, "rule out" means an interval. The report
  gives none, so the headline uses the right words with the wrong number.
- **Evidence:** Using the report's own standard deviation from `data/h1_power_3_1.csv` and
  Cincinnati's estimate, the one-sided 95% lower bound is estimate − 1.645 × SD:

  | Measure | Estimate | SD | Lower bound | Relative fall ruled out |
  |---|---|---|---|---|
  | Language-model exposure | +0.010 | 0.095 | −0.146 | larger than 13.6% |
  | GPT exposure | +0.014 | 0.088 | −0.131 | larger than 12.2% |
  | Observed use | +0.029 | 0.091 | −0.120 | larger than 11.3% |
  | AI applicability | −0.044 | 0.089 | −0.191 | larger than 17.4% |

  The diluted national effect (9% to 12%, `data/h1_dilution_3_1.csv`) lies inside every interval,
  so the report's conclusion stands. The SD is the spread of random industry groupings; it omits
  QWI's own error (F13), so these bounds are if anything too narrow.
- **Fix:** Add the table to the precision paragraph (`:261-272`) and `data/h1_power_3_1.csv`. Key
  finding 2: "the data rule out a relative fall larger than about 11% to 17%; an effect of the
  national size, diluted to about 9% to 12% at industry level, is not ruled out." Keep the 17% to
  23% as the design's detection threshold in the methods.

### F4. The dilution estimate mixes scales, populations and stock with flow

- **Severity / type / dimension:** Moderate / Method / Measurement validity
- **Where:** `REPORT_3.1.md:64-65`, `:273-279`; `scripts/analyze_review_3_1.py:102-131`
  (`dilution_table`).
- **Problem:** The 9% to 12% figure is a useful first sizing and is labeled an approximation. Four
  choices could move it, and the reader is told about only one (linearity):
  1. Occupations are cut into thirds (`weighted_thirds`, k = 3). The national study groups
     occupations by exposure quintile, so its exposed-versus-unexposed gap is wider than a
     thirds-based gap. Using thirds makes the factor larger and the implied industry effect larger.
  2. Weights are all national employment (occupations from May 2025 OEWS, industries from May
     2022), not young hires, whose occupational mix differs.
  3. The national 19% is a shortfall in the employment stock of 22-to-25-year-olds. The test
     measures the hire flow of 22-to-24-year-olds. A stock shortfall that builds over three years
     does not map one-to-one onto a hire rate.
  4. Linearity in exposure scores whose zero point is arbitrary (the Felten score is standardized).
- **Evidence:** `data/h1_dilution_3_1.csv`: factors 0.59, 0.52, 0.50, 0.46 from tercile and third
  means. Unverified in direction for items 2 and 3, because the staffing-pattern file is not in
  the repository.
- **Fix:** List all four assumptions at `:278-279`. Point to the headcount check (`:301-304`) as
  the closer like-for-like test of a stock effect, and report its detection threshold beside the
  hires figure. When the staffing-pattern file is reachable, run `run_exact_dilution()` with
  quintiles as well as thirds.

### F5. The chance rate for the new peer rule is understated, and other survey ranks carry no range

- **Severity / type / dimension:** Moderate / Method / Uncertainty and benchmarks
- **Where:** `REPORT_3.1.md:368-371` ("7 of 40 stand out, about what chance alone would give");
  `CALCULATIONS.md` 3.1 row ("chance gives about 20 and 8"); `scripts/analyze_review_3_1.py:195-196`;
  `REPORT_3.1.md:906-909` ("ranks from survey estimates are reported with the range...");
  `scripts/analyze_review_3_1.py:249` ("covariance ignored: conservative").
- **Problem:**
  1. With 19 peers, a 20th value from the same distribution falls below the k-th smallest peer with
     probability k / 20. The interpolated 10th percentile sits at the 2.8th smallest value, so the
     chance of falling outside the 10th to 90th percentile is about 2 × 2.8 / 20 = 28%, or about
     11 of 40, not 8. For the interquartile rule it is about 2 × 5.5 / 20 = 55%, or 22 of 40. The
     conclusion (exploratory) is stronger, not weaker, but the stated chance rates are wrong. The
     40 comparisons are also not independent (women and men mirror each other).
  2. The Benjamini-Hochberg check tests Cincinnati against the peer median as a fixed number, using
     only Cincinnati's standard error. With real differences between metros, this flags values
     that are ordinary among peers. That is why women, men and the top pay fifth on the observed-use
     measure are flagged by it while lying inside the peer range.
  3. The methods say ranks from survey estimates carry a range, but only the ACS access ranks and
     the Black-White gap do. OEWS exposure ranks (`:333-338`), the CES job-growth rank (`:52`,
     `:202`, preliminary data), the Google Trends rank (`:100`, `:461`, a sampled index) and the
     hiring ranks (`:238`) carry none.
  4. For the Black-White gap, both gaps are measured against the same all-worker share, so their
     covariance is negative. Ignoring it understates the standard error of their difference: the
     comment "conservative" has the direction reversed, and the 1st-to-10th range is somewhat too
     narrow (magnitude unverified).
- **Fix:** Correct the chance rates in the report, `CALCULATIONS.md` and the trace. Describe the
  median test as "differs from the peer median" only, as `:377-378` already does for women.
  Either add ranges for OEWS, CES and Trends ranks or narrow the methods sentence to the ranks that
  have them. Compute the Black-White gap's standard error from the replicate weights directly.

### F6. "One difference holds on both measures": the data show two

- **Severity / type / dimension:** Moderate / Error / Measurement (H17)
- **Where:** `REPORT_3.1.md:371-373`: "One difference holds on both measures, outside the peer
  range and on a test against the peer median: workers without college..."; `:375-376` calls the
  Black-White gap "not firm".
- **Problem:** White workers also meet both rules on both measures. Their share of exposed jobs is
  closer to the all-worker share than in peer metros. That is the main reason Cincinnati's
  Black-White gap is the smallest of the 20. Calling one component firm and the gap it drives "not
  firm" without saying so will confuse a careful reader. The error does not touch a key finding.
- **Evidence:** `data/h17_peer_rule_3_1.csv`, `both_flag` is True for four rows: language-model
  White (gap +1.2 against peers' 10th to 90th percentile +2.0 to +5.0, q < 0.001), language-model
  No college, observed-use White (+1.1 against +1.2 to +3.2, q = 0.056) and observed-use No college.
  `tests/test_study_3_1.py:122-123` asserts exactly these four, so the test and the text disagree.
- **Fix:** "Two differences hold on both measures... workers without college are a little less
  under-represented in exposed jobs than elsewhere, and White workers a little less
  over-represented. The second is why the Black-White gap is small here, though its rank is
  uncertain." Add a text check to the test.

### F7. Disclosure: structure adequate, but nothing stops release with placeholders

- **Severity / type / dimension:** Moderate / Presentation / Independence, review and disclosure
- **Where:** `REPORT_3.1.md:16-31`; the same block in `docs/index.html` (built page, in the
  "About this report" section); `output/AI_and_Greater_Cincinnati_3.1.pptx` (no disclosure text
  found in the slides).
- **Problem:** The section has the six items a Brookings reader expects. The bracketed facts are
  for the author and must be filled before publication; that is not a defect of the method. Three
  things remain. (a) No test fails while "[TO FILL" or "[TO CONFIRM" remains, and the built web
  page already contains them, so a merge to the published branch would publish them. (b) The deck,
  which is what a Chamber or Catalyst audience will see, carries no disclosure. (c) The only review
  so far is by an agent configured in the author's own repository. The text says it is automated,
  which is honest, but it is not independent review and should say so.
- **Fix:** Add a test in `tests/test_study_3_1.py` that fails if either marker appears in
  `REPORT_3.1.md`, `docs/index.html` or the deck text. Add a one-slide "About this report" to the
  deck. In the Review line add: "This automated review is not independent review." Before release,
  send the draft to one labor economist and one regional practitioner and log their comments in
  `AUDIT.md`.

### F8. The CAIC note is still a 1.0 derivative that contradicts 3.x findings

- **Severity / type / dimension:** Moderate / Presentation / Policy relevance (CAIC 3 Es)
- **Where:** `docs/caic-framework.html`, linked from `docs/index.html:249` as the companion note
  for the Catalyst. It is "Derived from AI and the Greater Cincinnati Labor Market" and dated
  "November 2026"; it says "Seven of the ten cannot be measured from public data at all", listing
  "education-system readiness" and "government adoption"; it quotes 1.0 figures (exposure "+0.703
  SD in the top wage quintile", "41.4% in occupations with no measured AI task overlap").
- **Problem:** The two errors the 3.0 review named are fixed: the 98% reading is replaced and the
  byline instruction is gone. But the note now sits beside a 3.1 report whose findings 12 and 13
  measure school and government AI policy from public records. A Catalyst reader sees the study say
  one thing and its companion note another. The note also has no mapping of indicators to the
  Catalyst's three Es (engage, educate, enable), which is what the Catalyst can adopt.
- **Fix:** Rebuild the note from 3.1: one row per Catalyst metric, the E it serves, the study's
  indicator, definition, source, cadence and 3.1 baseline value. Mark the metrics that 3.1 now
  measures (school and government policy, broadband, community meetings) and keep "Baseline TBD"
  only where nothing public exists. Keep the current page at a dated path.

### F9. Scope: still one report with 15 numbered findings

- **Severity / type / dimension:** Moderate / Presentation / Question and scope
- **Where:** `REPORT_3.1.md:46-133`; `:139-143`; `:450-454`.
- **Problem:** The split into "The labor-market answer" (1 to 7) and a "Companion tracker" (8 to 15)
  helps. The 3.0 review's fix was two pieces. One document still leads with 15 numbered findings,
  and the implications (`:865-887`) mix both. Major in 3.0; the regrouping lowers it to moderate.
- **Fix:** Publish the tracker (findings 8 to 15, sections 5 to 7) as its own page with its own
  summary, or at least number the tracker findings separately (T1 to T8) and limit the summary
  sentence and the board on the web page to the labor-market answer.

### F10. "No sign yet of an AI productivity gain" (open from 3.0 F8)

- **Severity / type / dimension:** Moderate / Inference / Causal claims
- **Where:** `REPORT_3.1.md:414-415`, `:708`, `:807-808`; the deck carries the same sentence.
- **Problem and fix:** Unchanged from 3.0. Two years of volatile county GDP, ending in 2024, cannot
  show an AI effect either way. Use the 3.0 review's wording and take the figure out of the
  Acemoglu paragraph.

### F11. Data-center jobs counted in NAICS 518210 only (open from 3.0 F9)

- **Severity / type / dimension:** Moderate / Measurement / Coverage
- **Where:** `REPORT_3.1.md:108-109`, `:530-534`.
- **Problem and fix:** The text still does not say the count is a lower bound or why. Add one
  sentence and the construction-employment check named in the 3.0 review.

### F12. Benchmark updated, but no engagement with the other reading (partly fixed from 3.0 F10)

- **Severity / type / dimension:** Moderate / Currency / Literature
- **Where:** `REPORT_3.1.md:178-183` now cites the August 2026 figure and its descriptive caveat.
  No mention of the Yale Budget Lab and Brookings analysis, Humlum and Vestergaard, or the New York
  Fed's regional surveys (searched the report; none found).
- **Fix:** Add the "How this compares" box from the 3.0 review, now with the Cleveland Fed results
  (F2).

### F13. The chance band omits QWI's own error (open from 3.0 F11)

- **Severity / type / dimension:** Moderate / Method / Uncertainty
- **Where:** `REPORT_3.1.md:238` (column "Range chance produces (10th–90th percentile)"); no
  mention of noise infusion or imputation in section 9.
- **Fix:** As in 3.0: rename the column "80% range from random groupings of industries", add a
  small-cell check, and note the omitted error source. This also widens the bounds in F3.

### F14. Job-posting measures unchanged (open from 3.0 F12)

- **Severity / type / dimension:** Moderate / Coverage / Selection bias
- **Where:** `REPORT_3.1.md:422-428`. The radius appears only in the vintage table (`:948`), not
  beside the 7.8-per-100,000 figure; the private BPC rank remains in the body with its caveat.
- **Fix:** As in 3.0.

### F15. Institutional registers: one coder, no verification contact (open from 3.0 F13)

- **Severity / type / dimension:** Moderate / Method / Measurement
- **Where:** `REPORT_3.1.md:899-901`; `:875-876` still names six districts with "nothing findable
  after the deadline".
- **Fix:** As in 3.0, with the author's go-ahead for any contact.

### F16. Outlook leans on commentary read second-hand (open from 3.0 F14)

- **Severity / type / dimension:** Moderate / Presentation / Literature
- **Where:** `REPORT_3.1.md:756-822`; `:746-749`. Also: `:748-749` says Klein's February 2026
  episode was "read only in a machine summary", yet `:790-791` cites a remark from that episode
  (productivity gains "partly an illusion"). The repository does not say how that remark was read.
- **Fix:** As in 3.0. Drop the February episode remark or read the transcript.

### F17. Reproducibility gaps (open from 3.0 F15)

- **Severity / type / dimension:** Moderate / Method / Reproducibility
- **Where:** No `requirements.txt`, `pyproject.toml`, `Makefile`, run-all script or `.github/`
  workflow at the repository root; tests still check `data/` against published figures only.
- **Fix:** As in 3.0. The new analysis script is a good model: it reads only `data/` and writes a
  trace.

### F18. Electricity prices: partial coverage, nominal, one window (open from 3.0 F16)

- **Severity / type / dimension:** Moderate / Method / Measurement
- **Where:** `REPORT_3.1.md:104-107`, `:473-497`.
- **Fix:** As in 3.0.

### F19. Peer counts still shift (open from 3.0 F17)

- **Severity / type / dimension:** Minor / Presentation / Benchmarks
- **Where:** `REPORT_3.1.md:161` ("19 peers"); `:238` ("Median of Chamber peers", computed over 18
  with data, `CALCULATIONS.md` 3.1 row and `data/h1_power_3_1.csv` `n_peers` = 18; "rank ... of 19"
  counts Cincinnati); `:250` ("31 other metros"); `:71`, `:343` ("33 metros"); figure 2 source
  ("32 metros in the three peer sets").
- **Fix:** As in 3.0, and say "the 18 Chamber peers with data" in the hiring table.

### F20. "38% highly exposed" has no benchmark (open from 3.0 F18)

- **Severity / type / dimension:** Minor / Presentation / Benchmarks
- **Where:** `REPORT_3.1.md:72-73`, `:350-352`.
- **Evidence:** `data/h17_exposure_by_group.csv` (all workers, language-model measure): Cincinnati
  38.4%, 5th lowest of 20; peer median 39.8%; range 35.6% (Dayton) to 47.5% (Raleigh).
- **Fix:** "38%, against a peer median of about 40%."

### F21. Several "as of" dates (open from 3.0 F19)

- **Severity / type / dimension:** Minor / Presentation / Provenance
- **Where:** `REPORT_3.1.md:4` ("December 2026"), `:13-14` ("as of 30 November 2026"), `:692`
  (searches run 11 December 2026).
- **Fix:** As in 3.0. If F2 is adopted, the 23 and 25 November Fed releases fall inside the stated
  date.

### F22. Small wording and pointer errors

- **Severity / type / dimension:** Minor / Presentation / Consistency
- **Where and fix:**
  - `REPORT_3.1.md:41-42`: "Each change is listed in `AUDIT.md`, Part 0." The 3.1 changes are in
    the new "Version 3.1" section, not Part 0. Correct the pointer (also on the web page).
  - `REPORT_3.1.md:375-376`, `:612`: "could rank anywhere from" describes a 90% range. Say "in 9
    of 10 simulations, between".
  - `REPORT_3.1.md:869`: "the problem is young people's hiring in general" keeps a trace of the
    3.0 wording that F3 of that review asked to narrow. Say "most of the fall in young people's
    hiring is not concentrated in AI-exposed work".

---

## What a serious study would add

1. **An interval and an equivalence reading** for the hiring test (F3), from `data/h1_power_3_1.csv`.
   Effort: hours.
2. **Hire rates per resident aged 22 to 24**, from Census population estimates by age, when the
   download is reachable (listed as not completed). Effort: hours.
3. **The exact dilution share** from the national May 2022 staffing patterns, by quintile and by
   third (F4). `run_exact_dilution()` already exists. Effort: hours, once the file is reachable.
4. **The Cleveland Fed's district evidence** (F2): the SORCE brief and Beige Book, read in full,
   cited beside BTOS, and tracked as a leading indicator. Effort: hours.
5. **Occupation-level evidence pooled across metros** with a random-effects estimate so Cincinnati
   borrows strength from peers (as in the 3.0 review). Effort: days.
6. **Layoff notices** (Ohio and Kentucky WARN lists), coded for stated cause. Effort: a day per
   quarter.
7. **Event-study chart with bands** for the hiring test (figure 15 still has none). Effort: hours.
8. **Two outside readers** before release, logged in `AUDIT.md` (F7). Effort: two to three weeks
   elapsed.
9. **A CAIC indicator annex** mapping each metric and each E to a defined 3.1 indicator and
   baseline (F8). Effort: a day.
10. **A release guard and archive**: a test that blocks unfilled placeholders, pinned
    requirements, CI and a DOI-archived release (F7, F17). Effort: hours.

## Claim map (key findings, as worded in 3.1)

| # | Claim as worded | Strength | Evidence | Supported at that strength? |
|---|---|---|---|---|
| Summary | Hiring held up here "as far as the test can detect, while it fell behind in most peers"; "no employer attributes job cuts to AI" | Asserts contrast; asserts absence | QWI DDD; employer statements | First clause yes; contrast no (F1); second clause incomplete (F2) |
| 1 | Job growth is ordinary, not slow | Asserts | CES, registered rank rule | Yes; rank has no range (F5) |
| 2 | No detectable narrowing; test rules out only a large effect; most peers fell behind | No evidence (worded correctly) plus contrast | QWI DDD, 4 measures, power file | Null wording yes; "rule out" needs an interval (F3); peer contrast overstated (F1) |
| 3 | Young hiring fell across the board; not concentrated in exposed work | Asserts pattern | QWI hires by tercile (−8.9%, −16.1%, −11.3%, recomputed) | Yes |
| 4 | Exposure average; rise with pay national | Asserts | OEWS, 4 measures | Yes; ranks lack ranges (F5) |
| 5 | Most exposed are women, graduates, best-paid; 38% highly exposed | Asserts (exposure, not harm) | ACS 2024, replicate SEs | Yes; needs benchmark (F20); body miscounts firm differences (F6) |
| 6 | Assistants widely used; agents mostly announced | Asserts | Register, BTOS, AEI | Yes, with the evidence rule |
| 7 | Builds less AI than it trains for; 58% of gap is mix | Asserts | Patents, HERD, IPEDS, shift-share | Yes |
| 8 | Public AI community steady, smaller than peers' | Asserts | Platforms, organizer data | Yes, as early indicators |
| 9 | Duke Energy Ohio prices rose twice as fast | Asserts | EIA 861 | Yes for full-service, nominal, 2023-25 (F18) |
| 10 | Data centers: investment, little employment | Asserts | QCEW 518210, agreements | Likely; lower bound (F11) |
| 11 | Access typical of peers, uneven inside | Asserts | ACS B28001/2, rank ranges | Yes; confirmed under the 10th-90th rule |
| 12 | Schools moved fastest | Asserts | Register | Yes, as "found" (F15) |
| 13 | Governments budget for AI, no published staff rules | "None found" | Register | Yes |
| 14 | Three of six hospital systems use AI with patients | Asserts | Systems' own records | Yes |
| 15 | Regional organizations do not measure effects | "None found" | Searches 11 Dec | Yes, as "none found" |
| Body | No sign yet of an AI productivity gain | Asserts | County GDP 2022-24 | No (F10) |

## Carry-over from the review of 3.0

| 3.0 finding | Status in 3.1 | Evidence |
|---|---|---|
| F1 (Critical) detection threshold and null headline | **Fixed** for the threshold and the headline; residual issues are new F1 and F3 | `REPORT_3.1.md:59-65`, `:261-272`, `:698`, `:851`; `CALCULATIONS.md` 3.1 rows; `data/h1_power_3_1.csv`; figure 2 retitled (`scripts/make_figures_3_1.py:94`); tests pass |
| F2 (Major) industry-level dilution | **Partly fixed**: sized by approximation; exact share not run (download blocked); ACS test given more weight | `REPORT_3.1.md:273-279`, `:253-254`, `:732-735`; `data/h1_dilution_3_1.csv`; see F4 |
| F3 (Major) "not an AI problem" | **Mostly fixed**: key finding and body reworded with the AI-wide caveat; hire rates not done (download blocked); trace remains in Implications | `REPORT_3.1.md:66-68`, `:314-320`, `:730-731`, `:869` (F22) |
| F4 (Major) peer rule and ranks | **Partly fixed**: 10th-90th rule, BH check, exploratory label, dated amendment, ranges for ACS access and Black-White gap; chance rates misstated and other survey ranks still bare | `PREREGISTRATION_3.0.md:153`; `REPORT_3.1.md:367-378`, `:611-613`, `:906-909`; see F5, F6 |
| F5 (Major) scope | **Partly fixed**: findings regrouped, tracker heading added; still one report with 15 findings | `REPORT_3.1.md:48`, `:91-94`, `:450-454`; see F9 |
| F6 (Major) no "about this report" | **Partly fixed**: structure in place; placeholders to fill; no guard; deck lacks it; no outside reader | `REPORT_3.1.md:16-31`; see F7 |
| F7 (Major) CAIC page | **Partly fixed**: 98% reading and byline note corrected with a dated note; page still 1.0-based, no 3 Es annex | `docs/caic-framework.html` (footer correction, metric 9 row); see F8 |
| F8 productivity claim | **Open** | `REPORT_3.1.md:415`, `:708`, `:807-808` |
| F9 data-center count | **Open** | `REPORT_3.1.md:530-534` |
| F10 superseded benchmark | **Partly fixed**: 19% cited with caveat; no comparison box | `REPORT_3.1.md:181-183` |
| F11 chance band | **Open** | `REPORT_3.1.md:238` |
| F12 job postings | **Open** | `REPORT_3.1.md:422-428` |
| F13 registers | **Open** | `REPORT_3.1.md:899-901`, `:875-876` |
| F14 outlook sources | **Open** | `REPORT_3.1.md:756-822` |
| F15 reproducibility | **Open** | repository root |
| F16 electricity | **Open** | `REPORT_3.1.md:473-497` |
| F17 peer counts | **Open** | see F19 |
| F18 38% benchmark | **Open** | `REPORT_3.1.md:72`, `:350` |
| F19 "as of" dates | **Open** | `REPORT_3.1.md:4`, `:13-14`, `:692` |
| Serious-study item 5 (leading indicator in detectable terms, 3.0 F1 fix 5) | **Fixed** | `REPORT_3.1.md:851` |
| Serious-study item 7 (event-study bands) | **Open** | `REPORT_3.1.md:299` (figure 15 unchanged) |

## Sources consulted

- Hillier, Huettner and Isler, "SORCE Insights: 2026 Update on Employment Conditions and Outlook
  for Fourth District Firms", Cleveland Fed District Data Brief, Federal Reserve Bank of Cleveland,
  23 November 2026. Web page read through an automated page summary; PDF not read; figures to be
  confirmed. https://www.clevelandfed.org/publications/cleveland-fed-district-data-brief/2026/cfddb-20261123-sorce-insights-update-on-employment-conditions-and-outlook-for-fourth-district-firms
- Federal Reserve Bank of Cleveland, Beige Book, Fourth District section, 25 November 2026. Web
  page read through an automated page summary.
  https://www.federalreserve.gov/monetarypolicy/beigebook202611-cleveland.htm
- Stanford Digital Economy Lab, "Canaries in the Coal Mine?" pages. Search listing only, checked for
  a revision after August 2026; none found. https://digitaleconomy.stanford.edu/news/canariesaug26/
- The Budget Lab at Yale, "What we do and don't know about how AI is affecting the labor market".
  Search listing only; not read.
  https://budgetlab.yale.edu/research/what-we-do-and-dont-know-about-how-ai-affecting-labor-market
- Sources listed in `reviews/critique-v3.0.md` were not re-read for this review.
