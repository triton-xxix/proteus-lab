"""P-0591, D-031: E-020 (Gap fade 0.5%, with Gap fade 2% beside it) on the sessions its forward week registered.

Usage: /Users/triton/PROTEUS/.venv/bin/python3 rescore.py OUT.json

FORWARD.md (edges/scan/2026-11-20) registered 23, 24, 25, 27 and 30 Nov and said: if no scan's W1 is
exactly those sessions, score the registered sessions that exist with the rescore.py method from
experiments/2026-11-09-D-019-D-021 and say so. No scan holds 27 Nov: it closed at 13:00 ET, 54 five-minute
bars, under prepare()'s 70-bar floor. So, with scan.py's own functions unchanged:

  A  23, 24, 25, 30 Nov       the four registered sessions the scanner keeps (FORWARD.md's floor is four)
  B  A plus 27 Nov            the floor lowered to 50 so the half day counts; reported, not the scored figure

Pass line (FORWARD.md): week total after 0.03% costs above zero AND mean above the random-entry control mean.
"""
import inspect
import json
import sys

sys.path.insert(0, "/Users/triton/PROTEUS/edges/scan")
import scan  # noqa: E402

WANT = {"Gap fade 0.5%": "E-020", "Gap fade 2%": "E-020 (2%, reported)"}
A = {"2026-11-23", "2026-11-24", "2026-11-25", "2026-11-30"}
B = A | {"2026-11-27"}

raw = {s: scan.yahoo_5m(s) for s in scan.STOCKS}
strict = {s: scan.prepare(raw[s], "stock") for s in scan.STOCKS}
source = inspect.getsource(scan.prepare).replace("b - a < 70", "b - a < 50")
assert "b - a < 50" in source
exec(source, scan.__dict__)
loose = {s: scan.prepare(raw[s], "stock") for s in scan.STOCKS}
out = {"bars_27_nov": {s: sum(1 for r in raw[s] if r[1] == "2026-11-27") for s in scan.STOCKS},
       "sessions_kept_strict": sorted({D["date"] for s in scan.STOCKS for D in strict[s] if D["date"] in B})}
cost = scan.COST["stock"]


def read(days, dates, fn):
    trades = []
    for s in scan.STOCKS:
        for D in days[s]:
            if D["date"] not in dates:
                continue
            for e, side, j, en, ex in fn(D):
                hold = j - e + 1
                trades.append({"sym": s, "date": D["date"], "side": side, "hold": hold,
                               "net": side * (ex / en - 1) - cost,
                               "pool": scan.control_pool(D, side, hold, cost)})
    w = scan.score(trades, cost)
    w["per_day"] = {d: round(sum(t["net"] for t in trades if t["date"] == d) * 100, 3) for d in sorted(dates)}
    w["passes"] = bool(w["n"] and w["total_pct"] > 0 and w["mean_pct"] > w["control_mean_pct"])
    return w


for kind, name, fn in scan.RULES:
    if kind == "stock" and name in WANT:
        out[WANT[name]] = {"rule": name, "A_four_sessions": read(strict, A, fn), "B_five_with_27_nov": read(loose, B, fn)}
json.dump(out, open(sys.argv[1], "w"), indent=1)
print(json.dumps(out, indent=1))
