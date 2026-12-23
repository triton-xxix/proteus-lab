"""D-046: E-026 and E-027 on their registered UTC days, 24 to 30 Dec 2026, with scan.py's functions unchanged.

Usage: /Users/triton/PROTEUS/.venv/bin/python3 rescore_coins.py OUT.json [FIRST_DAY]
FIRST_DAY defaults to 2026-12-24. Pass 2026-12-16 to check the script against the ladder's own W1.
"""
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta

sys.path.insert(0, "/Users/triton/PROTEUS/edges/scan")
import scan  # noqa: E402

WANT = {"ORB London open 15m, target day end": "E-026",
        "ORB London open 30m, target day end": "beside E-026, not scored",
        "ORB NY open 15m, target 1R": "E-027",
        "ORB NY open 30m, target 1R": "beside E-027 (E-015), not scored"}
first = date.fromisoformat(sys.argv[2] if len(sys.argv) > 2 else "2026-12-24")
DAYS = {(first + timedelta(days=i)).isoformat() for i in range(7)}

with ThreadPoolExecutor(3) as ex:
    raw = dict(zip(scan.COINS, ex.map(scan.binance_5m, scan.COINS)))
days = {s: scan.prepare(raw[s], "crypto") for s in scan.COINS}
cost = scan.COST["crypto"]
kept = sorted({D["date"] for s in scan.COINS for D in days[s] if D["date"] in DAYS})
out = {"registered": sorted(DAYS), "days_kept": kept, "enough_days": len(kept) >= 6}
for kind, name, fn in scan.RULES:
    if kind != "crypto" or name not in WANT:
        continue
    trades = []
    for s in scan.COINS:
        for D in days[s]:
            if D["date"] not in DAYS:
                continue
            for e, side, j, en, ex_ in fn(D):
                hold = j - e + 1
                trades.append({"sym": s, "date": D["date"], "side": side, "hold": hold,
                               "net": side * (ex_ / en - 1) - cost,
                               "pool": scan.control_pool(D, side, hold, cost)})
    w = scan.score(trades, cost)
    w["per_day"] = {d: round(sum(t["net"] for t in trades if t["date"] == d) * 100, 3) for d in kept}
    w["passes"] = bool(w["n"] and w["total_pct"] > 0 and w["mean_pct"] > w["control_mean_pct"])
    out[name] = {"id": WANT[name], "week": w}
json.dump(out, open(sys.argv[1], "w"), indent=1)
print(json.dumps(out, indent=1))
