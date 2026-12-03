"""Build the private version 3.0 web page from REPORT_3.0.md.

Two outputs from the same report:
  python scripts/build_page_3_0.py            -> output/page_3_0/ (git-ignored), the claude.ai page
                                                 https://claude.ai/artifact/TPrn6qStJsFGERHr5UyN1K
  python scripts/build_page_3_0.py --public   -> docs/index.html, the front page of the public site
                                                 https://ketibak-ai.github.io/cincinnati-ai-labor-market/
                                                 (charts are already in docs/figures/)
The summary board at the top (BOARD below) is written by hand from the report's key findings:
update it if a headline figure changes.

Run: python scripts/build_page_3_0.py
"""
import html
import os
import re
import shutil
import sys

REPO_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PUBLIC = "--public" in sys.argv
OUT = os.path.join(REPO_DIR, "docs") if PUBLIC else os.path.join(REPO_DIR, "output", "page_3_0")
REPO = "https://github.com/ketibak-ai/cincinnati-ai-labor-market"
os.makedirs(OUT + "/figures", exist_ok=True)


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
        while j < len(lines) and lines[j].strip() and not re.match(r"^(#{2,4}\s|\||---+\s*$|\s*([-*]|\d+\.)\s)", lines[j]):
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


md = open(os.path.join(REPO_DIR, "REPORT_3.0.md"), encoding="utf-8").read()
body_md = md.split("## Key findings", 1)[1]
body, toc = convert("## Key findings" + body_md)
for f in re.findall(r'src="figures/([^"]+)"', body):
    if not PUBLIC:
        shutil.copyfile(os.path.join(REPO_DIR, "docs", "figures", f), os.path.join(OUT, "figures", f))

BOARD = [
    ("Work", [("No change", "in young people's share of hires in AI-exposed industries; most peer metros fell"),
              ("&minus;9 to &minus;16%", "new hires aged 22&ndash;24, in every group of industries"),
              ("38%", "of workers hold highly exposed jobs: mostly women, graduates, the best-paid")]),
    ("Firms", [("8", "large employers with an AI assistant in production"),
               ("1", "with AI agents in production, a technology vendor"),
               ("16th of 20", "on AI patents per resident; 8th on computing graduates")]),
    ("Daily life", [("+14.3%", "Duke Energy Ohio household price, 2023&ndash;25 (Ohio +6.1%, US +7.3%)"),
                    ("95.2%", "of households with broadband, 8th of 20; 81&ndash;95% across counties"),
                    ("+401", "data-center jobs in 2022&ndash;25; 120 promised for 250 MW")]),
    ("Institutions", [("8 of 16", "large Ohio districts with an AI policy on the record"),
                      ("0 of 8", "city and county governments with a published staff AI policy"),
                      ("3 of 6", "hospital systems using AI with patients, on their own record")]),
]
board = "".join('<div class="col"><h3>%s</h3>%s</div>' % (h, "".join('<div class="fig1"><p class="big">%s</p><p class="lab">%s</p></div>' % (b, l) for b, l in rows)) for h, rows in BOARD)
ARCH = "archive.html" if PUBLIC else "https://ketibak-ai.github.io/cincinnati-ai-labor-market/archive.html"
nav = "".join('<a href="#%s">%s</a>' % (s, html.escape(t)) for s, t in toc) + '<a href="%s">All versions</a>' % ARCH

PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI and Greater Cincinnati</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;8..60,700&family=Inter:wght@400;500;700&display=swap" rel="stylesheet">
<style>
/* VOICE work: a regional policy report, read and cited
   IDEA the printed briefing a metro research office hands to its board
   PICTURE a four-column board of the twelve headline figures on the river-teal band
   COLOUR white ground, ink #1b2a30, Ohio-river teal #0b3c49 band, copper #c25a1f for figures
   TYPE Source Serif 4 display + Inter text
   LAYOUT laptop: title and conclusion across the band, board of four columns beneath; phone: one column */
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#0e1416);--ink:light-dark(#1b2a30,#e6eef0);--ink2:light-dark(#52616a,#a9bcc2);--line:light-dark(#d9e2e5,#28363b);--tint:light-dark(#eef3f4,#16201f);--river:#0b3c49;--cu:light-dark(#c25a1f,#ef9a62);--link:light-dark(#0e7389,#6cc4d6)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:72px}
body{margin:0;background:var(--bg);color:var(--ink);font:16.5px/1.6 Inter,system-ui,sans-serif;overflow-x:clip}
a{color:var(--link)}
.band{padding:clamp(28px,4vw,60px) max(5vw,16px)}
.hero{background:var(--river);color:#eef4f5}
.hero .in{max-width:1240px;margin:0 auto}
.hero h1{font:700 clamp(32px,4.6vw,50px)/1.05 'Source Serif 4',Georgia,serif;letter-spacing:-.02em;margin:0 0 14px;max-width:900px;text-wrap:balance}
.by{margin:0 0 18px;color:#bcd2d7;font-size:15px}
.lead{font-size:clamp(17px,1.6vw,20px);line-height:1.45;max-width:780px;margin:0 0 30px}
.board{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:2px;background:#245866;border:2px solid #245866;border-radius:10px;overflow:hidden}
.col{background:#0f4654;padding:18px 20px 8px}
.col h3{font:700 19px/1.2 'Source Serif 4',Georgia,serif;margin:0 0 6px;color:#fff}
.fig1{padding:12px 0;border-top:1px solid #2b6170}
.fig1:first-of-type{border-top:0}
.big{font:700 clamp(26px,2.6vw,34px)/1.05 'Source Serif 4',Georgia,serif;margin:0 0 4px;color:#ffb37f;white-space:nowrap}
.lab{margin:0;font-size:14px;line-height:1.4;color:#d7e5e8}
.note{margin:14px 0 0;font-size:13px;color:#a9c4ca}
.nav{position:sticky;top:0;z-index:2;background:var(--bg);border-bottom:1px solid var(--line)}
.nav .scroll{display:flex;gap:4px;overflow-x:auto;max-width:1240px;margin:0 auto;padding:8px max(5vw,16px)}
.nav a{flex:none;font-size:14px;color:var(--ink2);text-decoration:none;padding:10px 10px;border-radius:6px;min-height:44px;display:flex;align-items:center}
.nav a:hover,.nav a:focus-visible{background:var(--tint);color:var(--ink);outline:none}
main{max-width:880px;margin:0 auto;padding:12px max(4vw,16px) 64px}
h2{font:700 clamp(26px,3vw,34px)/1.12 'Source Serif 4',Georgia,serif;letter-spacing:-.015em;margin:56px 0 14px;text-wrap:balance}
h3{font:700 21px/1.25 'Source Serif 4',Georgia,serif;margin:32px 0 8px}
p,li{max-width:70ch}
.kicker{margin:26px 0 4px;font:700 13px/1.3 Inter,sans-serif;color:var(--cu)}
ol,ul{padding-left:1.4em}li{margin:0 0 10px}
code{font-size:.9em;background:var(--tint);padding:1px 5px;border-radius:4px;overflow-wrap:anywhere}
.tw{overflow-x:auto;margin:18px 0 22px}
table{border-collapse:collapse;width:100%;font-size:15px}
th{text-align:left;font-weight:700;border-bottom:2px solid var(--ink);padding:8px 10px 8px 0;vertical-align:bottom}
td{border-bottom:1px solid var(--line);padding:9px 10px 9px 0;vertical-align:top}
td.n{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}
figure{margin:22px 0 26px;background:#fcfcfb;border:1px solid var(--line);border-radius:10px;padding:10px}
figure img{display:block;width:100%;height:auto}
footer{background:var(--tint);border-top:1px solid var(--line)}
footer .in{max-width:880px;margin:0 auto;font-size:14px;color:var(--ink2)}
footer p{margin:0 0 8px}
@media(max-width:900px){.board{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:560px){.board{grid-template-columns:minmax(0,1fr)}table{font-size:13px}th,td{padding:6px 6px 6px 0}}
@media(prefers-reduced-motion:no-preference){.col{animation:up .5s ease-out both}.col:nth-child(2){animation-delay:.08s}.col:nth-child(3){animation-delay:.16s}.col:nth-child(4){animation-delay:.24s}@keyframes up{from{opacity:0;transform:translateY(8px)}}}
</style></head><body>
<header class="hero band"><div class="in">
<h1>AI and Greater Cincinnati: Work, Institutions and Daily Life</h1>
<p class="by">Keti Bakiri &middot; Draft work &middot; 19 November 2026</p>
<p class="lead">So far, AI shows up in Greater Cincinnati less in who gets hired than in what its institutions decide and what its households pay.</p>
<div class="board">%(board)s</div>
<p class="note">The 15-county metro, compared with the 19 peer metros the Cincinnati Regional Chamber uses. Every test was registered before its data were seen.</p>
</div></header>
<nav class="nav" aria-label="Sections"><div class="scroll">%(nav)s</div></nav>
<main>
%(body)s
</main>
<footer class="band"><div class="in">
<p>Keti Bakiri &middot; Draft work. An independent study with no affiliation with any research institution.</p>
<p>Code, data and tests: <a href="%(repo)s">github.com/ketibak-ai/cincinnati-ai-labor-market</a>. Earlier versions: <a href="%(arch)s">all versions</a>.</p>
</div></footer>
</body></html>
"""
open(OUT + "/index.html", "w", encoding="utf-8").write(PAGE.replace("%(board)s", board).replace("%(nav)s", nav).replace("%(repo)s", REPO).replace("%(arch)s", ARCH).replace("%(body)s", body))
print("sections:", [t for _, t in toc]); print("figures:", sorted(os.listdir(OUT + "/figures"))); print("bytes:", os.path.getsize(OUT + "/index.html"))
