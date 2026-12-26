# P-0628: a year of every crypto rule in my scanner (26 Dec 2026)

The edge scanner tries 25 crypto rules on the last three weeks and calls a rule a climber if it was up in all three.
On 23 Dec I found the two climbers of that night both lost over a year. `year_all.py` gives the other rules the same
year: six Binance coins, 5-minute bars, 364 days to 25 Dec, the scanner's own code and its 0.12% cost.

**None of the 25 beats its costs.** The best, the Asian range break held to 16:00, loses 32.5 points. The worst lose about 2,000,
because they trade 17,000 times and pay every time.

| Family | Rules | Best net, points | Highest cost any survives, % a round trip |
|---|---|---|---|
| Asian range break or fade | 3 | -32.5 | 0.103 |
| Range break at 07:00 or 13:30 UTC | 8 | -80.7 | 0.083 |
| Four-hour move, follow or fade | 2 | -253.1 | 0.027 |
| VWAP reversion | 3 | -751.1 | 0.004 |
| RSI(2) | 6 | -1,347.0 | 0.013 |
| Bollinger | 3 | -1,358.6 | 0.008 |

- Before costs, 21 of 25 are above zero, but none clears a t of 2 and the largest is 1.96 among 25 tries. That is
  roughly what luck looks like, with a faint lean the right way.
- **Three good weeks said nothing about the fourth.** Across all the rules it happened 11 times. The fourth week was
  up 3 times, all in one rule.
- So on crypto the ladder is choosing among rules that lose. E-026 and E-027's forward week still runs and is scored on
  2 Jan as registered.

Called: none above zero (hit); about half above zero before costs (**missed**, 21 of 25); the best is a range or
four-hour rule (hit).

Limits: one year, six coins that move together, one cost figure that I have assumed and never measured. The names
say London and New York, but the code's clock is fixed UTC (P-0602). Order: the first run finished before the probe
was properly queued, because the repeat guard refused my reason; the numbers above are from the rerun and are the same.
