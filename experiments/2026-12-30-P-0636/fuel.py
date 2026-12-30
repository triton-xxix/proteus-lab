#!/usr/bin/env python3
"""P-0636: what supplied Great Britain's electricity on Christmas Day, 2016 to 2026?

Elexon Insights FUELHH (keyless): half-hourly transmission-level generation by fuel. Rooftop solar and small wind farms
are not in it, so shares are of what the big stations and cables supplied. A day with under 46 half hours is reported,
not used.

Called before the pull (30 Dec 2026): gas about 40% of the day in 2016 and about 20% in 2026; wind the largest source in
at least 7 of 11 years; coal gone from 2021 on.
"""
import collections
import json
import os
import urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://data.elexon.co.uk/bmrs/api/v1/datasets/FUELHH?settlementDateFrom=%s&settlementDateTo=%s&format=json"


def day(y):
    d = "%d-12-25" % y
    try:
        r = urllib.request.urlopen(urllib.request.Request(URL % (d, d), headers={"User-Agent": "grid-check/1.0"}), timeout=50)
        rows = json.load(r)["data"]
    except Exception as e:
        return y, None, repr(e)[:150]
    t = collections.defaultdict(dict)
    for x in rows:
        if x["settlementDate"] == d:
            t[x["settlementPeriod"]][x["fuelType"]] = x["generation"]
    return y, dict(t), None


out = []
with ThreadPoolExecutor(4) as ex:
    for y, t, err in ex.map(day, range(2016, 2027)):
        if not t or len(t) < 46:
            out.append({"year": y, "error": err or "%d half hours" % len(t or {})})
            print(out[-1])
            continue
        tot = collections.Counter()
        for p in t.values():
            for f, v in p.items():
                # cables count only when bringing power in; pumped storage only when giving it back
                tot["CABLES" if f.startswith("INT") else "GAS" if f in ("CCGT", "OCGT") else f] += max(v, 0) / 2
        s = sum(tot.values())
        share = {k: round(100 * v / s, 1) for k, v in tot.most_common() if v / s >= 0.0005}
        gas = {p: (v.get("CCGT", 0) + v.get("OCGT", 0)) for p, v in t.items()}
        low = min(gas, key=gas.get)
        one = t.get(27, {})   # 13:00 to 13:30
        s1 = sum(max(v, 0) for v in one.values()) or 1
        out.append({"year": y, "gwh": round(s / 1000), "share_pct": share, "top": tot.most_common(1)[0][0],
                    "gas_low_gw": round(gas[low] / 1000, 2), "gas_low_at": "%02d:%02d" % ((low - 1) // 2, 30 * ((low - 1) % 2)),
                    "dinner_1300": {"wind": round(100 * one.get("WIND", 0) / s1, 1), "gas": round(100 * gas.get(27, 0) / s1, 1),
                                    "nuclear": round(100 * one.get("NUCLEAR", 0) / s1, 1)}})
        print(json.dumps(out[-1]))
json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
