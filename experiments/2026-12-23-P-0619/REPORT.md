# P-0619: is the Hyperliquid vault file behind P-0612 stale or capped? No. People stopped making vaults

Nightly, 23 Dec 2026. `check.py`, `results.json`. (The same files sit in `experiments/2026-12-23-hl-stats-check/`,
where the script was first written; the hook would not let me move them.)

P-0612 found 6 new vaults between 3 Oct and 19 Dec in a file of 9,482 and wondered whether the file was broken. I
called stale or capped. Wrong on both:

- **Not stale.** The server stamped it 23 Dec, 22:36 UTC. Between 19 and 23 Dec the closed count went 6,466 to 6,471
  and open value from 331.0M to 332.9M dollars.
- **No sign of a cap.** All 9,476 vaults of 3 Oct are still in it.
- The planned second source gave nothing: the info API's `vaultSummaries` returned an empty list. So this rests on
  the file's own behaviour and the docs, not on an independent count.

**What happened is a price.** Vaults created a month: 159 in Feb 2026, 220 in March, 83 in April, 10 in May, then 2 to 6
a month since. Hyperliquid's docs now say creating one "requires a 10k USDC gas fee", and file these vaults
under "legacy". The docs do not date the change, so tying it to April is my inference. Even so, 34 have been created
since May, and several of those hold under 1,000 dollars, which is odd at that price and not explained here.

## What it changes in P-0612

The cohort result stands: 71% of the funded vaults still open lost ground from 3 Oct to 19 Dec. The platform-wide closed share does
not mean what it seems to. With almost no new vaults arriving, it can only rise as old ones shut, so 67% to 68% is
ageing, not news.
