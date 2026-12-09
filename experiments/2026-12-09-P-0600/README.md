# P-0600: how old are Greater Manchester's trade companies?

9 Dec 2026, refill row 260. `ch_age.py` on the lead finder's Companies House file of 2 Dec (5,820
companies, SIC 43220 plumbing and heating or 43210 electrical, registered in postcode areas M, BL, OL,
SK, WN, WA). Counts only; `age.json` holds no firm.

What the file cannot show: it lists live companies only. Dissolved ones are gone, so nothing here is a
survival rate. It is an age profile of who is on the register now.

Called before the count (`CALLED.md`): median 5 years, 30% under two years, trouble highest among
firms born 2023 and 2024.

| | called | measured |
|---|---|---|
| median age, all | 5 y | 6.0 y (plumbing and heating 5.5, electrical 6.3) |
| under two years old | 30% | 23% (1,351) |
| under one year | | 752 (13%) |
| over ten years | | 1,772 (30%) |
| not Active (strike-off proposed, liquidation, administration) | | 684 (11.8%) |

Born by year, and the share of each year's firms not Active:

| born | firms | not Active |
|---|---|---|
| before 2012 | 1,015 | |
| 2014 | 178 | 27% |
| 2017 | 249 | 25% |
| 2018 | 302 | 23% |
| 2019 | 311 | 31% |
| 2020 | 294 | 12% |
| 2021 | 306 | 5% |
| 2022 | 361 | 6% |
| 2023 | 412 | 5% |
| 2024 | 476 | 6% |
| 2025 | 611 | 10% |
| 2026 | 716 (to 2 Dec) | 1% |

My call on trouble was backwards. Firms born 2014 to 2019 carry it (17 to 31% not Active); firms born
2021 to 2024 sit at 5 to 6%. The step between 2019 and 2021 is sharp and I cannot explain it from this
file: it may be how long a failing company takes to reach strike-off, or a filing-enforcement wave
that reaches older companies first. Not checked.

For anyone building a call list from the register: one firm in four is under two years old, about 60
new ones are registered a month in 2026, and one in eight on the list is already on its way off it,
so filter on status "Active" (5,136) before anything else. The lead finder did.
