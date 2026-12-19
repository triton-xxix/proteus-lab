"""P-0615: E-021 (ORB 30m, target 2R) on every five-session week Yahoo's 5m bars still hold, scored by session.

P-0610's method (scan.py unchanged; session mean of each session's mean trade; control drawn per trade from scan's
same-day pool, 1000 draws). Weeks are non-overlapping blocks of five sessions counted back from the newest; an odd
remainder at the oldest end is dropped. A week "passes" when its session mean is above zero and above its control,
the forward-week line. "Holds without its best day" = the mean of the other four sessions is above zero.
In-sample warning: E-021 was admitted on 12 Nov to 4 Dec and passed 7 to 18 Dec, so those weeks are not a test.

Called before the run (20 Dec 2026, the 19 Dec nightly): about 60% of weeks pass, about 35% hold without their best day.

    /Users/triton/PROTEUS/.venv/bin/python3 /Users/triton/PROTEUS/experiments/2026-12-19-P-0615/weeks.py
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, "/Users/triton/PROTEUS/edges/scan")
import scan  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(615)
cost = scan.COST["stock"]
fn = next(f for kind, name, f in scan.RULES if kind == "stock" and name == "ORB 30m, target 2R")

raw = {s: scan.yahoo_5m(s) for s in scan.STOCKS}
days = {s: scan.prepare(raw[s], "stock") for s in scan.STOCKS}
dates = sorted({D["date"] for s in scan.STOCKS for D in days[s]})
blocks = []
d = list(dates)
while len(d) >= 5:
    blocks.append(d[-5:])
    d = d[:-5]
blocks.reverse()

rows = []
for wk in blocks:
    by = {}
    for s in scan.STOCKS:
        for D in days[s]:
            if D["date"] in wk:
                for e, side, j, en, ex in fn(D):
                    by.setdefault(D["date"], []).append((side * (ex / en - 1) - cost,
                                                         scan.control_pool(D, side, j - e + 1, cost)))
    if not by:
        rows.append({"week": [wk[0], wk[-1]], "n": 0})
        continue
    sess = np.array([np.mean([t[0] for t in by[x]]) for x in sorted(by)])
    sims = np.array([np.mean([np.mean([p[rng.integers(len(p))] for _, p in by[x]]) for x in sorted(by)])
                     for _ in range(1000)])
    without = (sess.sum() - sess.max()) / (len(sess) - 1) if len(sess) > 1 else None
    rows.append({"week": [wk[0], wk[-1]], "n": int(sum(len(v) for v in by.values())), "sessions": len(sess),
                 "session_mean_pct": round(float(sess.mean() * 100), 4),
                 "control_pct": round(float(sims.mean() * 100), 4),
                 "pass": bool(sess.mean() > 0 and sess.mean() > sims.mean()),
                 "sessions_up": int((sess > 0).sum()),
                 "without_best_pct": round(float(without * 100), 4) if without is not None else None,
                 "holds_without_best": bool(without is not None and without > 0),
                 "in_sample": wk[-1] >= "2026-11-12"})
scored = [r for r in rows if r.get("sessions")]
oos = [r for r in scored if not r["in_sample"]]
out = {"weeks": len(scored), "pass": sum(r["pass"] for r in scored),
       "holds_without_best": sum(r["holds_without_best"] for r in scored),
       "before_admission_window": {"weeks": len(oos), "pass": sum(r["pass"] for r in oos),
                                   "holds_without_best": sum(r["holds_without_best"] for r in oos)},
       "rows": rows}
with open(os.path.join(HERE, "results.json"), "w") as fh:
    json.dump(out, fh, indent=1)
print(json.dumps({k: v for k, v in out.items() if k != "rows"}))
for r in rows:
    print(r)
