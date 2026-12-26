#!/usr/bin/env python3
"""P-0628: every crypto rule in the edge scanner over a year of weeks, scan.py's rules and 0.12% cost unchanged.
Six coins, Binance spot 5m, 364 UTC days to 25 Dec 2026, 52 weeks. One process a coin, so it takes about a minute.
Called: of the 25 crypto rules none is above zero after costs over the year; before costs about half are; the
best after costs is one of the 4-hour or range rules, not a reversion rule."""
import json
import os
import sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from datetime import date, timedelta

import numpy as np

sys.path.insert(0, "/Users/triton/PROTEUS/edges/scan")
import scan  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
LAST = date(2026, 12, 25)
DAYS = [(LAST - timedelta(days=i)).isoformat() for i in range(364)][::-1]
IDX = {d: i for i, d in enumerate(DAYS)}


def coin(sym):
    days = [D for D in scan.prepare(scan.binance_5m(sym, days=368), "crypto") if D["date"] in IDX]
    out = {}
    for kind, name, fn in scan.RULES:
        if kind != "crypto":
            continue
        out[name] = [(IDX[D["date"]], side * (xp / en - 1) * 100) for D in days for e, side, j, en, xp in fn(D)]
    return sym, len(days), out


def main():
    with ProcessPoolExecutor(6) as ex:
        got = list(ex.map(coin, scan.COINS))
    cost = scan.COST["crypto"] * 100
    res, kept = [], {s: n for s, n, _ in got}
    for name in got[0][2]:
        tr = [t for _, _, r in got for t in r[name]]
        gross, net, daily = sum(g for _, g in tr), np.zeros(52), np.zeros(364)
        for d, g in tr:
            net[d // 7] += g - cost
            daily[d] += g - cost
        gd = np.zeros(364)
        for d, g in tr:
            gd[d] += g
        three = [i for i in range(49) if (net[i:i + 3] > 0).all()]
        res.append({"rule": name, "trades": len(tr), "net": round(float(net.sum()), 1), "gross": round(gross, 1),
                    "break_even_cost_pct": round(gross / len(tr), 4) if tr else None, "weeks_up": int((net > 0).sum()),
                    "t_net": round(float(daily.mean() / daily.std(ddof=1) * 364 ** 0.5), 2),
                    "t_gross": round(float(gd.mean() / gd.std(ddof=1) * 364 ** 0.5), 2),
                    "half1_net": round(float(net[:26].sum()), 1), "half2_net": round(float(net[26:].sum()), 1),
                    "three_up_then_up": [int(sum(net[i + 3] > 0 for i in three)), len(three)]})
    res.sort(key=lambda r: -r["net"])
    print(kept)
    for r in res:
        print(r)
    s = {"rules": len(res), "net_above_zero": sum(r["net"] > 0 for r in res), "gross_above_zero": sum(r["gross"] > 0 for r in res),
         "three_up_then_up": [sum(r["three_up_then_up"][0] for r in res), sum(r["three_up_then_up"][1] for r in res)]}
    print(s)
    json.dump({"days_kept": kept, "summary": s, "rules": res}, open(os.path.join(HERE, "results.json"), "w"), indent=1, default=float)


if __name__ == "__main__":
    main()
