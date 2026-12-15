"""H1 sensitivity: the entry-door test with 2022 as the before period.

PREREGISTRATION.md section 4 fixes the before period as 2018Q1-2019Q4 (primary) with a
sensitivity of 2022Q1-2022Q4. This script runs that sensitivity. Everything else is the
primary test of scripts/analyze_hiring.py, unchanged:

  outcome  new hires (HirN), ages 22-24 (A03) against 35-54 (A05 + A06)
  groups   top and bottom tercile of NAICS 3-digit industries, four exposure measures
  after    2023Q1-2025Q4, the same window for every metro
  cells    a state-part x industry series is kept only if young, A05 and A06 are published
           (flag 1 or 9) in every quarter of both periods; nothing is imputed
  chance   1,000 random groupings of the kept industries, seed 20261114

Only the before period changes: 2022Q1-2022Q4 (four quarters, one whole year, so seasonality
still cancels). Because the withheld-cell rule is applied to the new pair of periods, the set
of kept industries can differ slightly from the primary test.

The script also reruns the primary 2018-19 test from the same files and compares it with the
published data/h1_ddd.csv. If the Census files were refreshed since the study's download, the
comparison shows it, and the 2022 result is read against the rerun, not the published file.

Needs raw/qwi/qwi_*_filtered.csv.gz (python scripts/fetch_qwi.py <states>; the state list is
in raw/qwi/_manifest.csv).

Outputs: data/h1_ddd_pre2022.csv, output/h1_pre2022_trace.txt
"""
import glob
import os

import numpy as np
import pandas as pd

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
P = lambda *a: os.path.join(ROOT, *a)
MEASURES = ["lm_aioe", "eloundou", "aei", "ms"]
BEFORE = {
    "2018-19": [(y, q) for y in (2018, 2019) for q in (1, 2, 3, 4)],
    "2022": [(2022, q) for q in (1, 2, 3, 4)],
}
POST = [(y, q) for y in (2023, 2024, 2025) for q in (1, 2, 3, 4)]
SEED, NPERM = 20261114, 1000
CIN = 17140

peers = pd.read_csv(P("data", "peer_sets.csv"))
ind = pd.read_csv(P("data", "industry_exposure_naics3.csv"), dtype={"naics3": str}).set_index("naics3")
metros = set(peers.CBSA)

files = sorted(glob.glob(P("raw", "qwi", "qwi_*_filtered.csv.gz")))
if not files:
    raise SystemExit("No raw/qwi/qwi_*_filtered.csv.gz files. Run scripts/fetch_qwi.py first.")
frames = []
for f in files:
    d = pd.read_csv(f, dtype={"geography": str, "industry": str})
    d["cbsa"] = d.geography.str[2:].astype(int)
    d["part"] = d.geography.str[:2]
    frames.append(d[d.cbsa.isin(metros)])
q = pd.concat(frames, ignore_index=True)
q["yq"] = list(zip(q.year, q.quarter))
last = q.groupby(["cbsa", "part"]).yq.max()
usable = {c for c in metros if c in last.index.get_level_values(0) and (last[c] >= (2025, 4)).all()}
allq = sorted(set(BEFORE["2018-19"] + BEFORE["2022"] + POST))
q = q[q.cbsa.isin(usable) & q.yq.isin(allq) & q.agegrp.isin(["A03", "A05", "A06"])].copy()
q["key"] = q.part + "_" + q.industry


def balanced(sub, pre):
    s = sub[sub.yq.isin(pre + POST)]
    ok = s[s.sHirN.isin([1, 9]) & s.HirN.notna()]
    n = ok.groupby("key").size()
    keep = set(n[n == 3 * (len(pre) + len(POST))].index)
    ok = ok[ok.key.isin(keep)].copy()
    ok["period"] = np.where(ok.yq.isin(pre), "pre", "post")
    ok["age"] = np.where(ok.agegrp == "A03", "young", "old")
    return ok.groupby(["industry", "period", "age"]).HirN.sum().unstack(["period", "age"])


def make_ddd(nq):
    def gap(v, p):
        return np.log(v[(p, "young")] / nq[p]) - np.log(v[(p, "old")] / nq[p])

    def dd(tab, ix):
        v = tab.reindex(ix).sum()
        return gap(v, "post") - gap(v, "pre")

    return lambda tab, e, l: dd(tab, e) - dd(tab, l)


res = []
for label, pre in BEFORE.items():
    ddd_from = make_ddd({"pre": len(pre), "post": len(POST)})
    rng = np.random.default_rng(SEED)
    for cbsa in sorted(usable):
        tab = balanced(q[q.cbsa == cbsa], pre)
        if tab.empty:
            continue
        have = set(tab.index)
        for m in MEASURES:
            col = m + "_tercile"
            exp_ix = [i for i in ind.index[ind[col] == 3] if i in have]
            less_ix = [i for i in ind.index[ind[col] == 1] if i in have]
            if len(exp_ix) < 3 or len(less_ix) < 3:
                continue
            d = ddd_from(tab, exp_ix, less_ix)
            pool = np.array(sorted(have))
            perm = np.empty(NPERM)
            for b in range(NPERM):
                pick = rng.permutation(pool)
                perm[b] = ddd_from(tab, pick[:len(exp_ix)], pick[len(exp_ix):len(exp_ix) + len(less_ix)])
            res.append(dict(before=label, cbsa=cbsa, measure=m, ddd=d,
                            perm_p10=np.nanpercentile(perm, 10), perm_p90=np.nanpercentile(perm, 90),
                            perm_pctile=float(np.nanmean(perm < d) * 100),
                            n_exposed=len(exp_ix), n_less=len(less_ix)))

names = peers[["CBSA", "short", "p1", "p2", "p3"]]
R = pd.DataFrame(res).merge(names, left_on="cbsa", right_on="CBSA").drop(columns="CBSA")
R.to_csv(P("data", "h1_ddd_pre2022.csv"), index=False)


def rule_counts(df):
    """Metros meeting the decision rule, both readings (REPORT_3.1.md section 13, A4)."""
    df = df.assign(both=(df.ddd <= -0.05) & (df.ddd < df.perm_p10), neg=df.ddd < 0)
    g = df.groupby("cbsa").agg(both=("both", "sum"), neg=("neg", "sum"))
    return g.assign(study=g.both >= 2, literal=(g.both >= 1) & (g.neg >= 2))


with open(P("output", "h1_pre2022_trace.txt"), "w", encoding="utf-8") as fh:
    def w(*a):
        print(*a)
        print(*a, file=fh)

    w("Files:", len(files), "| usable metros:", len(usable))
    pub = pd.read_csv(P("data", "h1_ddd.csv"))
    pub = pub[(pub.outcome == "HirN") & (pub.young == "A03") & (pub.grouping == "tercile")]
    re = R[R.before == "2018-19"].merge(pub[["cbsa", "measure", "ddd"]], on=["cbsa", "measure"],
                                        suffixes=("", "_published"))
    diff = (re.ddd - re.ddd_published).abs().max()
    w(f"\nReproduction of the published 2018-19 test: {len(re)} metro-measure pairs, "
      f"largest absolute difference {diff:.6f}")
    w("  -> same Census vintage" if diff < 1e-9 else "  -> FILES DIFFER FROM THE STUDY'S DOWNLOAD: read 2022 against the rerun")

    for label in BEFORE:
        main = R[R.before == label]
        w(f"\n=== Before period {label} ===")
        w("Cincinnati:")
        w(main[main.cbsa == CIN][["measure", "ddd", "perm_p10", "perm_p90", "perm_pctile", "n_exposed",
                                  "n_less"]].round(4).to_string(index=False))
        for pset in ("p1", "p2", "p3"):
            w(f"Peers {pset.upper()}:")
            for m in MEASURES:
                pp = main[(main.measure == m) & main[pset] & (main.cbsa != CIN)]
                cin = main[(main.measure == m) & (main.cbsa == CIN)].ddd.iloc[0]
                w(f"  {m:9s} n={len(pp):2d} median={pp.ddd.median():+.4f} q25={pp.ddd.quantile(.25):+.4f} | "
                  f"Cincinnati {cin:+.4f} rank {int((pp.ddd < cin).sum()) + 1} of {len(pp) + 1} | "
                  f"bottom quartile: {bool(cin < pp.ddd.quantile(.25))}")
        rc = rule_counts(main)
        others = rc.drop(index=CIN, errors="ignore")
        p1 = set(peers[peers.p1].CBSA)
        w("Decision rule, other metros meeting it (this study's reading / literal reading):")
        w(f"  all: {int(others.study.sum())} / {int(others.literal.sum())} of {len(others)}")
        o1 = others[others.index.isin(p1)]
        w(f"  Chamber peers: {int(o1.study.sum())} / {int(o1.literal.sum())} of {len(o1)}")
        w(f"  Cincinnati: study {bool(rc.loc[CIN].study)}, literal {bool(rc.loc[CIN].literal)}")
        w("Share of all metros with D < 0, D <= -0.05, D below own 10th percentile:")
        w(main.groupby("measure").apply(lambda s: pd.Series(dict(
            neg=(s.ddd < 0).mean(), le05=(s.ddd <= -0.05).mean(), sig=(s.ddd < s.perm_p10).mean())),
            include_groups=False).round(3).to_string())
