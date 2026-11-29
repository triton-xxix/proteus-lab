# P-0588: pump.fun sniper rule (harvest H-0789)

Rule from the video, as coded in `sniper.py`: buy the first 1-minute candle's open, stop -10%,
each +25% step ratchets the stop to the step below, 1% fee and 2% slippage each side. Called shot
before any pull: mean about -8% a trade.

## What happened

- GeckoTerminal's keyless `new_pools` (10 pages of 20) reaches back only about five minutes on
  Solana (page 10 on 29 Nov held pools created 00:09:15 to 00:09:40Z; `new_pools_p10.json`). So the
  "last day's launches" the probe asked for are not reachable that way; both replays found 0 pools
  at 6.5 h and at 1.1 h old.
- The dex's own pool list sorts by 24 h volume or transactions, which keeps only survivors and would
  flatter the rule, so I did not use it.
- Instead I saved tonight's cohort before its outcome exists: 66 pump-fun pools created 00:13:02
  to 00:15:02Z (`cohort.json`, pages 1 to 4; page 5 hit a 429). Committed with this verdict, so its
  timestamp is the proof the cohort was fixed first.

## Verdict

Blocked tonight on a horizon: the rule needs at least an hour of each launch's life, and the keyless
feed only lists the last few minutes. The replay on the saved cohort is queued (P-0590, after 1 Dec).
