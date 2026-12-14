"""Version 3.1: the recomputations the 3.0 critique asked for (reviews/critique-v3.0.md, F1, F2, F4).

Every number here comes from files already in data/. Nothing is downloaded.

1. Power of the hiring test (F1). For each exposure measure, the permutation band in
   data/h1_ddd.csv (10th to 90th percentile of 1,000 random groupings) gives a standard
   deviation SD = (p90 - p10) / (2 x 1.2816). The minimum detectable effect at 80% power is
   (z_alpha + 0.8416) x SD, for a one-sided 10% test (z = 1.2816, the band the report uses) and a
   two-sided 5% test (z = 1.9600). Percent = 1 - exp(-MDE). The chance that Cincinnati's estimate
   would be at least as high as it is, if its true change equalled the median of the Chamber's
   peers, is 1 - Phi((estimate - peer median) / SD): the permutation distribution shifted by the
   peer median, read with a normal approximation because the full distribution is not stored.

2. Industry versus occupation (F2). The national studies measure young workers in exposed
   occupations; the QWI test measures exposed industries. Approximate dilution factor, from
   data/industry_exposure_naics3.csv and data/occupation_exposure_4measures.csv:
       (mean exposure, top tercile of industries - bottom tercile of industries)
     / (mean exposure, top third of occupations - bottom third of occupations)
   Industries are weighted by national May 2022 employment, as in the test. Occupations are cut
   into thirds and weighted by national OEWS employment from data/cincinnati_occupation_exposure.csv
   (May 2025, the national rows), the closest national weights in the repository. If the effect
   is linear in exposure, an occupation-level shortfall E shows up at industry level as about
   factor x E. The exact share-of-hires calculation needs the national staffing-pattern file
   (raw/oes/nat3d_M2022.csv, not committed); run_exact_dilution() does it when that file exists.

3. Peer rules (F4). For H17 (who is exposed), each of Cincinnati's group gaps is compared with
   the 19 peers three ways: the registered interquartile rule; the 10th-90th percentile rule
   adopted in 3.1; and a test of the difference from the peer median using Cincinnati's
   replicate-weight standard error, with a Benjamini-Hochberg false-discovery-rate adjustment
   across all comparisons. H19 (access) is re-read under the 10th-90th percentile rule.

4. Rank ranges (F4). Ranks from survey estimates are simulated 10,000 times, each metro drawn
   from a normal distribution with its published standard error (ACS margins of error / 1.645).
   The 5th to 95th percentile of Cincinnati's simulated rank is reported.

Outputs: data/h1_power_3_1.csv, data/h1_dilution_3_1.csv, data/h17_peer_rule_3_1.csv,
         data/h19_peer_rule_3_1.csv, data/rank_ranges_3_1.csv, output/review_3_1_trace.txt
Run:     python scripts/analyze_review_3_1.py
"""
import math
import os

import numpy as np
import pandas as pd

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
P = lambda *a: os.path.join(ROOT, *a)
CIN = "17140"
MEASURES = ["lm_aioe", "eloundou", "aei", "ms"]
LABEL = {"lm_aioe": "Language-model exposure", "eloundou": "GPT exposure", "aei": "Observed use", "ms": "AI applicability"}
Z10, Z05, Z80 = 1.2815516, 1.9599640, 0.8416212
NATIONAL_SHORTFALL = 0.19   # Brynjolfsson, Chandar and Chen, August 2026 update: 19% below counterfactual, ages 22-25
SEED, NSIM = 20261211, 10000
lines = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    lines.append(s)


def phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


# ---------- 1. power of the hiring test ----------
def power_table():
    d = pd.read_csv(P("data", "h1_ddd.csv"), dtype={"cbsa": str})
    base = d[(d.outcome == "HirN") & (d.young == "A03") & (d.grouping == "tercile")]
    out = []
    for m in MEASURES:
        c = base[(base.cbsa == CIN) & (base.measure == m)].iloc[0]
        peers = base[(base.cbsa != CIN) & (base.measure == m) & (base.p1)]
        sd = (c.perm_p90 - c.perm_p10) / (2 * Z10)
        mde1, mde2 = (Z10 + Z80) * sd, (Z05 + Z80) * sd
        med = peers.ddd.median()
        out.append(dict(measure=m, label=LABEL[m], estimate=c.ddd, perm_p10=c.perm_p10, perm_p90=c.perm_p90, sd=sd,
                        mde_one_sided_10=mde1, mde_one_sided_10_pct=1 - math.exp(-mde1),
                        mde_two_sided_5=mde2, mde_two_sided_5_pct=1 - math.exp(-mde2),
                        old_threshold_pct=1 - math.exp(-(c.perm_p90 - c.perm_p10) / 2),
                        peer_median=med, n_peers=len(peers),
                        p_at_least_as_high_if_peer_median=1 - phi((c.ddd - med) / sd)))
    t = pd.DataFrame(out)
    t.to_csv(P("data", "h1_power_3_1.csv"), index=False)
    say("== 1. Power of the hiring test (Cincinnati, new hires, ages 22-24, terciles)")
    for _, r in t.iterrows():
        say(f"{r.label:26s} SD {r.sd:.3f}  MDE one-sided 10% {r.mde_one_sided_10:.3f} ({r.mde_one_sided_10_pct:.1%})"
            f"  two-sided 5% {r.mde_two_sided_5:.3f} ({r.mde_two_sided_5_pct:.1%})  3.0 stated {r.old_threshold_pct:.1%}"
            f"  peer median {r.peer_median:+.3f} (n={r.n_peers})  P(estimate >= {r.estimate:+.3f} | peer median) {r.p_at_least_as_high_if_peer_median:.2f}")
    say(f"Range of MDE: {t.mde_one_sided_10_pct.min():.1%} to {t.mde_two_sided_5_pct.max():.1%}")
    return t


# ---------- 2. industry versus occupation ----------
def weighted_thirds(v, w, k=3):
    o = v.dropna().sort_values().index
    cum = (w[o].cumsum() - w[o] / 2) / w[o].sum()
    return np.ceil(cum * k).clip(1, k).astype(int).reindex(v.index)


def dilution_table(power):
    ind = pd.read_csv(P("data", "industry_exposure_naics3.csv"), dtype={"naics3": str})
    occ = pd.read_csv(P("data", "occupation_exposure_4measures.csv"))
    nat = pd.read_csv(P("data", "cincinnati_occupation_exposure.csv"))
    nat = nat[(nat.area == "National") & (nat.soc_level == "detailed")][["soc_code", "employment"]]
    o = occ.merge(nat.rename(columns={"soc_code": "soc"}), on="soc", how="inner")
    out = []
    for m in MEASURES:
        oo = o.dropna(subset=[m, "employment"]).set_index("soc")
        third = weighted_thirds(oo[m], oo.employment)
        occ_mean = {k: np.average(oo[m][third == k], weights=oo.employment[third == k]) for k in (1, 3)}
        ii = ind.dropna(subset=[m])
        ind_mean = {k: np.average(ii[m][ii[m + "_tercile"] == k], weights=ii.oews2022_emp[ii[m + "_tercile"] == k]) for k in (1, 3)}
        f = (ind_mean[3] - ind_mean[1]) / (occ_mean[3] - occ_mean[1])
        e = -math.log(1 - NATIONAL_SHORTFALL)
        mde = power.set_index("measure").loc[m]
        out.append(dict(measure=m, label=LABEL[m], occ_top_minus_bottom=occ_mean[3] - occ_mean[1],
                        ind_top_minus_bottom=ind_mean[3] - ind_mean[1], factor=f, occupations_matched=len(oo),
                        national_shortfall_pct=NATIONAL_SHORTFALL, implied_industry_log=f * e,
                        implied_industry_pct=1 - math.exp(-f * e),
                        mde_one_sided_10_pct=mde.mde_one_sided_10_pct, mde_two_sided_5_pct=mde.mde_two_sided_5_pct))
    t = pd.DataFrame(out)
    t.to_csv(P("data", "h1_dilution_3_1.csv"), index=False)
    say("\n== 2. Industry versus occupation: approximate dilution")
    for _, r in t.iterrows():
        say(f"{r.label:26s} factor {r.factor:.2f}  a 19% occupation-level shortfall -> about {r.implied_industry_pct:.1%} at industry level"
            f"  (MDE {r.mde_one_sided_10_pct:.1%} to {r.mde_two_sided_5_pct:.1%})")
    say(f"Factor range {t.factor.min():.2f} to {t.factor.max():.2f}; implied industry-level effect {t.implied_industry_pct.min():.1%} to {t.implied_industry_pct.max():.1%}")
    say("Exact share-based version: " + run_exact_dilution())
    return t


def run_exact_dilution():
    """Share of national employment in top-third occupations, exposed vs less-exposed industries.
    Needs raw/oes/nat3d_M2022.csv (BLS national industry-occupation staffing patterns, May 2022),
    which is regenerated by scripts/fetch_public.py and not committed."""
    f = P("raw", "oes", "nat3d_M2022.csv")
    if not os.path.exists(f):
        return "not run (raw/oes/nat3d_M2022.csv is not in this checkout)"
    st = pd.read_csv(f, dtype=str)
    st = st[st.O_GROUP == "detailed"].copy()
    st["emp"] = pd.to_numeric(st.TOT_EMP.str.replace(",", ""), errors="coerce")
    st["naics3"] = st.NAICS.str[:3]
    occ = pd.read_csv(P("data", "occupation_exposure_4measures.csv")).set_index("soc")
    ind = pd.read_csv(P("data", "industry_exposure_naics3.csv"), dtype={"naics3": str}).set_index("naics3")
    occ_emp = st.groupby("OCC_CODE").emp.sum()
    res = []
    for m in MEASURES:
        v = occ[m].reindex(occ_emp.index)
        top = set(weighted_thirds(v, occ_emp.reindex(v.index)).pipe(lambda s: s[s == 3]).index)
        s = st[st.naics3.isin(ind.index)].copy()
        s["top"] = s.OCC_CODE.isin(top)
        s["terc"] = s.naics3.map(ind[m + "_tercile"])
        share = s.groupby("terc").apply(lambda g: g.loc[g.top, "emp"].sum() / g.emp.sum())
        res.append(f"{m} {share.get(3, np.nan) - share.get(1, np.nan):.2f}")
    pd.DataFrame([r.split() for r in res], columns=["measure", "share_gap"]).to_csv(P("data", "h1_dilution_exact_3_1.csv"), index=False)
    return "share gap " + "; ".join(res)


# ---------- 3. peer rules ----------
def bh(p):
    p = np.asarray(p, float)
    n = len(p)
    order = np.argsort(p)
    q = np.empty(n)
    prev = 1.0
    for rank, i in reversed(list(enumerate(order, start=1))):
        prev = min(prev, p[i] * n / rank)
        q[i] = prev
    return q


def h17_rule():
    d = pd.read_csv(P("data", "h17_exposure_by_group.csv"), dtype={"cbsa": str})
    d = d[d.dim != "all"]
    peers = d[d.cbsa != CIN]
    q = peers.groupby(["measure", "dim", "group"]).gap_pts.quantile([.10, .25, .50, .75, .90]).unstack()
    q.columns = ["p10", "q25", "median", "q75", "p90"]
    c = d[d.cbsa == CIN].merge(q, left_on=["measure", "dim", "group"], right_index=True)
    c["iqr_flag"] = (c.gap_pts < c.q25) | (c.gap_pts > c.q75)
    c["p1090_flag"] = (c.gap_pts < c.p10) | (c.gap_pts > c.p90)
    c["z_vs_median"] = (c.gap_pts - c["median"]) / c.se_pts
    c["p_vs_median"] = [2 * (1 - phi(abs(z))) for z in c.z_vs_median]
    c["q_bh"] = bh(c.p_vs_median)
    c["bh_flag"] = c.q_bh < 0.10
    c["both_flag"] = c.p1090_flag & c.bh_flag
    cols = ["measure", "dim", "group", "gap_pts", "se_pts", "p10", "q25", "median", "q75", "p90",
            "iqr_flag", "p1090_flag", "z_vs_median", "p_vs_median", "q_bh", "bh_flag", "both_flag"]
    c[cols].to_csv(P("data", "h17_peer_rule_3_1.csv"), index=False)
    say("\n== 3. H17 peer rule: Cincinnati's group gaps against the 19 peers")
    n = len(c)
    old = int((d[d.cbsa == CIN].cincinnati_specific == 1).sum())
    say(f"Comparisons: {n} (All-workers rows excluded). Registered interquartile rule: {int(c.iqr_flag.sum())} flagged "
        f"(3.0 file: {old}); expected by chance about {round(n * 0.55)}.")
    say(f"10th-90th percentile rule: {int(c.p1090_flag.sum())} flagged; expected by chance about {round(n * 0.28)}.")
    say(f"Difference from peer median, Benjamini-Hochberg q < 0.10: {int(c.bh_flag.sum())}. Both rules: {int(c.both_flag.sum())}.")
    for _, r in c[c.p1090_flag | c.bh_flag].iterrows():
        say(f"  {r.measure:8s} {r.group:24s} gap {r.gap_pts:+6.1f}  peers p10..p90 {r.p10:+6.1f}..{r.p90:+6.1f}  median {r['median']:+6.1f}"
            f"  q={r.q_bh:.3f}  p10-p90:{bool(r.p1090_flag)} BH:{bool(r.bh_flag)}")
    return c


def h19_rule():
    m = pd.read_csv(P("data", "h19_access_metros.csv"), dtype={"cbsa": str})
    out = []
    for col, good_high in (("broadband", True), ("no_internet", False), ("no_computer", False)):
        pe = m[m.cbsa != CIN][col]
        c = float(m[m.cbsa == CIN][col].iloc[0])
        p10, p90 = pe.quantile(.10), pe.quantile(.90)
        unfav = c < p10 if good_high else c > p90
        fav = c > p90 if good_high else c < p10
        out.append(dict(measure=col, cincinnati=c, peer_p10=p10, peer_p90=p90, unfavorable=unfav, favorable=fav))
    t = pd.DataFrame(out)
    t.to_csv(P("data", "h19_peer_rule_3_1.csv"), index=False)
    verdict = "lower" if t.unfavorable.sum() >= 2 else "higher" if t.favorable.sum() >= 2 else "within the normal range"
    say(f"\n== H19 under the 10th-90th percentile rule: {verdict} "
        f"(unfavorable on {int(t.unfavorable.sum())}, favorable on {int(t.favorable.sum())} of 3)")
    return t


# ---------- 4. rank ranges ----------
def sim_rank(values, ses, idx, high_is_one, rng):
    v = np.asarray(values, float)
    s = np.asarray(ses, float)
    draws = rng.normal(v, s, size=(NSIM, len(v)))
    own = draws[:, idx][:, None]
    rank = (draws > own).sum(1) + 1 if high_is_one else (draws < own).sum(1) + 1
    return int(np.percentile(rank, 5)), int(np.percentile(rank, 95))


def rank_ranges():
    rng = np.random.default_rng(SEED)
    out = []
    m = pd.read_csv(P("data", "h19_access_metros.csv"), dtype={"cbsa": str}).reset_index(drop=True)
    i = int(m.index[m.cbsa == CIN][0])
    for col, high_is_one, what in (("broadband", True, "households with broadband (1 = highest)"),
                                   ("no_internet", False, "households with no internet subscription (1 = lowest)"),
                                   ("no_computer", False, "households with no computer (1 = lowest)")):
        point = int((m[col] > m.loc[i, col]).sum() + 1) if high_is_one else int((m[col] < m.loc[i, col]).sum() + 1)
        lo, hi = sim_rank(m[col], m[col + "_moe"] / 1.645, i, high_is_one, rng)
        out.append(dict(source="ACS 2025 B28001/B28002", measure=col, description=what, rank=point, rank_p5=lo, rank_p95=hi, of=len(m)))
    # Black-White gap in exposure (H17, primary measure): smallest gap = rank 1
    d = pd.read_csv(P("data", "h17_exposure_by_group.csv"), dtype={"cbsa": str})
    d = d[d.measure == "lm_aioe"]
    b = d[d.group == "Black"].set_index("cbsa")
    w = d[d.group == "White"].set_index("cbsa")
    g = (b.gap_pts - w.gap_pts)          # = Black share - White share, in points
    se = np.sqrt(b.se_pts ** 2 + w.se_pts ** 2)   # covariance ignored: conservative for shares of one population
    g = g.reset_index()
    j = int(g.index[g.cbsa == CIN][0])
    absg = g.gap_pts.abs()
    point = int((absg < absg[j]).sum() + 1)
    draws = rng.normal(g.gap_pts.values, se.values, size=(NSIM, len(g)))
    ranks = (np.abs(draws) < np.abs(draws[:, j])[:, None]).sum(1) + 1
    out.append(dict(source="ACS 2024 microdata, replicate-weight SEs", measure="black_white_gap_lm_aioe",
                    description="size of the Black-White gap in exposure (1 = smallest)", rank=point,
                    rank_p5=int(np.percentile(ranks, 5)), rank_p95=int(np.percentile(ranks, 95)), of=len(g)))
    t = pd.DataFrame(out)
    t.to_csv(P("data", "rank_ranges_3_1.csv"), index=False)
    say("\n== 4. Rank ranges (5th-95th percentile of 10,000 draws)")
    for _, r in t.iterrows():
        say(f"{r.description:58s} rank {r['rank']:2d} of {r['of']}  range {r.rank_p5}-{r.rank_p95}")
    return t


if __name__ == "__main__":
    pw = power_table()
    dilution_table(pw)
    h17_rule()
    h19_rule()
    rank_ranges()
    os.makedirs(P("output"), exist_ok=True)
    open(P("output", "review_3_1_trace.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
