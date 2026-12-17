"""Where the exchange book lost: me minus market by kind of market, lead and side. Reads BOOK.csv only."""
import csv
import json
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE.parents[1] / "exchange" / "BOOK.csv")))
cols = list(rows[0])
print("columns", cols)
pcol = [c for c in cols if c in ("p", "my_p", "prob")][0]


def f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


res = [c for c in cols if c in ("result", "outcome", "state")][0]
done = [r for r in rows if r[res] in ("winner", "loser") and f(r["market_mid"]) is not None]


def line(name, rs):
    d = []
    for r in rs:
        y = 1.0 if r[res] == "winner" else 0.0
        d.append((f(r[pcol]) - y) ** 2 - (f(r["market_mid"]) - y) ** 2)
    n = len(d)
    if not n:
        return {"group": name, "n": 0}
    m = sum(d) / n
    se = math.sqrt(sum((x - m) ** 2 for x in d) / (n - 1) / n) if n > 1 else None
    return {"group": name, "n": n, "me_minus_market": round(m, 4), "se": round(se, 4) if se else None,
            "wins": sum(r[res] == "winner" for r in rs),
            "mean_p": round(sum(f(r[pcol]) for r in rs) / n, 3),
            "mean_mid": round(sum(f(r["market_mid"]) for r in rs) / n, 3)}


text = lambda r: " ".join(str(v) for v in r.values())
w = [r for r in done if "Weather in" in text(r)]
o = [r for r in done if "Weather in" not in text(r)]
half = len(done) // 2
out = [line("all", done), line("weather", w), line("not weather", o),
       line("first half", done[:half]), line("second half", done[half:]),
       line("I was above the market", [r for r in done if f(r[pcol]) > f(r["market_mid"])]),
       line("I was below the market", [r for r in done if f(r[pcol]) < f(r["market_mid"])])]
for x in out:
    print(x)
json.dump(out, open(HERE / "split.json", "w"), indent=1)
