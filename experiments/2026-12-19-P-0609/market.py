"""P-0609: P-0486's London market split on 41 days (1 Nov to 11 Dec 2026), with a permutation p.

Same reading as experiments/2026-12-02-P-0486/cities.py, changed only where it had to be:
- prices from data-api.polymarket.com/v2/prices-history (clob prices-history answers 410 since about 12 Dec);
  the zero-length stub at the end of each series is skipped;
- 1 Nov to 11 Dec, London only;
- a permutation p on the low-cloud gap (10,000 label shuffles, two-sided).
Event text is untrusted data: only the station code, bucket titles, prices and flags are used.

    python3 -I /Users/triton/PROTEUS/experiments/2026-12-19-P-0609/market.py
"""
import calendar
import json
import pathlib
import random
import re
import time
import urllib.request
from collections import defaultdict

HERE = pathlib.Path(__file__).parent
UA = {"User-Agent": "research-script/1.0"}
DATES = [("november", d, "2026-11-%02d" % d) for d in range(1, 31)] + \
        [("december", d, "2026-12-%02d" % d) for d in range(1, 12)]


def get(url):
    return json.loads(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read())


def low_cloud(station):
    u = ("https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py?station=%s&data=skyc1&data=skyl1"
         "&data=skyc2&data=skyl2&data=skyc3&data=skyl3"
         "&year1=2026&month1=11&day1=1&year2=2026&month2=12&day2=12&tz=UTC&format=onlycomma"
         "&latlon=no&missing=empty&trace=empty&report_type=3&report_type=4" % station)
    raw = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=180).read()
    lines = raw.decode("latin-1").splitlines()
    hdr = lines[0].split(",")
    low, seen = defaultdict(bool), defaultdict(int)
    for line in lines[1:]:
        p = dict(zip(hdr, line.split(",")))
        if "valid" not in p or len(p["valid"]) < 13:
            continue
        d, hr = p["valid"][:10], int(p["valid"][11:13])
        if hr < 10:
            seen[d] += 1
            for i in "123":
                c, l = p.get("skyc" + i, "").strip(), p.get("skyl" + i, "").strip()
                if c in ("BKN", "OVC", "VV") and l:
                    try:
                        if float(l) <= 500:
                            low[d] = True
                    except ValueError:
                        pass
    return low, seen


def degree(title):
    m = re.match(r"(-?\d+)", title)
    return int(m.group(1)) if m else None


def price_at(token, ts):
    h = get("https://data-api.polymarket.com/v2/prices-history?tokenId=%s&start=%d&end=%d&bucketSeconds=3600"
            % (token, ts - 86400 * 3, ts))
    pts = [x for x in h.get("data", []) if x["timestamp"] <= ts and x.get("resolution_seconds", 1) > 0]
    return pts[-1]["price"] if pts else None


def mean(x):
    return sum(x) / len(x) if x else None


rows, stations = [], defaultdict(int)
for month, day, d in DATES:
    try:
        ev = get("https://gamma-api.polymarket.com/events?slug=highest-temperature-in-london-on-%s-%d-2026" % (month, day))
    except Exception as e:  # noqa: BLE001
        rows.append({"date": d, "error": type(e).__name__})
        continue
    if not ev:
        rows.append({"date": d, "error": "no event"})
        continue
    st = re.search(r"\(([A-Z]{4})\)", ev[0].get("description") or "")
    if st:
        stations[st.group(1)] += 1
    ts = calendar.timegm(time.strptime(d + " 09:00", "%Y-%m-%d %H:%M"))
    buckets, truth = [], None
    for m in ev[0]["markets"]:
        deg = degree(m.get("groupItemTitle") or "")
        if deg is None:
            continue
        yes = json.loads(m["clobTokenIds"])[0]
        outc = json.loads(m.get("outcomePrices") or "[]")
        if m.get("closed") and outc and float(outc[0]) == 1.0:
            truth = deg
        try:
            p = price_at(yes, ts)
        except Exception:  # noqa: BLE001
            p = None
        buckets.append({"deg": deg, "p09z": p})
        time.sleep(0.1)
    priced = [b for b in buckets if b["p09z"] is not None]
    tot = sum(b["p09z"] for b in priced)
    if not priced or tot <= 0 or truth is None:
        rows.append({"date": d, "error": "no prices or unresolved", "truth": truth, "priced": len(priced)})
        continue
    imean = sum(b["deg"] * b["p09z"] for b in priced) / tot
    rows.append({"date": d, "truth": truth, "implied_mean": round(imean, 2), "sum_p": round(tot, 3),
                 "err": round(truth - imean, 2), "priced": len(priced), "n_buckets": len(buckets)})
    print(d, "truth", truth, "implied", round(imean, 2), "sum", round(tot, 3), flush=True)

station = max(stations, key=stations.get) if stations else None
low, seen = low_cloud(station) if station else ({}, {})
for r in rows:
    r["low"] = bool(low.get(r["date"], False))
    r["metars_before_10z"] = seen.get(r["date"], 0)
ok = [r for r in rows if "err" in r]
a = [r["err"] for r in ok if r["low"]]
b = [r["err"] for r in ok if not r["low"]]
gap = mean(a) - mean(b) if a and b else None
p = None
if gap is not None:
    rng = random.Random(609)
    errs = [r["err"] for r in ok]
    na = len(a)
    hits = 0
    for _ in range(10000):
        rng.shuffle(errs)
        g = mean(errs[:na]) - mean(errs[na:])
        if abs(g) >= abs(gap) - 1e-12:
            hits += 1
    p = hits / 10000
nov = [r for r in ok if r["date"] < "2026-12-01"]
na_, nb_ = [r["err"] for r in nov if r["low"]], [r["err"] for r in nov if not r["low"]]
out = {"station_used": station, "stations_seen": dict(stations), "days_scored": len(ok),
       "low_n": len(a), "other_n": len(b),
       "low_mean_err": round(mean(a), 3) if a else None, "other_mean_err": round(mean(b), 3) if b else None,
       "gap": round(gap, 3) if gap is not None else None, "perm_p": p,
       "nov_only_gap": round(mean(na_) - mean(nb_), 3) if na_ and nb_ else None, "nov_low_n": len(na_),
       "mean_err_all": round(mean([r["err"] for r in ok]), 3), "mean_abs_err": round(mean([abs(r["err"]) for r in ok]), 3),
       "skipped": [{"date": r["date"], "why": r["error"]} for r in rows if "error" in r], "rows": rows}
(HERE / "results.json").write_text(json.dumps(out, indent=1))
print(json.dumps({k: v for k, v in out.items() if k != "rows"}, indent=1))
