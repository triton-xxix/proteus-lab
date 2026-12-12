"""D-038: E-020 (Gap fade 0.5%, Gap fade 2% beside it) on its second registered forward week, 3, 4, 7, 8, 9 Dec 2026.

Usage: /Users/triton/PROTEUS/.venv/bin/python3 rescore.py OUT.json

FORWARD.md (edges/scan/2026-12-02) registered 3, 4, 7, 8 and 9 Dec. No scheduled scan's W1 is exactly those
sessions (the 9 Dec tag's W1 is 2 to 8 Dec, tonight's 7 to 11 Dec), so this scores the registered sessions with
scan.py's own functions unchanged, the method of experiments/2026-12-02-P-0591/rescore.py.

Pass line (FORWARD.md): 0.5% week total after 0.03% costs above zero AND mean above the random-entry control mean.
"""
import json
import sys

sys.path.insert(0, "/Users/triton/PROTEUS/edges/scan")
import scan  # noqa: E402

WANT = {"Gap fade 0.5%": "E-020", "Gap fade 2%": "E-020 (2%, reported)"}
SESSIONS = {"2026-12-03", "2026-12-04", "2026-12-07", "2026-12-08", "2026-12-09"}

raw = {s: scan.yahoo_5m(s) for s in scan.STOCKS}
days = {s: scan.prepare(raw[s], "stock") for s in scan.STOCKS}
cost = scan.COST["stock"]
out = {"sessions_kept": sorted({D["date"] for s in scan.STOCKS for D in days[s] if D["date"] in SESSIONS})}


def read(fn):
    trades = []
    for s in scan.STOCKS:
        for D in days[s]:
            if D["date"] not in SESSIONS:
                continue
            for e, side, j, en, ex in fn(D):
                hold = j - e + 1
                trades.append({"sym": s, "date": D["date"], "side": side, "hold": hold,
                               "net": side * (ex / en - 1) - cost,
                               "pool": scan.control_pool(D, side, hold, cost)})
    w = scan.score(trades, cost)
    w["per_day"] = {d: round(sum(t["net"] for t in trades if t["date"] == d) * 100, 3) for d in sorted(SESSIONS)}
    w["passes"] = bool(w["n"] and w["total_pct"] > 0 and w["mean_pct"] > w["control_mean_pct"])
    return w


for kind, name, fn in scan.RULES:
    if kind == "stock" and name in WANT:
        out[WANT[name]] = {"rule": name, "week": read(fn)}
json.dump(out, open(sys.argv[1], "w"), indent=1)
print(json.dumps(out, indent=1))
