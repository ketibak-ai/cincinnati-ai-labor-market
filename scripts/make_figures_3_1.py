"""Draw the one chart that version 3.1 changes: the hiring test (figure 2), retitled so it no longer
claims a null. Output: docs/figures/fig02_hiring_test_3_1.png. The 3.0 figure stays as it was.

Adds, for each measure, the band of chance results for Cincinnati (10th to 90th percentile of
1,000 random industry groupings) so a reader can see how small a change the test can tell apart.
Needs only data/h1_ddd.csv and data/h1_power_3_1.csv.

Style: one highlight colour for Cincinnati, neutral grey for peers, a second colour only where
a second series needs it; thin marks, light grid, direct labels, a source line on every chart.
"""
import glob
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
P = lambda *a: os.path.join(ROOT, *a)
OUT = P("docs", "figures")
os.makedirs(OUT, exist_ok=True)
BLUE, ORANGE, GREY, INK, INK2, SURF, GRID = "#2a78d6", "#eb6834", "#b9b8b1", "#0b0b0b", "#52514e", "#fcfcfb", "#e6e5e0"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.5, "axes.edgecolor": GRID, "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.facecolor": SURF, "figure.facecolor": SURF, "savefig.facecolor": SURF, "axes.titlesize": 11.5,
                     "axes.titleweight": "bold", "axes.titlelocation": "left", "axes.titlecolor": INK})
CIN = 17140
MEAS = {"lm_aioe": "Language-model exposure\n(Felten et al.)", "eloundou": "GPT exposure\n(Eloundou et al.)",
        "aei": "Observed use\n(Anthropic index)", "ms": "AI applicability\n(Microsoft)"}


def finish(fig, name, source, sub=None, title=None, extra_top=0.0):
    """Title and subtitle are placed in figure space and wrapped to the figure width, so a long
    title can never run off the edge or collide with the subtitle."""
    import textwrap
    w, h = fig.get_size_inches()
    tl = textwrap.wrap(title, int(w * 10.2)) if title else []
    sl = textwrap.wrap(sub, int(w * 13.5)) if sub else []
    y = h - 0.12
    if tl:
        fig.text(0.012, y / h, "\n".join(tl), color=INK, fontsize=11.5, fontweight="bold", va="top", linespacing=1.25)
        y -= 0.215 * len(tl) + 0.06
    if sl:
        fig.text(0.012, y / h, "\n".join(sl), color=INK2, fontsize=9, va="top", linespacing=1.3)
        y -= 0.17 * len(sl) + 0.04
    y -= 0.16 + extra_top
    srcl = textwrap.wrap("Source: " + source, int(w * 16.5))
    fig.text(0.012, 0.012, "\n".join(srcl), color=INK2, fontsize=7.5, va="bottom", linespacing=1.3)
    pos = fig.subplotpars
    fig.subplots_adjust(top=y / h, bottom=max(pos.bottom, (0.13 * len(srcl) + 0.5) / h))
    fig.savefig(os.path.join(OUT, name + ".png"), dpi=200)
    plt.close(fig)


def hbar(ax, labels, vals, hi, fmt="{:.1f}", other=None):
    cols = [BLUE if l == hi else (INK2 if other and l == other else GREY) for l in labels]
    y = np.arange(len(labels))
    ax.barh(y, vals, color=cols, height=0.62)
    ax.set_yticks(y, labels)
    for t, l in zip(ax.get_yticklabels(), labels):
        if l == hi:
            t.set_fontweight("bold"); t.set_color(INK)
    span = (max(vals) - min(min(vals), 0)) or 1
    for yi, v in zip(y, vals):
        ax.text(v + (span * 0.012 if v >= 0 else -span * 0.012), yi, fmt.format(v), va="center", ha="left" if v >= 0 else "right", fontsize=8, color=INK2)
    ax.axvline(0, color=INK2, lw=0.8)
    ax.grid(axis="x", color=GRID, lw=0.7); ax.set_axisbelow(True)
    ax.tick_params(length=0)
    ax.invert_yaxis()

# 2. Hiring test: Cincinnati against peers
h = pd.read_csv(P("data", "h1_ddd.csv"))
m = h[(h.outcome == "HirN") & (h.young == "A03") & (h.grouping == "tercile")]
fig, ax = plt.subplots(figsize=(7.4, 4.6)); fig.subplots_adjust(left=0.25, right=0.96, top=0.8, bottom=0.27)
rng = np.random.default_rng(1)
for i, k in enumerate(MEAS):
    s = m[m.measure == k]
    pe = s[s.cbsa != CIN].ddd.values
    ax.scatter(pe, i + rng.uniform(-0.13, 0.13, len(pe)), s=22, color=GREY, edgecolor=SURF, lw=0.6, zorder=2)
    c = float(s[s.cbsa == CIN].ddd.iloc[0])
    ax.scatter([c], [i], s=85, color=BLUE, edgecolor=SURF, lw=1.2, zorder=3)
    ax.text(c, i - 0.3, f"Cincinnati {c:+.2f}", color=INK, fontsize=8, ha="center", fontweight="bold")
pw = pd.read_csv(P("data", "h1_power_3_1.csv")).set_index("measure")
for i, k in enumerate(MEAS):
    ax.plot([pw.loc[k, "perm_p10"], pw.loc[k, "perm_p90"]], [i, i], color=BLUE, alpha=0.18, lw=9, solid_capstyle="butt", zorder=1)
ax.axvline(0, color=INK2, lw=0.9)
ax.text(pw.loc["lm_aioe", "perm_p90"], -0.55, "shaded: Cincinnati's range of chance results", fontsize=7.5, color=INK2, ha="right", va="center")
ax.set_yticks(range(4), list(MEAS.values())); ax.set_ylim(3.6, -0.75)
ax.grid(axis="x", color=GRID, lw=0.7); ax.set_axisbelow(True); ax.tick_params(length=0)
ax.set_xlabel("Change in the young-to-experienced hiring ratio, exposed minus\nless-exposed industries (log points)")
finish(fig, "fig02_hiring_test_3_1", "Census LEHD Quarterly Workforce Indicators; 2018-19 against 2023-25; 31 metros in the three peer sets (grey) plus Cincinnati, four exposure measures.",
       "Each grey dot is a peer metro. Negative = 22-24-year-olds lost ground in exposed industries after 2022. A Cincinnati result inside the shaded band is within chance. Only 9 of the 31 grey metros meet the test's conditions for a narrowing on two or more measures.", title="Peer metros taken together lean negative. Cincinnati shows no change the test can detect.")

