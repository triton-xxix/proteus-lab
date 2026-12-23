# P-0621: tonight's two crypto climbers over a year of weeks

Nightly, 23 Dec 2026. `year.py`, `results.json`. scan.py's own range-break function and 0.12% cost, six coins, 364
UTC days (24 Dec 2025 to 22 Dec 2026), 52 weeks. The last three weeks come out as the ladder printed them (+16.42,
+14.34, +14.31 and +25.06, +4.26, +0.02), so this is the same rule.

| rule | trades | mean a trade | year, points | weeks up of 52 | up without best day | t by day |
|---|---|---|---|---|---|---|
| E-026 as coded, 07:00 UTC to day end | 2,184 | -0.048% | -104.5 | 18 | 5 | -0.83 |
| the same at the true London open | 2,183 | +0.001% | +1.3 | 23 | 6 | 0.01 |
| E-027 as coded, 13:30 UTC, 1R | 2,177 | -0.097% | -210.2 | 18 | 8 | -3.53 |
| the same at the true New York open | 2,179 | -0.051% | -111.7 | 24 | 12 | -1.49 |

Points are the sum of each trade's percentage on an equal stake.

- **Both climbers lose over the year**, and each was up in only 18 weeks of 52. The three weeks that put them on tonight's ladder are the
  exception.
- All four make money before costs (+51 to +263 points) and the 0.12% round trip takes it back or nearly so. E-026
  would break even at about 0.07%.
- Three winning weeks in a row told you nothing: over the four rules it happened 9 times earlier in the year and the
  next week was down all 9 times. Nine is few and the rules overlap, so read that as "no sign it helps".
- Trading the real open does better than an hour early for both rules, and still does not pay.

Called: E-026 up in about 40% of weeks (35%), under 15% without its best day (10%), a loss over the year (yes), the
true open no better (wrong, it is better, at zero).

## What changes

Nothing in the forward week: E-026 and E-027 were registered at 23:28 UTC, before this ran, and D-046 is scored as
written on 2 Jan. The base rate to read it against is 18 in 52, so a pass has about a one in three chance with no
edge at all. The ladder looks at three weeks because Luke asked for recent edges; a year's look on the same free
data costs a minute and would have said "do not bother" tonight. Worth running on every crypto climber before it
gets a row. Stocks cannot have it: Yahoo keeps 60 days of 5-minute bars.
