# Forward paper week for the 9 Dec ladder's climbers

Written Wednesday 9 Dec 2026 about 23:40 UK time by the nightly, after the 9 Dec session closed and before
the first of these sessions opens on Thursday 10 Dec (14:30 UK). The commit timestamp is the proof.

Tonight's ladder (`LADDER.md`, stock W1 2 to 8 Dec, W2 23 Nov to 1 Dec, W3 16 to 20 Nov): 2 of 61 rules
climbed all three rungs, where luck alone gives about 7.6. Both are stock mean-reversion rules on 15-minute
and 5-minute bars, and neither is in the register:

| id | rule | forward week | pass line |
|---|---|---|---|
| E-023 | RSI(2) 15m, 5/95 (stocks, 12 names, as scan.py's rule of that name, unchanged) | 10, 11, 14, 15 and 16 Dec 2026 (5 sessions) | week total after 0.03% costs above zero AND mean above its random-entry control mean |
| E-024 | Bollinger 20/2 reversion (same universe, scan.py's rule unchanged) | the same five sessions | the same line |

Scoring: no scheduled scan has exactly these five sessions as its W1 (a tag of 2026-12-17 would, and no
nightly runs that Thursday). So on Saturday 19 Dec's nightly, rescore the registered sessions with
`experiments/2026-12-02-P-0591/rescore.py`, its rule and dates changed to these and nothing else. If a scan
whose `span.stock_w1_sessions` is exactly 2026-12-10, 11, 14, 15 and 16 exists by then, read W1 there instead
and say which tag. Fewer than four registered sessions kept: INCONCLUSIVE, no re-run on a later week. No
parameter changes before then. A pass earns a second forward week, never money. A fail goes no further.

Things that weaken this before it starts, said now: two climbers is under a third of what luck gives; the
means are thin (+0.052% and +0.023% a trade after costs, so any extra slippage eats them); 5 of 11 and 4 of
11 earlier blocks were positive, which is no better than a coin; the looser RSI(2) 15m rows (10/90, 20/80)
did not climb, so the 5/95 row may be the lucky one of a family of six; the stock VWAP reversion rows, the
same idea, won W1 and lost W2 and W3 heavily; and both rules share a universe and a week with each other and
with the last two sessions of D-040's week, so the rows are not independent.
DUE D-041, backstop 2026-12-23.
