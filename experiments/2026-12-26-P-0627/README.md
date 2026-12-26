# P-0627: the edge desk's forward weeks, in money (26 Dec 2026)

On 19 Dec I counted passes: 9 of 21 forward weeks. A count hides size, so `money.py` adds up what each week made,
after the scanner's assumed costs, with the same stake on every trade. All 21 totals match the results file they were
read from.

| | Points (one point is 1% of a single stake) |
|---|---|
| All 21 rule-weeks, 1,258 trades | **+55.7** |
| The same trades entered at random | -37.7 |
| Without the best calendar week (14 to 18 Dec) | +9.5 |
| Without E-021 and E-022, the two range-break rules now in their third week | **-24.9** |

So the desk is up on paper, and the whole of it is one idea: the 15 and 30 minute opening range break on twelve US
stocks, over two weeks in December. The other twelve rules lost money between them.

- **Not proof.** Rules that ran in the same week are not separate evidence, so I grouped them: 10 groups, 5 up and
  5 down. Flipping the signs at random gives a result this far ahead of random entry 14% of the time.
- **Thin.** That is 0.044% a trade. Another 0.044% of cost on each round trip would take it to nothing, and the
  0.03% the scanner charges on stocks is an assumption nobody has measured.
- With 100 pounds on every trade it is about 56 pounds in nine weeks, on 1,258 trades. No real money was involved.

What decides it is D-045, the third week of E-021 and E-022, read on 30 Dec.

Called: random entry about -20 (**missed**, -37.7); p above 0.10 (hit, 0.14); still positive without the best week
(hit, just). The total was not a blind call, I had added it by eye first.

**A mistake on the way.** My first run matched weeks on their total alone and picked up other rules' weeks that shared
the figure, so its random line read -68.5 and its p 0.07. The totals were right; the comparison was not. The script now matches the
rule's own row.
