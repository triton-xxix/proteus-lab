# The range break on strangers: NO

30 Dec 2026. The test was committed before any price was pulled (`TEST.md`, 86013927). It covers 91 S&P 100
stocks the scanner had never traded, over 55 full sessions from 7 Oct to 29 Dec 2026. The rules are unchanged.

| rule | trades | mean day after costs | 95% interval | grouped p | without its best day | days up | passes |
|---|---|---|---|---|---|---|---|
| E-021, 30 minutes, 2R | 4,415 | +0.013% | -0.068% to +0.101% | 0.34 | -0.006% | 22 of 55 | no |
| E-022, 15 minutes, 2R | 4,712 | -0.018% | -0.095% to +0.064% | 0.45 | -0.036% | 27 of 55 | no |

I called NO, +0.02% and +0.01%. The verdict was right, E-021 was close, and E-022 came out on the wrong side of zero.

## The twelve on the same days

| rule | all 55 days | before 12 Nov | from 12 Nov |
|---|---|---|---|
| E-021, the twelve | +0.137%, p 0.11 | -0.060%, p 0.56 | +0.302%, p 0.07 |
| E-021, strangers | +0.013%, p 0.34 | -0.037%, p 0.51 | +0.056%, p 0.29 |
| E-022, the twelve | +0.021%, p 0.34 | -0.167%, p 0.84 | +0.178%, p 0.13 |
| E-022, strangers | -0.018%, p 0.45 | -0.051%, p 0.56 | +0.009%, p 0.38 |

The gain belongs to the twelve and to the weeks after 12 Nov, the stretch the rules were found on. Even there,
with the day as the unit, neither rule on the twelve gets under 0.05.

## What this found about my own scanner

The scanner's luck figure draws a random entry for every trade separately, as if stocks that break out
together were separate evidence. On made-up noise with a shared market factor it called luck an edge 25% of
the time at p under 0.05 (200 universes of 20 stocks over 40 days, `smoke.json`). The day-grouped control did
so 3.5% of the time. On these strangers the scanner's control gives E-021 p 0.01, and the grouped one gives 0.34.
So the pooled p values in past `LADDER.md` files are too kind to stock rules. The forward pass lines compare
means, not p, so no past pass or fail changes.

## Limits

- 55 days in one autumn. An edge of about 0.1% a day or less would not show here. The interval still allows
  up to +0.10% a day for E-021.
- The list is today's S&P 100, which leans slightly towards stocks that have done well.
- The grouped control gives every stock one shared entry time a day, which is stricter than how the breaks
  really fall. On noise it was slightly strict (3.5% against 5%).

Bars are saved on this Mac, not republished. Their hash is in `results.json`.
