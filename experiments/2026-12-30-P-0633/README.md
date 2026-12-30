# P-0633: how much of the scanner's "p under 0.10" survives counting by day?

The scanner's control draws a random entry for each trade on its own. Twelve big US stocks move together, so that
treats one morning as twelve pieces of evidence. Here every stock rule in `scan.py` is scored over every run of
three consecutive weeks in the saved 60 days, with the scanner's p and with a day-grouped p (one entry time and one
coin flip a day, shared by all twelve stocks). Same trades, same statistic (mean net a trade), only the control differs.

Called shot, before the run: the scanner puts about 25% of rule-windows under 0.10, and half of those keep it.
Confidence 0.6.

## Result

36 stock rules, 9 overlapping three-week windows each, 324 rule-windows from 7 Oct to 29 Dec 2026.

| | scanner's p | p by day | luck alone |
|---|---|---|---|
| under 0.10 | 63 (19%) | 18 (6%) | about 32 (10%) |
| over 0.90 | 66 (20%) | 28 (9%) | about 32 (10%) |
| climbed all three weeks and p under 0.10 | 26 | 7 | |

The scanner has too many windows at both ends, the mark of a control that thinks it has more evidence than it does.
Counted by day there are fewer good windows than luck would hand out. All 18 were also under 0.10 on the scanner's p.
The 30 minute range break to 2R, which looked like p 0.00 on the 5 Dec ladder, is 0.12 to 0.14 by day in its best weeks.
The best window left (opening drive, 0.004, about 30 Oct to 19 Nov) covers the two forward weeks E-016 passed. It then
failed its third, so even the strongest window here did not last.

Called 25% and a half kept: it was 19%, and 29% kept. Worse than I thought.

The windows overlap and many rules are siblings, so 324 is not 324 separate tests.

## What changed

`edges/scan/scan.py` now prints a `p by day` column beside the old p (`check_scan.py`: 15 windows, largest gap from
`regroup.py` 0.025, which is the noise of 2,000 draws). It decides nothing. Rungs, forward pass lines and every past
verdict stand, because they compare averages.
