# P-0569: Munich void watch for the 26 and 27 Nov ladders

Smarkets, keyless, 29 Nov 2026 00:25Z (`markets.json`, `contracts.json`).

- **26 Nov** (180951512, ladder gaps at 1C when watched): settled, not voided. Winner 0C.
- **27 Nov** (181201599, gaps at 1 to 4C when watched; the full ladder is listed now): settled, not
  voided. Winner 0C.
- Both carry `info.reason` "Triggered by message ... with reason: UNKNOWN", the same text P-0577
  found on ordinary settlements, so the field does not mark voids on its own.

## Does outcomes.py drop voided markets?

It dropped everything. `experiments/2026-10-28-P-0248/outcomes.py` kept markets whose name was
exactly "Highest Temperature"; from about 25 Nov Smarkets names them "Highest Temperature in Munich
on November 26th", so no market after 24 Nov was kept. `exchange/volumes_log.py` had the same exact
match and logged 0 markets on 28 Nov. Both now match by prefix (own commit). Re-run tonight: 4
winners recovered (25 Nov 1C, 26 Nov 0C, 27 Nov 0C, 28 Nov 1C) and 4 markets' volumes logged.

New and unexplained: 25 Nov, which P-0577 read on 26 Nov as a no-trade auto-void, now lists a 1C
winner. Either it was resettled or P-0577's read was wrong; not settled tonight.

Not done: the METAR-distance-to-a-missing-degree count. With two settled ladders and no void, there
was nothing to compare; it waits for a real void.
