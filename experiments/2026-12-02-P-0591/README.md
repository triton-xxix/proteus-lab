# P-0591: D-031, E-020's forward week read on its registered sessions

`edges/scan/2026-11-20/FORWARD.md` registered Gap fade 0.5% (E-020) for 23, 24, 25, 27 and 30 Nov, pass line
week total after 0.03% costs above zero and mean above the random-entry control, and said: if no scan's W1
is exactly those sessions, score the ones that exist with the D-019/D-021 `rescore.py` method; fewer than
four kept is INCONCLUSIVE.

No scan holds that week. 27 Nov (13:00 ET close) has 41 to 43 five-minute bars, under scan.py's 70-bar
floor and under the 50 the rescore method lowers it to, so it is never a session. Tonight's tag 2026-12-02
has W1 23, 24, 25, 30 Nov and 1 Dec. `rescore.py` (scan.py's functions unchanged, `rescore.json`) reads:

| | n | total after costs | mean | control mean | p | per day 23 / 24 / 25 / 30 Nov |
|---|---|---|---|---|---|---|
| 0.5%, the four kept sessions (scored) | 40 | +32.38% | +0.81% | -0.006% | 0.007 | +8.00 / -0.86 / +26.89 / -1.65 |
| 2%, reported | 24 | +29.43% | +1.23% | +0.029% | 0.007 | +8.56 / -5.11 / +23.88 / +2.10 |

The B set (27 Nov added at the lowered floor) is identical: the half day still has too few bars and adds
no trade.

**D-031: PASS** on four of five registered sessions, which FORWARD.md allows. Said plainly: 25 Nov, the day
before Thanksgiving, carries +26.89 of the +32.38 points; the other three sessions sum to +5.49. On tonight's
ladder the rule is at one rung of three (W2 -20.13%, W3 -3.03%). A pass earns a second forward week, not
money: 3, 4, 7, 8 and 9 Dec, registered tonight in `edges/scan/2026-12-02/FORWARD.md` before the 3 Dec open,
DUE D-038, backstop 13 Dec.

Verdict: works (the read is done and the number is above).
