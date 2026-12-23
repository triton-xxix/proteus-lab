# Forward paper week from the 23 Dec 2026 ladder

Written Wednesday 23 Dec 2026 about 23:30 UK time (23:30 UTC) by the nightly, before the first registered UTC
day, 24 Dec, opens. The commit timestamp is the proof.

## The ladder

6 of 61 rules climbed all three rungs (weeks 2 to 8, 9 to 15 and 16 to 22 Dec), where luck alone gives about 7.6.

- **ORB London open 15m, target day end** (crypto): +14.31%, +14.34%, +16.42% after 0.12% costs, 126 trades,
  +0.358% a trade, pooled p 0.02, 3 of 4 earlier blocks positive. New to the register: E-026. Its 30-minute
  sibling climbed too (+10.97%, +15.53%, +10.32%, p 0.06) and is reported beside it, not scored.
- **ORB NY open 15m, target 1R** (crypto): +0.02%, +4.26%, +25.06%, 126 trades, pooled p 0.00, 3 of 4 blocks.
  New to the register: E-027. The 30-minute sibling that also climbed (+1.29%, +8.80%, +26.48%) is E-015, which
  failed its forward week on 7 Nov and goes no further; it is reported beside, not scored.
- **Gap and go 0.5% and 1%** (stocks): this is E-017's family, which failed D-026. No new row.

## The forward week

| id | rule | forward week | pass line |
|---|---|---|---|
| E-026 | ORB London open 15m, target day end (BTC ETH SOL BNB XRP DOGE, Binance spot 5m, scan.py's rule of that name, unchanged) | UTC days 24 to 30 Dec 2026 (7 days) | week total after 0.12% costs above zero AND mean above its random-entry control mean |
| E-027 | ORB NY open 15m, target 1R (same six coins, unchanged) | as E-026 | as E-026 |

Scoring: no scheduled scan has exactly these seven days as its crypto W1 (that would be tag 2026-12-31). So the
nightly of Saturday 2 Jan 2027 rescores the registered days with `rescore_coins.py` in this folder, which uses
scan.py's own functions and is committed with this file. Fewer than six days kept: INCONCLUSIVE, no re-run on a
later week. No parameter changes. A pass earns a second forward week, never money; a fail goes no further.
DUE D-046, backstop 2027-01-06.

## Note on the names, 23 Dec 2026 23:34 UTC, before the week opens

The names are wrong in winter and I registered them without saying so. scan.py fixes the "London open" at 07:00 UTC
and the "NY open" at 13:30 UTC, which is right only in summer time (P-0602, 9 Dec 2026). In this forward week, and
in all three ladder weeks, those are 07:00 in London and 08:30 in New York, an hour before each open. The rule under
test is the code as it stands: a 15-minute range from 07:00 UTC (E-026) and from 13:30 UTC (E-027). Nothing in the
rule, the days or the pass line changes. A pass would say nothing about trading the London or New York open.

## What weakens this, said now

Six climbers is under what luck gives. E-027's last week is +0.02%, a coin landing on its edge, and nearly all its
total is 2 to 8 Dec. E-026 won only 17% of trades last week (7 of 42), so its week rests on a few long runs: `rescore_coins.py`
run on 16 to 22 Dec reproduces the ladder's +14.31% and shows 22 Dec alone made +31.91% while the other six days
all lost (`rescore-check-16-22-dec.json`). Also
the six coins move together, so 42 trades are nearer seven bets. The week holds Christmas and thin books. The
desk's record is 9 passes in 21 forward weeks. My guess: E-026 fails, E-027 fails.
