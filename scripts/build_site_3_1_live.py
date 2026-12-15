"""Make the 3.1 report the front page of the public site (15 December 2026, at the author's word:
"I want 3.1 live", with young-worker hiring taken out and the recursive self-improvement lens kept).

Run from the repository root, after scripts/build_site_3_1.py:
    python scripts/build_site_3_1.py && python scripts/build_site_3_1_live.py

docs/index.html becomes the 3.1 page (docs/v3.1/index.html) with its links re-pointed to the site root.
The corrected 1.0 and 2.1 front pages stay saved on the branches front-1.0-corrected and
front-2.1-corrected; their archive copies stay in docs/v1.0 and docs/v2.1, unlinked from this page.
scripts/build_site_2_1_live.py is no longer part of the build: it would put 2.1 back on the front page.
"""
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
src = open(os.path.join(ROOT, "docs", "v3.1", "index.html"), encoding="utf-8").read()
out = src.replace('src="../figures/', 'src="figures/').replace('href="../caic-framework.html"', 'href="caic-framework.html"')
assert "../" not in out, "a link still points one folder up"
for gone in ("entry door", "22-to-24", "QWI", "Canaries", "hiring test"):
    assert gone not in out, gone
for f in __import__("re").findall(r'src="([^"]+)"', out):
    assert os.path.exists(os.path.join(ROOT, "docs", f)), f
open(os.path.join(ROOT, "docs", "index.html"), "w", encoding="utf-8").write(out)

# the 1.0 archive banner names the study the front page carries
p1 = os.path.join(ROOT, "docs", "v1.0", "index.html")
b = open(p1, encoding="utf-8").read()
b = b.replace(' The <a href="../index.html">front page</a> carries version 2.1 with its corrected figures.',
              ' The <a href="../index.html">front page</a> carries version 3.1.')
assert "carries version 3.1" in b
open(p1, "w", encoding="utf-8").write(b)
print("docs/index.html = 3.1, young-worker hiring out | %d bytes" % len(out))
