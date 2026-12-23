"""P-0621: E-026 and E-027 over a year of weeks, as coded (fixed UTC) and at the true local opens.

Uses scan.py's orb() and 0.12% cost unchanged, six coins, Binance spot 5m, 364 complete UTC days to 22 Dec 2026, cut
into 52 seven-day weeks. A week passes if its total after costs is above zero: scan.py's random-entry control holds
every entry long and short, so its mean is always minus the cost, and any week above zero beats it too.

Called before the run (23 Dec 2026): E-026 as coded passes about 40% of weeks, under 15% without its best day, and
loses over the year; the true London open is no better.

    /Users/triton/PROTEUS/.venv/bin/python3 /Users/triton/PROTEUS/experiments/2026-12-23-P-0621/year.py
"""
import json
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np

sys.path.insert(0, "/Users/triton/PROTEUS/edges/scan")
import scan  # noqa: E402

HERE = Path(__file__).resolve().parent
LAST = date(2026, 12, 22)
DAYS = [(LAST - timedelta(days=i)).isoformat() for i in range(364)][::-1]
WEEK = {d: i // 7 for i, d in enumerate(DAYS)}
COST = scan.COST["crypto"]


def utc_minute(d, zone, hh, mm):
    y, m, dd = map(int, d.split("-"))
    u = datetime(y, m, dd, hh, mm, tzinfo=ZoneInfo(zone)).astimezone(timezone.utc)
    return u.hour * 60 + u.minute


RULES = {
    "E-026 as coded, 07:00 UTC, day end": (lambda d: 420, None),
    "true London open 08:00 local, day end": (lambda d: utc_minute(d, "Europe/London", 8, 0), None),
    "E-027 as coded, 13:30 UTC, 1R": (lambda d: 810, 1),
    "true New York open 09:30 local, 1R": (lambda d: utc_minute(d, "America/New_York", 9, 30), 1),
}


def days_of(sym):
    by = defaultdict(list)
    for r in scan.binance_5m(sym, days=366):
        if r[1] in WEEK:
            by[r[1]].append(r[2:7])
    out = {}
    for d, rows in by.items():
        if len(rows) >= 280:  # scan.py's floor for a broken day
            a = np.array(rows, float)
            out[d] = {"min": a[:, 0], "o": a[:, 1], "h": a[:, 2], "l": a[:, 3], "c": a[:, 4], "n": len(a)}
    return out


with ThreadPoolExecutor(6) as ex:
    data = dict(zip(scan.COINS, ex.map(days_of, scan.COINS)))
out = {"days": {s: len(v) for s, v in data.items()}, "first": DAYS[0], "last": DAYS[-1]}
for name, (start, tgt) in RULES.items():
    per_day, nets = defaultdict(float), []
    for s in scan.COINS:
        for d, D in data[s].items():
            for e, side, j, en, xp in scan.orb(D, 3, tgt, start_min=start(d)):
                x = side * (xp / en - 1) - COST
                per_day[d] += x * 100
                nets.append(x * 100)
    weeks = [[per_day.get(d, 0.0) for d in DAYS if WEEK[d] == w] for w in range(52)]
    tot = np.array([sum(w) for w in weeks])
    nob = np.array([sum(w) - max(w) for w in weeks])
    up = tot > 0
    run3 = [i for i in range(49) if up[i] and up[i + 1] and up[i + 2]]
    day = np.array(sorted(per_day.values()))[::-1]
    out[name] = {"trades": len(nets), "mean_a_trade_pct": round(float(np.mean(nets)), 4),
                 "win_pct": round(100 * float((np.array(nets) > 0).mean()), 1),
                 "year_total_pct_points": round(float(tot.sum()), 1),
                 "gross_before_costs": round(float(sum(nets) + len(nets) * COST * 100), 1),
                 "weeks_passed_of_52": int(up.sum()), "passed_without_best_day": int((nob > 0).sum()),
                 "after_three_up_weeks_next_up": "%d of %d" % (sum(up[i + 3] for i in run3), len(run3)),
                 "total_without_best_5_days": round(float(day[5:].sum()), 1),
                 "t_by_day": round(float(day.mean() / day.std(ddof=1) * len(day) ** 0.5), 2),
                 "last3_weeks": [round(float(x), 2) for x in tot[-3:]]}
(HERE / "results.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
