#!/usr/bin/env python3
"""P-0632, second half: settle the ambiguous entry bars with Yahoo's 1-minute bars (kept about 29 days).

For each trade where `early` and `late` differ, look inside the 5 minute entry bar minute by minute: after the
fill, did a later minute touch the stop? A minute that both fills and touches the stop stays unknown.
Writes minute.json. Keyless, one request per stock and week needed.
"""
import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone

import numpy as np

sys.path.insert(0, "/Users/triton/PROTEUS/experiments/2026-12-30-P-0632")
import inplay as P  # noqa: E402  (re-runs the scoring, a few seconds, and leaves its rows)

HERE = os.path.dirname(os.path.abspath(__file__))
FIRST = (datetime.now(timezone.utc) - timedelta(days=28)).date().isoformat()
bars = {}
for f in sorted(os.listdir(P.BARS)):
    if f.endswith(".gz"):
        raw = [tuple(r) for r in json.loads(P.gzip.open(os.path.join(P.BARS, f), "rt").read())]
        bars[f.split(".")[0]] = raw

recent = [r for r in P.T if r["date"] >= FIRST]
amb = [r for r in recent if r["ambiguous"]]
need = sorted({(r["sym"], datetime.fromisoformat(r["date"]).isocalendar()[1]) for r in amb})
print(len(recent), "trades since", FIRST, "|", len(amb), "ambiguous |", len(need), "requests", flush=True)
minute, failed = {}, 0
for sym, wk in need:
    mon = datetime.fromisocalendar(2026, wk, 1).replace(tzinfo=timezone.utc)
    lo = max(mon, datetime.now(timezone.utc) - timedelta(days=29))
    try:
        r = P.scan.getj("https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=%d&period2=%d&interval=1m" % (
            sym, lo.timestamp(), (mon + timedelta(days=5)).timestamp()))["chart"]["result"][0]
        q = r["indicators"]["quote"][0]
        for i, ts in enumerate(r.get("timestamp") or []):
            if None not in (q["open"][i], q["high"][i], q["low"][i], q["close"][i]):
                minute[sym, ts] = (q["open"][i], q["high"][i], q["low"][i], q["close"][i])
    except Exception:
        failed += 1
    time.sleep(0.15)

count = {"stopped": 0, "survived": 0, "unknown": 0, "no_minutes": 0}
for r in recent:
    r["lo"] = r["hi"] = r["early"]
    if not r["ambiguous"]:
        continue
    r["lo"], r["hi"] = min(r["early"], r["late"]), max(r["early"], r["late"])
    raw = [b for b in bars[r["sym"]] if b[1] == r["date"]]
    side = 1 if raw[0][6] > raw[0][3] else -1
    lvl = raw[0][4] if side > 0 else raw[0][5]
    k = next(i for i in range(1, len(raw)) if (raw[i][4] >= lvl if side > 0 else raw[i][5] <= lvl))
    en = max(lvl, raw[k][3]) if side > 0 else min(lvl, raw[k][3])
    # the stop distance comes back from the scored row: early exits at the stop, so its R is -1 less commission
    R = 0.007 / (-1 - r["early"]) if r["early"] < -1 else None
    ms = [minute.get((r["sym"], raw[k][0] + 60 * m)) for m in range(5)]
    if R is None or all(m is None for m in ms):
        count["no_minutes"] += 1
        continue
    stop, filled, verdict = en - side * R, False, "survived"
    for m in ms:
        if m is None:
            continue
        o, h, l, c = m
        touch = (l <= stop) if side > 0 else (h >= stop)
        if not filled:
            if (h >= lvl) if side > 0 else (l <= lvl):
                filled = True
                if (c - stop) * side <= 0:
                    verdict = "stopped"
                    break
                if touch:
                    verdict = "unknown"
        elif touch:
            verdict = "stopped"
            break
    if not filled:
        verdict = "unknown"
    count[verdict] += 1
    if verdict == "stopped":
        r["lo"] = r["hi"] = r["early"]
    elif verdict == "survived":
        r["lo"] = r["hi"] = r["late"]

days = sorted({r["date"] for r in recent})
di = np.array([days.index(r["date"]) for r in recent])
draw = np.random.default_rng(6322).integers(len(days), size=(4000, len(days)))
res = {}
for name, m in (("quieter", [r["relvol"] < 1 for r in recent]), ("busier", [r["relvol"] >= 1 for r in recent]), ("top20", [r["top20"] for r in recent])):
    m = np.array(m)
    row = {"n": int(m.sum())}
    for col in ("early", "late", "lo", "hi"):
        v = np.array([r[col] for r in recent])
        s, n = np.bincount(di[m], v[m], len(days)), np.bincount(di[m], minlength=len(days))
        b = s[draw].sum(axis=1) / n[draw].sum(axis=1)
        row[col] = {"mean_R": round(float(v[m].mean()), 3), "ci95": [round(float(np.percentile(b, q)), 3) for q in (2.5, 97.5)]}
    res[name] = row
out = {"from": FIRST, "days": len(days), "trades": len(recent), "ambiguous": len(amb), "requests": len(need), "failed": failed,
       "resolved": count, "results": res}
json.dump(out, open(os.path.join(HERE, "minute.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
