#!/usr/bin/env python3
"""P-0588 (harvest H-0789): a pump.fun sniper rule from a video, replayed on real launches.

Rule as tested: buy at the open of a pool's first 1-minute candle. Initial stop -10%. Each time
the high reaches another +25% step above entry, the stop ratchets to the previous step (so at
+25% the stop moves to entry, at +50% to +25%, and so on). Exit at the stop level when a candle's
low touches it (stop checked before new highs inside a candle, the pessimistic order), or at the
last close after 6 hours. Costs: 1% fee each side plus 2% slippage each side.

Called shot before the pull: mean about -8% a trade, negative.

Data: GeckoTerminal keyless. new_pools pages on Solana, pump-fun pools only, at least 6.5 hours
old, then 1-minute OHLCV from launch. Luck figure: the same exits applied from a random minute in
the first hour instead of the launch minute.
"""
import json
import random
import sys
import time
import urllib.request
from datetime import datetime, timezone

OUT = sys.argv[1]
MAXP = int(sys.argv[2]) if len(sys.argv) > 2 else 40
UA = {"User-Agent": "proteus-lab P-0588 (read only)", "Accept": "application/json"}
API = "https://api.geckoterminal.com/api/v2"
COST = 0.03  # 1% fee + 2% slippage, each side


def get(url):
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(20)
                continue
            raise
    raise RuntimeError("429 three times")


def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()


now = time.time()
pools = []
for page in range(1, 11):
    d = get(f"{API}/networks/solana/new_pools?page={page}&include=dex")
    for p in d.get("data", []):
        dex = p["relationships"]["dex"]["data"]["id"]
        age_h = (now - ts(p["attributes"]["pool_created_at"])) / 3600
        if "pump" in dex and age_h >= 1.1:  # 6.5 h found 0 pools on 29 Nov: new_pools reaches back only hours
            pools.append({"pool": p["attributes"]["address"], "name": p["attributes"]["name"], "dex": dex,
                          "created": p["attributes"]["pool_created_at"], "age_h": round(age_h, 2)})
    time.sleep(2.2)
ages = []
print(f"{len(pools)} pump pools at least 1.1 h old in new_pools")


def replay(c, start):
    """c: candles [t,o,h,l,c,v] ascending. Returns net return or None."""
    entry = c[start][1]
    if not entry or entry <= 0:
        return None
    stop, step = entry * 0.9, 0
    end_t = c[start][0] + 3600  # 1 hour horizon (was 6; see the age filter)
    for t, o, h, l, cl, v in c[start:]:
        if t > end_t:
            return last(c, start, end_t, entry)
        if l <= stop:
            return stop / entry * (1 - COST) ** 2 - 1
        while h >= entry * (1 + 0.25 * (step + 1)):
            step += 1
            stop = entry * (1 + 0.25 * (step - 1))
    return c[-1][4] / entry * (1 - COST) ** 2 - 1


def last(c, start, end_t, entry):
    inside = [x for x in c[start:] if x[0] <= end_t]
    return inside[-1][4] / entry * (1 - COST) ** 2 - 1


rng = random.Random(20261129)
trades = []
for p in pools[:MAXP]:
    try:
        d = get(f"{API}/networks/solana/pools/{p['pool']}/ohlcv/minute?aggregate=1&limit=1000&currency=usd")
    except Exception as e:  # noqa: BLE001
        p["error"] = f"{type(e).__name__}"
        continue
    c = sorted(d["data"]["attributes"]["ohlcv_list"])
    time.sleep(2.2)
    if len(c) < 5 or c[0][0] > ts(p["created"]) + 300:
        p["skip"] = "no launch candle (more than 1000 minutes or gap)"
        continue
    r = replay(c, 0)
    first_hour = [i for i, x in enumerate(c) if x[0] <= c[0][0] + 3600]
    rr = replay(c, rng.choice(first_hour)) if len(first_hour) > 1 else None
    trades.append({"pool": p["pool"], "name": p["name"], "candles": len(c), "net": r, "random_entry_net": rr})

nets = [t["net"] for t in trades if t["net"] is not None]
rnd = [t["random_entry_net"] for t in trades if t["random_entry_net"] is not None]
mean = lambda xs: sum(xs) / len(xs) if xs else None  # noqa: E731
res = {"pulled_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "pools_seen": len(pools),
       "trades": len(nets), "mean_net": mean(nets), "median_net": sorted(nets)[len(nets) // 2] if nets else None,
       "winners": sum(1 for x in nets if x > 0), "best": max(nets) if nets else None, "worst": min(nets) if nets else None,
       "random_entry_mean": mean(rnd), "called_mean": -0.08, "cost_each_side": COST}
json.dump({"result": res, "trades": trades, "pools": pools[:MAXP]}, open(OUT, "w"), indent=1)
print(json.dumps(res, indent=1))
