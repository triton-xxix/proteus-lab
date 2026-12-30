"""P-0633: scan.py's new day_p against regroup.py's p_day on the same windows, from the saved bars. No network."""
import gzip
import json
import os
import sys

sys.path.insert(0, "/Users/triton/PROTEUS/edges/scan")
import scan  # noqa: E402

BARS = "/Users/triton/PROTEUS/sandbox/orb-strangers"
want = {(r["rule"], r["weeks_back"]): r for r in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.json")))["all"]}
cost = scan.COST["stock"]
days = {s: [D for D in scan.prepare([tuple(r) for r in json.loads(gzip.open("%s/%s.json.gz" % (BARS, s), "rt").read())], "stock")
            if D["date"] <= "2026-12-29"] for s in scan.STOCKS}
bl = scan.blocks({D["date"] for s in days for D in days[s]}, 5)
worst = 0
for name in ("ORB 30m, target 2R", "ORB 15m, target 2R", "Gap fade 0.5%", "Opening drive: first bar direction to 11:00", "RSI(2) 5m, 20/80"):
    fn = next(f for k, n, f in scan.RULES if k == "stock" and n == name)
    for w in (0, 2, 5):
        keep = bl[w] | bl[w + 1] | bl[w + 2]
        tr = [{"date": D["date"], "side": side, "net": side * (ex / en - 1) - cost, "pool": scan.control_pool(D, side, j - e + 1, cost)}
              for s in days for D in days[s] if D["date"] in keep for e, side, j, en, ex in fn(D)]
        got, exp = scan.day_p(tr, cost), want[name, w]["p_day"]
        worst = max(worst, abs(got - exp))
        print("%-45s back %d  scan.py %.3f  regroup.py %.3f" % (name, w, got, exp))
print("largest gap %.3f" % worst, "OK" if worst < 0.05 else "MISMATCH")
