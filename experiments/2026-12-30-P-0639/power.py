#!/usr/bin/env python3
"""P-0639: how often would a real edge pass the edge desk's forward week, and how long is a fair test? No network.

The desk passes a rule if its week total after costs is above zero and its mean beats the control, whose mean is minus
the cost; the first is the stricter, so a pass is five days that add up to more than nothing. The daily swings are the
real ones: the 55 daily means of E-021 and E-022 on my twelve stocks (experiments/2026-12-30-orb-strangers), with their own
average taken off and a known edge put back. Days are drawn singly, so runs of similar days are not kept.

Called before the run (30 Dec 2026): a true 0.1% a day passes one week in about 63% of tries and three running in about
25%; no edge passes three running in about 12%; telling 0.1% from nothing with 80% power takes over a year of days.
"""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
R = json.load(open("/Users/triton/PROTEUS/experiments/2026-12-30-orb-strangers/results.json"))["rules"]
rng = np.random.default_rng(639)
N = 40000
out = {}
for rule, r in R.items():
    d = np.array(list(r["twelve_daily_pct"].values()))
    d = d - d.mean()
    row = {"daily_sd_pct": round(float(d.std(ddof=1)), 3), "edges": {}}
    for edge in (0.0, 0.05, 0.1, 0.2, 0.3):
        w = (d[rng.integers(len(d), size=(N, 15))] + edge).reshape(N, 3, 5).sum(axis=2) > 0
        row["edges"][edge] = {"one_week": round(float(w[:, 0].mean()), 3), "three_running": round(float(w.all(axis=1).mean()), 3)}
        if edge:
            # days for a one-sided 5% test to catch it four times in five, from the usual normal formula, then checked by drawing
            n = int(np.ceil(((1.6449 + 0.8416) * d.std(ddof=1) / edge) ** 2))
            m = np.array([(d[rng.integers(len(d), size=n)] + edge).mean() for _ in range(3000)])
            row["edges"][edge].update(days_needed=n, months=round(n / 21, 1),
                                      power_checked=round(float((m > 1.6449 * d.std(ddof=1) / np.sqrt(n)).mean()), 2))
    # of rules that pass three running, how many are real, if one rule in ten sent forward has a true 0.1%?
    a, b = row["edges"][0.1]["three_running"] * 0.1, row["edges"][0.0]["three_running"] * 0.9
    row["share_real_after_three_passes_if_1_in_10"] = round(a / (a + b), 3)
    out[rule] = row
json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
