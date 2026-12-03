# P-0594: Smarkets Munich ladders in the first quarter hour after midnight UTC

Refill 256 (from P-0577: the 25 Nov void was stamped 00:00:15Z on its own day, "no trades"). The 28 and
29 Nov ladders it named are gone from the API, so this reads the ones live tonight: 30 Nov (no trade),
2 Dec (traded, volume 120), 3 Dec (today, X-0072's market) and 4 Dec, at about 00:05 and 00:15 UTC on 3 Dec.
`minute.py` appends one line per market per read to `reads.jsonl`: market state, info.reason, modified,
and each contract's state.

## Called shot, written before the first read
The 2 Dec ladder is already settled at the first read, its modified stamp inside the first minute after
00:00 UTC on 3 Dec; 30 Nov is voided; 3 and 4 Dec are open. Stated p 0.5.

## Result
One read at 00:02:33Z on 3 Dec (`reads.jsonl`); the second read was not taken, because the first answered
the question.

| ladder | state at 00:02Z | modified | winner | traded |
|---|---|---|---|---|
| 30 Nov | settled | 30 Nov 23:44:13Z | 1C | no (volume 0) |
| 2 Dec | settled | 2 Dec 23:44:58Z | 1C | yes (volume 120) |
| 3 Dec | live (in play) | 1 Dec 05:34Z | | |
| 4 Dec | open | 2 Dec 05:22Z | | |

- **Settlement comes before midnight, not after.** Both finished ladders were settled at about 23:44 UTC
  on their own day, with "reason: UNKNOWN" (the same message form P-0577 saw), and every contract marked
  winner or loser. That fits the "about 23:46 UTC settlement print" the nightly's volumes step already
  allows for.
- **A no-trade ladder is not always voided.** 30 Nov had volume 0 and was settled with a winner, so
  P-0577's 25 Nov void ("no trades", 00:00:15Z the next day) is not the rule for every untraded ladder.
- **Today's ladder goes in play at midnight**: 3 Dec reads "live" at 00:02, its contracts "live" too, so
  X-0072's market is in play while the day runs.

Shot: settled at the first read, hit; stamp inside the first minute after midnight, missed (about 15
minutes before it); 30 Nov voided, missed (settled); 3 and 4 Dec not settled, hit.

Verdict: works. Caveat: two finished ladders, one night; why 25 Nov was voided and 30 Nov settled with no
trades on either is not answered here.
