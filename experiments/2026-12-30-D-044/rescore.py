"""D-044: E-025 (RSI(2) 5m, 20/80, stocks) on its registered forward week, 18, 21, 22, 23 and 28 Dec 2026.

Usage: /Users/triton/PROTEUS/.venv/bin/python3 rescore.py

The method of experiments/2026-12-12-D-038/rescore.py with the rule and dates changed and nothing else
(edges/scan/2026-12-17/FORWARD.md). Pass line: week total after 0.03% costs above zero AND mean above
the random-entry control mean. Writes results.json beside this file.
"""
import json
import os
import sys

sys.path.insert(0, "/Users/triton/PROTEUS/edges/scan")
import scan  # noqa: E402

RULE = "RSI(2) 5m, 20/80"
SESSIONS = {"2026-12-18", "2026-12-21", "2026-12-22", "2026-12-23", "2026-12-28"}
cost = scan.COST["stock"]
fn = next(f for kind, name, f in scan.RULES if kind == "stock" and name == RULE)
trades, kept = [], set()
for s in scan.STOCKS:
    for D in scan.prepare(scan.yahoo_5m(s), "stock"):
        if D["date"] not in SESSIONS:
            continue
        kept.add(D["date"])
        for e, side, j, en, ex in fn(D):
            hold = j - e + 1
            trades.append({"date": D["date"], "net": side * (ex / en - 1) - cost,
                           "pool": scan.control_pool(D, side, hold, cost)})
w = scan.score(trades, cost)
w["per_day"] = {d: round(sum(t["net"] for t in trades if t["date"] == d) * 100, 3) for d in sorted(SESSIONS)}
w["passes"] = bool(w["n"] and w["total_pct"] > 0 and w["mean_pct"] > w["control_mean_pct"])
out = {"rule": "E-025 " + RULE, "sessions_kept": sorted(kept), "result": w}
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
