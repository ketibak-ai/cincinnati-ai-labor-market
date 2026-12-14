"""Draw the charts that version 3.1 changes. First the hiring test (figure 2), retitled so it no longer
claims a null (docs/figures/fig02_hiring_test_3_1.png), then the timing and price charts with 2021-22 marked
as before ChatGPT (fig15_hiring_timing_3_1.png, fig12_electricity_prices_3_1.png). The 3.0 figures stay as they were.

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

# ---------------------------------------------------------------------------------------------
# 3.1 versions of two 3.0 charts, relabeled at the author's word (14 Dec 2026): 2021 and 2022 are
# marked as the years before ChatGPT (live 30 Nov 2022). Same data and method as the 3.0 charts,
# which stay as they were for the 3.0 archive page.
BEFORE = "#faeee6"


def style(ax, axis="x"):
    ax.grid(axis=axis, color=GRID, lw=0.7); ax.set_axisbelow(True); ax.tick_params(length=0)


# 15. Timing of the hiring test, each year against 2018-19; 2020 omitted as in 3.0.
E = pd.read_csv(P("data", "h1_event_time.csv"))
P1 = set(pd.read_csv(P("data", "peer_sets.csv")).query("p1 == True").CBSA)
names = {"lm_aioe": "Language-model exposure", "eloundou": "GPT exposure", "aei": "Observed use", "ms": "AI applicability"}
fig, ax = plt.subplots(figsize=(7.4, 4.6)); fig.subplots_adjust(left=0.1, right=0.74)
ax.axvspan(2020.6, 2022.45, color=BEFORE, lw=0)
ax.text(2020.68, 0.062, "Before ChatGPT\n(2021-22)", fontsize=7.5, color=INK2, va="top")
ax.axvspan(2022.55, 2025.4, color=GRID, alpha=0.45, lw=0)
ax.text(2022.65, 0.062, "After ChatGPT\n(2023-25)", fontsize=7.5, color=INK2, va="top")
ax.axhline(0, color=INK2, lw=0.8)
pm = (E[E.cbsa.isin(P1) & (E.measure == "lm_aioe") & (E.year != 2020)].groupby("year").gap_vs_pre.median())
ax.plot(pm.index, pm.values, color=GREY, lw=1.4, ls="--")
labels = []
for m in ("eloundou", "aei", "ms", "lm_aioe"):
    s_ = E[(E.cbsa == CIN) & (E.measure == m)].set_index("year").gap_vs_pre
    col, lw = (BLUE, 2.2) if m == "lm_aioe" else ("#7d7c76", 1.1)
    for seg in ([2018, 2019], [2021, 2022, 2023, 2024, 2025]):
        ax.plot(seg, s_.loc[seg].values, color=col, lw=lw, marker="o", ms=3.5 if m == "lm_aioe" else 2.5)
    labels.append([s_.loc[2025], names[m], col, m == "lm_aioe"])
labels.append([pm.loc[2025], "Peer median,\nlanguage-model", INK2, False])
labels.sort(key=lambda r: r[0])
for k in range(1, len(labels)):
    labels[k][0] = max(labels[k][0], labels[k - 1][0] + 0.0085)
for yv, txt, col, bold in labels:
    ax.text(2025.15, yv, txt, fontsize=7.5, color=col, va="center", fontweight="bold" if bold else "normal")
ax.set_ylim(-0.1, 0.065)
ax.set_xticks([2018, 2019, 2021, 2022, 2023, 2024, 2025]); ax.set_xlim(2017.7, 2025.4)
ax.set_ylabel("Gap against 2018-19 (log points)"); style(ax, "y")
ax.set_title("Below zero = young workers losing ground in exposed industries", fontsize=8.5, color=INK2, loc="left")
finish(fig, "fig15_hiring_timing_3_1", "Census LEHD Quarterly Workforce Indicators, private sector, new hires; "
       "industries classified from national 2022 staffing patterns. 2020 omitted (excluded from the test; incomplete series). "
       "Peer median: the Chamber's peers with hiring data. ChatGPT went live on 30 November 2022.",
       sub="Greater Cincinnati, new hires aged 22-24 against 35-54, in the most against the least AI-exposed third of industries, "
           "each year compared with 2018-19.",
       title="The gap was lowest before ChatGPT, and positive on three of four measures by 2025")

# 12. Household electricity prices, 2019-2025.
E = pd.read_csv(P("data", "h18_electricity_prices.csv"))
E = E[E.basis == "full service"]
fig, ax = plt.subplots(figsize=(7.4, 4.6)); fig.subplots_adjust(left=0.08, right=0.79, bottom=0.14)
spec = [("Duke Energy Ohio", BLUE, "-", 2.4), ("Duke Energy Kentucky", ORANGE, "-", 2.0),
        ("Ohio", INK2, "-", 1.4), ("United States", GREY, "--", 1.6)]
for area, col, ls, lw in spec:
    s_ = E[E.area == area].sort_values("year")
    ax.plot(s_.year, s_.cents_per_kwh, color=col, ls=ls, lw=lw, marker="o", ms=3.5)
    v = s_.cents_per_kwh.iloc[-1]; r = (v / s_[s_.year == 2023].cents_per_kwh.iloc[0] - 1) * 100
    ypos = {"Duke Energy Ohio": 18.0, "Ohio": 16.75, "United States": 15.5, "Duke Energy Kentucky": 13.86}[area]
    ax.text(2025.12, ypos, f"{area}\n{v:.1f}¢, {r:+.0f}% since 2023", va="center", fontsize=7.8, color=INK)
ax.axvspan(2020.55, 2022.45, color=BEFORE, lw=0, zorder=0)
ax.text(2020.62, 8.25, "Before ChatGPT\n(2021-22)", fontsize=7.5, color=INK2, va="bottom")
ax.axvspan(2022.95, 2025.05, color=GRID, alpha=0.45, lw=0, zorder=0)
ax.set_xlim(2018.8, 2025.1); ax.set_ylim(8, 18.5); ax.set_ylabel("Cents per kWh")
style(ax, "y")
finish(fig, "fig12_electricity_prices_3_1", "EIA Form 861, residential revenue ÷ sales for full-service customers, 2019-2025 (nominal). "
       "About 60% of Duke Energy Ohio's households buy power from another supplier and are not in its line.",
       sub="Average residential price. Light band: 2021-2022, before ChatGPT. Grey band: 2023-2025, the period of the pre-registered comparison.",
       title="Duke Energy Ohio's household price rose twice as fast as Ohio's and the nation's in 2023-2025")
print("3.1 timing and electricity charts written")
