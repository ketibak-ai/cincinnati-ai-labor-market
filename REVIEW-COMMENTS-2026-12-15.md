# Review comments on the live report, 15 December 2026

Keti Bakiri's comments on the live 3.1 report, dictated on 15 December 2026 (19:25 ET timeline
message). Her words are copied as sent; dictation garbled some words, and the best reading is
given in brackets. Status: question (answered, no text change), edit, remove, reframe, keep or
open (waits on her). Draft edits: `scripts/review_edits_2026_12_15.py`. Nothing goes live until
she says merge.

| # | Her words | Where | Status | What was done |
|---|---|---|---|---|
| 1 | "I do not understand how this 98% of openings are replaced have duets given definition." | Key finding 1; Section 2 | question, edit | Answered. Section 2 paragraph rewritten in plain words: what replacement openings are and why the share is near 98% everywhere (US 96.6%). Key finding 1 sentence made plainer. |
| 2 | "the best paid jobs are the most exposed in every one of 33 metros examined. I thought we're examining only 20, so why are we having 33?" | Key finding 2; Section 3; Section 8; A3; A6 | question, edit | 33 counted Cincinnati, the 19 Chamber peers and two backup peer sets. Now "Cincinnati and every one of its 19 peers" / "all 20 metros". The result holds for all 20 (`data/h10_wage_gradient.csv`). |
| 3 | "It says the region builds less than AI that trains for it. Is it because of the patterns [patents] that you're coming up with a conclusion?" | Key finding 5; Section 4 | question | Answered: ranks among 20 on AI patents per resident (16th) and university computing research (14th), the building side, against computing graduates (8th), the training side. No text change. |
| 4 | "In-person [per-person] use 0.59 in Ohio. Can you explain where those numbers come?" | Key finding 4; Section 4 | question, edit | Answered. Section 4 now says how the index is built: Claude use per working-age resident, divided by the national rate. |
| 5 | "50% [58%] of the gap is in the industry mix. I don't understand what that means." | Key finding 5; Section 4 | question, edit | Answered. Section 4 now says what industry mix and within-industry mean. |
| 6 | "no policy was found for the three largest Kentucky districts. Remove none were required." | Key finding 10 | remove | "where none is required" removed from the key finding. Section 7 keeps the background line "Kentucky and Indiana require none." |
| 7 | "But do not measure its effect. That's work in progress that we're trying to do. ... There is no index, but this is the framework that we're trying to build" | Key finding 13; Section 7 | reframe | Key finding 13 and the regional organizations paragraph now say no regional measure exists yet and building one is the work in progress. |
| 8 | "Is what is the study about? ... how is AI impacting Cincinnati's jobs, its firms, its capacity to build, the data labs [data centers], and public institution, culture, everything? The central question is ... doing a job in the economy." | Section 1 | reframe | Question rewritten in her words: jobs, firms, capacity to build AI, data centers, public institutions and daily life; central question is jobs in the regional economy. |
| 9 | "Section 5 to 7, it's a companion tracker ... The measured outcome are employment, prices, household access. All the information is coming from the federal data and the region compared against 19 Cincinnati regional chambers ... So only the organizations we can get information are included in the study." | Section 1 | keep | Matches the current text. No change. |
| 10 | "We're trying to do sensitive analysis, trying to get the early indicator, how the signals is coming from the field." | Section 1, awareness | keep | Matches "treated as early indicators". No change. |
| 11 | "Remove this, each test has a decision rule written down before its data were downloaded." | Section 1 | remove | Sentence removed. Pre-registration still stated in the opening note and A1. |
| 12 | "four terms ... kept apart because most of writing on AI and job blurbs [blurs], I don't know what it means, but you can write it ... potential exposure ... observed use ... attributed job displacement ... and awareness" | Section 1 | edit | Plainer wording ("mixes them up") and one line per term. |
| 13 | "peer's review. It's done between the nine chambers, 19 peers ... I don't know why you are continuing for the more the two meter besides Cincinnati. Remove." | Section 1 | remove | The two further peer sets removed: the comparison is the Chamber's 19 peers. |
| 14 | (follows 13) | A1 | remove | A1 now lists only the Chamber's 19 peers. The other sets stay in `data/peer_sets.csv`. |
| 15 | "Sources are leveled by government, academic, and fine by it. I would say," | Section 1 | keep | Sentence unfinished in the dictation. No change; she can finish it later. |
| 16 | "what about the what the research say? ... in this model we use anthropic economic index and Microsoft research capability score ... Also, we use Elon Domaining, Mishkin, and Rock [Eloundou, Manning, Mishkin and Rock] ... I need a little bit more nuance" | Section 1, What the research says | reframe | Rewritten: what exposure means, the two "could AI do it" measures, the two "is AI used for it" measures, and how this study uses them. |
| 17 | "what is this other paper with Satel [Felten, Raj and Seamans] ... I don't understand the definition of exposure." | Section 1, What the research says | reframe | Felten, Raj and Seamans explained in plain words; exposure defined first. |
| 18 | "The skeptic ... the old study from 2024 from ICAM [Acemoglu] group ... I'm not sure what the argue is in here and how is it being used." | Section 1, What the research says | reframe | Now "Why effects may come slowly": what Acemoglu and Autor argue, and how the study uses them as a check (Section 4 productivity). |
| 19 | "The data center study. I don't know what you're meaning here." | Section 1, What the research says | reframe | Now says what the three studies estimate and that they are the yardstick for Section 6. |
| 20 | "I don't understand what is the point of all this, what the research says, because I don't make sense of this." | Section 1, What the research says | keep | Rewrite drafted (16 to 19). Kept, her word ("Merge, keep research"). |

## Second round, 15 December 2026 (19:30 and 19:32 ET)

Draft edits: `scripts/review_edits_2026_12_15b.py`, run after the first script.

| # | Her words | Where | Status | What was done |
|---|---|---|---|---|
| 21 | "I still don't understand 96% replacement nationality and 99%. I need a better understanding what these numbers mean." | Section 2 | edit | Table of openings, growth and replacement share for the region, Ohio, the US, Columbus and Youngstown, with sources. Says why replacement dominates everywhere and what a share over 100% means. |
| 22 | "You don't have Indiana and Kentucky, which it's okay for now." | Section 2 | keep | One sentence says the Kentucky and Indiana counties are not in Ohio's file. Issue 6 tracks adding them. |
| 23 | "I don't understand how this percentages come from ... how they're disvalues United States versus scenario, the rank among 20, how they come up with these values." | Section 3 | edit | Three numbered steps: score each occupation, average over the region's jobs, rank among 20. Table gains a column on what each score means, with one worked example. |
| 24 | "Same thing with the exposure, the paying ... the smallest here, 1.03, then the nation ... how are these values?" | Section 3 | edit | Pay gap in plain steps: five equal pay groups, top fifth 0.72, bottom fifth −0.31, difference 1.03; US 0.81, −0.39, 1.20; 17th of 20. |
| 25 | "I see the three metros examining, which I thought we were comparing only the one that 20" | Section 3 | question | The live page still says 33. The draft says 20 everywhere (comment 2). |
| 26 | "It's too wordy and too loosey-goosey. It's slop. Too long." | Section 3 | edit | Exposure part cut and rebuilt around the steps and the table. Threshold bands sentence left in appendix A3 only. |
| 27 | "The Fed Cleveland. It's kind of for Cleveland area ... it's kind of existence or metro." | Section 4 | edit | Says the survey covers the Fourth District (Ohio, western Pennsylvania, eastern Kentucky, West Virginia panhandle) and gives no Cincinnati figure. |
| 28 | "The anthropic index. How do you cope with the capabilities?" | Section 1; Section 3; Section 4 | question | Anthropic gives two numbers: use per resident by state (Section 4, Ohio 0.59) and use by occupation (Section 3 observed use). The capability ranks in Section 4 come from patents, research and graduates, not from Anthropic. |
| 29 | "Firmson's adoption. Okay ... This industry makes fewer computing jobs ... no scientific AI productivity gain." | Section 4 | keep | No change. |
| 30 | "what happen to antrhopic indexx and microsot.. i need to keep those. i need them as refernce" | Section 1; Section 3; Sources; A1 | keep | Neither was removed. Both are explained in Section 1, both are rows in the Section 3 table, and both stay in Sources and the data table. |
