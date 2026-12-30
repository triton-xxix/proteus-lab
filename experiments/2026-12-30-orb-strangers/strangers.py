#!/usr/bin/env python3
"""The range break on strangers: pull, score, and a check of the control on noise. Rules in TEST.md.

    PY=/Users/triton/PROTEUS/.venv/bin/python3
    $PY strangers.py smoke   synthetic noise only: how often each control calls luck an edge
    $PY strangers.py pull    Yahoo 5-minute bars, saved under sandbox/orb-strangers/ (kept out of the repo)
    $PY strangers.py score   writes results.json

The rule, the fills and the cost are imported from edges/scan/scan.py, not copied.
"""
import gzip
import hashlib
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, "/Users/triton/PROTEUS/edges/scan")
import scan  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BARS = "/Users/triton/PROTEUS/sandbox/orb-strangers"
LAST = "2026-12-29"      # last session counted
SPLIT = "2026-11-12"     # first session of the ladder that found the rules
MIN_SESSIONS = 40
DRAWS = 5000
COST = scan.COST["stock"]
RULES = {"E-021 (30m, 2R)": (6, 2), "E-022 (15m, 2R)": (3, 2)}
BESIDE = {"30m, 1R": (6, 1), "30m, close": (6, None), "15m, 1R": (3, 1), "15m, close": (3, None)}


def trades_of(days, k, tgt):
    out = []
    for sym, ds in days.items():
        for D in ds:
            for e, side, j, en, ex in scan.orb(D, k, tgt):
                hold = j - e + 1
                starts = np.arange(0, D["n"] - hold + 1)
                out.append({"sym": sym, "date": D["date"], "side": side, "hold": hold,
                            "net": side * (ex / en - 1) - COST,
                            "moves": D["c"][starts + hold - 1] / D["o"][starts] - 1})
    return out


def day_means(tr):
    by = {}
    for t in tr:
        by.setdefault(t["date"], []).append(t["net"])
    ds = sorted(by)
    return ds, np.array([np.mean(by[d]) for d in ds])


def grouped_control(tr, rng, draws=DRAWS):
    """One random entry time and one random flip per day, shared by every stock that day."""
    by = {}
    for t in tr:
        by.setdefault(t["date"], []).append(t)
    tot = np.zeros(draws)
    for d in sorted(by):
        u, s = rng.random(draws), rng.choice([-1.0, 1.0], draws)
        acc = np.zeros(draws)
        for t in by[d]:
            m = t["moves"]
            acc += s * t["side"] * m[(u * len(m)).astype(int)]
        tot += acc / len(by[d])
    return tot / len(by) - COST


def loose_control(tr, rng, draws=300):
    """The scanner's own control: every trade drawn separately."""
    tot = np.zeros(draws)
    for t in tr:
        m = t["moves"]
        tot += rng.choice([-1.0, 1.0], draws) * m[rng.integers(len(m), size=draws)]
    return tot / len(tr) - COST


def summarise(tr, rng):
    if not tr:
        return {"trades": 0}
    ds, dm = day_means(tr)
    ctl = grouped_control(tr, rng)
    nets = np.array([t["net"] for t in tr])
    boot = dm[rng.integers(len(dm), size=(DRAWS, len(dm)))].mean(axis=1)
    pc = lambda x: round(float(x) * 100, 4)
    return {"trades": len(tr), "days": len(ds), "mean_day_pct": pc(dm.mean()),
            "ci95_pct": [pc(np.percentile(boot, 2.5)), pc(np.percentile(boot, 97.5))],
            "p_grouped": round(float((ctl >= dm.mean()).mean()), 4),
            "control_mean_pct": pc(ctl.mean()), "control_sd_pct": pc(ctl.std()),
            "without_best_day_pct": pc(np.delete(dm, dm.argmax()).mean()), "best_day": ds[int(dm.argmax())],
            "best_day_pct": pc(dm.max()), "days_up": int((dm > 0).sum()),
            "mean_trade_pct": pc(nets.mean()), "total_pct": round(float(nets.sum() * 100), 2),
            "win_pct": round(float((nets > 0).mean() * 100), 1), "long_share": round(float(np.mean([t["side"] > 0 for t in tr])), 3),
            "p_scanner_control": round(float((loose_control(tr, rng) >= nets.mean()).mean()), 4)}


def smoke():
    """Noise with a shared market factor, no edge. A fair control says p < 0.05 about one time in twenty."""
    rng = np.random.default_rng(1)
    reps, stocks, n_days, n, sub = 200, 20, 40, 78, 5
    hits = {"grouped": 0, "scanner": 0}
    for _ in range(reps):
        days = {}
        mk = rng.normal(0, 0.0004, (n_days, n, sub))
        for s in range(stocks):
            path = np.exp(np.cumsum((mk + rng.normal(0, 0.0004, mk.shape)).reshape(n_days, -1), axis=1)) * 100
            path = np.concatenate([np.full((n_days, 1), 100.0), path], axis=1)
            ds = []
            for d in range(n_days):
                o = path[d, 0:-1:sub]
                w = np.array([path[d, i * sub:i * sub + sub + 1] for i in range(n)])
                ds.append({"date": "d%03d" % d, "n": n, "o": o, "h": w.max(axis=1), "l": w.min(axis=1), "c": w[:, -1]})
            days[s] = ds
        tr = trades_of(days, 6, 2)
        _, dm = day_means(tr)
        hits["grouped"] += (grouped_control(tr, rng, 1000) >= dm.mean()).mean() < 0.05
        hits["scanner"] += (loose_control(tr, rng) >= np.mean([t["net"] for t in tr])).mean() < 0.05
    out = {"noise_universes": reps, "stocks": stocks, "days": n_days,
           "false_alarm_share_at_0.05": {k: round(float(v) / reps, 3) for k, v in hits.items()}}
    json.dump(out, open(os.path.join(HERE, "smoke.json"), "w"), indent=1)
    print(out)


def pull():
    os.makedirs(BARS, exist_ok=True)
    syms = json.load(open(os.path.join(HERE, "universe.json")))["strangers"] + scan.STOCKS
    failed = {}
    for s in syms:
        path = os.path.join(BARS, s + ".json.gz")
        if os.path.exists(path):
            continue
        try:
            rows = scan.yahoo_5m(s)
        except Exception as e:
            failed[s] = repr(e)[:120]
            continue
        with gzip.open(path, "wt") as f:
            json.dump(rows, f)
        time.sleep(0.4)
    print("saved", len([f for f in os.listdir(BARS) if f.endswith(".gz")]), "of", len(syms), "failed", failed)


def load(syms):
    days, dropped, sha = {}, {}, hashlib.sha256()
    for s in syms:
        path = os.path.join(BARS, s + ".json.gz")
        if not os.path.exists(path):
            dropped[s] = "no bars"
            continue
        raw = gzip.open(path, "rt").read()
        sha.update(raw.encode())
        ds = [D for D in scan.prepare([tuple(r) for r in json.loads(raw)], "stock") if D["date"] <= LAST]
        if len(ds) < MIN_SESSIONS:
            dropped[s] = "%d sessions" % len(ds)
            continue
        days[s] = ds
    return days, dropped, sha.hexdigest()


def score():
    rng = np.random.default_rng(20261230)
    uni = json.load(open(os.path.join(HERE, "universe.json")))["strangers"]
    days, dropped, sha = load(uni)
    twelve, _, _ = load(scan.STOCKS)
    dates = sorted({D["date"] for ds in days.values() for D in ds})
    res = {"stocks": len(days), "dropped": dropped, "sessions": dates, "bars_sha256": sha, "rules": {}, "beside": {}}
    for name, (k, t) in RULES.items():
        tr = trades_of(days, k, t)
        a = summarise(tr, rng)
        a["pass"] = bool(a["mean_day_pct"] > 0 and a["p_grouped"] < 0.05 and a["without_best_day_pct"] > 0)
        ds, dm = day_means(tr)
        tw = trades_of(twelve, k, t)
        res["rules"][name] = {
            "strangers": a,
            "before_%s" % SPLIT: summarise([x for x in tr if x["date"] < SPLIT], rng),
            "from_%s" % SPLIT: summarise([x for x in tr if x["date"] >= SPLIT], rng),
            "the_twelve": summarise(tw, rng),
            "the_twelve_before_%s" % SPLIT: summarise([x for x in tw if x["date"] < SPLIT], rng),
            "the_twelve_from_%s" % SPLIT: summarise([x for x in tw if x["date"] >= SPLIT], rng),
            "daily_pct": {d: round(float(v) * 100, 4) for d, v in zip(ds, dm)},
            "twelve_daily_pct": {d: round(float(v) * 100, 4) for d, v in zip(*day_means(tw))},
            "stock_total_pct": {s: round(float(sum(x["net"] for x in tr if x["sym"] == s) * 100), 2) for s in days}}
    for name, (k, t) in BESIDE.items():
        res["beside"][name] = summarise(trades_of(days, k, t), rng)
    n = sum(r["strangers"]["pass"] for r in res["rules"].values())
    res["verdict"] = {2: "YES", 1: "PARTLY", 0: "NO"}[n]
    json.dump(res, open(os.path.join(HERE, "results.json"), "w"), indent=1)
    print("verdict", res["verdict"], "on", res["stocks"], "stocks,", len(dates), "sessions", dates[0], "to", dates[-1], "dropped", dropped)
    for name, r in res["rules"].items():
        for part, v in r.items():
            if isinstance(v, dict) and "trades" in v:
                print(name, "|", part, "|", v)
    for name, v in res["beside"].items():
        print("beside", name, v["mean_day_pct"], "p", v["p_grouped"])


if __name__ == "__main__":
    {"smoke": smoke, "pull": pull, "score": score}[sys.argv[1]]()
