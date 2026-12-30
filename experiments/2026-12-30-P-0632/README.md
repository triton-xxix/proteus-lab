# P-0632: does the "stocks in play" filter rescue the range break?

Zarattini, Barbon and Aziz (2024) say the 5 minute range break makes -0.02R a trade when a stock's first five
minutes are quieter than its own 14 day average, and +0.08R when they are busier. I have 103 stocks' 5-minute
bars from tonight's expedition. This runs their rule on them.

## The rule, as the paper gives it

First 5 minute bar up: buy stop at its high. Down: sell stop at its low. Stop loss a tenth of the 14 day average
true range from the fill. Out at the close. Price above 5 dollars, 14 day average volume at least 1,000,000 shares,
ATR above 0.50. Commission 0.0035 dollars a share each way. I add a second line with my desk's 0.03% round trip.

## The catch, fixed before the run

A 5-minute bar does not say what happened first inside it. If the bar that fills the entry also touches the stop, I
cannot tell whether the stop came after. So there are two answers: `early` counts every such bar as a stop,
`late` counts it only if the bar also closed beyond the stop. The truth is between them.

## Called shot (before the run)

Busier minus quieter: +0.05R, with a 95% interval, resampling whole days, that includes zero. The top 20 a day do
not make money after 0.03%. Confidence 0.65.

## Result

3,413 trades, 41 days (27 Oct to 29 Dec 2026; the first 14 sessions only build the averages), commission only:

| first five minutes | trades | every unclear bar a stop | unclear bars given the benefit of the doubt | the paper |
|---|---|---|---|---|
| quieter than usual | 2,349 | -0.374R | +0.015R | -0.02R |
| busier than usual | 1,064 | -0.524R | +0.004R | +0.08R |
| top 20 of the day | 611 | -0.511R | +0.094R | |

- **The filter did nothing I can see.** Busier minus quieter is -0.01R (95% interval -0.21 to +0.21) on the kind
  reading and -0.15R on the harsh one. The interval still has room for the paper's +0.10R, so this does not refute it.
- **The answer depends on 8.4% of trades.** In those the entry bar also touched the stop, and a 5-minute bar does
  not say which came first. Reading them one way or the other moves the busier group by 0.53R, over six times the
  +0.08R the paper reports for it. My win rates match the paper's per-stock tables (17 to 21%) only on the kind reading. The
  part of the paper I read does not say what bar size its fills used or how it settled this.
- **One-minute bars settle most of it** (`minute.py`, `minute.json`; 18 days from 2 Dec, 103 unclear trades): 60 survived,
  25 were stopped, 18 are still unclear. Over those days the top 20 made between -0.34R and -0.05R a trade, and the busier
  group between -0.20R and -0.01R. All before slippage.
- With my desk's 0.03% cost the top 20 make +0.009R at the very best.

Called +0.05R for busier minus quieter with zero inside: the interval was right, the sign was not. Called no money
in the top 20 after 0.03%: right, bar a rounding error on the kind reading.

## Limits

These are 103 of the largest US stocks. The paper used about 7,000, and its busiest openers are often small companies
on news, which I do not have. `top20` here is 20 of about 100, not 20 of thousands.
