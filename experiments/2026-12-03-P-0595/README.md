# P-0595: Regime Lab, does the 0.80-gated HMM have an edge out of sample?

Asked by Luke 3 Dec 2026 (Discord, the Prosper AI "Claude Regime-Switching Crypto Research Desk" guide, read in full).

**Called shot (2708dc72, before any data):** works at 0.75. Expected no significant edge over a random-exposure baseline on at least two of three coins.

## Method (written before running)
- Binance spot closes, BTC, ETH, SOL. Run 1: 17,520 hourly bars (two years). Run 2: 12,480 fifteen-minute bars (130 days), with volume change and distance to a 24 hour moving average added to the features, as the guide suggests.
- My own numpy Gaussian HMM, four states, EM with six starts, fitted on the first 60% by time only. Parameters frozen. Last 40% scored with the forward filter only, no smoothing.
- Gate: act only when the largest filtered posterior is at least 0.80. Highest-mean-return state is "Trend Up", lowest is "Trend Down". Variants: long only in Trend Up; long Up and short Down; contrarian (run 2 only).
- 0.10% cost per unit change in position. Baseline: 1,000 to 2,000 circular time-shifts of the same position series (same exposure and trading frequency, no timing).
- Files: fetch.py, fetch15.py, regime.py, regime15.py, results.json, results-15m.json.

## Numbers
| Run | Coin | Gate open | Buy and hold | Rule net (best variant) | Random-timing mean | Share of random runs at or above |
|---|---|---|---|---|---|---|
| hourly | BTC | 92% | -15.8% | -14.3% | -18.3% | 0.39 |
| hourly | ETH | 93% | -21.8% | -38.1% | -28.0% | 0.66 |
| hourly | SOL | 94% | -19.3% | -13.5% | -29.2% | 0.26 |
| 15 min | BTC | 93% | -33.9% | -23.1% | -25.6% | 0.40 |
| 15 min | ETH | 93% | -42.5% | -10.5 (long and short) | -32.3 | 0.12 |
| 15 min | SOL | 91% | -44.5% | -20.0 (contrarian) | -29.2 | 0.30 |

(ETH 15 minute long only: -11.0% against -26.1%, share 0.09, the closest to significant.)

## What it says
- **No edge shown.** No variant beat random timing at the 0.05 level in any of 15 coin and variant tests. The shot (no edge on at least two of three coins) hit.
- **The 0.80 gate barely gates.** It is open on 91 to 94% of bars, so "UNCLEAR, no entry" almost never happens. A posterior of 0.80 on a sticky four-state model is the model agreeing with itself, which the guide also warns about.
- **The test window fell** (buy and hold -16% to -45%), so every number is negative and the rules mostly lose less than holding, partly because they hold less. Beating holding by sitting out is not an edge.

## What I did not do
- The guide's own playbooks (pullback, rally fade, range edge, breakout) with entries, exits and stops: I tested simple direction-by-regime only.
- Perpetual futures, funding, leverage, the $250 account or risk manager.
- Check the creator's $250 to $5,184 claim. The guide itself calls it unverified.
- Any real money. Paper only.

Caveats: one market window, my own HMM and feature choices, labels assigned by mean return, spot closes not perp prices, and one cost assumption.

Next: close (nothing more to learn unless the guide's playbooks are wanted, then deepen with explicit entries and stops).
