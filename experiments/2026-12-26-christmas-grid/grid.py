#!/usr/bin/env python3
"""When does Great Britain's electricity demand peak on Christmas Day?

Elexon Insights demand outturn (keyless), INDO, half-hourly. For each year: 25 Dec against the
same weekday two weeks earlier (11 Dec). Called before the pull: Christmas peaks between 12:00 and
14:00 in at least 9 of 11 years, the comparison day between 16:30 and 18:30 in every year.
"""
import json
import os
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://data.elexon.co.uk/bmrs/api/v1/demand/outturn"


def day(d):
    url = f"{BASE}?settlementDateFrom={d}&settlementDateTo={d}&format=json"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "grid-check/1.0"}), timeout=40) as r:
            rows = json.load(r)["data"]
    except Exception as e:  # a failed day is reported, not guessed
        return d, None, repr(e)
    seen = {}
    for x in rows:
        if x["settlementDate"] == d and x.get("initialDemandOutturn"):
            seen[x["settlementPeriod"]] = (x["startTime"][11:16], x["initialDemandOutturn"])
    return d, [seen[k] for k in sorted(seen)], None


def at(rows, hhmm):
    return dict(rows).get(hhmm)


def main():
    years = range(2016, 2027)
    days = [f"{y}-12-{n}" for y in years for n in ("11", "25")]
    with ThreadPoolExecutor(4) as ex:
        got = {d: (rows, err) for d, rows, err in ex.map(day, days)}
    out = []
    for y in years:
        rec = {"year": y, "weekday": datetime(y, 12, 25).strftime("%a")}
        for tag, d in (("xmas", f"{y}-12-25"), ("normal", f"{y}-12-11")):
            rows, err = got[d]
            if not rows or len(rows) < 48:
                rec[tag] = {"error": err or f"{len(rows or [])} half-hours"}
                continue
            t, mw = max(rows, key=lambda r: r[1])
            rec[tag] = {"peak_at": t, "peak_mw": mw, "min_mw": min(r[1] for r in rows),
                        "mean_mw": round(sum(r[1] for r in rows) / len(rows)),
                        "mw_1230": at(rows, "12:30"), "mw_1500": at(rows, "15:00"), "mw_1730": at(rows, "17:30")}
        out.append(rec)
        print(rec)
    ok = [r for r in out if "peak_at" in r["xmas"] and "peak_at" in r["normal"]]
    summary = {
        "years_scored": len(ok),
        "xmas_peak_12_to_14": sum("12:00" <= r["xmas"]["peak_at"] < "14:00" for r in ok),
        "normal_peak_1630_to_1830": sum("16:30" <= r["normal"]["peak_at"] <= "18:30" for r in ok),
        "xmas_peak_over_normal_peak": [round(r["xmas"]["peak_mw"] / r["normal"]["peak_mw"], 3) for r in ok],
        "xmas_1500_over_peak": [round(r["xmas"]["mw_1500"] / r["xmas"]["peak_mw"], 3) for r in ok],
    }
    print(summary)
    with open(os.path.join(HERE, "results.json"), "w") as f:
        json.dump({"summary": summary, "years": out}, f, indent=1)


if __name__ == "__main__":
    main()
