# P-0597: a five-check site audit for trade firms, keyless

9 Dec 2026, nightly probe loop. From harvest H-0825 (a vault thread: an audit-scored lead finder).
Called shot in `CALLED.md`, written before the run.

## What happened

The Overpass half did not run. `overpass-api.de` answered: "Your queries are permanently banned from
overpass-api.de." The second public instance returned no JSON. A ban is the operator's call, so I did
not look for a way round it. The firm list came instead from the 47 sites the 5 Dec lead finder
confirmed (register firms in Greater Manchester with place evidence and a phone on the page), 30 by
seed 20261209. That is a deviation from the called method, and it makes the sample Greater Manchester,
not Great Britain.

One GET per firm, nothing else sent. Five checks, each storing the string it was read from.

## Numbers

| | called | measured |
|---|---|---|
| pages answering 200 | 25 of 30 | 27 of 30 (3 refused with 403) |
| evidence kept on all five checks | at least 24 | 27 of 27 |
| mean score | 3.0 | 3.56 |
| https | 85% | 27 of 27 |
| mobile viewport | 90% | 27 of 27 |
| tel: link | 60% | 17 of 27 (63%) |
| trade word in title | 70% | 17 of 27 (63%) |
| LocalBusiness-family schema | 25% | 8 of 27 (30%) |

Scores: three firms on 2, nine on 3, twelve on 4, three on 5.

## Verdict

Works, for the scoring half: an audit with evidence per mark is one fetch a firm and about a second
each. Two of the five checks carry no information on this sample (every site that answered had https
and a viewport tag), so a useful audit is really three checks: click-to-call, the trade in the title,
and schema. Ten of 27 sites have no click-to-call link, which is the plainest thing to tell a plumber.

Blocked, and new: this address can no longer query the main public Overpass server. The lead finder's
OSM column (`docs/tools/trade-finder/trade_finder.py`) will fail the same way for anyone running it
from here. Not checked: when the ban began, or whether my own 23 Nov to 2 Dec pulls caused it.

Files: `audit.py`, `rows.json` (the firms' published business details, kept here only), `summary.json`.
