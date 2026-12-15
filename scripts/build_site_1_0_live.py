"""SUPERSEDED on 15 December 2026 by scripts/build_site_2_1_live.py; kept for the record.
Its output is on the branch front-1.0-corrected. Run with --force to rebuild it.

Make version 1.0 the front page of the public site, with its corrected figures.

Run from the repository root:  python scripts/build_site_1_0_live.py

At the author's word (15 December 2026): the front page carries the 1.0 study in its own short
shape, with every number or claim that later work corrected replaced by the corrected one.
Nothing new is added beyond the corrections, the byline and the author note.

What it does (all local; nothing is pushed):
  docs/index.html       docs/v1.0/index.html with the edits in EDITS below, the version banner and
                        the byline placeholder removed, the paragraph on the City's AI-readiness
                        grade removed, and British spellings made American
  docs/v1.0/, v2.1/, v3.0/   archive banners point to the unlinked 3.1 page at docs/v3.1/
  docs/caic-framework.html   the line about an earlier version removed
The front page links docs/Cincinnati_AI_Labor_Market_Data.xlsx, built by
scripts/build_workbook_corrected.py (run that first).
  output/front_page_changes.md   every changed sentence, before and after

docs/v1.0/index.html stays as published. The 3.1 report is built to docs/v3.1/ by
scripts/build_page_3_1.py --public and is kept on the branch report-3.1.
Each corrected figure is read from data/ and checked by tests/test_front_page.py.
"""
import sys

if "--force" not in sys.argv:
    sys.exit("Superseded by scripts/build_site_2_1_live.py. Use --force to rebuild the 1.0 front page.")
import html
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
P = lambda *a: os.path.join(ROOT, *a)

src = open(P("docs", "v1.0", "index.html"), encoding="utf-8").read()
s = src

# (where, before, after). Each "before" must occur exactly once in the 1.0 page.
EDITS = [
    ("Top of page: version banner removed", None, None),  # handled below
    ("Opening line (job growth, C7)",
     "Cincinnati&rsquo;s occupational mix is almost exactly as exposed to AI as the nation&rsquo;s. The region&rsquo;s distinctive risk is not unusual exposure &mdash; it is a labour market with almost no job creation to absorb a shock.",
     "Cincinnati&rsquo;s occupational mix is about as exposed to AI as the nation&rsquo;s, and its job growth kept pace with the nation&rsquo;s."),
    ("Workbook link: the workbook with the corrected figures (scripts/build_workbook_corrected.py)",
     'href="../Cincinnati_AI_Labor_Market_Dataset.xlsx"',
     'href="Cincinnati_AI_Labor_Market_Data.xlsx"'),
    ("Workbook size",
     "a 20-sheet workbook whose summary sheets recalculate from live formulas",
     "a 27-sheet workbook whose summary sheets recalculate from live formulas, with a sheet that lists every corrected figure"),
    ("Task force row: the chair is not named",
     "City&rsquo;s director of performance and data analytics, chaired by Rob Richardson of Disruption Now, with",
     "City&rsquo;s director of performance and data analytics, with"),
    ("Byline and date",
     "<span><b>Published</b> November 2026</span>",
     "<span><b>Author</b> Keti Bakiri</span>\n      <span><b>Published</b> December 2026</span>"),
    ("Card 1: exposure gap (C6)",
     '<p class="n">0.005</p>\n        <p class="l">standard deviations</p>\n        <p class="d">The gap between Cincinnati&rsquo;s generative-AI exposure and the national average. The region is ordinary.</p>',
     '<p class="n">0.016</p>\n        <p class="l">standard deviations</p>\n        <p class="d">The gap between Cincinnati&rsquo;s language-model exposure and the national average. The region is ordinary.</p>'),
    ("Card 2: the 98% figure (C8)",
     '<p class="l">of openings are churn</p>\n        <p class="d">Just 2,074 of 101,316 projected annual openings come from growth. The rest exist because someone leaves.</p>',
     '<p class="l">of projected openings replace workers</p>\n        <p class="d">Just 2,074 of 101,316 projected annual openings come from growth. The share is 96.6% for the nation and 99.1% for Ohio. It reflects how projections are built.</p>'),
    ("Card 3: computing jobs (C10)",
     "13% fewer computer and maths jobs than the metro&rsquo;s size implies. AI capability is bought, not built.",
     "13% fewer computer and math jobs than the metro&rsquo;s size implies. 58% of that gap comes from the region&rsquo;s industry mix."),
    ("Card 4: job growth (C7)",
     "8,600 jobs added in two years across a metro of 1.18 million. Observed, not projected.",
     "8,600 jobs added in two years across a metro of 1.18 million. The national rate, 10th of 20 peer metros."),
    ("Exposure heading (C6)",
     "<h2>Cincinnati sits within five thousandths of the national average</h2>",
     "<h2>Cincinnati sits close to the national average</h2>"),
    ("Exposure paragraph (C6)",
     "On every measure the metro is indistinguishable from the nation, and slightly <em>below</em> it on both generative-AI measures.",
     "On both measures the metro sits close to the nation and slightly <em>below</em> it."),
    ("Exposure table (C6): language-model scores carried across with the BLS crosswalk; the general AIOE column and the Ohio and Kentucky rows have no corrected figures, so they are removed",
     """        <caption>AIOE scores are standardised across occupations (mean 0, sd 1), so units are standard deviations. Observed exposure runs 0&ndash;1.</caption>
        <thead><tr><th>Geography</th><th class="num">AIOE</th><th class="num">Language models</th><th class="num">Observed use</th></tr></thead>
        <tbody>
          <tr><td>Cincinnati MSA</td><td class="num">0.032</td><td class="num">0.088</td><td class="num">0.127</td></tr>
          <tr><td>Ohio</td><td class="num">0.010</td><td class="num">0.066</td><td class="num">0.123</td></tr>
          <tr><td>Kentucky</td><td class="num">&minus;0.063</td><td class="num">&minus;0.003</td><td class="num">0.118</td></tr>
          <tr><td>United States</td><td class="num">0.033</td><td class="num">0.093</td><td class="num">0.131</td></tr>
          <tr class="hl"><td>Cincinnati minus US</td><td class="num">&minus;0.000</td><td class="num">&minus;0.005</td><td class="num">&minus;0.004</td></tr>""",
     """        <caption>Language-model scores are standardized across occupations (mean 0, sd 1), so units are standard deviations. Observed exposure runs 0&ndash;1.</caption>
        <thead><tr><th>Geography</th><th class="num">Language models</th><th class="num">Observed use</th></tr></thead>
        <tbody>
          <tr><td>Cincinnati MSA</td><td class="num">0.079</td><td class="num">0.127</td></tr>
          <tr><td>United States</td><td class="num">0.095</td><td class="num">0.131</td></tr>
          <tr class="hl"><td>Cincinnati minus US</td><td class="num">&minus;0.016</td><td class="num">&minus;0.004</td></tr>"""),
    ("Pay chart, left panel (C6, C11): bars on the old scores replaced by the corrected lowest and best-paid fifths",
     None, None),  # handled below: a block replacement between two markers
    ("Pay chart caption (C11)",
     """        <text x="0" y="390" font-size="12" fill="var(--ink-soft)">Generative AI points at the region&rsquo;s better-paid desk jobs, not its low-wage work &mdash;</text>
        <text x="0" y="408" font-size="12" fill="var(--ink-soft)">reversing the pattern of every previous automation wave.</text>""",
     """        <text x="0" y="390" font-size="12" fill="var(--ink-soft)">Exposure rises with pay in every metro compared and in the nation.</text>
        <text x="0" y="408" font-size="12" fill="var(--ink-soft)">The step up from the lowest- to the best-paid fifth is smaller here than nationally.</text>"""),
    ("Pay chart source line (C6)",
     "AIOE language-model index (Felten, Raj &amp; Seamans 2023);",
     "AIOE language-model index (Felten, Raj &amp; Seamans 2023), carried to 2018 occupation codes with the BLS crosswalk;"),
    ("Job growth heading (C7)",
     "<h2>Since 2024 the metro has added almost nothing</h2>",
     "<h2>Since 2024 the metro has grown at the national rate</h2>"),
    ("Job growth lede (C7)",
     "Cincinnati added 8,600 jobs between September 2024 and September 2026 &mdash; growth of 0.7% across two years, on a base of 1.18 million.",
     "Cincinnati added 8,600 jobs between September 2024 and September 2026, growth of 0.7% across two years on a base of 1.18 million. That is the national rate, and 10th of 20 peer metros."),
    ("What it does establish (C7, C9)",
     "The labour market this technology is arriving into is flat. Unemployment is low at 3.6%, but the labour force has shrunk by about 9,400 since September 2024, and total employment has grown 0.7% in two years. A slowdown in hiring does not need to destroy jobs to do damage here &mdash; there is no expansion underneath it to absorb one.",
     "The labor market this technology is arriving into grew at the national rate. Unemployment is low at 3.6%, and total employment grew 0.7% in two years. The monthly series shows the labor force about 9,400 lower than in September 2024. All of that fall comes after September 2025, in model-based figures due for revision. The Census Bureau&rsquo;s annual survey shows the labor force growing through 2025."),
    ("Projections kicker (C8)",
     '<p class="kicker">The structural finding</p>',
     '<p class="kicker">Projections</p>'),
    ("Projections heading (C8)",
     "<h2>98% of job openings exist only because someone leaves</h2>",
     "<h2>98% of projected openings replace workers, as they do everywhere</h2>"),
    ("Projections note (C8)",
     "<span class=\"h\">Why this is the number that matters</span>Where openings come from growth, a technology that slows hiring reduces the rate of expansion. Where 98% come from churn, the same slowdown attacks the only door into employment that exists. Entry-level hiring in a replacement-driven market is not a share of growth &mdash; it <em>is</em> the market.",
     "<span class=\"h\">What the number shows</span>The same calculation gives 96.6% replacement for the nation, 99.1% for Ohio, and between 96.3% and 101.3% for the seven other Ohio metros. Only Columbus has a higher growth share than Cincinnati. The share describes how projections are built, not a weakness of this region."),
    ("Hiring demand heading (C10)",
     "<h2>The region is buying AI capability, not building it</h2>",
     "<h2>Most AI hiring here runs through national firms</h2>"),
    ("Hiring demand, last paragraph (C10)",
     "That is consistent with the metro&rsquo;s computing location quotient of 0.87, and it makes capturing AI work locally an economic development question rather than a workforce training one.",
     "The metro&rsquo;s computing location quotient is 0.87. 58% of that gap comes from its industry mix and 42% from fewer computing jobs within industries."),
    ("Employers table, Kroger (C4)",
     "<td>Partly &mdash; the memo cites organisational layers, not AI headcount</td>",
     "<td>Technology named, AI not named. The memo cites organizational layers, not AI headcount</td>"),
    ("Employers table, Fifth Third (C3)",
     "<td><strong>Fifth Third</strong></td><td>None announced</td><td>No &mdash; the CEO says AI is <em>not</em> driving current productivity gains</td>",
     "<td><strong>Fifth Third</strong></td><td>Merger-related layoffs after the Comerica acquisition. None reported in Cincinnati</td><td>No. The layoffs are merger-related, and the CEO says AI is <em>not</em> driving current productivity gains</td>"),
    ("Employers paragraph (C3)",
     "with 56% of colleagues using AI tools daily &mdash; and it has announced no reductions at all.",
     "with 56% of colleagues using AI tools daily. Its layoffs after the Comerica acquisition are merger-related, not AI-related."),
    ("Local activity table, AI Ready Ohio (withdrawn 1,209 count)",
     "AI Ready Ohio free certification &mdash; about 1,209 certificates awarded in Cincinnati in 2026, more than 2,000 statewide",
     "AI Ready Ohio free certification. 1,500 certified statewide in 2026 by 10 September. No Cincinnati count is published"),
    ("City AI-readiness grade paragraph removed (names the task force chair; C2 budget claim)",
     None, None),  # handled below
    ("Vice Mayor quote (the meeting is now named here)",
     "Vice Mayor Jan-Michele Lemon Kearny told that meeting:",
     "Vice Mayor Jan-Michele Lemon Kearny told a May 2026 council committee meeting:"),
    ("Data-center capacity (C1)",
     "The region&rsquo;s nineteen facilities hold about 565 MW of capacity; Columbus alone exceeds 3,000 MW.",
     "The Chamber&rsquo;s figure of about 565 MW adds 17 existing facilities to 2 planned ones, the two planned hyperscalers being the largest. Columbus alone exceeds 3,000 MW."),
    ("What this study does not claim: job losses (C4)",
     "Beyond Kroger&rsquo;s announcement, no employer attributes reductions to AI and no regional dataset isolates AI-caused separations.",
     "No employer attributes reductions to AI, Kroger included, and no regional dataset isolates AI-caused separations."),
    ("What this study does not claim: entry-level hiring (C12)",
     "National posting evidence shows no AI-specific break in junior hiring, and no Cincinnati-specific test is possible with available data.",
     "National posting evidence shows no AI-specific break in junior hiring. A Cincinnati test of hiring 22-to-24-year-olds finds no narrowing in AI-exposed industries, though it can rule out only a large effect."),
    ("The honest summary (C4, C7)",
     "Greater Cincinnati shows extensive, documented and in places quantified AI deployment, one partially attributed corporate reduction, and no measurable aggregate employment effect separable from a labour market that was already slowing. The risk worth planning for is not that AI destroys Cincinnati jobs &mdash; it is that AI slows hiring in an economy with no growth cushion.",
     "Greater Cincinnati shows extensive, documented and in places quantified AI deployment, no corporate reduction attributed to AI, and no measurable aggregate employment effect. Job growth kept pace with the nation. The risk worth planning for is not that AI destroys Cincinnati jobs. It is that AI slows hiring, and the hiring test here can so far rule out only a large effect."),
    ("Method: exposure coverage (C6)",
     "Published exposure measures are joined on six-digit SOC, covering 82.9% of that employment for AIOE and 95.4% for observed exposure.",
     "Published exposure measures are joined on six-digit SOC, covering 82.9% of that employment for the general AIOE and 95.4% for observed exposure. The language-model scores are published on 2010 occupation codes and are carried to 2018 codes with the BLS crosswalk, covering 97.5%."),
    ("Footer: byline placeholder replaced by the author note",
     '<p class="byline-edit">Byline not set. To add your name and affiliation, edit the <code>&lt;p class="eyebrow"&gt;</code> line near the top of <code>docs/index.html</code> and this footer.</p>',
     "<p><b>Keti Bakiri</b> &middot; December 2026. Keti writes independently. She volunteers with the Cincinnati AI Catalyst, unpaid, and holds no paid role with any organization named here. The study is unfunded. No outside reader has reviewed it yet. Claude, Anthropic&rsquo;s AI assistant, was used to write and run code, draft and edit text, and check figures. Report an error to keti.bakiri@outlook.com. Corrections are logged in <a href=\"https://github.com/ketibak-ai/cincinnati-ai-labor-market/blob/main/AUDIT.md\">AUDIT.md</a>.</p>"),
]

# Pay chart, left panel: from the panel comment to the last wage label
LEFT_START = "        <!-- left panel: zero line at y=230, scale 150px per 1.0 unit -->"
LEFT_END = '        <text x="273" y="345" font-size="10.5" text-anchor="middle" fill="var(--ink-faint)">$83k+</text>\n'
LEFT_NEW = """        <!-- left panel: corrected scores for the lowest- and best-paid fifths (data/h10_wage_gradient.csv) -->
        <line x1="20" y1="230" x2="300" y2="230" stroke="var(--line)" stroke-width="1"/>
        <text x="30" y="130" font-size="13" fill="var(--ink-soft)">Lowest-paid fifth</text>
        <text x="290" y="130" font-size="15" text-anchor="end" fill="var(--ink-soft)">&minus;0.31</text>
        <text x="30" y="165" font-size="13" fill="var(--ink)">Best-paid fifth</text>
        <text x="290" y="165" font-size="15" text-anchor="end" font-weight="600" fill="var(--accent-ink)">+0.72</text>
        <text x="30" y="205" font-size="13" font-weight="600" fill="var(--ink)">Step up</text>
        <text x="290" y="205" font-size="15" text-anchor="end" font-weight="600" fill="var(--ink)">1.03</text>
        <text x="30" y="260" font-size="12" fill="var(--ink-soft)">Nation: &minus;0.39 to +0.81, a step of 1.20.</text>
        <text x="30" y="280" font-size="12" fill="var(--ink-soft)">Units are standard deviations.</text>
"""
# The City's AI-readiness grade: the note box
GRADE_START = '    <div class="note warn">\n      <p><span class="h">The one public assessment of the City&rsquo;s AI readiness has no method behind it</span>'
GRADE_END = "which is the same failure this study was written to avoid.</p>\n    </div>\n\n"

# British to American spelling, whole words only
SPELL = [("labour", "labor"), ("Modelled", "Modeled"), ("modelled", "modeled"), ("centres", "centers"),
         ("centre", "center"), ("mislabelled", "mislabeled"), ("labelled", "labeled"), ("maths", "math"),
         ("organisational", "organizational"), ("organisations", "organizations"), ("standardised", "standardized")]


def text(h):
    t = re.sub(r"<[^>]+>", " ", h)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()


log = []
m = re.search(r'<body><div style="background:#fff4d6[^"]*">.*?</div>', s)
assert m and s.count("background:#fff4d6") == 1, "version banner not found"
log.append(("Top of page: version banner removed", text(m.group(0)), "(removed)"))
s = s[:m.start()] + "<body>" + s[m.end():]
for where, before, after in EDITS:
    if before is None:
        continue
    assert s.count(before) == 1, "not found exactly once: " + where
    s = s.replace(before, after)
    log.append((where, text(before), text(after)))

i, j = s.index(LEFT_START), s.index(LEFT_END) + len(LEFT_END)
log.append(("Pay chart, left panel (C6, C11)", text(s[i:j]), text(LEFT_NEW)))
s = s[:i] + LEFT_NEW + s[j:]

i = s.index(GRADE_START)
j = s.index(GRADE_END, i) + len(GRADE_END)
log.append(("City AI-readiness grade paragraph removed (it names the task force chair; it also held the budget claim C2)",
            text(s[i:j]), "(removed)"))
s = s[:i] + s[j:]

n_spell = 0
for a, b in SPELL:
    s, k = re.subn(r"\b%s\b" % a, b, s)
    n_spell += k
log.append(("Spelling", "British spellings (labour, modelled, centre, maths and others)",
            "American spellings, %d words" % n_spell))

assert "version" not in text(s).lower(), "version wording left on the front page"
assert "../" not in s, "a link still points one folder up"
open(P("docs", "index.html"), "w", encoding="utf-8").write(s)

# Archive banners point to the unlinked 3.1 page
for rel in (("docs", "v2.1", "index.html"), ("docs", "v3.0", "index.html")):
    p = P(*rel)
    a = open(p, encoding="utf-8").read()
    b = a.replace('<a href="../index.html">version 3.1</a>', '<a href="../v3.1/index.html">version 3.1</a>')
    if b != a:
        open(p, "w", encoding="utf-8").write(b)
p = P("docs", "v1.0", "index.html")
a = open(p, encoding="utf-8").read()
b = a.replace('The newest is <a href="../index.html">version 3.1</a>.',
              'The newest full report is <a href="../v3.1/index.html">version 3.1</a>. '
              'The <a href="../index.html">front page</a> carries this study with its corrected figures.')
if b != a:
    open(p, "w", encoding="utf-8").write(b)

# Companion note: the line about an earlier version is removed
p = P("docs", "caic-framework.html")
a = open(p, encoding="utf-8").read()
m = re.search(r"\n\n    <p>Corrected December 2026: an earlier version.*?</p>", a, re.S)
if m:
    log.append(("Companion note (caic-framework.html): line about an earlier version removed",
                text(m.group(0)), "(removed)"))
    a = a[:m.start()] + a[m.end():]
    open(p, "w", encoding="utf-8").write(a)
assert "version" not in text(a).lower(), "version wording left in the companion note"

os.makedirs(P("output"), exist_ok=True)
with open(P("output", "front_page_changes.md"), "w", encoding="utf-8") as fh:
    fh.write("# Front page: 1.0 with corrected figures, every change\n\n")
    for n, (where, before, after) in enumerate(log, 1):
        fh.write("%d. %s\n   Before: %s\n   After: %s\n\n" % (n, where, before, after))
print("docs/index.html = 1.0 with corrections |", len(log), "changes | spelling", n_spell)
