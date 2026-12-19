"""P-0610: E-021 and E-022's forward weeks scored by session, not by trade.

    /Users/triton/PROTEUS/.venv/bin/python3 /Users/triton/PROTEUS/experiments/2026-12-19-P-0610/session.py

P-0596's method unchanged (scan.py's own functions and rules; session mean of each session's mean trade; the
control is scan's both-sides same-day pool, drawn per trade 2000 times and averaged the same way). Weeks:
F1 7 to 11 Dec (already read by P-0605: E-021 +0.333% a session, up on 2 of 5; kept here as a check) and
F2 14 to 18 Dec (D-043's week, read by trade tonight: E-021 +28.03% on 55, E-022 +18.17% on 59).

Called before the run (19 Dec 2026 23:58): both pass F2 by session (above zero and above the session control),
E-021 up on 4 of 5 sessions, E-022 on 3 of 5. F1 reproduces P-0605 to 0.01%.
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, "/Users/triton/PROTEUS/edges/scan")
import scan  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
WANT = {"ORB 30m, target 2R": "E-021", "ORB 15m, target 2R": "E-022"}
rng = np.random.default_rng(610)
PERMS = 2000
cost = scan.COST["stock"]
WEEKS = {"F1": {"2026-12-07", "2026-12-08", "2026-12-09", "2026-12-10", "2026-12-11"},
         "F2": {"2026-12-14", "2026-12-15", "2026-12-16", "2026-12-17", "2026-12-18"}}

raw = {s: scan.yahoo_5m(s) for s in scan.STOCKS}
days = {s: scan.prepare(raw[s], "stock") for s in scan.STOCKS}


def read(fn, wk):
    by = {}
    for s in scan.STOCKS:
        for D in days[s]:
            if D["date"] not in wk:
                continue
            for e, side, j, en, ex in fn(D):
                hold = j - e + 1
                by.setdefault(D["date"], []).append((side * (ex / en - 1) - cost, scan.control_pool(D, side, hold, cost)))
    if not by:
        return {"n": 0}
    nets = np.array([t[0] for d in by for t in by[d]])
    sess = np.array([np.mean([t[0] for t in by[d]]) for d in sorted(by)])
    sims = np.array([np.mean([np.mean([p[rng.integers(len(p))] for _, p in by[d]]) for d in sorted(by)])
                     for _ in range(PERMS)])
    top = float(sess.max() * 100)
    return {"sessions": sorted(by), "n": int(len(nets)), "trades_by_session": {d: len(by[d]) for d in sorted(by)},
            "per_trade_mean_pct": round(float(nets.mean() * 100), 4), "total_pct": round(float(nets.sum() * 100), 3),
            "session_mean_pct": round(float(sess.mean() * 100), 4),
            "session_means_pct": {d: round(float(v * 100), 4) for d, v in zip(sorted(by), sess)},
            "sessions_positive": int((sess > 0).sum()),
            "session_mean_without_best_pct": round(float((sess.sum() - sess.max()) / (len(sess) - 1) * 100), 4)
            if len(sess) > 1 else None,
            "best_session_pct": round(top, 4),
            "session_control_mean_pct": round(float(sims.mean() * 100), 4),
            "p_by_session": round(float((sims >= sess.mean()).mean()), 3),
            "above_zero_and_control_by_session": bool(sess.mean() > 0 and sess.mean() > sims.mean())}


out = {"weeks": {k: sorted(v) for k, v in WEEKS.items()}}
for kind, name, fn in scan.RULES:
    if kind == "stock" and name in WANT:
        out[WANT[name]] = {"rule": name, **{w: read(fn, WEEKS[w]) for w in WEEKS}}
with open(os.path.join(HERE, "results.json"), "w") as fh:
    json.dump(out, fh, indent=1)
for k in ("E-021", "E-022"):
    for w in WEEKS:
        r = out[k][w]
        print(k, w, "n", r["n"], "total %+.2f%%" % r["total_pct"], "per trade %+.4f%%" % r["per_trade_mean_pct"],
              "by session %+.4f%%" % r["session_mean_pct"], "control %+.4f%%" % r["session_control_mean_pct"],
              "p", r["p_by_session"], "up", r["sessions_positive"], "of", len(r["sessions"]),
              "without best %+.4f%%" % r["session_mean_without_best_pct"],
              "PASS" if r["above_zero_and_control_by_session"] else "fail")
        print("   ", r["session_means_pct"])
