"""P-0634: P-0620's day trader (arXiv 2612.31948's recipe) with bigger bets.

P-0620's trader bets a quarter of the account a day. Here the daily position is L times the whole account, for
L = 0.25, 1, 2 and 5 (5 is the most UK rules let a retail customer borrow on a single share by CFD). Return sd 2% a
day, normal; skill is the correlation (IC) between the trader's score and the day's return; cost 0.05% of the
position a round trip; 240 days. Overnight gaps, fat tails, margin calls and borrowing fees are left out, and
every one of them makes the borrowed cases worse. Halved = the account closed any day at half its start or less.

Called before the run (30 Dec 2026): at 10,000 pounds the share of days called right falls from 65% to about 54% at
1x and 53% at 5x, so nearly all the relief comes from using the whole account and little from borrowing; with the
paper's skill (IC 0.01), under 1% of accounts halve at 1x, about 15% at 2x and about 75% at 5x.

    /Users/triton/PROTEUS/.venv/bin/python3 leverage.py
"""
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SD, DAYS, HOURS, COST, WAGE = 0.02, 240, 480, 0.0005, 12.71
SIZES = (0.25, 1, 2, 5)
right = lambda ic: round(100 * (0.5 + np.arcsin(ic) / np.pi), 1)


def year(ic, L, n, seed):
    """Final multiple of the account and whether it ever closed at half or less."""
    rng = np.random.default_rng(seed)
    g, low = np.ones(n), np.ones(n)
    for _ in range(DAYS):
        s, e = rng.standard_normal(n), rng.standard_normal(n)
        g = g * np.maximum(1 + L * (np.sign(s) * SD * (ic * s + np.sqrt(1 - ic * ic) * e) - COST), 0)
        low = np.minimum(low, g)
    return g, low <= 0.5


out = {"wage": WAGE, "need": {}, "small_skill": {}}
for cap in (1000, 10000, 100000):
    target = 1 + WAGE * HOURS / cap
    out["need"][cap] = {"gain_needed_pct": round(100 * (target - 1), 1)}
    for L in SIZES:
        lo, hi = 0.0, 1.0
        for _ in range(11):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if np.median(year(mid, L, 3000, 7)[0]) < target else (lo, mid)
        if hi > 0.999:
            out["need"][cap][L] = "out of reach"
            continue
        g, half = year(hi, L, 20000, 8)
        out["need"][cap][L] = {"ic": round(hi, 3), "days_right_pct": right(hi), "halved_pct": round(100 * half.mean(), 1),
                               "lost_money_pct": round(100 * (g < 1).mean(), 1)}
for ic in (0.0, 0.01, 0.05):
    out["small_skill"][ic] = {"days_right_pct": right(ic)}
    for L in SIZES:
        g, half = year(ic, L, 40000, 9)
        out["small_skill"][ic][L] = {"median_multiple": round(float(np.median(g)), 3), "halved_pct": round(100 * half.mean(), 1),
                                     "ended_up_pct": round(100 * (g > 1).mean(), 1), "doubled_pct": round(100 * (g >= 2).mean(), 1)}
(HERE / "results.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
