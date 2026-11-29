#!/usr/bin/env python3
"""P-0589 (harvest H-0794): lemonindex says "we checked 31.5 million tests from 2024; 72.7% of cars
passed first time". Re-count from DVSA's open 2024 results file (1.53 GB zip, data.gov.uk), streamed.

Called shot before the count: about 72% first-time pass if counted on normal tests of cars, but
31.5 million only matches if retests are included.

Counts by test_type and test_result, and for class 4 (cars) normal tests (NT): P alone, and P plus
PRS (passed after rectification at the station). Writes counts.json beside this file.
"""
import collections
import csv
import io
import json
import sys
import zipfile

ZIP = sys.argv[1]
OUT = "/Users/triton/PROTEUS/experiments/2026-11-29-P-0589/counts.json"
z = zipfile.ZipFile(ZIP)
members = [m for m in z.infolist() if not m.is_dir() and "__MACOSX" not in m.filename and m.filename.endswith(".csv")]
by_type_result = collections.Counter()
by_class_nt = collections.Counter()
header = None
rows = 0
raw_rows = [0]
for m in members:
    with z.open(m) as f:
        text = io.TextIOWrapper(f, encoding="utf-8", errors="replace", newline="")
        sample = text.readline()
        delim = "|" if sample.count("|") > sample.count(",") else ","
        cols = [c.strip().lower() for c in sample.strip().split(delim)]
        header = cols
        print(m.filename, "delimiter", repr(delim), cols, flush=True)
        csv.field_size_limit(10**9)
        it = csv.reader(text, delimiter=delim, quoting=csv.QUOTE_NONE)  # a stray quote swallowed rows on the first try
        ti, ri, ci = cols.index("test_type"), cols.index("test_result"), cols.index("test_class_id")
        seen = set()  # dupes-202403.json: 6.51M rows, 4.05M distinct test_id, header repeated inside
        for r in it:
            if len(r) <= max(ti, ri, ci) or r[0] == "test_id":
                continue
            raw_rows[0] += 1
            tid = int(r[0]) if r[0].isdigit() else r[0]
            if tid in seen:
                continue
            seen.add(tid)
            rows += 1
            by_type_result[(r[ti], r[ri])] += 1
            if r[ti] == "NT":
                by_class_nt[(r[ci], r[ri])] += 1
nt4 = {res: n for (cl, res), n in by_class_nt.items() if cl == "4"}
nt4_total = sum(nt4.values())
nt_all = sum(n for (t, _), n in by_type_result.items() if t == "NT")
out = {
    "members": [m.filename for m in members], "header": header, "raw_rows": raw_rows[0], "rows_distinct_test_id_per_month": rows,
    "nt_all": nt_all, "class4_nt_total": nt4_total, "class4_nt_by_result": nt4,
    "class4_nt_pass_P": round(nt4.get("P", 0) / nt4_total, 4) if nt4_total else None,
    "class4_nt_pass_P_or_PRS": round((nt4.get("P", 0) + nt4.get("PRS", 0)) / nt4_total, 4) if nt4_total else None,
    "by_type_result": {f"{t}|{r}": n for (t, r), n in sorted(by_type_result.items())},
    "claim": {"tests": 31_500_000, "first_time_pass": 0.727},
}
json.dump(out, open(OUT, "w"), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != "by_type_result"}, indent=1))
