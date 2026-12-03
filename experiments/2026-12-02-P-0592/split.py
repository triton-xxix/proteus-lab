"""P-0592: scan.py's crypto Asian range sweep fade split by a 20-day EMA trend (with, against, ranging).

Usage: /Users/triton/PROTEUS/.venv/bin/python3 split.py OUT.json
scan.py is imported and not edited. Trend for a trade on day d uses only daily closes up to d-1.
"""
import json
import sys
from datetime import datetime, timezone

sys.path.insert(0, "/Users/triton/PROTEUS/edges/scan")
import scan  # noqa: E402

RULE = "Asian range sweep fade"
fn = next(f for k, n, f in scan.RULES if k == "crypto" and n == RULE)
cost = scan.COST["crypto"]


def daily_trend(sym):
    d = scan.getj("https://api.binance.com/api/v3/klines?symbol=%s&interval=1d&limit=90" % sym)
    closes = [(datetime.fromtimestamp(k[0] / 1000, tz=timezone.utc).date().isoformat(), float(k[4])) for k in d]
    ema, out, a = None, {}, 2 / 21
    for i, (day, c) in enumerate(closes):
        if i + 1 < len(closes):
            ema = c if ema is None else a * c + (1 - a) * ema
            if i >= 20:  # warm-up
                x = c / ema - 1
                out[closes[i + 1][0]] = 1 if x > 0.005 else -1 if x < -0.005 else 0
    return out


days, trend = {}, {}
for s in scan.COINS:
    days[s] = scan.prepare(scan.binance_5m(s), "crypto")
    trend[s] = daily_trend(s)
bl = scan.blocks({D["date"] for s in scan.COINS for D in days[s]}, 7)[:3]
groups = {g: [[] for _ in bl] for g in ("with", "against", "ranging", "all")}
for s in scan.COINS:
    for D in days[s]:
        bi = next((i for i, b in enumerate(bl) if D["date"] in b), None)
        if bi is None:
            continue
        for e, side, j, en, ex in fn(D):
            hold = j - e + 1
            t = {"sym": s, "date": D["date"], "side": side, "hold": hold, "net": side * (ex / en - 1) - cost,
                 "pool": scan.control_pool(D, side, hold, cost)}
            tr = trend[s].get(D["date"])
            g = "ranging" if not tr else ("with" if tr == side else "against")
            groups[g][bi].append(t)
            groups["all"][bi].append(t)
out = {"rule": RULE, "weeks": [sorted(b) for b in bl], "groups": {}}
for g, per in groups.items():
    pooled = [t for b in per for t in b]
    out["groups"][g] = {"pooled_W1_W3": scan.score(pooled, cost),
                        "by_week": [scan.score(b, cost) for b in per],
                        "wins": sum(1 for t in pooled if t["net"] > 0),
                        "sides": {"long": sum(1 for t in pooled if t["side"] > 0), "short": sum(1 for t in pooled if t["side"] < 0)}}
out["trend_days"] = {s: {"up": sum(1 for v in trend[s].values() if v > 0), "down": sum(1 for v in trend[s].values() if v < 0),
                         "flat": sum(1 for v in trend[s].values() if v == 0)} for s in scan.COINS}
json.dump(out, open(sys.argv[1], "w"), indent=1)
print(json.dumps({g: v["pooled_W1_W3"] | {"sides": v["sides"]} for g, v in out["groups"].items()}, indent=1))
