"""H17 (version 3.0): who holds the jobs most exposed to AI, by group, Greater Cincinnati vs the
19 P1 peers. ACS 1-year PUMS 2024, civilian employed people aged 16+ (raw/acs/pums3_2024_*).

Highly exposed = occupation above the top-third cut point of the H2b tercile cuts (national May
2022 OEWS employment weights). Primary measure: Felten-Raj-Seamans language-model AIOE;
secondary: Anthropic Economic Index. Workers whose occupation has no score are left out (the
share scored is reported).

Gap = share of the group highly exposed - share of all workers in the metro, points.
SE from the 80 replicate weights (successive-difference formula, 4/80 * sum of squares).
Rules: "more/less exposed" if |gap| >= 5 points and |gap| >= 1.96 SE; "Cincinnati-specific" if
outside the P1 interquartile range.

Outputs: data/h17_exposure_by_group.csv, output/h17_trace.txt
"""
import os

import numpy as np
import pandas as pd

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
P = lambda *a: os.path.join(ROOT, *a)
MEASURES = ["lm_aioe", "aei"]
CIN = 17140
ST = {"oh": "39", "ky": "21", "in": "18", "ga": "13", "tx": "48", "md": "24", "nc": "37", "sc": "45", "co": "08",
      "mi": "26", "mo": "29", "ks": "20", "wi": "55", "mn": "27", "tn": "47", "pa": "42", "il": "17", "fl": "12"}
REPS = [f"PWGTP{i}" for i in range(1, 81)]
W = ["PWGTP"] + REPS

peers = pd.read_csv(P("data", "peer_sets.csv"))
metros = [CIN] + list(peers[peers.p1].CBSA)
names = dict(zip(peers.CBSA, peers.short)); names[CIN] = "Cincinnati"
cty = pd.read_csv(P("data", "cbsa_counties.csv"), dtype={"STCOU": str})
c2m = dict(zip(cty.STCOU, cty.CBSA))

t = pd.read_csv(P("raw", "acs", "2020_Census_Tract_to_2020_PUMA.txt"), dtype=str, encoding="utf-8-sig")
t["cbsa"] = (t.STATEFP + t.COUNTYFP).map(c2m); t["key"] = t.STATEFP + t.PUMA5CE
share = t.groupby("key").cbsa.agg(lambda x: x.value_counts(dropna=False, normalize=True).iloc[0])
top = t.groupby("key").cbsa.agg(lambda x: x.value_counts(dropna=False).index[0])
PM = top[(share >= 0.5) & top.notna()]; PM = PM[PM.isin(metros)].astype(int).to_dict()

# exposure cut points, exactly as in H2b
occ = pd.read_csv(P("data", "occupation_exposure_4measures.csv")).set_index("soc")
nat = pd.read_csv(P("raw", "oes", "national_M2022.csv"), dtype=str)
nat = nat[nat.O_GROUP == "detailed"].assign(emp=lambda x: pd.to_numeric(x.TOT_EMP.str.replace(",", ""), errors="coerce")).dropna(subset=["emp"])
occ = occ.join(nat.set_index("OCC_CODE").emp.rename("emp"), how="inner")
cuts = {}
for m in MEASURES:
    s = occ.dropna(subset=[m]).sort_values(m)
    cum = (s.emp.cumsum() - s.emp / 2) / s.emp.sum()
    cuts[m] = s.loc[cum <= 2 / 3, m].max()
occ["soc6"] = occ.index.str.replace("-", "")


def socp_exposure(codes):
    out = {}
    for c in codes:
        stem = c.rstrip("XY")
        fam = occ[occ.soc6.str.startswith(stem)] if len(stem) < 6 else occ[occ.soc6 == stem]
        if len(fam):
            out[c] = {m: (np.average(fam[m].dropna(), weights=fam.loc[fam[m].notna(), "emp"]) if fam[m].notna().any() else np.nan)
                      for m in MEASURES}
    return pd.DataFrame(out).T

frames = []
for st, fp in ST.items():
    d = pd.read_csv(P("raw", "acs", f"pums3_2024_{st}.csv.gz"), dtype={"PUMA": str, "SOCP": str, "ST": str, "HISP": str})
    d["cbsa"] = (fp + d.PUMA.str.zfill(5)).map(PM)
    frames.append(d.dropna(subset=["cbsa"]))
D = pd.concat(frames, ignore_index=True)
D["cbsa"] = D.cbsa.astype(int)
D = D.merge(socp_exposure(D.SOCP.dropna().unique()), left_on="SOCP", right_index=True, how="left")

D["sex"] = np.where(D.SEX == 2, "Women", "Men")
hisp = D.HISP.astype(str).str.lstrip("0") != "1"
D["race"] = np.select([hisp, D.RAC1P == 1, D.RAC1P == 2, D.RAC1P == 6], ["Hispanic", "White", "Black", "Asian"], "Other")
D["age"] = pd.cut(D.AGEP, [15, 24, 34, 54, 200], labels=["16-24", "25-34", "35-54", "55+"]).astype(str)
D["educ"] = np.select([D.SCHL <= 17, D.SCHL <= 20, D.SCHL == 21], ["No college", "Some college/associate", "Bachelor's"], "Graduate degree")


def wage_fifth(g):
    x = g[g.WAGP > 0].sort_values("WAGP")
    cum = x.PWGTP.cumsum() / x.PWGTP.sum()
    q = pd.Series(np.minimum((cum * 5).apply(np.ceil).clip(1, 5), 5).astype(int), index=x.index)
    return q

D["pay"] = None
for cb, g in D.groupby("cbsa"):
    q = wage_fifth(g)
    D.loc[q.index, "pay"] = q.map(lambda v: f"Pay fifth {v}")

DIMS = {"sex": ["Women", "Men"], "race": ["White", "Black", "Hispanic", "Asian", "Other"],
        "age": ["16-24", "25-34", "35-54", "55+"], "educ": ["No college", "Some college/associate", "Bachelor's", "Graduate degree"],
        "pay": [f"Pay fifth {i}" for i in range(1, 6)]}

rows = []
for m in MEASURES:
    S = D[D[m].notna()].copy()
    S["hi"] = (S[m] > cuts[m]).astype(float)
    for cb, g in S.groupby("cbsa"):
        tot = (g[W].mul(g.hi, axis=0).sum() / g[W].sum())
        rows.append(dict(cbsa=cb, metro=names[cb], measure=m, dim="all", group="All workers", n=len(g), workers=g.PWGTP.sum(),
                         share=tot.PWGTP, gap=0.0, se=0.0,
                         coverage=g.PWGTP.sum() / D[D.cbsa == cb].PWGTP.sum()))
        for dim, groups in DIMS.items():
            for grp in groups:
                h = g[g[dim] == grp]
                if len(h) == 0:
                    continue
                sh = h[W].mul(h.hi, axis=0).sum() / h[W].sum()
                gap = sh - tot
                se = np.sqrt(4 / 80 * ((gap[REPS] - gap.PWGTP) ** 2).sum())
                rows.append(dict(cbsa=cb, metro=names[cb], measure=m, dim=dim, group=grp, n=len(h), workers=h.PWGTP.sum(),
                                 share=sh.PWGTP, gap=gap.PWGTP, se=se, coverage=np.nan))
R = pd.DataFrame(rows)
R["gap_pts"] = R.gap * 100; R["se_pts"] = R.se * 100
R["finding"] = np.where((R.gap_pts.abs() >= 5) & (R.gap_pts.abs() >= 1.96 * R.se_pts),
                        np.where(R.gap_pts > 0, "more exposed", "less exposed"), "no clear difference")
R.loc[R.dim == "all", "finding"] = ""
# Black-White and women-men gaps for every metro
bw = []
for (cb, m), g in R.groupby(["cbsa", "measure"]):
    v = g.set_index("group").share
    bw.append(dict(cbsa=cb, metro=names[cb], measure=m, black_minus_white=(v.get("Black") - v.get("White")) * 100,
                   women_minus_men=(v.get("Women") - v.get("Men")) * 100))
BW = pd.DataFrame(bw)
for col in ("black_minus_white", "women_minus_men"):
    R = R  # kept apart in BW
peer = R[R.cbsa != CIN].groupby(["measure", "dim", "group"]).gap_pts.quantile([.25, .5, .75]).unstack()
peer.columns = ["peer_q25", "peer_median", "peer_q75"]
R = R.merge(peer, left_on=["measure", "dim", "group"], right_index=True, how="left")
R["cincinnati_specific"] = np.where(R.cbsa == CIN, (R.gap_pts < R.peer_q25) | (R.gap_pts > R.peer_q75), np.nan)
R.to_csv(P("data", "h17_exposure_by_group.csv"), index=False)
BW.to_csv(P("data", "h17_black_white_women_men.csv"), index=False)

with open(P("output", "h17_trace.txt"), "w", encoding="utf-8") as fh:
    def w(*a):
        print(*a); print(*a, file=fh)
    w("Top-third cut points:", {m: round(float(v), 4) for m, v in cuts.items()})
    w("PUMAs per metro:", pd.Series(PM).map(names).value_counts().to_dict())
    for m in MEASURES:
        c = R[(R.cbsa == CIN) & (R.measure == m)]
        w(f"\n=== Cincinnati, {m} ===")
        w(c[["dim", "group", "n", "workers", "share", "gap_pts", "se_pts", "finding", "peer_q25", "peer_median", "peer_q75", "cincinnati_specific", "coverage"]]
          .round(3).to_string(index=False))
        b = BW[BW.measure == m].sort_values("black_minus_white")
        w(f"\nBlack-White and women-men gaps (points), {m}:"); w(b.round(1).to_string(index=False))
