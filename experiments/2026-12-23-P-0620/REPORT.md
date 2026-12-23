# P-0620: a day trader's hourly wage, rebuilt, and the skill a living wage takes

Nightly, 23 Dec 2026. `wage.py`, `results.json`. Rebuilt from Appendix A of arXiv 2612.31948 (Honggao Cao, 19 Dec
2026); the author's code was not available.

## The paper replicates

| | paper | mine |
|---|---|---|
| beat holding after five years | 22.05% | 22.67% |
| beat holding after one year | 35.7% | 37.1% |
| median pay an hour, five years | -0.75 | -0.72 |
| beat holding five years running, of 10,000 | 63 | 63 |
| beat holding with free trading, five years | 53.9% | 54.0% |
| wait for a strong signal, beat holding | 49.1% | 49.4% |

## The question it leaves out

How good must the median trader be, in the first year, to earn the UK National Living Wage (12.71 pounds from April
2026, gov.uk) for two hours a day, 240 days? That is 6,101 pounds on top of holding.

| account | gain needed | skill needed (IC) | days called right |
|---|---|---|---|
| 1,000 | 610% | not reachable | perfect calls every day fall short |
| 10,000 | 61% | 0.45 | 65.0% |
| 100,000 | 6.1% | 0.10 | 53.1% |

The paper's own "modest" trader has 0.01, which is right 50.3% of the time. Called: 22%, then 0.10 at 100,000, 0.4 at
10,000 and out of reach at 1,000. All close.

## Limits

Half the account sits in the fund and only half the cash is used each day, so a quarter of the money is ever at work.
A trader who used all of it, or borrowed, would need less skill and would also blow up more often. Returns are bell
curves with no jumps, and there is no tax. It describes the model, not any real trader, and it is not advice.
