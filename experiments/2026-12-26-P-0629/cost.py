#!/usr/bin/env python3
"""P-0629: what a round trip on the scanner's six coins costs on Binance, measured from the live order book.
45 looks a second or so apart, spot and perpetual side by side, top 100 levels. Round trip = buy a fixed dollar size at
the asks and sell it at the bids at once, against the mid. Fees are added from the published table, not measured.
Called: the book costs under 0.02% a round trip on all six for 1,000 dollars, so fees decide it."""
import json
import os
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
COINS = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "BNBUSDT", "XRPUSDT", "DOGEUSDT"]
URL = {"spot": "https://api.binance.com/api/v3/depth?limit=100&symbol=", "perp": "https://fapi.binance.com/fapi/v1/depth?limit=100&symbol="}
SIZES = (1000, 10000)


def fill(levels, usd):
    left, qty = usd, 0.0
    for p, q in levels:
        p, q = float(p), float(q)
        take = min(left, p * q)
        qty += take / p
        left -= take
        if left <= 1e-9:
            return usd / qty
    return None


def look(job):
    venue, sym = job
    try:
        with urllib.request.urlopen(urllib.request.Request(URL[venue] + sym, headers={"User-Agent": "cost-check/1.0"}), timeout=10) as r:
            b = json.load(r)
    except Exception as e:
        return venue, sym, repr(e)[:80]
    bid, ask = float(b["bids"][0][0]), float(b["asks"][0][0])
    mid = (bid + ask) / 2
    out = {"spread": (ask - bid) / mid * 100}
    for s in SIZES:
        buy, sell = fill(b["asks"], s), fill(b["bids"], s)
        out[s] = (buy - sell) / mid * 100 if buy and sell else None
    return venue, sym, out


def main():
    jobs = [(v, s) for v in URL for s in COINS]
    got, errors = {}, []
    t0 = time.time()
    with ThreadPoolExecutor(12) as ex:
        for _ in range(45):
            t = time.time()
            for v, s, o in ex.map(look, jobs):
                if isinstance(o, dict):
                    got.setdefault((v, s), []).append(o)
                else:
                    errors.append([v, s, o])
            time.sleep(max(0, 1 - (time.time() - t)))
    rows = []
    for (v, s), xs in got.items():
        r = {"venue": v, "coin": s, "looks": len(xs)}
        for k in ("spread",) + SIZES:
            vals = sorted(x[k] for x in xs if x[k] is not None)
            r[f"{k}_median"] = round(vals[len(vals) // 2], 5) if vals else None
            r[f"{k}_worst"] = round(vals[-1], 5) if vals else None
        rows.append(r)
        print(r)
    print("errors", len(errors), errors[:2], "seconds", round(time.time() - t0))
    json.dump({"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t0)), "rows": rows, "errors": errors}, open(os.path.join(HERE, "results.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
