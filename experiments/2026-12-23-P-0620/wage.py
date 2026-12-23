"""Rebuild arXiv 2612.31948's day-trader simulation from its Appendix A, then ask what skill earns a minimum wage.

Recipe (Appendix A): half the account in a fund, half in cash; each day a position of half the current cash; return
sd 2% a day; score S has correlation IC with the return; long on a positive score, short on a negative one; cost
0.05% of the position a round trip; 240 days a year, 2 hours a day. The fund is identical in both accounts, so it
cancels: beating holding means the cash ends above where it began. The paper's own code was not seen.

Called before the run (23 Dec 2026): 22% of traders beat holding (paper 22.05%). For a median trader on 480 hours
a year to earn the wage, the IC needed is about 0.10 at 100,000 pounds, 0.4 at 10,000, and out of reach (over 0.6)
at 1,000.

    /Users/triton/PROTEUS/.venv/bin/python3 wage.py HOURLY_WAGE
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
WAGE = float(sys.argv[1])
SD, DAYS, HOURS = 0.02, 240, 480
BAL = np.array([2500, 12500, 22500, 27500, 40000, 100000.0])
SHARE = np.array([27.6, 8.8, 1.7, 6.7, 12.3, 42.8])


def growth(rng, n, years, ic, cost, wait=False):
    """cash multiple at each year end, n traders"""
    g = np.ones(n)
    out = []
    for _ in range(years):
        for _ in range(DAYS):
            s, e = rng.standard_normal(n), rng.standard_normal(n)
            r = SD * (ic * s + np.sqrt(1 - ic * ic) * e)
            trade = np.abs(s) > cost / (SD * ic) if wait else np.ones(n, bool)
            g *= 1 + np.where(trade, 0.5 * (np.sign(s) * r - cost), 0)
        out.append(g.copy())
    return out


rng = np.random.default_rng(31948)
n = 10000
bal = rng.choice(BAL, n, p=SHARE / SHARE.sum())
out = {"paper": {"beat_5y": 0.2205, "beat_1y": 0.357, "median_wage_5y": -0.75, "five_in_a_row": 63, "free_beat_5y": 0.539,
                 "wait_beat_5y": 0.4912, "ic05_beat_1y": 0.561, "ic10_beat_1y": 0.781}}
g = growth(rng, n, 5, 0.01, 0.0005)
yr = np.array([g[0]] + [g[i] / g[i - 1] for i in range(1, 5)])
out["mine"] = {"beat_5y": float((g[4] > 1).mean()), "beat_1y": float((g[0] > 1).mean()),
               "median_wage_5y": round(float(np.median(bal / 2 * (g[4] - 1) / (5 * HOURS))), 3),
               "five_in_a_row": int((yr > 1).all(0).sum()),
               "free_beat_5y": float((growth(rng, n, 5, 0.01, 0.0)[4] > 1).mean()),
               "wait_beat_5y": float((growth(rng, n, 5, 0.01, 0.0005, True)[4] > 1).mean()),
               "ic05_beat_1y": float((growth(rng, n, 1, 0.05, 0.0005)[0] > 1).mean()),
               "ic10_beat_1y": float((growth(rng, n, 1, 0.10, 0.0005)[0] > 1).mean())}
need = {}
for cap in (1000, 10000, 100000):
    target = 1 + WAGE * HOURS / (cap / 2)   # cash multiple a year that pays the wage
    lo, hi = 0.0, 1.0
    for _ in range(12):
        mid = (lo + hi) / 2
        m = float(np.median(growth(np.random.default_rng(7), 3000, 1, mid, 0.0005)[0]))
        lo, hi = (mid, hi) if m < target else (lo, mid)
    right = 0.5 + np.arcsin(hi) / np.pi     # share of days the direction is called right, bivariate normal
    need[cap] = {"needed_gain_on_account_pct": round(100 * WAGE * HOURS / cap, 1), "ic": round(hi, 3),
                 "days_called_right_pct": round(100 * right, 1)}
out["wage"] = WAGE
out["skill_for_the_wage_first_year"] = need
(HERE / "results.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
