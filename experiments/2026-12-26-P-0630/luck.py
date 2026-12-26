#!/usr/bin/env python3
"""P-0630: the luck figure D-045 should be read against. Written before the third week of E-021 and E-022 is known.

Null: no stock rule has an edge. Take the scanner's own 36 stock rules on the 5-minute bars Yahoo still holds, remove
each rule's average gross return a trade, then build made-up seasons by drawing real days at random, the same day for
every rule, so rules that win together still win together. Costs stay in. Then run the desk: each week any rule up three
weeks running that has not been sent before goes forward; a pass is a week above zero; a fail ends it.
Season = 3 warm-up weeks plus 10 forward weeks, the desk's 23 Oct to 30 Dec.
Called: at least one rule passes three straight in about 60% of seasons; 10 to 15 rules are sent."""
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor

import numpy as np

sys.path.insert(0, "/Users/triton/PROTEUS/edges/scan")
import scan  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
SEASONS, WARM, FWD = 20000, 3, 10
rng = np.random.default_rng(30)


def desk(up):
    """up: weeks x rules, True where the week was above zero. Returns rules sent and the longest pass run of each."""
    sent = {}
    for w in range(WARM, up.shape[0]):
        for r in np.nonzero(up[w - 3:w].all(axis=0))[0]:
            sent.setdefault(int(r), w)
    runs = {}
    for r, w in sent.items():
        k = 0
        while w + k < up.shape[0] and up[w + k, r]:
            k += 1
        runs[r] = (k, w + k >= up.shape[0])
    return runs


def main():
    with ThreadPoolExecutor(4) as ex:
        raw = dict(zip(scan.STOCKS, ex.map(scan.yahoo_5m, scan.STOCKS)))
    days = {s: scan.prepare(raw[s], "stock") for s in scan.STOCKS}
    dates = sorted({D["date"] for s in days for D in days[s]})
    rules = [(n, f) for k, n, f in scan.RULES if k == "stock"]
    G, N = np.zeros((len(dates), len(rules))), np.zeros((len(dates), len(rules)))
    at = {d: i for i, d in enumerate(dates)}
    for s in scan.STOCKS:
        for D in days[s]:
            for r, (_, fn) in enumerate(rules):
                for e, side, j, en, xp in fn(D):
                    G[at[D["date"]], r] += side * (xp / en - 1) * 100
                    N[at[D["date"]], r] += 1
    flat = G - N * (G.sum(0) / N.sum(0)) - N * scan.COST["stock"] * 100
    real_up_share = float(np.mean([(G[i:i + 5].sum(0) - N[i:i + 5].sum(0) * scan.COST["stock"] * 100 > 0).mean() for i in range(0, len(dates) - 4, 5)]))
    names = [n for n, _ in rules]
    orb = [i for i, n in enumerate(names) if n.startswith("ORB 15m, target") or n.startswith("ORB 30m, target")]
    any3 = any2 = orb3 = 0
    sent, first, first_n, up_share = [], 0, 0, 0.0
    for _ in range(SEASONS):
        pick = rng.integers(0, len(dates), (WARM + FWD, 5))
        up = flat[pick].sum(axis=1) > 0
        up_share += up.mean()
        runs = desk(up)
        sent.append(len(runs))
        ks = [k for k, _ in runs.values()]
        any3 += any(k >= 3 for k in ks)
        any2 += any(k >= 2 for k in ks)
        orb3 += any(runs[r][0] >= 3 for r in orb if r in runs)
        first += sum(k >= 1 for k in ks)
        first_n += len([1 for k, cut in runs.values() if k or not cut])
    out = {"days": len(dates), "first": dates[0], "last": dates[-1], "rules": len(rules), "seasons": SEASONS,
           "real_weeks_up_share": round(real_up_share, 3), "null_weeks_up_share": round(up_share / SEASONS, 3),
           "rules_sent_median": float(np.median(sent)), "rules_sent_5_95": [float(x) for x in np.percentile(sent, [5, 95])],
           "null_first_week_pass_rate": round(first / first_n, 3),
           "any_rule_two_straight": round(any2 / SEASONS, 3), "any_rule_three_straight": round(any3 / SEASONS, 3),
           "a_15m_or_30m_range_break_three_straight": round(orb3 / SEASONS, 3)}
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
