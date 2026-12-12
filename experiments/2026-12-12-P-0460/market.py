"""P-0460: P-0459 at about 40 days. Did the Polymarket Munich daily-high market price the low-cloud warm miss?

Called shot (written before the run, 12 Dec 2026): gap about -0.2 C, permutation p above 0.2.

P-0459's method unchanged (gamma-api events, clob prices-history Yes prices normalised to 1, tails at their
edge degree, truth = the resolved bucket, error = truth minus implied mean, low cloud = BKN/OVC/VV at or below
500 ft in an EDDM METAR before 10Z from Iowa State), extended to 1 Nov to 11 Dec 2026, with the 06Z price beside
09Z, and a 10,000-shuffle permutation p on the low-cloud gap (two-sided, labels shuffled across scored days).

    python3 -I experiments/2026-12-12-P-0460/market.py
"""
import calendar
import json
import pathlib
import random
import re
import time
import urllib.request
from collections import defaultdict
from datetime import date, timedelta

HERE = pathlib.Path(__file__).parent
UA = {"User-Agent": "research-script/1.0"}
MONTHS = {11: "november", 12: "december"}


def get(url):
    return json.loads(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read())


def low_cloud(d1, d2):
    u = ("https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py?station=EDDM&data=skyc1&data=skyl1"
         "&data=skyc2&data=skyl2&data=skyc3&data=skyl3"
         f"&year1={d1.year}&month1={d1.month}&day1={d1.day}&year2={d2.year}&month2={d2.month}&day2={d2.day}"
         "&tz=UTC&format=onlycomma&latlon=no&missing=empty&trace=empty&report_type=3&report_type=4")
    raw = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=180).read()
    lines = raw.decode("latin-1").splitlines()
    hdr = lines[0].split(",")
    low = defaultdict(bool)
    for line in lines[1:]:
        p = dict(zip(hdr, line.split(",")))
        d, hr = p["valid"][:10], int(p["valid"][11:13])
        if hr < 10:
            for i in "123":
                c, l = p.get("skyc" + i, "").strip(), p.get("skyl" + i, "").strip()
                if c in ("BKN", "OVC", "VV") and l:
                    try:
                        if float(l) <= 500:
                            low[d] = True
                    except ValueError:
                        pass
    return low


def degree(title):
    return int(re.match(r"(-?\d+)", title).group(1))


def prices(token, ts06, ts09):
    # clob.polymarket.com/prices-history was retired (found 12 Dec 2026); its named successor takes tokenId,
    # start, end, bucketSeconds. It appends an as-of point at `end` with resolution_seconds 0, dropped here.
    h = get(f"https://data-api.polymarket.com/v2/prices-history?tokenId={token}&start={ts06 - 86400 * 3}&end={ts09}&bucketSeconds=3600")
    hist = [x for x in h.get("data", []) if x.get("resolution_seconds")]
    a = [x for x in hist if x["timestamp"] <= ts06]
    b = [x for x in hist if x["timestamp"] <= ts09]
    return (a[-1]["price"] if a else None), (b[-1]["price"] if b else None)


def implied(buckets, key):
    priced = [b for b in buckets if b[key] is not None]
    tot = sum(b[key] for b in priced)
    if not priced or tot <= 0:
        return None, None
    return sum(b["deg"] * b[key] for b in priced) / tot, max(priced, key=lambda b: b[key])["deg"]


start, end = date(2026, 11, 1), date(2026, 12, 11)
rows = []
d = start
while d <= end:
    ds = d.isoformat()
    slug = f"highest-temperature-in-munich-on-{MONTHS[d.month]}-{d.day}-2026"
    try:
        ev = get(f"https://gamma-api.polymarket.com/events?slug={slug}")
    except Exception as e:  # noqa: BLE001
        rows.append({"date": ds, "error": str(e)[:120]})
        d += timedelta(days=1)
        continue
    if not ev:
        rows.append({"date": ds, "error": "no event"})
        d += timedelta(days=1)
        continue
    ts06 = calendar.timegm(time.strptime(ds + " 06:00", "%Y-%m-%d %H:%M"))
    ts09 = ts06 + 3 * 3600
    buckets, truth = [], None
    for m in ev[0]["markets"]:
        g = m["groupItemTitle"]
        deg = degree(g)
        yes = json.loads(m["clobTokenIds"])[0]
        outc = json.loads(m.get("outcomePrices") or "[]")
        if m.get("closed") and outc and float(outc[0]) == 1.0:
            truth = deg
        try:
            p06, p09 = prices(yes, ts06, ts09)
        except Exception:  # noqa: BLE001
            p06 = p09 = None
        buckets.append({"bucket": g, "deg": deg, "p06z": p06, "p09z": p09})
        time.sleep(0.1)
    m06, f06 = implied(buckets, "p06z")
    m09, f09 = implied(buckets, "p09z")
    if truth is None or m09 is None:
        rows.append({"date": ds, "error": "no prices or unresolved", "truth": truth})
    else:
        rows.append({"date": ds, "truth": truth, "imean09": round(m09, 2), "err09": round(truth - m09, 2),
                     "fav09": f09, "fav09_hit": f09 == truth,
                     "imean06": round(m06, 2) if m06 is not None else None,
                     "err06": round(truth - m06, 2) if m06 is not None else None,
                     "buckets": buckets})
        print(ds, "truth", truth, "06z", rows[-1]["imean06"], "09z", rows[-1]["imean09"])
    d += timedelta(days=1)

low = low_cloud(start, end + timedelta(days=1))
for r in rows:
    r["low"] = low.get(r["date"], False)


def mean(x):
    return sum(x) / len(x) if x else None


def gap_and_p(key):
    ok = [r for r in rows if r.get(key) is not None]
    errs = [r[key] for r in ok]
    labels = [r["low"] for r in ok]
    a = [e for e, l in zip(errs, labels) if l]
    b = [e for e, l in zip(errs, labels) if not l]
    if not a or not b:
        return {"n": len(ok), "low_n": len(a)}
    g = mean(a) - mean(b)
    rng = random.Random(20261212)
    hits = 0
    for _ in range(10000):
        sh = labels[:]
        rng.shuffle(sh)
        sa = [e for e, l in zip(errs, sh) if l]
        sb = [e for e, l in zip(errs, sh) if not l]
        if abs(mean(sa) - mean(sb)) >= abs(g) - 1e-12:
            hits += 1
    return {"n": len(ok), "low_n": len(a), "other_n": len(b), "low_mean_err": round(mean(a), 3),
            "other_mean_err": round(mean(b), 3), "gap": round(g, 3), "perm_p": round(hits / 10000, 4),
            "mean_err_all": round(mean(errs), 3), "mean_abs_err": round(mean([abs(e) for e in errs]), 3)}


ok = [r for r in rows if "err09" in r]
summary = {"called": "gap about -0.2 C, p above 0.2", "window": f"{start} to {end}", "events_scored": len(ok),
           "at_09z": gap_and_p("err09"), "at_06z": gap_and_p("err06"),
           "fav09_hit": sum(r["fav09_hit"] for r in ok),
           "p0459_days_only_09z": None,
           "skipped": [{"date": r["date"], "why": r["error"]} for r in rows if "error" in r]}
first16 = [r for r in ok if r["date"] <= "2026-11-16"]
if first16:
    a = [r["err09"] for r in first16 if r["low"]]
    b = [r["err09"] for r in first16 if not r["low"]]
    summary["p0459_days_only_09z"] = {"n": len(first16), "gap": round(mean(a) - mean(b), 3) if a and b else None}
print(json.dumps(summary, indent=1))
(HERE / "results.json").write_text(json.dumps({"summary": summary, "rows": rows}, indent=1))
