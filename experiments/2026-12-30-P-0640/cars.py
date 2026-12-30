#!/usr/bin/env python3
"""P-0640: which once-common cars are disappearing from Great Britain's roads?

DfT table df_VEH0120_GB.csv (keyless, 67 MB, streamed and not kept): vehicles by model and quarter. Cars licensed for the road,
grouped by the table's own generic model. Models with 100,000 or more at the end of 2014, by the share left in the latest quarter.

Called before the pull (30 Dec 2026): a Rover is the fastest to go, with under 5% left; the Peugeot 206 is under 15%;
the most stubborn older model still sold new does not count, so among models nearly gone from showrooms the Ford Focus keeps over 60%.
"""
import collections
import csv
import io
import json
import os
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://assets.publishing.service.gov.uk/media/6aad4b12ce3f006bd4346ccf/df_VEH0120_GB.csv"
r = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "car-survival-check/1.0"}), timeout=60)
rd = csv.reader(io.TextIOWrapper(r, encoding="utf-8-sig", errors="replace"))
head = next(rd)
q = [i for i, h in enumerate(head) if h[:2] in ("19", "20") and "Q" in h]
latest, start = q[0], head.index(next(h for h in head if h.replace(" ", "") == "2014Q4"))
body, make, gen, lic = (next(i for i, h in enumerate(head) if h.lower().replace(" ", "") == n) for n in ("bodytype", "make", "genmodel", "licencestatus"))
n = lambda s: int(s) if s.strip().isdigit() else 0
road, sorn = collections.defaultdict(lambda: [0] * len(q)), collections.Counter()
rows = 0
for x in rd:
    if x[body] != "Cars":
        continue
    rows += 1
    if x[lic] == "Licensed":
        a = road[x[gen]]
        for k, i in enumerate(q):
            a[k] += n(x[i])
    elif x[lic] == "SORN":
        sorn[x[gen]] += n(x[latest])
ks = q.index(start)
big = {g: a for g, a in road.items() if a[ks] >= 100000 and "MISSING" not in g.upper()}
tab = []
for g, a in big.items():
    peak = max(range(len(q)), key=lambda k: a[k])
    tab.append({"model": g, "end_2014": a[ks], "now": a[0], "left_pct": round(100 * a[0] / a[ks], 1), "off_road_now": sorn[g],
                "peak": head[q[peak]], "peak_count": a[peak]})
tab.sort(key=lambda t: t["left_pct"])
out = {"latest": head[latest], "start": head[start], "rows": rows, "cars_then": sum(a[ks] for a in road.values()), "cars_now": sum(a[0] for a in road.values()),
       "models": len(tab), "table": tab}
json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
print({k: v for k, v in out.items() if k != "table"})
for t in tab[:22] + [None] + tab[-14:]:
    print("..." if t is None else "%-28s %9s -> %9s  %5.1f%%  off road %7s  peak %s" % (t["model"], format(t["end_2014"], ","), format(t["now"], ","), t["left_pct"], format(t["off_road_now"], ","), t["peak"]))
