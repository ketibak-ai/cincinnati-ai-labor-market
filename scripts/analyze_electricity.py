"""H18 (version 3.0): household electricity prices, 2019-2025 (EIA Form 861 annual) and the
latest months (EIA Form 861M, state level).

Average residential price = revenue / sales, cents per kWh.
  Utilities: full-service (Part A, "Bundled") residential customers of Duke Energy Ohio,
  Duke Energy Kentucky and Ohio Power Co (AEP Ohio).
  Ohio, Kentucky, US: the same full-service definition, summed over every utility (primary),
  and an all-customer average (sensitivity) = all residential revenue (full service, energy-only
  and delivery-only parts) / sales of full-service plus energy-only parts (delivery-only sales
  repeat energy-only sales and are not added).
Shopping share = Duke Energy Ohio residential customers on delivery-only service / all.

Outputs: data/h18_electricity_prices.csv, data/h18_electricity_monthly_states.csv,
         output/h18_trace.txt
"""
import io
import os
import zipfile

import openpyxl
import pandas as pd

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
P = lambda *a: os.path.join(ROOT, *a)
YEARS = range(2019, 2026)
UTILS = {"Duke Energy Ohio": ("OH", "Duke Energy Ohio"), "Duke Energy Kentucky": ("KY", "Duke Energy Kentucky"),
         "AEP Ohio (Ohio Power Co)": ("OH", "Ohio Power Co")}


def sales(year):
    z = zipfile.ZipFile(P("raw", "eia", f"f861{year}.zip"))
    name = [n for n in z.namelist() if n.lower().startswith("sales_ult_cust_") and "_cs_" not in n.lower()][0]
    ws = openpyxl.load_workbook(io.BytesIO(z.read(name)), read_only=True, data_only=True)["States"]
    rows = list(ws.iter_rows(values_only=True))
    hi = next(i for i, r in enumerate(rows) if r and r[0] == "Data Year")
    d = pd.DataFrame(rows[hi + 1:], columns=range(len(rows[hi])))
    r0 = rows[hi].index("Thousand Dollars")  # 2019 has an extra "Short Form" column
    d = d[[0, 1, 2, 3, 4, 6, r0, r0 + 1, r0 + 2]]
    d.columns = ["year", "utility_number", "utility", "part", "service", "state", "rev_k", "mwh", "cust"]
    d = d[d.year.astype(str).str.match(r"^\d{4}$")]
    for c in ("rev_k", "mwh", "cust"):
        d[c] = pd.to_numeric(d[c].astype(str).str.replace(",", "").replace({".": None, "": None}), errors="coerce").fillna(0)
    d["utility"] = d.utility.astype(str)
    return d

rows, shop = [], []
for y in YEARS:
    d = sales(y)
    for label, (st, nm) in UTILS.items():
        u = d[(d.state == st) & d.utility.str.contains(nm, case=False, regex=False)]
        a = u[u.part == "A"]
        rows.append(dict(year=y, area=label, cents_per_kwh=100 * a.rev_k.sum() * 1000 / (a.mwh.sum() * 1000) if a.mwh.sum() else None,
                         customers=a.cust.sum(), basis="full service"))
        if label == "Duke Energy Ohio":
            c = u[u.part == "C"].cust.sum()
            shop.append(dict(year=y, full_service=a.cust.sum(), delivery_only=c, shopping_share=c / (a.cust.sum() + c) if (a.cust.sum() + c) else None))
    for label, sel in (("Ohio", d.state == "OH"), ("Kentucky", d.state == "KY"), ("United States", d.state.notna())):
        s = d[sel]
        a = s[s.part == "A"]
        rows.append(dict(year=y, area=label, cents_per_kwh=100 * a.rev_k.sum() / a.mwh.sum(), customers=a.cust.sum(), basis="full service"))
        rev = s[s.part.isin(["A", "B", "C"])].rev_k.sum(); mwh = s[s.part.isin(["A", "B"])].mwh.sum()
        rows.append(dict(year=y, area=label, cents_per_kwh=100 * rev / mwh, customers=None, basis="all customers"))
R = pd.DataFrame(rows)
R.to_csv(P("data", "h18_electricity_prices.csv"), index=False)
S = pd.DataFrame(shop)

# monthly, state level (861M)
ws = openpyxl.load_workbook(P("raw", "eia", "sales_revenue_monthly.xlsx"), read_only=True, data_only=True)
sh = ws[ws.sheetnames[0]]
mr = list(sh.iter_rows(values_only=True))
hi = next(i for i, r in enumerate(mr) if r and str(r[0]).strip().lower() == "year")
M = pd.DataFrame(mr[hi + 1:]); M = M[[0, 1, 2, 3, 4, 5]]
M.columns = ["year", "month", "state", "data_status", "rev_k", "mwh"]
M = M[M.state.notna() & M.year.notna()].copy()
for c in ("rev_k", "mwh"):
    M[c] = pd.to_numeric(M[c], errors="coerce")
US = M.groupby(["year", "month"], as_index=False)[["rev_k", "mwh"]].sum().assign(state="US", data_status="sum of states")
M = pd.concat([M[M.state.isin(["OH", "KY"])], US])
M["res_cents"] = 100 * M.rev_k / M.mwh  # all residential customers (861M does not split full service)
M.to_csv(P("data", "h18_electricity_monthly_states.csv"), index=False)

with open(P("output", "h18_trace.txt"), "w", encoding="utf-8") as fh:
    def w(*a):
        print(*a); print(*a, file=fh)
    t = R[R.basis == "full service"].pivot(index="area", columns="year", values="cents_per_kwh")
    w("Residential price, full-service customers, cents/kWh:"); w(t.round(2).to_string())
    t["chg_2019_25"] = (t[2025] / t[2019] - 1) * 100; t["chg_2023_25"] = (t[2025] / t[2023] - 1) * 100
    w("\nPercent change:"); w(t[["chg_2019_25", "chg_2023_25"]].round(1).to_string())
    a = R[R.basis == "all customers"].pivot(index="area", columns="year", values="cents_per_kwh")
    w("\nAll-customer average (sensitivity):"); w(a.round(2).to_string())
    a["chg_2023_25"] = (a[2025] / a[2023] - 1) * 100; w(a[["chg_2023_25"]].round(1).to_string())
    d, o, u = (t.loc[x, "chg_2023_25"] for x in ("Duke Energy Ohio", "Ohio", "United States"))
    w(f"\nH18 rule: Duke Energy Ohio {d:+.1f}% vs Ohio {o:+.1f}% and US {u:+.1f}% (2023-25) -> faster than comparators: {bool(d - o >= 2 and d - u >= 2)}")
    w("\nDuke Energy Ohio residential customers on supplier (delivery-only) service:"); w(S.round(3).to_string(index=False))
    last = M.dropna(subset=["res_cents"]).sort_values(["year", "month"]).groupby("state").tail(1)
    w("\nLatest monthly residential price, state level (861M):"); w(last.to_string(index=False))
