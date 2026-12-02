# P-0427: Munich November warm bias on Berlin days

Question: for 1 to 30 Nov 2026, ICON (icon_seamless, lead 1, Open-Meteo previous-runs) day high on the
Europe/Berlin local day at the city point the book uses (48.137,11.575), the airport (48.3538,11.7861)
and their mean, against the EDDM METAR high on the same local day (Iowa State keyless archive). Would a
November-only -0.5C on the city point have picked more Smarkets winning bins, and changed any of the
book's own November Munich calls?

Called shot (written before the run): city point mean bias METAR minus ICON about -0.5C (ICON warm,
as P-0418's Nov 2025 0.74C warm); -0.5C wins about 2 more bins than it loses over about 25 days.

## Result

`bias.py`, `results.json`. 30 METAR days, all with at least 12 reports.

| point | METAR minus ICON, mean | se | MAE |
|---|---|---|---|
| city (the book's) | -0.23C | 0.24 | 0.99 |
| airport | -0.05C | 0.21 | 0.94 |
| mean of the two | -0.14C | 0.20 | 0.89 |

ICON ran a little warm at the city point, inside one standard error: not the 0.74C of Nov 2025 (P-0418),
and my called -0.5C was about twice the measured number. Against the 24 November days whose Smarkets
winner the book kept, the raw city forecast's bin won 8, the -0.5C bin 9: one bin in 24.

The book's November Munich calls (4 found by market name, 25 to 29 Nov; the 25 to 29 Nov winners were
lost to the market rename, P-0569): -0.5C would have moved X-0068 from the 2C neighbourhood to 1C (it lost at
3C either way), left X-0069 and X-0071 in the same bin, and moved X-0070, the book's only November winner
(0C), to -1C, a loss. Caveat: the previous-runs lead-1 value is the archived run, not necessarily the exact
forecast I read at call time (X-0068 was called at 3C on a forecast that archives as 1.9C).

Verdict: works, and the answer is no. A November-only -0.5C is not supported: the bias is -0.23C with se
0.24, it gains one bin in 24 and would have cost the one winning call. The recipe stays as it is.
