"""H19 (version 3.0): household digital access, Greater Cincinnati vs the 19 P1 peers
(ACS 1-year 2025) and across its 15 counties (ACS 5-year 2020-2024).

Tables (Census table-based summary files, www2.census.gov, no key needed):
  B28001 Types of computers: E001 households, E011 no computer.
  B28002 Internet subscriptions: E001 households, E004 broadband of any type,
         E012 internet access without a subscription, E013 no internet access.
  "No internet subscription" = E012 + E013.
Rule: "lower access than peers" if outside the peer IQR on the unfavorable side on >= 2 of 3.

Outputs: data/h19_access_metros.csv, data/h19_access_counties.csv, output/h19_trace.txt
"""
import os

import pandas as pd

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
P = lambda *a: os.path.join(ROOT, *a)
SF = P("raw", "acs", "sf")


def table(kind, t):
    d = pd.read_csv(os.path.join(SF, f"acsdt{kind}-{t}.dat"), sep="|", dtype=str)
    return d.set_index("GEO_ID")


def measures(kind, ids):
    a, b = table(kind, "b28001"), table(kind, "b28002")
    out = []
    for gid in ids:
        e = lambda d, c: float(d.loc[gid, c])
        m = lambda d, c: float(d.loc[gid, c])
        hh = e(b, "B28002_E001")
        noint = e(b, "B28002_E012") + e(b, "B28002_E013")
        noint_moe = (m(b, "B28002_M012") ** 2 + m(b, "B28002_M013") ** 2) ** 0.5
        out.append(dict(geo_id=gid, households=hh,
                        broadband=e(b, "B28002_E004") / hh, broadband_moe=m(b, "B28002_M004") / hh,
                        no_internet=noint / hh, no_internet_moe=noint_moe / hh,
                        no_computer=e(a, "B28001_E011") / e(a, "B28001_E001"), no_computer_moe=m(a, "B28001_M011") / e(a, "B28001_E001")))
    return pd.DataFrame(out)


peers = pd.read_csv(P("data", "peer_sets.csv"))
p1 = peers[peers.p1.astype(str) == "True"]
cbsas = [17140] + [c for c in p1.CBSA if c != 17140]
names = dict(zip(peers.CBSA, peers.short)); names[17140] = "Cincinnati"
Mx = measures("1y2025", [f"310M700US{c}" for c in cbsas])
Mx.insert(0, "metro", [names.get(c, str(c)) for c in cbsas]); Mx.insert(0, "cbsa", cbsas)
Mx.to_csv(P("data", "h19_access_metros.csv"), index=False)

cty = pd.read_csv(P("data", "cbsa_counties.csv"), dtype=str)
cty = cty[cty.CBSA == "17140"]
C = measures("5y2024", [f"0500000US{f.zfill(5)}" for f in cty.STCOU])
C.insert(0, "county", list(cty.NAME))
C.insert(0, "fips", list(cty.STCOU))
C.to_csv(P("data", "h19_access_counties.csv"), index=False)

with open(P("output", "h19_trace.txt"), "w", encoding="utf-8") as fh:
    def w(*a):
        print(*a); print(*a, file=fh)
    w(Mx[["metro", "households", "broadband", "no_internet", "no_computer"]].round(4).to_string(index=False))
    pe = Mx[Mx.cbsa != 17140]; ci = Mx[Mx.cbsa == 17140].iloc[0]
    worse = better = 0
    for col, good_high in (("broadband", True), ("no_internet", False), ("no_computer", False)):
        q1, q3 = pe[col].quantile(.25), pe[col].quantile(.75)
        rank = int((Mx[col] > ci[col]).sum() + 1) if good_high else int((Mx[col] < ci[col]).sum() + 1)
        low_side = ci[col] < q1 if good_high else ci[col] > q3
        high_side = ci[col] > q3 if good_high else ci[col] < q1
        worse += low_side; better += high_side
        w(f"{col}: Cincinnati {ci[col]:.4f} (+/-{ci[col + '_moe']:.4f}); peer IQR {q1:.4f}-{q3:.4f}; median {pe[col].median():.4f}; "
          f"rank {rank} of 20 (1 = best access); unfavorable side: {bool(low_side)}; favorable side: {bool(high_side)}")
    verdict = "lower access than peers" if worse >= 2 else "higher access than peers" if better >= 2 else "within the normal range"
    w(f"H19 verdict: {verdict} (unfavorable on {worse} of 3, favorable on {better} of 3)")
    w("\nCounties, ACS 5-year 2020-2024:")
    w(C[["county", "households", "broadband", "no_internet", "no_computer"]].round(4).to_string(index=False))
    for col in ("broadband", "no_internet", "no_computer"):
        lo, hi = C.loc[C[col].idxmin()], C.loc[C[col].idxmax()]
        w(f"{col}: lowest {lo.county} {lo[col]:.3f}; highest {hi.county} {hi[col]:.3f}")
