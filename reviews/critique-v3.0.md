# Critique of version 3.0: AI and Greater Cincinnati: Work, Institutions and Daily Life

| | |
|---|---|
| Version reviewed | 3.0 (`REPORT_3.0.md`, `PREREGISTRATION_3.0.md`, `docs/index.html`, `docs/caic-framework.html`) |
| Commit | `f2034d0` ("Open the 3.0 report and website with the author's summary", 11 December 2026). Review run at `f252766`; line numbers updated for the two-line summary added since |
| Date of review | 11 December 2026 |
| Standard | Brookings Metro policy report (see `.claude/agents/research-critic.md`) |
| Reviewer | `research-critic` agent, first run |
| Read | `README.md`, `REPORT_3.0.md`, `PREREGISTRATION.md`, `PREREGISTRATION_3.0.md`, `CALCULATIONS.md`, `AUDIT.md` (Part 0), `VERIFICATION.md`, `docs/index.html`, `docs/caic-framework.html`, `scripts/analyze_hiring.py`, `scripts/analyze_shift_share.py`, `data/h1_ddd.csv`, `data/h17_exposure_by_group.csv`, `output/h7_trace.txt`, figures 2 and 12 |
| Not read | The PowerPoint deck and the claude.ai copies of the report (the web page and Markdown report were read instead); raw files that are gitignored |
| Tests | `tests/test_study.py` 16 of 16, `tests/test_study_2_1.py` 24 of 24, `tests/test_study_3_0.py` 18 of 18. All pass. |

## Verdict

Version 3.0 is more careful than most regional studies a Brookings editor would see: tests
written down before the data, decision rules, "none found" wording, source types, a vintage
table and 58 regression checks that pass. It would not yet pass as a Brookings Metro brief, for
three reasons. First, its central labor-market headline ("AI has not narrowed the entry door to
exposed work here") states a null that the test does not have the power to support: recomputed
properly, the single-metro test can reliably detect only a relative fall of about 17% to 23%,
which is the size of the national effect it is checking for. Second, it spreads 15 key
findings across six domains, so the one question a policymaker would bring (what is AI doing to
jobs here?) is answered in finding 2 and then buried. Third, it has no "about this report"
note: no statement of affiliations with the organizations it advises, no external review, no
disclosure of AI tools used to produce it. All three are fixable in days, not months.

## What already meets the bar

- Pre-registered hypotheses and decision rules, with dated amendments that say whether data had
  been seen (`PREREGISTRATION_3.0.md`, Amendments).
- Four exposure measures run in parallel, with potential exposure, observed use, attributed
  displacement and awareness kept apart (`REPORT_3.0.md:113-116`).
- An attribution table that grades every claim (`REPORT_3.0.md:620-640`).
- Interest-rate, timing, headcount and pay checks on the hiring test, with the one adverse result
  reported as mixed (`REPORT_3.0.md:230-251`).
- A data-vintage table and "nothing is extrapolated past its last data point"
  (`REPORT_3.0.md:839-868`).
- Source types labeled throughout; the OhioX convenience sample read correctly
  (`REPORT_3.0.md:331-337`).
- Every published figure recomputed from `data/` by tests that pass; earlier errors documented,
  not hidden (`VERIFICATION.md`, `AUDIT.md`).
- Bull case, bear case and leading indicators with explicit signals and dates
  (`REPORT_3.0.md:744-783`). This is the strongest policy section in the report.

## Findings

| ID | Severity | Type | Dimension | Summary |
|---|---|---|---|---|
| F1 | Critical | Inference | Uncertainty and power | The hiring test's detection threshold is misstated; the headline asserts a null the test cannot support |
| F2 | Major | Method | Measurement validity | Industry-level exposure dilutes an occupation-level effect; the benchmark it is compared with is not on the same scale |
| F3 | Major | Inference | Causal claims | "The problem is general, not an AI problem" goes beyond what a difference-in-differences design can show |
| F4 | Major | Method | Benchmarks and uncertainty | The interquartile rule flags about half of all comparisons as "Cincinnati-specific" by construction; ranks carry no uncertainty |
| F5 | Major | Presentation | Question and scope | 15 key findings across six domains; the labor-market answer is diluted |
| F6 | Major | Presentation | Independence and disclosure | No "about this report" note: affiliations, review, funding, AI-tool use, corrections |
| F7 | Major | Error | Policy relevance (CAIC) | The CAIC companion page on the live site still carries a 1.0 claim that 2.1 withdrew, and shows an unfinished byline note |
| F8 | Moderate | Inference | Causal claims | "No sign yet of an AI productivity gain" rests on two years of volatile county GDP ending in 2024 |
| F9 | Moderate | Measurement | Coverage | Data-center jobs measured only in NAICS 518210 miss facilities coded elsewhere |
| F10 | Moderate | Currency | Literature | The national benchmark (Canaries) is cited at its 2025 value; the August 2026 revision is larger |
| F11 | Moderate | Method | Uncertainty | The chance band ignores QWI's own noise and imputation error, and is an 80% band labeled "the range chance produces" |
| F12 | Moderate | Coverage | Selection bias | Job-posting measures: radius geography, single-day snapshots, a private figure reached through a third party |
| F13 | Moderate | Method | Measurement | Institutional registers: one coder, one day, no verification contact before naming bodies |
| F14 | Moderate | Presentation | Literature | The outlook leans on commentary read second-hand |
| F15 | Moderate | Method | Reproducibility | No pinned environment, no one-command rebuild of 3.0, no continuous integration, no archived release |
| F16 | Moderate | Method | Measurement | Electricity price comparison covers 40% of Duke Energy Ohio households, in nominal terms, over one window |
| F17 | Minor | Presentation | Benchmarks | The peer count changes between 19, 31, 32 and 33 metros without saying which set |
| F18 | Minor | Presentation | Benchmarks | "38% highly exposed" has no national or peer benchmark next to it |
| F19 | Minor | Presentation | Provenance | Two "as of" dates for one report |

---

### F1. The hiring test's detection threshold is misstated, and the headline asserts a null

- **Severity / type / dimension:** Critical / Inference / Uncertainty, power and causal claims
- **Where:** `REPORT_3.0.md:29-33` (key finding 2, "**AI has not narrowed the entry door to
  exposed work here.** ... it can reliably detect only a relative fall of more than about
  11%"); `REPORT_3.0.md:215-222`; `REPORT_3.0.md:211` ("there is no sign of it here");
  `CALCULATIONS.md:722` ("half the chance range, about 0.12 log points; 1 − exp(−0.12) ≈ 0.11");
  the same headline on the web page (`docs/index.html`) and figure 2's title ("Cincinnati does
  not"); the opening summary added on 11 December (`REPORT_3.0.md:6`: "hiring of young workers
  into AI-exposed industries has held up here").
- **Problem:** Half the width of the 10th to 90th percentile band is the distance from the
  middle of the null distribution to its 10th percentile. A true effect of exactly that size
  produces an estimate beyond the 10th percentile only about half the time. That is 50% power,
  not reliable detection. The report then reads a non-rejection as "has not narrowed", which a
  low-powered test cannot establish.
- **Evidence:** From `data/h1_ddd.csv` (Cincinnati, new hires, ages 22-24, terciles), the
  permutation bands imply a standard deviation of about 0.088 to 0.095 log points. The minimum
  detectable effect at 80% power is:

  | Measure | SD (log points) | MDE, one-sided 10% test | MDE, two-sided 5% test |
  |---|---|---|---|
  | Language-model exposure | 0.095 | 0.202 (18.3%) | 0.267 (23.4%) |
  | GPT exposure | 0.088 | 0.187 (17.0%) | 0.246 (21.8%) |
  | Observed use | 0.091 | 0.192 (17.5%) | 0.254 (22.4%) |
  | AI applicability | 0.089 | 0.190 (17.3%) | 0.251 (22.2%) |

  SD = (p90 − p10) / (2 × 1.2816); MDE = (z_alpha + 0.8416) × SD; percent = 1 − exp(−MDE).
  The national payroll study reports a 19% relative shortfall (F10). The single-metro test
  therefore cannot tell Cincinnati apart from an effect of the national size, before the
  dilution described in F2 makes the expected industry-level effect smaller still.
- **Fix:**
  1. Replace key finding 2's title with wording such as "**No detectable narrowing of the entry
     door to exposed work here, though the test can rule out only a large effect.**" In the
     opening summary, "has held up here" is fair if followed by "as far as the test can detect".
  2. Replace "reliably detect only a relative fall of more than about 11%" with the MDE above,
     stated as "a fall of about 17% to 23% or more", in `REPORT_3.0.md:33` and `:215-220`,
     `CALCULATIONS.md:722`, the web page and the deck.
  3. Add the evidence that does carry weight, as the report already does at `:220-222`: four
     estimates near zero and a position at the favorable end of the peers. Report the
     probability that Cincinnati sits where it does if it had the peer median effect: shift the
     permutation distribution by the peer median and read off Cincinnati's percentile. This is a
     stronger and honest statement of "favorable relative to peers".
  4. Retitle figure 2: "Most peer metros show a narrowing entry door. Cincinnati shows none
     that the test can detect."
  5. Update the leading-indicator row (`REPORT_3.0.md:771`) so the bear signal is stated in
     terms the test can detect.

### F2. Industry-level exposure dilutes the effect being tested

- **Severity / type / dimension:** Major / Method / Measurement validity
- **Where:** `REPORT_3.0.md:183-188`, `:829-833`; `scripts/analyze_hiring.py` (industries
  assigned to terciles by employment-weighted occupational exposure).
- **Problem:** The national studies measure young workers in exposed *occupations*. The QWI test
  measures young workers in exposed *industries*. Exposed industries still employ many young
  people in low-exposure jobs, and less-exposed industries employ some in exposed jobs. An
  occupation-level effect of size E shows up at industry level as roughly E times the
  difference in the share of young hires who are in exposed occupations between the top and
  bottom industry terciles. The report says it follows the national design "as far as public
  data allow" (`:139`) but never sizes the dilution, so a reader cannot tell what industry-level
  effect to expect.
- **Fix:** From the national May 2022 staffing patterns already used to build the terciles,
  compute the share of employment in top-tercile occupations for the exposed and less-exposed
  industry groups. Report the implied industry-level effect of a 19% occupation-level shortfall
  next to the MDE from F1. Give more weight in the text to the occupation-based ACS test (H2b),
  pooled across the 20 metros, which matches the national design and already points the same
  way (`:208-211`).

### F3. "The problem is general, not an AI problem" overreaches

- **Severity / type / dimension:** Major / Inference / Causal claims
- **Where:** `REPORT_3.0.md:34-36`; `:255-259`; the web page's key finding 3.
- **Problem:** The design differences out anything that hits young hires in all industries
  alike. An AI effect that reaches every industry (firm-wide hiring freezes justified by AI,
  exposed occupations inside low-exposure industries, fewer entry roles in shared services)
  is invisible to it. The data show the fall is *not concentrated* in exposed industries. They
  do not show that AI plays no part. The counts are also hires, not hire rates, so a change in
  the size of the 22-24 cohort is not separated out.
- **Fix:** Reword to "The fall is as large where AI exposure is low, so it is not concentrated
  in AI-exposed work. Causes that act across the whole economy are the likelier explanation."
  Add hires per 1,000 residents aged 22-24 (Census population estimates by age) for 2018-19 and
  2023-25.

### F4. The peer rules flag about half the comparisons by construction, and ranks carry no uncertainty

- **Severity / type / dimension:** Major / Method / Benchmarks and uncertainty
- **Where:** `PREREGISTRATION_3.0.md` H17 rule ("Cincinnati-specific only if Cincinnati's value
  lies outside the interquartile range of the 19 peers"); `REPORT_3.0.md:305-312`; rank
  statements throughout (for example `:59-60`, `:388-390`, `:538-539`).
- **Problem:** By definition about half of any set of metros lies outside its interquartile
  range. In `data/h17_exposure_by_group.csv`, 19 of Cincinnati's 42 group comparisons are flagged
  `cincinnati_specific` (45%), close to what chance produces with no regional difference at all.
  Ranks such as "15th of 20" or "8th of 20" are reported without saying whether neighbouring
  metros differ by more than sampling error (ACS 1-year estimates and replicate weights make this
  checkable). Several dozen comparisons are run with no adjustment or exploratory label.
- **Fix:** Use the 10th to 90th percentile of peers (or a replicate-weight test of the difference
  from the peer median) for "Cincinnati-specific". Report ranks as a range from a bootstrap
  over replicate weights, for example "between 6th and 11th of 20". Label H17's group-by-group
  comparisons exploratory, or apply a false-discovery-rate adjustment, and say so in the
  pre-registration amendments.

### F5. Scope: 15 key findings across six domains

- **Severity / type / dimension:** Major / Presentation / Question and scope
- **Where:** `REPORT_3.0.md:18-92`; title; repository name ("labor market").
- **Problem:** A Brookings Metro brief asks one question and leads with a few findings that
  answer it. Here, findings 9 to 15 (electricity prices, broadband, schools, local governments,
  hospitals, regional organizations) are descriptive registers that do not bear on how AI is
  affecting jobs. Finding 9 itself says the price rise is not attributed to AI. A policymaker
  reading the summary meets the labor-market answer in finding 2 and the household-price result
  in finding 9 with equal weight.
- **Fix:** Publish two pieces. (a) A labor-market brief: question, five findings (job growth,
  entry door with F1's wording, who holds exposed jobs, adoption, capability), methods, limits,
  implications. (b) A companion tracker, "AI in Greater Cincinnati's institutions", holding
  schools, governments, courts, hospitals, data centers, electricity and access, updated on its
  own schedule. Keep one-page summaries for each.

### F6. No "about this report" note

- **Severity / type / dimension:** Major / Presentation / Independence, review and disclosure
- **Where:** `REPORT_3.0.md:4-14` (byline and italic note); no acknowledgments section; no
  corrections policy. The report makes recommendations to "the Chamber, the Catalyst and
  JobsOhio" (`:803-805`).
- **Problem:** Brookings requires "the highest standards of research quality", runs a quality
  review, and asks outside contributors to disclose conflicts of interest. A reader of a
  regional report needs to know who wrote it, any relationship with the organizations it
  evaluates or advises, who reviewed it, how it was funded, and how corrections are handled.
  The repository links the report and deck to claude.ai copies (`README.md`), so AI tools were
  used in producing it; a study about AI should say how.
- **Fix:** Add an "About this report" box after the title: author; any affiliation with
  organizations named in the report (state it, or state "none"); funding (state it, or "none");
  external readers and what they reviewed; how AI tools were used (drafting, coding, checking)
  and that every number is reproduced by the tests; how to report an error and where corrections
  are logged (`AUDIT.md` already serves as the log). Before the next release, send the draft to
  two outside readers, one labor economist and one regional practitioner, and log their comments
  and responses the way `AUDIT.md` already logs reviewer objections.

### F7. The CAIC companion page carries a withdrawn claim and an unfinished byline

- **Severity / type / dimension:** Major / Error / Policy relevance (CAIC 3 Es)
- **Where:** `docs/caic-framework.html`, served at the root of the live site. Line 134:
  "Byline not set. To add your name and affiliation, edit the `<p class="eyebrow">` line ...",
  styled by `docs/study.css:116` and so visible to readers. The page also gives "98.0% of
  projected openings arising from churn rather than growth" as a measure of "AI-driven economic
  growth".
- **Problem:** Version 2.1 found the 98% replacement share is "a property of the projection
  method" (`README.md`, What 2.1 corrects; `REPORT_3.0.md:163-168`). The page the Catalyst is most
  likely to read still uses it as a regional weakness, and shows an editing instruction to
  readers. This is the one page that speaks directly to the Catalyst's metrics.
- **Fix:** Move the current page to `docs/v1.0/` only (a copy is already there) and replace the
  root page with a 3.0 version: one row per Catalyst metric and per E (engage, educate, enable),
  with the study's indicator, definition, source, cadence and current baseline value from 3.0.
  Remove the byline instruction. Link the page from `docs/index.html`.

### F8. "No sign yet of an AI productivity gain" rests on thin evidence

- **Severity / type / dimension:** Moderate / Inference / Causal claims
- **Where:** `REPORT_3.0.md:348-349`, `:634`, `:727-729`; `output/h7_trace.txt`.
- **Problem:** The comparison is real GDP per worker in four exposed sectors, 2022 to 2024, from
  county data. Two years is short, finance output per worker in the region moved from 446,483
  (2022) to 483,145 (2023) to 446,122 (2024), and adoption in 2022-24 was too low anywhere for an
  aggregate AI gain to be expected. The trace also shows Cincinnati's exposed-minus-other gap at
  +0.50 points, positive, which the text does not mention. The outlook then uses the figure to
  support Acemoglu's view.
- **Fix:** Reword to "Output per worker in the most exposed sectors grew more slowly than the
  nation's in 2022-24 (2.35% against 5.44%). It is too early for this measure to show an AI
  effect either way." Remove the figure from the Acemoglu paragraph, or present it as context
  only. Add the 2025 county GDP release when BEA publishes it.

### F9. Data-center jobs: NAICS 518210 misses facilities coded elsewhere

- **Severity / type / dimension:** Moderate / Measurement / Coverage
- **Where:** `REPORT_3.0.md:458-462`; `CALCULATIONS.md:706`.
- **Problem:** QCEW codes an establishment by its main activity. Facilities owned by real-estate
  firms, by the parent company of a cloud provider, or run as part of a larger firm can sit in
  other industries. The test also cannot see Butler County, where the largest project is
  (`:461-462`). The finding ("data centers bring ... few permanent jobs") may well be right, but
  the 1,000-job test is measured on a partial count.
- **Fix:** Say in the text that the count covers NAICS 518210 only and why it is a lower bound.
  Add the facility-level evidence that exists: job commitments in abatement and tax-exemption
  agreements, and county construction employment (NAICS 236 and 238) for Butler and Warren. Name
  Bahar and Wright's county-level approach as the comparison.

### F10. The national benchmark is cited at its superseded value

- **Severity / type / dimension:** Moderate / Currency / Literature
- **Where:** `REPORT_3.0.md:135-139` ("the 2025 version put the relative fall at about 13%").
- **Problem:** The Stanford Digital Economy Lab's August 2026 revision reports a 19% relative
  shortfall for ages 22-25 in highly exposed occupations, up from 15% in the July 2025 vintage,
  and describes it as descriptive, not causal. The report cites the revision's date but the old
  number. The newer, larger number matters for F1. The report also does not engage with two
  pieces of strong work that reach the opposite reading: the Yale Budget Lab and Brookings
  analysis (October 2025: "stability, rather than disruption") and Humlum and Vestergaard's
  Danish administrative data (small effects).
- **Fix:** Cite the August 2026 figure and its own caveat. Add a short "How this compares" box:
  Stanford (payroll, occupation level, 19%), Yale Budget Lab and Brookings (occupational mix,
  no discernible disruption), Humlum and Vestergaard (small effects), New York Fed regional
  surveys (September 2026: 4% of service firms laid off workers due to AI, about 15% hired fewer,
  about 13% hired more), and this study (no detectable effect in one metro, MDE about 17-23%).

### F11. The chance band ignores QWI's own error and is labeled loosely

- **Severity / type / dimension:** Moderate / Method / Uncertainty
- **Where:** `REPORT_3.0.md:194-199` (column "Range chance produces (10th-90th percentile)");
  `:834-838`.
- **Problem:** The permutation band captures variation from which industries happen to be
  grouped together. It does not include QWI's noise infusion and imputation error, which the
  Census Bureau's own evaluation puts at a median coefficient of variation of about 10% for
  age-by-industry-by-county cells of 10 to 99 jobs (McKinney, Green, Vilhuber and Abowd). Small
  three-digit industries in one metro sit in that range for 22-24-year-old hires. The band is
  also an 80% interval, which most readers will take for a significance test.
- **Fix:** Rename the column "80% range from random groupings of industries". Add a check that
  drops industry cells below a size threshold (for example, fewer than 100 young hires a quarter
  in the pre-period) and report whether the result moves. Note the omitted error source in the
  limits.

### F12. Job-posting measures: geography, timing and a private figure

- **Severity / type / dimension:** Moderate / Coverage / Selection bias
- **Where:** `REPORT_3.0.md:353-382`.
- **Problem:** The National Labor Exchange searches use a 25-mile radius, not the 15-county
  CBSA, and are single-day snapshots (30 October, 14 November). The Bipartisan Policy Center
  figure (+159%, 4th of 50) is private vendor data "reached through a third-party reproduction"
  on a small base. Postings over-represent large establishments (Dalton, Kahn and Mueller, NBER
  35697, 2026), which matters for a region whose AI postings come from national consultancies.
  The 2.1 rule kept private-source figures out of headline findings unless a second source
  agreed (`PREREGISTRATION.md`, 14 Nov 2026 amendment, item 9); the BPC rank appears in the body,
  not a headline, so the rule holds, but readers will quote it.
- **Fix:** Re-run the NLx searches monthly on the same terms to build a series. Report the
  radius-to-CBSA mismatch next to each NLx figure. Move the BPC rank to a footnote that states the
  size of the base (the +159% is 619 postings added) and the access route. Add the representativeness caution with the NBER
  citation.

### F13. Institutional registers: one coder, one day, no verification contact

- **Severity / type / dimension:** Moderate / Method / Measurement
- **Where:** `REPORT_3.0.md:549-618`; `REPORT_3.0.md:819-821` ("coded from their own sites and two
  web searches each, 19 November 2026").
- **Problem:** "None found" is worded correctly. But the implications section names six Ohio
  districts as having "nothing findable after the deadline" (`:795-796`), which readers will take
  as non-compliance with state law. A Brookings or Fed register would have a second coder check
  a sample, and would give each named body a chance to point to its policy before publication.
- **Fix:** Have a second person code a random third of the records blind and report agreement.
  Before the next release, and only with the author's go-ahead, send each "none found" body one
  identical request for its adopted policy with a reply date, and record replies. Report "none
  found after a request" where no reply comes.

### F14. The outlook leans on commentary read second-hand

- **Severity / type / dimension:** Moderate / Presentation / Literature
- **Where:** `REPORT_3.0.md:680-742`; `:666-669` (Azhar read through an interview and press
  coverage; Klein's column read in syndication).
- **Problem:** The outlook is clearly labeled interpretation, which is right. But four of its
  five lenses rest on newsletters, a podcast, a book and a magazine interview, and two were not
  read in the original. A Brookings brief grounds its outlook in research and keeps commentators
  to framing.
- **Fix:** Shorten the four lenses to one paragraph of framing. Keep the bull case, bear case and
  leading-indicator table, which carry the policy value. Read the original of any source that is
  kept, or drop it.

### F15. Reproducibility gaps

- **Severity / type / dimension:** Moderate / Method / Reproducibility
- **Where:** repository root (no `requirements.txt`, `pyproject.toml` or lock file; no `.github/`
  workflows); `README.md` run order lists 1.0 scripts only; `tests/` check `data/` against
  published figures, not `raw/` against `data/`.
- **Problem:** A reader can verify that the published numbers match `data/`, but cannot rebuild
  3.0 from raw files in one step, does not know which package versions produced it, and has no
  archived, citable copy of the exact release.
- **Fix:** Add `requirements.txt` with pinned versions (pandas, numpy, openpyxl, matplotlib), a
  `Makefile` or `scripts/run_all_3_0.py` that runs fetch, build, analyze, figures and tests in
  order, a GitHub Actions workflow that runs the three test suites on every push, and a tagged
  release archived with a DOI (Zenodo's GitHub integration does this). Add one test per
  confirmatory hypothesis that rebuilds its `data/` file from the committed manifest-checked raw
  inputs where they are small enough to commit.

### F16. Electricity prices: partial coverage, nominal, one window

- **Severity / type / dimension:** Moderate / Method / Measurement
- **Where:** `REPORT_3.0.md:399-425`; figure 12.
- **Problem:** The full-service price covers about 40% of Duke Energy Ohio's residential
  customers (`:419-420`). Ohio's default-service prices are set by periodic auctions, so a
  two-year window is sensitive to auction timing. Prices are nominal. The report says all three
  things, which is good, but the headline ("rose twice as fast") rests on one window.
- **Fix:** Show the comparison for 2019-25 and 2021-25 as well as 2023-25, in real terms (CPI-U).
  Add an estimate for shopping customers (delivery charges from the 861 delivery-only file plus
  the supplier price), so the measure covers all households. Consider moving this result to the
  companion tracker (F5).

### F17. The peer count changes without saying which set

- **Severity / type / dimension:** Minor / Presentation / Benchmarks
- **Where:** `REPORT_3.0.md:194` ("of 19"), `:206` ("31 other metros"), `:282` ("33 metros"),
  figure 2 source line ("32 metros in the three peer sets").
- **Fix:** Name the set every time: "the Chamber's 19 peers" or "all 32 comparison metros (three
  peer sets)". Use one count for the union throughout.

### F18. "38% highly exposed" has no benchmark beside it

- **Severity / type / dimension:** Minor / Presentation / Benchmarks
- **Where:** `REPORT_3.0.md:40-41`, `:288-291`.
- **Problem:** Read alone, 38% sounds high. In `data/h17_exposure_by_group.csv` it is the 5th
  lowest of the 20 metros on the primary measure (range 35.6% to 47.5%).
- **Fix:** Add "against a peer median of about 40%" and the national value from the same ACS
  file.

### F19. Two "as of" dates

- **Severity / type / dimension:** Minor / Presentation / Provenance
- **Where:** `REPORT_3.0.md:13-14` ("Information is as of 30 November 2026");
  `:617-618` (searches run 11 December 2026); `README.md` (3.0 dated 19 November).
- **Fix:** State one information date on the title page and list any later checks with their
  dates in the vintage table.

---

## What a serious study would add

1. **A proper power statement and an equivalence reading** for the hiring test (F1, F2).
   Source: data already in `data/h1_ddd.csv` and the 2022 staffing patterns. Effort: hours.
2. **Occupation-level evidence on entry-level hiring.** Pool ACS 1-year microdata for 2018-19
   and 2023-25 across the 20 metros (H2b already does this) and add a metro-level random-effects
   estimate so Cincinnati borrows strength from peers. For a direct test of experience
   requirements, licensed posting microdata (Lightcast) through a university or Federal Reserve
   research partner. Effort: days; the postings route needs a partner.
3. **Occupational-mix change, the Yale Budget Lab method,** applied to the metro and its peers
   with ACS data: has Cincinnati's occupational mix shifted faster since 2022 than in 2016-19?
   Effort: days.
4. **Hire rates, not only hire counts,** for ages 22-24, using Census population estimates by
   age (F3). Effort: hours.
5. **Layoff notices.** Ohio and Kentucky WARN lists, coded for stated cause, quarterly. Named as
   not completed in 3.0 (`REPORT_3.0.md:651-652`). Effort: a day per quarter.
6. **The regional Federal Reserve's evidence.** The Cleveland Fed covers Cincinnati (Fourth
   District). Read its Beige Book reports and any regional survey questions on AI, and cite them
   beside BTOS. The report identified one survey but did not re-read it (`:661-662`). Effort:
   hours.
7. **Event-study charts with uncertainty bands** for the hiring test, by year, for Cincinnati and
   the peer median. Figure 15 has no bands, and its axis runs from −0.10 to +0.06 while chance
   alone spans about ±0.12, so the 2023-25 rise to +0.04 looks larger than the test can read.
   Shade the 80% chance range on the chart. Effort: hours.
8. **External review** by two readers before release, with comments and responses logged
   (F6). Effort: two to three weeks of elapsed time.
9. **A two-page summary** for the Catalyst, the Chamber and elected officials: the question,
   five findings, what is not known, three indicators to watch. Effort: a day.
10. **A CAIC metrics annex:** each Catalyst metric and each E mapped to a defined indicator with
    source, cadence and a 3.0 baseline value (F7). This turns the study into the "measure what
    AI is doing to the region's jobs" that `REPORT_3.0.md:804-805` says can be done cheaply.
    Effort: a day.
11. **A citable archived release** with a DOI and a changelog per version (F15). Effort: hours.

## Claim map (key findings)

| # | Claim as worded | Strength | Evidence | Supported at that strength? |
|---|---|---|---|---|
| 1 | Job growth is ordinary, not slow | Asserts | CES, pre-registered rank rule | Yes |
| 2 | AI has not narrowed the entry door here | Asserts a null | QWI DDD, 4 measures | No: test can rule out only a 17-23% fall (F1, F2) |
| 3 | Young hiring fell across the board; "general, not an AI problem" | Asserts cause | QWI hires by tercile | First half yes; second half no (F3) |
| 4 | Exposure average; rise with pay is national | Asserts | OEWS, 4 measures, 33 metros | Yes |
| 5 | Most exposed workers are women, graduates, best-paid | Asserts (exposure, not harm) | ACS 2024, replicate SEs | Yes; "Cincinnati-specific" flags need F4's fix |
| 6 | Assistants widely used; agents mostly announced | Asserts | Register, BTOS, AEI | Yes, with the evidence rule stated |
| 7 | Builds less AI than it trains for; 58% of gap is mix | Asserts | Patents, HERD, IPEDS, shift-share | Yes; ranks need intervals (F4) |
| 8 | Public AI community steady, smaller than peers' | Asserts | Platforms, organizer data | Yes, as labeled early indicators |
| 9 | Duke Energy Ohio prices rose twice as fast | Asserts | EIA 861 | Yes for full-service, nominal, 2023-25 (F16) |
| 10 | Data centers: investment, little employment | Asserts | QCEW 518210, agreements | Likely; count is a lower bound (F9) |
| 11 | Access typical of peers, uneven inside | Asserts | ACS B28001/2 | Yes |
| 12 | Schools moved fastest | Asserts | Register | Yes, as "found"; see F13 |
| 13 | Governments budget for AI, no published staff rules | Asserts "none found" | Register | Yes, as "none found" |
| 14 | Three of six hospital systems use AI with patients | Asserts | Systems' own records | Yes |
| 15 | Regional organizations do not measure effects | Asserts "none found" | Searches 11 Dec | Yes, as "none found" |
| Body | No sign yet of an AI productivity gain | Asserts | County GDP 2022-24 | No (F8) |

## Carry-over

First run. No earlier critique.

## Sources consulted

- Muro and Methkupally, "Mapping the AI economy: Which regions are ready for the next technology
  leap", Brookings Metro, 16 July 2025. Article page read; full PDF methodology not read.
  https://www.brookings.edu/articles/mapping-the-ai-economy-which-regions-are-ready-for-the-next-technology-leap/
- Brookings, "Policies on independence and integrity". Read.
  https://www.brookings.edu/about-us/brookings-policies-on-independence-and-integrity/
- Kinder, Gimbel, Kendall and Lee, "New data show no AI jobs apocalypse, for now", Brookings,
  1 October 2025. Read.
  https://www.brookings.edu/articles/new-data-show-no-ai-jobs-apocalypse-for-now/
- Gimbel, Kinder, Kendall and Lee, "Evaluating the Impact of AI on the Labor Market: Current
  State of Affairs", The Budget Lab at Yale, 1 October 2025. Read.
  https://budgetlab.yale.edu/research/evaluating-impact-ai-labor-market-current-state-affairs
- Stanford Digital Economy Lab, August 2026 update of "Canaries in the Coal Mine?". News page
  read; paper not read in full. https://digitaleconomy.stanford.edu/news/canariesaug26/
- Abel, Deitz, Emanuel and Montalbano, "Businesses Are Using AI to Transform Work, Not Cut Jobs",
  Liberty Street Economics, 1 September 2026. Read.
  https://libertystreeteconomics.newyorkfed.org/2026/09/businesses-are-using-ai-to-transform-work-not-cut-jobs/
- Dalton, Kahn and Mueller, "Do Online Job Postings Capture Job Vacancies?", NBER WP 35697, 2026.
  Abstract read. https://www.nber.org/papers/w35697
- McKinney, Green, Vilhuber and Abowd, "Total Error and Variability Measures for the Quarterly
  Workforce Indicators and LEHD Origin-Destination Employment Statistics in OnTheMap", 2020.
  Read. https://arxiv.org/abs/2007.13275
- Humlum and Vestergaard, "Large Language Models, Small Labor Market Effects", 2025. Listing
  only; not read. https://bfi.uchicago.edu/working-paper/large-language-models-small-labor-market-effect/
- Acemoglu, Autor, Hazell and Restrepo, "Artificial Intelligence and Jobs: Evidence from Online
  Vacancies", 2022. Listing only; not read. https://www.nber.org/papers/w28257
