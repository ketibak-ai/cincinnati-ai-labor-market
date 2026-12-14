# Pre-registration — AI and Greater Cincinnati (version 3.0)

**Written 19 November 2026, on the local branch `v3.0`, before any value for the new domains
below was downloaded or computed.** Any later change is recorded under Amendments with its
date and whether it was made before or after seeing data.

Version 3.0 is one study of how AI is affecting Greater Cincinnati: its work, its institutions
and daily life. The labor-market, adoption, capability, awareness and data-center tests in
`PREREGISTRATION.md` (H1–H16) were run on 14–16 November 2026; their results are carried into
3.0 unchanged and are not re-run. This file adds six domains, H17–H22.

## 0. What had been seen before this was written

- Every result of H1–H16.
- Release metadata: which files exist (Census microdata for 2024, ACS tables for 2025, EIA
  utility files for 2024 and 2025 and monthly to 2026, the federal school-district directory).
  No value was read from any of them.
- Search-result summaries on 19 November 2026: Ohio law (Revised Code 3301.24) required every
  public district to adopt an AI policy by 1 July 2026, with a state model policy; no state list
  of adopting districts was found; one newspaper review before the deadline found many districts
  without one; Cincinnati Public Schools adopted a policy in September 2024; Kentucky's education
  department says 80% of its districts report an AI plan and Kentucky and Indiana do not require
  one; Campbell County Schools (KY) is piloting an AI tool to shape policy; one search found no
  published AI-use policy for City of Cincinnati or Hamilton County staff; the Hamilton County
  Court of Common Pleas has a local rule on AI in filings.

Consequence: the school and public-institution domains are descriptive. The tests with a rule
(H17–H19) concern data no value of which had been seen.

## 1. Geography and peers

As in `PREREGISTRATION.md` sections 1 and 2: Greater Cincinnati = CBSA 17140 (15 counties).
Comparisons use the Chamber's 19 peers (P1). Where microdata are used, a metro is the set of
2020 PUMAs with at least half their census tracts in the metro's counties.

## 2. Research questions added

- **RQ9 Who is exposed.** Which workers in Greater Cincinnati hold the jobs most exposed to AI,
  by sex, race and ethnicity, age, education and pay, and is that pattern different from peers?
- **RQ10 Cost of living.** How have household electricity prices in the region's utility
  territories moved since 2019, against Ohio, Kentucky, the nation and the Columbus utility?
- **RQ11 Access.** Do the region's households have the computers and internet access that using
  AI requires, compared with peers, and how does that vary across its counties?
- **RQ12 Schools.** Have the region's large school districts adopted AI policies?
- **RQ13 Public institutions.** Do the region's city and county governments and courts have
  published rules for AI use?
- **RQ14 Health care.** What AI do the region's hospital systems say they use with patients?

## 3. Hypotheses, measures and decision rules

### H17 — Who is exposed. Confirmatory for the comparison with peers.

**Data.** ACS 1-year microdata, 2024, civilian employed people aged 16 and over, for Greater
Cincinnati and each P1 peer, with person weights and the 80 replicate weights.

**Measure.** Each worker's occupation is scored on language-model exposure (Felten, Raj and
Seamans; primary) and observed use (Anthropic Economic Index; secondary). A worker is "highly
exposed" if the occupation is in the top third of occupations, cut at national May 2022
employment (the cut points already used in H2b).

**Groups.** Sex. Race and ethnicity: White non-Hispanic, Black non-Hispanic, Hispanic, Asian
non-Hispanic, all other. Age: 16–24, 25–34, 35–54, 55 and over. Education: no college, some
college or associate, bachelor's, graduate degree. Pay: fifths of wage and salary income among
the metro's workers with positive earnings.

**Statistic.** For each group, its share highly exposed minus the share for all workers in the
same metro, in percentage points, with a replicate-weight standard error.

**Rules.**
- A group is described as **more (or less) exposed** if its gap is at least 5 points in size
  and at least 1.96 standard errors from zero.
- A gap is **Cincinnati-specific** only if Cincinnati's value lies outside the interquartile
  range of the 19 peers; otherwise it is described as the common pattern.
- The Black–White and women–men gaps are reported for every metro whatever they show.

### H18 — Household electricity prices. Descriptive, with one fixed comparison.

**Data.** EIA Form 861 annual files, 2019–2025, and the monthly file to its latest month.
Average residential price = revenue ÷ sales for full-service (bundled) customers, in cents per
kWh, for Duke Energy Ohio, Duke Energy Kentucky, Ohio Power Company (AEP Ohio, the Columbus
utility), and the Ohio, Kentucky and US totals.

**Rule.** Duke Energy Ohio's rise is described as **faster than its comparators** only if its
percentage increase over 2023–2025 exceeds both the Ohio total's and the US total's by at least
2 percentage points. No price change is attributed to data centers: capacity prices are set
across the PJM region, and the report says so.

### H19 — Household digital access. Confirmatory for the comparison with peers.

**Data.** ACS 1-year, 2025, tables B28001 and B28002, for CBSA 17140 and each P1 peer; ACS
5-year, 2020–2024, for each of the 15 counties.

**Measures.** Share of households with a broadband subscription of any type; share with no
internet subscription; share with no computer.

**Rule.** Greater Cincinnati is described as having **lower access than its peers** only if it
lies outside the peer interquartile range on the unfavorable side on at least two of the three
measures; **higher** by the mirror rule; otherwise within the normal range. County figures are
reported as a range, lowest to highest, with no rule.

### H20 — School district AI policies. Descriptive.

**Sample.** Every regular public school district (not charter, vocational or service centre)
in the 15 counties with enrollment of at least 5,000 in the latest federal district directory.

**Coding, per district.** *Policy found*: a board-adopted policy on AI, with its date where
shown; *guidance only*: published guidance or a plan but no board policy; *none found*: no
policy on the district's board policy site and none in two web searches. "None found" is never
reported as "no policy". Ohio districts are reported apart from Kentucky and Indiana, where no
policy is required.

### H21 — Public institutions. Descriptive.

**Sample.** The City of Cincinnati; the general governments of Hamilton, Butler, Warren and
Clermont counties (OH) and Boone, Kenton and Campbell counties (KY); the Hamilton County Court
of Common Pleas.

**Coding.** Published AI-use policy for staff (yes, with date / none found); AI items in the
current budget; court rules on AI. Same "none found" rule as H20.

### H22 — Health care. Descriptive.

**Sample.** The six hospital systems on REDI Cincinnati's largest-employer list: Cincinnati
Children's, TriHealth, UC Health, St. Elizabeth Healthcare, The Christ Hospital Health Network,
Bon Secours Mercy Health.

**Coding.** Patient-facing AI (used with or for patients, such as triage, documentation of a
visit, patient messaging or imaging) and its stage, graded as in the agent register (only a
system's own record or a named executive counts). The record's own words about staff and
patients are quoted.

## 4. What is not measured

Public attitudes to AI (no local survey exists; national polls are context only, labelled),
misinformation, fraud, privacy and mental health (no metro data separate AI from other causes).
The report names them as open questions.

## 5. Reporting

Every test is reported whatever it shows, including results against the author's expectations.
Exposure is never reported as harm: H17 describes who holds exposed jobs, not who will lose them.

## Amendments

| Date | Change | Reason | Before or after seeing data? |
|---|---|---|---|
| 19 Nov 2026 | **Correction to section 0.** The "Campbell County Schools AI pilot" seen in search summaries is Campbell County Public Schools in Virginia, not the Kentucky district. Nothing in any test depended on it. | Found while coding H20. | After |
| 19 Nov 2026 | H17: workers whose occupation has no exposure score are left out (22.5% of Cincinnati's employed on the primary measure, 24.2% on the secondary); the share scored is reported. Hispanic = any race with HISP ≠ 01. Pay fifths are cut with the main person weight and held fixed for the replicate weights. | Details the plan did not fix. | Fixed in code before any H17 value was read |
| 19 Nov 2026 | H18: the annual figures come from the "States" sheet of EIA's Sales_Ult_Cust files, Part A (full service). The 2019 file has an extra column; columns are found by header. The monthly file (861M) does not split full-service customers, so the latest-month figures are an all-customer average, and the US monthly figure is the sum of the 50 states and DC. Added as context, with no rule: the share of Duke Energy Ohio's residential customers buying their power from another supplier (delivery-only customers). | The monthly file's layout; the shopping share explains why the full-service price covers about 40% of Duke Ohio households. | During analysis, after the annual prices were seen |
| 19 Nov 2026 | H19: "no internet subscription" = B28002 rows 12 + 13 (access without a subscription, plus no access). Data from the Census table-based summary files, as no API key is held. | Definition the plan did not fix. | Before any H19 value was read |
| 19 Nov 2026 | H20: a district is in the 15 counties if its county code in the directory is (the directory's own metro field uses office location and is not used). This gives 19 districts: 16 Ohio, 3 Kentucky, none in Indiana. "Policy found" is split into "policy text seen" and "news report" so a reader can see which were checked. | Implementation. | Before coding any district |
| 19 Nov 2026 | H21: rules and policies found for bodies outside the sample (Covington, two other courts) are listed apart as context and are not counted. | They turned up in searches and are relevant. | After |
| 11 Dec 2026 | **Version 3.1.** H17 and H19: a value is called Cincinnati-specific (H17), or lower or higher than peers (H19), only if it lies outside the 10th to 90th percentile of the 19 peers, not the interquartile range. H17's group-by-group comparisons are labeled exploratory, and each is also tested against the peer median with Cincinnati's replicate-weight standard error and a Benjamini–Hochberg adjustment across all 40 comparisons. Results under the registered rule stay in `data/h17_exposure_by_group.csv`; results under both rules are in `data/h17_peer_rule_3_1.csv` and `data/h19_peer_rule_3_1.csv`. | The interquartile rule flags about half of any set of comparisons by chance (19 of 40 here); review of 3.0, finding F4. | After: every H17 and H19 value had been seen |
| 14 Dec 2026 | **Version 3.1, clarification of the 2.1 H1 rule for peers.** To count how many comparison metros show a narrowing entry door, the threshold (DDD ≤ −0.05) and the chance-range condition (below the metro's own 10th percentile) are applied on at least two of the four measures. The registered text applies the two-measure condition to the sign only. The report also gives the count on the primary measure alone (1 of 18 Chamber peers). | The registered rule was written for Cincinnati and does not say how to count peers. The 3.1 review showed the count depends on the reading. | After: every peer value had been seen. |
