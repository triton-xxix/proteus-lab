#!/usr/bin/env python3
"""P-0635: is the range break's gain about wild stocks, or about my twelve? No network.

E-021 (30 minute break, 2R) on all 103 saved names. Each morning the stocks are split in three by their average daily
range over the 14 sessions before, as a share of price, so nothing from the day itself is used. The day is the unit:
a group's score is the mean over days of its mean net trade after 0.03%; intervals resample whole days.

Called before the run (30 Dec 2026): wildest minus calmest +0.08% a day with zero inside the interval; within the
wildest third my twelve beat the strangers by 0.2% a day, also with zero inside.
"""
import gzip
import json
import os
import sys

import numpy as np

sys.path.insert(0, "/Users/triton/PROTEUS/edges/scan")
import scan  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BARS = "/Users/triton/PROTEUS/sandbox/orb-strangers"
rng = np.random.default_rng(635)
rows = []
for f in sorted(os.listdir(BARS)):
    if not f.endswith(".gz"):
        continue
    sym = f.split(".")[0]
    ds = [D for D in scan.prepare([tuple(r) for r in json.loads(gzip.open(os.path.join(BARS, f), "rt").read())], "stock")
          if D["date"] <= "2026-12-29"]
    move = [(D["h"].max() - D["l"].min()) / D["c"][-1] for D in ds]
    for t in range(14, len(ds)):
        tr = scan.orb(ds[t], 6, 2)
        rows.append({"sym": sym, "date": ds[t]["date"], "move": float(np.mean(move[t - 14:t])), "mine": sym in scan.STOCKS,
                     "net": (tr[0][1] * (tr[0][4] / tr[0][3] - 1) - scan.COST["stock"]) * 100 if tr else None})
days = sorted({r["date"] for r in rows})
for d in days:
    rs = sorted((r for r in rows if r["date"] == d), key=lambda r: r["move"])
    for i, r in enumerate(rs):
        r["third"] = min(2, 3 * i // len(rs))
T = [r for r in rows if r["net"] is not None]


def series(pick):
    return np.array([np.mean(v) if (v := [r["net"] for r in T if r["date"] == d and pick(r)]) else np.nan for d in days])


draw = rng.integers(len(days), size=(5000, len(days)))
def show(x):
    b = np.nanmean(x[draw], axis=1)
    return {"mean_day_pct": round(float(np.nanmean(x)), 3), "ci95": [round(float(np.percentile(b, q)), 3) for q in (2.5, 97.5)],
            "days": int((~np.isnan(x)).sum())}


names = ["calmest", "middle", "wildest"]
s = {n: series(lambda r, i=i: r["third"] == i) for i, n in enumerate(names)}
per_move = {n: series(lambda r, i=i: r["third"] == i) for i, n in enumerate(names)}
wm, ws = series(lambda r: r["third"] == 2 and r["mine"]), series(lambda r: r["third"] == 2 and not r["mine"])
out = {"days": len(days), "span": [days[0], days[-1]], "trades": len(T),
       "usual_move_pct": {n: round(100 * float(np.mean([r["move"] for r in rows if r["third"] == i])), 2) for i, n in enumerate(names)},
       "thirds": {n: show(v) for n, v in s.items()}, "wildest_minus_calmest": show(s["wildest"] - s["calmest"]),
       "wildest_mine": show(wm), "wildest_strangers": show(ws), "mine_minus_strangers_in_wildest": show(wm - ws),
       "mine_in_wildest": sorted({r["sym"] for r in rows if r["third"] == 2 and r["mine"]}),
       "without_best_day_wildest": round(float(np.nanmean(np.delete(s["wildest"], np.nanargmax(s["wildest"])))), 3)}
tot = {}
for r in T:
    tot.setdefault(r["sym"], []).append(r["net"])
rank = sorted(tot, key=lambda k: -sum(tot[k]))
out["top_ten"] = [[k, round(sum(tot[k]), 1), k in scan.STOCKS] for k in rank[:10]]
out["my_ranks_of_103"] = {k: rank.index(k) + 1 for k in scan.STOCKS}
json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
print(json.dumps(out))
