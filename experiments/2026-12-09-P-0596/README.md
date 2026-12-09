# P-0596: the 9 Dec climbers scored by session

9 Dec 2026. arXiv 2612.02302 scores rules by session because many names firing on one morning are
one bet; my scanner's means are per trade. `session.py` reads E-023 (RSI(2) 15m, 5/95) and E-024
(Bollinger 20/2 reversion) both ways on the ladder's three weeks, scan.py's functions unchanged.
The per-trade column reproduces the ladder exactly (96, 80, 90 and 168, 176, 177 trades).

Called before the run: at least one of the six week-cells flips sign by session, and neither rule
keeps all three weeks above its control. **Wrong on both.**

| rule | week | trades | per trade | by session | session control | p by session | sessions up |
|---|---|---|---|---|---|---|---|
| E-023 | W1 2 to 8 Dec | 96 | +0.069% | +0.086% | -0.030% | 0.02 | 5 of 5 |
| E-023 | W2 | 80 | +0.031% | +0.035% | -0.029% | 0.27 | 3 of 5 |
| E-023 | W3 | 90 | +0.052% | +0.049% | -0.027% | 0.22 | 3 of 5 |
| E-024 | W1 2 to 8 Dec | 168 | +0.034% | +0.040% | -0.028% | 0.05 | 4 of 5 |
| E-024 | W2 | 176 | +0.009% | +0.019% | -0.029% | 0.18 | 4 of 5 |
| E-024 | W3 | 177 | +0.027% | +0.029% | -0.031% | 0.17 | 2 of 5 |

Session weighting does not hurt these two: every cell stays above zero and above its control, and
five of six get slightly better. The paper's 45 bps gap came from a rule that fires on a few crowded
mornings; these fire 16 to 35 times every session, so there is no crowded morning to flatter them.

What it does show: only W1 is distinguishable from the control by session (p 0.02 and 0.05). W2 and
W3 are positive at p 0.17 to 0.27, and E-024's W3 was up on 2 sessions of 5. The ladder's pooled
p of 0.03 and 0.05 leans on W1, the week that got them picked. The forward week (D-041, 10 to 16 Dec)
is the test; this changes nothing registered.

Not done: the same read across all 61 rules, which would say whether any rule's ladder place depends
on per-trade weighting. That is the next probe if D-041 passes.
