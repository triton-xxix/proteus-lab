# P-0612: Hyperliquid's vaults eleven weeks after 3 Oct

`cohort.py` pulled `stats-data.hyperliquid.xyz/Mainnet/vaults` keyless at 23:43 UTC on 19 Dec and set it beside the
3 Oct pull (same definitions as `intel/invo-copy-trading.md`). `results.json`. Raw pulls stay in `sandbox/`.

| | 3 Oct | 19 Dec |
|---|---|---|
| vaults listed | 9,476 | 9,482 |
| closed | 6,379 (67.3%) | 6,466 (68.2%) |
| closed vaults that lost (of those over 1 dollar either way) | 70.95% | 71.00% |
| closed vaults' summed all-time PnL | -$24.29M | -$24.90M |
| open vaults with at least 10k | 236 | 192 |
| of those, all-time PnL below zero | 39.4% | **46.9%** |

**The 3 Oct cohort** (the 236 funded open vaults, followed by address): 13 closed (5.5%, holding $0.99M then; 10 of
the 13 closed with an all-time loss), 223 still open, 170 still over 10k, none missing. Of the 223 still open, only
**29%** have a higher all-time PnL than on 3 Oct, and together they are down **$33.3M** since then.

**Called** (in `cohort.py`): closed share about 70% (hit, 68.2%); losing share of closed about 71% (hit, 71.00%);
about 15% of the cohort closed (**missed**, 5.5%). Funded vaults do not close fast. They stay open and lose.

## For the eToro write-up

This is the survivorship point measured twice. A copier who picked from the 3 Oct list of funded vaults had about a
seven-in-ten chance that the vault did worse over the next eleven weeks, and the list itself shrank from 236 to 192.
So the current list keeps reading as better than the vaults behind it do.

## Caveat

Only 6 vaults were created in eleven weeks, against 9,476 in the platform's life before 3 Oct. Either creation
nearly stopped, or this stats file is capped or stale for new vaults. The cohort figures follow existing addresses
and do not depend on that, but the platform-wide totals might.
