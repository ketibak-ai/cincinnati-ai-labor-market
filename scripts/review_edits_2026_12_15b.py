"""Second round of the author's review, 15 December 2026 (comments 21 to 27 in
REVIEW-COMMENTS-2026-12-15.md): every number in the 98% paragraph, the exposure table and the
pay gradient explained from scratch, shorter; the Cleveland Fed survey's area made plain.
Run after scripts/review_edits_2026_12_15.py, then rebuild the site.
"""
import os
import re
import sys

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "REPORT_3.1.md")
s = open(P, encoding="utf-8").read()
if "How the numbers are made" in s:
    sys.exit("second-round edits already applied")


def block(n, start, end, new):
    """Replace from the line starting `start` up to (not including) `end`."""
    global s
    i = s.index(start)
    j = s.index(end, i)
    assert s.count(start) == 1, n
    s = s[:i] + new + s[j:]


# ---- figures, read from the data so the text cannot drift
pr = pd.read_csv(os.path.join(ROOT, "data", "h9_projection_growth_share.csv")).set_index("area")
cin = pr.loc["Cincinnati (ODJFS MSA file, Ohio counties)"]
assert (int(cin.total_openings), int(cin.growth_openings), int(cin.exits), int(cin.transfers)) == (101316, 2074, 43731, 55511)
g = pd.read_csv(os.path.join(ROOT, "data", "h10_wage_gradient.csv"))
c, us = g[g.cbsa == 17140].iloc[0], g[g.cbsa == 0].iloc[0]
twenty = g[(g.p1 == True) | (g.cbsa == 17140)].sort_values("lm_aioe_gradient", ascending=False).reset_index(drop=True)
rank = int(twenty.index[twenty.cbsa == 17140][0]) + 1
assert len(twenty) == 20 and rank == 17 and (twenty.lm_aioe_gradient > 0).all()
assert ("%.2f %.2f %.2f %.2f" % (c.lm_aioe_q5, c.lm_aioe_q1, us.lm_aioe_q5, us.lm_aioe_q1)) == "0.72 -0.31 0.81 -0.39"

# C21-C22: the 98% paragraph with its numbers
block(21, "**Most job openings come from people leaving, not from growth.**", "**The labor force.**",
"""**Most job openings come from people leaving, not from growth.** Ohio projects about 101,300 job
openings a year in the Ohio part of the metro from 2022 to 2032. About 2,100 are new jobs from
growth. The other 99,200, or 98%, open when someone retires or stops working (43,700) or moves to
a different occupation (55,500). The same split elsewhere:

| Area | Openings a year | From growth | Share from replacing workers |
|---|---|---|---|
| Cincinnati, Ohio counties | 101,316 | 2,074 | 98.0% |
| Ohio | 636,978 | 5,867 | 99.1% |
| United States | 17,461,800 | 591,760 | 96.6% |
| Columbus (highest growth share in Ohio) | 132,255 | 4,828 | 96.3% |
| Youngstown (lowest) | 19,134 | −245 | 101.3% |

*Source: Ohio Department of Job and Family Services projections, 2022–2032; BLS national
projections, 2025–2035. Government. Projections are model output.*

Replacement dominates everywhere, because people leave jobs every year while the economy grows
slowly. A share above 100% means the area is projected to lose jobs. So 98% says nothing special
about Cincinnati or about AI. The Kentucky and Indiana counties are not in Ohio's file, although
it is titled "Cincinnati MSA".

""")

# C23-C26: exposure, from scratch
block(23, "### How exposed is the region?", "### Who holds the exposed jobs",
"""### How exposed is the region?

**Greater Cincinnati's exposure to AI is close to the nation's, and in the lower half of its
peers.**

How the numbers are made:

1. Each occupation gets a score from each of the four measures in Section 1.
2. The region's score is the average over all its jobs, with each occupation counted by how many
   people in the region hold it (BLS, May 2025). The US score is the same average for all US jobs.
3. The rank places Cincinnati among 20 metros, itself and its 19 peers. 1 is the most exposed.

| Measure | What the score means | Cincinnati | United States | Rank of 20 |
|---|---|---|---|---|
| Language-model exposure (Felten et al.) | Relative score; 0 is the average occupation | 0.079 | 0.095 | 14 |
| Tasks a language model could speed up (Eloundou et al.) | Share of a worker's tasks, 0 to 1 | 0.306 | 0.309 | 15 |
| Observed use (Anthropic) | 0 to 1: how much of a job's tasks show up in use of Claude | 0.127 | 0.131 | 16 |
| AI applicability (Microsoft) | 0 to 1: how much of a job's work shows up in use of Copilot | 0.171 | 0.172 | 12 |

*Source: BLS OEWS May 2025; exposure measures as cited. Government and academic data.*

How to read it: on the second measure, 0.306 means that for the average worker here, about 31%
of tasks could be done in half the time with a language model. For the US it is 30.9%. On all
four measures Cincinnati sits just below the US and ranks 12th to 16th of 20.

**Exposure rises with pay, here and in every peer.** Sort all jobs by median pay and split them
into five groups with equal numbers of workers. On the language-model score, the best-paid fifth
here averages 0.72 and the worst-paid fifth −0.31. The difference, 1.03, is the pay gap in exposure. For
the US it is 0.81 against −0.39, a difference of 1.20. The difference is positive in Cincinnati
and in all 19 peers, so it is a feature of the technology, not of the region. Cincinnati's is
17th of 20. A difference of 1 is about the gap between two typical occupations on this score.

""")

# C27: the Cleveland Fed survey covers its district, not the metro
block(27, "**Effect on jobs, as firms report it.**", "**Use by individuals.**",
"""**Effect on jobs, as firms report it.** The [Cleveland Fed](https://www.clevelandfed.org/publications/cleveland-fed-district-data-brief/2026/cfddb-20261123-sorce-insights-update-on-employment-conditions-and-outlook-for-fourth-district-firms)
surveys firms across its district: Ohio, western Pennsylvania, eastern Kentucky and the West
Virginia panhandle. It publishes no figure for the Cincinnati metro, so these numbers describe
the wider area, not the region. In its survey of 29 October to 5 November 2026, firms were asked
how AI is affecting employment. Of 186 firms answering, 12% said it is reducing employment or
hiring and 10% that it is increasing employment; 52% said it is changing what their workers do
and 51% that it has no impact (firms could pick more than one). The share naming AI automation
among their top three reasons for holding back hiring rose from 8% in 2025 to 23% in 2026.

""")

for gone in ("18.3% against 18.7%", "The step up from the", "fielded 29 October"):
    assert gone not in s, gone
open(P, "w", encoding="utf-8").write(s)
print("REPORT_3.1.md: second-round review edits applied")
