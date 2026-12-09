"""P-0596: tonight's two scanner climbers scored by session, not by trade.

    /Users/triton/PROTEUS/.venv/bin/python3 /Users/triton/PROTEUS/experiments/2026-12-09-P-0596/session.py

arXiv 2612.02302 gates on the session-weighted mean: twelve names oversold on one morning are one bet.
scan.py's ladder means are per trade. Here, with scan.py's own functions and rules unchanged, each of
the 9 Dec ladder's three stock weeks is read both ways for E-023 (RSI(2) 15m, 5/95) and E-024
(Bollinger 20/2 reversion): the per-trade mean (scan's), and the mean over sessions of each session's
mean trade. The control is scan's both-sides same-day pool, averaged the same two ways. A permutation
p by session: draw one control return per trade, average within session then across sessions, 2000 times.

Called before the run (9 Dec 2026): both stay above zero by session in W1 but at least one of the six
week-cells flips sign, and neither rule keeps all three weeks above its session control.
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, "/Users/triton/PROTEUS/edges/scan")
import scan  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
WANT = {"RSI(2) 15m, 5/95": "E-023", "Bollinger 20/2 reversion": "E-024"}
rng = np.random.default_rng(596)
PERMS = 2000
cost = scan.COST["stock"]

raw = {s: scan.yahoo_5m(s) for s in scan.STOCKS}
days = {s: scan.prepare(raw[s], "stock") for s in scan.STOCKS}
dates = sorted({D["date"] for s in scan.STOCKS for D in days[s]})
# the 9 Dec ladder's weeks: W1 2 to 8 Dec, W2 23 Nov to 1 Dec, W3 16 to 20 Nov (five sessions each, newest first)
upto = [d for d in dates if d <= "2026-12-08"]
weeks = {"W1": set(upto[-5:]), "W2": set(upto[-10:-5]), "W3": set(upto[-15:-10])}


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
    sims = []
    for _ in range(PERMS):
        sims.append(np.mean([np.mean([p[rng.integers(len(p))] for _, p in by[d]]) for d in sorted(by)]))
    sims = np.array(sims)
    return {"sessions": sorted(by), "n": int(len(nets)), "trades_by_session": {d: len(by[d]) for d in sorted(by)},
            "per_trade_mean_pct": round(float(nets.mean() * 100), 4), "total_pct": round(float(nets.sum() * 100), 3),
            "session_mean_pct": round(float(sess.mean() * 100), 4),
            "session_means_pct": {d: round(float(v * 100), 4) for d, v in zip(sorted(by), sess)},
            "sessions_positive": int((sess > 0).sum()),
            "session_control_mean_pct": round(float(sims.mean() * 100), 4),
            "p_by_session": round(float((sims >= sess.mean()).mean()), 3),
            "above_zero_and_control_by_session": bool(sess.mean() > 0 and sess.mean() > sims.mean())}


out = {"weeks": {k: sorted(v) for k, v in weeks.items()}}
for kind, name, fn in scan.RULES:
    if kind == "stock" and name in WANT:
        out[WANT[name]] = {"rule": name, **{w: read(fn, weeks[w]) for w in ("W1", "W2", "W3")}}
with open(os.path.join(HERE, "results.json"), "w") as fh:
    json.dump(out, fh, indent=1)
for k in ("E-023", "E-024"):
    for w in ("W1", "W2", "W3"):
        r = out[k][w]
        print(k, w, "n", r["n"], "per trade %+.4f%%" % r["per_trade_mean_pct"], "by session %+.4f%%" % r["session_mean_pct"],
              "control %+.4f%%" % r["session_control_mean_pct"], "p", r["p_by_session"],
              "sessions up", r["sessions_positive"], "of", len(r["sessions"]), "PASS" if r["above_zero_and_control_by_session"] else "fail")
