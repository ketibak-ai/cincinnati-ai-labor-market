"""Regression tests for every new number that version 3.0 publishes (H17-H22), and for every
figure 3.0 carries forward from 2.1 and 1.0 (the test_carried_* checks recompute each from data/
and look for it in REPORT_3.0.md; test_external_sources_provenance checks data/v3_external_sources.csv).

The labor-market, adoption, capability, awareness and data-center figures that 3.0 carries
forward are covered by tests/test_study_2_1.py and tests/test_study.py; run all three.

One test guards a rule rather than a number:
  test_none_found_never_no_policy   no register may code a body as having "no policy"; the
                                    only negative code allowed is "none found"

Run:  python tests/test_study_3_0.py
"""
import csv
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda f: os.path.join(ROOT, "data", f)
CIN = "17140"


def rows(f):
    with open(D(f), encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def one(f, **where):
    r = [x for x in rows(f) if all(str(x[k]) == str(v) for k, v in where.items())]
    assert len(r) == 1, "%s: expected one row for %s, found %d" % (f, where, len(r))
    return r[0]


def close(actual, expected, tol, what):
    assert abs(float(actual) - expected) <= tol, "%s: expected %s, got %s" % (what, expected, actual)


# ---------- H17 who is exposed ----------
def g17(group, measure="lm_aioe", cbsa=CIN):
    return one("h17_exposure_by_group.csv", cbsa=cbsa, measure=measure, group=group)


def test_h17_all_workers_share():
    close(g17("All workers")["share"], 0.384, 0.001, "Cincinnati share of workers highly exposed (LM-AIOE)")
    close(g17("All workers")["coverage"], 0.775, 0.001, "share of workers with a scored occupation")


def test_h17_headline_gaps():
    for grp, gap, finding in (("Women", 6.16, "more exposed"), ("Men", -5.73, "less exposed"),
                              ("Bachelor's", 17.63, "more exposed"), ("Graduate degree", 22.39, "more exposed"),
                              ("No college", -17.47, "less exposed"), ("16-24", -17.89, "less exposed"),
                              ("Pay fifth 5", 19.19, "more exposed"), ("Pay fifth 1", -18.11, "less exposed"),
                              ("Black", -3.40, "no clear difference"), ("Hispanic", -9.44, "less exposed")):
        r = g17(grp)
        close(r["gap_pts"], gap, 0.01, "gap for " + grp)
        assert r["finding"] == finding, "%s: expected %s, got %s" % (grp, finding, r["finding"])


def test_h17_black_white_gap_smallest_of_20():
    b = [r for r in rows("h17_black_white_women_men.csv") if r["measure"] == "lm_aioe"]
    assert len(b) == 20
    cin = [r for r in b if r["cbsa"] == CIN][0]
    close(cin["black_minus_white"], -4.6, 0.05, "Cincinnati Black-White gap")
    assert all(abs(float(r["black_minus_white"])) >= abs(float(cin["black_minus_white"])) for r in b), "Cincinnati gap should be smallest"
    close(cin["women_minus_men"], 11.9, 0.05, "Cincinnati women-men gap")


def test_h17_specific_flags():
    flagged = {r["group"] for r in rows("h17_exposure_by_group.csv")
               if r["cbsa"] == CIN and r["measure"] == "lm_aioe" and r["cincinnati_specific"] in ("1.0", "True", "1")}
    assert {"Black", "No college", "Bachelor's"} <= flagged, flagged
    assert "Women" not in flagged and "Graduate degree" not in flagged


# ---------- H18 electricity ----------
def price(area, year, basis="full service"):
    return float(one("h18_electricity_prices.csv", area=area, year=year, basis=basis)["cents_per_kwh"])


def test_h18_prices_and_rule():
    close(price("Duke Energy Ohio", 2025), 16.83, 0.01, "Duke Energy Ohio 2025")
    close(price("Duke Energy Ohio", 2019), 11.05, 0.01, "Duke Energy Ohio 2019")
    d = price("Duke Energy Ohio", 2025) / price("Duke Energy Ohio", 2023) - 1
    o = price("Ohio", 2025) / price("Ohio", 2023) - 1
    u = price("United States", 2025) / price("United States", 2023) - 1
    close(d * 100, 14.3, 0.05, "Duke Ohio 2023-25 rise"); close(o * 100, 6.1, 0.05, "Ohio rise"); close(u * 100, 7.3, 0.05, "US rise")
    assert d * 100 - o * 100 >= 2 and d * 100 - u * 100 >= 2, "H18 'faster than comparators' should hold"
    close((price("Duke Energy Kentucky", 2025) / price("Duke Energy Kentucky", 2023) - 1) * 100, 14.0, 0.05, "Duke Kentucky rise")
    close((price("AEP Ohio (Ohio Power Co)", 2025) / price("AEP Ohio (Ohio Power Co)", 2023) - 1) * 100, 1.8, 0.05, "AEP Ohio rise")


def test_h18_latest_month():
    r = [x for x in rows("h18_electricity_monthly_states.csv") if x["state"] == "OH" and x["year"] == "2026" and x["month"] in ("8", "8.0")]
    close(r[0]["res_cents"], 19.38, 0.01, "Ohio residential, Aug 2026")


# ---------- H19 access ----------
def test_h19_metro_and_verdict():
    m = rows("h19_access_metros.csv")
    assert len(m) == 20
    c = [r for r in m if r["cbsa"] == CIN][0]
    close(c["broadband"], 0.9523, 0.0001, "broadband"); close(c["no_internet"], 0.0470, 0.0001, "no internet"); close(c["no_computer"], 0.0309, 0.0001, "no computer")
    pe = sorted(float(r["no_computer"]) for r in m if r["cbsa"] != CIN)
    assert float(c["no_computer"]) < pe[14], "no-computer share should sit inside the peer IQR"


def test_h19_county_range():
    c = {r["county"]: r for r in rows("h19_access_counties.csv")}
    assert len(c) == 15
    close(c["Pendleton County, KY"]["broadband"], 0.8111, 0.0001, "Pendleton broadband")
    close(c["Warren County, OH"]["broadband"], 0.9491, 0.0001, "Warren broadband")


# ---------- H20-H22 registers ----------
def test_h20_counts():
    s = rows("h20_school_ai_policies.csv")
    assert len(s) == 19
    oh = [r for r in s if r["state"] == "OH"]
    assert len(oh) == 16
    assert sum(r["code"] == "policy found" for r in oh) == 8
    assert sum(r["code"] == "policy found" and r["established_by"] == "policy text seen" for r in oh) == 4
    assert sum(r["code"] == "none found" for r in oh) == 6
    assert all(r["code"] == "none found" for r in s if r["state"] == "KY")


def test_h21_h22():
    i = rows("h21_public_institutions_ai.csv")
    assert len(i) == 9 and sum(r["staff_ai_policy"] == "none found" for r in i) == 8
    h = rows("h22_hospital_ai.csv")
    use = {r["system"] for r in h if int(r["grade"]) <= 2 and r["patient_facing"] == "True" and r["stage"] == "in use"}
    assert use == {"Bon Secours Mercy Health", "The Christ Hospital Health Network", "TriHealth"}, use
    assert len({r["system"] for r in h}) == 6


def test_none_found_never_no_policy():
    for f, col in (("h20_school_ai_policies.csv", "code"), ("h21_public_institutions_ai.csv", "staff_ai_policy")):
        for r in rows(f):
            assert r[col].strip().lower() not in ("no policy", "none", "no"), "%s codes '%s'" % (f, r[col])


# ---------- figures carried forward into REPORT_3.0.md from 2.1 and 1.0 ----------
# 2.1's and 1.0's own suites check the data; these check that the 3.0 report states what the
# data say, recomputing each figure and looking for it in the report text.
def report():
    import re
    with open(os.path.join(ROOT, "REPORT_3.0.md"), encoding="utf-8") as fh:
        return re.sub(r"\s+", " ", fh.read())


def says(text, *phrases):
    for p in phrases:
        assert p in text, "REPORT_3.0.md should state: %r" % p


def sgn(v, d=3):
    return ("+" if v >= 0 else "−") + "%.*f" % (d, abs(v))


def med(v):
    v = sorted(v); n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


def test_carried_economy():
    t = report()
    g = {r["cbsa"]: r for r in rows("h9_growth_peers.csv")}
    cin, us = float(g[CIN]["growth_pct"]), float(g["0"]["growth_pct"])
    peers = [float(r["growth_pct"]) for k, r in g.items() if k not in (CIN, "0")]
    says(t, "rose by %s, or %.1f%%" % (format(round(float(g[CIN]["change_thousands"]) * 1000), ","), cin),
         "The nation grew %.1f%%" % us, "the median was %.1f%%" % med(peers))
    assert sum(v < 0 for v in peers) == 7 and "seven lost jobs" in t
    assert sum(v > cin for v in peers) + 1 == 10 and "Cincinnati ranks 10th of 20" in t
    s = {r["area"].split(" (")[0]: r for r in rows("h9_projection_growth_share.csv")}
    says(t, "%.1f%% replacement nationally" % float(s["United States"]["replacement_share_pct"]),
         "%.1f%% for Ohio" % float(s["Ohio"]["replacement_share_pct"]))
    oth = [float(s[k]["replacement_share_pct"]) for k in ("Akron", "Canton", "Cleveland", "Columbus", "Dayton", "Toledo", "Youngstown")]
    says(t, "between %.1f%% and %.1f%%" % (min(oth), max(oth)))
    d = one("h9_labor_force_decomposition.csv", window="2024-2025")
    says(t, format(int(float(d["acs_lf_start"])), ","), format(int(float(d["acs_lf_end"])), ","),
         "added about %s" % format(round(float(d["population_size"]), -2), ",.0f"),
         "subtracted about %s" % format(round(-float(d["age_mix"]), -2), ",.0f"),
         "added about %s" % format(round(float(d["participation"]), -2), ",.0f"))


def test_carried_exposure():
    t = report()
    e = {r["cbsa"]: r for r in rows("h4_exposure_peers.csv")}
    p1 = [r for r in e.values() if r["p1"] == "True"]
    for m, rank in (("lm_aioe", 14), ("eloundou", 15), ("aei", 16), ("ms", 12)):
        c, u = float(e[CIN][m]), float(e["0"][m])
        assert sum(float(r[m]) > c for r in p1) + 1 == rank, "%s rank" % m
        says(t, "| %.3f | %.3f | %d |" % (c, u, rank))
    b = {r["cbsa"]: r for r in rows("h4_bands.csv")}
    for cut in ("0.30", "0.40", "0.50"):
        k = "aei_share_above_" + cut
        says(t, "%.1f%% against %.1f%% at %s" % (100 * float(b[CIN][k]), 100 * float(b["0"][k]), cut))
    gr = {r["cbsa"]: float(r["lm_aioe_gradient"]) for r in rows("h10_wage_gradient.csv")}
    says(t, "gradient (%.2f)" % gr[CIN], "nation's (%.2f)" % gr["0"])
    assert len(gr) == 34 and all(v > 0 for v in gr.values()) and "33 metros examined" in t


def test_carried_hiring():
    t = report()
    h = [r for r in rows("h1_ddd.csv") if r["outcome"] == "HirN" and r["young"] == "A03" and r["grouping"] == "tercile"]
    widths, pct = [], []
    for m, neg_txt, thr_txt in (("lm_aioe", "68%", "10"), ("eloundou", "90%", "18"), ("aei", "77%", "16"), ("ms", "100%", "30")):
        c = [r for r in h if r["cbsa"] == CIN and r["measure"] == m][0]
        d, lo, hi = float(c["ddd"]), float(c["perm_p10"]), float(c["perm_p90"])
        p1 = [float(r["ddd"]) for r in h if r["measure"] == m and r["p1"] == "True"]
        rank = sum(v < d for v in p1) + 1
        says(t, "| %s | %s to %s | %s | %d |" % (sgn(d), sgn(lo), sgn(hi), sgn(med(p1)), rank))
        others = [float(r["ddd"]) for r in h if r["measure"] == m and r["cbsa"] != CIN]
        assert len(others) == 31
        assert "%.0f%%" % (100 * sum(v < 0 for v in others) / 31) == neg_txt
        assert str(sum(v <= -0.05 for v in others)) == thr_txt
        widths.append(hi - lo); pct.append(float(c["perm_pctile"]))
    says(t, "negative in 68%, 90%, 77% and 100%", "at or beyond −0.05 in 10, 18, 16 and 30")
    assert abs(sum(widths) / 4 - 0.23) < 0.005 and "about 0.23 log points wide" in t
    says(t, "between the %.0fth and %.0fth percentile" % (min(pct), max(pct)))
    rc = {r["measure"]: float(r["ddd_excl_51_52_53"]) for r in rows("h1_rate_checks.csv") if r["cbsa"] == CIN}
    pos = sorted(v for k, v in rc.items() if k != "ms")
    says(t, "(+%.2f to +%.2f; %s on the fourth measure)" % (pos[0], pos[-1], sgn(rc["ms"], 2)))
    emp = [float(r["ddd"]) for r in rows("h1_ddd.csv") if r["cbsa"] == CIN and r["outcome"] == "Emp" and r["young"] == "A03" and r["grouping"] == "tercile"]
    says(t, "(%s to %s)" % (sgn(max(emp), 2), sgn(min(emp), 2)))
    ev = [r for r in rows("h1_event_time.csv") if r["cbsa"] == CIN and r["complete"] == "True"]
    last = {r["measure"]: float(r["gap_vs_pre"]) for r in ev if r["year"] == "2025"}
    assert sum(v > 0 for v in last.values()) == 3, "positive on three of four measures by 2025"
    se = [float(r["se"]) for r in rows("h2b_acs.csv") if r["cbsa"] == CIN]
    assert 0.135 <= min(se) and max(se) <= 0.155 and "standard errors of 0.14 to 0.15" in t


def test_carried_adoption_and_postings():
    t = report()
    a = {r["geography"]: r["value"] for r in rows("aei_state_overall.csv")
         if r["month"] == "2026-05-01" and r["metric_id"] == "usage_per_capita_index"}
    says(t, "Ohio at %s" % a["Ohio"], "Indiana at %s" % a["Indiana"], "Kentucky at %s" % a["Kentucky"])
    w = {r["cbsa"]: float(r["post_two_terms_per_100k"]) for r in rows("awareness_like_for_like.csv")}
    others = [v for k, v in w.items() if k != CIN]
    says(t, "%.1f job postings per 100,000 residents aged 18 to 64" % w[CIN], "peer median of %.1f" % med(others))
    assert "per 100,000 residents," not in t, "postings are per residents aged 18 to 64, not all residents"
    bpc = [r for r in rows("bpc_metro_ai_postings.csv") if r["metro"].startswith("Cincinnati")][0]
    says(t, "Cincinnati %sth of the 50" % bpc["rank"], "+%s%%, or %s postings added" % (bpc["ai_posting_growth_1yr_pct"], bpc["ai_postings_added"]))
    emp = {}
    for r in rows("job_postings_employers_oct2026.csv"):
        emp.setdefault(r["employer"], {})[r["query"].strip('"')] = r["postings"]
    for name, v in emp.items():
        ai, da = v.get("artificial intelligence", "—"), v.get("data analytics", "—")
        says(t, "| %s | %s | %s |" % (name, ai, da))


def test_carried_data_centers():
    t = report()
    e = {(r["item"], r["unit"]): r["value"] for r in rows("h8_data_center_evidence.csv")}
    says(t, "%s MW in 2027 and %s MW from 2028" % (e[("Duke Energy Ohio firm data-center load", "MW capacity in 2027")],
                                                 e[("Duke Energy Ohio firm data-center load", "MW capacity 2028 onward")]),
         "A further 1,080 MW", "120 full-time jobs by 2035", "or %s per MW" % e[("Trenton (Prologis) jobs per MW", "committed full-time jobs per MW")],
         "more than 3,150 MW", "about 50 people", "about 30 jobs each", "at least $2.3 billion")
    q = [r for r in rows("h8_qcew_518210_counties.csv") if r["naics"] == "518210" and r["suppressed"] == "False"]
    tot = lambda metro, y: int(sum(float(r["emp"]) for r in q if r["metro"] == metro and r["year"] == y))
    says(t, "rose from %s in 2022 to %s in 2025, a gain of %d" % (format(tot("Cincinnati", "2022"), ","), format(tot("Cincinnati", "2025"), ","),
                                                                 tot("Cincinnati", "2025") - tot("Cincinnati", "2022")),
         "Columbus region gained %s" % format(tot("Columbus", "2025") - tot("Columbus", "2022"), ","))
    wa = {r["year"]: r["emp"] for r in q if r["metro"] == "Cincinnati" and r["county"].startswith("Warren")}
    says(t, "from %s to %s" % (wa["2022"], wa["2025"]))


def test_carried_local_institutions():
    t = report()
    loc = {(r["organisation"], r["figure"], r["published"]): r for r in rows("local_institutional_sources.csv")}
    assert loc[("Cincinnati Regional Chamber", "mentions of artificial intelligence", "2026-10-15")]["value"] == "0"
    assert loc[("REDI Cincinnati", "share of workers in computer and math occupations", "")]["value"] == "3"
    oe = [r for r in rows("cincinnati_occupation_exposure.csv") if r["area"] == "Cincinnati MSA"]
    comp = [r for r in oe if r["soc_code"] == "15-0000"][0]; tot = [r for r in oe if r["soc_level"] == "total"][0]
    c, n = int(float(comp["employment"])), int(float(tot["employment"]))
    says(t, "%.2f%% (%s of %s jobs" % (100 * c / n, format(c, ","), format(n, ",")), "\"only 3 percent\"", "27th of 40")
    # 1.0's Cincinnati certificate count cannot be reconciled with JobsOhio's statewide count; it may
    # appear only in the sentence that withdraws it
    assert t.count("1,209") == 1 and "not carried forward" in t[t.index("1,209"):t.index("1,209") + 250]


def test_external_sources_provenance():
    t = report()
    r = rows("v3_external_sources.csv")
    assert len(r) >= 25
    types = {"industry or advocacy", "commissioned polling", "journalism", "commentary", "government", "academic"}
    for x in r:
        assert x["url"].startswith("https://"), "%s: no URL" % x["figure"]
        assert any(x["source_type"].startswith(k) for k in types), "%s: unlabelled source type %r" % (x["figure"], x["source_type"])
        assert x["report_text"] in t, "the report should carry %r (%s)" % (x["report_text"], x["organisation"])
    ox = [x for x in r if x["organisation"] == "OhioX"]
    assert all(x["source_type"] == "industry or advocacy" for x in ox)
    assert "a sample of convenience" in t and "58 survey respondents" in t, "OhioX figures must travel with their sample"
    assert "The Economist" in t and "commissioned polling" in t


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    bad = 0
    for t in tests:
        try:
            t(); print("ok  ", t.__name__)
        except AssertionError as e:
            bad += 1; print("FAIL", t.__name__, "-", e)
    print("\n%d of %d passed" % (len(tests) - bad, len(tests)))
    sys.exit(1 if bad else 0)
