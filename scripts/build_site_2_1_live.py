"""Make 2.1 the front page of the public site, with the claims later work corrected.

Run from the repository root, after scripts/build_site_3_1.py:
    python scripts/build_site_2_1_live.py

At the author's word (15 December 2026, "2.1 with right numbers"): the front page carries the 2.1
study in its own shape. Six claims that later work corrected are replaced by the corrected ones
(AUDIT.md: the 3.1 review and findings F1, F4; D1, D4, D5), every mention of versions is
reworded, the Outlook lenses are named by idea (the author's rule of 14 December), the key
finding on job growth uses her wording, and an author note is added. Nothing dated after
30 November 2026 is added.

What it does (all local; nothing is pushed):
  docs/index.html                 docs/v2.1/index.html with the edits in EDITS below
  docs/v1.0/index.html, archive   wording on which study the front page carries
  output/front_page_changes.md    every changed sentence, before and after

docs/v2.1/ stays as published. The corrected 1.0 front page of 15 December 2026 is kept on the
branch front-1.0-corrected (scripts/build_site_1_0_live.py made it). The 3.1 report stays at the
unlinked page docs/v3.1/ and on the branch report-3.1.
"""
import html
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)

s = open(P("docs", "v2.1", "index.html"), encoding="utf-8").read()

AUTHOR_NOTE = ("Keti writes independently. She volunteers with the Cincinnati AI Catalyst, unpaid, and holds no paid "
               "role with any organization named here. The study is unfunded. No outside reader has reviewed it yet. "
               "Claude, Anthropic&rsquo;s AI assistant, was used to write and run code, draft and edit text, and check "
               "figures. Report an error to keti.bakiri@outlook.com. Corrections are logged in "
               "<a href=\"https://github.com/ketibak-ai/cincinnati-ai-labor-market/blob/main/AUDIT.md\">AUDIT.md</a>.")

# (where, before, after). Each "before" must occur exactly once in the 2.1 page.
EDITS = [
    # ---- version wording, links and byline
    ("Page title", "<title>Cincinnati AI Labor Market 2.1</title>", "<title>Cincinnati AI Labor Market</title>"),
    ("Top bar: version and archive links removed",
     '<a href="index.html">Version 2.1</a><a href="../archive.html">All versions</a>\n', ""),
    ("Stylesheet path", 'href="../report21.css"', 'href="report21.css"'),
    ("Report title",
     '<h1 id="cincinnati-ai-labor-market-2-1-early-evidence-on-awareness-adoption-hiring-and-investment-in-greater-cincinnati">Cincinnati AI Labor Market 2.1: Early',
     '<h1 id="cincinnati-ai-labor-market-early-evidence-on-awareness-adoption-hiring-and-investment-in-greater-cincinnati">Cincinnati AI Labor Market: Early'),
    ("Byline", "<p><strong>Keti Bakiri</strong> · Draft work, 17 November 2026</p>",
     "<p><strong>Keti Bakiri</strong> · December 2026</p>"),
    ("Standfirst",
     " Version 2.0 was an unpublished design stage; this report supersedes version 1.0 (November 2026).</em></p>",
     "</em></p>"),
    ("Contents: first entry",
     '<a href="#corrections-to-version-1-0">Corrections to version 1.0</a>',
     '<a href="#claims-checked">Claims checked</a>'),
    ("Contents: author note", '<a href="#16-sources">16. Sources</a></nav>',
     '<a href="#16-sources">16. Sources</a><a href="#about-this-report">About this report</a></nav>'),
    ("Claims table: heading", '<h2 id="corrections-to-version-1-0">Corrections to version 1.0</h2>',
     '<h2 id="claims-checked">Claims checked</h2>'),
    ("Claims table: introduction",
     "<p>Version 2.1 re-tested 1.0's claims against peer metros. These statements in 1.0 are corrected or withdrawn. Each is logged with its evidence in <code>AUDIT.md</code>.</p>",
     "<p>Nine claims about the region, several of them widely quoted, were tested against peer metros and the record. Each is logged with its evidence in <code>AUDIT.md</code>.</p>"),
    ("Claims table: column heads", "<th>1.0 said</th><th>2.1 finds</th>",
     "<th>Claim</th><th>What the evidence shows</th>"),
    ("Claims table: job growth",
     "<td>\"The real fragility is slow growth\": jobs grew only 0.7% in two years</td><td>Growth of 0.7% matches the nation (0.7%) and ranks 10th of 20 against the Chamber's own peers, whose median was 0.2%. <strong>Withdrawn.</strong></td>",
     "<td>Job growth is slow: jobs grew only 0.7% in two years</td><td>Growth of 0.7% matches the nation (0.7%) and ranks 10th of 20 against the Chamber's own peers, whose median was 0.2%. <strong>Job growth kept pace with the nation.</strong></td>"),
    ("Claims table: 98%",
     "<td>98% of projected openings are replacements, \"the most consequential number in this study\"</td>",
     "<td>98% of projected openings are replacements, a sign of regional weakness</td>"),
    ("Claims table: language-model row removed (a method artifact, not a claim; the corrected figures are in section 4)",
     "<tr><td>Language-model exposure 0.088 (nation 0.093)</td><td>0.079 (nation 0.095) once occupation codes are matched with the official crosswalk, which raises coverage from 80% to 97%. The conclusion, average exposure, stands.</td></tr>",
     ""),
    ("Claims table: Kroger", "<td>Kroger's cuts attributed to AI: \"Partly\"</td>",
     "<td>Kroger's cuts are partly attributed to AI</td>"),
    # ---- corrected claims
    ("Key finding 1: entry door (3.1 review; F1)",
     "<strong>Greater Cincinnati shows no narrowing of the entry door to AI-exposed work. Most of its peers do.</strong> After 2022, the share of new hires going to 22-to-24-year-olds in AI-exposed industries moved by between −0.04 and +0.03 log points relative to less-exposed industries, inside the range chance alone produces. Across 31 peer metros the typical change was negative on all four exposure measures.",
     "<strong>No detectable narrowing of the entry door to AI-exposed work here. Taken together, the peers lean negative.</strong> After 2022, the share of new hires going to 22-to-24-year-olds in AI-exposed industries moved by between −0.04 and +0.03 log points relative to less-exposed industries, inside the range chance alone produces. Across 31 peer metros the typical change was negative on all four exposure measures, but only 9 of the 31, and 4 of the Chamber's 18 peers, meet the test's conditions for a narrowing entry door. One metro's test is imprecise: it can reliably detect only a relative fall of about 17% to 23% or more."),
    ("Job growth: the author's wording (14 December)", "Job growth is ordinary, not slow.",
     "Job growth kept pace with the nation."),
    ("Introduction: the design",
     "<p>Version 1.0 could not answer the first half. It measured employment levels and compared the region only with the nation, so it had no test that could have detected an effect. Version 2.1 is built on comparisons:",
     "<p>Employment levels, compared only with the nation, cannot answer the first half, because no such comparison could detect an effect. This study is built on comparisons:"),
    ("Method: test count", "covered by a regression test: 24 checks for 2.1, alongside the 16 for 1.0.",
     "covered by a regression test: 40 checks in all."),
    ("Research: Brynjolfsson, Chandar and Chen (D4)",
     "Brynjolfsson, Chandar and Chen (\"Canaries in the Coal Mine?\", Stanford Digital Economy Lab, 2025) use payroll records and report that employment of workers aged 22 to 25 fell in the most exposed occupations after late 2022, relative to older workers and less-exposed occupations.",
     "Brynjolfsson, Chandar and Chen (\"Canaries in the Coal Mine?\", Stanford Digital Economy Lab, 2025; revised August 2026) use payroll records and report that employment of workers aged 22 to 25 fell in the most exposed occupations after late 2022, relative to older workers and less-exposed occupations. The August 2026 update puts the shortfall at about 19% and calls it a descriptive pattern, not a causal estimate."),
    ("Projections: model output",
     "Version 1.0 treated its own projection as a finding while dismissing the Chamber's modeled jobs figure as model output. Both are model output, and this report labels them so.",
     "This projection and the Chamber's modeled jobs figure are both model output, and this report labels them so."),
    ("Postings: denominator (D1)", "7.8 job postings per 100,000 adults naming",
     "7.8 job postings per 100,000 residents aged 18 to 64 naming"),
    ("Capability: the claim",
     "<p>Version 1.0 said the region buys AI capability rather than building it, pointing to a low share of computing jobs.",
     "<p>A common reading says the region buys AI capability rather than building it, pointing to a low share of computing jobs."),
    ("Hiring: the question",
     "Version 1.0 argued that AI's main risk here was fewer entry-level hires in exposed professional work, and said the risk was hard to see in job counts.",
     "AI's main risk here may be fewer entry-level hires in exposed professional work, a risk that is hard to see in job counts."),
    ("Hiring: the peers (3.1 review; F1)",
     "<strong>Most peers show the pattern Cincinnati lacks.</strong> Across 31 other metros, the change was negative in 68% to 100% of them depending on the measure, and at or beyond the 0.05 threshold in about half on two measures and in all but one on a third. Cincinnati sits at or near the favorable end on every measure.",
     "<strong>Taken together, the peers lean negative.</strong> Across 31 other metros, the change was negative in 68% to 100% of them depending on the measure, and at or beyond the 0.05 threshold in about half on two measures and in all but one on a third. Applying all the test's conditions on at least two measures, 9 of the 31, and 4 of the Chamber's 18 peers, show a narrowing entry door. Cincinnati sits at the favorable end on three of four measures. One metro's test is imprecise: it can reliably detect only a relative fall of about 17% to 23% or more."),
    ("Data centers: the starting view", "<p>Version 1.0 said data centers are not a jobs story.",
     "<p>The starting view here was that data centers are not a jobs story."),
    ("Data centers: the finding", "<strong>Version 1.0's finding stands:", "<strong>The finding stands:"),
    ("Attribution: job losses (Cleveland Fed, 23 November 2026)",
     "<td>AI has caused job losses in Greater Cincinnati</td><td><strong>No evidence.</strong> No employer statement verified here attributes a cut to AI",
     "<td>AI has caused job losses in Greater Cincinnati</td><td><strong>No named-employer evidence.</strong> No employer statement verified here attributes a cut to AI. In a Cleveland Fed survey of the wider district (November 2026), 12% of 186 firms said AI was reducing their employment or hiring"),
    # ---- Outlook: lenses named by idea (author's rule, 14 December)
    ("Outlook: comparative advantage",
     "<strong>Comparative advantage (Noah Smith).</strong> Smith argues that people can keep well-paid work even where AI is better at a task, provided something limits how much AI there is, and he stresses that",
     "<strong>Comparative advantage.</strong> This argument holds that people can keep well-paid work even where AI is better at a task, provided something limits how much AI there is, and stresses that"),
    ("Outlook: the capacity to build (D5)",
     "<strong>The capacity to build (Ezra Klein and Derek Thompson).</strong> <em>Abundance</em> argues that",
     "<strong>The capacity to build.</strong> This argument holds that"),
    ("Outlook: AI and workers (D5)",
     "Klein has also discussed AI's risks to workers and to institutions; no specific piece was confirmed for this report, so none is cited.",
     "One of its writers argued in May 2026 that AI is likelier to take some jobs than most of them, and that this partial displacement is &ldquo;the possibility we&rsquo;re least prepared for&rdquo;."),
    ("Outlook: the exponential gap",
     "<strong>The exponential gap (Azeem Azhar).</strong> Azhar argues that",
     "<strong>The exponential gap.</strong> This argument holds that"),
    ("Bull case: peers (3.1 review)",
     "avoided the narrowing of entry-level hiring in exposed work that most of its peers show.",
     "shown no detectable narrowing of entry-level hiring in exposed work, while its peers as a group lean negative."),
    ("Not verified: Cleveland Fed now read",
     "The Cleveland Fed's survey figures and the OhioX and Marketplace material identified at the design stage were not re-read in this round and are not used for any number in this report.",
     "The OhioX and Marketplace material identified at the design stage was not re-read and is not used for any number in this report."),
    # ---- sources
    ("Sources: Cleveland Fed",
     "City of Cincinnati budget documents.</p>",
     "City of Cincinnati budget documents. Federal Reserve Bank of Cleveland: Hillier, Huettner and Isler, &ldquo;SORCE Insights: 2026 Update on Employment Conditions and Outlook for Fourth District Firms&rdquo;, District Data Brief, 23 November 2026.</p>"),
    ("Sources: Brynjolfsson revision", "\"Canaries in the Coal Mine?\" (2025).",
     "\"Canaries in the Coal Mine?\" (2025; revised August 2026)."),
    ("Sources: Klein", "Klein and Thompson, <em>Abundance</em> (2025).",
     "Klein and Thompson, <em>Abundance</em> (2025). Klein, &ldquo;Why the AI Job Apocalypse (Probably) Won&rsquo;t Happen&rdquo; (<em>New York Times</em>, 3 May 2026)."),
    ("About this report (author note)",
     "</p></main></body></html>",
     "</p>\n<hr>\n<h2 id=\"about-this-report\">About this report</h2>\n<p><strong>Keti Bakiri</strong> · December 2026. "
     + AUTHOR_NOTE + "</p></main></body></html>"),
]


def text(h):
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", h, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()


log = []
m = re.search(r'<body><div style="background:#fff4d6[^"]*">.*?</div>', s)
assert m and s.count("background:#fff4d6") == 1, "version banner not found"
log.append(("Top of page: version banner removed", text(m.group(0)), "(removed)"))
s = s[:m.start()] + "<body>" + s[m.end():]

for where, before, after in EDITS:
    assert s.count(before) == 1, "not found exactly once: " + where
    s = s.replace(before, after)
    log.append((where, text(before) or before, text(after) or "(removed)"))

n_fig = s.count('src="../figures/')
s = s.replace('src="../figures/', 'src="figures/')
log.append(("Figure paths", "../figures/ (%d figures)" % n_fig, "figures/"))

t = text(s)
assert not re.search(r"version \d|\bversions\b|draft work", t, re.I), "version wording left on the front page"
assert not re.search(r"\b(1\.0|2\.1)\b", t), "a version number is left on the front page"
assert "../" not in s, "a link still points one folder up"
assert "Most of its peers do" not in t and "per 100,000 adults naming" not in t
open(P("docs", "index.html"), "w", encoding="utf-8").write(s)

# Which study the front page carries: the 1.0 archive banner and the archive page
p = P("docs", "v1.0", "index.html")
a = open(p, encoding="utf-8").read()
b = a.replace(' The <a href="../index.html">front page</a> carries this study with its corrected figures.',
              ' The <a href="../index.html">front page</a> carries version 2.1 with its corrected figures.')
if b != a:
    open(p, "w", encoding="utf-8").write(b)
p = P("docs", "archive.html")
a = open(p, encoding="utf-8").read()
b = a.replace('\nSince 15 December 2026 the <a href="index.html">front page</a> carries it with every corrected figure in place.', "")
if "carries it with the claims later work corrected" not in b:
    b = b.replace("a register of AI agents at large employers, capability measures and a full data-center section.\n",
                  "a register of AI agents at large employers, capability measures and a full data-center section.\n"
                      "Since 15 December 2026 the <a href=\"index.html\">front page</a> carries it with the claims later work corrected.\n")
if b != a:
    open(p, "w", encoding="utf-8").write(b)

os.makedirs(P("output"), exist_ok=True)
with open(P("output", "front_page_changes.md"), "w", encoding="utf-8") as fh:
    fh.write("# Front page: 2.1 with corrected claims, every change\n\n")
    for n, (where, before, after) in enumerate(log, 1):
        fh.write("%d. %s\n   Before: %s\n   After: %s\n\n" % (n, where, before, after))
print("docs/index.html = 2.1 with corrections |", len(log), "changes")
