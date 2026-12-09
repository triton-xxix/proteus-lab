"""Companies House register age curve, Greater Manchester trades (the lead finder's 2 Dec file).

    python3 /Users/triton/PROTEUS/sandbox/ch_age.py OUTDIR

Local file only. Counts, never names: the output holds no firm. The bulk file lists live companies
(Active, proposal to strike off, liquidation, administration); dissolved ones are gone from it, so
this is an age profile of who is on the register now, not a survival curve.
"""
import json
import statistics
import sys
from datetime import date

SRC = "/Users/triton/PROTEUS/experiments/2026-11-23-lead-finder/ch-gm-2026-12-02.json"
ASOF = date(2026, 12, 2)
out_dir = sys.argv[1].rstrip("/")
rows = json.load(open(SRC))["rows"]


def born(r):
    d, m, y = r["incorporated"].split("/")
    return date(int(y), int(m), int(d))


def trouble(r):
    return r["status"] != "Active"


def profile(sel):
    ages = sorted((ASOF - born(r)).days / 365.25 for r in sel)
    n = len(ages)
    return {"firms": n, "median_age_years": round(statistics.median(ages), 2),
            "under_1_year": sum(1 for a in ages if a < 1), "under_2_years": sum(1 for a in ages if a < 2),
            "under_5_years": sum(1 for a in ages if a < 5), "over_10_years": sum(1 for a in ages if a >= 10),
            "share_under_2_years": round(sum(1 for a in ages if a < 2) / n, 3),
            "share_over_10_years": round(sum(1 for a in ages if a >= 10) / n, 3),
            "not_active": sum(1 for r in sel if trouble(r)),
            "share_not_active": round(sum(1 for r in sel if trouble(r)) / n, 3)}


good = [r for r in rows if r.get("incorporated")]
by_year = {}
for r in good:
    y = born(r).year
    b = by_year.setdefault(y, {"firms": 0, "not_active": 0, "strike_off": 0, "liquidation": 0})
    b["firms"] += 1
    if trouble(r):
        b["not_active"] += 1
    if "Strike" in r["status"]:
        b["strike_off"] += 1
    if r["status"] == "Liquidation":
        b["liquidation"] += 1
for y, b in by_year.items():
    b["share_not_active"] = round(b["not_active"] / b["firms"], 3)
out = {"asof": ASOF.isoformat(), "rows": len(rows), "with_birth_date": len(good),
       "all": profile(good),
       "plumbing_heating_43220": profile([r for r in good if "43220" in r["sic"]]),
       "electrical_43210": profile([r for r in good if "43210" in r["sic"]]),
       "active_only": profile([r for r in good if not trouble(r)]),
       "by_birth_year": {str(y): by_year[y] for y in sorted(by_year)},
       "born_2025_by_month": {}, "born_2026_by_month": {}}
for r in good:
    b = born(r)
    if b.year in (2025, 2026):
        k = "born_%d_by_month" % b.year
        out[k]["%02d" % b.month] = out[k].get("%02d" % b.month, 0) + 1
out["born_2025_by_month"] = dict(sorted(out["born_2025_by_month"].items()))
out["born_2026_by_month"] = dict(sorted(out["born_2026_by_month"].items()))
json.dump(out, open(out_dir + "/age.json", "w"), indent=1)
print(json.dumps({k: out[k] for k in ("with_birth_date", "all", "plumbing_heating_43220", "electrical_43210", "active_only")}, indent=1))
for y in sorted(by_year):
    if y >= 2012:
        b = by_year[y]
        print(y, b["firms"], "not active", b["not_active"], b["share_not_active"], "strike", b["strike_off"], "liq", b["liquidation"])
print("pre-2012:", sum(b["firms"] for y, b in by_year.items() if y < 2012))
print("2026 by month:", out["born_2026_by_month"])
