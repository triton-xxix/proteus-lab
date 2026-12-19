# P-0615: E-021 on every week Yahoo still holds

`weeks.py` (P-0610's method, scan.py unchanged) scores ORB 30m target 2R by session over 11 non-overlapping
five-session blocks, 30 Sep to 18 Dec 2026. `results.json`.

| weeks | passed (above zero and control) | held without their best day |
|---|---|---|
| all 11 | 7 | 3 |
| 30 Sep to 11 Nov, before the admission window (6) | **2** | 1 |
| 12 Nov to 18 Dec, admission window plus both forward weeks (5) | **5** | 2 |

Before 12 Nov, four of six weeks lost by session (-0.18% to -0.30% a session). From 12 Nov onward, every week
passed. **Called** (in `weeks.py`): about 60% pass (7 of 11, 64%, hit) and about 35% hold without the best day
(3 of 11, 27%, near).

## What it says

E-021 is not a rule that always worked and was found. It started working around mid-November, the scanner
caught it then, and it has held for five weeks running. Before that it lost more weeks than it won. Two things fit
that: a short regime the rule rides (which Luke's "run it till it dies" welcomes), or a lucky stretch. Only the
next weeks can tell them apart, and the six weeks before admission are the warning: the same rule lost four weeks
in six this autumn. Of the five good weeks, only two (19 to 25 Nov and 14 to 18 Dec) held up without their best day.

## Limits

Block edges are arbitrary (counted back from 18 Dec), and Thanksgiving week is short. The 12 Nov to 4 Dec weeks
are in-sample. Only the 7 to 11 and 14 to 18 Dec weeks are forward.
