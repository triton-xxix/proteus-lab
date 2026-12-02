"""P-0486: permutation p for ICON's low-cloud gap at each station (shuffle the low flag, 20,000 draws)."""
import json
import pathlib
import random

HERE = pathlib.Path(__file__).parent
res = json.loads((HERE / "icon-results.json").read_text())
out = {}
rng = random.Random(20261202)
for city, r in res.items():
    e = [x["icon_err"] for x in r["rows"]]
    f = [x["low"] for x in r["rows"]]
    k = sum(f)

    def gap(flags):
        a = [x for x, g in zip(e, flags) if g]
        b = [x for x, g in zip(e, flags) if not g]
        return sum(a) / len(a) - sum(b) / len(b)

    g0 = gap(f)
    n = 20000
    hits = 0
    for _ in range(n):
        s = [True] * k + [False] * (len(e) - k)
        rng.shuffle(s)
        if abs(gap(s)) >= abs(g0):
            hits += 1
    out[city] = {"gap": round(g0, 3), "low_n": k, "days": len(e), "p_two_sided": round(hits / n, 4)}
(HERE / "perm.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out))
