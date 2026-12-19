# P-0609: London low-cloud market gap on 41 days

Polymarket's "highest temperature in London" daily markets, 1 Nov to 11 Dec 2026, every event read (41 of 41,
station EGLC in all 41 descriptions). Error = resolved degree minus the 09:00Z implied mean. Low cloud = BKN, OVC or
VV at or below 500 ft in EGLC's METARs before 10Z (P-0446's flag). `market.py`, `results.json`.

| | days | mean error (truth minus market) |
|---|---|---|
| low-cloud mornings | 13 | +0.253C |
| the rest | 28 | +0.022C |
| gap | | **+0.231C, permutation p 0.25** (10,000 shuffles, two-sided) |
| 1 to 30 Nov only | 10 low | +0.373C (P-0486 had +0.37 on the old endpoint) |

All days: mean error +0.095C, mean absolute error 0.475C.

**Called** (`CALLED.md`): about +0.25C and p above 0.05. **Hit on both.** The three December low-cloud mornings pulled
the gap down from +0.37 to +0.23. One in four random splits of these 41 days gives a gap this big, so it is noise, and
the London row closes. There is nothing to trade, and with the exchange book dead nothing to call anyway.

## The endpoint

`clob.polymarket.com/prices-history` now answers 410 Gone. `data-api.polymarket.com/v2/prices-history?tokenId=&start=&end=&bucketSeconds=3600`
answers keyless, with points as `{timestamp, price, resolution_seconds}` under `data`. Each series ends with a
zero-length point priced 0.0 at the end time. Skip it or the read is wrong. The November figure matching P-0486 to
0.003C is the check that the new reader gets the same prices.
