"""Make version 3.1 the front page of the public site and keep 3.0, 2.1 and 1.0 reachable.

Run from the repository root:  python scripts/build_site_3_1.py

What it does (all local; nothing is pushed):
  docs/v3.0/index.html  the 3.0 page exactly as published, with a banner and its links re-pointed
                        one folder up; created once from docs/index.html while that is still 3.0
  docs/v2.1/index.html, docs/v1.0/index.html
                        their banners now name the newest version as 3.1
  docs/v3.1/index.html  the 3.1 report (scripts/build_page_3_1.py --public), unlinked from the front page.
                        Since 15 December 2026 the front page (docs/index.html) carries 2.1 with the
                        claims later work corrected: run scripts/build_site_2_1_live.py after this script.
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

# ---- 1. archive 3.0 once
v30 = P("docs", "v3.0")
if not os.path.exists(os.path.join(v30, "index.html")):
    src = open(P("docs", "index.html"), encoding="utf-8").read()
    assert "Draft work · November 2026" in src and "version 3.1" not in src[:6000], \
        "docs/index.html is not the 3.0 page; refusing to archive it"
    os.makedirs(v30, exist_ok=True)
    src = src.replace('href="archive.html"', 'href="../archive.html"').replace('src="figures/', 'src="../figures/')
    banner = ('<div style="background:#fff4d6;border-bottom:1px solid #e0c97a;padding:10px 16px;font:14px/1.4 sans-serif">'
              'This is <strong>version 3.0</strong> (19 November 2026), kept as published. '
              'Version 3.1 corrects what its hiring test can detect. The newest is '
              '<a href="../index.html">version 3.1</a>. <a href="../archive.html">All versions</a></div>')
    src = re.sub(r"(<body[^>]*>)", r"\1" + banner, src, count=1)
    open(os.path.join(v30, "index.html"), "w", encoding="utf-8").write(src)

# ---- 2. older banners name 3.1 as the newest
for rel in (("docs", "v2.1", "index.html"), ("docs", "v1.0", "index.html")):
    p = P(*rel)
    s = open(p, encoding="utf-8").read()
    s2 = s.replace('<a href="../index.html">version 3.0</a>', '<a href="../index.html">version 3.1</a>')
    if s2 != s:
        open(p, "w", encoding="utf-8").write(s2)

# ---- 3. 3.1 front page
subprocess.run([sys.executable, P("scripts", "build_page_3_1.py"), "--public"], check=True)

# ---- 4. all versions
arch = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>All versions - AI and Greater Cincinnati</title><link rel="stylesheet" href="report21.css"></head><body>
<div class="top"><strong>AI and Greater Cincinnati</strong><a href="index.html">Front page</a><a href="archive.html">All versions</a>
<a href="%(repo)s">Data, code and tests</a></div>
<main><h1>All versions</h1>
<p>Each version stays reachable as it was published. Later versions build on and correct earlier ones; corrections are
listed in the <a href="%(repo)s/blob/main/AUDIT.md">audit log</a>, and every change after a plan was registered is
dated in the pre-registrations.</p>
<div class="tw"><table><thead><tr><th>Version</th><th>Date</th><th>What it is</th></tr></thead><tbody>
<tr><td><a href="v3.1/index.html">3.1</a></td><td>December 2026</td><td>Corrects 3.0 after an outside-standard review: what the hiring test can detect,
the gap between occupation and industry measures, the peer rule and rank ranges. Adds a note on authorship, review, funding and AI tools.
The data are unchanged.</td></tr>
<tr><td><a href="v3.0/index.html">3.0</a></td><td>19 November 2026</td><td>The complete study: work, firms and capability, awareness,
household electricity prices, data centers, digital access, schools, local government, courts and hospitals.</td></tr>
<tr><td><a href="v2.1/index.html">2.1</a></td><td>17 November 2026</td><td>Re-tests 1.0 against peer metros with pre-registered tests. Adds AI awareness and participation,
a register of AI agents at large employers, capability measures and a full data-center section.
Since 15 December 2026 the <a href="index.html">front page</a> carries it with the claims later work corrected.
Its <a href="Cincinnati_AI_Labor_Market_2.1_Dataset.xlsx">dataset workbook</a> is unchanged.</td></tr>
<tr><td>2.0</td><td>13 November 2026</td><td>Design stage only: a research design memo and pre-registration. Never published as a report.</td></tr>
<tr><td><a href="v1.0/index.html">1.0</a></td><td>November 2026</td><td>The first published study. Kept unchanged here.
Its <a href="Cincinnati_AI_Labor_Market_Dataset.xlsx">dataset workbook</a> is also unchanged.</td></tr>
</tbody></table></div></main></body></html>
""" % {"repo": REPO}
open(P("docs", "archive.html"), "w", encoding="utf-8").write(arch)
print("docs/v3.1/index.html = 3.1 | docs/v3.0/index.html:", os.path.exists(os.path.join(v30, "index.html")), "| archive rewritten")
