#!/usr/bin/env python3
"""P-0623: Epoch's 11.2-month lag for laptop-sized open models, refitted from their two CSVs, then
measured without any trend line. Called: refit within 0.3 of 11.2; the trend-free lag of the last three
small records longer than the first three; the widening not certain (bootstrap under 95%)."""
import csv
import json
import os
from datetime import date

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D0 = date(2024, 1, 1)
M = 365.25 / 12


def load(name):
    r = list(csv.DictReader(open(os.path.join(HERE, name))))
    return (np.array([(date.fromisoformat(x["Release date"]) - D0).days / M for x in r]),
            np.array([float(x["ECI score"]) for x in r]), [x["Model"] for x in r])


def lag_at(fs, ss, t):
    """Months between the frontier line reaching a score and the small line reaching it, at small-line date t."""
    return t - (np.polyval(ss, t) - fs[1]) / fs[0]


def main():
    ft, fy, fn = load("eci_all_models.csv")
    st, sy, sn = load("eci_open_weight_under_40b.csv")
    f, s = np.polyfit(ft, fy, 1), np.polyfit(st, sy, 1)
    span = np.linspace((date(2024, 1, 25) - D0).days / M, (date(2026, 12, 21) - D0).days / M, 400)
    seen = np.linspace(st.min(), st.max(), 400)
    out = {"frontier_per_year": round(f[0] * 12, 2), "small_per_year": round(s[0] * 12, 2),
           "lag_mean_jan24_dec26": round(float(np.mean(lag_at(f, s, span))), 2),
           "lag_mean_small_models_dates_only": round(float(np.mean(lag_at(f, s, seen))), 2),
           "lag_start": round(float(lag_at(f, s, span[0])), 2), "lag_end": round(float(lag_at(f, s, span[-1])), 2)}
    # Epoch's 6.3 to 16.2 can also be read forwards: take the frontier line at date t, and ask how long until the
    # small line gets there. For recent t that date is in the future, so the lag is a forecast.
    fwd = (np.polyval(f, span) - s[1]) / s[0] - span
    arrive = span + fwd
    end = span[-1]
    out["forward"] = {"mean": round(float(fwd.mean()), 2), "start": round(float(fwd[0]), 2), "end": round(float(fwd[-1]), 2),
                      "share_of_dates_arriving_after_21_dec_2026": round(float(np.mean(arrive > end)), 3),
                      "mean_where_already_arrived": round(float(fwd[arrive <= end].mean()), 2)}
    rng = np.random.default_rng(1)
    widen, lags = 0, []
    n = 0
    while n < 5000:
        i, j = rng.integers(0, len(ft), len(ft)), rng.integers(0, len(st), len(st))
        if len(set(i)) < 3 or len(set(j)) < 3:
            continue
        a, b = np.polyfit(ft[i], fy[i], 1), np.polyfit(st[j], sy[j], 1)
        lags.append(float(np.mean(lag_at(a, b, span))))
        widen += b[0] < a[0]
        n += 1
    out["bootstrap_lag_90"] = [round(float(x), 1) for x in np.percentile(lags, [5, 95])]
    out["bootstrap_share_small_slower"] = round(widen / n, 3)
    steps = []
    for t, y, name in zip(st, sy, sn):
        k = np.where(fy >= y)[0]
        first = ft[k[0]]
        steps.append({"model": name, "score": y, "matched": fn[k[0]], "lag_months": round(float(t - first), 1),
                      "censored": bool(k[0] == 0)})
    out["trend_free"] = steps
    ok = [x["lag_months"] for x in steps if not x["censored"]]
    out["trend_free_first3_last3"] = [round(float(np.mean(ok[:3])), 1), round(float(np.mean(ok[-3:])), 1)]
    out["trend_free_mean"] = round(float(np.mean(ok)), 1)
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
