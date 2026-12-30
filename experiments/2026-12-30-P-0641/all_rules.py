#!/usr/bin/env python3
"""P-0641: scan.py's 36 stock rules on the 91 strangers and on my twelve, all 55 days, counted by day. No network.

Score: mean net trade after 0.03%. Control: one entry time and one coin flip a day shared by every stock that day (as D-047),
the same draws for every rule, so the best of 36 can also be judged against the best of 36 by luck.

Called before the run (30 Dec 2026): 3 of 36 under p 0.10 on the strangers, none beats the best-of-36 line, and at most
one rule is under 0.10 on both sets.
"""
import gzip
import json
import os
import sys
from multiprocessing import Pool

import numpy as np

sys.path.insert(0, "/Users/triton/PROTEUS/edges/scan")
import scan  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BARS = "/Users/triton/PROTEUS/sandbox/orb-strangers"
DRAWS = 1000
COST = scan.COST["stock"]
RULES = [(n, f) for k, n, f in scan.RULES if k == "stock"]
DATES = json.load(open("/Users/triton/PROTEUS/experiments/2026-12-30-orb-strangers/results.json"))["sessions"]
g = np.random.default_rng(641)
U, S = g.random((len(DATES), DRAWS)), g.choice([-1.0, 1.0], (len(DATES), DRAWS))


def one(sym):
    raw = json.loads(gzip.open("%s/%s.json.gz" % (BARS, sym), "rt").read())
    n, net, sim = np.zeros(len(RULES)), np.zeros(len(RULES)), np.zeros((len(RULES), DRAWS))
    for D in scan.prepare([tuple(r) for r in raw], "stock"):
        if D["date"] not in DATES:
            continue
        k = DATES.index(D["date"])
        for i, (_, fn) in enumerate(RULES):
            for e, side, j, en, ex in fn(D):
                st = np.arange(0, D["n"] - (j - e + 1) + 1)
                m = D["c"][st + j - e] / D["o"][st] - 1
                n[i] += 1
                net[i] += side * (ex / en - 1) - COST
                sim[i] += S[k] * side * m[(U[k] * len(m)).astype(int)] - COST
    return sym, n, net, sim


if __name__ == "__main__":
    syms = sorted(f.split(".")[0] for f in os.listdir(BARS) if f.endswith(".gz"))
    with Pool(4) as pool:
        got = pool.map(one, syms, chunksize=4)
    res = {}
    for label, pick in (("strangers", lambda s: s not in scan.STOCKS), ("twelve", lambda s: s in scan.STOCKS)):
        n, net = sum(x[1] for x in got if pick(x[0])), sum(x[2] for x in got if pick(x[0]))
        sim = sum(x[3] for x in got if pick(x[0])) / n[:, None]
        mean = net / n
        z, zs = (mean - sim.mean(1)) / sim.std(1), (sim - sim.mean(1)[:, None]) / sim.std(1)[:, None]
        res[label] = {"p": (sim >= mean[:, None]).mean(1), "mean": mean, "n": n, "best_z": float(z.max()), "best": RULES[int(z.argmax())][0],
                      "best_of_36_p": float((zs.max(0) >= z.max()).mean())}
    a, b = res["strangers"], res["twelve"]
    table = sorted(({"rule": r[0], "strangers_n": int(a["n"][i]), "strangers_mean_pct": round(a["mean"][i] * 100, 4), "strangers_p": round(float(a["p"][i]), 3),
                     "twelve_mean_pct": round(b["mean"][i] * 100, 4), "twelve_p": round(float(b["p"][i]), 3)} for i, r in enumerate(RULES)), key=lambda t: t["strangers_p"])
    out = {"rules": len(RULES), "strangers_under_0.10": int((a["p"] < .1).sum()), "twelve_under_0.10": int((b["p"] < .1).sum()),
           "both_under_0.10": [r[0] for i, r in enumerate(RULES) if a["p"][i] < .1 and b["p"][i] < .1],
           "strangers_above_zero_after_costs": int((a["mean"] > 0).sum()), "twelve_above_zero_after_costs": int((b["mean"] > 0).sum()),
           "strangers_best": [a["best"], round(a["best_of_36_p"], 3)], "twelve_best": [b["best"], round(b["best_of_36_p"], 3)],
           "rank_agreement": round(float(np.corrcoef(np.argsort(np.argsort(a["p"])), np.argsort(np.argsort(b["p"])))[0, 1]), 2), "table": table}
    json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
    print({k: v for k, v in out.items() if k != "table"})
    for t in table[:10] + table[-3:]:
        print(t)
