# P-0486: London City and Le Bourget on 30 days

P-0485 (17 days) found ICON 0.66 C too cold on London City's 8 low-cloud mornings and 0.50 C too warm on
the other 9 (gap +1.16 C), the opposite sign to Munich, and said: re-run at the end of November before
deciding whether the sign is real. This is that re-run, same scripts, window 1 to 30 Nov
(`make.py` copies them and changes only the dates and output paths).

## Called shot, written before the run
The London City gap shrinks but keeps its sign: between +0.2 and +0.8 C over about 30 days. Le Bourget
stays near zero (within 0.4 C either way). The market still beats ICON's mean absolute error at both.
Stated p 0.5.

## Result
`cities.py` then `icon.py` then `perm.py` (all keyless; `cities-results.json`, `icon-results.json`,
`perm.json`). 30 days at each station; the market's resolved bucket matched the METAR day high on all 60
station-days.

| | London City (EGLC) | Le Bourget (LFPB) |
|---|---|---|
| ICON lead-1, mean absolute error | 0.71 C | 0.82 C |
| Market at 09Z, mean absolute error | 0.51 C | 0.59 C |
| ICON on low-cloud mornings | +0.76 C too cold (10 days) | -0.40 C (5 days) |
| ICON on other mornings | -0.15 C (20 days) | -0.01 C (25 days) |
| ICON gap | +0.91 C, permutation p 0.002 | -0.39 C, p 0.45 |
| Market gap | +0.37 C | -0.04 C |
| ICON's rounded degree right | 8 of 30 | 11 of 30 |
| Market favourite right | 17 of 30 | 15 of 30 |

- **London City's sign held.** Over the second half of November (13 more days, 2 more low-cloud mornings)
  the gap fell from +1.16 C to +0.91 C and did not flip. Shuffling the low-cloud flag 20,000 times gives
  a gap that big 0.2% of the time. ICON runs too cold on low-cloud mornings at EGLC, the opposite of Munich.
- **The market takes about 60% of it out by 09Z** (+0.37 C left of +0.91), close to the half P-0485 saw.
- **Le Bourget shows nothing**: 5 low-cloud mornings, gap -0.39 C, p 0.45.

Shot: London gap between +0.2 and +0.8 C missed, high (+0.91); Le Bourget within 0.4 C hit (-0.39); market
beats ICON's MAE at both, hit. Two of three.

Caveats: one November, and the low-cloud mornings may cluster in one or two weather spells; the airport
point and the UTC day are P-0485's choices (London's local day is UTC). The market is priced at 09Z with the
morning in it, the model the day before, so this measures what is left to find, not a race.

Verdict: works. For anyone forecasting Polymarket's London market the night before: on a forecast
low-cloud morning at London City, ICON's high wants nudging up by about a degree.
