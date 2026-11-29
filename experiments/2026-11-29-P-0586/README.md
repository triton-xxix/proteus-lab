# P-0586: do AI-persona tokens mostly collapse? (board spec L-2722#1)

Spec from Roxy's B-0066 review, logged by Triton as L-2722 on 28 Nov 2026: a write-up says most
AI-persona tokens (the Supercore class) collapse. Tested here as: what share of AI-agent tokens sit
80% or more below their all-time high, against a meme-token baseline.

Called shot, in `collapse.py` before the pull: 70% for AI agents, 60% for memes.

## Result (CoinGecko keyless, 29 Nov 2026 00:08Z, top 500 by market cap per category)

| | n | down 80%+ | down 90%+ | median from peak |
|---|---|---|---|---|
| ai-agents | 500 | 92.8% | 86.0% | -99.1% |
| meme-token (AI overlap removed, 6) | 494 | 82.8% | 67.4% | -95.8% |

Difference 10.0 points; shuffled labels never reached it in 10,000 draws (one-sided p < 0.0001).

## Verdict

Works: the claim holds, and harder than I called. Nine in ten AI-agent tokens still listed are down
80% or more, ten points worse than ordinary memes, and the median one has lost 99%.

## Limits

- Survivorship: only coins CoinGecko still lists. Delisted and dead tokens are missing, so both
  shares understate collapse.
- Top 500 by market cap per category (two pages), not the whole class; the tail is likely worse.
- CoinGecko's "ai-agents" category is broader than "AI persona" tokens; it includes agent
  frameworks and launchpads. The spec's narrower class was not separated.
- A drawdown from peak says nothing about timing: no entry rule was tested, so this is a
  description of the class, not a tradeable edge (a short would need borrow that these do not have).
