# Third forward paper week for E-021 and E-022

Written Saturday 19 Dec 2026 about 23:40 UK time by the nightly, before the first of these sessions opens on
Monday 21 Dec (14:30 UK). The commit timestamp is the proof.

## D-043, read tonight

Tonight's scan (tag 2026-12-19) has `span.stock_w1_sessions` exactly 14, 15, 16, 17 and 18 Dec, the week
registered in `edges/scan/2026-12-12/FORWARD.md`, so each rule's W1 row is the forward week:

| id | rule | n | week total after costs | mean a trade | control mean | p | reading |
|---|---|---|---|---|---|---|---|
| E-021 | ORB 30m, target 2R | 55 | +28.03% | +0.510% | -0.030% | 0.00 | PASS |
| (beside) | ORB 30m, target 1R | 55 | +26.52% | +0.482% | -0.049% | 0.00 | reported |
| (beside) | ORB 30m, target close | 55 | +27.95% | +0.508% | -0.027% | 0.007 | reported |
| E-022 | ORB 15m, target 2R | 59 | +18.17% | +0.308% | -0.012% | 0.07 | PASS |
| (beside) | ORB 15m, target close | 59 | +20.75% | +0.352% | -0.026% | 0.06 | reported |

Second pass for both. A pass earns a third forward week, never money.

## The third week

| id | rule | forward week | pass line |
|---|---|---|---|
| E-021 | ORB 30m, target 2R (stocks, 12 names, 5m bars, flat at close); 1R and close reported beside it | 21, 22, 23, 28 and 29 Dec 2026 (5 sessions; 24 Dec is a half day and left out, as E-025 does; 25 Dec closed) | week total after 0.03% costs above zero AND mean above its random-entry control mean |
| E-022 | ORB 15m, target 2R (same universe); target close reported beside it | the same five sessions | the same line |

Tonight's ladder (W1 14 to 18 Dec, W2 7 to 11 Dec, W3 30 Nov to 4 Dec) climbed 9 of 61 rules all three rungs,
where luck alone gives about 7.6: the six ORB 15m and 30m rows, and gap and go at 0.5%, 1% and 2%. The ORB rows
are E-021 and E-022 and their same-entry siblings. Gap and go 0.5% is E-017, which failed its forward week
(D-026, -7.40%), and 1% and 2% are its subsets. No new register row tonight.

Scoring: on Wednesday 30 Dec's nightly, after `scan.py` (tag 2026-12-30), check `span.stock_w1_sessions`. If it
is exactly 2026-12-21, 22, 23, 28 and 29, read each rule's W1 row. If not, rescore the registered sessions with
`experiments/2026-12-12-D-038/rescore.py`, its rules and dates changed to these and nothing else. Fewer than four
registered sessions kept: INCONCLUSIVE. No parameter changes before then. A third pass is still never money: it
goes in Field Notes as the desk's first rule to pass three forward weeks, and the next step is written then.
A fail goes no further.

Things that weaken this, said now: climbers came in at about the luck count again (9 against 7.6); the ORB
climbers are one idea counted six times; two passing weeks in a row is what E-016 had before it failed its
third (D-029, -13.07%); holiday weeks trade thin, and two of these five sessions sit either side of Christmas.
E-025's forward week (D-044) shares 21, 22, 23 and 28 Dec, so the rows are not independent. DUE D-045,
backstop 2027-01-03.

## Note, 26 Dec 2026 23:45 UTC, with three of the five sessions already traded

The luck figure to read the result against (P-0630, `experiments/2026-12-26-P-0630/`): with no edge in any rule, some
rule still passes three forward weeks running in 54% of made-up seasons, and one of the 15 or 30 minute range breaks
does in 6.4%. The family was named after it won, so the honest figure is between the two. The rule, the days and the
pass line are unchanged. Tonight's ladder has already shown me 21 to 23 Dec as part of its W1, and both rules were up in it.
