"""Draft edits from the author's review of the live report, 15 December 2026.

Each edit carries the number of her comment in REVIEW-COMMENTS-2026-12-15.md. Run once on
REPORT_3.1.md, then rebuild: python scripts/build_site_3_1.py && python scripts/build_site_3_1_live.py
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "REPORT_3.1.md")
s = open(P, encoding="utf-8").read()
if "Four terms are kept separate throughout" in s:
    sys.exit("edits already applied")


def ws(phrase):
    return r"\s+".join(re.escape(w) for w in phrase.split())


def edit(n, old, new):
    global s
    ms = list(re.finditer(ws(old), s))
    assert len(ms) == 1, "comment %s: found %d times: %s" % (n, len(ms), old[:60])
    s = s[:ms[0].start()] + new + s[ms[0].end():]


# C1: the 98% figure, in plain words
edit(1, 'The often-quoted "98% of openings are replacements" is a feature of how projections are made; it holds everywhere, including the nation.',
     'The often-quoted figure that 98% of job openings come from replacing\n   workers who leave reflects how projections are made. It is close to that everywhere: 96.6% for\n   the nation.')
edit(1, '**The "98% replacement" figure describes the method.** Ohio\'s projections for the Ohio part of the metro (the Kentucky and Indiana counties are not in them, although the file is titled "Cincinnati MSA") put 2.0% of annual openings down to growth and 98.0% to replacing workers who leave or change occupation. The same calculation gives 96.6% replacement nationally, 99.1% for Ohio, and between 96.3% and 101.3% for the seven other Ohio metros. Only Columbus has a higher growth share than Cincinnati. Projections are model output and are labeled so here.',
     '**Most job openings come from people leaving, not from growth.** Ohio\'s job projections count\n'
     'two kinds of yearly openings: new jobs as the economy grows, and jobs that open when someone\n'
     'retires, stops working or moves to a different occupation. For the Ohio part of the metro, 98%\n'
     'of projected openings are of the second kind and 2% come from growth. That is how projections\n'
     'work everywhere, because people leave jobs every year and the economy grows slowly: the figure\n'
     'is 96.6% for the nation, 99.1% for Ohio and between 96.3% and 101.3% for the seven other Ohio\n'
     'metros. It says nothing special about Cincinnati or about AI. Only Columbus has a higher growth\n'
     'share than Cincinnati. The Kentucky and Indiana counties are not in Ohio\'s file, although it is\n'
     'titled "Cincinnati MSA". Projections are model output and are labeled so here.')

# C2: 20 metros, not 33 (the Chamber's 19 peers and Cincinnati)
edit(2, "The best-paid jobs are the most exposed in every one of 33 metros examined.",
     "The best-paid jobs are the most exposed in Cincinnati and in every one of its 19 peers.")
edit(2, "worst-paid fifth in every one of the 33 metros examined and in the nation.",
     "worst-paid fifth in Cincinnati, in every one of its 19 peers and in the nation.")
edit(2, "| **Not supported**: it holds in all 33 metros examined |", "| **Not supported**: it holds in all 20 metros compared |")
edit(2, "and positive in all 33 metros and the nation", "and positive in all 20 metros and the nation")
edit(2, "It is positive in all 33 metros examined, so in every one",
     "It is positive in all 20 metros compared, so in every one")
edit(14, "- **Peers:** three sets, fixed by rule before any data were seen. P1 is the Cincinnati Regional Chamber's 19 peers. P2 is every metro whose July 2025 population is between 0.6 and 1.4 times Cincinnati's. P3 is the 10 metros among the 60 most populous whose mix of private employment across sectors is closest to Cincinnati's (lowest Duncan dissimilarity index, 2025 QCEW). Together they hold 32 metros besides Cincinnati (`data/peer_sets.csv`).",
     "- **Peers:** the Cincinnati Regional Chamber's 19 peers in *State of the Region 2026*, fixed\n  before any data were seen (`data/peer_sets.csv`).")

# C4: where the per-person figures come from
edit(4, "Anthropic's index of its own product's use puts Ohio at 0.59 and Indiana at 0.61 of the national per-person rate, and Kentucky at 0.39 (April–May 2026).",
     "Anthropic's Economic Index counts how often people in each state use\n"
     "Claude, Anthropic's AI assistant, for each working-age resident, and divides by the national\n"
     "rate. Ohio is at 0.59, meaning 59% of the national rate. Indiana is at 0.61 and Kentucky at\n"
     "0.39 (April–May 2026).")

# C5: what the industry-mix share means
edit(5, "2,839 of the gap comes from its industry mix, 2,066 from lower computing employment within industries.",
     "2,839 of that gap (58%) is industry mix: the region\n"
     "has more of the industries that employ few computing workers anywhere. The other 2,066 (42%)\n"
     "is within industries: the region's firms employ fewer computing workers than the same\n"
     "industries do nationally.")

# C6: Kentucky
edit(6, "No policy was found for the three large Kentucky districts, where none is required.",
     "No policy was found for the three large Kentucky\n    districts.")

# C7: no regional measure yet; building it is the work in progress
edit(7, "13. **The region's own organizations act on AI but do not measure its effects.** They convene, train and plan. None of the regional reports, indexes or frameworks reviewed publishes a measure of what AI is doing to the region's jobs.",
     "13. **No regional measure of AI's effect on jobs exists yet. Building one is the work in\n"
     "    progress.** The region's organizations convene, train and plan. None of the regional reports\n"
     "    reviewed publishes a measure of what AI is doing to the region's jobs. This study is a first\n"
     "    step toward that framework.")
edit(7, "The region's economic-development and civic organizations are active on AI. None publishes a measure of what AI is doing to regional employment.",
     "The region's economic-development and civic organizations are active on AI. None publishes a\n"
     "measure of what AI is doing to regional employment. No regional index exists yet. Building that\n"
     "measure is the work in progress this study is part of.")

# C8: the study's question, in her words
edit(8, "The question is how AI is affecting Greater Cincinnati: its jobs, its firms and its capacity to build AI, and the parts of daily life and public institutions where AI already shows up. The central question is what AI is doing to jobs here; sections 2 to 4 answer it.",
     "The question is how AI is affecting Greater Cincinnati: its jobs, its firms, its capacity to\n"
     "build AI, its data centers, its public institutions and its daily life. The central question is\n"
     "what AI is doing to jobs in the regional economy; sections 2 to 4 answer it.")

# C11: remove the decision-rule sentence
edit(11, "Each test had a decision rule written down before its data were downloaded. Results are reported whatever they show.",
     "Results are reported whatever they show.")

# C12: four terms, plainer
edit(12, "Four terms are kept apart throughout, because most writing on AI and jobs blurs them: **potential exposure** (how much of a job's tasks AI could do), **observed use** (AI actually being used), **attributed displacement** (an employer's own words about its own job cuts) and **awareness** (people convening around AI).",
     "Four terms are kept separate throughout, because much writing on AI and jobs mixes them up:\n\n"
     "- **Potential exposure:** how much of a job's tasks AI could do.\n"
     "- **Observed use:** how much AI is actually being used, by firms or by people.\n"
     "- **Attributed displacement:** job cuts that an employer itself says AI caused.\n"
     "- **Awareness:** people meeting, learning and talking about AI.")

# C13: peers, the 19 only
edit(13, "**Peers.** The primary comparison is the Chamber's 19 peers in *State of the Region 2026*. Two further sets, one chosen by population and one by industry structure, were fixed by rule in advance; together they hold 32 metros besides Cincinnati.",
     "**Peers.** The comparison is the 19 metros the Cincinnati Regional Chamber uses as its peers in\n*State of the Region 2026*.")

# C15-C18: what the research says, with what each paper measures and how this study uses it
i0, i1 = s.index("### What the research says"), s.index("## 2. The regional economy")
s = s[:i0] + """### What the research says

**What exposure means.** A job's exposure to AI is the share of its tasks that AI can do, or is
already used to do. A highly exposed job is not a job that will disappear: AI can take over some
tasks, help with others and add new ones. Researchers score exposure in two ways, and this study
uses both.

- **Could AI do the work?** Felten, Raj and Seamans start from the abilities each job needs,
  such as reading comprehension or reasoning, and score how far those abilities overlap with what
  language models can do. Eloundou, Manning, Mishkin and Rock (2024) had people rate each task in
  a job: could a language model cut the time it takes by at least half? A job's score is the
  share of its tasks that pass.
- **Is AI being used for the work?** Anthropic's Economic Index matches conversations with
  Claude, Anthropic's AI assistant, to the work tasks they help with. Microsoft Research's
  applicability score (Tomlinson, Jaffe, Wang, Counts and Suri, 2025) does the same with
  conversations with Microsoft's Copilot. Both show where AI is used today, not where it could be.
- **How this study uses them.** Each occupation's score is weighted by how many people hold that
  job in the region. That gives the region's average exposure, compared with the nation and the
  19 peers (Section 3). Every test is run on all four scores.

**Why effects may come slowly.** Two economists argue that exposure does not turn quickly into
large changes. Acemoglu ("The Simple Macroeconomics of AI", 2024) estimates that AI will raise
US productivity only modestly over a decade, because the tasks it can do at a profit are a small
share of all work. Autor ("Applying AI to Rebuild Middle Class Jobs", 2024) argues that AI could
restore middle-skill work if employers use it to extend workers' expertise, and treats that as a
choice, not a forecast. This study uses them as a check: output per worker in the region's most
exposed sectors has grown more slowly than the nation's so far (Section 4).

**Data centers.** Three 2026 studies estimate how many local jobs a large data center brings.
Bahar and Wright (Brookings) find about 100 to 200 jobs in a typical county that gains a large
facility. Buechler, Rolheiser and co-authors find about 2.7 jobs outside construction per
megawatt of eventual capacity, counting all jobs in the county, not only staff on site. Alvarez,
Argente, Chow and Van Patten (NBER) find that county employment rises, most in construction. This
study uses them as the yardstick for the region's own data-center plans in Section 6. All three
cover facilities built mostly before the AI build-out.

""" + s[i1:]

for gone in ("33 metros", "32 metros", "P2 is", "blurs them", "decision rule written down", "where none is required"):
    assert gone not in s, gone
open(P, "w", encoding="utf-8").write(s)
print("REPORT_3.1.md: review edits of 15 December 2026 applied")
