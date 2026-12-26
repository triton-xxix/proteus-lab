#!/usr/bin/env python3
"""P-0631: when is Britain's grid at its quietest? Elexon half-hourly demand outturn (INDO, keyless), 2016 to 25 Dec 2026.
A day counts if at least 46 half hours are present. Times are clock times in London. "Daytime" = 10:00 to 15:59.
Called: no daytime minimum before 2020; at least one day in ten by 2026; the first one falls on a spring weekend."""
import json
import os
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://data.elexon.co.uk/bmrs/api/v1/demand/outturn"
LON = ZoneInfo("Europe/London")
END = date(2026, 12, 25)


def chunk(a):
    b = min(a + timedelta(days=27), END)
    url = f"{BASE}?settlementDateFrom={a}&settlementDateTo={b}&format=json"
    for wait in (0, 2, 5):
        time.sleep(wait)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "grid-check/1.0"}), timeout=40) as r:
                return a, json.load(r)["data"], None
        except Exception as e:
            err = repr(e)[:100]
    return a, [], err


def main():
    t0, starts, a = time.time(), [], date(2016, 1, 1)
    while a <= END:
        starts.append(a)
        a += timedelta(days=28)
    days, errors = {}, []
    with ThreadPoolExecutor(6) as ex:
        for a, rows, err in ex.map(chunk, starts):
            if err:
                errors.append([str(a), err])
            for x in rows:
                if x.get("initialDemandOutturn"):
                    days.setdefault(x["settlementDate"], {})[x["settlementPeriod"]] = (x["startTime"], x["initialDemandOutturn"])
    years, hits, lows = {}, [], {}
    for d in sorted(days):
        r = days[d]
        if len(r) < 46:
            continue
        t, mw = min(r.values(), key=lambda v: v[1])
        loc = datetime.fromisoformat(t.replace("Z", "+00:00")).astimezone(LON)
        y = years.setdefault(d[:4], {"days": 0, "daytime_minimum": 0})
        y["days"] += 1
        if 10 <= loc.hour < 16:
            y["daytime_minimum"] += 1
            hits.append([d, loc.strftime("%a %H:%M"), mw])
        if mw < lows.get(d[:4], ["", "", 10**9])[2]:
            lows[d[:4]] = [d, loc.strftime("%a %H:%M"), mw]
    for y, v in years.items():
        v["share_pct"] = round(100 * v["daytime_minimum"] / v["days"], 1)
        v["lowest"] = lows[y]
        print(y, v)
    months, wk = {}, 0
    for d, _, _ in hits:
        months[d[5:7]] = months.get(d[5:7], 0) + 1
        wk += date.fromisoformat(d).weekday() >= 5
    out = {"years": years, "first_five": hits[:5], "hits": len(hits), "weekend_hits": wk, "by_month": dict(sorted(months.items())),
           "errors": errors, "seconds": round(time.time() - t0)}
    print({k: v for k, v in out.items() if k != "years"})
    json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
