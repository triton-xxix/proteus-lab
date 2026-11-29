#!/usr/bin/env python3
"""P-0587, board spec L-2722#2: does a holder-concentration rug check flag rugs ahead of time?

Bubblemaps' product is wallet clusters (linked holders), which needs its app; not keyless. The
nearest proxy the frozen Grinder data holds is rugcheck's top10_pct (share of supply in the ten
largest holders) and holders, recorded in grinder/SNAPSHOTS.csv BEFORE each paper entry.

Called shot, before the join: AUC about 0.55 for top10_pct against rugged, no useful separation.

Join: each ledger row (LEDGER.csv and LEDGER-R01.csv, closed) to the latest snapshot of its mint
at or before entered_at. Outcomes: rugged flag, and a bad exit (score_24h <= -90). AUC by rank,
luck figure from 10,000 label shuffles.
"""
import csv
import json
import random
import sys
from collections import defaultdict

G = "/Users/triton/PROTEUS/grinder/"
OUT = sys.argv[1]

snaps = defaultdict(list)
with open(G + "SNAPSHOTS.csv") as f:
    for r in csv.DictReader(f):
        if r["top10_pct"] not in ("", None):
            snaps[r["mint"]].append((r["ts"], float(r["top10_pct"]), r["holders"]))
for v in snaps.values():
    v.sort()

rows = []
for book in ("LEDGER.csv", "LEDGER-R01.csv"):
    with open(G + book) as f:
        for r in csv.DictReader(f):
            if not r.get("exit_at"):
                continue
            prior = [s for s in snaps.get(r["mint"], []) if s[0] <= r["entered_at"]]
            if not prior:
                continue
            ts, top10, holders = prior[-1]
            s24 = float(r["score_24h"]) if r.get("score_24h") not in ("", None) else None
            rows.append({"book": book, "id": r["id"], "top10": top10, "holders": int(holders) if holders else None,
                         "rugged": r.get("rugged") == "1", "bad24": s24 is not None and s24 <= -90,
                         "exit_reason": r["exit_reason"]})


def auc(xs, ys):
    pos = [x for x, y in zip(xs, ys) if y]
    neg = [x for x, y in zip(xs, ys) if not y]
    if not pos or not neg:
        return None
    wins = sum((p > n) + 0.5 * (p == n) for p in pos for n in neg)
    return wins / (len(pos) * len(neg))


def test(label):
    xs = [r["top10"] for r in rows]
    ys = [r[label] for r in rows]
    a = auc(xs, ys)
    rng = random.Random(20261129)
    sh = ys[:]
    null = []
    for _ in range(10000):
        rng.shuffle(sh)
        null.append(auc(xs, sh))
    p = sum(1 for n in null if n >= a) / len(null)
    hi = [r for r in rows if r["top10"] >= 30]
    lo = [r for r in rows if r["top10"] < 30]
    rate = lambda g: round(sum(r[label] for r in g) / len(g), 3) if g else None  # noqa: E731
    return {"label": label, "positives": sum(ys), "n": len(ys), "auc": round(a, 3) if a else None,
            "shuffle_p": p, "rate_top10_ge_30": rate(hi), "n_ge_30": len(hi), "rate_top10_lt_30": rate(lo), "n_lt_30": len(lo)}


res = {"joined": len(rows), "by_book": {b: sum(1 for r in rows if r["book"] == b) for b in ("LEDGER.csv", "LEDGER-R01.csv")},
       "called_auc": 0.55, "rugged": test("rugged"), "bad24": test("bad24"),
       "top10_quartiles": sorted(r["top10"] for r in rows)[len(rows) // 4::len(rows) // 4][:3] if len(rows) >= 4 else None}
json.dump({"result": res, "rows": rows}, open(OUT, "w"), indent=1)
print(json.dumps(res, indent=1))
