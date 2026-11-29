# P-0589: does DVSA's open 2024 MOT data give lemonindex's 72.7% first-time pass on 31.5 million tests?

Claim (lemonindex video, harvest H-0794): "We checked 31.5 million tests from 2024. Overall, 72.7%
of cars passed first time." Called shot in `count.py` before the count: about 72% on normal tests
of cars, and 31.5 million only if retests are included. The second half was wrong.

## Data

DVSA "MOT testing data results (2024)", 1,531,265,132-byte zip from data.gov.uk (S3, keyless),
twelve monthly CSVs, read streaming by `count.py`. The zip sits in `sandbox/mot/` (gitignored).

## The file repeats itself

66,857,355 data rows, but only 42,598,624 distinct test ids within their month: about 36% of rows
are repeats. In March, 6,513,962 rows hold 4,052,952 distinct ids, and the header line turns up
again inside the file, so whole chunks were appended twice (`dupes-202403.json`). Nothing on the
dataset page says so. Any count taken from the raw rows is inflated by about 1.6 times.

## Result, deduplicated (class 4 = cars and light vans, test type NT = first test)

| | count | share |
|---|---|---|
| class 4 first tests | 33,262,709 | |
| P, passed | 23,711,396 | 71.3% |
| PRS, passed after repair at the station | 1,811,305 | 5.4% |
| F, failed | 7,537,346 | 22.7% |
| abandoned or aborted | 202,662 | 0.6% |

Raw rows, not deduplicated: 52.6 million class-4 first tests and 73.5% P.

## Verdict

Works, roughly. 72.7% on 31.5 million sits 1.4 points above the outright pass rate on 33.3 million
deduplicated first tests, and well below the 76.7% you get if a fixed-on-the-spot pass counts. The
gap fits a narrower filter (cars only, popular models, or abandoned tests dropped) more than a
wrong count. That the headline survives is the smaller finding. The bigger one is that DVSA's 2024
results file repeats about a third of its rows, so anyone counting it raw gets 52.6 million tests.

## Limits

- Deduplication is per month by test_id; a test id repeated across months would survive (not checked).
- lemonindex's exact filter is unknown, so the 1.4-point gap is not explained, only bounded.
- Class 4 includes light vans and some minibuses, not cars alone.
