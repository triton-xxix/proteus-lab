"""P-0427: ICON lead-1 day high on Berlin local days, Nov 2026, against the EDDM METAR high; would -0.5C have helped.

METAR: Iowa State keyless archive (routine and special), timestamps UTC moved to Europe/Berlin (UTC+1 all
November), day high = max report, at least 12 reports. ICON: Open-Meteo previous-runs icon_seamless,
temperature_2m_previous_day1, timezone Europe/Berlin, hourly maxed per local day. Winners: the book's
own exchange/munich_outcomes.jsonl. Calls: exchange/BOOK.csv rows whose market names Munich.
"""
import csv
import json
import pathlib
import re
import time
import urllib.request
from collections import defaultdict
from datetime import datetime, timedelta

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
UA = {"User-Agent": "research-script/1.0"}
START, END = "2026-11-01", "2026-11-30"
POINTS = {"city": (48.137, 11.575), "airport": (48.3538, 11.7861)}


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read()


def metar_local_highs():
    u = ("https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py?station=EDDM&data=tmpc&year1=2026&month1=10&day1=31"
         "&year2=2026&month2=12&day2=2&tz=UTC&format=onlycomma&latlon=no&missing=empty&trace=empty&report_type=3&report_type=4")
    m = defaultdict(list)
    for line in get(u).decode("latin-1").splitlines()[1:]:
        p = line.split(",")
        if len(p) >= 3 and p[2]:
            try:
                t = datetime.strptime(p[1][:16], "%Y-%m-%d %H:%M") + timedelta(hours=1)
                m[t.date().isoformat()].append(float(p[2]))
            except ValueError:
                pass
    return {k: max(v) for k, v in m.items() if len(v) >= 12 and START <= k <= END}


def icon_highs(lat, lon):
    d = json.loads(get(f"https://previous-runs-api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
                       f"&hourly=temperature_2m_previous_day1&start_date={START}&end_date={END}"
                       f"&timezone=Europe%2FBerlin&models=icon_seamless"))
    h = d["hourly"]
    key = "temperature_2m_previous_day1" if "temperature_2m_previous_day1" in h else "temperature_2m_previous_day1_icon_seamless"
    m = defaultdict(list)
    for t, v in zip(h["time"], h[key]):
        if v is not None:
            m[t[:10]].append(v)
    return {k: max(v) for k, v in m.items() if len(v) >= 23}


def stat(e):
    n = len(e)
    mean = sum(e) / n
    sd = (sum((x - mean) ** 2 for x in e) / (n - 1)) ** 0.5
    return {"n": n, "mean": round(mean, 2), "se": round(sd / n ** 0.5, 2), "mae": round(sum(map(abs, e)) / n, 2)}


def deg(s):
    m = re.match(r"(-?\d+)", s.replace("−", "-"))
    return int(m.group(1)) if m else None


def bin_of(x, labels):
    """the Smarkets label a whole-degree value falls in, using the market's open-ended ends"""
    r = round(x)
    for lab in labels:
        if lab == f"{r}°C":
            return lab
    lo = [l for l in labels if "below" in l]
    hi = [l for l in labels if "higher" in l]
    if lo and r <= deg(lo[0]):
        return lo[0]
    if hi and r >= deg(hi[0]):
        return hi[0]
    return f"{r}°C"


metar = metar_local_highs()
time.sleep(2)
fc = {k: icon_highs(*v) for k, v in POINTS.items()}
fc["mean"] = {d: (fc["city"][d] + fc["airport"][d]) / 2 for d in set(fc["city"]) & set(fc["airport"])}
out = {"metar_days": len(metar), "bias_metar_minus_icon": {}}
for k, f in fc.items():
    days = sorted(set(f) & set(metar))
    out["bias_metar_minus_icon"][k] = stat([metar[d] - f[d] for d in days])

# winners by local date
win = {}
for line in open(ROOT / "exchange" / "munich_outcomes.jsonl"):
    r = json.loads(line)
    m = re.match(r"(\w+) (\d+)\w*, (\d{4})", r["event"])
    if not m:
        continue
    d = datetime.strptime(f"{m.group(1)} {m.group(2)} {m.group(3)}", "%B %d %Y").date().isoformat()
    win[d] = r["winner"]
labels_all = ["-4°C or below", "-3°C", "-2°C", "-1°C"] + [f"{i}°C" for i in range(0, 20)]
rows, hit0, hit5 = [], 0, 0
for d in sorted(set(win) & set(fc["city"])):
    if not (START <= d <= END):
        continue
    f = fc["city"][d]
    b0, b5 = bin_of(f, labels_all + [win[d]]), bin_of(f - 0.5, labels_all + [win[d]])
    hit0 += b0 == win[d]
    hit5 += b5 == win[d]
    rows.append({"day": d, "icon_city": round(f, 2), "metar": metar.get(d), "winner": win[d], "raw_bin": b0, "minus05_bin": b5})
out["winner_days"] = len(rows)
out["raw_hits"], out["minus05_hits"] = hit0, hit5
out["days"] = rows

# the book's own November Munich calls
calls = []
for r in csv.DictReader(open(ROOT / "exchange" / "BOOK.csv")):
    if "Munich" not in r["market"]:
        continue
    m = re.search(r"(\w+) (\d+)\w*$", r["market"])
    if not m:
        continue
    try:
        d = datetime.strptime(f"{m.group(1)} {m.group(2)} 2026", "%B %d %Y").date().isoformat()
    except ValueError:
        continue
    if not (START <= d <= END) or d not in fc["city"]:
        continue
    f = fc["city"][d]
    calls.append({"id": r["id"], "day": d, "contract": r["contract"], "p": r["p"], "outcome": r["outcome"],
                  "icon_city_now": round(f, 2), "minus05_bin": bin_of(f - 0.5, labels_all), "winner": win.get(d)})
out["book_calls"] = calls
(HERE / "results.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
print(json.dumps({k: v for k, v in out.items() if k not in ("days",)}, ensure_ascii=False))
