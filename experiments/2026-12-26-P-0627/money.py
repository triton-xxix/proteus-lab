#!/usr/bin/env python3
"""The edge desk's 21 scored forward weeks in money, not passes. Each total is the registered verdict's own figure
(DUE.md), matched to the results file it came from for the trade count and the random-entry control.
Not a blind call on the total: I had added the 21 figures by eye (about +56 points) before writing this.
Called blind: random entry about -20 points; the desk's edge over random is not significant (p above 0.10)
once weeks that share a calendar week are kept together; without the best calendar week it is still positive."""
import glob
import itertools
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
WEEKS = [  # DUE row, edge, rule name in scan.py, registered total
    ("D-017", "E-011", "Morning direction into the afternoon", -8.57), ("D-017", "E-012", "ORB 30m, target 1R", -9.06),
    ("D-019", "E-013", "VWAP cross after 11:00, hold to close", 19.88), ("D-019", "E-014", "ORB 15m fade (failed break)", 7.50),
    ("D-019", "E-015", "ORB NY open 30m, target 1R", -7.00), ("D-019", "E-016", "Opening drive: first bar direction to 11:00", 0.87),
    ("D-025", "E-013", "VWAP cross after 11:00, hold to close", -7.88), ("D-025", "E-014", "ORB 15m fade (failed break)", -1.40),
    ("D-025", "E-016", "Opening drive: first bar direction to 11:00", 14.84),
    ("D-026", "E-017", "Gap and go 0.5%", -7.40), ("D-026", "E-018", "Opening reversal: fade first 30m to 13:00", -6.74),
    ("D-026", "E-019", "ORB 30m fade (failed break)", -7.72), ("D-029", "E-016", "Opening drive: first bar direction to 11:00", -13.07),
    ("D-031", "E-020", "Gap fade 0.5%", 32.38), ("D-038", "E-020", "Gap fade 0.5%", -10.86),
    ("D-040", "E-021", "ORB 30m, target 2R", 18.88), ("D-040", "E-022", "ORB 15m, target 2R", 15.53),
    ("D-041", "E-023", "RSI(2) 15m, 5/95", -8.48), ("D-041", "E-024", "Bollinger 20/2 reversion", -12.17),
    ("D-043", "E-021", "ORB 30m, target 2R", 28.03), ("D-043", "E-022", "ORB 15m, target 2R", 18.17)]
# D-021's two rows ran in the same week as D-019's, and D-027's sat one session after D-026's: grouped with them.


def blocks(x, src):
    """Every dict that looks like a scored week, wherever it sits in a results file."""
    if isinstance(x, dict):
        if {"n", "total_pct", "control_mean_pct"} <= set(x):
            yield x, src
        for v in x.values():
            yield from blocks(v, src)
    elif isinstance(x, list):
        for v in x:
            yield from blocks(v, src)


def main():
    pool = []
    root = "/Users/triton/PROTEUS/"
    # First run matched on the total alone and took other rules' weeks that happened to share it. Now the rule's
    # own row and its W1 only; the two rescored weeks come from their own files.
    for p in sorted(glob.glob(root + "edges/scan/20*/results.json")):
        for r in json.load(open(p))["rules"]:
            pool.append((dict(r["W1"], rule=r["rule"]), p.replace(root, "")))
    for p in ("experiments/2026-12-02-P-0591/rescore.json", "experiments/2026-12-12-D-038/results.json"):
        pool += [(dict(b, rule="Gap fade 0.5%"), s) for b, s in blocks(json.load(open(root + p)), p)]
    rows, missing = [], []
    for due, edge, rule, total in WEEKS:
        hit = [(b, s) for b, s in pool if b["rule"] == rule and b["n"] and abs(b["total_pct"] - total) < 0.0101]
        if not hit:
            missing.append((due, edge, total))
            continue
        b, s = hit[0]
        rows.append({"due": due, "edge": edge, "rule": rule, "total": b["total_pct"], "n": b["n"],
                     "random": round(b["control_mean_pct"] * b["n"], 2), "from": s, "matches": len({(h[0]['n'], h[0]['control_mean_pct']) for h in hit})})
    for r in rows:
        r["over_random"] = round(r["total"] - r["random"], 2)
        print(r["due"], r["edge"], r["n"], r["total"], "random", r["random"], "matches", r["matches"], r["from"])
    print("missing", missing)
    groups = {}
    for r in rows:
        g = groups.setdefault(r["due"], {"total": 0, "over": 0})
        g["total"] += r["total"]
        g["over"] += r["over_random"]

    def flip_p(vals):
        obs, hits, n = sum(vals), 0, 0
        for signs in itertools.product((1, -1), repeat=len(vals)):
            n += 1
            hits += sum(a * b for a, b in zip(signs, vals)) >= obs - 1e-9
        return round(hits / n, 3)
    tot = sum(r["total"] for r in rows)
    n = sum(r["n"] for r in rows)
    over = [g["over"] for g in groups.values()]
    best = max(groups, key=lambda k: groups[k]["total"])
    last = [r for r in rows if r["due"] in ("D-040", "D-043")]
    out = {"weeks": len(rows), "missing": missing, "trades": n, "total_points": round(tot, 1), "per_trade_pct": round(tot / n, 4),
           "random_points": round(sum(r["random"] for r in rows), 1), "over_random_points": round(sum(over), 1),
           "calendar_groups": {k: round(v["total"], 1) for k, v in groups.items()}, "groups_up": sum(v["total"] > 0 for v in groups.values()),
           "sign_flip_p_one_sided": flip_p(over), "best_group": best, "without_best_group": round(tot - groups[best]["total"], 1),
           "without_E021_E022": round(tot - sum(r["total"] for r in last), 1), "rows": rows}
    print(json.dumps({k: v for k, v in out.items() if k != "rows"}, indent=1))
    json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
