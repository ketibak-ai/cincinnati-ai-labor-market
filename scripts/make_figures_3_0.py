"""Draw version 3.0's new charts (H17-H19) in the house style of make_figures.py.
Output: docs/figures/fig11-fig14 *.png

Blue = Greater Cincinnati or its utility; orange = the second utility; grey = context
(peers, state and national totals), always direct-labelled so identity never rests on colour.
"""
import os
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
P = lambda *a: os.path.join(ROOT, *a)
OUT = P("docs", "figures")
BLUE, ORANGE, GREY, INK, INK2, SURF, GRID = "#2a78d6", "#eb6834", "#b9b8b1", "#0b0b0b", "#52514e", "#fcfcfb", "#e6e5e0"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.5, "axes.edgecolor": GRID, "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.facecolor": SURF, "figure.facecolor": SURF, "savefig.facecolor": SURF})
CIN = 17140


def finish(fig, name, source, sub=None, title=None):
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
    y -= 0.16
    srcl = textwrap.wrap("Source: " + source, int(w * 16.5))
    fig.text(0.012, 0.012, "\n".join(srcl), color=INK2, fontsize=7.5, va="bottom", linespacing=1.3)
    pos = fig.subplotpars
    fig.subplots_adjust(top=y / h, bottom=max(pos.bottom, (0.13 * len(srcl) + 0.5) / h))
    fig.savefig(os.path.join(OUT, name + ".png"), dpi=200)
    plt.close(fig)


def style(ax, axis="x"):
    ax.grid(axis=axis, color=GRID, lw=0.7); ax.set_axisbelow(True); ax.tick_params(length=0)


# 11. Who holds the exposed jobs: Cincinnati's gap by group, with the peer middle half
R = pd.read_csv(P("data", "h17_exposure_by_group.csv"))
c = R[(R.cbsa == CIN) & (R.measure == "lm_aioe") & (R.dim != "all")].copy()
order = ["Women", "Men", "White", "Black", "Hispanic", "Asian", "Other", "16-24", "25-34", "35-54", "55+",
         "No college", "Some college/associate", "Bachelor's", "Graduate degree"] + [f"Pay fifth {i}" for i in range(1, 6)]
c = c.set_index("group").loc[order].reset_index()
lab = {"Other": "Other race", "Pay fifth 1": "Lowest-paid fifth", "Pay fifth 5": "Highest-paid fifth",
       "Pay fifth 2": "Second fifth", "Pay fifth 3": "Middle fifth", "Pay fifth 4": "Fourth fifth", "16-24": "Age 16-24",
       "25-34": "Age 25-34", "35-54": "Age 35-54", "55+": "Age 55+"}
fig, ax = plt.subplots(figsize=(7.4, 7.6)); fig.subplots_adjust(left=0.27, right=0.95, bottom=0.15)
y = np.arange(len(c))
ax.hlines(y, c.peer_q25, c.peer_q75, color=GREY, lw=7, alpha=0.6, label="Middle half of the 19 peer metros")
ax.errorbar(c.gap_pts, y, xerr=1.96 * c.se_pts, fmt="o", color=BLUE, ms=6, elinewidth=1.2, capsize=0, label="Greater Cincinnati (95% range)")
ax.axvline(0, color=INK2, lw=0.8)
ax.set_yticks(y, [lab.get(g, g) for g in c.group]); ax.invert_yaxis()
for b in (1.5, 6.5, 10.5, 14.5):
    ax.axhline(b, color=GRID, lw=0.8)
ax.set_title("Share highly exposed, minus the share for all workers (percentage points)", fontsize=8.5, color=INK2, loc="left")
style(ax); ax.legend(loc="upper center", bbox_to_anchor=(0.45, -0.07), ncol=2, frameon=False, fontsize=8)
for yi, v in zip(y, c.gap_pts):
    ax.text(v, yi - 0.38, f"{v:+.0f}", ha="center", fontsize=7.5, color=INK2)
finish(fig, "fig11_exposure_by_group", "ACS 1-year microdata 2024 (employed people 16+); Felten, Raj and Seamans language-model exposure; "
       "top third cut at national 2022 employment. 38% of the region's scored workers are highly exposed.",
       sub="Women, graduates and the best-paid hold more of the most AI-exposed jobs; the young and those without college hold fewer. "
           "The pattern is the same in the peer metros.",
       title="Who holds the jobs most exposed to AI in Greater Cincinnati")

# 12. Household electricity prices
E = pd.read_csv(P("data", "h18_electricity_prices.csv"))
E = E[E.basis == "full service"]
fig, ax = plt.subplots(figsize=(7.4, 4.6)); fig.subplots_adjust(left=0.08, right=0.79, bottom=0.14)
spec = [("Duke Energy Ohio", BLUE, "-", 2.4), ("Duke Energy Kentucky", ORANGE, "-", 2.0),
        ("Ohio", INK2, "-", 1.4), ("United States", GREY, "--", 1.6)]
for area, col, ls, lw in spec:
    s = E[E.area == area].sort_values("year")
    ax.plot(s.year, s.cents_per_kwh, color=col, ls=ls, lw=lw, marker="o", ms=3.5)
    v = s.cents_per_kwh.iloc[-1]; r = (v / s[s.year == 2023].cents_per_kwh.iloc[0] - 1) * 100
    ypos = {"Duke Energy Ohio": 18.0, "Ohio": 16.75, "United States": 15.5, "Duke Energy Kentucky": 13.86}[area]
    ax.text(2025.12, ypos, f"{area}\n{v:.1f}¢, {r:+.0f}% since 2023", va="center", fontsize=7.8, color=INK)
ax.axvspan(2022.95, 2025.05, color=GRID, alpha=0.45, lw=0)
ax.set_xlim(2018.8, 2025.1); ax.set_ylim(8, 18.5); ax.set_ylabel("Cents per kWh")
style(ax, "y")
finish(fig, "fig12_electricity_prices", "EIA Form 861, residential revenue ÷ sales for full-service customers, 2019-2025 (nominal). "
       "About 60% of Duke Energy Ohio's households buy power from another supplier and are not in its line.",
       sub="Average residential price. Shaded: 2023-2025, the period of the pre-registered comparison.",
       title="Duke Energy Ohio's household price rose twice as fast as Ohio's and the nation's in 2023-2025")

# 13. Broadband across metros
A = pd.read_csv(P("data", "h19_access_metros.csv")).sort_values("broadband", ascending=False)
fig, ax = plt.subplots(figsize=(7.2, 5.8)); fig.subplots_adjust(left=0.2, right=0.93, bottom=0.12)
cols = [BLUE if m == "Cincinnati" else GREY for m in A.metro]
ax.scatter(A.broadband * 100, np.arange(len(A)), color=cols, s=[70 if m == "Cincinnati" else 45 for m in A.metro], zorder=3)
ax.set_yticks(np.arange(len(A)), A.metro); ax.invert_yaxis(); ax.set_xlim(90, 97.5)
for t in ax.get_yticklabels():
    if t.get_text() == "Cincinnati":
        t.set_fontweight("bold"); t.set_color(INK)
for yi, v in enumerate(A.broadband * 100):
    ax.text(v + 0.12, yi, f"{v:.1f}%", va="center", fontsize=7.8, color=INK2)
pe = A[A.cbsa != CIN].broadband * 100
ax.axvspan(pe.quantile(.25), pe.quantile(.75), color=GRID, alpha=0.5, lw=0)
ax.set_xlabel("Households with a broadband subscription (%)"); style(ax); ax.grid(axis="y", color=GRID, lw=0.5)
finish(fig, "fig13_broadband_metros", "ACS 1-year 2025, table B28002. Shaded: the middle half of the 19 peers.",
       sub="Greater Cincinnati sits inside the peers' normal range on broadband, on homes without internet and on homes without a computer.",
       title="Household internet access in Greater Cincinnati is typical of its peers")

# 14. Broadband across the region's counties
C = pd.read_csv(P("data", "h19_access_counties.csv")).sort_values("broadband", ascending=False)
fig, ax = plt.subplots(figsize=(7.2, 5.0)); fig.subplots_adjust(left=0.26, right=0.93, bottom=0.13)
ax.scatter(C.broadband * 100, np.arange(len(C)), color=BLUE, s=55, zorder=3)
ax.set_yticks(np.arange(len(C)), C.county); ax.invert_yaxis(); ax.set_xlim(79, 104)
ax.set_xticks([80, 85, 90, 95, 100])
for yi, (v, n) in enumerate(zip(C.broadband * 100, C.no_computer * 100)):
    ax.text(v + 0.5, yi, f"{v:.0f}%  (no computer: {n:.0f}%)", va="center", fontsize=7.6, color=INK2)
ax.set_xlabel("Households with a broadband subscription (%)"); style(ax); ax.grid(axis="y", color=GRID, lw=0.5)
finish(fig, "fig14_broadband_counties", "ACS 5-year 2020-2024, tables B28001 and B28002.",
       sub="Rural counties on the metro's edge trail the suburbs by up to 14 points.",
       title="The access gap inside the region is wider than the gap with other metros")

# 15. Timing of the hiring test: Cincinnati's young-minus-experienced gap in exposed vs
# less-exposed industries, each year against 2018-19, on all four exposure measures.
# 2020 is drawn as a gap in the line: the test excludes 2020-21 and the 2020 series is incomplete.
E = pd.read_csv(P("data", "h1_event_time.csv"))
P1 = set(pd.read_csv(P("data", "peer_sets.csv")).query("p1 == True").CBSA)
names = {"lm_aioe": "Language-model exposure", "eloundou": "GPT exposure", "aei": "Observed use", "ms": "AI applicability"}
fig, ax = plt.subplots(figsize=(7.4, 4.6)); fig.subplots_adjust(left=0.1, right=0.74)
ax.axvspan(2022.5, 2025.4, color=GRID, alpha=0.45, lw=0)
ax.text(2022.6, -0.097, "After generative AI (2023-25)", fontsize=7.5, color=INK2, va="bottom")
ax.axhline(0, color=INK2, lw=0.8)
pm = (E[E.cbsa.isin(P1) & (E.measure == "lm_aioe") & (E.year != 2020)].groupby("year").gap_vs_pre.median())
ax.plot(pm.index, pm.values, color=GREY, lw=1.4, ls="--")
labels = []
for m in ("eloundou", "aei", "ms", "lm_aioe"):
    s = E[(E.cbsa == CIN) & (E.measure == m)].set_index("year").gap_vs_pre
    col, lw = (BLUE, 2.2) if m == "lm_aioe" else ("#7d7c76", 1.1)
    for seg in ([2018, 2019], [2021, 2022, 2023, 2024, 2025]):
        ax.plot(seg, s.loc[seg].values, color=col, lw=lw, marker="o", ms=3.5 if m == "lm_aioe" else 2.5)
    labels.append([s.loc[2025], names[m], col, m == "lm_aioe"])
labels.append([pm.loc[2025], "Peer median,\nlanguage-model", INK2, False])
labels.sort(key=lambda r: r[0])                      # spread end labels so none overlap
for k in range(1, len(labels)):
    labels[k][0] = max(labels[k][0], labels[k - 1][0] + 0.0085)
for yv, txt, col, bold in labels:
    ax.text(2025.15, yv, txt, fontsize=7.5, color=col, va="center", fontweight="bold" if bold else "normal")
ax.set_ylim(-0.1, 0.065)
ax.set_xticks([2018, 2019, 2021, 2022, 2023, 2024, 2025]); ax.set_xlim(2017.7, 2025.4)
ax.set_ylabel("Gap against 2018-19 (log points)"); style(ax, "y")
ax.set_title("Below zero = young workers losing ground in exposed industries", fontsize=8.5, color=INK2, loc="left")
finish(fig, "fig15_hiring_timing", "Census LEHD Quarterly Workforce Indicators, private sector, new hires; "
       "industries classified from national 2022 staffing patterns. 2020 omitted (excluded from the test; incomplete series). "
       "Peer median: the Chamber's 19 peers.",
       sub="Greater Cincinnati, new hires aged 22-24 against 35-54, in the most against the least AI-exposed third of industries, "
           "each year compared with 2018-19.",
       title="The gap was lowest before generative AI arrived, and positive on three of four measures by 2025")
print("figures written")
