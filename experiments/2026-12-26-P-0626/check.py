#!/usr/bin/env python3
"""P-0626: the worked example in adaptyteam/paywall-expert, recomputed from scratch, then its advice played out.
Example: old 4,000 users, 320 buyers at $6.99; new 4,100 users, 290 buyers at $8.99; 15% store fee.
Its advice: hold, keep going to about 12,000 a group, then decide. Called: +13.7% and about 12,000 both hold;
with no real difference the look-then-extend plan makes a wrong call about 8% of the time, not 5%;
if the true gain is half of what was seen, 12,000 settles it less than a third of the time."""
import json
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FEE = 0.85
A, B = (4000, 320, 6.99 * FEE), (4100, 290, 8.99 * FEE)
rng = np.random.default_rng(26)
RUNS = 400_000


def interval(n1, k1, v1, n2, k2, v2):
    p1, p2 = k1 / n1, k2 / n2
    d = p2 * v2 - p1 * v1
    se = np.sqrt(v1**2 * p1 * (1 - p1) / n1 + v2**2 * p2 * (1 - p2) / n2)
    return d, se


def plan(p1, p2, final):
    """First look at 4,000 and 4,100. If the 95% range includes zero, extend both groups to `final` and look once more."""
    k1, k2 = rng.binomial(A[0], p1, RUNS), rng.binomial(B[0], p2, RUNS)
    d, se = interval(A[0], k1, A[2], B[0], k2, B[2])
    first = np.where(d > 1.96 * se, 1, np.where(d < -1.96 * se, -1, 0))
    k1b = k1 + rng.binomial(final - A[0], p1, RUNS)
    k2b = k2 + rng.binomial(final - B[0], p2, RUNS)
    d2, se2 = interval(final, k1b, A[2], final, k2b, B[2])
    second = np.where(d2 > 1.96 * se2, 1, np.where(d2 < -1.96 * se2, -1, 0))
    done = np.where(first != 0, first, second)
    return {"ship": round(float((done == 1).mean()), 4), "roll_back": round(float((done == -1).mean()), 4),
            "still_unsettled": round(float((done == 0).mean()), 4), "one_look_ship": round(float((second == 1).mean()), 4),
            "one_look_roll_back": round(float((second == -1).mean()), 4)}


def main():
    d, se = interval(*A, *B)
    r1 = A[1] / A[0] * A[2]
    out = {"conversion": [A[1] / A[0], round(B[1] / B[0], 5)], "net_per_user": [round(r1, 4), round(r1 + d, 4)],
           "lift_pct": round(100 * d / r1, 2), "range_95": [round(d - 1.96 * se, 4), round(d + 1.96 * se, 4)],
           "z": round(d / se, 3)}
    v = lambda p, x: x * x * p * (1 - p)
    need = (1.95996 + 0.84162) ** 2 * (v(A[1] / A[0], A[2]) + v(B[1] / B[0], B[2])) / d**2
    out["needed_per_group"] = math.ceil(need)
    out["plan"] = {}
    for lift in (0, 5, 6.85, 10, 13.7):
        p2 = A[1] / A[0] * A[2] * (1 + lift / 100) / B[2]
        out["plan"][f"true gain {lift}%"] = plan(A[1] / A[0], p2, 12000)
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
