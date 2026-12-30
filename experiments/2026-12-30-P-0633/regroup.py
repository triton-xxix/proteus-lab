#!/usr/bin/env python3
"""P-0633: scan.py's 36 stock rules, scanner p against day-grouped p, on the saved bars. No network."""
import gzip
import json
import os
import sys

import numpy as np

sys.path.insert(0, "/Users/triton/PROTEUS/edges/scan")
import scan  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BARS = "/Users/triton/PROTEUS/sandbox/orb-strangers"
DRAWS = 2000
rng = np.random.default_rng(633)
COST = scan.COST["stock"]

days = {}
for s in scan.STOCKS:
    raw = json.loads(gzip.open(os.path.join(BARS, s + ".json.gz"), "rt").read())
    days[s] = [D for D in scan.prepare([tuple(r) for r in raw], "stock") if D["date"] <= "2026-12-29"]
blocks = scan.blocks({D["date"] for s in days for D in days[s]}, 5)
where = {d: i for i, b in enumerate(blocks) for d in b}
dates = sorted(where)
U, S = rng.random((len(dates), DRAWS)), rng.choice([-1.0, 1.0], (len(dates), DRAWS))

rows = []
for kind, name, fn in scan.RULES:
    if kind != "stock":
        continue
    n, net = np.zeros(len(blocks)), np.zeros(len(blocks))
    loose, group = np.zeros((len(blocks), DRAWS)), np.zeros((len(blocks), DRAWS))
    for s in days:
        for D in days[s]:
            b = where.get(D["date"])
            if b is None:
                continue
            k = dates.index(D["date"])
            for e, side, j, en, ex in fn(D):
                hold = j - e + 1
                st = np.arange(0, D["n"] - hold + 1)
                m = D["c"][st + hold - 1] / D["o"][st] - 1
                n[b] += 1
                net[b] += side * (ex / en - 1) - COST
                loose[b] += rng.choice([-1.0, 1.0], DRAWS) * m[rng.integers(len(m), size=DRAWS)] - COST
                group[b] += S[k] * side * m[(U[k] * len(m)).astype(int)] - COST
    for w in range(len(blocks) - 2):
        q = slice(w, w + 3)
        if n[q].sum() < 10:
            continue
        rows.append({"rule": name, "weeks_back": w, "n": int(n[q].sum()), "total_pct": round(float(net[q].sum() * 100), 2),
                     "climbed": bool((net[q] > 0).all()), "p_scanner": float((loose[q].sum(axis=0) >= net[q].sum()).mean()),
                     "p_day": float((group[q].sum(axis=0) >= net[q].sum()).mean())})

a, g = np.array([r["p_scanner"] for r in rows]), np.array([r["p_day"] for r in rows])
cl = np.array([r["climbed"] for r in rows])
strong = cl & (a < 0.10)
out = {"rules": len({r["rule"] for r in rows}), "windows": len(rows), "blocks": len(blocks),
       "scanner_under_0.10": int((a < 0.10).sum()), "day_under_0.10": int((g < 0.10).sum()), "both": int(((a < 0.10) & (g < 0.10)).sum()),
       "scanner_over_0.90": int((a > 0.90).sum()), "day_over_0.90": int((g > 0.90).sum()),
       "climbed_all_three": int(cl.sum()), "climbed_and_scanner_p": int(strong.sum()), "of_those_day_p": int((strong & (g < 0.10)).sum()),
       "climbers": sorted([r for r in rows if r["climbed"]], key=lambda r: r["p_day"])}
json.dump({**out, "all": rows}, open(os.path.join(HERE, "results.json"), "w"), indent=1)
for k, v in out.items():
    if k != "climbers":
        print(k, v)
for r in out["climbers"]:
    print("%-45s back %d  n %3d  %+7.2f%%  scanner p %.3f  day p %.3f" % (r["rule"], r["weeks_back"], r["n"], r["total_pct"], r["p_scanner"], r["p_day"]))
