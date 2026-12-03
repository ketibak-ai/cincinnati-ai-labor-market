"""Make version 3.0 the front page of the public site and keep 2.1 and 1.0 reachable.

Run from the repository root:  python scripts/build_site_3_0.py

What it does (all local; nothing is pushed):
  docs/v2.1/index.html  the 2.1 page exactly as published, with a banner and its links re-pointed
                        one folder up; created once from docs/index.html while that is still 2.1
  docs/v1.0/index.html  its banner now points to 2.1 at its new address and names 3.0
  docs/index.html       the 3.0 report (scripts/build_page_3_0.py --public)
  docs/archive.html     the list of every version
GitHub Pages serves docs/ on the main branch, so the public site changes only when main is pushed.
"""
import os
import re
import subprocess
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
P = lambda *a: os.path.join(ROOT, *a)
REPO = "https://github.com/ketibak-ai/cincinnati-ai-labor-market"

# ---- 1. archive 2.1 once
v21 = P("docs", "v2.1")
if not os.path.exists(os.path.join(v21, "index.html")):
    src = open(P("docs", "index.html"), encoding="utf-8").read()
    assert "Cincinnati AI Labor Market 2.1" in src[:2000], "docs/index.html is not the 2.1 page; refusing to archive it"
    os.makedirs(v21, exist_ok=True)
    src = src.replace('href="report21.css"', 'href="../report21.css"').replace('href="archive.html"', 'href="../archive.html"')
    src = src.replace('src="figures/', 'src="../figures/').replace('href="Cincinnati_AI_Labor_Market', 'href="../Cincinnati_AI_Labor_Market')
    banner = ('<div style="background:#fff4d6;border-bottom:1px solid #e0c97a;padding:10px 16px;font:14px/1.4 sans-serif">'
              'This is <strong>version 2.1</strong> (17 November 2026), kept as published. The newest is '
              '<a href="../index.html">version 3.0</a>. <a href="../archive.html">All versions</a></div>')
    src = re.sub(r"(<body[^>]*>)", r"\1" + banner, src, count=1)
    open(os.path.join(v21, "index.html"), "w", encoding="utf-8").write(src)

# ---- 2. 1.0 banner
p1 = P("docs", "v1.0", "index.html")
s1 = open(p1, encoding="utf-8").read()
s1 = s1.replace('corrected in <a href="../index.html">version 2.1</a>.',
                'corrected in <a href="../v2.1/index.html">version 2.1</a>. The newest is <a href="../index.html">version 3.0</a>.')
open(p1, "w", encoding="utf-8").write(s1)

# ---- 3. 3.0 front page
subprocess.run([sys.executable, P("scripts", "build_page_3_0.py"), "--public"], check=True)

# ---- 4. all versions
arch = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>All versions - AI and Greater Cincinnati</title><link rel="stylesheet" href="report21.css"></head><body>
<div class="top"><strong>AI and Greater Cincinnati</strong><a href="index.html">Version 3.0</a><a href="archive.html">All versions</a>
<a href="%(repo)s">Data, code and tests</a></div>
<main><h1>All versions</h1>
<p>Each version stays reachable as it was published. Later versions build on and correct earlier ones; corrections to 1.0
are listed in the <a href="%(repo)s/blob/main/AUDIT.md">audit log</a>, and every change after a plan was registered is
dated in the pre-registrations.</p>
<div class="tw"><table><thead><tr><th>Version</th><th>Date</th><th>What it is</th></tr></thead><tbody>
<tr><td><a href="index.html">3.0</a></td><td>19 November 2026</td><td>The complete study: work, firms and capability, awareness,
household electricity prices, data centers, digital access, schools, local government, courts and hospitals.</td></tr>
<tr><td><a href="v2.1/index.html">2.1</a></td><td>17 November 2026</td><td>Re-tests 1.0 against peer metros with pre-registered tests. Adds AI awareness and participation,
a register of AI agents at large employers, capability measures and a full data-center section.
Its <a href="Cincinnati_AI_Labor_Market_2.1_Dataset.xlsx">dataset workbook</a> is unchanged.</td></tr>
<tr><td>2.0</td><td>13 November 2026</td><td>Design stage only: a research design memo and pre-registration. Never published as a report.</td></tr>
<tr><td><a href="v1.0/index.html">1.0</a></td><td>November 2026</td><td>The first published study. Kept unchanged.
Its <a href="Cincinnati_AI_Labor_Market_Dataset.xlsx">dataset workbook</a> is also unchanged.</td></tr>
</tbody></table></div></main></body></html>
""" % {"repo": REPO}
open(P("docs", "archive.html"), "w", encoding="utf-8").write(arch)
print("docs/index.html = 3.0 | docs/v2.1/index.html:", os.path.exists(os.path.join(v21, "index.html")), "| archive rewritten")
