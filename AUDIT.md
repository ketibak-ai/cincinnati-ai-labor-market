# Audit log — Cincinnati AI Labor Market

This file has four parts. **Version 3.1** records the corrections made after the review of 3.0.
**Part 0** records what version 3.0 restored from 2.1 and 1.0 and
the corrections made while doing so. **Part I** records every change from 1.0 to 2.1 and why.
**Part II** is 1.0's audit of the preliminary draft, unchanged.

---

# Version 3.1 — corrections after the review of 3.0 (11 December 2026)

`reviews/critique-v3.0.md` found one critical and six major problems in 3.0. Version 3.1 fixes
them in `REPORT_3.1.md`, the web page, the deck and the CAIC companion note. `REPORT_3.0.md` and
`output/AI_and_Greater_Cincinnati_3.0.pptx` stay as published, and the 3.0 page moves to
`docs/v3.0/`. No source data changed. New numbers come from `scripts/analyze_review_3_1.py` and
are checked by `tests/test_study_3_1.py`.

| Finding | What was wrong | What 3.1 does |
|---|---|---|
| F1 (critical) | 3.0 said the single-metro hiring test reliably detects a relative fall of more than about 11%. That figure is half the chance band, the point where the test has about 50% power. | At 80% power the test detects about 17% to 23% (`data/h1_power_3_1.csv`). The entry-door finding now reads "no detectable narrowing"; the precision note, attribution row, bull and bear cases, leading indicator, chart title and deck follow. The report adds the probability of Cincinnati's estimate if its true effect were the peer median (37%, 15%, 17%, 10%). |
| F2 (major) | The test classifies industries; the national research classifies occupations. 3.0 did not size the gap. | A linear approximation, from the exposure scores of industries and occupations already in `data/`, puts the gap in exposure between the most and least exposed thirds of industries at 0.46 to 0.59 of the same gap for occupations, so the national 19% would show up here at about 9% to 12%, below what the test detects (`data/h1_dilution_3_1.csv`). The exact version needs a download blocked from this environment and is listed as not completed. |
| F3 (major) | "The problem is general, not an AI problem" went beyond the evidence. | Reworded: the fall is as large where AI exposure is low, so it is not concentrated in AI-exposed work. Hire rates per resident aged 22 to 24 are listed as not completed (the source download was blocked from this environment). |
| F4 (major) | The registered interquartile rule flags 19 of 40 group comparisons when chance alone flags about 22. | 3.1 adopts the 10th to 90th percentile rule (7 of 40, against about 11 by chance) with a Benjamini-Hochberg check, labels H17 exploratory and adds rank ranges for H19. Dated amendment in `PREREGISTRATION_3.0.md`, made after every value had been seen. |
| F5 (major) | Fifteen findings across six domains with no single labor-market answer. | Key findings now split into "The labor-market answer" (1 to 7) and a "Companion tracker" (8 to 15), with a matching heading before section 5. |
| F6 (major) | No statement of authorship, affiliations, funding, review, AI-tool use or corrections. | New "About this report" section. Facts only the author knows are marked [TO FILL] or [TO CONFIRM] for her to complete before merge. |
| F7 (major) | The site's root CAIC note carried the 98% churn reading that 2.1 withdrew, and a visible "Byline not set" instruction. | Replaced the 98% clause with the 2.1 reading, added the author's name, removed the instruction and added a dated correction line. The 1.0 copy stays as published. |

**What version 3.1 changes.** This text was the report's opening section until 14 December 2026, when the author asked to take it off the website and keep it here. It is kept word for word.

> Version 3.1 responds to the critical and major findings of the review of 3.0
> (`reviews/critique-v3.0.md`). The data are unchanged. The hiring test can detect a relative
> fall of about 17% to 23%, not 11% as 3.0 said, so the entry-door finding is reworded. The gap
> between an occupation-level effect and the industry-level test is now estimated. The "not an AI
> problem" wording is narrowed. The rule for calling a result "Cincinnati-specific" is
> tightened, and ranks from survey data carry a range. The findings are grouped into the
> labor-market answer and a companion tracker. The note on the report above is new. Each change is
> listed in `AUDIT.md`, in the section for version 3.1.

**After the review of 3.1 (`reviews/critique-v3.1.md`), 14 December 2026, at the author's request.**
Its two major findings are fixed. (1) The contrast with peers: applying the registered threshold and chance-range conditions on at
least two measures (a reading logged in `PREREGISTRATION_3.0.md`), 9 of 31
comparison metros and 4 of the Chamber's 18 peers show a narrowing, so "fell behind in most peers"
and similar wording now say the peers lean negative as a group, with the counts; Cincinnati sits at
the favorable end on three of four measures. Same change in the summary, key finding 2, the
section 3 subhead, the bull case, figure 2, the web page and the deck. (2) The Cleveland Fed's
23 November 2026 district survey, read from its published brief, is now cited: 12% of 186 firms
said AI is reducing employment or hiring, and 23% named AI automation as a factor restraining
hiring plans (8% in 2025). The attribution row now reads "No named-employer evidence". The review
also corrected the chance rates for the peer rule and the groups flagged on both measures.

**Change log, 14 December 2026.** Every change made on this date, in order.

| Time (ET) | Pull request | Change |
|---|---|---|
| 12:40 | #2 | "About this report" filled with the author's answers: CAIC volunteer, unpaid, no paid role; no funding; no outside reader yet; AI tools line kept as drafted; corrections by email to keti.bakiri@outlook.com, logged in this file. |
| 12:42 to 12:51 | #2 | The two major findings of the 3.1 review fixed (peer wording, Cleveland Fed survey), as described above. |
| 12:54 | #2 merged | 3.1 published as the site's front page; 3.0 moved to `docs/v3.0/`. A `v3.0` tag on the 3.0 commit (64d9a18) was refused from the working session and is still to be added. |
| 13:54 | #3 | Page fixes. The Work card headline "No detectable change" was cut off by a no-wrap rule; card headlines now wrap and size to the card. Peer counts named: the Chamber lists 19 peers, and the hiring test uses 18 because Michigan's hiring data end in 2021 Q4 (Detroit). Figure 2 source: 31 grey metros plus Cincinnati, not 32. Key finding 7: "16th of the 20 metros compared", not "16th of 20 peers". "About this report" moved to the end of the report and page, wording unchanged. |
| 15:22 | #3 merged | Page fixes published. |
| 15:38 | #4 merged | Section 2 job growth paragraph replaced with the author's text: "Job growth kept pace with the nation. The region added 8,600 jobs between September 2024 and September 2026, up 0.7%, the same rate as the US. The typical peer metro grew 0.2%, and 7 of the 19 peers lost jobs. Cincinnati ranks 10th of 20." The two sentences on the pre-registered "slow" rule left this paragraph; the rule stays in `PREREGISTRATION.md`. |
| 15:40 | #5 merged | Key finding 1 headline "Job growth is ordinary, not slow." became "Job growth kept pace with the nation." in the report, page and deck. |
| 16:05 | issue #6 | Adding Kentucky and Indiana to the 98% replacement figure put on hold at the author's request. The plan and the missing data are recorded in the issue. Kentucky statewide, 2024–2034: 96.7% of annual openings come from replacement. The live text is unchanged. |
| 16:35 | #8 | Outlook (Section 10) lenses named by their idea only: comparative advantage, the capacity to build, AI and workers, the exponential gap. Writers credited only in Sources (Section 13), at the author's request. Each lens updated from the writers' own posts, 2024 to 13 December 2026, read at the source; paid sections not read and marked. The June 2026 State of the AI Economy report now read in the original. The New York Times site could not be read, so that columnist's entries are unchanged and the February 2026 episode is no longer cited. Deck slide and page rebuilt; new test checks that no lens writer is named outside Sources. Then, at the author's request, the exponential gap lens added the Engels' Pause parallel and the six-scenario model from the 12 December post (scenario details paid). |
| 16:40 | #8 merged | Outlook lenses named by idea published, at the author's word. |
| 16:45 | #9 | Opening summary under the byline replaced with the author's four paragraphs, word for word (spelling and grammar fixed with her approval, plus two wording fixes she accepted: "as far as the test can detect" and "One outlook we draw on argues"). The page now shows all four paragraphs. New test. |
| 16:47 | #9 | Two lines fixed at the author's word, after the research critic flagged them: young hiring "held up here relative to older workers" (the test is relative; absolute hiring fell 9%), and the rules line now names the City of Cincinnati and the seven largest counties (Covington has a policy). |
| 16:47 | #9 merged | Opening summary published. |
| 16:49 | #10 | "What version 3.1 changes" taken off the website at the author's request and moved word for word into this file (Version 3.1 section). Its link in the page navigation is gone with it. |
| 16:49 | #10 merged | Published. |
| 18:52 | #11 | Wording and chart labels only, at the author's word: 2022 now reads as the last full year before ChatGPT (live 30 November 2022), and 2021–2022 as the before period. Data-center jobs "since ChatGPT: from 1,576 in 2022, the last full year before it, to 1,977 in 2025" in key finding 10 and section 6, shorter form on the page board and the deck. Output per worker "from 2022 to 2024" in section 6 and "from 2022, the last full year before ChatGPT, to 2024" in the Outlook. Timing check: "lowest in 2021–2022, before ChatGPT". The timing and electricity-price charts redrawn as new 3.1 files with 2021–2022 shaded and labeled "Before ChatGPT" (the 3.0 archive keeps its charts). Book year "(2021)" dropped from the exponential gap lens (kept in Sources). Hiring test years stay 2018–19 against 2023–25, at the author's word. No numbers or methods changed. New test. |
| 19:03 | #11 merged | Merged at the author's word ("Merge"). |
| 15 Dec 19:45 | #18 | Author review of 15 December, both rounds: 30 comments logged in REVIEW-COMMENTS-2026-12-15.md; 98% explained against Ohio and the US; exposure and pay gap explained step by step; 20 metros throughout (33 removed); peers are the Chamber's 19; Cleveland Fed labeled as its district; study question in her words; decision-rule line removed; "What the research says" rewritten and kept. Anthropic and Microsoft measures kept. Merged at her word ("Merge, keep research"). |
| 15 Dec 19:09 | #12 | At the author's word: a fifth Outlook lens, recursive self-improvement and the intelligence explosion, from The Anthropic Institute Working Paper 2026-04 (dated 10 December 2026; 2026-04 is the series number, not a month) with the strongest counter-view (Imas and Garicano, 13 November 2026), both read at the source. Interpretation, not a finding; writers credited in Sources only; the Anthropic tie disclosed in Sources and on the deck slide. Figures quoted as the sources state them. Review: no critical points; one major (the authors' pacing condition) and seven minor points fixed. Heading now "Five lenses"; new deck slide; test extended. |
| 15 Dec 19:16 | #12 merged | Merged at the author's word (a thumbs-up on the merge question). |
| 15 Dec 19:18 | #13 | At the author's word, the report, page and deck read as one finished report: every mention of earlier versions (1.0, 2.1, 3.0, 3.1, "draft work", rules "adopted in 3.1", findings that "stand" or are "withdrawn") reworded to state the current finding. The page's links to the archive removed from the menu and footer. All earlier versions kept as they are: the archive page, `docs/v3.0/`, `docs/v2.1/`, `docs/v1.0/`, branches and this log. No numbers or methods changed. New test. |
| 15 Dec 19:27 | #13 merged | Merged at the author's word ("Merge"). |
| 15 Dec 19:58 | #14 | At the author's word, Section 3 (Work) rewritten for an educated reader who is not a statistician: the question, the answer, what the test can and cannot detect, and each check in a sentence or two, with no formulas. New section 13, Statistical appendix (A1 to A12), after Sources and before About: data and vintages, exposure scoring, the hiring test's groups, periods, formula, chance range, power, industry-versus-occupation dilution, peers and checks, the occupation test with replicate standard errors, regional exposure, who holds exposed jobs, rank ranges and known limits. "Methods in brief" folded into it and removed; Sources renumbered 12. No number, method or finding changed. The critic found no wrong numbers and 4 major and 11 minor wording points, all fixed. Among them: the decision rule is now quoted as registered, with this study's reading named and the literal reading's peer count (22 of 31; 14 of 18) given; the chance range is described as excluding Census confidentiality noise; and the pre-registered 2022 sensitivity before-period is disclosed as not run. Equation blocks added to the page builder. New test. |
| 15 Dec 21:02 | #14 | Script for the pre-registered 2022 sensitivity before-period added (scripts/analyze_hiring_pre2022.py; 2022Q1–2022Q4 against 2023Q1–2025Q4, primary test otherwise unchanged, with a rerun of 2018–19 to confirm the Census vintage). Not run: the Census site was not reachable from the working session, and the author set the check aside for now. Tested on made-up data only. No report text changed; the appendix already states the check was not run. |
| 15 Dec 21:26 | #14 merged | Merged at the author's word ("Merge"). |
| 15 Dec 21:50 | #15 | At the author's word, the technical terms left in Section 3 moved out: the chance range's "10th–90th percentile" label, "at least 1.96 standard errors", the peers' "10th to 90th percentile" and the pay "gradient" now read in plain words, with pointers to the appendix. New appendix part A13, Terms explained: change in logs, percentile, median, middle half, chance range, what the test can detect, normal distribution, peer-median check, standard error, 1.96 standard errors, twice the standard error, margin of error, many tests at once, outside the peers' range, rank range and pay gradient, each with the study's own numbers. No number, method or finding changed. The critic found no wrong numbers and no critical issues; 3 major and 10 minor wording points in the diff fixed (among them: the reading rule now stated as "less than 1 time in 20" to match 1.96 standard errors; why logs are used; the pay gradient compares the top and bottom fifths only). New test. |
| 15 Dec 21:51 | #15 merged | Merged at the author's word ("Merge"). |
| 15 Dec 23:40 | front page | At the author's word ("1.0 with right numbers"): the front page now carries the 1.0 study in its own short shape, with every figure or claim that later work corrected replaced by the corrected one (C1, C3, C4, C6 to C12, D2), the version banner and byline placeholder removed, an author note added, British spellings made American, and the paragraph on the City's AI-readiness grade removed (it named the task force chair and held the budget claim C2). The general AIOE column and the Ohio and Kentucky rows of the exposure table are removed, because no corrected figures exist for them. The 3.1 report is unchanged: it moves to the unlinked page `docs/v3.1/` and is kept on the branch `report-3.1` (at 9fac686). `docs/v1.0/` stays as published. Built by `scripts/build_site_1_0_live.py`; every changed sentence, before and after, is in `output/front_page_changes.md`; checked by `tests/test_front_page.py`. |
| 15 Dec 10:50 | front page leftovers | At the author's word ("Fix leftovers first"): (1) the front page links a new workbook, `docs/Cincinnati_AI_Labor_Market_Data.xlsx` (27 sheets), built by `scripts/build_workbook_corrected.py` from the November workbook: a Corrections sheet (C3, C4, C6 to C11), six sheets of corrected figures from `data/h4`, `h10`, `h6`, `h9` files, Summary_KeyFindings B17:B18 as live formulas over H4_Exposure_Peers (0.0792 and 0.0948), the crosswalk pay step beside the code-only quintiles, Kroger and Fifth Third recoded, American spelling. The November workbook stays unchanged for the archive page. (2) The task force row no longer names the chair. (3) The companion note drops its line about an earlier version. Checked by `tests/test_front_page.py::test_leftovers_fixed`. |
| 15 Dec 10:52 | #16 merged | At the author's word ("Merge"), after the leftovers above. |
| 15 Dec 11:20 | #17 | Front page now carries 2.1 with the claims later work corrected, at the author's word ("2.1 with right numbers"). Six claims corrected from the 3.1 review: peers lean negative (9 of 31; 4 of 18), precision 17% to 23%, postings per residents aged 18 to 64, Brynjolfsson revised August 2026, Cleveland Fed survey (12% of 186 firms), Klein May 2026 quote. Version banner, version wording and draft byline removed. Outlook lenses named by idea, job growth line, author note added per her earlier rules. Nothing dated after 30 November 2026; no recursive self-improvement lens. Corrected 1.0 front page saved on branch front-1.0-corrected. 2.1 and 1.0 archive pages kept as published. |
| 15 Dec 14:10 | #17 | Young-worker hiring taken out of the study page at the author's word ("I need to separate the hiring of young people as a separate topic. It should not be part of the study."). Removed: key findings 1 and 2, section 8 hiring test, peers, young workers and checks (section 8 now "Two employers, two paths"), early-career research paragraph, three attribution rows, two leading indicators, the workforce boards policy paragraph, the hiring-test method, the Census hiring data rows and sources, hiring lines in the outlook. Title drops "Hiring"; the question now asks how far people and firms have taken up AI. Removed parts kept whole in separate-topics/young-worker-hiring/from-the-study-page.html; data, scripts and tests unchanged. |
| 15 Dec 14:40 | #17 | Young-worker hiring taken out of the 3.1 report as well, at the author's word ("I need that out of 3.1 too"; it becomes its own study later). Removed: one opening sentence, key findings 2 and 3 (the rest renumbered 1 to 13), the entry-door test and its checks in Section 3, the early-career research note, hiring rows in the attribution table, leading indicators and implications, hiring lines in the outlook, bull and bear cases, hiring-only sources, and appendix parts A3 to A9 with their terms. Appendix renumbered A1 to A6; the standard-error formula now sits in A4. Summary board on the page now shows job growth and average exposure. All 38 removed parts are kept unchanged in `separate-topics/young-worker-hiring/from-report-3.1.md`; data, scripts, figures and tests stay. Script: `scripts/separate_hiring_3_1.py`. The 3.1 slide deck is unchanged. |
| 15 Dec 14:20 | #17 | Front page changed from 2.1 to the 3.1 report at the author's word ("I want 3.1 live with what we just discussed"; "Keep RSI"): young-worker hiring out, the recursive self-improvement lens kept. `scripts/build_site_3_1_live.py` builds `docs/index.html` from the 3.1 page; `build_site_2_1_live.py` is no longer run. Task force row names Mayor Aftab Pureval and County Clerk of Courts Pavan Parikh, as in 1.0, at her word ("Keep the names"). Corrected 1.0 and 2.1 front pages saved on branches `front-1.0-corrected` and `front-2.1-corrected`; archive copies unlinked. Archive notes updated. Merged at her word. |

---

# Part 0 — Version 3.0: material restored from 2.1 and 1.0 (11 December 2026)

The first draft of the 3.0 report (19 November 2026) was written as a standalone report and left
out most of 2.1's comparative results and 1.0's regional-institutions record, although the
README described it as the complete study. At the author's request these were restored to
`REPORT_3.0.md`, the 3.0 web page and the 3.0 deck, with every carried-forward figure recomputed
from `data/` by new tests (`test_carried_*` in `tests/test_study_3_0.py`).

**Restored:** the regional economy against the peers (job growth, the 98% replacement share,
the labor-force decomposition); exposure against the peers, the band robustness check and the
national wage gradient; the hiring test's result table, interest-rate, timing, headcount and pay
checks, with a new timing chart (`docs/figures/fig15_hiring_timing.png`); state AI use from the
Anthropic Economic Index; AI job postings and who places them; the literature review; the
outlook (Smith, Klein and Thompson, Klein, Azhar; Acemoglu and Autor; bull case, bear case,
leading indicators); the data-vintage table; sources grouped by type; the list of what was not
completed or not verified; the full data-center material (facilities by status, the three jobs
tests, public money, state and local policy as of 30 November 2026); 1.0's regional
organizations (Chamber, REDI, Catalyst, RUDI, AI Ready Ohio).

**Added:** a statement of the hiring test's precision (chance alone spans about 0.23 log points,
so one metro's test reliably flags only a fall of more than about 11%); OhioX's 2026 survey with
its method; Marketplace's reporting, cited by story and date; The Economist/YouGov poll on data
centers (The Economist's own articles could not be read: its site blocks automated access);
Klein's May 2026 column and February 2026 episode; Smith's 2026 posts; Azhar's September 2026
interview. Every new external figure is recorded with its URL and source type in
`data/v3_external_sources.csv`.

### Corrections made in 3.0

| # | Was | Now | Evidence |
|---|---|---|---|
| D1 | 3.0 draft: postings naming AI tools "7.8 per 100,000 residents" | 7.8 per 100,000 residents **aged 18 to 64**, the denominator actually used | `CALCULATIONS.md` (Postings 7.8 per 100,000 = 107 / 1,378,472 residents aged 18–64) |
| D2 | 1.0: "about 1,209 certificates awarded in Cincinnati in 2026" (AI Ready Ohio; `data/local_institutional_sources.csv:34`) | Withdrawn. JobsOhio reports 1,500 certified statewide in 2026 by 10 September and publishes no Cincinnati count; a Cincinnati figure near 1,209 cannot be reconciled with that | JobsOhio release, 10 September 2026 |
| D3 | 1.0 audit: OhioX figures from "roughly 270 self-selected leaders" | The 79% / 57% / 21% figures come from the **58** statewide survey respondents, which OhioX calls "a sample of convenience" (38% at firms under 10 employees; 5% in Cincinnati); the 270 includes roundtable and summit participants | OhioX, *2026 State of AI Report*, methods pages ("Our findings are derived from"; "Who Did We Hear From") |
| D4 | 2.1 and the 3.0 draft cited Brynjolfsson, Chandar and Chen (2025) only | The paper was revised in August 2026; both versions are now acknowledged | Stanford Digital Economy Lab |
| D5 | 2.1: Klein's writing on AI risks "not confirmed, not cited" | Confirmed and cited: "Why the AI Job Apocalypse (Probably) Won't Happen", *New York Times*, 3 May 2026 | Syndicated full text read |

---

# Part I — Changes from 1.0 to 2.1

Version 2.0 was an unpublished design stage (13 November 2026). Version 2.1 (16 November
2026) is the first version after 1.0 with results. This part records every correction to a
1.0 number or claim, what was done about each of the reviewer's objections, and what changed
in method.

### Corrections to 1.0

C1–C5 were found at the design stage; C6–C12 came from the 2.1 analysis.

| # | 1.0 said (where) | Correction | Evidence |
|---|---|---|---|
| C1 | "The region's nineteen facilities hold roughly 565 MW" (`archive/v1.0/report.txt:1509`); recorded as existing capacity (`data/local_institutional_sources.csv:20`) | 565+ MW is the Chamber's estimate for **17 existing and 2 planned** facilities, the two planned hyperscalers being the largest. It mixes operating and announced capacity and does not state the MW basis. | Chamber, *Data Centers: A Cincinnati Regional Perspective*, 12 Oct 2026 (`raw/local_institutions/chamber_data_centers_2026.txt:53-55, 103-110`) |
| C2 | "Neither the task force nor a training lab appears in the approved FY2026–2027 budget" (`archive/v1.0/report.txt:1462`) | The approved FY2026–2027 budget includes "MidWest Con – AI Investment – $50,000"; the approved FY2027 update includes "Plans Examination Artificial Intelligence Enhancement", $300,000 (capital). | City of Cincinnati budget documents; CitiCable recording of 4 May 2026 |
| C3 | Fifth Third "has announced no reductions at all" (`README.md:48-50` and the 1.0 site) | Merger-related layoffs followed the Comerica acquisition (1 Feb 2026). Merger-attributed, not AI-attributed; none reported in Cincinnati. | Reporting identified at the design stage; Texas WARN notice not retrieved |
| C4 | Kroger AI attribution "Partly" (`archive/v1.0/report.txt:1008`; `data/ai_adoption_employers.csv:2`) | Coded "technology named, AI not named" on the memo text as reported. "Partly" is retired. | Reporting identified at the design stage |
| C5 | "Thirteen checks" (`README.md:147`; `VERIFICATION.md:64`); a test label calling the LM-AIOE value "observed exposure" | The 1.0 suite runs 16 checks; the label should read language-model AIOE. No number changes. | `python tests/test_study.py` |
| C6 | Language-model exposure 0.0884 for Cincinnati and 0.0931 for the nation (`CALCULATIONS.md` section 4) | **0.0792 and 0.0948.** 1.0 joined the Felten scores by code only; they are published on 2010 occupation codes and the employment data use 2018 codes, so 20% of employment went unmatched. 2.1 carries the scores across with the BLS crosswalk (coverage 97.5%). The conclusion (average exposure) is unchanged; the gap to the nation is 0.016, not 0.005. 1.0's figures remain correct for 1.0's method and its tests still pass. | `scripts/build_industry_exposure.py`; `data/h4_exposure_peers.csv`; `tests/test_study_2_1.py::test_h4_exposure_average` |
| C7 | "The real fragility is slow growth" (`README.md:27-32`) | Growth of 0.735% from Sept 2024 to Sept 2026 equals the nation's (0.723%) and ranks 10th of 20 against the Chamber's peers (median 0.187%). **Withdrawn.** | `data/h9_growth_peers.csv`; `test_h9_growth_not_slow` |
| C8 | 98% of projected openings are replacements: "the most consequential number in this study" | Replacement is 96.3% to 101.3% of openings in every other Ohio metro file, 99.1% for Ohio and 96.6% nationally. Cincinnati's growth share (2.05%) exceeds six of seven other Ohio metros'. A property of the projection method. | `data/h9_projection_growth_share.csv`; `test_h9_replacement_share` |
| C9 | The labor force shrank by about 9,400 | The LAUS fall is entirely between Sept 2025 and Sept 2026 (model-based, revised each March). ACS shows 1,215,870 (2024) and 1,235,990 (2025). Not established. | `data/cincinnati_laus_history.csv`; `data/h9_labor_force_decomposition.csv`; `test_h9_labor_force` |
| C10 | "Cincinnati is buying AI capability rather than building it" | 57.9% of the computing-jobs gap is industry mix; 42.1% is within industries. Restated. Capability ranks: patents 16th, computing R&D 14th, awards 8th of 20. | `data/h6_shift_share.csv` and the three `h6_*` files; `test_h6_shift_share`, `test_h6_capability_ranks` |
| C11 | Exposure rising with pay presented as a Cincinnati finding | Positive in all 33 metros and the nation; Cincinnati's gradient (1.03) is below the nation's (1.20) and below the peers' middle half. | `data/h10_wage_gradient.csv`; `test_h10_gradient_is_national` |
| C12 | "No measurable AI-caused job losses"; the entry-level risk "hard to see in job counts" | Now tested. No narrowing of the entry door in AI-exposed industries in Cincinnati (−0.04 to +0.03, inside the chance range); young workers' hiring fell in every industry group. | `data/h1_ddd.csv`; `test_h1_cincinnati_entry_door` |

Also noted: BLS suppresses most private-sector cells in the Cincinnati MSA-level QCEW file
(19 of 20 sectors in 2024). 1.0's county tables were unaffected because they used county
files.

### The reviewer's objections and what 2.1 did

Verdicts are from the 2.0 design memo (`RESEARCH_DESIGN_MEMO.md`, section 3).

| # | Objection | Verdict | What 2.1 did |
|---|---|---|---|
| 1 | Title promises an effect the paper doesn't find | Partly | Title names what was tested. Key finding 1 states the result of the test, including what it could not detect |
| 2 | Dismisses the Chamber's model output while relying on its own | Valid | Both labeled as model output; the 98% compared with other projection files (C8) |
| 3 | Strongest material buried | Partly | "Numbers in circulation" box; corrections table on page 1 |
| 4 | Distributional results are national patterns | Valid | Tested (C11); said plainly |
| 5 | Rejects 2019 baselines, relies on 2022-base projections | Partly | Projections used only as labeled context; the hiring test uses observed flows |
| 6 | Labor-force decline never decomposed | Valid | Decomposed on the ACS window (C9) |
| 7 | Low computing LQ may be industry mix | Valid | Shift-share run as the reviewer specified (C10) |
| 8 | 98% near-mechanical; +0.7% has no comparator | Valid | Both given comparators (C7, C8) |
| 9 | No research question | Valid | Stated in section 1 |
| 10 | No literature review | Valid | Section 2; every work cited was confirmed to exist |
| 11 | Exposure band moved from 0.50 to 0.40 with no robustness check | Partly | Shares reported at 0.30, 0.40 and 0.50 |
| 12 | Potential-versus-revealed result rests on one index | Valid | Microsoft's applicability score added as a second revealed-use measure; Eloundou et al. as a second potential measure |
| 13 | Reproducibility is the real contribution, and buried | Partly | "How this study is checked" on page 2 |
| 14 | Three news stories buried | Partly | "Numbers in circulation" gives each, with both ratios for the 3,203 figure |
| 15 | The Richardson line | Valid | Name removed from the findings; role described; the recording cited in the design memo; a request for comment drafted, **not sent**; the audio still needs a human check |
| 16 | Kroger "Partly" | Valid | One three-way rule applied to every employer (C4) |
| 17 | Kroger and Fifth Third told in two table rows | Partly | A case box in section 8 |

### What changed in method

- **Comparisons, not levels.** 19 Chamber peers (P1), 25 metros by population (P2) and 10 by
  industry structure (P3), fixed by rule before any value was computed.
- **Pre-registration.** Hypotheses H1–H16 and their decision rules were committed before the
  data they cover were examined. 21 deviations are listed in `PREREGISTRATION.md`.
- **New lenses.** Awareness and participation (events, communities, search interest);
  adoption with a register of AI agents; capability; output per worker; a full data-center
  section.
- **Not completed in 2.1:** WARN notices; employer presence at events; training on offer;
  event censuses for comparison metros; the participation index. Each is stated in the report.
- **Tests.** 24 new checks in `tests/test_study_2_1.py`. The 16 checks for 1.0 are unchanged
  and still pass.

---

# Part II — Audit of the preliminary draft (1.0, unchanged)

The study in this repository began as an independent verification of an earlier draft research
paper and presentation on AI and the Cincinnati labour market. This document records what that
audit found. Every check below was run against the datasets in `data/`, which are extracted from
primary government sources and reproduce from the scripts in `scripts/`.

The draft's own self-assessment was unusually honest and caught several of its problems before
this audit did. Where that is the case it is said so. The conclusions below are not a judgement
of effort; they are a record of which figures can be carried forward and which cannot.

---

## Summary

| | Finding |
|---|---|
| **Verified correct** | Every BLS occupational employment figure in the draft. All eight checked matched the source exactly. |
| **Superseded** | The headline metro employment figure, which came from an older data vintage. |
| **Materially wrong** | The Ohio projections, which are statewide figures used in a regional study. Overstated by a factor of six. |
| **Not what it is called** | The 31.2% "AI exposure" indicator, which measures occupational composition, not exposure. |
| **Correctly labelled** | The national and state-level AI adoption statistics, which the draft did not present as local. |

---

## 1. The occupational figures are correct

Checked against BLS Occupational Employment and Wage Statistics, May 2025, Cincinnati OH–KY–IN
MSA, extracted by series identifier in `scripts/parse_oes.py`.

| Figure in the draft | Claimed | Actual | Verdict |
|---|---|---|---|
| Office and administrative support | 125,530 | 125,530 | Exact |
| — as a share of area employment | 11.4% | 11.40% | Exact |
| Customer service representatives | 19,410 | 19,410 | Exact |
| General office clerks | 16,750 | 16,750 | Exact |
| Management share | 7.6% | 7.59% | Exact |
| Business and financial operations share | 6.6% | 6.64% | Exact |
| Computer and mathematical share | 2.9% | 2.94% | Exact |
| Architecture and engineering share | 2.1% | 2.12% | Exact |
| Legal share | 0.6% | 0.57% | Exact |

Area total employment is 1,101,030. The draft's extraction from BLS is sound, and these figures
carry forward into this study unchanged.

---

## 2. The metro employment figure was a superseded vintage

The draft reported **1,179,300** jobs for August 2026. The CES extract in this repository, taken
from the BLS flat files, gives:

| Series | Aug 2026 | Sep 2026 |
|---|---|---|
| Not seasonally adjusted | 1,181,600 | 1,178,200 (preliminary) |
| Seasonally adjusted | 1,175,100 | 1,175,100 |

1,179,300 matches neither series. It is an earlier vintage of the August estimate, superseded by
revision before the draft was circulated. The draft identified this discrepancy itself and
declined to defend the number, which was the right call.

This study uses September 2026 as its end point and labels it preliminary.

---

## 3. The Ohio projections are statewide, and a regional file existed

This is the most serious finding.

The draft reported **636,978 annual job openings** and **69,054 annual office and administrative
support openings**. Both are **Ohio statewide** figures presented in a study of Greater Cincinnati.

The draft disclosed this, but explained it as a data limitation — that a Cincinnati-specific count
"was not available for this analysis." That explanation does not hold. ODJFS publishes long-term
occupational projections for the Cincinnati area in the same series, as
`LTOP_Cincinnati2032.xlsx`. It is the file this study uses.

| | Draft (Ohio statewide) | Correct (Cincinnati) | Overstatement |
|---|---|---|---|
| Total annual openings | 636,978 | **101,316** | 6.3× |
| Office and admin annual openings | 69,054 | **11,053** | 6.2× |
| Office and admin change to 2032 | −7.2% | **−6.4%** | — |

The error is not one of disclosure but of sourcing: the regional data existed and was not used. A
reader who took 636,978 as a Cincinnati figure would overstate the region's annual hiring
opportunity by more than half a million positions.

**The regional file carries its own trap.** It is titled "Cincinnati Metropolitan Statistical
Area" but covers only the Ohio portion — base employment 907,032 against the metro's 1,101,030.
Every Northern Kentucky and Indiana job is excluded. This study labels all projections
Ohio-portion throughout, and documents the mislabel.

**A point the draft made and this study agrees with:** projected annual openings are not current
vacancies. They include exits from the labour force and transfers between occupations. In the
Cincinnati Ohio portion, growth accounts for 2,074 of the 101,316 — 2.0%.

---

## 4. The 31.2% indicator is not an exposure measure

The draft constructed a figure of 31.2% by summing the Cincinnati employment shares of six
occupational groups: office and administrative support, management, business and financial
operations, computer and mathematical, architecture and engineering, and legal.

**The arithmetic is right.** Those six shares sum to 31.25%, covering 344,100 jobs. The draft also
stated plainly that this was its own constructed indicator rather than a published statistic, and
that it should not be read as a measured exposure rate. That disclosure was correct and necessary.

**The direction is defensible.** Measured against observed AI task exposure, those six groups do
carry higher exposure than the rest of the economy — 0.254 against 0.070, employment-weighted.
Selecting them was not arbitrary.

**But as a ranking it fails.** Measured exposure by major group, Cincinnati MSA:

| Group | Observed exposure | In the 31.2%? |
|---|---|---|
| Computer and mathematical | 0.348 | yes |
| Office and administrative support | 0.328 | yes |
| Business and financial operations | 0.299 | yes |
| **Sales and related** | **0.296** | **no** |
| Legal | 0.203 | yes |
| Educational instruction and library | 0.181 | no |
| Arts, design, entertainment, sports, media | 0.180 | no |
| Management | 0.130 | yes |
| Healthcare practitioners and technical | 0.054 | no |
| **Architecture and engineering** | **0.044** | **yes** |

Architecture and engineering is included at 0.044 — *below* healthcare practitioners, which is
excluded, and barely above construction. Management is included at 0.130, below two excluded
groups. Sales, at 0.296, outranks three of the six groups the indicator does include, and is left
out entirely.

The consequences, counted in jobs:

- **56,730 jobs** inside the six groups score at or below 0.05 — near-zero measured overlap. That
  is 17.3% of the population the indicator calls exposed.
- **20,810 jobs** outside the six groups score above 0.40 — genuinely high exposure, not counted.
- Only **24.4%** of the jobs the indicator labels exposed actually score above 0.40.

**The underlying problem is conceptual.** Selecting whole major groups produces a measure of
occupational composition, not of exposure. It also silently mixes two different things. Architecture
and engineering scores **+0.942 on AIOE**, which measures what AI could in principle do, but
**0.044 on observed exposure**, which measures what AI is actually used for. High potential,
almost no observed use. An indicator built from group membership cannot tell those apart, and the
distinction is the centre of the question being asked.

**What measurement gives instead.** Joining published exposure scores to occupational employment
at six-digit SOC, this study finds Cincinnati's employment-weighted generative-AI exposure is
**0.088 against a national 0.093** — a gap of 0.005 standard deviations. 41.4% of metro employment
sits in occupations with no measured task overlap at all; 10.0% sits above 0.40. The region is
ordinary. No single percentage of "exposed jobs" is reported, because exposure is continuous and
collapsing it to a count is what produced the 31.2% in the first place.

---

## 5. The national and state statistics were handled correctly

The draft cited Brookings national estimates, US Census Bureau business adoption rates (19.8%
of US businesses; 33.9% in finance and insurance) and OhioX survey findings (79% / 57% / 21%).
In its self-assessment it stated that none of these are Cincinnati figures, that the Census data
are national, and that the OhioX survey drew on roughly 270 self-selected leaders statewide rather
than a representative census.

That is the correct treatment and no correction is needed. This study does not use these figures,
preferring employer disclosures that can be tied to named Cincinnati organisations.

The Brookings citations in the draft, including a reported 24.1% figure for Cincinnati STARs in
highly AI-exposed gateway occupations, were not verified in this audit. If that figure is
accurate it is the closest published external benchmark to this study's subject and is worth
checking against the source directly.

---

## 6. What the draft identified as missing, and what now exists

The draft listed five open research questions. Four are now answered in this repository.

| Open question in the draft | Status |
|---|---|
| How many jobs are currently advertised in the metro | **Still open, and not answerable.** The posting source caps its count at 10,000. This study reports no share-of-postings statistic for that reason. |
| Which occupations gained or lost advertised openings | Partly: posting counts by employer and term, October 2026 snapshot. No 12–24 month local series exists. |
| How often local ads request AI skills | Answered: AI-skill postings grew 159% in the year to September 2026, from a small base — roughly 1,008 postings, against 906 mentioning nursing. |
| Which employers are implementing AI, by consistent method | Answered: employer evidence drawn from filings and company releases, with internal memo reporting labelled secondary. |
| Whether employment change can be attributed to AI | Answered in the negative, and deliberately. No regional dataset isolates AI-caused separations. This study attributes nothing it cannot source. |

---

## 7. Method convergence

The draft's closing recommendation was to adopt the Brookings Metro approach: measure occupational
exposure, join it to local employment, and compare metros rather than extrapolate national
findings. That is the method this study uses. Exposure scores are joined to BLS occupational
employment at six-digit SOC, bands are set on the national unweighted distribution so a band means
the same thing in every geography compared, and results are cross-checked against New York Fed
national benchmarks.

Where the two approaches differ is in what gets reported. This study does not produce a single
headline percentage of exposed jobs, because the distribution does not support one.

---

## What carries forward

| From the draft | Disposition |
|---|---|
| BLS occupational employment figures | Carried forward unchanged |
| The projected-openings-are-not-vacancies caveat | Carried forward and made prominent |
| The separation of exposure, hiring demand and displacement | Carried forward; it is the study's organising distinction |
| Metro employment total | Replaced with the current vintage |
| Ohio statewide projections | Replaced with the Cincinnati Ohio-portion file |
| The 31.2% indicator | Not carried forward |
| National AI research used for framing | Retained as national context, never as local measurement |

Two corrections made during this study's own work are documented in `CALCULATIONS.md` rather than
quietly fixed: an occupational misclassification that double-counted national employment by about
58%, and four wrong values in an exposure-band table. Both were caught by reproducibility checks
written for that purpose. The same checks are what make the findings above verifiable rather than
asserted.
