"""H17 (version 3.0): ACS 1-year 2024 person microdata for the 18 states holding Greater
Cincinnati and its P1 peers, kept to civilian employed people aged 16+ and the columns the
"who is exposed" test needs. Full state files are never stored.

Output: raw/acs/pums3_2024_<st>.csv.gz ; raw/acs/_pums3_manifest.csv
"""
import csv, datetime, gzip, hashlib, io, os, sys, time, zipfile
from concurrent.futures import ThreadPoolExecutor
import requests

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "raw", "acs")
URL = "https://www2.census.gov/programs-surveys/acs/data/pums/2024/1-Year/csv_p{st}.zip"
STATES = "oh ky in ga tx md nc sc co mi mo ks wi mn tn pa il fl".split()
COLS = ["PUMA", "AGEP", "ESR", "SOCP", "SEX", "RAC1P", "HISP", "SCHL", "WAGP", "PWGTP"] + [f"PWGTP{i}" for i in range(1, 81)]


def fetch(st):
    out = os.path.join(OUT, f"pums3_2024_{st}.csv.gz")
    if os.path.exists(out) and os.path.getsize(out) > 10000:
        return [st, "cached", "", 0]
    err = ""
    for k in range(4):
        try:
            r = requests.get(URL.format(st=st), timeout=900); r.raise_for_status()
            z = zipfile.ZipFile(io.BytesIO(r.content))
            name = [n for n in z.namelist() if n.lower().endswith(".csv")][0]
            n = 0
            with z.open(name) as f, gzip.open(out, "wt", newline="", encoding="utf-8") as g:
                rd = csv.reader(io.TextIOWrapper(f, encoding="utf-8"))
                head = [h.upper() for h in next(rd)]; ix = {h: i for i, h in enumerate(head)}
                stc = "STATE" if "STATE" in ix else "ST"
                w = csv.writer(g); w.writerow(["ST"] + COLS)
                for row in rd:
                    try:
                        if int(row[ix["AGEP"]]) >= 16 and row[ix["ESR"]] in ("1", "2"):
                            w.writerow([row[ix[stc]]] + [row[ix[c]] for c in COLS]); n += 1
                    except ValueError:
                        pass
            return [st, len(r.content), hashlib.sha256(r.content).hexdigest(), n]
        except Exception as e:
            err = repr(e); time.sleep(15 * (k + 1))
    return [st, -1, "FAILED " + err, 0]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    man = os.path.join(OUT, "_pums3_manifest.csv"); new = not os.path.exists(man)
    with ThreadPoolExecutor(3) as ex:
        for res in ex.map(fetch, sys.argv[1:] or STATES):
            with open(man, "a", newline="") as f:
                w = csv.writer(f)
                if new:
                    w.writerow(["state", "bytes", "sha256", "rows_kept", "downloaded"]); new = False
                w.writerow(res + [datetime.date.today().isoformat()])
            print(res[0], res[1], res[3], flush=True)
