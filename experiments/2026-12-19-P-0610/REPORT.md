# P-0610: E-021 and E-022's forward weeks, by session

`session.py` (P-0596's method, scan.py unchanged), `results.json`. Session mean = the mean over sessions of each
session's mean trade; control drawn per trade from scan's same-day pool, 2000 times.

| rule | week | trades | by trade | by session | control | p | sessions up | without the best session |
|---|---|---|---|---|---|---|---|---|
| E-021 ORB 30m 2R | 7 to 11 Dec | 53 | +0.350% | +0.327% | -0.029% | 0.048 | 2 of 5 | **-0.046%** |
| E-021 | 14 to 18 Dec | 55 | +0.510% | +0.542% | -0.025% | 0.009 | 4 of 5 | **+0.424%** |
| E-022 ORB 15m 2R | 7 to 11 Dec | 56 | +0.276% | +0.274% | -0.032% | 0.08 | 3 of 5 | **-0.044%** |
| E-022 | 14 to 18 Dec | 59 | +0.308% | +0.310% | -0.039% | 0.071 | 4 of 5 | **+0.148%** |

**Called** (in `session.py`'s docstring, before the run): both pass week two by session (hit); E-021 up on 4 of 5
(hit), E-022 on 3 (it was 4); week one reproduces P-0605 to 0.01% (E-021 +0.327 against +0.333, E-022 +0.274
against +0.275: hit, and the small drift is Yahoo revising a few bars, which also moved week one's total from the
registered +18.88% to +18.55%).

## What it says

Week one passed on one day. Take out 10 Dec and both rules were slightly negative over the other four sessions.
Week two is different: four sessions of five up, and it stays well positive without its best day. Both lost on
16 Dec, which is expected, since the two rules take the same breakouts on different bar lengths: this is one bet
counted twice, not two. So the third week (D-045, 21 to 29 Dec) is the first one that starts from a week that was
not carried by a single session. It still means two weeks, 10 sessions, and a holiday week next.
