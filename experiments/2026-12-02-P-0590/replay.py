#!/usr/bin/env python3
"""P-0590: P-0588's pump.fun launch rule replayed on the 66-pool cohort fixed 29 Nov 00:15Z.

The cohort and the called shot (mean about -8% a trade) were committed with P-0588 before any
outcome existed. Rule, exits and costs are sniper.py's, unchanged: buy the open of the first 1-minute
candle, stop -10%, each +25% step ratchets the stop one step behind, stop checked before new highs in
a candle, exit at the last close after 1 hour, 1% fee plus 2% slippage each side. Luck figure: the same
exits from a random minute in the first hour (seed 20261129, as sniper.py).

One change from sniper.py, forced by time: it fetched the latest 1,000 minutes, which no longer reach
a 4-day-old launch, so this asks GeckoTerminal for the 120 minutes before created + 2 h
(`before_timestamp`). A pool with no candle in its first 5 minutes is counted as no trade (no fill).
"""
import json
import pathlib
import random
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime

HERE = pathlib.Path(__file__).parent
COHORT = HERE.parent / "2026-11-29-P-0588" / "cohort.json"
UA = {"User-Agent": "proteus-lab P-0590 (read only)", "Accept": "application/json"}
API = "https://api.geckoterminal.com/api/v2"
COST = 0.03


def get(url):
    for i in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(30 * (i + 1))
                continue
            if e.code == 404:
                return None
            raise
    raise RuntimeError("429 three times")


def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()


def replay(c, start):
    entry = c[start][1]
    if not entry or entry <= 0:
        return None
    stop, step = entry * 0.9, 0
    end_t = c[start][0] + 3600
    inside = []
    for t, o, h, l, cl, v in c[start:]:
        if t > end_t:
            break
        inside.append(cl)
        if l <= stop:
            return stop / entry * (1 - COST) ** 2 - 1
        while h >= entry * (1 + 0.25 * (step + 1)):
            step += 1
            stop = entry * (1 + 0.25 * (step - 1))
    return inside[-1] / entry * (1 - COST) ** 2 - 1


pools = json.loads(COHORT.read_text())["pools"]
rng = random.Random(20261129)
trades, skipped = [], []
for p in pools:
    t0 = int(ts(p["created"]))
    try:
        d = get(f"{API}/networks/solana/pools/{p['pool']}/ohlcv/minute?aggregate=1&limit=120"
                f"&before_timestamp={t0 + 7200}&currency=usd")
    except RuntimeError:
        skipped.append({"pool": p["pool"], "name": p["name"], "candles": 0, "why": "429 five times"})
        continue
    time.sleep(4)
    c = sorted(d["data"]["attributes"]["ohlcv_list"]) if d and d.get("data") else []
    c = [x for x in c if x[0] >= t0 - 60]
    if not c or c[0][0] > t0 + 300:
        skipped.append({"pool": p["pool"], "name": p["name"], "candles": len(c), "why": "no candle in the first 5 minutes"})
        continue
    r = replay(c, 0)
    first_hour = [i for i, x in enumerate(c) if x[0] <= c[0][0] + 3600]
    rr = replay(c, rng.choice(first_hour)) if len(first_hour) > 1 else None
    trades.append({"pool": p["pool"], "name": p["name"], "candles": len(c), "net": r, "random_entry_net": rr})
    print(p["name"], len(c), None if r is None else round(r, 3), flush=True)

nets = [t["net"] for t in trades if t["net"] is not None]
rnd = [t["random_entry_net"] for t in trades if t["random_entry_net"] is not None]
mean = lambda xs: sum(xs) / len(xs) if xs else None  # noqa: E731


def boot(xs, n=10000, seed=1):
    g = random.Random(seed)
    ms = sorted(sum(g.choice(xs) for _ in xs) / len(xs) for _ in range(n))
    return [round(ms[int(0.025 * n)], 4), round(ms[int(0.975 * n)], 4)]


res = {"pulled_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "cohort": len(pools),
       "trades": len(nets), "no_fill": len(skipped), "mean_net": mean(nets),
       "mean_ci95": boot(nets) if len(nets) > 2 else None,
       "median_net": sorted(nets)[len(nets) // 2] if nets else None,
       "winners": sum(1 for x in nets if x > 0), "stopped_at_minus10": sum(1 for x in nets if x < -0.15),
       "best": max(nets) if nets else None, "worst": min(nets) if nets else None,
       "random_entry_mean": mean(rnd), "random_entry_trades": len(rnd), "called_mean": -0.08, "cost_each_side": COST}
(HERE / "results.json").write_text(json.dumps({"result": res, "trades": trades, "skipped": skipped}, indent=1))
print(json.dumps(res, indent=1))
sys.exit(0)
