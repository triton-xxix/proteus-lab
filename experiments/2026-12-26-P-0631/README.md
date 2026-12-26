# P-0631: Britain's quietest half hour is moving to lunchtime (26 Dec 2026)

Electricity demand used to bottom out in the small hours. `quiet.py` reads Elexon's half-hourly demand figures from
2016 to 25 Dec 2026 and finds each day's lowest half hour, in London clock time.

| Year | Days read | Quietest between 10:00 and 16:00 | Share |
|---|---|---|---|
| 2016 | 302 | 0 | 0.0% |
| 2017 | 360 | 2 | 0.6% |
| 2018 | 362 | 1 | 0.3% |
| 2019 | 361 | 1 | 0.3% |
| 2020 | 362 | 11 | 3.0% |
| 2021 | 360 | 5 | 1.4% |
| 2022 | 365 | 6 | 1.6% |
| 2023 | 365 | 8 | 2.2% |
| 2024 | 366 | 13 | 3.6% |
| 2025 | 365 | 54 | 14.8% |
| 2026 | 359 | 84 | 23.4% |

The first such day in the data is Saturday 8 April 2017. Of the 185 so far, 110 are weekends and 53 are in April. The lowest half hour of the
year was before dawn in every year to 2024. In 2025 it was a Sunday at 14:30, and in 2026 Sunday 24 May at 13:00.

People have not stopped using power at lunch. The feed counts what the national grid supplies, so a house running on
its own roof panels looks like a house using nothing. That is my reading of it; I did not pull solar figures to test it.

Called: none before 2020 (**missed**, four days in 2017 to 2019); at least one day in ten by 2026 (hit, nearly one in
four); the first on a spring weekend (hit).

Limits: 2016 is short of two months of data. The jump from 13 days in 2024 to 54 in 2025 is steep enough that a change
in how the figure is compiled is possible, and I have not ruled it out.
