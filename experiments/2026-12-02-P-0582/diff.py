"""P-0582: diff Yahoo 5m bars between leg one (26 Nov 23:35Z) and leg two (2 Dec) by timestamp."""
import datetime as dt
import json
import pathlib

HERE = pathlib.Path(__file__).parent
L1 = HERE.parent / "2026-11-26-P-0573" / "leg1"
L2 = HERE / "leg2"
STOCKS = ["SPY", "QQQ", "IWM", "TSLA", "NVDA", "META", "AMD", "AAPL", "AMZN", "MSFT", "GOOGL", "NFLX"]
LAST5 = {"2026-11-19", "2026-11-20", "2026-11-23", "2026-11-24", "2026-11-25"}
HOLE = ("2026-11-05T17:15", "2026-11-05T18:30")
F = ("open", "high", "low", "close", "volume")


def bars(path):
    r = json.loads(path.read_text())["chart"]["result"][0]
    q = r["indicators"]["quote"][0]
    out = {}
    for i, t in enumerate(r["timestamp"]):
        k = dt.datetime.fromtimestamp(t, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M")
        out[k] = tuple(q[f][i] for f in F)
    return out


def same(a, b, f):
    if a is None or b is None:
        return a is None and b is None
    return abs(a - b) <= (0 if f == "volume" else 1e-6 * max(1, abs(a)))


tot = {"last5": [0, 0], "older": [0, 0], "mid": [0, 0]}
by_field = {"last5": {f: 0 for f in F}, "older": {f: 0 for f in F}}
hole = {}
per = {}
for s in STOCKS:
    a, b = bars(L1 / f"{s}.json"), bars(L2 / f"{s}.json")
    common = sorted(set(a) & set(b))
    ch = 0
    for k in common:
        day = k[:10]
        grp = "last5" if day in LAST5 else ("older" if day < "2026-11-19" else "mid")
        diff = [f for f, x, y in zip(F, a[k], b[k]) if not same(x, y, f)]
        tot[grp][1] += 1
        if diff:
            tot[grp][0] += 1
            ch += 1
            if grp in by_field:
                for f in diff:
                    by_field[grp][f] += 1
    in_hole = [k for k in common if HOLE[0] <= k <= HOLE[1]]
    hole[s] = {"bars": len(in_hole), "null_close_leg1": sum(1 for k in in_hole if a[k][3] is None),
               "null_close_leg2": sum(1 for k in in_hole if b[k][3] is None),
               "missing_leg1": sum(1 for k in in_hole if k not in a), "present_leg2": len(in_hole)}
    per[s] = {"common": len(common), "changed": ch, "only_leg1": len(set(a) - set(b)), "only_leg2": len(set(b) - set(a))}
out = {"share_changed": {g: {"changed": c, "bars": n, "share": round(c / n, 4) if n else None} for g, (c, n) in tot.items()},
       "by_field": by_field, "hole_5nov": hole, "per_symbol": per}
(HERE / "diff.json").write_text(json.dumps(out, indent=1))
print(json.dumps({k: out[k] for k in ("share_changed", "by_field")}))
print(json.dumps(hole["SPY"]), json.dumps(per["SPY"]))
