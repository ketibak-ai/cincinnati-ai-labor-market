# Critique of version 3.1: AI and Greater Cincinnati: Work, Institutions and Daily Life

| | |
|---|---|
| Version reviewed | 3.1 as it now stands (`REPORT_3.1.md`, `PREREGISTRATION.md` and `PREREGISTRATION_3.0.md` with its 11 December 2026 amendment row, `docs/index.html`, `docs/caic-framework.html`, the 3.1 deck) |
| Commit | `f4991da` on branch `study-3.1` ("3.1: soften the peer contrast and cite the Cleveland Fed district survey"). Commits since the first run of this review: `de7d9fe`, `171581b`, `b4e8348`, `f4991da` |
| Date of review | 14 December 2026 (second run; the first run, on 11 December 2026, reviewed commit `5122ec8`) |
| Standard | Brookings Metro policy report (see `.claude/agents/research-critic.md`) |
| Reviewer | `research-critic` agent, re-run on the corrected 3.1 |
| Read | The diff from `5122ec8` to `f4991da` in full: `REPORT_3.1.md`, `AUDIT.md` (Version 3.1 section), `CALCULATIONS.md` (3.1 rows), `docs/index.html`, `scripts/make_figures_3_1.py`, `scripts/build_page_3_1.py`, `scripts/make_deck_3_1.js`, `scripts/analyze_review_3_1.py`, `tests/test_study_3_1.py`, `output/review_3_1_trace.txt`; figure 2 as rebuilt (`docs/figures/fig02_hiring_test_3_1.png`); the text of every slide of `output/AI_and_Greater_Cincinnati_3.1.pptx` (extracted from the slide XML); `README.md` (3.1 section); `PREREGISTRATION.md` H1 decision rule (lines 143-150); `data/h1_ddd.csv` (recomputed); the Cleveland Fed brief (PDF, see Sources) |
| Not read | Raw files that are gitignored; the staffing-pattern and population files that could not be downloaded from this environment (listed in `REPORT_3.1.md` section 9). Findings carried over unchanged were not re-examined beyond checking that their text is still present. |
| Tests | `tests/test_study.py` 16 of 16, `tests/test_study_2_1.py` 24 of 24, `tests/test_study_3_0.py` 18 of 18, `tests/test_study_3_1.py` 11 of 11 (two new checks: `test_peer_rule_counts`, `test_cleveland_fed_cited`). All 69 pass, run with `python3 -I` on 14 December 2026. |

## Verdict

The two major findings of the first run are fixed. The report no longer sets Cincinnati against
"most peers": it says the peers lean negative as a group and gives the counts, and those counts
(9 of 31, 4 of 18) recompute exactly from `data/h1_ddd.csv` and are now tested. The Cleveland Fed
district survey is cited with the right figures, sample, dates and geography, in the summary, the
attribution table, section 4, section 9, the vintage table and the sources; every number checks
against the brief's PDF. No Critical or Major finding remains. The fixes introduced two moderate
problems in one paragraph: "most single peers, like Cincinnati, show no change their own test can
detect" is wrong for 23 of 31 peers on one measure, and "the full pre-registered rule" describes a
stricter rule than the one registered. A Brookings Metro editor would still not take it as it
stands. The three changes that matter most now: one outside reader before release (F7), an
interval for what the hiring test rules out (F3), and a scope and companion note the Catalyst can
use (F8, F9).

## What already meets the bar

- The power calculation is done the right way, stored in `data/h1_power_3_1.csv`, documented in
  `CALCULATIONS.md` and checked by `tests/test_study_3_1.py`.
- The peer contrast is now stated at the strength the data support, with counts, in the report,
  page, figure and deck, and a test recomputes the counts from `data/` and blocks the old wording
  (`tests/test_study_3_1.py:92-112`).
- The Cleveland Fed survey is reported with its sample size, field dates, geography, the
  multiple-answer caveat and the limit that no metro figure exists (`REPORT_3.1.md:395-401`).
  Section 9 says what the brief does not describe (`:751-753`).
- "About this report" is complete: a disclosed unpaid volunteer role with the Cincinnati AI
  Catalyst, no funding, no outside reader yet (said plainly), the use of AI tools, and a
  corrections route (`REPORT_3.1.md:16-27`). No placeholder remains in the report or the page.
- The report states plainly that Cincinnati's favorable position is "suggestive, not firm" and gives
  the probability under the peer median (`REPORT_3.1.md:268-272`).
- The peer-rule change is logged as a dated amendment, and every 3.1 change, including those made
  after the first run of this review, is listed in `AUDIT.md`.

## Findings

| ID | Severity | Type | Dimension | Summary | Status |
|---|---|---|---|---|---|
| F1 | Major | Inference | Benchmarks and causal claims | The contrast with peers was stronger than the study's own rule supports | **Fixed** |
| F2 | Major | Inference | Currency and coverage | "No employer attributes job cuts to AI" omitted a Cleveland Fed survey | **Fixed** |
| F3 | Moderate | Inference | Uncertainty | "Rule out" is stated with the detection threshold, not with an interval | Open |
| F4 | Moderate | Method | Measurement validity | The dilution estimate mixes scales, populations and stock with flow | Open |
| F5 | Moderate | Method | Uncertainty and benchmarks | Chance rates now right; other survey ranks still carry no range | Partly fixed |
| F6 | Moderate | Error | Measurement | "One difference holds on both measures": the data show two | **Fixed** |
| F7 | Moderate | Presentation | Disclosure | Placeholders filled; deck has no disclosure; no outside reader yet | Partly fixed |
| F8 | Moderate | Presentation | Policy relevance (CAIC) | The CAIC note is still a 1.0 derivative that contradicts 3.x findings | Open |
| F9 | Moderate | Presentation | Question and scope | Still one report with 15 numbered findings | Open |
| F10 | Moderate | Inference | Causal claims | "No sign yet of an AI productivity gain" | Open |
| F11 | Moderate | Measurement | Coverage | Data-center jobs counted in NAICS 518210 only | Open |
| F12 | Moderate | Currency | Literature | Cleveland Fed now engaged; work that reads the evidence differently still is not | Partly fixed |
| F13 | Moderate | Method | Uncertainty | Chance band omits QWI error and keeps its loose label | Open |
| F14 | Moderate | Coverage | Selection bias | Job-posting measures unchanged | Open |
| F15 | Moderate | Method | Measurement | Institutional registers: one coder, no verification contact | Open |
| F16 | Moderate | Presentation | Literature | Outlook leans on commentary read second-hand | Open |
| F17 | Moderate | Method | Reproducibility | No pinned environment, one-command rebuild, CI or archived release | Open |
| F18 | Moderate | Method | Measurement | Electricity price comparison: partial coverage, nominal, one window | Open |
| F23 | Moderate | Error | Benchmarks | "Most single peers, like Cincinnati, show no change their own test can detect": 23 of 31 do on one measure | New |
| F24 | Moderate | Method | Benchmarks and pre-registration | "The full pre-registered rule" is stricter than the rule as registered; the peer count depends on the reading | New |
| F19 | Minor | Presentation | Benchmarks | Peer counts still shift (18, 19, 31, 32, 33), now inside figure 2 as well | Open |
| F20 | Minor | Presentation | Benchmarks | "38% highly exposed" still has no benchmark | Open |
| F21 | Minor | Presentation | Provenance | Several "as of" dates | Open |
| F22 | Minor | Presentation | Consistency | Small wording and pointer errors; check counts out of date in README and deck | Partly fixed |
| F25 | Minor | Presentation | Consistency | "At or near the favorable end ... on every one" against "three of four" | New |
| F26 | Minor | Presentation | Provenance and balance | Cleveland Fed survey: one balancing figure omitted, labels, deck and indicator gaps | New |

Counts for 3.1 as it now stands (open and partly fixed findings): **Critical 0, Major 0,
Moderate 17, Minor 6.** First run: Critical 0, Major 2, Moderate 16, Minor 4. Fixed since: F1, F2,
F6. New: F23, F24, F25, F26.

---

### F1. The contrast with peers (fixed)

- **Severity / type / dimension:** Major / Inference / Benchmarks and causal claims. Status: fixed.
- **Where it was:** summary, key finding 2, the section 3 subhead, the bull case, figure 2 title,
  the page board and the deck.
- **What changed:**
  - `REPORT_3.1.md:6`: "while peer metros as a group lean the other way".
  - `:58-59`: "Across the peer metros taken together it leans negative, but only 4 of the
    Chamber's 18 peers meet this study's own definition of a narrowing entry door."
  - `:247-251`: subhead "Taken together, the peers lean negative", with "9 of the 31 and 4 of the
    Chamber's 18 peers with data show a narrowing entry door".
  - `:837-838` (bull case): "it sits at the favorable end of its peers on three of four measures".
  - Figure 2 (`scripts/make_figures_3_1.py:93-94`): title "Peer metros taken together lean
    negative. Cincinnati shows no change the test can detect."; subtitle "Only 9 of 31 peers meet
    the study's rule for a narrowing." The PNG in `docs/figures/` matches the script.
  - Page: lead sentence, board label "peer metros lean negative as a group"
    (`scripts/build_page_3_1.py:121`), and the section 3 paragraph match the report
    (`docs/index.html:65-66`, `:115`).
  - Deck: summary notes, work-slide title, bull-case bullet and notes
    (`scripts/make_deck_3_1.js:119`, `:150`, `:465`, `:473`); the built pptx carries them
    (slides 6 and 30).
  - `tests/test_study_3_1.py:92-112` recomputes the counts and fails on the old phrases.
- **Evidence:** Recomputed with `python3 -I` from `data/h1_ddd.csv` (HirN, A03, tercile; 31
  comparison metros). Metros meeting "DDD at or below −0.05 and below its own permutation 10th
  percentile" on 0, 1, 2, 3, 4 measures: 8, 14, 3, 5, 1. On two or more: 9 of 31; of the 18
  Chamber peers with data, 4. "Three of four measures": Cincinnati's rank from the bottom among
  itself and the 18 peers is 14, 18, 18, 19 of 19 (language-model, GPT, observed use, AI
  applicability). Both statements are accurate and consistent across report, page, chart and deck.
- **Residual:** two new problems in the subhead paragraph (F23, F24) and one consistency slip
  (F25). None restores the overstatement.

### F2. Cleveland Fed district survey (fixed)

- **Severity / type / dimension:** Major / Inference / Currency and coverage. Status: fixed.
- **What changed:** summary (`REPORT_3.1.md:6`): "no named employer here attributes job cuts to AI,
  though 12% of firms in a Cleveland Fed survey of the wider district say AI is reducing their
  employment or hiring". New paragraph "Effect on jobs, as firms report it" (`:395-401`). Attribution
  row (`:711`): "**No named-employer evidence** ... 12% of firms said AI was reducing their
  employment or hiring". Section 9 bullet (`:751-753`) replaces "identified but not re-read". Vintage
  table row (`:951`) and sources (`:981-983`). The page carries the same text (`docs/index.html:65`,
  `:141`, `:204`, `:210`); the deck carries it in the summary notes and as "No named employer" on
  the attribution slide (slide 27). `tests/test_study_3_1.py:115-121` checks the wording.
- **Evidence:** Checked against Hillier, Huettner and Isler, "SORCE Insights: 2026 Update on
  Employment Conditions and Outlook for Fourth District Firms" (PDF, dated 11.23.2026). Every figure
  in the report matches: n = 186 for the AI question; 12% reducing employment or hiring, 10%
  increasing employment, 52% transformative effect on the workforce, 51% no impact; question
  "Choose as many as apply"; fielded 29 October to 5 November 2026; AI automation as a factor
  restraining hiring plans "from 8 to 23 percent" between the 2025 and 2026 surveys, from the
  question "What are the three most important factors, if any, restraining your hiring plans?";
  district "Ohio, western Pennsylvania, eastern Kentucky, and the northern panhandle of West
  Virginia"; the brief does not describe how firms are selected. The 12% figure is stated the same
  way in the report, page and deck notes.
- **Residual:** smaller points of balance and labeling (F26). The Beige Book of 25 November 2026
  and a leading-indicator row are not added (see F26 and "What a serious study would add").

### F3. "Rule out" is stated with the detection threshold, not an interval

- **Severity / type / dimension:** Moderate / Inference / Uncertainty and power. Status: open.
- **Where:** `REPORT_3.1.md:55-56` ("though the test can rule out only a large effect");
  `:59-62`; `:708` ("cannot detect a fall smaller than about 17% to 23%").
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
  so the report's conclusion stands. The SD omits QWI's own error (F13), so these bounds are if
  anything too narrow.
- **Fix:** Add the table to the precision paragraph (`:261-272`) and `data/h1_power_3_1.csv`. Key
  finding 2: "the data rule out a relative fall larger than about 11% to 17%; an effect of the
  national size, diluted to about 9% to 12% at industry level, is not ruled out." Keep the 17% to
  23% as the design's detection threshold in the methods.

### F4. The dilution estimate mixes scales, populations and stock with flow

- **Severity / type / dimension:** Moderate / Method / Measurement validity. Status: open.
- **Where:** `REPORT_3.1.md:61-62`, `:273-279`; `scripts/analyze_review_3_1.py:102-131`
  (`dilution_table`).
- **Problem:** The 9% to 12% figure is labeled an approximation, but four choices could move it and
  the reader is told about only one (linearity): (1) occupations cut into thirds, while the national
  study uses quintiles, which widens its gap and so enlarges the factor; (2) weights are all national
  employment, not young hires; (3) the national 19% is a stock shortfall for ages 22 to 25, the test
  a hire flow for ages 22 to 24; (4) linearity in scores with an arbitrary zero.
- **Evidence:** `data/h1_dilution_3_1.csv`: factors 0.59, 0.52, 0.50, 0.46. Direction of items 2
  and 3 unverified (staffing-pattern file not in the repository).
- **Fix:** List all four assumptions at `:278-279`; point to the headcount check as the closer
  stock test with its own detection threshold; run `run_exact_dilution()` with quintiles and thirds
  when the file is reachable.

### F5. Chance rates corrected; other survey ranks still carry no range

- **Severity / type / dimension:** Moderate / Method / Uncertainty and benchmarks. Status: partly
  fixed.
- **Fixed:** the chance rates. `REPORT_3.1.md:370` now reads "7 of 40 stand out, fewer than the 11
  or so chance alone would give"; `CALCULATIONS.md` (3.1 row) gives "about 22 and 11" with the
  k / 20 reasoning; `scripts/analyze_review_3_1.py:195-196` and `output/review_3_1_trace.txt` match;
  `AUDIT.md` is updated.
- **Still open:**
  1. The Benjamini-Hochberg check tests Cincinnati against the peer median as a fixed number using
     only Cincinnati's standard error. `:380` describes the women result correctly ("differs from
     the peer median but lies inside the peer range"); the methods do not say this is all the test
     shows.
  2. The methods say "ranks from survey estimates are reported with the range in which 90% of
     10,000 simulated draws fall" (`:917-918`). OEWS exposure ranks, the CES job-growth rank
     (preliminary data), the Google Trends rank and the hiring ranks (`:235`) still carry none.
  3. `scripts/analyze_review_3_1.py:249` still says "covariance ignored: conservative". Both group
     gaps are measured against the same all-worker share, so their covariance is negative in the
     difference and ignoring it makes the standard error too small, not conservative (magnitude
     unverified).
- **Fix:** Narrow the methods sentence to the ranks that have ranges, or add ranges for the others.
  Correct the comment and compute the Black-White standard error from the replicate weights.

### F6. Groups flagged on both measures (fixed)

- **Severity / type / dimension:** Moderate / Error / Measurement. Status: fixed.
- **Evidence:** `REPORT_3.1.md:371-374`: "Two differences hold on both measures ... workers without
  college are a little less under-represented ... and White workers a little less over-represented.
  The second is why the Black-White gap is small here." This matches `data/h17_peer_rule_3_1.csv`
  (`both_flag` True for White and No college on both measures). `tests/test_study_3_1.py:158-159`
  checks the text. The page carries the same paragraph.

### F7. Disclosure: placeholders filled; deck and outside review still missing

- **Severity / type / dimension:** Moderate / Presentation / Independence, review and disclosure.
  Status: partly fixed.
- **Fixed:** All bracketed facts are filled (`REPORT_3.1.md:16-27`): an unpaid volunteer role with
  the Cincinnati AI Catalyst, no paid role with any organization named, no funding, "No outside
  reader has reviewed this version yet", the AI tools used, and an e-mail address for corrections.
  A search finds no "[TO FILL" or "[TO CONFIRM" in the report or `docs/index.html`. The Review line
  now says plainly that no outside reader has seen the work, which answers the earlier point that
  automated review is not independent review.
- **Still open:** (a) The deck has no "About this report" slide; a search of the slide text finds no
  funding, affiliation or AI-tools statement. A Chamber or Catalyst audience sees the deck first, and
  the author's volunteer role with the Catalyst matters most to that audience. (b) No outside reader.
  (c) No test guards against placeholders returning in a later version.
- **Fix:** Add a one-slide disclosure to `scripts/make_deck_3_1.js` with the same five lines. Send
  the draft to one labor economist and one regional practitioner and log their comments in
  `AUDIT.md`. Add a placeholder check to the test suite.

### F8. The CAIC note is still a 1.0 derivative that contradicts 3.x findings

- **Severity / type / dimension:** Moderate / Presentation / Policy relevance (CAIC 3 Es). Status:
  open.
- **Where:** `docs/caic-framework.html` (not changed since the first run), linked from
  `docs/index.html:250`. It says "Seven of the ten cannot be measured from public data at all",
  listing "education-system readiness" and "government adoption", while 3.1 findings 12 and 13
  measure school and government AI policy from public records. It has no mapping of indicators to
  the Catalyst's three Es.
- **Fix:** Rebuild the note from 3.1: one row per Catalyst metric, the E it serves, the study's
  indicator, definition, source, cadence and 3.1 baseline value. Keep the current page at a dated
  path. With the author's disclosed volunteer role at the Catalyst, the note should carry the same
  disclosure.

### F9. Scope: still one report with 15 numbered findings

- **Severity / type / dimension:** Moderate / Presentation / Question and scope. Status: open.
- **Where:** `REPORT_3.1.md:44-133`; `:450-454`; Implications (`:876` onward) mix both parts.
- **Fix:** Publish the tracker (findings 8 to 15, sections 5 to 7) as its own page, or number its
  findings separately (T1 to T8) and limit the summary and the page board to the labor-market answer.

### F10. "No sign yet of an AI productivity gain"

- **Severity / type / dimension:** Moderate / Inference / Causal claims. Status: open.
- **Where:** `REPORT_3.1.md:425`; deck slide 15 carries the same sentence.
- **Fix:** As in the 3.0 review. Two years of volatile county GDP ending in 2024 cannot show an AI
  effect either way.

### F11. Data-center jobs counted in NAICS 518210 only

- **Severity / type / dimension:** Moderate / Measurement / Coverage. Status: open.
- **Where:** `REPORT_3.1.md:105-109`, `:509-540`.
- **Fix:** Say the count is a lower bound and why; add the construction-employment check.

### F12. Literature: Cleveland Fed now engaged; other readings still absent

- **Severity / type / dimension:** Moderate / Currency / Literature. Status: partly fixed.
- **Where:** The Cleveland Fed survey is now in section 4 and the attribution table. A search of the
  report still finds no mention of the Yale Budget Lab and Brookings analysis or of Humlum and
  Vestergaard, the strongest work that finds small or no labor-market effects.
- **Fix:** Add a short "How this compares" box beside the 19% benchmark (`:178-183`) with those two
  and the Cleveland Fed results.

### F13. The chance band omits QWI's own error

- **Severity / type / dimension:** Moderate / Method / Uncertainty. Status: open.
- **Where:** `REPORT_3.1.md:235` (column "Range chance produces (10th–90th percentile)"); no mention
  of noise infusion or imputation in section 9.
- **Fix:** Rename the column "80% range from random groupings of industries", add a small-cell
  check, and note the omitted error source. This also widens the bounds in F3.

### F14. Job-posting measures unchanged

- **Severity / type / dimension:** Moderate / Coverage / Selection bias. Status: open.
- **Where:** `REPORT_3.1.md:436-442`, `:472`. The search radius is only in the vintage table.
- **Fix:** As in the 3.0 review.

### F15. Institutional registers: one coder, no verification contact

- **Severity / type / dimension:** Moderate / Method / Measurement. Status: open.
- **Where:** `REPORT_3.1.md:909-911`; `:886-887` still names six districts with "nothing findable
  after the deadline".
- **Fix:** As in the 3.0 review, with the author's go-ahead for any contact.

### F16. Outlook leans on commentary read second-hand

- **Severity / type / dimension:** Moderate / Presentation / Literature. Status: open.
- **Where:** `REPORT_3.1.md:767-834`; `:759-761` says the February 2026 episode was "read only in a
  machine summary", yet `:801-802` cites a remark ("partly an illusion") without saying how it was
  read.
- **Fix:** As in the 3.0 review. Drop the remark or read the transcript.

### F17. Reproducibility gaps

- **Severity / type / dimension:** Moderate / Method / Reproducibility. Status: open.
- **Where:** No `requirements.txt`, `pyproject.toml`, `Makefile`, run-all script or `.github/`
  workflow at the repository root. The two new tests check report wording and recompute counts from
  `data/`; none covers raw to data, and none checks the Cleveland Fed figures against a stored copy of
  the source.
- **Fix:** As in the 3.0 review. Store the SORCE figures in a small `data/` file with the source
  page reference, and test the text against it.

### F18. Electricity prices: partial coverage, nominal, one window

- **Severity / type / dimension:** Moderate / Method / Measurement. Status: open.
- **Where:** `REPORT_3.1.md:101-104`, `:481-507`.
- **Fix:** As in the 3.0 review.

### F23. "Most single peers, like Cincinnati, show no change their own test can detect"

- **Severity / type / dimension:** Moderate / Error / Benchmarks. Status: new, introduced by the F1
  fix.
- **Where:** `REPORT_3.1.md:251-252`: "Most single peers, like Cincinnati, show no change their own
  test can detect." Same sentence on `docs/index.html:115`.
- **Problem:** The sentence is true only of the two-measure rule. Read as written, it says most peers
  show nothing on any measure, which the data contradict. It also groups Cincinnati, which meets the
  condition on no measure, with peers that meet it on one. A careful reader who checks figure 2 will
  see most grey dots on the AI-applicability row well below Cincinnati's band and lose trust in the
  paragraph. It overcorrects F1 in the other direction.
- **Evidence:** `data/h1_ddd.csv`, 31 comparison metros, condition "DDD at or below −0.05 and below
  the metro's own permutation 10th percentile". Metros meeting it on at least one measure: 23 of 31
  (14 of the 18 Chamber peers). By measure: AI applicability 23, GPT exposure 9, observed use 6,
  language-model exposure 1. At a 10% chance rate, about 3 per measure would fall below their own
  band by chance, so 23 on AI applicability is not chance. The 14 metros that meet it on exactly one
  measure all do so on AI applicability. Cincinnati meets it on none (its four estimates sit at the
  45th, 50th, 56th and 36th percentiles of its own band).
- **Fix:** "Most single peers (22 of 31) fall short of the two-measure rule. On one measure, AI
  applicability, 23 of 31 show a fall their own test detects; Cincinnati shows none on any measure."
  Same change on the page. Add the 23 to `tests/test_study_3_1.py`.

### F24. "The full pre-registered rule" is stricter than the rule as registered

- **Severity / type / dimension:** Moderate / Method / Benchmarks and pre-registration. Status: new.
  The wording comes from the first run of this review, which paraphrased the rule; the author
  adopted it.
- **Where:** `REPORT_3.1.md:248-250`: "By the full pre-registered rule (at or beyond −0.05, below
  the metro's own chance range, on at least two measures), 9 of the 31 and 4 of the Chamber's 18
  peers"; key finding 2 (`:58-59`): "this study's own definition"; figure 2 subtitle "the study's
  rule"; `AUDIT.md` ("by the pre-registered rule, 9 of 31"); `tests/test_study_3_1.py:93-94`.
- **Problem:** The registered rule (`PREREGISTRATION.md:144-147`) requires DDD at or below −0.05
  and below the 10th percentile, "and the same sign appears with at least two of the exposure
  measures". The two-measure condition applies to the sign, not to the threshold and band. The
  report applies the threshold and band on two measures, which is close to how its own leading
  indicator reads the rule (`:862`), but it is not the registered text. The count depends on the
  reading, and one reading reverses the softened conclusion.
- **Evidence:** Recomputed from `data/h1_ddd.csv`, 31 comparison metros (18 Chamber peers):

  | Reading of the registered rule | Comparison metros | Chamber peers |
  |---|---|---|
  | Threshold and band on the primary measure (language-model, `PREREGISTRATION.md:107`), negative on two or more | 1 of 31 | 1 of 18 |
  | Threshold and band on two or more measures (the report's reading) | 9 of 31 | 4 of 18 |
  | Threshold and band on any one measure, negative on two or more | 22 of 31 | 14 of 18 |

  The most literal reading, with the measure the registration calls primary, makes the peers' case
  weaker still, so the direction of the F1 fix holds. The "any measure" reading would make a
  narrowing the majority result. A reader cannot tell from the report which reading was chosen or
  why.
- **Fix:** Call it "the rule as this study applies it" and say what it requires. Add one sentence:
  "On the primary measure alone, 1 of the 18 peers meets the threshold and chance-range conditions."
  Log the reading as a clarification in the amendment table of `PREREGISTRATION_3.0.md`, dated,
  noting it was set after the values were seen. Keep the test, renamed.

### F19. Peer counts still shift

- **Severity / type / dimension:** Minor / Presentation / Benchmarks. Status: open, slightly wider.
- **Where:** `REPORT_3.1.md:158` ("19 peers"); `:235` (median over 18 with data; "rank ... of 19"
  counts Cincinnati); `:247` ("31 other metros"); `:68`, `:343` ("33 metros"). Figure 2 now has two
  counts in one chart: the subtitle says "9 of 31 peers", the source line "32 metros in the three
  peer sets (grey)", though 31 dots are grey. "Peers" in the subtitle means all 31 comparison metros;
  in key finding 2 it means the Chamber's 18. Deck slide 6 says "Peers: the Chamber's 19 peer
  metros".
- **Fix:** One sentence in section 1 defining "the Chamber's 19 peers (18 with hiring data)" and
  "31 comparison metros in the three sets". In figure 2, "9 of 31 comparison metros" and "31 metros
  (grey) plus Cincinnati".

### F20. "38% highly exposed" has no benchmark

- **Severity / type / dimension:** Minor / Presentation / Benchmarks. Status: open.
- **Where:** `REPORT_3.1.md:69-70`, `:350-352`.
- **Evidence:** `data/h17_exposure_by_group.csv` (all workers, language-model measure): Cincinnati
  38.4%, 5th lowest of 20; peer median 39.8%.
- **Fix:** "38%, against a peer median of about 40%."

### F21. Several "as of" dates

- **Severity / type / dimension:** Minor / Presentation / Provenance. Status: open.
- **Where:** `REPORT_3.1.md:4` ("December 2026"), `:13-14` ("as of 30 November 2026"), `:702`
  (searches run 11 December 2026). The Cleveland Fed brief (23 November) falls inside the stated date.
- **Fix:** As in the 3.0 review.

### F22. Small wording, pointer and count errors

- **Severity / type / dimension:** Minor / Presentation / Consistency. Status: partly fixed.
- **Fixed:** the `AUDIT.md` pointer (`REPORT_3.1.md:38`, and the page); "could rank anywhere from"
  replaced with "between ... in 9 of 10 simulations" (`:378`, `:622`).
- **Still open or new:**
  - `REPORT_3.1.md:880`: "the problem is young people's hiring in general". Say "most of the fall in
    young people's hiring is not concentrated in AI-exposed work".
  - `README.md:37`: "`tests/test_study_3_1.py` (9 checks)"; there are now 11.
  - Deck slide 33: "three test suites (58 checks)"; there are four suites and 69 checks.
- **Fix:** As listed.

### F25. "At or near the favorable end ... on every one" against "three of four"

- **Severity / type / dimension:** Minor / Presentation / Consistency. Status: new.
- **Where:** `REPORT_3.1.md:268-269` (precision paragraph, unchanged): "a position at or near the
  favorable end of the peers on every one". The new bull case (`:838`) and the deck say "three of
  four measures".
- **Evidence:** Cincinnati ranks 14th from the bottom of 19 on the language-model measure, 18th,
  18th and 19th on the others (`data/h1_ddd.csv`, recomputed under F1). 14 of 19 is not near the end.
- **Fix:** "at the favorable end of the peers on three of four measures, and above the peer median
  on the fourth". Same on the page.

### F26. Cleveland Fed survey: balance, labels and gaps

- **Severity / type / dimension:** Minor / Presentation / Provenance and balance. Status: new.
- **Where and fix:**
  - Balance (`REPORT_3.1.md:395-401`): the brief also says that in the March and September 2026
    surveys over 85% of firms reported no change in overall staffing levels as a result of AI. The
    report gives the 12% and 23% but not this figure, which points the other way. Add one sentence.
  - Geography (`:396-397`): the brief says "the northern panhandle of West Virginia". The metro's
    three Indiana counties lie outside the district as the brief defines it; say so in the section 9
    bullet (`:751-753`).
  - Vintage table (`:951`): the survey's name is "Survey of Regional Conditions and Expectations",
    not "survey of regional business conditions". It is typed "Government", the same label as Census
    and BLS statistics, though it is a self-reported firm survey whose selection the brief does not
    describe. Use a label such as "Federal Reserve survey (self-reported, selection not described)".
  - Methods data list (`:905-909`) does not list SORCE.
  - Deck: the 12% appears only in the speaker notes of slide 2. The attribution slide (27) shows
    "No named employer" with nothing beside it. Add the district figure to that row.
  - Leading indicators (`:858-872`): no row for the SORCE AI questions, though the 23% share is a
    natural bear-case signal with a stated cadence (the survey runs eight times a year).

---

## What a serious study would add

1. **An interval and an equivalence reading** for the hiring test (F3), from `data/h1_power_3_1.csv`.
   Effort: hours.
2. **One stated reading of the registered H1 rule** with all three peer counts and a dated
   clarification (F24). Effort: hours.
3. **Hire rates per resident aged 22 to 24**, from Census population estimates by age, when the
   download is reachable. Effort: hours.
4. **The exact dilution share** from the national May 2022 staffing patterns, by quintile and by
   third (F4). `run_exact_dilution()` already exists. Effort: hours, once the file is reachable.
5. **The Cleveland Fed's district evidence as a tracked indicator**: a `data/` file with the SORCE
   AI figures, the Beige Book's Fourth District text, a leading-indicator row and a test (F17, F26).
   Effort: hours per release.
6. **Occupation-level evidence pooled across metros** with a random-effects estimate so Cincinnati
   borrows strength from peers. Effort: days.
7. **Layoff notices** (Ohio and Kentucky WARN lists), coded for stated cause. Effort: a day per
   quarter.
8. **Event-study chart with bands** for the hiring test (figure 15 still has none). Effort: hours.
9. **Two outside readers** before release, logged in `AUDIT.md` (F7). Effort: two to three weeks
   elapsed.
10. **A CAIC indicator annex** mapping each metric and each E to a defined 3.1 indicator and
    baseline (F8). Effort: a day.
11. **A release guard and archive**: a placeholder check, pinned requirements, CI and a DOI-archived
    release (F7, F17). Effort: hours.

## Claim map (key findings, as worded in 3.1 now)

| # | Claim as worded | Strength | Evidence | Supported at that strength? |
|---|---|---|---|---|
| Summary | Hiring held up here "as far as the test can detect, while peer metros as a group lean the other way"; "no named employer here attributes job cuts to AI, though 12% of firms in a Cleveland Fed survey of the wider district say AI is reducing their employment or hiring" | Descriptive contrast with peers as a group; absence of named statements, with district survey | QWI DDD; employer statements; SORCE brief | Yes. Peer clause checked against `data/h1_ddd.csv`; 12% checked against the PDF |
| 1 | Job growth is ordinary, not slow | Asserts | CES, registered rank rule | Yes; rank has no range (F5) |
| 2 | No detectable narrowing; test rules out only a large effect; peers lean negative as a group; only 4 of the Chamber's 18 peers meet the study's definition | No evidence (worded correctly) plus a counted peer statement | QWI DDD, 4 measures, power file | Null wording yes; "rule out" needs an interval (F3); 4 of 18 correct for the report's reading of the rule, which differs from the registered text (F24) |
| 3 | Young hiring fell across the board; not concentrated in exposed work | Asserts pattern | QWI hires by tercile (−8.9%, −16.1%, −11.3%) | Yes |
| 4 | Exposure average; rise with pay national | Asserts | OEWS, 4 measures | Yes; ranks lack ranges (F5) |
| 5 | Most exposed are women, graduates, best-paid; 38% highly exposed | Asserts (exposure, not harm) | ACS 2024, replicate SEs | Yes; needs benchmark (F20); body now counts both firm differences correctly |
| 6 | Assistants widely used; agents mostly announced | Asserts | Register, BTOS, AEI; SORCE for reported job effects | Yes, with the evidence rule |
| 7 | Builds less AI than it trains for; 58% of gap is mix | Asserts | Patents, HERD, IPEDS, shift-share | Yes |
| 8 | Public AI community steady, smaller than peers' | Asserts | Platforms, organizer data | Yes, as early indicators |
| 9 | Duke Energy Ohio prices rose twice as fast | Asserts | EIA 861 | Yes for full-service, nominal, 2023-25 (F18) |
| 10 | Data centers: investment, little employment | Asserts | QCEW 518210, agreements | Likely; lower bound (F11) |
| 11 | Access typical of peers, uneven inside | Asserts | ACS B28001/2, rank ranges | Yes |
| 12 | Schools moved fastest | Asserts | Register | Yes, as "found" (F15) |
| 13 | Governments budget for AI, no published staff rules | "None found" | Register | Yes |
| 14 | Three of six hospital systems use AI with patients | Asserts | Systems' own records | Yes |
| 15 | Regional organizations do not measure effects | "None found" | Searches 11 Dec | Yes, as "none found" |
| Body, section 3 | "Most single peers, like Cincinnati, show no change their own test can detect" | Asserts | QWI DDD | No (F23) |
| Attribution | "AI has caused job losses here: No named-employer evidence", with the district 12% | No named evidence plus district survey | Employer statements; SORCE | Yes |
| Body | No sign yet of an AI productivity gain | Asserts | County GDP 2022-24 | No (F10) |

## Carry-over

### From the first run of this review (11 December 2026, commit `5122ec8`)

| Finding | Status now | Evidence |
|---|---|---|
| F1 (Major) peer contrast | **Fixed** | `REPORT_3.1.md:6`, `:58-59`, `:247-251`, `:837-838`; `scripts/make_figures_3_1.py:93-94`; `scripts/build_page_3_1.py:121`; `docs/index.html:65-66`, `:115`; `scripts/make_deck_3_1.js:119`, `:150`, `:465`, `:473`; `tests/test_study_3_1.py:92-112`. Counts recomputed. Residuals: F23, F24, F25 |
| F2 (Major) Cleveland Fed survey | **Fixed** | `REPORT_3.1.md:6`, `:395-401`, `:711`, `:751-753`, `:951`, `:981-983`; `docs/index.html:65`, `:141`, `:204`, `:210`; deck notes; `tests/test_study_3_1.py:115-121`. Figures match the PDF. Residuals: F26 |
| F3 "rule out" without an interval | Open | `REPORT_3.1.md:55-56`, `:708` |
| F4 dilution assumptions | Open | `REPORT_3.1.md:273-279` |
| F5 chance rates and survey ranks | **Partly fixed**: chance rates corrected; methods sentence, BH framing and covariance comment unchanged | `REPORT_3.1.md:370`, `:917-918`; `CALCULATIONS.md` 3.1 row; `scripts/analyze_review_3_1.py:195-196`, `:249` |
| F6 one difference against two | **Fixed** | `REPORT_3.1.md:371-374`; `tests/test_study_3_1.py:158-159` |
| F7 disclosure | **Partly fixed**: placeholders filled, review status stated; deck lacks disclosure; no outside reader; no guard | `REPORT_3.1.md:16-27`; deck slide text |
| F8 CAIC note | Open | `docs/caic-framework.html` unchanged |
| F9 scope | Open | `REPORT_3.1.md:44-133` |
| F10 productivity claim | Open | `REPORT_3.1.md:425`; deck slide 15 |
| F11 data-center count | Open | `REPORT_3.1.md:509-540` |
| F12 literature | **Partly fixed**: Cleveland Fed engaged; no Yale or Humlum and Vestergaard | `REPORT_3.1.md:178-183`, `:395-401` |
| F13 chance band | Open | `REPORT_3.1.md:235` |
| F14 job postings | Open | `REPORT_3.1.md:436-442` |
| F15 registers | Open | `REPORT_3.1.md:886-887`, `:909-911` |
| F16 outlook sources | Open | `REPORT_3.1.md:759-761`, `:801-802` |
| F17 reproducibility | Open | repository root |
| F18 electricity | Open | `REPORT_3.1.md:481-507` |
| F19 peer counts | Open, now also inside figure 2 | see F19 |
| F20 38% benchmark | Open | `REPORT_3.1.md:69-70` |
| F21 "as of" dates | Open | `REPORT_3.1.md:4`, `:13-14`, `:702` |
| F22 wording and pointers | **Partly fixed**: pointer and range wording fixed; `:880` open; README and deck counts new | see F22 |

### From the review of 3.0

| 3.0 finding | Status | Evidence |
|---|---|---|
| F1 (Critical) detection threshold and null headline | **Fixed**; residual issue is F3 | `REPORT_3.1.md:55-62`, `:261-272`, `:708`; `data/h1_power_3_1.csv` |
| F2 (Major) industry-level dilution | **Partly fixed**; see F4 | `data/h1_dilution_3_1.csv` |
| F3 (Major) "not an AI problem" | **Mostly fixed**; trace remains at `:880` (F22) | `REPORT_3.1.md:63-65` |
| F4 (Major) peer rule and ranks | **Mostly fixed**; see F5 | `PREREGISTRATION_3.0.md:153`; `REPORT_3.1.md:367-381` |
| F5 (Major) scope | **Partly fixed**; see F9 | `REPORT_3.1.md:44-133` |
| F6 (Major) no "about this report" | **Mostly fixed**; see F7 | `REPORT_3.1.md:16-27` |
| F7 (Major) CAIC page | **Partly fixed**; see F8 | `docs/caic-framework.html` |
| F8 to F19 | As in the table above (F10 to F21 of this review) | |

## Sources consulted

- Hillier, Huettner and Isler, "SORCE Insights: 2026 Update on Employment Conditions and Outlook
  for Fourth District Firms", Cleveland Fed District Data Brief, Federal Reserve Bank of Cleveland,
  23 November 2026 (PDF dated 11.23.2026).
  https://www.clevelandfed.org/-/media/project/clevelandfedtenant/clevelandfedsite/publications/cleveland-fed-district-data-briefs/cfddb-20261123/cfddb-20261123-sorce-insights-2026-update-on-employment-conditions-and-outlook.pdf
  The PDF could not be downloaded directly from this environment's shell. It was read through an
  automated page tool that returned verbatim passages for the AI and hiring figures, question
  wording, field dates, district definition, sample size, authors and date. The full text was not
  read end to end.
- Federal Reserve Bank of Cleveland, Beige Book, Fourth District section, 25 November 2026. Not
  re-read for this run; see the first run.
  https://www.federalreserve.gov/monetarypolicy/beigebook202611-cleveland.htm
- Sources listed in the first run of this review and in `reviews/critique-v3.0.md` were not re-read.
