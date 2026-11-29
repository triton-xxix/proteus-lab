#!/usr/bin/env python3
"""P-0589 check: is the 2024 results file double-counted? For one month, distinct test_id against
rows, the test_date range, and NT class-4 rows per distinct vehicle."""
import csv
import io
import json
import sys
import zipfile

z = zipfile.ZipFile(sys.argv[1])
name = [m.filename for m in z.infolist() if m.filename.endswith("test_result_202403.csv") and "__MACOSX" not in m.filename][0]
ids, veh_nt4 = set(), set()
rows = nt4 = 0
dmin, dmax = "9999", "0000"
csv.field_size_limit(10**9)
with z.open(name) as f:
    it = csv.reader(io.TextIOWrapper(f, encoding="utf-8", errors="replace", newline=""), quoting=csv.QUOTE_NONE)
    next(it)
    for r in it:
        rows += 1
        ids.add(r[0])
        d = r[2][:10]
        dmin, dmax = min(dmin, d), max(dmax, d)
        if r[4] == "NT" and r[3] == "4":
            nt4 += 1
            veh_nt4.add(r[1])
out = {"file": name, "rows": rows, "distinct_test_id": len(ids), "date_min": dmin, "date_max": dmax,
       "nt_class4_rows": nt4, "nt_class4_distinct_vehicles": len(veh_nt4)}
json.dump(out, open("/Users/triton/PROTEUS/experiments/2026-11-29-P-0589/dupes-202403.json", "w"), indent=1)
print(out)
