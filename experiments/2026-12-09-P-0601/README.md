# P-0601: VVG days on twelve US names

9 Dec 2026, refill row 261. arXiv 2605.11423 (Mesfin) classifies MNQ futures days by three things all
elevated against 20 days: the overnight gap, the first-30-minute move and the first bar's volume. It
says 4.4% of sessions qualify and 77.6% of them "reverse from their intraday peak". `vvg.py` asks the
same of scan.py's 12 stocks and ETFs on Yahoo's 60 days of 5-minute bars. The abstract gives no
thresholds; mine (each at or above 1.5 times its own trailing 20-session median) and the outcome
(does the rest of the day go against the first 30 minutes) were fixed in the script before the run.

Called (`CALLED.md`): 20 to 30 VVG days of about 480, opposing on 52% against 50%. No difference.

| | called | VVG days | other days |
|---|---|---|---|
| symbol-days | 20 to 30 of 480 | 42 of 444 (9.5%) | 402 |
| rest of day goes against the first 30 minutes | 52% v 50% | 29 of 42 (69%) | 194 of 402 (48%) |
| mean return fading the first 30 minutes to the close, before costs | | +0.70% | -0.00% |
| close hands back over half the open-to-extreme move | | 62% | 56% |

So I was wrong, and in the paper's direction: on these days the first half hour tends to be the wrong
way round for the rest of the session. 69% against 48% on 42 symbol-days is about 2.7 standard errors
if the days were independent.

They are not independent, and that is the caveat that matters after tonight's reading (P-0596): the
42 fall on 19 dates, and 23 Nov alone has 7 names, 4 Nov five. Scored by date this is far fewer bets.
Also: 40 usable sessions, one autumn, thresholds I picked (1.5, not swept, but not the paper's
either), and no costs. It is a lead, not a rule. It does not go into the scanner from a nightly:
the next step is a refill row to score it by session and to split the 19 dates in half by time.

## A bug found on the way, in my own scanner's data

The first run returned 60 symbol-days, not 444. `scan.yahoo_5m` applies today's UTC offset to every
bar, so sessions before the US clock change on 1 Nov 2026 read as 08:30 to 15:00 local: 33 of SPY's
60 sessions start at minute 510, the last on 30 Oct. My 09:30 filter dropped them all. Fixed here by
taking each day's own first bar as the open. scan.py itself keeps those sessions (it filters on bar
count, not the clock), but any of its rules that read the minute of day ("after 11:00", "to 13:00",
"first 30m" by clock) have been an hour out on pre-change sessions in every ladder run since 2 Nov.
Which rules and which registered admissions that touches is not checked tonight; queued as P-0602.
