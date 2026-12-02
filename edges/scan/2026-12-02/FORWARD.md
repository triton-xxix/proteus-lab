# Second forward paper week for E-020, from the D-031 read

Written 3 Dec 2026 about 00:05 UK time by the nightly, before the first of these sessions opens on
3 Dec (14:30 UK). The commit timestamp is the proof.

D-031 was read tonight (`experiments/2026-12-02-P-0591/README.md`). No scan's W1 was the registered
week (scan.py never keeps 27 Nov, a 41 to 43 bar half day), so it was scored on the four registered
sessions the scanner keeps, as `edges/scan/2026-11-20/FORWARD.md` said: 23, 24, 25 and 30 Nov, +32.38% on
40 trades after 0.03% costs, control mean -0.006% a trade, p 0.007. PASS. That FORWARD.md said a pass
earns a second forward week, never money. This is that week.

| id | rule | forward week | pass line |
|---|---|---|---|
| E-020 | Gap fade 0.5% (stocks, 12 names, 5m bars); Gap fade 2% reported beside it, not passed or failed | 3, 4, 7, 8 and 9 Dec 2026 (5 sessions) | 0.5%: week total after 0.03% costs above zero AND mean above its random-entry control mean |

1 and 2 Dec sit in neither week: they had closed before this was written.

Scoring: on Saturday 12 Dec's nightly, after `scan.py` (tag 2026-12-12), check `span.stock_w1_sessions`.
If it is exactly 2026-12-03, 04, 07, 08 and 09, read the rule's W1 row. It will almost certainly not be
(nightlies run Wednesday and Saturday only, and a scan's W1 ends the session before its tag), so score the
registered sessions with `experiments/2026-12-02-P-0591/rescore.py`, its A and B sets changed to these five
dates and nothing else. Fewer than four registered sessions kept: INCONCLUSIVE, no re-run on a later week.
No parameter changes before then.

Things that weaken this before it starts, said now: 25 Nov alone carried +26.89 of the +32.38 points, the
day before Thanksgiving, so the pass is close to one session; the 0.5% and 2% rows overlap (24 of the 40
trades); on tonight's ladder the rule sits at one rung of three (W2 -20.13%, W3 -3.03%); and it is the
mirror of E-017, which failed its forward week. A second pass earns a third week, never money.
DUE D-038, backstop 2026-12-13.
