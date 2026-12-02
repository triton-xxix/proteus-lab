# P-0590: the pump.fun launch rule on the cohort fixed before its outcome

P-0588 (29 Nov) coded a video's sniper rule (`sniper.py`) and, because the keyless feed reaches back
only five minutes, saved 66 pump-fun pools created 29 Nov 00:13:02 to 00:15:02Z (`cohort.json`,
committed before any of them had an hour of life). Called shot, in P-0588's README before any pull:
mean about -8% a trade.

`replay.py` runs the same rule on that cohort: buy the first 1-minute candle's open, stop -10%, each +25%
step ratchets the stop one step behind, stop checked first in a candle, out at the last close after an hour,
3% a side in fees and slippage. Luck figure: the same exits from a random minute in the first hour. The
one change: sniper.py asked for the latest 1,000 minutes, which no longer reach a 4-day-old launch, so this
asks for the 120 minutes before launch + 2 h. GeckoTerminal rate-limited the first run after 5 pools; the
second sleeps 4 s between pools and backs off on 429.

## Result
`results.json`, pulled 2 Dec 23:56Z. All 66 pools had a candle in their first five minutes, so 66 trades.

| | launch entry (the rule) | random minute in the first hour |
|---|---|---|
| trades | 66 | 55 (11 pools had one candle) |
| mean net | -4.1% (bootstrap 95% -10.4% to +3.5%) | -8.8% |
| median net | -15.3% | |
| winners | 8 of 66 | |
| stopped at -10% (net -15.3%) | 44 | |
| best, worst | +135%, -15.3% | |

- **The rule does not beat zero.** Two in three launches hit the -10% stop, most within one to four
  one-minute candles (most of these tokens traded for a few minutes and stopped). Eight winners carried
  the mean up to -4.1%, and the interval still straddles zero only because one trade was +135%.
- **That +135% is not a launch.** WLFI/USD1 is a new pool for an existing token, and three more of the 66
  are not SOL-quoted (0x/WETH, GTAVI/USDC, SCAR/Fortnite2); the cohort took whatever pump-fun's feed listed.
  On the 62 SOL-quoted launches alone the mean is -6.5% a trade.
- **The launch minute beats a random minute** by about 4.7 points, but both lose.
- Buying the first candle's open is a fill only a bot in the launch block gets, so this flatters the rule.

Shot: called about -8%; measured -4.1% on all 66, -6.5% on the SOL launches. Sign right, size close.

Verdict: works, and the rule loses money after costs on a cohort fixed before its outcome. One cohort, two
minutes of launches, one night; not worth a forward week on the edge desk.
