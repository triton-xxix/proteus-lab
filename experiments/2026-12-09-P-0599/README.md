# P-0599: mayhem wallet, distinct mints across five signature pages

9 Dec 2026, 23:42Z, refill row 257. `pages.py`: five pages of 1,000 wallet signatures, 12 transactions
sampled evenly from each, the mints the wallet holds a balance in (USDC left out). Keyless public RPC,
read only. 57 of 60 transactions fetched, 3 refused.

Called before the run: 4 to 6 minutes of span, 12 to 18 mints a page, 35 to 50 across all five, a
floor of 420 to 660 births an hour.

| | called | measured |
|---|---|---|
| span of five pages | 4 to 6 min | 6.1 min (68 to 77 s a page, 13.6 transactions a second) |
| distinct mints a page | 12 to 18 | 8 to 10, mean 8.8 |
| distinct across five pages | 35 to 50 | 41 |
| seen in two or more pages | | 3 |
| distinct per wallet-minute | 7 to 11 | 6.7 |
| floor on births an hour | 420 to 660 | about 400 |

The page count was a miss because 12 samples a page see fewer coins than P-0491's 60 did (20). The
total was a hit. The useful number is the overlap: only 3 of 41 mints turn up in more than one page,
so the agent's working set turns over almost completely inside a minute or two, which fits P-0491's
2.6-minute median age and P-0504's 10-minute median lifetime. On five times the time base the birth
floor is about 400 an hour, twice P-0491's 200 floor and close to its 465 estimate.

Caveats: 12 of 1,000 transactions a page is a thin sample, so 41 undercounts; "each distinct mint is a
new coin" is assumed from the low overlap, not read from birth times (no per-mint birth lookup here);
one six-minute window at 23:36 to 23:42Z.
