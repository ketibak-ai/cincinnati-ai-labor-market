# AI and Greater Cincinnati: Work, Institutions and Daily Life

**Keti Bakiri** · Draft work, 19 November 2026

*An independent study of the 15-county Greater Cincinnati metro (Ohio, Kentucky and Indiana).
It follows the format of a metropolitan policy report and has no affiliation with any research
institution. Every test was registered before its data were seen (`PREREGISTRATION.md`,
`PREREGISTRATION_3.0.md`); every number is reproduced by the scripts and tests in this
repository.*

---

## Key findings

**Work**

1. **AI has not narrowed the entry door to exposed work here.** After 2022, hiring of
   22-to-24-year-olds in the industries most exposed to AI moved no differently from hiring in
   less-exposed industries. In most of the region's peer metros it fell behind.
2. **Young people's hiring fell anyway, across the board.** New hires aged 22 to 24 fell 9%,
   16% and 11% in the most, middle and least exposed thirds of industries. The problem is
   general, not an AI problem.
3. **The workers most exposed to AI are women, graduates and the best-paid.** 38% of the
   region's workers hold highly exposed jobs. Women are 6 points above that share, graduate
   degree holders 22 points above and the best-paid fifth 19 points above; workers aged 16–24
   and those without college are 17 to 18 points below. This is the pattern in every peer
   metro. Exposure measures what AI can do in a job, not who will lose one.

**Firms and capability**

4. **Firms use AI assistants widely; agents are mostly announced, not running.** Eight large
   employers have an assistant or other AI system in production on the record. One local firm,
   a technology vendor, documents agents in production. About 22% of Ohio businesses, 23% of
   Kentucky's and 20% of Indiana's use AI, against 24% nationally.
5. **The region builds less AI than it trains for.** It ranks 16th of 20 peers on AI patents
   per resident, 14th on university computing research and 8th on computing graduates. It has
   about 4,900 fewer computing jobs than the national rate implies; 58% of that gap is its
   industry mix.
6. **The public AI community is steady and smaller than peers'.** The main community group held
   35 of 36 scheduled monthly meetings in three years. On three comparable measures of
   participation the region ranks 15th, 10th and 17th of 20.

**Daily life**

7. **Household electricity prices in Duke Energy Ohio's territory rose twice as fast as the
   state's and the nation's.** The full-service residential price rose 14.3% from 2023 to 2025,
   against 6.1% for Ohio and 7.3% for the US. This study cannot attribute the rise to data
   centers, and does not.
8. **Data centers bring investment, little employment.** Data-center industry jobs rose by 401
   in 2022–2025. The region's one public job commitment is 120 jobs for 250 megawatts.
9. **Household access to computers and the internet is typical of peer metros, but uneven
   inside the region.** 95% of the region's households have broadband, 8th of 20 metros. Across
   its counties the share runs from 81% (Pendleton, KY) to 95% (Warren, OH).

**Institutions**

10. **Schools have moved fastest, because Ohio required it.** Of the 16 large Ohio districts in
    the region, 8 have an AI policy on the record, 2 have published guidance only and for 6 none
    was found after the 1 July 2026 deadline. No policy was found for the three large Kentucky
    districts, where none is required.
11. **Local governments have budgets for AI but no published rules for staff.** No staff AI
    policy was found for the City of Cincinnati or any of the seven largest counties. The
    county's main trial court requires anyone filing to disclose AI help. The City budgets
    $350,000 for two AI items.
12. **Three of the six large hospital systems are using AI with patients, on their own
    record.** Bon Secours Mercy Health, The Christ Hospital and TriHealth document AI in visit
    notes, cancer detection, virtual nursing and a patient assistant. Cincinnati Children's
    reports research. Nothing qualifying was found for UC Health or St. Elizabeth.

---

## 1. What this study asks and how

The question is how AI is affecting Greater Cincinnati: its jobs, its firms and its capacity to
build AI, and the parts of daily life and public institutions where AI already shows up. Three
kinds of evidence are used and kept apart:

- **Measured outcomes** (hiring, employment, prices, household access), from federal data, with
  the region compared against the 19 metros the Cincinnati Regional Chamber uses as its peers.
- **Records of what organizations say they do** (employers, schools, governments, hospitals),
  each graded by source. Only an organization's own record or a named executive counts.
- **Signals of awareness** (meetings, members, searches), treated as early indicators, never as
  evidence of an economic effect.

Each test had a decision rule written down before its data were downloaded. Results are
reported whatever they show. Where a search found nothing, the finding is "none found", never
"none exists".

## 2. Work: hiring, exposure and who holds exposed jobs

### The entry-door test

The concern raised by national research is that AI first shows up as fewer openings for young
workers in the jobs it can do. The test compares hires of 22-to-24-year-olds against hires of
35-to-54-year-olds, in the most AI-exposed third of industries against the least exposed third,
before (2018–19) and after (2023–25) the arrival of generative AI. It is run on four different
exposure measures.

In Greater Cincinnati the change is between −0.04 and +0.03 log points on the four measures,
inside the range chance alone produces (permutation test). The typical peer metro shows a fall
on all four (medians −0.02 to −0.16). AI may be narrowing the entry door elsewhere; there is no
sign of it here.

![The hiring test](docs/figures/fig02_hiring_test.png)

Young people's hiring did fall: by 9% in the most exposed industries, 16% in the middle third
and 11% in the least exposed. Because the fall is as large where AI exposure is low, it points
to the general hiring slowdown rather than to AI.

![Hires by age](docs/figures/fig03_hires_by_age.png)

### Who holds the exposed jobs

A worker is counted as highly exposed if their occupation is in the top third on language-model
exposure (Felten, Raj and Seamans), cut at national employment. On that measure, 38% of the
region's employed people with a scored occupation hold highly exposed jobs (2024 microdata;
78% of workers have a scored occupation).

![Who holds exposed jobs](docs/figures/fig11_exposure_by_group.png)

| Group | Share highly exposed, minus all workers | Reading (rule: ≥5 points and ≥1.96 SE) |
|---|---|---|
| Women / men | +6.2 / −5.7 | more / less exposed |
| Bachelor's / graduate degree | +17.6 / +22.4 | more exposed |
| No college | −17.5 | less exposed |
| Ages 16–24 | −17.9 | less exposed |
| Best-paid / lowest-paid fifth | +19.2 / −18.1 | more / less exposed |
| Black / White workers | −3.4 / +1.2 | no clear difference |
| Hispanic workers | −9.4 | less exposed |

The same pattern holds in every peer metro, and on the second measure (observed use of an AI
assistant, from the Anthropic Economic Index). Several of Cincinnati's values fall just outside
the middle half of peers, most by a point or two. Three are worth noting:

- The gap between Black and White workers is the smallest of the 20 metros (−4.6 points, against
  a typical −9).
- Workers without college are a little less under-represented in exposed jobs than elsewhere.
- Women's lead is slightly larger on the observed-use measure (+7.3 points).

**How to read this.** Exposure says which jobs contain tasks AI can do. It does not say which
jobs will shrink, and AI can add to a job's tasks as well as take them away. The groups most
exposed here are also those with the most education and pay.
Any public response that treats exposure as risk would direct help to those least in need of it.

## 3. Firms: adoption, agents and capability

**Adoption.** Census Bureau surveys put current AI use at 22.2% of Ohio businesses, 23.2% of
Kentucky's and 20.2% of Indiana's, against 23.7% nationally. No figure exists for the metro.
Mentions of AI in the annual reports of the region's public companies rose from 1 (fiscal 2020)
to 9 (fiscal 2025).

**Agents.** Eight of the region's large employers have an assistant or another AI system in
production on their own record or a named executive's. One firm, CBTS, a technology vendor,
documents AI agents in production. Claims that agents are at work across the region's large
employers do not meet this study's evidence rule. Ten of the largest employers have published
nothing that could be found.

**Capability.** The region ranks 16th of 20 on AI patents per resident, 14th on university
computing research and 8th on computing and data degrees. It has 4,906 fewer computing jobs
than the national rate implies: 2,839 of the gap comes from its industry mix, 2,066 from
lower computing employment within industries. Output per worker in the most exposed sectors
grew 2.35% against 5.44% nationally: no sign yet of an AI productivity gain.

**Job growth.** Employment rose 0.7% in two years, the national rate, 10th of the 20 metros.

## 4. Awareness and participation

The region has a steady public AI community. Its main group, CincyAI, held 35 of 36 scheduled
monthly meetings in three years and reports more than 2,000 members (organizer figure, not
verified). Compared like for like across metros, it ranks 15th of 20 on event listings per
resident, 10th on chapter meetings of a national AI builders' network and 17th on search
interest. Postings naming AI tools run at 7.8 per 100,000 residents, 13th of 20.

These are early indicators of how many people are engaging with AI, not evidence that
engagement changes employment.

![Awareness](docs/figures/fig06_awareness.png)

## 5. Daily life: electricity, data centers and access

### Household electricity prices

The average full-service residential price (revenue divided by sales, EIA Form 861):

| Area | 2019 | 2023 | 2025 | 2023–25 |
|---|---|---|---|---|
| Duke Energy Ohio | 11.05¢ | 14.73¢ | 16.83¢ | **+14.3%** |
| Duke Energy Kentucky | 9.20¢ | 12.15¢ | 13.86¢ | +14.0% |
| AEP Ohio (Columbus) | 12.19¢ | 18.63¢ | 18.97¢ | +1.8% |
| Ohio | 12.19¢ | 15.86¢ | 16.82¢ | +6.1% |
| Kentucky | 10.80¢ | 12.65¢ | 13.13¢ | +3.8% |
| United States | 12.72¢ | 15.38¢ | 16.50¢ | +7.3% |

![Electricity prices](docs/figures/fig12_electricity_prices.png)

By the pre-registered rule, **Duke Energy Ohio's rise was faster than its comparators'**: it
beat both Ohio and the US by more than 2 points. Since 2019 its price is up 52%. In the latest
months the pressure continued statewide: across January–August 2026, Ohio's all-customer
residential price was 13% above the same months of 2025, against 7% nationally.

Three cautions. About 60% of Duke Energy Ohio's residential customers buy their power from
another supplier and are not in this price. Prices are nominal. And the rise **is not
attributed to data centers**: capacity prices, a growing part of bills, are set across the
whole PJM grid (13 states and Washington, DC), and the region's own data-center load under contract (250 MW) is small.
Whether data centers' share of grid costs reaches household bills is a question for the
utility regulators. The tariff that makes large data centers pay for most of their contracted
capacity applies in AEP Ohio's territory; no equivalent was confirmed for Duke Energy Ohio.

### Data centers

| Measure | Value |
|---|---|
| Operating facilities | 17 (Chamber count) |
| Load under contract, Duke Energy Ohio | 231 MW in 2027, 250 MW from 2028 |
| Further load submitted, not under contract | 1,080 MW by the 2030s |
| Data-center industry jobs, 2022–2025 | +401 (six counties with published figures) |
| Largest project | Prologis, Trenton: 250 MW, 120 jobs promised by 2035 (0.48 per MW) |

![Data-center load](docs/figures/fig07_datacenter_load.png)

Data centers bring investment and tax base and few permanent jobs. Trenton granted a 75%
property-tax abatement for 15 years; Ohio paused new data-center sales-tax exemptions in May
2026; Warren County imposed a moratorium.

### Household access

Using AI tools needs a computer and an internet connection. On all three measures the region is
inside the normal range of its peers (ACS 2025): 95.2% of households have broadband (8th of 20),
4.7% have no internet subscription (8th), 3.1% have no computer (13th).

![Broadband across metros](docs/figures/fig13_broadband_metros.png)

The gap inside the region is wider. Suburban counties (Warren, Boone, Clermont) are at 93–95%
broadband; the rural edge (Brown, Franklin, Pendleton) at 81–84%, where about one home in ten
has no computer. Hamilton County, the core, is at 91%.

![Broadband across counties](docs/figures/fig14_broadband_counties.png)

## 6. Institutions: schools, governments, courts and hospitals

### Schools

Ohio law (Revised Code 3301.24) required every public district to adopt an AI policy by 1 July
2026; the state published a model. Kentucky and Indiana require none. The sample is every
regular district in the 15 counties with at least 5,000 students: 19 districts, 192,947
students.

| | Ohio (16 districts) | Kentucky (3) |
|---|---|---|
| Policy found, text seen | 4: Cincinnati Public Schools (Sept 2024), Lakota (Jan 2025), Sycamore, Milford | 0 |
| Policy found, from a news or meeting report | 4: Hamilton City, Forest Hills, Princeton City, Lebanon | 0 |
| Guidance only | 2: Mason (first reading of a policy May 2026), Oak Hills | 0 |
| None found | 6: Fairfield City, Northwest, West Clermont, Springboro, Middletown, Little Miami | 3: Boone, Kenton, Campbell |

Districts with a policy on the record teach 60% of the students in the large Ohio districts.
Cincinnati Public Schools wrote its own; most others adopted a model from a policy service.
"None found" after the deadline most likely means a policy adopted but not published where a
search finds it. It is still a gap: parents cannot read the rules that apply to their children.
Kentucky's education department reports that 80% of its districts have an AI plan; none was
found for the three large Northern Kentucky districts.

### Local government and courts

| Body | Staff AI policy | AI in the budget | Other |
|---|---|---|---|
| City of Cincinnati | None found | $50,000 (FY2026–27) and $300,000 capital for AI-assisted plans review (FY2027) | A regional task force asked for $200,000 for pilots and presented a draft policy (May 2026) |
| Hamilton County | None found | None found | 911 centre's plan to answer non-emergency calls with AI put on hold after the call-takers' union objected |
| Butler, Warren, Clermont (OH); Boone, Kenton, Campbell (KY) | None found | None found | |
| Hamilton County Court of Common Pleas | Court rule | | Local Rule 49: AI help in any filing must be disclosed and certified; sanctions for breach |

Outside the sample, the City of Covington adopted an AI governance policy (October 2025), and
the Clermont County Municipal Court, the Hamilton County Juvenile Court and a Campbell County
family court have rules on AI in filings. The courts have moved first. The general governments
spend on AI without rules for how their staff use it.

### Hospitals

The region's six largest hospital systems, coded for AI used with or for patients:

| System | On the record (own record or named executive) | Stage |
|---|---|---|
| Bon Secours Mercy Health | AI drafting of visit notes, physicians then nurses; "Catherine", an AI assistant for orthopedic patients in Cincinnati | In use |
| The Christ Hospital | AI lung-nodule detection in its health record; nodules tracked rose sixfold | In use |
| TriHealth | Virtual nursing and AI cancer detection in hospital rooms; lung-nodule AI under study | In use / study |
| Cincinnati Children's | AI research on heart tests, anxiety screening and imaging | Research |
| UC Health | Press reports of AI in diagnosis; tool not named | Not qualifying |
| St. Elizabeth Healthcare | Press reports of AI in diagnosis; tool not named | Not qualifying |

Patient-facing AI has arrived in three of the six systems, mostly in documentation and in
reading scans. None of the records found says how patients are told or asked.

## 7. What can and cannot be attributed to AI

| Claim | Status |
|---|---|
| AI has reduced entry-level hiring in exposed industries here | **Not supported** |
| Young workers' hiring has fallen here | **Supported**, in every group of industries |
| AI has caused job losses here | **No evidence**: no employer statement attributes a cut to AI |
| The region's most exposed workers are its better-educated and better-paid | **Supported** (exposure, not harm) |
| Local firms use AI | **Supported** for named large employers and at state level |
| AI agents are doing work at large employers here | **Not supported** by the evidence rule |
| Household electricity prices here rose faster than the state's and nation's | **Supported** (Duke Energy Ohio, 2023–25) |
| Data centers caused that rise | **Not tested; not attributed** |
| Data centers are creating many permanent jobs | **Not supported** |
| Public institutions govern their own use of AI | **Schools and courts, partly; general governments, not on the record** |
| Hospitals use AI with patients | **Supported** for three of six systems |

## 8. What is not measured

Public attitudes to AI (no local survey exists), misinformation, fraud, privacy and mental
health: no metro data separate AI's part from other causes. These are open questions, not
findings.

## 9. Implications

*The author's judgment, separate from the findings.*

- **Workforce boards and colleges:** the problem is young people's hiring in general. Programs
  aimed only at "AI-exposed" occupations would miss most of it, and would reach the groups
  already best placed.
- **The City and counties:** publish a staff AI policy before the budget lines grow. The courts'
  rules and Covington's policy are local models. Decisions like the 911 plan go better with
  rules set in advance.
- **School districts:** post the adopted policy where parents can find it. Six large Ohio
  districts have nothing findable after the deadline.
- **Hospitals:** say how patients are told when AI is listening to a visit or reading a scan.
- **Utility regulators and legislators:** the household price rise is measured here; its causes
  are not. Whether Duke Energy Ohio's large-load customers carry their share of grid costs, as
  AEP Ohio's tariff requires, is the open question.
- **Digital access:** the gap to close is on the rural edge of the region, not between this
  region and others.

## 10. Methods in brief

- **Geography:** CBSA 17140 (15 counties). Microdata metros are the PUMAs with at least half
  their tracts in the metro's counties (18 PUMAs).
- **Peers:** the Cincinnati Regional Chamber's 19 peer metros.
- **Data:** Census QWI (hiring), ACS 1-year 2024 microdata with 80 replicate weights (exposure
  by group), ACS 2025 1-year and 2020–24 5-year tables B28001/B28002 (access), EIA Form 861
  and 861M (electricity), federal school-district directory 2023 (school sample), QCEW, BEA,
  IPEDS, HERD, PatentsView, Census BTOS, SEC filings, utility filings to PJM.
- **Registers:** schools, governments and hospitals coded from their own sites and two web
  searches each, 19 November 2026. Source URLs are in `data/h20_*.csv`, `data/h21_*.csv` and
  `data/h22_*.csv`.
- **Checks:** `tests/test_study_3_0.py`, `tests/test_study_2_1.py` and `tests/test_study.py`
  reproduce every published figure from `data/`.
- **Changes after registration:** logged with dates in each pre-registration's Amendments
  table, including one correction to the list of what had been seen.

## 11. Main sources

- U.S. Census Bureau: American Community Survey (2024 microdata; 2025 and 2020–2024 tables);
  Quarterly Workforce Indicators; Business Trends and Outlook Survey.
- U.S. Energy Information Administration: Form EIA-861 (2019–2025) and EIA-861M (to August
  2026).
- Urban Institute Education Data Portal: Common Core of Data district directory, 2023.
- Ohio Department of Education and Workforce: AI in Education model policy; Revised Code 3301.24.
- Cincinnati Enquirer, "Ohio schools must have AI policies. Where Cincinnati-area schools stand",
  29 January 2026.
- District policy manuals: Cincinnati Public Schools (Policy 7540.07), Lakota and Sycamore
  (Policy 7540.09), Milford (Policy 2291).
- Hamilton County Court of Common Pleas, Local Rule 49.
- City of Cincinnati approved budgets FY2026–27 and FY2027 update.
- Hospital systems' own announcements and named-executive interviews (Becker's Hospital Review,
  WKRC), as listed in `data/h22_hospital_ai.csv`.
- Felten, Raj and Seamans (2021, 2023), language-model occupational exposure; Anthropic Economic
  Index; Eloundou et al. (2024); Microsoft AI applicability scores.
