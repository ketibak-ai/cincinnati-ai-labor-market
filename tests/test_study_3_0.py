"""Regression tests for every new number that version 3.0 publishes (H17-H22).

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
