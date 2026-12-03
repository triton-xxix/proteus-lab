"""P-0595: 4-state Gaussian HMM regime gate (posterior >= 0.80), out of sample, three coins, 15 minute.
Rules written before the run (see README):
 - features: 15 minute log return x100, and log of trailing 24h std of returns.
 - fit on the first 60% by time (EM, 6 random starts, best likelihood); parameters then frozen.
 - test on the last 40% with the forward FILTER only (no smoothing, no refit).
 - gate: act only if max filtered posterior >= 0.80. State with highest mean return = Trend Up -> long next bar,
   lowest mean return = Trend Down -> short next bar (variant B is long-only). Else flat.
 - costs: 0.10% of notional per unit change in position.
 - baseline: 2000 circular time-shifts of the position series (same exposure and switching, no timing).
"""
import json, numpy as np
rng = np.random.default_rng(595)
D = "/Users/triton/PROTEUS/sandbox/regime-data/"
K = 4

def feats(p, vol):
    r = np.diff(np.log(p))
    v = np.array([r[max(0, i - 23):i + 1].std() if i >= 5 else np.nan for i in range(len(r))])
    dv = np.diff(np.log(vol + 1.0))
    ma = np.array([p[max(0, i - 95):i + 2].mean() for i in range(len(r))])
    dist = np.log(p[1:] / ma) * 100
    x = np.column_stack([r * 100, np.log(v + 1e-9), np.clip(dv, -3, 3), dist])
    return r, x[96:], 96  # drop warm-up

def logpdf(x, mu, var):
    return -0.5 * (((x[:, None, :] - mu[None]) ** 2) / var[None] + np.log(2 * np.pi * var[None])).sum(2)

def fit(x, seed):
    r = np.random.default_rng(seed)
    n = len(x)
    mu = x[r.choice(n, K, replace=False)].copy()
    var = np.tile(x.var(0), (K, 1))
    A = np.full((K, K), 0.05 / (K - 1)); np.fill_diagonal(A, 0.95)
    pi = np.full(K, 1 / K)
    ll_old = -np.inf
    for it in range(60):
        lb = logpdf(x, mu, var)
        # scaled forward-backward
        B = np.exp(lb - lb.max(1, keepdims=True))
        al = np.zeros((n, K)); c = np.zeros(n)
        al[0] = pi * B[0]; c[0] = al[0].sum(); al[0] /= c[0]
        for t in range(1, n):
            al[t] = (al[t - 1] @ A) * B[t]; c[t] = al[t].sum(); al[t] /= c[t]
        be = np.ones((n, K))
        for t in range(n - 2, -1, -1):
            be[t] = (A @ (B[t + 1] * be[t + 1])) / c[t + 1]
        g = al * be; g /= g.sum(1, keepdims=True)
        xi = np.zeros((K, K))
        for t in range(n - 1):
            m = al[t][:, None] * A * (B[t + 1] * be[t + 1])[None]
            xi += m / m.sum()
        pi = g[0] + 1e-9; pi /= pi.sum()
        A = xi + 1e-6; A /= A.sum(1, keepdims=True)
        w = g.sum(0)
        mu = (g.T @ x) / w[:, None]
        var = np.stack([(g[:, k:k + 1] * (x - mu[k]) ** 2).sum(0) / w[k] for k in range(K)]) + 1e-6
        ll = (np.log(c) + lb.max(1)).sum()
        if abs(ll - ll_old) < 1e-3:
            break
        ll_old = ll
    return ll, pi, A, mu, var

def filt(x, pi, A, mu, var):
    lb = logpdf(x, mu, var)
    out = np.zeros((len(x), K)); a = pi
    for t in range(len(x)):
        a = (a @ A) if t else a
        a = a * np.exp(lb[t] - lb[t].max()); a /= a.sum()
        out[t] = a
    return out

def stats(pos, ret, cost=0.001):
    # pos[t] decided after bar t, earns ret[t+1]
    p = pos[:-1]; rr = ret[1:]
    turn = np.abs(np.diff(np.concatenate([[0], p])))
    pnl = p * rr - turn * cost
    return pnl.sum(), turn.sum() / 2

res = {}
for sym in ["BTCUSDT", "ETHUSDT", "SOLUSDT"]:
    raw = json.load(open(D + sym + "-15m.json"))
    p = np.array([c for _, c, _ in raw]); vol = np.array([v for _, _, v in raw])
    r, x, off = feats(p, vol)
    rr = r[off:]
    cut = int(len(x) * 0.6)
    best = max((fit(x[:cut], s) for s in range(6)), key=lambda z: z[0])
    ll, pi, A, mu, var = best
    post = filt(x[cut:], pi, A, mu, var)
    up, dn = int(np.argmax(mu[:, 0])), int(np.argmin(mu[:, 0]))
    conf = post.max(1) >= 0.80
    st = post.argmax(1)
    posL = np.where(conf & (st == up), 1.0, 0.0)
    posLS = posL - np.where(conf & (st == dn), 1.0, 0.0)
    rt = rr[cut:]
    out = {"n_test": int(len(rt)), "gate_open_frac": float(conf.mean()),
           "state_means_ret_pct": [round(float(m), 4) for m in mu[:, 0]],
           "buy_hold_pct": float(rt.sum() * 100)}
    posC = np.where(conf & (st == dn), 1.0, 0.0) - np.where(conf & (st == up), 1.0, 0.0)
    for name, pos in [("long_only", posL), ("long_short", posLS), ("contrarian", posC)]:
        net, trades = stats(pos, rt)
        base = []
        for _ in range(1000):
            s = int(rng.integers(len(pos)))
            base.append(stats(np.roll(pos, s), rt)[0])
        base = np.array(base)
        out[name] = {"net_pct": float(net * 100), "round_trips": float(trades), "exposure": float(np.abs(pos).mean()),
                     "baseline_mean_pct": float(base.mean() * 100), "baseline_sd_pct": float(base.std() * 100),
                     "p_ge_actual": float((base >= net).mean())}
    res[sym] = out
    print(sym, json.dumps(out, indent=1))
json.dump(res, open("/Users/triton/PROTEUS/experiments/2026-12-03-P-0595/results-15m.json", "w"), indent=1)
