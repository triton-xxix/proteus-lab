# P-0592: the crypto Asian range sweep fade, split by trend

arXiv 2610.35887 (read tonight, Field Notes W49) found ICT's AMD signal on NQ futures right 62 to 71% of
the time when it agreed with a 20-day EMA trend and 25 to 30% when it did not: no information beyond trend.
scan.py's crypto "Asian range sweep fade" is the same shape (Asia range 00:00 to 07:00 UTC, a London sweep
that closes back inside, trade back across the range, stop at the sweep extreme, target the far side, out by
16:00 UTC). It climbed rung 1 tonight (W1 +3.93% on 41).

`split.py` runs scan.py's own rule, data, costs (0.12% round trip) and random-entry control unchanged on
the last three 7-day blocks, and splits each trade by the trend on the day before entry: the previous UTC
day's close against a 20-day EMA of daily closes (Binance 1d klines), up if more than 0.5% above, down if
more than 0.5% below, else ranging (the paper's band). "With" means the trade's side matches the trend.

## Called shot, written before the run
As on NQ: trades with the trend do better than trades against it, by at least 0.2 points a trade; "with"
is above zero pooled over three weeks and "against" below. Stated p 0.5: crypto in late November was
mostly falling, so the with group may be thin.

## Result
`results.json`. Three 7-day blocks to 2 Dec, six coins, 108 trades.

| group | n | total after costs | mean a trade | control mean | p | wins |
|---|---|---|---|---|---|---|
| with the trend | 46 (all shorts) | +2.57% | +0.056% | -0.122% | 0.09 | 24% |
| against the trend | 62 (all longs) | -15.90% | -0.257% | -0.119% | 0.97 | 11% |
| ranging (within 0.5%) | 0 | | | | | |
| all | 108 | -13.33% | -0.123% | -0.122% | 0.50 | 17% |

- **The split goes the paper's way**: with the trend beats against by 0.31 points a trade, and only the with
  group is above zero and above its control.
- **But here it cannot be told apart from "shorts beat longs".** Every coin's previous close sat more than
  0.5% below its 20-day EMA on every trade day, so "with" is exactly the 46 shorts and "against" exactly the
  62 longs. In a falling three weeks that is what any long/short rule would show. The paper's own point (the
  signal carries nothing beyond trend) cannot be tested until the window holds both trends.
- The rule as a whole is no better than a random entry (-0.123% against -0.122%, p 0.50).

Shot: with beats against by at least 0.2 points, hit (0.31); with above zero and against below, hit. The
"thin with group" worry was wrong the other way: the with group is the shorts, and there are 46 of them.

Verdict: works, with the confound said plainly: in this window trend and side are the same split. Worth
re-running when the 20-day EMA has both signs across the coins; nothing to register now.
