# P-0613: every edge-desk forward week, counted by script

`recount.py` reads DUE.md's result cells (D-017 to D-043) and lists each edge's forward weeks in order.
`results.json`. It replaces tonight's hand count in the Field Notes Wildcard, and agrees with it.

| | passes | weeks | rate | binomial p against a coin |
|---|---|---|---|---|
| all forward weeks | 9 | 21 | 43% | 0.66 |
| first weeks | 6 | 14 | 43% | 0.79 |
| second weeks (after a pass) | 3 | 6 | 50% | 1.0 |
| third weeks | 0 | 1 | 0% | 1.0 |
| ORB family | 5 | 9 | 56% | 1.0 |
| opening direction | 2 | 5 | 40% | |
| gap | 1 | 3 | 33% | |
| VWAP | 1 | 2 | 50% | |
| reversion (RSI, Bollinger) | 0 | 2 | 0% | |

**Called** (in `recount.py`): reproduces 9 in 21, 6 of 14, 3 of 6, 0 of 1 (hit); binomial p about 0.66 (hit,
0.664); no family significant (hit); ORB best at about two in three (it is best, at 5 of 9).

## What it says

Twenty-one forward weeks in, the desk's pass rate is a coin's. A rule that has passed once passes its next week
half the time, exactly what a coin does. The ORB family's 5 of 9 is the only one above half. Four of its five passes
are E-021 and E-022 on the same two weeks, taking the same breakouts on 30 and 15-minute bars, so it is closer to
three independent passes in seven. Nothing here is evidence of an edge yet. The third week (D-045) decides whether
E-021 becomes the desk's first rule to pass three, and even that would be one flip of a coin in eight.

## One bug, said

The first run counted 10 in 22: D-031's description calls E-020 "the mirror of E-017", and the fallback for a
result cell that names no edge took both ids. Fixed to take the row's first id only; the fix is commented in the
script.
