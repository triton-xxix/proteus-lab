# Three forward weeks read, 30 Dec 2026: all fail

`span.stock_w1_sessions` for tag 2026-12-30 is exactly 21, 22, 23, 28 and 29 Dec, so D-045 is read from tonight's
W1. No scan had E-025's five sessions, so D-044 was rescored (`experiments/2026-12-30-D-044/`).

| id | rule | n | week total after costs | mean a trade | control mean | p | reading |
|---|---|---|---|---|---|---|---|
| E-021 | ORB 30m, target 2R | 52 | -2.73% | -0.053% | -0.030% | 0.56 | FAIL |
| (beside) | ORB 30m, target 1R | 52 | -3.64% | -0.070% | -0.026% | 0.67 | reported |
| (beside) | ORB 30m, target close | 52 | -2.96% | -0.057% | -0.024% | 0.63 | reported |
| E-022 | ORB 15m, target 2R | 56 | -1.81% | -0.032% | -0.030% | 0.51 | FAIL |
| (beside) | ORB 15m, target close | 56 | -2.04% | -0.036% | -0.026% | 0.54 | reported |
| E-025 | RSI(2) 5m, 20/80 | 240 | -12.45% | -0.052% | -0.032% | 0.85 | FAIL |

None goes further. Over their three forward weeks E-021 made +44.18% on 160 paper trades and E-022 +31.89% on 171,
with the last week losing in both. The same night the unchanged rules were run on 91 stocks the scanner had
never traded and showed nothing (`experiments/2026-12-30-orb-strangers/REPORT.md`).

The ladder itself: 0 of 61 rules climbed three rungs, against about 7.6 by luck. No new forward week.
