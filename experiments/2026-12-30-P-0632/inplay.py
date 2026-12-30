#!/usr/bin/env python3
"""P-0632: the 5 minute range break with the paper's relative volume filter. Rules in README.md. No network."""
import gzip
import json
import os
import sys

import numpy as np

sys.path.insert(0, "/Users/triton/PROTEUS/edges/scan")
import scan  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BARS = "/Users/triton/PROTEUS/sandbox/orb-strangers"
LAST = "2026-12-29"
rng = np.random.default_rng(632)


def trade(D, atr, late):
    """Returns (side, entry, exit) or None."""
    o, h, l, c = D["o"], D["h"], D["l"], D["c"]
    side = 1 if c[0] > o[0] else -1 if c[0] < o[0] else 0
    if not side:
        return None
    lvl = h[0] if side > 0 else l[0]
    for i in range(1, D["n"]):
        if (h[i] >= lvl) if side > 0 else (l[i] <= lvl):
            en = max(lvl, o[i]) if side > 0 else min(lvl, o[i])
            stop = en - side * 0.1 * atr
            worst = l[i] if side > 0 else h[i]
            if (c[i] - stop) * side <= 0 or (not late and (worst - stop) * side <= 0):
                return side, en, stop
            for j in range(i + 1, D["n"]):
                worst = l[j] if side > 0 else h[j]
                if (worst - stop) * side <= 0:
                    return side, en, (min(o[j], stop) if side > 0 else max(o[j], stop))
            return side, en, c[-1]
    return None


rows = []
for f in sorted(os.listdir(BARS)):
    if not f.endswith(".gz"):
        continue
    sym = f.split(".")[0]
    raw = [tuple(r) for r in json.loads(gzip.open(os.path.join(BARS, f), "rt").read())]
    ds = [D for D in scan.prepare(raw, "stock") if D["date"] <= LAST]
    for t in range(14, len(ds)):
        D, prev = ds[t], ds[t - 14:t]
        tr = [max(p["h"].max(), p["prev_close"]) - min(p["l"].min(), p["prev_close"]) for p in prev]
        atr, vol = float(np.mean(tr)), float(np.mean([p["v"].sum() for p in prev]))
        base = float(np.mean([p["v"][0] for p in prev]))
        if D["o"][0] <= 5 or vol < 1e6 or atr <= 0.5 or base <= 0:
            continue
        early, late = trade(D, atr, False), trade(D, atr, True)
        row = {"sym": sym, "date": D["date"], "relvol": float(D["v"][0] / base), "traded": early is not None}
        if early:
            R = 0.1 * atr
            for name, (side, en, ex) in (("early", early), ("late", late)):
                gross = side * (ex - en)
                row[name] = (gross - 0.007) / R
                row[name + "_desk"] = (gross - 0.0003 * en) / R
            row["ambiguous"] = early[2] != late[2]
        rows.append(row)

by_day = {}
for r in rows:
    by_day.setdefault(r["date"], []).append(r)
for d, rs in by_day.items():
    ok = sorted((r for r in rs if r["relvol"] >= 1), key=lambda r: -r["relvol"])[:20]
    for r in rs:
        r["top20"] = False
    for r in ok:
        r["top20"] = True
days = sorted(by_day)
T = [r for r in rows if r["traded"]]
di = np.array([days.index(r["date"]) for r in T])
masks = {"quieter": np.array([r["relvol"] < 1 for r in T]), "busier": np.array([r["relvol"] >= 1 for r in T]),
         "top20": np.array([r["top20"] for r in T]), "over_3x": np.array([r["relvol"] >= 3 for r in T])}
draw = rng.integers(len(days), size=(4000, len(days)))


def boot(val, m):
    s = np.bincount(di[m], val[m], len(days))
    n = np.bincount(di[m], minlength=len(days))
    return s[draw].sum(axis=1) / np.maximum(n[draw].sum(axis=1), 1)


ci = lambda b: [round(float(np.percentile(b, q)), 3) for q in (2.5, 97.5)]
out = {"stock_days": len(rows), "trades": len(T), "days": len(days), "span": [days[0], days[-1]],
       "ambiguous_share": round(float(np.mean([r["ambiguous"] for r in T])), 3), "results": {}}
for col in ("early", "late", "early_desk", "late_desk"):
    v = np.array([r[col] for r in T])
    b = {k: boot(v, m) for k, m in masks.items()}
    out["results"][col] = {k: {"n": int(m.sum()), "mean_R": round(float(v[m].mean()), 3), "ci95": ci(b[k]),
                               "win_pct": round(float((v[m] > 0).mean() * 100), 1)} for k, m in masks.items() if m.any()}
    out["results"][col]["busier_minus_quieter"] = {
        "R": round(float(v[masks["busier"]].mean() - v[masks["quieter"]].mean()), 3), "ci95": ci(b["busier"] - b["quieter"])}
json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
