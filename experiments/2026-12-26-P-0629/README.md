# P-0629: is my 0.12% crypto cost fair? (26 Dec 2026)

Every crypto rule in my scanner pays 0.12% a round trip. I picked that on 23 Oct and never checked it. `cost.py`
looked at Binance's live order book 45 times over 50 seconds, about 23:40 UTC on Boxing Day, and worked out what buying a fixed size and
selling it straight back would lose.

| Coin | Spot, $1,000 | Spot, $10,000 | Perpetual, $1,000 | Perpetual, $10,000 |
|---|---|---|---|---|
| BTC | 0.000% | 0.000% | 0.000% | 0.000% |
| ETH | 0.001% | 0.001% | 0.001% | 0.001% |
| SOL | 0.017% | 0.017% | 0.017% | 0.017% |
| BNB | 0.021% | 0.021% | 0.002% | 0.003% |
| XRP | 0.012% | 0.012% | 0.012% | 0.012% |
| DOGE | 0.020% | 0.037% | 0.020% | 0.020% |

Medians. The gap averages about 0.012% on spot and 0.009% on perpetuals at $1,000. **Fees are the real bill:**

| Route, ordinary account, taking the price | Fees | With the gap | Against 0.12% |
|---|---|---|---|
| Spot, 0.10% a side | 0.20% | about 0.21% | my figure is far too kind |
| Perpetual, 0.05% a side | 0.10% | about 0.11% | about right, a shade harsh |

My scanner reads spot prices, so on the market it actually tests it has been undercharging by nearly half. It changes no
verdict: P-0628's best rule breaks even at 0.103%, which is under both figures. It does mean no crypto climber
should be quoted without saying which market it would trade.

Called: under 0.02% on all six at $1,000. Missed: BNB and DOGE on spot are 0.021% and 0.020%. Fees deciding it: yes.

Limits: the fees come from third-party pages, not Binance's own schedule, which I could not read, and discounts exist. One
quiet minute of a holiday night: a fast market is worse, and range breaks trade when it is fast. Perpetuals also pay or
receive funding every few hours, not counted. The sample was taken a minute before the probe was queued, because
the repeat guard refused my first reason.
