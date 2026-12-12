"""P-0606: arXiv 2612.02319's two naive baselines on free data. Does the sign of BTC's or IBIT's Friday return call
the weekend move?

Called before the run (12 Dec 2026): neither does; hit rates 45 to 58%, binomial p above 0.1, |Spearman| under 0.25.

Yahoo v8 daily bars (keyless). BTC-USD and ETH-USD bars are UTC days. Friday signal: BTC's Friday UTC-day return,
and IBIT's Friday close over the previous trading close. Target: the coin's Saturday plus Sunday UTC-day return
(Friday close to Sunday close). The paper's targets run from Friday 16:00 ET; a UTC day ends 19:00 ET in winter
and 20:00 in summer, so this is an approximation, said here. Fridays with no IBIT bar (market holiday) are dropped.
Windows: the paper's (11 Jul 2025 to 25 Sep 2026) and everything after it to 5 Dec 2026.

    python3 -I experiments/2026-12-12-P-0606/baselines.py
"""
import json
import math
import pathlib
import urllib.request
from datetime import datetime, timezone, timedelta

HERE = pathlib.Path(__file__).resolve().parent


def bars(sym):
    p1 = int(datetime(2025, 6, 1, tzinfo=timezone.utc).timestamp())
    p2 = int(datetime(2026, 12, 12, tzinfo=timezone.utc).timestamp())
    u = f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?period1={p1}&period2={p2}&interval=1d"
    j = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read())
    r = j["chart"]["result"][0]
    off = r["meta"].get("gmtoffset", 0)
    out = {}
    for t, c in zip(r["timestamp"], r["indicators"]["quote"][0]["close"]):
        if c is not None:
            out[datetime.fromtimestamp(t + off, tz=timezone.utc).date()] = c
    return out


btc, eth, ibit = bars("BTC-USD"), bars("ETH-USD"), bars("IBIT")
ib_days = sorted(ibit)


def ranks(x):
    o = sorted(range(len(x)), key=lambda i: x[i])
    r = [0.0] * len(x)
    i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and x[o[j + 1]] == x[o[i]]:
            j += 1
        for k in range(i, j + 1):
            r[o[k]] = (i + j) / 2
        i = j + 1
    return r


def spearman(a, b):
    ra, rb = ranks(a), ranks(b)
    ma, mb = sum(ra) / len(ra), sum(rb) / len(rb)
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    den = math.sqrt(sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb))
    return num / den if den else 0.0


def binom_p(k, n):
    pk = [math.comb(n, i) / 2 ** n for i in range(n + 1)]
    return min(1.0, sum(p for p in pk if p <= pk[k] + 1e-15))


rows = []
d = datetime(2025, 7, 11).date()
while d <= datetime(2026, 12, 5).date():
    thu, sun = d - timedelta(days=1), d + timedelta(days=2)
    if d in ibit and all(x in btc and x in eth for x in (thu, d, sun)):
        prev = max(x for x in ib_days if x < d)
        rows.append({"friday": d.isoformat(), "btc_fri": btc[d] / btc[thu] - 1, "ibit_fri": ibit[d] / ibit[prev] - 1,
                     "btc_wknd": btc[sun] / btc[d] - 1, "eth_wknd": eth[sun] / eth[d] - 1})
    d += timedelta(days=7)


def test(rs, sig, tgt):
    s = [r[sig] for r in rs]
    t = [r[tgt] for r in rs]
    hits = sum(1 for a, b in zip(s, t) if a != 0 and b != 0 and (a > 0) == (b > 0))
    n = sum(1 for a, b in zip(s, t) if a != 0 and b != 0)
    return {"n": n, "hits": hits, "hit_rate": round(hits / n, 3) if n else None, "binom_p": round(binom_p(hits, n), 3) if n else None,
            "spearman": round(spearman(s, t), 3)}


paper = [r for r in rows if r["friday"] <= "2026-09-25"]
after = [r for r in rows if r["friday"] > "2026-09-25"]
out = {"called": "hit 45 to 58%, binomial p above 0.1, |Spearman| under 0.25", "paper_weekends": len(paper), "after_weekends": len(after), "cells": {}}
for name, rs in (("paper", paper), ("after", after), ("all", rows)):
    for sig in ("btc_fri", "ibit_fri"):
        for tgt in ("btc_wknd", "eth_wknd"):
            out["cells"][f"{name}|{sig}|{tgt}"] = test(rs, sig, tgt)
print(json.dumps(out, indent=1))
(HERE / "results.json").write_text(json.dumps({**out, "rows": rows}, indent=1))
