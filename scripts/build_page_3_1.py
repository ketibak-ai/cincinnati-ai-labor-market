"""Build the version 3.1 web page from REPORT_3.1.md (a copy of build_page_3_0.py, which stays as
the record of how 3.0 was built).

Two outputs from the same report:
  python scripts/build_page_3_1.py            -> output/page_3_1/ (git-ignored), a private preview
  python scripts/build_page_3_1.py --public   -> docs/v3.1/index.html, an unlinked page on the public site
                                                 https://ketibak-ai.github.io/cincinnati-ai-labor-market/v3.1/
                                                 (charts stay in docs/figures/ and are linked one folder up).
                                                 The front page carries version 1.0 with corrected figures
                                                 (scripts/build_site_1_0_live.py).
The summary board at the top (BOARD below) is written by hand from the report's key findings:
update it if a headline figure changes.

Run: python scripts/build_page_3_1.py
"""
import html
import os
import re
import shutil
import sys

REPO_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PUBLIC = "--public" in sys.argv
OUT = os.path.join(REPO_DIR, "docs", "v3.1") if PUBLIC else os.path.join(REPO_DIR, "output", "page_3_1")
REPO = "https://github.com/ketibak-ai/cincinnati-ai-labor-market"
os.makedirs(OUT if PUBLIC else OUT + "/figures", exist_ok=True)


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", lambda m: '<img src="%s" alt="%s" loading="lazy">' % (m.group(2).replace("docs/", ""), m.group(1)), t)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: '<a href="%s">%s</a>' % (m.group(2) if m.group(2).startswith(("http", "#")) else REPO + "/blob/main/" + m.group(2), m.group(1)), t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", t)
    return t


def slug(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


LI = r"^(\s*)([-*]|\d+\.)\s+(.*)$"


def convert(md):
    out, toc, lines, i = [], [], md.split("\n"), 0
    while i < len(lines):
        ln = lines[i]
        if re.match(r"^---+\s*$", ln):
            i += 1; continue
        if ln.startswith("```"):
            j = i + 1; block = []
            while j < len(lines) and not lines[j].startswith("```"):
                block.append(lines[j]); j += 1
            out.append('<pre class="eq"><code>%s</code></pre>' % html.escape("\n".join(block), quote=False))
            i = j + 1; continue
        m = re.match(r"^(#{2,4})\s+(.*)$", ln)
        if m:
            lvl, txt = len(m.group(1)), m.group(2)
            if lvl == 2:
                toc.append((slug(txt), re.sub(r"^\d+\.\s*", "", txt).split(":")[0]))
            out.append('<h%d id="%s">%s</h%d>' % (lvl, slug(txt), inline(txt), lvl)); i += 1; continue
        if ln.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|\s*$", lines[i + 1]):
            cells = lambda r: [c.strip() for c in r.strip().strip("|").split("|")]
            head = cells(ln); j = i + 2; rows = []
            while j < len(lines) and lines[j].startswith("|"):
                rows.append(cells(lines[j])); j += 1
            num = lambda c: bool(re.match(r"^[\s*+\u2212\-\d.,%\u00a2/]+$", c)) and any(ch.isdigit() for ch in c)
            out.append('<div class="tw"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (
                "".join("<th>%s</th>" % inline(c) for c in head),
                "".join("<tr>%s</tr>" % "".join('<td%s>%s</td>' % (' class="n"' if num(c) else "", inline(c)) for c in r) for r in rows)))
            i = j; continue
        m = re.match(LI, ln)
        if m:
            ordered = m.group(2)[0].isdigit(); start = int(m.group(2)[:-1]) if ordered else 1; items = []; j = i
            while j < len(lines):
                mm = re.match(LI, lines[j])
                if mm:
                    items.append(mm.group(3)); j += 1
                elif lines[j].startswith("  ") and lines[j].strip():
                    items[-1] += " " + lines[j].strip(); j += 1
                else:
                    break
            tag = "ol" if ordered else "ul"
            out.append('<%s%s>%s</%s>' % (tag, ' start="%d"' % start if ordered and start != 1 else "", "".join("<li>%s</li>" % inline(x) for x in items), tag)); i = j; continue
        if not ln.strip():
            i += 1; continue
        j = i; para = []
        while j < len(lines) and lines[j].strip() and not re.match(r"^(#{2,4}\s|\||---+\s*$|```|\s*([-*]|\d+\.)\s)", lines[j]):
            para.append(lines[j].strip()); j += 1
        txt = inline(" ".join(para))
        if txt.startswith("<img"):
            out.append('<figure>%s</figure>' % txt)
        elif re.fullmatch(r"<strong>[^<]+</strong>", txt):
            out.append('<p class="kicker">%s</p>' % txt)
        else:
            out.append("<p>%s</p>" % txt)
        i = j
    return "\n".join(out), toc


md = open(os.path.join(REPO_DIR, "REPORT_3.1.md"), encoding="utf-8").read()
# 3.1: the page starts at the first "## " section (the key findings). "What version 3.1 changes"
# moved to AUDIT.md on 14 Dec 2026. "About this report" is the last section.
body, toc = convert("## " + md.split("\n## ", 1)[1])

# Title and byline come from the top of REPORT_3.1.md: every "# " line before the first "## " is a
# line of the title (the first in ink, any later ones in teal, each on its own line); the first
# line starting with "**" is the byline.
head = md.split("\n## ", 1)[0].split("\n")
TITLE_LINES = [l[2:].strip() for l in head if l.startswith("# ")]
by_line = next((l for l in head if l.startswith("**")), "")
BYLINE = inline(re.sub(r",\s*", " · ", re.sub(r"\*\*", "", by_line).strip()))
# The opening summary: every plain paragraph after the byline (not italic, not a heading),
# each as its own lead paragraph.
_lead = [inline(p.strip().replace("\n", " ")) for p in "\n".join(head).split("\n\n")
         if p.strip() and not p.strip().startswith(("#", "**", "*", "---"))]
LEAD = _lead[0]
if len(_lead) > 1:
    LEAD = '</p>\n<p class="lead">'.join(_lead[:-1]) + '</p>\n<p class="lead last">' + _lead[-1]
if len(TITLE_LINES) > 1:
    TITLE = html.escape(TITLE_LINES[0]) + "<br><span>" + "<br>".join(html.escape(t) for t in TITLE_LINES[1:]) + "</span>"
else:
    t = TITLE_LINES[0] if TITLE_LINES else "AI and Greater Cincinnati"
    a, _, b = t.partition(": ")
    TITLE = html.escape(a) + (": <span>" + html.escape(b) + "</span>" if b else "")
for f in re.findall(r'src="figures/([^"]+)"', body):
    if not PUBLIC:
        shutil.copyfile(os.path.join(REPO_DIR, "docs", "figures", f), os.path.join(OUT, "figures", f))
if PUBLIC:
    body = body.replace('src="figures/', 'src="../figures/')

BOARD = [
    ("Work", [("No detectable change", "in young people's share of hires in AI-exposed industries (the test detects a fall of 17&ndash;23% or more); peer metros lean negative as a group"),
              ("&minus;9 to &minus;16%", "new hires aged 22&ndash;24, in every group of industries"),
              ("38%", "of workers hold highly exposed jobs: mostly women, graduates, the best-paid")]),
    ("Firms", [("8", "large employers with an AI assistant in production"),
               ("1", "with AI agents in production, a technology vendor"),
               ("16th of 20", "on AI patents per resident; 8th on computing graduates")]),
    ("Daily life", [("+14.3%", "Duke Energy Ohio household price, 2023&ndash;25 (Ohio +6.1%, US +7.3%)"),
                    ("95.2%", "of households with broadband, 8th of 20 (4th&ndash;13th allowing for survey error); 81&ndash;95% across counties"),
                    ("+401", "data-center jobs since ChatGPT: 1,576 in 2022 to 1,977 in 2025; 120 promised for 250 MW")]),
    ("Institutions", [("8 of 16", "large Ohio districts with an AI policy on the record"),
                      ("0 of 8", "city and county governments with a published staff AI policy"),
                      ("3 of 6", "hospital systems using AI with patients, on their own record")]),
]
board = "".join('<div class="col"><h3>%s</h3>%s</div>' % (h, "".join('<div class="fig1"><p class="big">%s</p><p class="lab">%s</p></div>' % (b, l) for b, l in rows)) for h, rows in BOARD)
CAIC = "../caic-framework.html" if PUBLIC else "https://ketibak-ai.github.io/cincinnati-ai-labor-market/caic-framework.html"
ARCH = "../archive.html" if PUBLIC else "https://ketibak-ai.github.io/cincinnati-ai-labor-market/archive.html"
nav = "".join('<a href="#%s">%s</a>' % (s, html.escape(t)) for s, t in toc)

PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI and Greater Cincinnati</title>
<meta name="claude:search" content="A regional policy report on how AI is affecting Greater Cincinnati: hiring and the entry door for young workers, exposure and adoption, data centers and electricity prices, and AI in schools, local government and hospitals. Readers scroll one long page with a summary board, charts, tables and sourced findings compared against 19 peer metros. Also called a metro economic research study or white paper.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Mulish:wght@700;800;900&family=Figtree:wght@400;600;700&display=swap" rel="stylesheet">
<style>
/* VOICE work: a regional policy report, read and cited
   IDEA a research organization's long-form report page: plain, confident, teal-accented
   PICTURE the board of twelve headline figures under the title
   COLOUR white and pale-teal grounds, charcoal ink #2a2e30, teal #0aa9bf / #2ebdd1, deep teal #20727e for figures, charcoal footer
   TYPE Mulish 800-900 headings + Figtree text (free stand-ins for Museo Sans and Proxima Nova)
   LAYOUT laptop: title and conclusion on a pale-teal band, four-column board beneath; phone: one column */
:root{color-scheme:light;--bg:#ffffff;--ink:#2a2e30;--ink2:#5b6366;--line:#e4e8e9;--pale:#eef8f9;--mist:#f1f1f1;--teal:#0aa9bf;--bright:#2ebdd1;--deep:#20727e;--soft:#b1e1e4;--link:#0a8fa3;--foot:#2a2e30}
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:72px}
body{margin:0;background:var(--bg);color:var(--ink);font:400 18px/1.55 Figtree,'Helvetica Neue',Helvetica,Arial,sans-serif;overflow-x:clip}
a{color:var(--link);text-decoration:none}
a:hover{text-decoration:underline}
.band{padding:clamp(28px,4vw,60px) max(5vw,16px)}
.hero{background:var(--pale);border-bottom:1px solid var(--soft)}
.hero .in{max-width:1240px;margin:0 auto}
.hero h1{font:800 clamp(34px,4.8vw,52px)/1.08 Mulish,'Helvetica Neue',Helvetica,Arial,sans-serif;letter-spacing:-.01em;margin:0 0 14px;max-width:960px;text-wrap:balance}
.hero h1 span{color:var(--teal);font-weight:900}
.by{margin:0 0 18px;color:var(--ink2);font-size:15px}
.lead{font-size:clamp(18px,1.7vw,21px);line-height:1.45;max-width:780px;margin:0 0 30px}.lead:has(+ .lead){margin-bottom:14px}
.board{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.col{background:#fff;border:1px solid var(--soft);border-radius:6px;padding:18px 20px 8px;container-type:inline-size}
.col h3{font:800 18px/1.2 Mulish,'Helvetica Neue',Helvetica,Arial,sans-serif;margin:0 0 6px;color:var(--ink);padding-bottom:8px;border-bottom:3px solid var(--bright)}
.fig1{padding:12px 0;border-top:1px solid var(--line)}
.fig1:first-of-type{border-top:0}
.big{font:900 clamp(26px,2.6vw,34px)/1.05 Mulish,'Helvetica Neue',Helvetica,Arial,sans-serif;margin:0 0 4px;color:var(--deep);text-wrap:balance;overflow-wrap:break-word}
@supports (font-size:1cqi){.big{font-size:clamp(20px,13cqi,34px)}}
.lab{margin:0;font-size:15px;line-height:1.4;color:var(--ink)}
.note{margin:16px 0 0;font-size:14px;color:var(--ink2)}
.nav{position:sticky;top:0;z-index:2;background:#fff;border-bottom:1px solid var(--line);box-shadow:0 1px 0 rgba(0,0,0,.02)}
.nav .scroll{display:flex;gap:4px;overflow-x:auto;max-width:1240px;margin:0 auto;padding:6px max(5vw,16px)}
.nav a{flex:none;font:600 14px/1.2 Figtree,'Helvetica Neue',Arial,sans-serif;color:var(--ink);padding:10px;border-radius:4px;min-height:44px;display:flex;align-items:center}
.nav a:hover,.nav a:focus-visible{color:var(--teal);text-decoration:none;outline:none;background:var(--pale)}
main{max-width:880px;margin:0 auto;padding:12px max(4vw,16px) 64px}
h2{font:800 clamp(26px,3vw,32px)/1.15 Mulish,'Helvetica Neue',Helvetica,Arial,sans-serif;margin:56px 0 14px;text-wrap:balance}
h3{font:800 21px/1.3 Mulish,'Helvetica Neue',Helvetica,Arial,sans-serif;margin:32px 0 8px}
p,li{max-width:70ch;overflow-wrap:break-word}
.kicker{margin:26px 0 4px;font:800 13px/1.3 Mulish,sans-serif;color:var(--deep);text-transform:none}
ol,ul{padding-left:1.4em}li{margin:0 0 10px}
li::marker{color:var(--teal);font-weight:700}
code{font-size:.88em;background:var(--mist);padding:1px 5px;border-radius:3px;overflow-wrap:anywhere}
pre.eq{background:var(--mist);padding:12px 14px;border-radius:6px;overflow-x:auto;font-size:14px;line-height:1.5;margin:14px 0 20px}pre.eq code{background:none;padding:0;overflow-wrap:normal;white-space:pre}
.tw{overflow-x:auto;margin:18px 0 22px}
table{border-collapse:collapse;width:100%;font-size:16px}
th{text-align:left;font-weight:700;background:var(--pale);border-bottom:2px solid var(--teal);padding:10px 10px 8px;vertical-align:bottom}
td{border-bottom:1px solid var(--line);padding:9px 10px;vertical-align:top}
td.n{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}
figure{margin:22px 0 26px;border:1px solid var(--line);border-radius:6px;padding:10px;background:#fff}
figure img{display:block;width:100%;height:auto}
footer{background:var(--foot);color:#aaaaaa}
footer .in{max-width:880px;margin:0 auto;font-size:15px}
footer p{margin:0 0 8px}
footer a{color:var(--bright)}
@media(max-width:900px){.board{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:560px){.board{grid-template-columns:minmax(0,1fr)}body{font-size:17px}table{font-size:14px}th,td{padding:6px 6px 6px 0}}
@media(prefers-reduced-motion:no-preference){.col{animation:up .5s ease-out both}.col:nth-child(2){animation-delay:.08s}.col:nth-child(3){animation-delay:.16s}.col:nth-child(4){animation-delay:.24s}@keyframes up{from{opacity:0;transform:translateY(8px)}}}
</style></head><body>
<header class="hero band"><div class="in">
<h1>%(title)s</h1>
<p class="by">%(byline)s</p>
<p class="lead">%(lead)s</p>
<div class="board">%(board)s</div>
<p class="note">The 15-county metro, compared with the 19 peer metros the Cincinnati Regional Chamber uses (18 in the hiring test, since Michigan's hiring data end in 2021). Every test was registered before its data were seen.</p>
</div></header>
<nav class="nav" aria-label="Sections"><div class="scroll">%(nav)s</div></nav>
<main>
%(body)s
</main>
<footer class="band"><div class="in">
<p>Keti Bakiri &middot; December 2026. An independent study with no affiliation with any research institution. See &ldquo;About this report&rdquo; at the end.</p>
<p>Companion note for the Cincinnati AI Catalyst&rsquo;s draft metrics: <a href="%(caic)s">measuring against the regional AI framework</a>.</p>
<p>Code, data, tests and change history: <a href="%(repo)s">github.com/ketibak-ai/cincinnati-ai-labor-market</a>.</p>
</div></footer>
</body></html>
"""
open(OUT + "/index.html", "w", encoding="utf-8").write(PAGE.replace("%(board)s", board).replace("%(nav)s", nav).replace("%(repo)s", REPO).replace("%(arch)s", ARCH).replace("%(caic)s", CAIC).replace("%(title)s", TITLE).replace("%(byline)s", BYLINE).replace("%(lead)s", LEAD).replace("%(body)s", body))
print("sections:", [t for _, t in toc]); print("figures:", sorted(re.findall(r'src="(?:\.\./)?figures/([^"]+)"', body))); print("bytes:", os.path.getsize(OUT + "/index.html"))
