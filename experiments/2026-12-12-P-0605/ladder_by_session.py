"""P-0605: the 12 Dec ladder's 36 stock rules, rungs counted per trade (scan.py's way) and by session.

    /Users/triton/PROTEUS/.venv/bin/python3 /Users/triton/PROTEUS/experiments/2026-12-12-P-0605/ladder_by_session.py

Called before the run (12 Dec 2026): of tonight's 5 stock climbers (ORB 15m 2R and close, ORB 30m 1R, 2R and
close; Bollinger 20/2 is the sixth), at least 4 keep three rungs by session, and no rule with fewer than three
rungs per trade gains them by session.

scan.py's rung: a week counts if its per-trade total after costs is above zero, from W1 down until the first miss.
By session: a week counts if the mean over sessions of each session's mean trade is above zero. Beside it, the
session control (scan's same-day pool, averaged per trade then per session) and whether the session mean beats it.
scan.py's functions, rules and weeks (scan.blocks, newest five sessions first) unchanged. Stocks only.
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, "/Users/triton/PROTEUS/edges/scan")
import scan  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
cost = scan.COST["stock"]
days = {s: scan.prepare(scan.yahoo_5m(s), "stock") for s in scan.STOCKS}
bl = scan.blocks({D["date"] for s in scan.STOCKS for D in days[s]}, 5)[:3]


def week(fn, wk):
    by = {}
    for s in scan.STOCKS:
        for D in days[s]:
            if D["date"] not in wk:
                continue
            for e, side, j, en, ex in fn(D):
                hold = j - e + 1
                pool = scan.control_pool(D, side, hold, cost)
                by.setdefault(D["date"], []).append((side * (ex / en - 1) - cost, float(np.mean(pool)) if len(pool) else 0.0))
    if not by:
        return {"n": 0, "total_pct": 0, "session_mean_pct": 0, "session_ctrl_pct": 0, "sessions": 0, "sessions_up": 0}
    nets = [t[0] for d in by for t in by[d]]
    sm = [np.mean([t[0] for t in by[d]]) for d in sorted(by)]
    sc = [np.mean([t[1] for t in by[d]]) for d in sorted(by)]
    return {"n": len(nets), "total_pct": round(sum(nets) * 100, 3), "session_mean_pct": round(float(np.mean(sm)) * 100, 4),
            "session_ctrl_pct": round(float(np.mean(sc)) * 100, 4), "sessions": len(by), "sessions_up": int(sum(1 for x in sm if x > 0))}


def rungs(ws, key):
    r = 0
    for w in ws:
        if w["n"] and w[key] > 0:
            r += 1
        else:
            break
    return r


out = {"weeks": [sorted(b) for b in bl], "rules": []}
for kind, name, fn in scan.RULES:
    if kind != "stock":
        continue
    ws = [week(fn, b) for b in bl]
    rt, rs = rungs(ws, "total_pct"), rungs(ws, "session_mean_pct")
    above = sum(1 for w in ws if w["n"] and w["session_mean_pct"] > 0 and w["session_mean_pct"] > w["session_ctrl_pct"])
    out["rules"].append({"rule": name, "rungs_per_trade": rt, "rungs_by_session": rs, "weeks_above_zero_and_ctrl_by_session": above, "weeks": ws})
    print("%-46s per trade %d  by session %d  above ctrl %d  W1 sess %s/%s" % (name, rt, rs, above, ws[0]["sessions_up"], ws[0]["sessions"]))
lost = [r["rule"] for r in out["rules"] if r["rungs_per_trade"] == 3 and r["rungs_by_session"] < 3]
gained = [r["rule"] for r in out["rules"] if r["rungs_per_trade"] < 3 and r["rungs_by_session"] == 3]
out["summary"] = {"climbers_per_trade": sum(1 for r in out["rules"] if r["rungs_per_trade"] == 3),
                  "climbers_by_session": sum(1 for r in out["rules"] if r["rungs_by_session"] == 3),
                  "lost_by_session": lost, "gained_by_session": gained,
                  "three_weeks_above_ctrl_by_session": [r["rule"] for r in out["rules"] if r["weeks_above_zero_and_ctrl_by_session"] == 3]}
print(json.dumps(out["summary"], indent=1))
with open(os.path.join(HERE, "results.json"), "w") as fh:
    json.dump(out, fh, indent=1)
