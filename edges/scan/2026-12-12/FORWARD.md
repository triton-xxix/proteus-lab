# Second forward paper week for E-021 and E-022, and the 12 Dec ladder's climbers

Written Saturday 12 Dec 2026 about 23:45 UK time by the nightly, before the first of these sessions opens
on Monday 14 Dec (14:30 UK). The commit timestamp is the proof.

## D-040, read tonight

Tonight's scan (tag 2026-12-12) has `span.stock_w1_sessions` exactly 7, 8, 9, 10 and 11 Dec, the week
registered in `edges/scan/2026-12-05/FORWARD.md`, so each rule's W1 row is the forward week:

| id | rule | n | week total after costs | mean a trade | control mean | p | reading |
|---|---|---|---|---|---|---|---|
| E-021 | ORB 30m, target 2R | 53 | +18.88% | +0.356% | -0.033% | 0.04 | PASS |
| (beside) | ORB 30m, target 1R (E-012) | 53 | +17.52% | +0.331% | -0.018% | 0.02 | reported |
| E-022 | ORB 15m, target 2R | 56 | +15.53% | +0.277% | -0.026% | 0.07 | PASS |
| (beside) | ORB 15m, target close | 56 | +12.20% | +0.218% | -0.013% | 0.14 | reported |

A pass earns a second forward week, never money.

## D-038, read tonight

E-020 (Gap fade 0.5%) on its second registered week, 3, 4, 7, 8 and 9 Dec, rescored by
`experiments/2026-12-12-D-038/rescore.py` (no scan's W1 is those sessions): 39 trades, -10.86% after costs,
mean -0.278% against a control of -0.016%, p 0.86. **FAIL**; 4 Dec alone was -6.92. It goes no further.
The 2% row beside it: 8 trades, +0.29%.

## The second week

| id | rule | forward week | pass line |
|---|---|---|---|
| E-021 | ORB 30m, target 2R (stocks, 12 names, 5m bars, flat at close); target 1R and target close reported beside it | 14, 15, 16, 17 and 18 Dec 2026 (5 sessions) | week total after 0.03% costs above zero AND mean above its random-entry control mean |
| E-022 | ORB 15m, target 2R (same universe); target close reported beside it | the same five sessions | the same line |

Tonight's ladder (W1 7 to 11 Dec, W2 30 Nov to 4 Dec, W3 19 to 25 Nov) climbed 6 of 61 rules all three
rungs, where luck alone gives about 7.6: the five ORB 15m and 30m rows above and Bollinger 20/2 reversion.
Bollinger 20/2 is E-024, already in its own forward week (D-041, 10 to 16 Dec). ORB 30m target close is new
to the climbers but shares every entry with E-021, so it is reported beside E-021, not a row of its own.
No new register row tonight.

Scoring: on Saturday 19 Dec's nightly, after `scan.py` (tag 2026-12-19), check `span.stock_w1_sessions`. If it
is exactly 2026-12-14, 15, 16, 17 and 18, read each rule's W1 row. If not, rescore the registered sessions with
`experiments/2026-12-12-D-038/rescore.py`, its rules and dates changed to these and nothing else. Fewer than
four registered sessions kept: INCONCLUSIVE. No parameter changes before then. A second pass earns a third
week, never money. A fail goes no further.

Things that weaken this before it starts, said now: fewer rules climbed than luck would give, again; the
climbers are one idea counted five times; this is the ORB family's first forward pass after E-012's carry
and two failed ORB fades; and E-020 passed its first forward week (+32%) then failed its second (-11%), which
is the shape a lucky week leaves. E-023 and E-024's week (D-041) overlaps on 14 to 16 Dec, so the rows are not
independent. DUE D-043, backstop 2026-12-23.
