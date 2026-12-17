# D-041 read, and a forward week for the 17 Dec ladder's climber

Written Thursday 17 Dec 2026 about 21:30 UK time by the nightly (the Wednesday run, fired late), after the
17 Dec session closed and before the first of the new sessions opens on Friday 18 Dec (14:30 UK). The commit
timestamp is the proof.

## D-041, read tonight

FORWARD.md of 9 Dec said: if a scan whose `span.stock_w1_sessions` is exactly 10, 11, 14, 15 and 16 Dec exists,
read W1 there and say which tag. Tonight's scan, tag 2026-12-17, is that scan (it only exists because the
Wednesday run fired on Thursday).

| id | rule | n | week total after costs | mean a trade | control mean | p | reading |
|---|---|---|---|---|---|---|---|
| E-023 | RSI(2) 15m, 5/95 | 92 | -8.48% | -0.092% | -0.034% | 0.76 | FAIL |
| E-024 | Bollinger 20/2 reversion | 172 | -12.17% | -0.071% | -0.026% | 0.81 | FAIL |

Both are below zero and below their random-entry control. Neither goes further.

## The ladder

2 of 61 rules climbed all three rungs, where luck alone gives about 7.6.

- **RSI(2) 5m, 20/80** (stocks): +7.01%, +4.62%, +12.96%, 720 trades, +0.034% a trade, pooled p 0.00, 4 of 11
  blocks positive. Not in the register. It gets a row, E-025, and a forward week.
- **Gap fade 2%** (stocks): +0.79%, +1.38%, +15.99% on 31 trades, pooled p 0.11. No new row: it is the subset
  reported beside E-020, which failed its second forward week on 12 Dec and goes no further.

## The forward week

| id | rule | forward week | pass line |
|---|---|---|---|
| E-025 | RSI(2) 5m, 20/80 (stocks, 12 names, scan.py's rule of that name, unchanged) | 18, 21, 22, 23 and 28 Dec 2026 (5 sessions) | week total after 0.03% costs above zero AND mean above its random-entry control mean |

24 Dec is an early close and 25 Dec is a holiday, so neither is registered; the scanner drops short sessions
(27 Nov was lost that way, D-031).

Scoring: Wednesday 30 Dec's nightly rescores the registered sessions with
`experiments/2026-12-12-D-038/rescore.py`, its rule and dates changed to these and nothing else, unless a scan
exists whose `span.stock_w1_sessions` is exactly these five, in which case read W1 there and say which tag.
Fewer than four registered sessions kept: INCONCLUSIVE, no re-run on a later week. No parameter changes before
then. A pass earns a second forward week, never money. A fail goes no further.

Things that weaken this before it starts, said now: its 15-minute sibling E-023 failed tonight; two climbers is
under a third of what luck gives; +0.034% a trade is about the size of the 0.03% cost already taken, so one
more tick of slippage removes it; only 4 of 11 blocks were positive; the rule caps at four trades a name a day
and hits that cap every time (240 a week, 12 names by 5 days by 4), so the week is close to a fixed basket of entries; and it is a
holiday fortnight with thin volume. My guess is a fail. DUE D-044, backstop 2027-01-03.
