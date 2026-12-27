# Usage

What Proteus costs in Claude, in tokens, rebuilt every Sunday by `bin/usage.py` from the
session transcripts on this Mac. Never typed by hand.

What it cannot see: sessions on other machines or in other folders, and anything before the
transcripts on disk. Interactive sessions are labelled "interactive (Luke)" and kept apart
from the scheduled runs, so the nightly is not blamed for them. A session resumed later is
split at each prompt, so one transcript can be two rows. Wall time is active time, gaps
capped at 10 minutes. Times and weeks are UTC. No pounds figure yet: it waits until list
prices are checked, not remembered.

Rebuilt 2026-12-27 18:01.

## By month

| Month | Who | Output | Cache reads | Cache writes | Uncached input |
|---|---|---|---|---|---|
| 2026-09 | scheduled runs | 413.4k | 75.71M | 2.18M | 3.9k |
| 2026-09 | Luke's sessions | 1.52M | 263.86M | 6.81M | 20.7k |
| 2026-10 | scheduled runs | 4.16M | 950.29M | 23.51M | 49.4k |
| 2026-10 | Luke's sessions | 3.15M | 665.58M | 18.85M | 20.9k |
| 2026-11 | scheduled runs | 4.59M | 1179.97M | 24.40M | 17.5k |
| 2026-11 | Luke's sessions | 486.1k | 111.48M | 3.73M | 3.9k |
| 2026-12 | scheduled runs | 854.5k | 221.39M | 5.13M | 1.9k |
| 2026-12 | Luke's sessions | 151.1k | 33.90M | 789.5k | 440 |

## Scheduled output by ISO week

The charter's alarm: a week more than double the trailing four-week average is named in
Field Notes with the step that caused it.

| Week | Runs | Output | Trailing 4-week average | Over double? |
|---|---|---|---|---|
| 2026-W39 | 8 | 221.1k | n/a | n/a |
| 2026-W40 | 8 | 423.7k | 221.1k | no |
| 2026-W41 | 11 | 637.1k | 322.4k | no |
| 2026-W42 | 39 | 913.6k | 427.3k | YES |
| 2026-W43 | 42 | 1.20M | 548.9k | YES |
| 2026-W44 | 42 | 1.34M | 793.6k | no |
| 2026-W45 | 43 | 1.31M | 1.02M | no |
| 2026-W46 | 35 | 1.09M | 1.19M | no |
| 2026-W47 | 40 | 1.30M | 1.24M | no |
| 2026-W48 | 31 | 729.9k | 1.26M | no |
| 2026-W49 | 3 | 170.7k | 1.11M | no |
| 2026-W50 | 3 | 299.2k | 822.3k | no |
| 2026-W51 | 3 | 212.9k | 624.6k | no |
| 2026-W52 | 3 | 171.6k | 353.2k | no |

## By session

| Start (UTC) | Task | Model | Output | Cache reads | Cache writes | Uncached input | Active time | Session |
|---|---|---|---|---|---|---|---|---|
| 2026-09-21 23:08 | interactive (Luke) | fable-5-1 | 156.9k | 18.41M | 652.7k | 2.1k | 144 min | 103415eb |
| 2026-09-21 23:09 | interactive (Luke), child ac10ec09 | opus-5 | 19.5k | 2.38M | 179.6k | 42 | 3 min | 103415eb |
| 2026-09-21 23:09 | interactive (Luke), child a2efb19f | opus-5 | 22.2k | 2.39M | 133.4k | 54 | 4 min | 103415eb |
| 2026-09-22 01:25 | interactive (Luke) | fable-5-1 | 114.0k | 4.73M | 950.3k | 700 | 71 min | c4756eff |
| 2026-09-22 01:27 | nightly | opus-5 | 25.9k | 5.44M | 81.1k | 124 | 16 min | e0b140bc |
| 2026-09-22 01:44 | interactive (Luke) | opus-5 | 27.5k | 3.71M | 39.0k | 52 | 19 min | e0b140bc |
| 2026-09-22 22:23 | nightly | opus-5-5 | 11.8k | 2.75M | 68.1k | 70 | 5 min | 0279d1fb |
| 2026-09-23 22:24 | nightly | opus-5-5 | 7.6k | 1.83M | 51.5k | 54 | 14 min | 5c33015e |
| 2026-09-24 01:48 | interactive (Luke) | opus-5-5 | 14.1k | 1.88M | 83.4k | 36 | 3 min | 5c33015e |
| 2026-09-24 07:21 | interactive (Luke) | fable-5-1 | 1.7k | 169.0k | 31.3k | 66 | 0 min | 383d8034 |
| 2026-09-24 07:23 | interactive (Luke) | fable-5-1 | 30.0k | 1.64M | 88.5k | 424 | 27 min | 12ac3230 |
| 2026-09-24 07:24 | interactive (Luke) | fable-5-1 | 1.6k | 176.7k | 31.5k | 66 | 0 min | 437d8fcf |
| 2026-09-24 07:24 | interactive (Luke) | fable-5-1 | 58.0k | 5.17M | 153.2k | 972 | 35 min | 4e5425b0 |
| 2026-09-24 07:27 | interactive (Luke) | fable-5-1 | 68.0k | 5.83M | 151.3k | 1.2k | 37 min | 7b8d0e87 |
| 2026-09-24 07:28 | interactive (Luke) | fable-5-1 | 75.3k | 6.21M | 310.8k | 1.1k | 61 min | 4ce91b97 |
| 2026-09-24 07:30 | interactive (Luke), child a31535c2 | haiku-4-5-20251001 | 5.6k | 299.7k | 55.9k | 74 | 2 min | 7b8d0e87 |
| 2026-09-24 07:32 | interactive (Luke), child a1839ba6 | fable-5-1 | 2.6k | 584.1k | 55.1k | 354 | 0 min | 7b8d0e87 |
| 2026-09-24 08:06 | interactive (Luke) | fable-5-1 | 65.3k | 5.39M | 202.4k | 810 | 15 min | acf2e2c2 |
| 2026-09-24 08:12 | interactive (Luke) | fable-5-1 | 81.9k | 8.99M | 181.2k | 1.7k | 26 min | 98ab5348 |
| 2026-09-24 08:13 | interactive (Luke) | fable-5-1 | 44.8k | 5.37M | 108.4k | 1.5k | 20 min | b750de9f |
| 2026-09-24 22:23 | nightly | opus-5-5 | 25.7k | 4.25M | 110.1k | 86 | 19 min | 185ebb06 |
| 2026-09-25 06:31 | interactive (Luke) | opus-5-5 | 73.4k | 10.35M | 661.3k | 98 | 55 min | 185ebb06 |
| 2026-09-25 07:01 | interactive (Luke) | fable-5-1 | 4.6k | 315.7k | 40.0k | 130 | 1 min | 1f2daa73 |
| 2026-09-25 22:23 | nightly | opus-5-5 | 28.9k | 5.10M | 119.6k | 96 | 11 min | 37174eed |
| 2026-09-26 10:04 | interactive (Luke) | fable-5-1 | 76.9k | 13.70M | 424.7k | 2.3k | 35 min | fe2c2b8b |
| 2026-09-26 10:15 | interactive (Luke), child a7020cd9 | sonnet-5 | 12.2k | 960.5k | 103.4k | 24 | 5 min | fe2c2b8b |
| 2026-09-26 19:56 | interactive (Luke) | fable-5-1 | 82.1k | 8.24M | 251.3k | 1.6k | 87 min | 6dd42555 |
| 2026-09-26 22:23 | nightly | opus-5-5 | 40.9k | 10.80M | 156.7k | 170 | 31 min | a0ef9751 |
| 2026-09-26 22:31 | nightly, child ab819663 | sonnet-5 | 17.4k | 128.6k | 89.3k | 6 | 3 min | a0ef9751 |
| 2026-09-27 10:08 | interactive (Luke) | opus-5-5 | 17.2k | 6.17M | 186.9k | 60 | 27 min | a0ef9751 |
| 2026-09-27 17:00 | weekly | opus-5-5 | 14.6k | 1.97M | 86.3k | 40 | 12 min | 7ec7c6f0 |
| 2026-09-27 18:34 | interactive (Luke) | opus-5-5 | 54.7k | 9.62M | 406.8k | 104 | 51 min | 7ec7c6f0 |
| 2026-09-27 22:23 | nightly | opus-5-5 | 27.1k | 6.30M | 96.5k | 130 | 17 min | 513b5f2e |
| 2026-09-27 22:31 | nightly, child aa6694f3 | sonnet-5 | 21.1k | 453.8k | 94.9k | 14 | 3 min | 513b5f2e |
| 2026-09-28 22:23 | nightly | fable-5-1 | 78.3k | 14.61M | 210.9k | 2.7k | 37 min | 8fb0ee22 |
| 2026-09-28 22:31 | nightly, child a097c2f1 | sonnet-5-5 | 6.5k | 113.4k | 70.8k | 6 | 0 min | 8fb0ee22 |
| 2026-09-28 23:00 | interactive (Luke) | fable-5-1 | 72.0k | 21.34M | 148.8k | 1.5k | 88 min | 8fb0ee22 |
| 2026-09-28 23:34 | nightly, child ac1a446d | sonnet-5-5 | 352 | 191.7k | 73.0k | 8 | 0 min | 8fb0ee22 |
| 2026-09-29 00:32 | interactive (Luke) | fable-5-1 | 94.8k | 17.39M | 501.1k | 2.9k | 76 min | 5bed9dda |
| 2026-09-29 22:23 | nightly | opus-5-5 | 28.5k | 6.52M | 102.1k | 126 | 31 min | 47045771 |
| 2026-09-29 22:31 | nightly, child a2e04e04 | sonnet-5-5 | 8.4k | 205.8k | 163.3k | 6 | 1 min | 47045771 |
| 2026-09-29 22:33 | nightly, child a9cda104 | sonnet-5-5 | 9.5k | 117.9k | 74.6k | 6 | 1 min | 47045771 |
| 2026-09-30 09:47 | interactive (Luke) | opus-5-5 | 244.8k | 100.46M | 509.7k | 612 | 338 min | 47045771 |
| 2026-09-30 10:26 | nightly, child adcab215 | sonnet-5-5 | 429 | 181.0k | 66.5k | 8 | 0 min | 47045771 |
| 2026-09-30 10:49 | nightly, child a9385873 | sonnet-5-5 | 1.7k | 2.41M | 98.5k | 68 | 5 min | 47045771 |
| 2026-09-30 10:57 | interactive (Luke), child a1784631 | sonnet-5-5 | 145 | 217.9k | 37.5k | 8 | 0 min | 47045771 |
| 2026-09-30 11:25 | interactive (Luke), child a0dc3f59 | sonnet-5-5 | 1.7k | 1.72M | 105.2k | 48 | 6 min | 47045771 |
| 2026-09-30 15:53 | interactive (Luke) | opus-5-5 | 1.3k | 38.6k | 25.7k | 2 | 0 min | 9c2991ee |
| 2026-09-30 22:23 | nightly | opus-5-5 | 42.3k | 11.45M | 151.2k | 180 | 34 min | 171ec545 |
| 2026-09-30 22:40 | nightly, child aa02b0a0 | sonnet-5-5 | 9.1k | 118.4k | 76.1k | 6 | 1 min | 171ec545 |
| 2026-09-30 22:40 | nightly, child a433df43 | sonnet-5-5 | 2.8k | 345.9k | 61.4k | 10 | 0 min | 171ec545 |
| 2026-09-30 22:40 | nightly, child aa5f67d0 | sonnet-5-5 | 2.1k | 203.0k | 39.2k | 8 | 0 min | 171ec545 |
| 2026-09-30 22:41 | nightly, child a8664573 | sonnet-5-5 | 2.5k | 216.8k | 39.3k | 8 | 0 min | 171ec545 |
| 2026-10-01 01:37 | interactive (Luke) | opus-5-5 | 3.9k | 1.20M | 159.8k | 14 | 6 min | 171ec545 |
| 2026-10-01 22:23 | nightly | opus-5-5 | 44.6k | 10.71M | 130.7k | 180 | 43 min | 6f9b3ee7 |
| 2026-10-01 22:44 | nightly, child a9bf776d | sonnet-5-5 | 10.0k | 130.4k | 83.6k | 6 | 1 min | 6f9b3ee7 |
| 2026-10-01 22:44 | nightly, child a3da2f81 | sonnet-5-5 | 2.2k | 171.5k | 46.9k | 6 | 0 min | 6f9b3ee7 |
| 2026-10-01 22:44 | nightly, child a44f48aa | haiku-4-5-20251001 | 3.6k | 262.3k | 59.6k | 50 | 0 min | 6f9b3ee7 |
| 2026-10-01 22:45 | nightly, child ad8a6620 | sonnet-5-5 | 1.9k | 238.8k | 41.2k | 8 | 0 min | 6f9b3ee7 |
| 2026-10-01 23:30 | interactive (Luke) | opus-5-5 | 88.1k | 25.50M | 191.4k | 196 | 78 min | 6f9b3ee7 |
| 2026-10-02 22:23 | nightly | opus-5-5 | 32.1k | 9.14M | 127.7k | 156 | 37 min | f62cb659 |
| 2026-10-02 22:36 | nightly, child aedb0d06 | sonnet-5-5 | 9.2k | 126.7k | 82.0k | 6 | 1 min | f62cb659 |
| 2026-10-02 22:36 | nightly, child aea5318b | sonnet-5-5 | 1.9k | 161.5k | 46.2k | 6 | 0 min | f62cb659 |
| 2026-10-02 22:36 | nightly, child afc9cae3 | sonnet-5-5 | 2.2k | 156.2k | 41.3k | 6 | 0 min | f62cb659 |
| 2026-10-02 22:36 | nightly, child a2efe73e | sonnet-5-5 | 1.8k | 223.3k | 39.8k | 8 | 0 min | f62cb659 |
| 2026-10-03 10:21 | interactive (Luke) | opus-5-5 | 88.5k | 18.78M | 289.1k | 156 | 77 min | f62cb659 |
| 2026-10-03 22:23 | nightly | opus-5-5 | 40.4k | 11.31M | 145.9k | 172 | 33 min | 63453bea |
| 2026-10-03 22:37 | nightly, child a59b0353 | sonnet-5-5 | 9.7k | 124.1k | 79.9k | 6 | 1 min | 63453bea |
| 2026-10-03 22:38 | nightly, child a6ae2768 | sonnet-5-5 | 2.2k | 169.4k | 54.3k | 6 | 0 min | 63453bea |
| 2026-10-03 22:38 | nightly, child a4689c4c | sonnet-5-5 | 1.8k | 182.0k | 66.8k | 6 | 0 min | 63453bea |
| 2026-10-03 22:38 | nightly, child aa76ea8a | sonnet-5-5 | 2.1k | 218.2k | 38.2k | 8 | 0 min | 63453bea |
| 2026-10-03 23:38 | interactive (Luke) | opus-5-5 | 7.1k | 798.3k | 174.1k | 10 | 11 min | 63453bea |
| 2026-10-04 17:01 | weekly | opus-5-5 | 15.1k | 2.65M | 106.2k | 48 | 12 min | b2e6d592 |
| 2026-10-04 22:23 | nightly | opus-5-5 | 35.9k | 12.10M | 146.3k | 178 | 39 min | bddbc704 |
| 2026-10-04 22:37 | nightly, child aede3e7d | sonnet-5-5 | 8.1k | 124.3k | 78.6k | 6 | 1 min | bddbc704 |
| 2026-10-04 22:37 | nightly, child adba122c | sonnet-5-5 | 2.2k | 158.0k | 43.2k | 6 | 0 min | bddbc704 |
| 2026-10-04 22:37 | nightly, child afa42e50 | sonnet-5-5 | 2.1k | 171.3k | 56.2k | 6 | 0 min | bddbc704 |
| 2026-10-04 22:45 | nightly, child acd64c37 | sonnet-5-5 | 1.9k | 197.7k | 74.2k | 8 | 0 min | bddbc704 |
| 2026-10-05 09:05 | interactive (Luke) | opus-5-5 | 1.3k | 647.0k | 114.1k | 10 | 2 min | b2e6d592 |
| 2026-10-05 09:24 | interactive (Luke) | opus-5-5 | 5.4k | 1.59M | 154.6k | 18 | 1 min | bddbc704 |
| 2026-10-05 22:23 | nightly | opus-5-5 | 35.2k | 11.77M | 150.9k | 174 | 44 min | c6121fab |
| 2026-10-05 22:49 | nightly, child aed54385 | sonnet-5-5 | 7.8k | 122.6k | 76.5k | 6 | 0 min | c6121fab |
| 2026-10-05 22:49 | nightly, child a8208942 | sonnet-5-5 | 2.4k | 161.8k | 46.9k | 6 | 0 min | c6121fab |
| 2026-10-05 22:49 | nightly, child a8f9408e | sonnet-5-5 | 2.1k | 178.3k | 63.1k | 6 | 0 min | c6121fab |
| 2026-10-05 22:49 | nightly, child a98cfc95 | sonnet-5-5 | 2.4k | 228.5k | 43.8k | 8 | 0 min | c6121fab |
| 2026-10-06 17:43 | interactive (Luke) | opus-5-5 | 56.0k | 17.78M | 463.3k | 138 | 27 min | c6121fab |
| 2026-10-06 22:23 | nightly | opus-5-5 | 44.0k | 16.34M | 177.2k | 224 | 62 min | e91a3bbf |
| 2026-10-06 22:38 | nightly, child a1b21ed5 | sonnet-5-5 | 8.7k | 124.5k | 78.9k | 6 | 1 min | e91a3bbf |
| 2026-10-06 22:38 | nightly, child a4463024 | sonnet-5-5 | 2.3k | 224.7k | 40.8k | 8 | 0 min | e91a3bbf |
| 2026-10-06 22:41 | interactive (Luke) | opus-5-5 | 140.9k | 46.39M | 339.0k | 354 | 85 min | b7f7f126 |
| 2026-10-06 23:29 | interactive (Luke) | opus-5-5 | 8.7k | 939.1k | 206.1k | 10 | 11 min | e91a3bbf |
| 2026-10-07 00:44 | interactive (Luke) | opus-5-5 | 254.4k | 57.55M | 496.0k | 382 | 120 min | d8107278 |
| 2026-10-07 01:45 | interactive (Luke) | fable-5-1 | 338.4k | 46.50M | 2.07M | 2.6k | 130 min | 5e0288f2 |
| 2026-10-07 01:46 | interactive (Luke), child a0b6f3f9 | opus-5-5 | 7.1k | 613.9k | 86.5k | 20 | 1 min | 5e0288f2 |
| 2026-10-07 01:46 | interactive (Luke), child a289ae60 | opus-5-5 | 4.4k | 774.1k | 107.8k | 22 | 1 min | 5e0288f2 |
| 2026-10-07 01:46 | interactive (Luke), child ab964141 | opus-5-5 | 9.0k | 1.36M | 97.2k | 38 | 2 min | 5e0288f2 |
| 2026-10-07 02:05 | interactive (Luke), child a28044a3 | fable-5-1 | 57.9k | 623.0k | 348.1k | 226 | 14 min | 5e0288f2 |
| 2026-10-07 02:05 | interactive (Luke), child aaad971a | fable-5-1 | 19.2k | 682.7k | 178.0k | 194 | 9 min | 5e0288f2 |
| 2026-10-07 02:05 | interactive (Luke), child ade73eb0 | fable-5-1 | 18.0k | 385.0k | 139.8k | 162 | 7 min | 5e0288f2 |
| 2026-10-07 02:06 | interactive (Luke) | fable-5-1 | 339.9k | 78.40M | 1.36M | 3.8k | 155 min | 0c4f1de5 |
| 2026-10-07 02:06 | interactive (Luke), child a1905e76 | opus-5-5 | 11.9k | 3.33M | 155.7k | 60 | 8 min | 0c4f1de5 |
| 2026-10-07 02:06 | interactive (Luke), child a2800ea7 | opus-5-5 | 16.6k | 6.69M | 237.2k | 80 | 9 min | 0c4f1de5 |
| 2026-10-07 02:06 | interactive (Luke), child a362629c | opus-5-5 | 15.0k | 2.76M | 198.4k | 46 | 7 min | 0c4f1de5 |
| 2026-10-07 02:11 | interactive (Luke), child a6779608 | sonnet-5-5 | 1.7k | 906.9k | 164.1k | 18 | 7 min | d8107278 |
| 2026-10-07 02:11 | interactive (Luke), child a930cd38 | sonnet-5-5 | 2.1k | 2.11M | 209.5k | 32 | 8 min | d8107278 |
| 2026-10-07 02:11 | interactive (Luke), child aa6ec45c | sonnet-5-5 | 555 | 939.4k | 130.3k | 20 | 5 min | d8107278 |
| 2026-10-07 02:16 | interactive (Luke), child a3553afb | sonnet-5-5 | 14.1k | 1.41M | 336.1k | 26 | 8 min | d8107278 |
| 2026-10-07 18:25 | interactive (Luke) | fable-5-1 | 73.2k | 7.34M | 347.9k | 1.5k | 41 min | 5184af27 |
| 2026-10-07 19:41 | interactive (Luke) | fable-5-1 | 6.8k | 355.7k | 36.7k | 130 | 1 min | 37d8101f |
| 2026-10-07 22:23 | nightly | fable-5-1 | 103.3k | 24.25M | 288.3k | 3.2k | 45 min | 9fb93396 |
| 2026-10-07 22:38 | nightly, child a948a6fe | sonnet-5-5 | 9.3k | 204.3k | 79.7k | 8 | 1 min | 9fb93396 |
| 2026-10-07 22:38 | nightly, child a5943efe | sonnet-5-5 | 8.6k | 410.5k | 43.1k | 14 | 2 min | 9fb93396 |
| 2026-10-07 22:42 | nightly, child a7cd1b58 | sonnet-5-5 | 2.3k | 226.2k | 41.5k | 8 | 0 min | 9fb93396 |
| 2026-10-07 23:09 | interactive (Luke) | fable-5-1 | 52.0k | 13.43M | 115.3k | 1.0k | 42 min | 9fb93396 |
| 2026-10-07 23:42 | interactive (Luke) | opus-5-5 | 152.9k | 38.97M | 865.1k | 298 | 98 min | 0ef509ad |
| 2026-10-07 23:43 | interactive (Luke), child a99dc27d | opus-5-5 | 6.6k | 702.4k | 175.9k | 22 | 13 min | 0ef509ad |
| 2026-10-07 23:43 | interactive (Luke), child ab3c4163 | opus-5-5 | 631 | 2.56M | 279.6k | 54 | 23 min | 0ef509ad |
| 2026-10-07 23:43 | interactive (Luke), child afae578e | opus-5-5 | 10.6k | 2.06M | 192.1k | 58 | 14 min | 0ef509ad |
| 2026-10-08 13:50 | interactive (Luke) | opus-5-5 | 12.8k | 2.67M | 58.0k | 62 | 24 min | b950d71b |
| 2026-10-08 22:24 | nightly | opus-5-5 | 55.7k | 18.72M | 177.0k | 246 | 48 min | 315fdc5b |
| 2026-10-08 22:37 | nightly, child a8ca08af | sonnet-5-5 | 8.2k | 129.2k | 80.9k | 6 | 1 min | 315fdc5b |
| 2026-10-08 22:37 | nightly, child a67f03d3 | sonnet-5-5 | 2.8k | 205.4k | 79.2k | 8 | 0 min | 315fdc5b |
| 2026-10-08 22:37 | nightly, child ac59793a | sonnet-5-5 | 8.6k | 448.4k | 48.8k | 14 | 1 min | 315fdc5b |
| 2026-10-08 23:19 | interactive (Luke) | opus-5-5 | 64.7k | 25.39M | 420.1k | 188 | 85 min | 315fdc5b |
| 2026-10-08 23:43 | nightly, child a6ba8b84 | sonnet-5-5 | 5.2k | 238.7k | 119.5k | 8 | 0 min | 315fdc5b |
| 2026-10-09 06:54 | lichess-morning | opus-5-5 | 3.0k | 1.08M | 40.0k | 32 | 22 min | e58646d1 |
| 2026-10-09 08:27 | interactive (Luke) | opus-5-5 | 13.5k | 1.52M | 58.1k | 34 | 14 min | e58646d1 |
| 2026-10-09 20:25 | interactive (Luke), child aec81b92 | haiku-5-5 | 29 | 69.3k | 42.5k | 6 | 0 min | 0ef509ad |
| 2026-10-09 22:23 | nightly | opus-5-5 | 88.2k | 30.39M | 269.7k | 314 | 42 min | 7c92089e |
| 2026-10-09 22:34 | nightly, child a58b81f9 | sonnet-5-5 | 8.9k | 130.4k | 82.2k | 6 | 1 min | 7c92089e |
| 2026-10-09 22:34 | nightly, child a369bcef | sonnet-5-5 | 9.7k | 508.6k | 47.0k | 16 | 1 min | 7c92089e |
| 2026-10-09 22:45 | nightly, child ab41442e | sonnet-5-5 | 1.9k | 191.8k | 71.8k | 8 | 0 min | 7c92089e |
| 2026-10-10 06:54 | lichess-morning | opus-5-5 | 2.0k | 752.2k | 33.9k | 22 | 11 min | 97fd4a91 |
| 2026-10-10 22:23 | nightly | opus-5-5 | 91.0k | 35.88M | 532.8k | 364 | 53 min | a05a4c7f |
| 2026-10-10 22:34 | nightly, child a687ea68 | sonnet-5-5 | 8.7k | 131.2k | 83.0k | 6 | 1 min | a05a4c7f |
| 2026-10-10 22:35 | nightly, child aacb4e04 | sonnet-5-5 | 9.0k | 512.0k | 48.2k | 16 | 2 min | a05a4c7f |
| 2026-10-10 22:38 | nightly, child adeed6ea | sonnet-5-5 | 2.5k | 206.9k | 78.0k | 8 | 0 min | a05a4c7f |
| 2026-10-11 06:54 | lichess-morning | opus-5-5 | 2.1k | 915.6k | 36.0k | 26 | 21 min | 94080747 |
| 2026-10-11 17:00 | weekly | opus-5-5 | 18.6k | 5.56M | 149.0k | 76 | 4 min | 3a30e0fd |
| 2026-10-11 22:23 | nightly | opus-5-5 | 62.6k | 29.39M | 191.1k | 356 | 39 min | 959624e5 |
| 2026-10-11 22:34 | nightly, child a0e02c2c | sonnet-5-5 | 8.4k | 137.0k | 87.0k | 6 | 1 min | 959624e5 |
| 2026-10-11 22:35 | nightly, child abe22777 | sonnet-5-5 | 9.1k | 442.8k | 48.1k | 14 | 1 min | 959624e5 |
| 2026-10-11 22:35 | nightly, child aa9434ff | sonnet-5-5 | 2.4k | 234.6k | 43.7k | 8 | 0 min | 959624e5 |
| 2026-10-11 23:02 | interactive (Luke) | opus-5-5 | 8.6k | 3.94M | 215.7k | 34 | 20 min | 959624e5 |
| 2026-10-12 06:54 | lichess-morning | opus-5-5 | 3.1k | 1.25M | 41.4k | 36 | 36 min | caee1db3 |
| 2026-10-12 08:05 | inspector | opus-5-5 | 10.4k | 2.69M | 58.8k | 62 | 2 min | ed465e49 |
| 2026-10-12 11:31 | trials | opus-5-5 | 34.6k | 8.34M | 109.5k | 154 | 21 min | 221f19ac |
| 2026-10-12 15:36 | workshop | opus-5-5 | 17.4k | 2.97M | 129.4k | 66 | 13 min | 85b52cf9 |
| 2026-10-12 19:04 | smith | opus-5-5 | 14.9k | 4.07M | 72.3k | 88 | 3 min | 4c87d6af |
| 2026-10-12 22:23 | nightly | opus-5-5 | 584 | 288.4k | 56.8k | 8 | 14 min | 2862abff |
| 2026-10-12 22:54 | interactive (Luke) | opus-5-5 | 48.9k | 16.21M | 124.4k | 204 | 29 min | 2862abff |
| 2026-10-12 23:03 | interactive (Luke), child a66d337d | sonnet-5-5 | 9.1k | 131.2k | 82.2k | 6 | 1 min | 2862abff |
| 2026-10-12 23:03 | interactive (Luke), child aba8a3b0 | sonnet-5-5 | 2.1k | 241.1k | 46.9k | 8 | 0 min | 2862abff |
| 2026-10-12 23:04 | interactive (Luke), child a0960dee | sonnet-5-5 | 9.9k | 370.5k | 51.2k | 12 | 1 min | 2862abff |
| 2026-10-13 06:54 | lichess-morning | opus-5-5 | 2.4k | 789.5k | 40.2k | 22 | 17 min | 2ec7913f |
| 2026-10-13 08:05 | inspector | opus-5-5 | 12.5k | 3.18M | 65.0k | 70 | 2 min | ce6d4128 |
| 2026-10-13 11:31 | trials | opus-5-5 | 39.9k | 8.38M | 123.6k | 142 | 24 min | 32a9385b |
| 2026-10-13 15:36 | workshop | opus-5-5 | 18.6k | 3.18M | 96.6k | 62 | 13 min | 678819a9 |
| 2026-10-13 15:49 | interactive (Luke) | opus-5-5 | 33.4k | 11.48M | 82.9k | 122 | 56 min | 678819a9 |
| 2026-10-13 15:53 | interactive (Luke) | opus-5-5 | 13.2k | 3.23M | 142.6k | 38 | 22 min | 32a9385b |
| 2026-10-13 19:04 | smith | fable-5-1 | 18.7k | 2.27M | 192.3k | 644 | 16 min | 296dea3a |
| 2026-10-13 22:23 | nightly | fable-5-1 | 110.0k | 32.00M | 329.7k | 3.7k | 55 min | b4aaef5f |
| 2026-10-13 22:28 | nightly, child a1d4e721 | sonnet-5-5 | 12.1k | 418.8k | 86.2k | 14 | 1 min | b4aaef5f |
| 2026-10-13 22:29 | nightly, child ae84244c | sonnet-5-5 | 8.3k | 168.2k | 52.8k | 6 | 1 min | b4aaef5f |
| 2026-10-13 22:49 | nightly, child a4af9a47 | sonnet-5-5 | 2.6k | 283.6k | 79.9k | 10 | 0 min | b4aaef5f |
| 2026-10-13 23:28 | interactive (Luke) | fable-5-1 | 638 | 367.2k | 742 | 2 | 0 min | b4aaef5f |
| 2026-10-14 06:54 | lichess-morning | fable-5-1 | 2.2k | 807.9k | 39.8k | 322 | 20 min | 00d9ba46 |
| 2026-10-14 08:05 | inspector | fable-5-1 | 20.6k | 1.77M | 98.0k | 546 | 16 min | 55a02649 |
| 2026-10-14 11:31 | trials | fable-5-1 | 53.6k | 6.44M | 134.2k | 1.7k | 30 min | 568f7e7f |
| 2026-10-14 14:55 | interactive (Luke) | fable-5-1 | 62.2k | 7.65M | 242.0k | 936 | 55 min | 55a02649 |
| 2026-10-14 14:55 | interactive (Luke) | fable-5-1 | 97.2k | 19.46M | 529.0k | 1.8k | 98 min | 568f7e7f |
| 2026-10-14 15:03 | interactive (Luke) | fable-5-1 | 4.4k | 1.28M | 44.3k | 450 | 7 min | 00d9ba46 |
| 2026-10-14 15:36 | workshop | opus-5-5 | 22.3k | 5.52M | 91.2k | 104 | 10 min | ac8caf5f |
| 2026-10-14 19:04 | smith | opus-5-5 | 12.3k | 3.73M | 70.9k | 80 | 10 min | dac31271 |
| 2026-10-14 19:15 | interactive (Luke) | opus-5-5 | 4.2k | 1.05M | 167.5k | 20 | 21 min | dac31271 |
| 2026-10-14 20:42 | interactive (Luke) | opus-5-5 | 357.7k | 132.51M | 1.73M | 836 | 266 min | 285f8be3 |
| 2026-10-14 22:23 | nightly | opus-5-5 | 72.2k | 29.22M | 252.9k | 306 | 30 min | 78c0e184 |
| 2026-10-14 22:27 | nightly, child a7b13898 | sonnet-5-5 | 9.5k | 133.6k | 84.5k | 6 | 1 min | 78c0e184 |
| 2026-10-14 22:28 | nightly, child a961d62a | sonnet-5-5 | 8.7k | 445.6k | 49.2k | 14 | 1 min | 78c0e184 |
| 2026-10-14 22:28 | nightly, child a2dbe24f | sonnet-5-5 | 3.8k | 234.4k | 114.8k | 6 | 0 min | 78c0e184 |
| 2026-10-14 22:37 | nightly, child ad1715bb | sonnet-5-5 | 2.7k | 211.6k | 81.2k | 8 | 0 min | 78c0e184 |
| 2026-10-15 05:39 | interactive (Luke), child a1732973 | sonnet-5-5 | 161 | 598.0k | 127.9k | 14 | 1 min | 285f8be3 |
| 2026-10-15 05:39 | interactive (Luke), child a2f2e707 | sonnet-5-5 | 1.2k | 611.0k | 106.6k | 16 | 0 min | 285f8be3 |
| 2026-10-15 05:39 | interactive (Luke), child a7b6e0be | sonnet-5-5 | 151 | 435.6k | 85.7k | 14 | 0 min | 285f8be3 |
| 2026-10-15 05:39 | interactive (Luke), child a894c49c | sonnet-5-5 | 149 | 316.3k | 104.0k | 10 | 0 min | 285f8be3 |
| 2026-10-15 05:39 | interactive (Luke), child a8cb8398 | sonnet-5-5 | 137 | 218.6k | 102.2k | 8 | 0 min | 285f8be3 |
| 2026-10-15 05:39 | interactive (Luke), child a93d4761 | haiku-5-5 | 820 | 408.0k | 158.0k | 10 | 0 min | 285f8be3 |
| 2026-10-15 05:39 | interactive (Luke), child ae746ab7 | sonnet-5-5 | 105 | 506.7k | 112.1k | 14 | 0 min | 285f8be3 |
| 2026-10-15 05:39 | interactive (Luke), child af77ecfe | sonnet-5-5 | 1.1k | 292.6k | 109.7k | 10 | 0 min | 285f8be3 |
| 2026-10-15 05:40 | interactive (Luke), child a42d70fb | sonnet-5-5 | 76 | 474.9k | 132.1k | 10 | 0 min | 285f8be3 |
| 2026-10-15 05:40 | interactive (Luke), child a4ae55e9 | haiku-5-5 | 2.4k | 289.4k | 120.1k | 8 | 1 min | 285f8be3 |
| 2026-10-15 05:40 | interactive (Luke), child a53ba304 | sonnet-5-5 | 1.0k | 658.3k | 147.6k | 12 | 0 min | 285f8be3 |
| 2026-10-15 05:40 | interactive (Luke), child a5d11513 | sonnet-5-5 | 727 | 468.0k | 76.5k | 12 | 0 min | 285f8be3 |
| 2026-10-15 05:40 | interactive (Luke), child a8e59442 | sonnet-5-5 | 1.9k | 1.26M | 154.0k | 22 | 1 min | 285f8be3 |
| 2026-10-15 05:40 | interactive (Luke), child ac06e34a | sonnet-5-5 | 159 | 816.8k | 142.2k | 14 | 1 min | 285f8be3 |
| 2026-10-15 05:40 | interactive (Luke), child aee39ef3 | sonnet-5-5 | 1.3k | 769.7k | 110.6k | 16 | 1 min | 285f8be3 |
| 2026-10-15 05:40 | interactive (Luke), child aef59c7f | sonnet-5-5 | 137 | 629.7k | 134.9k | 12 | 0 min | 285f8be3 |
| 2026-10-15 06:34 | interactive (Luke), child a8cd53a8 | sonnet-5-5 | 2.3k | 2.55M | 267.0k | 30 | 2 min | 285f8be3 |
| 2026-10-15 06:34 | interactive (Luke), child ac6fc219 | sonnet-5-5 | 1.6k | 372.7k | 118.0k | 10 | 1 min | 285f8be3 |
| 2026-10-15 06:54 | lichess-morning | opus-5-5 | 2.0k | 711.7k | 38.1k | 20 | 0 min | bfe716d2 |
| 2026-10-15 08:05 | inspector | opus-5-5 | 14.3k | 3.63M | 110.5k | 68 | 3 min | 294c0c02 |
| 2026-10-15 11:31 | trials | opus-5-5 | 20.8k | 5.72M | 94.3k | 108 | 16 min | 9921c9df |
| 2026-10-15 15:36 | workshop | opus-5-5 | 12.8k | 2.78M | 77.9k | 56 | 2 min | ae511c1b |
| 2026-10-15 21:11 | smith | sonnet-5-5 | 7.0k | 2.16M | 120.8k | 46 | 13 min | 7e605414 |
| 2026-10-15 22:23 | nightly | sonnet-5-5 | 20.2k | 9.04M | 131.9k | 130 | 12 min | 8e7526bc |
| 2026-10-15 22:26 | nightly, child a34daba9 | sonnet-5-5 | 7.4k | 135.5k | 84.0k | 6 | 0 min | 8e7526bc |
| 2026-10-15 22:27 | nightly, child aa3e9c92 | sonnet-5-5 | 3.6k | 336.3k | 95.0k | 8 | 0 min | 8e7526bc |
| 2026-10-15 22:27 | nightly, child ad75b266 | sonnet-5-5 | 1.7k | 240.1k | 45.8k | 8 | 0 min | 8e7526bc |
| 2026-10-15 22:27 | nightly, child a38062c4 | sonnet-5-5 | 8.1k | 508.6k | 47.9k | 16 | 1 min | 8e7526bc |
| 2026-10-16 06:54 | lichess-morning | sonnet-5-5 | 1.2k | 637.5k | 37.6k | 18 | 3 min | 40133edc |
| 2026-10-16 08:05 | inspector | sonnet-5-5 | 7.0k | 1.91M | 57.2k | 46 | 6 min | 4c4573bb |
| 2026-10-16 11:31 | trials | sonnet-5-5 | 16.6k | 3.34M | 72.9k | 74 | 4 min | e9a30298 |
| 2026-10-16 15:36 | workshop | sonnet-5-5 | 12.7k | 2.55M | 72.0k | 54 | 3 min | 8712b283 |
| 2026-10-16 22:23 | nightly | opus-5-5 | 56.5k | 23.46M | 230.8k | 266 | 18 min | d5fc316b |
| 2026-10-16 22:26 | nightly, child ab92fe47 | sonnet-5-5 | 8.7k | 405.2k | 81.9k | 14 | 2 min | d5fc316b |
| 2026-10-16 22:27 | nightly, child a9a9c397 | sonnet-5-5 | 8.1k | 166.7k | 50.8k | 6 | 0 min | d5fc316b |
| 2026-10-16 22:32 | nightly, child a0828231 | sonnet-5-5 | 2.2k | 219.1k | 82.7k | 8 | 0 min | d5fc316b |
| 2026-10-17 06:54 | lichess-morning | opus-5-5 | 1.7k | 557.7k | 37.0k | 16 | 0 min | b7aca686 |
| 2026-10-17 08:06 | inspector | opus-5-5 | 8.9k | 2.23M | 64.1k | 52 | 3 min | 98dba531 |
| 2026-10-17 11:31 | trials | opus-5-5 | 19.1k | 4.07M | 76.4k | 88 | 7 min | cc91fc0e |
| 2026-10-17 15:36 | workshop | opus-5-5 | 16.8k | 4.21M | 84.3k | 82 | 3 min | c39c026c |
| 2026-10-17 22:23 | nightly | opus-5-5 | 38.2k | 12.10M | 294.5k | 168 | 31 min | 9fb02aa5 |
| 2026-10-17 22:31 | nightly, child aa695ace | sonnet-5-5 | 9.6k | 134.8k | 85.3k | 6 | 1 min | 9fb02aa5 |
| 2026-10-17 22:32 | nightly, child aa94b3ac | sonnet-5-5 | 8.7k | 376.8k | 51.9k | 12 | 1 min | 9fb02aa5 |
| 2026-10-17 22:32 | nightly, child aaf3ce01 | sonnet-5-5 | 1.9k | 232.0k | 40.9k | 8 | 0 min | 9fb02aa5 |
| 2026-10-18 06:54 | lichess-morning | opus-5-5 | 1.7k | 565.2k | 38.5k | 16 | 1 min | 9fa6428e |
| 2026-10-18 08:06 | inspector | opus-5-5 | 10.8k | 2.92M | 74.2k | 62 | 5 min | 75f1c803 |
| 2026-10-18 11:31 | trials | opus-5-5 | 34.7k | 8.36M | 138.7k | 132 | 9 min | fac7da8c |
| 2026-10-18 15:36 | workshop | opus-5-5 | 20.1k | 3.58M | 82.7k | 70 | 5 min | f095de29 |
| 2026-10-18 17:00 | weekly | opus-5-5 | 16.7k | 5.10M | 135.1k | 74 | 4 min | 74f2f0a7 |
| 2026-10-19 00:10 | interactive (Luke) | opus-5-5 | 4.5k | 515.4k | 43.9k | 14 | 6 min | 64be3c9a |
| 2026-10-19 00:17 | interactive (Luke) | opus-5-5 | 40.5k | 6.73M | 176.2k | 116 | 62 min | 3e5364b9 |
| 2026-10-19 00:28 | interactive (Luke) | opus-5-5 | 20.6k | 1.90M | 95.6k | 36 | 30 min | cd365d06 |
| 2026-10-19 00:42 | interactive (Luke), child a8eb9584 | fable-5-1 | 309 | 5.27M | 224.0k | 966 | 19 min | cd365d06 |
| 2026-10-19 02:27 | nightly | opus-5-5 | 44.0k | 14.90M | 186.7k | 186 | 31 min | aec3b7a3 |
| 2026-10-19 02:34 | nightly, child a4ed95cd | sonnet-5-5 | 8.8k | 338.7k | 79.6k | 12 | 1 min | aec3b7a3 |
| 2026-10-19 02:36 | nightly, child a4784129 | sonnet-5-5 | 7.7k | 168.1k | 51.7k | 6 | 0 min | aec3b7a3 |
| 2026-10-19 03:02 | nightly, child a54835d5 | sonnet-5-5 | 1.9k | 208.1k | 76.1k | 8 | 0 min | aec3b7a3 |
| 2026-10-19 06:54 | lichess-morning | opus-5-5 | 2.5k | 971.8k | 43.3k | 26 | 10 min | f431b623 |
| 2026-10-19 08:06 | inspector | opus-5-5 | 9.1k | 1.67M | 66.4k | 38 | 3 min | 88a6ae3c |
| 2026-10-19 18:01 | trials | opus-5-5 | 27.0k | 12.51M | 117.0k | 196 | 12 min | d47fbcef |
| 2026-10-19 18:12 | workshop | opus-5-5 | 19.0k | 4.05M | 85.9k | 74 | 4 min | f56b8d71 |
| 2026-10-19 22:23 | nightly | opus-5-5 | 47.2k | 16.40M | 180.1k | 212 | 23 min | 1f9c03db |
| 2026-10-19 22:31 | nightly, child a3ce5d61 | sonnet-5-5 | 11.6k | 432.0k | 89.7k | 14 | 1 min | 1f9c03db |
| 2026-10-19 22:32 | nightly, child a0e72996 | sonnet-5-5 | 4.0k | 348.0k | 68.7k | 10 | 0 min | 1f9c03db |
| 2026-10-19 22:32 | nightly, child a28a6215 | sonnet-5-5 | 8.8k | 169.9k | 54.5k | 6 | 1 min | 1f9c03db |
| 2026-10-19 22:34 | nightly, child a416d6f2 | sonnet-5-5 | 2.3k | 217.4k | 81.6k | 8 | 0 min | 1f9c03db |
| 2026-10-20 06:54 | lichess-morning | opus-5-5 | 1.9k | 787.1k | 37.4k | 22 | 16 min | 04c10e56 |
| 2026-10-20 08:06 | inspector | opus-5-5 | 9.7k | 2.65M | 60.1k | 60 | 5 min | 9825fd27 |
| 2026-10-20 11:31 | trials | opus-5-5 | 21.6k | 4.37M | 85.5k | 90 | 9 min | 36b78f8f |
| 2026-10-20 15:36 | workshop | opus-5-5 | 21.1k | 4.03M | 96.3k | 74 | 5 min | 96ffe25a |
| 2026-10-20 15:37 | workshop, child a44008d1 | sonnet-5-5 | 10.9k | 458.8k | 77.7k | 16 | 2 min | 96ffe25a |
| 2026-10-20 22:23 | nightly | opus-5-5 | 54.1k | 19.07M | 193.8k | 250 | 24 min | 7958ee49 |
| 2026-10-20 22:31 | nightly, child a25d8ff9 | sonnet-5-5 | 8.0k | 134.1k | 82.9k | 6 | 1 min | 7958ee49 |
| 2026-10-20 22:31 | nightly, child aef2c3c6 | sonnet-5-5 | 2.0k | 259.5k | 54.2k | 8 | 0 min | 7958ee49 |
| 2026-10-20 22:31 | nightly, child a8e27642 | sonnet-5-5 | 9.3k | 450.8k | 51.4k | 14 | 1 min | 7958ee49 |
| 2026-10-20 22:34 | nightly, child abc98915 | sonnet-5-5 | 1.7k | 235.0k | 42.0k | 8 | 0 min | 7958ee49 |
| 2026-10-20 23:38 | smith | opus-5-5 | 8.7k | 2.28M | 58.4k | 52 | 2 min | 20b48e5f |
| 2026-10-21 06:54 | lichess-morning | opus-5-5 | 2.1k | 830.5k | 39.1k | 22 | 17 min | 8d2e8fd7 |
| 2026-10-21 08:05 | inspector | opus-5-5 | 9.3k | 2.02M | 71.1k | 42 | 2 min | d2ecbc3d |
| 2026-10-21 11:31 | trials | opus-5-5 | 8.2k | 2.56M | 107.7k | 58 | 12 min | 6eaca375 |
| 2026-10-21 15:36 | workshop | opus-5-5 | 21.9k | 5.18M | 94.9k | 96 | 5 min | f8742f2e |
| 2026-10-21 18:40 | interactive (Luke) | fable-5-1 | 93.2k | 4.08M | 229.6k | 642 | 21 min | fb2ba978 |
| 2026-10-21 19:04 | smith | fable-5-1 | 25.4k | 2.77M | 98.6k | 738 | 7 min | 6a61a56d |
| 2026-10-22 06:54 | lichess-morning | fable-5-1 | 3.9k | 860.0k | 43.4k | 322 | 18 min | 2f457931 |
| 2026-10-22 08:06 | inspector | fable-5-1 | 25.9k | 1.87M | 129.4k | 450 | 7 min | ae3fc86d |
| 2026-10-22 11:31 | trials | fable-5-1 | 45.6k | 6.80M | 133.9k | 1.6k | 13 min | fa5aa4a3 |
| 2026-10-22 15:36 | workshop | opus-5-5 | 20.5k | 4.55M | 86.3k | 84 | 5 min | 9f8d01cd |
| 2026-10-22 19:04 | smith | opus-5-5 | 13.8k | 4.30M | 76.5k | 84 | 3 min | bb4e94e5 |
| 2026-10-22 22:23 | nightly | opus-5-5 | 66.0k | 22.77M | 226.7k | 262 | 36 min | 361172cb |
| 2026-10-22 22:28 | nightly, child a6da71d9 | sonnet-5-5 | 9.6k | 602.7k | 89.9k | 18 | 2 min | 361172cb |
| 2026-10-22 22:28 | nightly, child afea33db | sonnet-5-5 | 3.8k | 386.9k | 68.0k | 10 | 0 min | 361172cb |
| 2026-10-22 22:29 | nightly, child ad58c5d8 | sonnet-5-5 | 8.3k | 177.7k | 51.4k | 6 | 1 min | 361172cb |
| 2026-10-22 22:39 | nightly, child af54b9ec | sonnet-5-5 | 1.7k | 213.5k | 78.5k | 8 | 0 min | 361172cb |
| 2026-10-23 06:54 | lichess-morning | opus-5-5 | 3.2k | 935.0k | 41.8k | 24 | 15 min | b98670e1 |
| 2026-10-23 08:06 | inspector | opus-5-5 | 11.0k | 2.49M | 70.1k | 50 | 3 min | eada42e9 |
| 2026-10-23 11:31 | trials | opus-5-5 | 26.7k | 5.96M | 93.7k | 110 | 6 min | 18927434 |
| 2026-10-23 15:36 | workshop | opus-5-5 | 20.2k | 3.48M | 81.2k | 64 | 3 min | 2de9c599 |
| 2026-10-23 19:04 | smith | opus-5-5 | 13.4k | 3.51M | 70.9k | 72 | 2 min | 1cdfef67 |
| 2026-10-23 22:23 | nightly | fable-5-1 | 87.5k | 17.97M | 282.8k | 2.3k | 29 min | 17edb0f9 |
| 2026-10-23 22:32 | nightly, child a10fdc83 | sonnet-5-5 | 9.1k | 142.3k | 88.4k | 6 | 1 min | 17edb0f9 |
| 2026-10-23 22:33 | nightly, child a9699378 | sonnet-5-5 | 7.8k | 2.64M | 168.6k | 38 | 1 min | 17edb0f9 |
| 2026-10-23 22:33 | nightly, child a6a66d45 | sonnet-5-5 | 5.2k | 1.09M | 124.2k | 20 | 0 min | 17edb0f9 |
| 2026-10-23 22:35 | nightly, child a887c877 | sonnet-5-5 | 1.6k | 248.9k | 41.8k | 8 | 0 min | 17edb0f9 |
| 2026-10-24 06:54 | lichess-morning | fable-5-1 | 3.6k | 963.5k | 44.7k | 354 | 16 min | 874c5e80 |
| 2026-10-24 08:06 | inspector | fable-5-1 | 15.3k | 1.75M | 84.1k | 482 | 3 min | 470eee31 |
| 2026-10-24 11:31 | trials | fable-5-1 | 44.8k | 5.20M | 132.3k | 1.4k | 11 min | 223aabc3 |
| 2026-10-24 15:36 | workshop | fable-5-1 | 28.9k | 3.22M | 123.3k | 708 | 6 min | ac00bad4 |
| 2026-10-24 15:37 | workshop, child a7b7828a | sonnet-5-5 | 2.0k | 191.9k | 67.9k | 8 | 0 min | ac00bad4 |
| 2026-10-24 19:05 | smith | fable-5-1 | 44.0k | 4.04M | 279.1k | 838 | 19 min | 145be128 |
| 2026-10-24 22:23 | nightly | fable-5-1 | 87.8k | 16.05M | 295.2k | 1.9k | 24 min | 6d39858a |
| 2026-10-24 22:31 | nightly, child a23d2566 | sonnet-5-5 | 9.0k | 141.0k | 87.2k | 6 | 1 min | 6d39858a |
| 2026-10-24 22:31 | nightly, child a7754260 | sonnet-5-5 | 4.5k | 1.35M | 186.8k | 22 | 0 min | 6d39858a |
| 2026-10-24 22:31 | nightly, child ac9a651e | sonnet-5-5 | 4.9k | 823.4k | 119.8k | 16 | 0 min | 6d39858a |
| 2026-10-24 22:34 | nightly, child a566e895 | sonnet-5-5 | 2.0k | 242.8k | 39.8k | 8 | 0 min | 6d39858a |
| 2026-10-25 07:54 | lichess-morning | opus-5-5 | 2.8k | 848.9k | 39.9k | 22 | 13 min | 86f2b4bb |
| 2026-10-25 09:06 | inspector | opus-5-5 | 22.4k | 2.70M | 91.5k | 50 | 4 min | 5a26b172 |
| 2026-10-25 12:31 | trials | opus-5-5 | 18.5k | 4.21M | 76.5k | 86 | 4 min | 3f911d65 |
| 2026-10-25 16:36 | workshop | opus-5-5 | 23.4k | 5.06M | 100.2k | 90 | 5 min | 0c5cb4b9 |
| 2026-10-25 18:01 | weekly | opus-5-5 | 14.3k | 3.14M | 98.6k | 54 | 2 min | 4420c6c2 |
| 2026-10-25 20:05 | smith | opus-5-5 | 12.8k | 3.12M | 71.1k | 66 | 4 min | 1f04feb3 |
| 2026-10-25 23:24 | nightly | opus-5-5 | 52.2k | 17.78M | 182.7k | 222 | 23 min | 7a56da4e |
| 2026-10-25 23:30 | nightly, child a6b874fe | sonnet-5-5 | 8.8k | 137.9k | 85.3k | 6 | 1 min | 7a56da4e |
| 2026-10-25 23:31 | nightly, child ad11c040 | sonnet-5-5 | 3.5k | 377.7k | 71.6k | 10 | 0 min | 7a56da4e |
| 2026-10-26 07:55 | lichess-morning | opus-5-5 | 3.3k | 993.5k | 39.7k | 26 | 16 min | b7f83ab4 |
| 2026-10-26 09:06 | inspector | opus-5-5 | 10.3k | 2.13M | 66.4k | 44 | 3 min | 0e6ac93b |
| 2026-10-26 12:31 | trials | opus-5-5 | 17.2k | 3.69M | 80.7k | 76 | 8 min | 09b6e569 |
| 2026-10-26 16:36 | workshop | opus-5-5 | 20.3k | 2.85M | 80.6k | 54 | 4 min | f4409220 |
| 2026-10-26 20:05 | smith | opus-5-5 | 18.2k | 3.95M | 80.5k | 78 | 3 min | 0ca06549 |
| 2026-10-26 23:24 | nightly | opus-5-5 | 48.4k | 17.42M | 173.1k | 236 | 16 min | 2876333e |
| 2026-10-26 23:29 | nightly, child a2fa10e6 | sonnet-5-5 | 8.6k | 135.1k | 82.2k | 6 | 1 min | 2876333e |
| 2026-10-26 23:29 | nightly, child a7c24dd5 | sonnet-5-5 | 4.8k | 654.1k | 73.8k | 16 | 0 min | 2876333e |
| 2026-10-26 23:29 | nightly, child aa61aa65 | sonnet-5-5 | 2.3k | 250.5k | 55.4k | 8 | 0 min | 2876333e |
| 2026-10-26 23:35 | nightly, child ac47ea77 | sonnet-5-5 | 1.6k | 207.0k | 75.8k | 8 | 0 min | 2876333e |
| 2026-10-27 07:55 | lichess-morning | opus-5-5 | 2.3k | 669.9k | 36.9k | 18 | 0 min | 9b6f0441 |
| 2026-10-27 09:06 | inspector | opus-5-5 | 8.5k | 2.36M | 67.9k | 50 | 1 min | cd71786e |
| 2026-10-27 12:32 | trials | opus-5-5 | 26.2k | 5.25M | 99.2k | 96 | 10 min | 236ff56c |
| 2026-10-27 16:36 | workshop | opus-5-5 | 21.2k | 3.39M | 86.3k | 62 | 4 min | 7729b1e0 |
| 2026-10-27 20:04 | smith | opus-5-5 | 6.6k | 1.83M | 66.2k | 40 | 1 min | 055ce9a2 |
| 2026-10-27 23:23 | nightly | opus-5-5 | 54.1k | 22.48M | 203.1k | 270 | 21 min | 3dcd02d6 |
| 2026-10-27 23:32 | nightly, child a611d6b1 | sonnet-5-5 | 6.6k | 136.6k | 81.6k | 6 | 0 min | 3dcd02d6 |
| 2026-10-27 23:32 | nightly, child a60c5631 | sonnet-5-5 | 5.7k | 715.5k | 91.8k | 16 | 0 min | 3dcd02d6 |
| 2026-10-27 23:32 | nightly, child a0c1212a | haiku-5-5 | 13.5k | 761.8k | 156.2k | 14 | 1 min | 3dcd02d6 |
| 2026-10-27 23:32 | nightly, child abd9d9b1 | sonnet-5-5 | 1.5k | 245.3k | 40.5k | 8 | 0 min | 3dcd02d6 |
| 2026-10-28 07:54 | lichess-morning | opus-5-5 | 3.0k | 998.4k | 39.9k | 26 | 5 min | 97f544e8 |
| 2026-10-28 09:05 | inspector | opus-5-5 | 8.7k | 1.66M | 66.7k | 36 | 1 min | be2f8e1f |
| 2026-10-28 12:31 | trials | opus-5-5 | 35.0k | 7.92M | 122.6k | 134 | 9 min | 0e00f1db |
| 2026-10-28 16:36 | workshop | opus-5-5 | 28.6k | 3.60M | 101.4k | 60 | 4 min | 08dcefb4 |
| 2026-10-28 16:37 | workshop, child ad6f77b5 | sonnet-5-5 | 4.9k | 327.1k | 72.0k | 12 | 0 min | 08dcefb4 |
| 2026-10-28 20:05 | smith | opus-5-5 | 11.8k | 3.14M | 71.9k | 64 | 2 min | 60f41563 |
| 2026-10-28 23:23 | nightly | opus-5-5 | 58.2k | 24.36M | 214.7k | 272 | 19 min | d7d92646 |
| 2026-10-28 23:31 | nightly, child a39391a9 | sonnet-5-5 | 7.7k | 139.1k | 84.7k | 6 | 1 min | d7d92646 |
| 2026-10-28 23:32 | nightly, child ab7e4e07 | sonnet-5-5 | 4.6k | 563.9k | 82.2k | 14 | 0 min | d7d92646 |
| 2026-10-28 23:32 | nightly, child a1e20ecb | sonnet-5-5 | 4.1k | 492.9k | 113.5k | 10 | 0 min | d7d92646 |
| 2026-10-28 23:35 | nightly, child a92dbcee | sonnet-5-5 | 1.4k | 245.5k | 40.0k | 8 | 0 min | d7d92646 |
| 2026-10-29 07:54 | lichess-morning | opus-5-5 | 3.0k | 1.01M | 40.2k | 26 | 11 min | 29dd3dcd |
| 2026-10-29 09:06 | inspector | opus-5-5 | 12.7k | 3.12M | 85.1k | 58 | 3 min | 7a7fae5c |
| 2026-10-29 12:31 | trials | opus-5-5 | 36.6k | 8.37M | 105.4k | 144 | 8 min | 4c3e28df |
| 2026-10-29 16:36 | workshop | opus-5-5 | 21.2k | 4.52M | 85.9k | 82 | 4 min | a4a7c293 |
| 2026-10-29 20:04 | smith | fable-5-1 | 34.4k | 2.98M | 122.8k | 706 | 9 min | 5d645d56 |
| 2026-10-29 23:23 | nightly | fable-5-1 | 54.3k | 12.97M | 244.7k | 1.7k | 20 min | f025e340 |
| 2026-10-29 23:31 | nightly, child a55d8b6f | sonnet-5-5 | 10.6k | 1.35M | 264.4k | 16 | 1 min | f025e340 |
| 2026-10-29 23:32 | nightly, child a73ab6a4 | sonnet-5-5 | 10.1k | 1.53M | 205.4k | 18 | 1 min | f025e340 |
| 2026-10-29 23:32 | nightly, child aafc3b64 | sonnet-5-5 | 7.6k | 173.8k | 46.6k | 6 | 0 min | f025e340 |
| 2026-10-29 23:34 | nightly, child a0524836 | sonnet-5-5 | 1.5k | 245.1k | 39.9k | 8 | 0 min | f025e340 |
| 2026-10-30 07:54 | lichess-morning | fable-5-1 | 3.5k | 953.4k | 44.1k | 354 | 6 min | af268bc3 |
| 2026-10-30 09:06 | inspector | fable-5-1 | 22.7k | 1.61M | 98.0k | 450 | 5 min | fde40b6c |
| 2026-10-30 12:31 | trials | fable-5-1 | 40.4k | 7.38M | 118.2k | 1.9k | 10 min | 5168bb4d |
| 2026-10-30 16:36 | workshop | fable-5-1 | 25.7k | 2.40M | 104.5k | 610 | 5 min | eafc214f |
| 2026-10-30 17:42 | interactive (Luke) | fable-5-1 | 183.0k | 10.54M | 499.1k | 744 | 42 min | 148472f5 |
| 2026-10-30 18:02 | interactive (Luke), child a2b29368 | sonnet-5-5 | 53.6k | 1.88M | 154.9k | 36 | 6 min | 148472f5 |
| 2026-10-30 18:02 | interactive (Luke), child a635ce6a | sonnet-5-5 | 52.4k | 1.81M | 150.3k | 36 | 5 min | 148472f5 |
| 2026-10-30 18:02 | interactive (Luke), child ae5f711c | sonnet-5-5 | 52.5k | 1.81M | 149.5k | 36 | 5 min | 148472f5 |
| 2026-10-30 20:05 | smith | fable-5-1 | 24.2k | 2.77M | 109.8k | 674 | 5 min | 6e93e6f0 |
| 2026-10-30 23:23 | nightly | fable-5-1 | 101.3k | 29.81M | 314.8k | 3.3k | 31 min | d203e717 |
| 2026-10-30 23:32 | nightly, child adfdd0af | sonnet-5-5 | 7.9k | 140.9k | 85.7k | 6 | 1 min | d203e717 |
| 2026-10-30 23:32 | nightly, child ab8698f0 | sonnet-5-5 | 4.1k | 663.0k | 74.1k | 16 | 0 min | d203e717 |
| 2026-10-30 23:32 | nightly, child a674d738 | sonnet-5-5 | 8.8k | 2.07M | 273.7k | 20 | 1 min | d203e717 |
| 2026-10-30 23:33 | nightly, child acb1ff7e | sonnet-5-5 | 1.5k | 249.3k | 41.4k | 8 | 0 min | d203e717 |
| 2026-10-31 07:54 | lichess-morning | fable-5-1 | 4.4k | 702.1k | 43.0k | 258 | 1 min | 3d88b441 |
| 2026-10-31 09:06 | inspector | fable-5-1 | 98.0k | 7.19M | 238.8k | 1.1k | 16 min | 16492934 |
| 2026-10-31 10:44 | interactive (Luke) | fable-5-1 | 47.4k | 3.47M | 112.9k | 746 | 28 min | b112c5dd |
| 2026-10-31 11:12 | interactive (Luke) | fable-5-1 | 30.4k | 4.27M | 242.7k | 938 | 29 min | add2879e |
| 2026-10-31 12:31 | trials | fable-5-1 | 34.1k | 5.87M | 124.4k | 1.4k | 9 min | c1d35582 |
| 2026-10-31 16:36 | workshop | fable-5-1 | 24.7k | 2.34M | 125.5k | 546 | 5 min | 447ce460 |
| 2026-10-31 20:05 | smith | fable-5-1 | 17.8k | 1.54M | 94.1k | 418 | 5 min | 443dd599 |
| 2026-10-31 23:23 | nightly | fable-5-1 | 112.8k | 31.22M | 355.4k | 3.4k | 42 min | 6926eb10 |
| 2026-10-31 23:30 | nightly, child adedacd5 | sonnet-5-5 | 8.1k | 141.9k | 86.9k | 6 | 1 min | 6926eb10 |
| 2026-10-31 23:38 | nightly, child ab3a01b0 | sonnet-5-5 | 1.6k | 205.9k | 74.3k | 8 | 0 min | 6926eb10 |
| 2026-11-01 07:54 | lichess-morning | fable-5-1 | 3.0k | 787.2k | 42.0k | 290 | 2 min | eeff25cf |
| 2026-11-01 09:06 | inspector | fable-5-1 | 24.5k | 2.29M | 115.9k | 578 | 7 min | 8e236588 |
| 2026-11-01 12:31 | trials | fable-5-1 | 58.0k | 9.00M | 150.9k | 2.0k | 21 min | 6a4e1d63 |
| 2026-11-01 16:36 | workshop | fable-5-1 | 346 | 43.6k | 35.4k | 2 | 0 min | 73d64e0c |
| 2026-11-01 20:05 | smith | sonnet-5-5 | 3.0k | 1.28M | 41.7k | 32 | 0 min | 82153f94 |
| 2026-11-01 23:23 | nightly | opus-5-5 | 63.0k | 24.01M | 225.8k | 274 | 32 min | ae7bfee8 |
| 2026-11-01 23:32 | nightly, child a39fbe40 | sonnet-5-5 | 8.1k | 140.4k | 85.3k | 6 | 0 min | ae7bfee8 |
| 2026-11-01 23:36 | nightly, child a8927d4c | sonnet-5-5 | 1.9k | 243.5k | 39.4k | 8 | 0 min | ae7bfee8 |
| 2026-11-02 07:54 | lichess-morning | opus-5-5 | 2.0k | 767.0k | 38.8k | 20 | 1 min | 73636505 |
| 2026-11-02 09:06 | inspector | opus-5-5 | 9.0k | 2.37M | 67.2k | 50 | 2 min | 21360e96 |
| 2026-11-02 12:31 | trials | opus-5-5 | 60.8k | 12.17M | 160.5k | 172 | 11 min | 29c7cc2d |
| 2026-11-02 16:36 | workshop | opus-5-5 | 19.1k | 4.50M | 98.0k | 80 | 4 min | 399b6084 |
| 2026-11-02 20:05 | smith | opus-5-5 | 11.6k | 3.47M | 77.8k | 68 | 4 min | 14a55bba |
| 2026-11-02 23:23 | nightly | opus-5-5 | 66.0k | 30.16M | 236.9k | 326 | 22 min | 7ff8ac23 |
| 2026-11-02 23:29 | nightly, child a32a9706 | sonnet-5, sonnet-5-5 | 13.3k | 284.4k | 240.9k | 12 | 2 min | 7ff8ac23 |
| 2026-11-02 23:30 | nightly, child a3d97858 | sonnet-5-5 | 1.7k | 271.9k | 50.0k | 8 | 0 min | 7ff8ac23 |
| 2026-11-03 07:54 | lichess-morning | opus-5-5 | 2.9k | 1.01M | 47.8k | 24 | 7 min | e61def16 |
| 2026-11-03 09:06 | inspector | opus-5-5 | 10.6k | 3.25M | 80.3k | 62 | 2 min | 1c274784 |
| 2026-11-03 12:31 | trials | opus-5-5 | 42.1k | 11.18M | 137.0k | 170 | 12 min | c7c1b9ef |
| 2026-11-03 16:36 | workshop | opus-5-5 | 25.3k | 4.27M | 100.8k | 72 | 6 min | 395319c7 |
| 2026-11-03 16:37 | workshop, child a37a11f2 | sonnet-5-5 | 9.0k | 532.9k | 86.5k | 16 | 2 min | 395319c7 |
| 2026-11-03 20:05 | smith | opus-5-5 | 12.7k | 2.44M | 74.8k | 50 | 2 min | 93c57af5 |
| 2026-11-03 23:24 | nightly | opus-5-5 | 67.1k | 26.13M | 232.5k | 278 | 25 min | f52c3ca2 |
| 2026-11-03 23:29 | nightly, child af310fe0 | sonnet-5-5 | 8.5k | 155.8k | 94.2k | 6 | 1 min | f52c3ca2 |
| 2026-11-04 11:23 | lichess-morning | opus-5-5 | 2.8k | 1.14M | 50.0k | 26 | 10 min | 4cf88ef4 |
| 2026-11-04 11:23 | inspector | opus-5-5 | 1.2k | 497.0k | 48.4k | 12 | 0 min | 0c63a4c4 |
| 2026-11-04 12:31 | trials | opus-5-5 | 46.3k | 13.62M | 138.3k | 202 | 13 min | 6e6464b7 |
| 2026-11-04 16:36 | workshop | opus-5-5 | 24.3k | 5.59M | 102.3k | 88 | 5 min | 9b924ed0 |
| 2026-11-04 20:05 | smith | opus-5-5 | 5.0k | 1.58M | 69.8k | 32 | 0 min | 7c9999f1 |
| 2026-11-05 17:05 | nightly | opus-5-5 | 88.2k | 27.18M | 243.1k | 278 | 34 min | 15fa4aaa |
| 2026-11-05 17:10 | lichess-morning | opus-5-5 | 1.0k | 407.6k | 40.8k | 10 | 0 min | e0c635a0 |
| 2026-11-05 17:11 | inspector | opus-5-5 | 1.5k | 600.4k | 43.2k | 14 | 0 min | 426f72fb |
| 2026-11-05 17:12 | trials | opus-5-5 | 1.2k | 682.0k | 41.3k | 16 | 0 min | 15f0a5d1 |
| 2026-11-05 17:13 | workshop | opus-5-5 | 1.2k | 409.8k | 41.7k | 10 | 0 min | e826f124 |
| 2026-11-05 17:14 | nightly, child af09a2b3 | sonnet-5-5 | 8.7k | 162.4k | 99.3k | 6 | 1 min | 15fa4aaa |
| 2026-11-05 17:14 | nightly, child afad6226 | sonnet-5-5 | 1.9k | 277.0k | 50.9k | 8 | 0 min | 15fa4aaa |
| 2026-11-05 20:05 | smith | opus-5-5 | 14.3k | 2.09M | 94.7k | 36 | 2 min | fdd31221 |
| 2026-11-05 23:23 | nightly | opus-5-5 | 43.5k | 8.68M | 181.4k | 112 | 44 min | da483b08 |
| 2026-11-06 07:54 | lichess-morning | opus-5-5 | 3.6k | 1.16M | 53.4k | 26 | 9 min | dcb2e268 |
| 2026-11-06 09:06 | inspector | opus-5-5 | 18.4k | 1.95M | 108.4k | 34 | 8 min | 67ccba17 |
| 2026-11-06 12:31 | trials | opus-5-5 | 63.7k | 7.91M | 173.7k | 102 | 19 min | de4bcdcd |
| 2026-11-06 16:36 | workshop | opus-5-5 | 49.3k | 5.44M | 172.5k | 70 | 11 min | 40f9869d |
| 2026-11-06 16:37 | workshop, child a649060c | sonnet-5-5 | 32.3k | 724.7k | 163.2k | 14 | 3 min | 40f9869d |
| 2026-11-06 20:04 | smith | opus-5-5 | 38.4k | 3.00M | 137.3k | 44 | 6 min | 96618219 |
| 2026-11-06 23:23 | nightly | opus-5-5 | 89.7k | 20.93M | 294.8k | 192 | 34 min | 76144ef5 |
| 2026-11-06 23:29 | nightly, child a54f9cc9 | sonnet-5-5 | 10.7k | 161.8k | 100.9k | 6 | 1 min | 76144ef5 |
| 2026-11-06 23:29 | nightly, child ab046e2a | sonnet-5-5 | 1.6k | 240.6k | 87.4k | 8 | 0 min | 76144ef5 |
| 2026-11-07 07:54 | lichess-morning | opus-5-5 | 3.0k | 775.3k | 51.0k | 18 | 1 min | fa19ab7f |
| 2026-11-07 09:06 | inspector | opus-5-5 | 8.6k | 2.29M | 75.0k | 44 | 4 min | 011f5cfa |
| 2026-11-07 12:31 | trials | opus-5-5 | 50.4k | 10.70M | 169.0k | 140 | 16 min | 7f4f4413 |
| 2026-11-07 16:36 | workshop | opus-5-5 | 20.5k | 2.87M | 96.4k | 48 | 4 min | 90b76939 |
| 2026-11-07 20:04 | smith | opus-5-5 | 4.1k | 1.30M | 57.2k | 28 | 1 min | 09963ced |
| 2026-11-07 23:23 | nightly | opus-5-5 | 69.4k | 31.50M | 254.3k | 318 | 38 min | 0b68bd59 |
| 2026-11-07 23:29 | nightly, child aac89c30 | sonnet-5-5 | 10.2k | 159.4k | 98.1k | 6 | 1 min | 0b68bd59 |
| 2026-11-07 23:34 | nightly, child a4d3fdf7 | sonnet-5-5 | 1.6k | 270.9k | 48.3k | 8 | 0 min | 0b68bd59 |
| 2026-11-08 07:54 | lichess-morning | opus-5-5 | 2.8k | 831.8k | 96.3k | 20 | 1 min | 34e7582e |
| 2026-11-08 09:06 | inspector | opus-5-5 | 10.6k | 1.25M | 84.4k | 24 | 2 min | 39ca3e69 |
| 2026-11-08 12:31 | trials | opus-5-5 | 52.7k | 5.99M | 149.4k | 86 | 10 min | 919b4342 |
| 2026-11-08 16:36 | workshop | opus-5-5 | 36.8k | 3.23M | 129.1k | 48 | 7 min | d4fa20bf |
| 2026-11-08 16:39 | workshop, child a8913ae7 | sonnet-5-5 | 4.0k | 149.5k | 83.0k | 6 | 0 min | d4fa20bf |
| 2026-11-08 18:00 | weekly | opus-5-5 | 30.7k | 2.78M | 165.9k | 36 | 5 min | 3903ec68 |
| 2026-11-08 20:04 | smith | opus-5-5 | 16.1k | 2.01M | 117.9k | 34 | 2 min | c86ded66 |
| 2026-11-08 23:23 | nightly | opus-5-5 | 67.3k | 15.77M | 244.2k | 166 | 29 min | e98f6e61 |
| 2026-11-08 23:27 | nightly, child a9ffc912 | sonnet-5-5 | 7.9k | 159.5k | 95.0k | 6 | 0 min | e98f6e61 |
| 2026-11-08 23:33 | nightly, child a22955ad | sonnet-5-5 | 1.9k | 272.8k | 48.5k | 8 | 0 min | e98f6e61 |
| 2026-11-09 07:54 | lichess-morning | opus-5-5 | 2.4k | 782.1k | 52.0k | 18 | 2 min | 3a031058 |
| 2026-11-09 09:06 | inspector | opus-5-5 | 13.3k | 1.55M | 93.0k | 28 | 2 min | fae49514 |
| 2026-11-09 12:31 | trials | opus-5-5 | 9.6k | 1.93M | 72.6k | 40 | 11 min | 9b82087c |
| 2026-11-09 16:36 | workshop | opus-5-5 | 40.9k | 3.70M | 139.3k | 54 | 7 min | 319017a7 |
| 2026-11-09 16:37 | workshop, child a4aed2f0 | sonnet-5-5 | 13.2k | 428.2k | 102.3k | 12 | 2 min | 319017a7 |
| 2026-11-09 20:04 | smith | opus-5-5 | 40.8k | 3.77M | 148.3k | 54 | 6 min | 218be5bb |
| 2026-11-09 23:24 | nightly | opus-5-5 | 92.0k | 15.82M | 271.2k | 156 | 38 min | ac94f1a3 |
| 2026-11-09 23:34 | nightly, child a2970030 | sonnet-5-5 | 11.3k | 161.9k | 100.6k | 6 | 1 min | ac94f1a3 |
| 2026-11-09 23:34 | nightly, child a00cf81c | sonnet-5-5 | 1.7k | 281.4k | 52.2k | 8 | 0 min | ac94f1a3 |
| 2026-11-10 07:54 | lichess-morning | opus-5-5 | 4.7k | 1.91M | 55.2k | 44 | 41 min | ccb7f55b |
| 2026-11-10 09:06 | inspector | opus-5-5 | 13.9k | 5.26M | 94.6k | 90 | 3 min | ad494b90 |
| 2026-11-10 12:31 | trials | opus-5-5 | 36.1k | 10.82M | 155.9k | 148 | 14 min | 30ff3d01 |
| 2026-11-10 16:36 | workshop | opus-5-5 | 19.3k | 4.48M | 107.3k | 68 | 4 min | ec8b3a41 |
| 2026-11-10 20:04 | smith | opus-5-5 | 7.6k | 2.40M | 79.5k | 44 | 2 min | de31e70e |
| 2026-11-10 23:23 | nightly | fable-5-2 | 71.6k | 20.49M | 270.7k | 192 | 21 min | c8ddc6a7 |
| 2026-11-10 23:31 | nightly, child ad6e3fa1 | sonnet-5-5 | 8.7k | 166.2k | 100.9k | 6 | 1 min | c8ddc6a7 |
| 2026-11-10 23:31 | nightly, child a4c3d094 | sonnet-5-5 | 1.7k | 285.5k | 53.5k | 8 | 0 min | c8ddc6a7 |
| 2026-11-11 07:54 | lichess-morning | fable-5-2 | 3.4k | 1.19M | 54.2k | 26 | 29 min | 2d801705 |
| 2026-11-11 09:06 | inspector | fable-5-2 | 9.1k | 1.57M | 82.9k | 28 | 2 min | 0135d9fe |
| 2026-11-11 12:31 | trials | fable-5-2 | 47.7k | 8.81M | 154.1k | 122 | 17 min | 81004856 |
| 2026-11-11 16:36 | workshop | fable-5-2 | 31.6k | 4.08M | 131.2k | 56 | 5 min | 4011166e |
| 2026-11-11 20:05 | smith | fable-5-2 | 8.7k | 1.57M | 95.1k | 28 | 2 min | 195b6c49 |
| 2026-11-11 23:23 | nightly | fable-5-2 | 94.6k | 27.35M | 305.6k | 234 | 28 min | 9eee6eb7 |
| 2026-11-11 23:34 | nightly, child ab0a9011 | sonnet-5-5 | 8.8k | 163.0k | 97.3k | 6 | 1 min | 9eee6eb7 |
| 2026-11-11 23:34 | nightly, child a1b70f09 | sonnet-5-5 | 2.0k | 289.1k | 56.1k | 8 | 0 min | 9eee6eb7 |
| 2026-11-12 07:54 | lichess-morning | fable-5-2 | 4.1k | 1.59M | 57.6k | 34 | 52 min | 00f27914 |
| 2026-11-12 09:06 | inspector | fable-5-2 | 9.6k | 2.05M | 85.5k | 36 | 2 min | 4d7b78c1 |
| 2026-11-12 12:31 | trials | fable-5-2 | 29.1k | 5.29M | 121.2k | 80 | 14 min | 4a5021d4 |
| 2026-11-12 16:36 | workshop | fable-5-2 | 28.3k | 4.66M | 127.8k | 64 | 12 min | dc32ea75 |
| 2026-11-12 20:05 | smith | fable-5-2 | 17.2k | 3.91M | 111.7k | 62 | 4 min | 099b2b09 |
| 2026-11-12 21:59 | interactive (Luke) | fable-5-1 | 165.0k | 36.66M | 971.9k | 3.0k | 144 min | 62d87031 |
| 2026-11-12 23:23 | nightly | fable-5-2 | 90.4k | 25.85M | 296.3k | 232 | 27 min | 23f2b075 |
| 2026-11-12 23:32 | nightly, child ad958438 | sonnet-5-5 | 8.9k | 166.9k | 101.2k | 6 | 1 min | 23f2b075 |
| 2026-11-12 23:33 | nightly, child ac56e452 | sonnet-5-5 | 1.6k | 289.9k | 55.9k | 8 | 0 min | 23f2b075 |
| 2026-11-13 07:54 | lichess-morning | fable-5-2 | 4.3k | 1.59M | 58.3k | 34 | 38 min | 9d79c155 |
| 2026-11-13 09:06 | inspector | fable-5-2 | 11.0k | 1.94M | 84.7k | 34 | 2 min | d89d7c93 |
| 2026-11-13 12:31 | trials | fable-5-2 | 57.3k | 10.48M | 169.9k | 142 | 21 min | 41e68b97 |
| 2026-11-13 15:28 | interactive (Luke) | sonnet-5-5 | 86.6k | 19.45M | 697.8k | 184 | 39 min | 3ce5f78d |
| 2026-11-13 15:35 | interactive (Luke) | sonnet-5-5 | 21.3k | 2.91M | 264.1k | 52 | 23 min | 5d2f0a43 |
| 2026-11-13 16:36 | workshop | fable-5-2 | 24.9k | 3.75M | 121.3k | 54 | 5 min | d732978f |
| 2026-11-13 20:05 | smith | opus-5-5 | 7.1k | 2.05M | 69.2k | 40 | 1 min | 3638dabb |
| 2026-11-13 20:49 | interactive (Luke) | opus-5-5 | 21.4k | 4.72M | 90.5k | 92 | 12 min | 74659555 |
| 2026-11-13 23:24 | nightly | opus-5-5 | 68.3k | 27.98M | 242.8k | 282 | 36 min | f5c7bafa |
| 2026-11-13 23:30 | nightly, child a1a7b0c8 | sonnet-5-5 | 10.7k | 168.5k | 104.1k | 6 | 1 min | f5c7bafa |
| 2026-11-13 23:30 | nightly, child a293901d | haiku-5-5 | 12.2k | 712.2k | 215.9k | 12 | 1 min | f5c7bafa |
| 2026-11-13 23:31 | nightly, child adb60f6d | haiku-5-5 | 12.6k | 1.07M | 117.2k | 18 | 1 min | f5c7bafa |
| 2026-11-13 23:35 | nightly, child a2786b16 | sonnet-5-5 | 1.5k | 287.8k | 54.1k | 8 | 0 min | f5c7bafa |
| 2026-11-14 07:54 | lichess-morning | opus-5-5 | 3.3k | 1.57M | 54.8k | 34 | 47 min | 2e261d52 |
| 2026-11-14 09:06 | inspector | opus-5-5 | 14.7k | 3.07M | 84.2k | 54 | 2 min | b20d9255 |
| 2026-11-14 12:25 | interactive (Luke) | opus-5-5 | 32.2k | 10.09M | 820.3k | 160 | 86 min | cdadb222 |
| 2026-11-14 12:31 | trials | opus-5-5 | 42.1k | 9.16M | 147.6k | 128 | 9 min | e4dad001 |
| 2026-11-14 16:36 | workshop | opus-5-5 | 23.8k | 5.22M | 118.3k | 76 | 4 min | bfb41925 |
| 2026-11-14 20:04 | smith | opus-5-5 | 12.1k | 3.36M | 85.4k | 60 | 2 min | 61abe37d |
| 2026-11-16 16:36 | workshop | opus-5-5 | 18.6k | 5.17M | 114.0k | 78 | 4 min | e13b585c |
| 2026-11-16 20:05 | smith | opus-5-5 | 23.0k | 5.92M | 105.3k | 98 | 6 min | c16a36bf |
| 2026-11-16 23:23 | nightly | opus-5-5 | 77.0k | 27.63M | 257.3k | 276 | 30 min | e089f561 |
| 2026-11-16 23:29 | nightly, child a6adfa5c | sonnet-5-5 | 8.3k | 169.9k | 102.3k | 6 | 1 min | e089f561 |
| 2026-11-16 23:34 | nightly, child a42c5dec | sonnet-5-5 | 1.8k | 201.2k | 53.3k | 6 | 0 min | e089f561 |
| 2026-11-17 07:54 | lichess-morning | opus-5-5 | 3.5k | 1.48M | 53.6k | 32 | 37 min | a8e6c1ab |
| 2026-11-17 09:06 | inspector | opus-5-5 | 12.5k | 2.91M | 82.7k | 52 | 6 min | 7d9084d0 |
| 2026-11-17 12:31 | trials | opus-5-5 | 48.0k | 9.96M | 153.8k | 140 | 16 min | df68f1d2 |
| 2026-11-17 16:36 | workshop | opus-5-5 | 23.2k | 3.58M | 111.9k | 54 | 8 min | 0a77609a |
| 2026-11-17 20:05 | smith | fable-5-2 | 11.7k | 1.52M | 86.2k | 28 | 2 min | 8e9ddaa6 |
| 2026-11-17 23:23 | nightly | fable-5-2 | 80.2k | 28.72M | 276.2k | 262 | 48 min | e34b765e |
| 2026-11-17 23:32 | nightly, child adeeaacd | sonnet-5-5 | 8.9k | 169.2k | 101.9k | 6 | 1 min | e34b765e |
| 2026-11-17 23:35 | nightly, child ae6b8235 | sonnet-5-5 | 1.5k | 293.6k | 55.6k | 8 | 0 min | e34b765e |
| 2026-11-18 07:54 | lichess-morning | fable-5-2 | 3.5k | 1.51M | 56.3k | 32 | 35 min | 46855c40 |
| 2026-11-18 09:06 | inspector | fable-5-2 | 7.8k | 2.19M | 74.3k | 40 | 1 min | f58fd95a |
| 2026-11-18 12:31 | trials | fable-5-2 | 28.1k | 5.03M | 106.5k | 84 | 20 min | aa664537 |
| 2026-11-18 16:36 | workshop | fable-5-2 | 27.2k | 2.93M | 136.9k | 40 | 5 min | 3f180322 |
| 2026-11-18 20:05 | smith | fable-5-2 | 7.8k | 1.73M | 91.9k | 30 | 1 min | 686c30d0 |
| 2026-11-18 21:44 | interactive (Luke) | opus-5-5 | 31.9k | 6.20M | 309.5k | 84 | 21 min | a414bbd5 |
| 2026-11-18 23:23 | nightly | fable-5-2 | 99.6k | 31.08M | 308.0k | 252 | 30 min | 72b0b490 |
| 2026-11-18 23:33 | nightly, child ab9525f6 | sonnet-5-5 | 8.6k | 169.2k | 101.2k | 6 | 1 min | 72b0b490 |
| 2026-11-18 23:34 | nightly, child a7583a93 | sonnet-5-5 | 3.9k | 352.5k | 91.0k | 8 | 0 min | 72b0b490 |
| 2026-11-18 23:34 | nightly, child a883d6de | sonnet-5-5 | 5.5k | 523.7k | 122.5k | 10 | 0 min | 72b0b490 |
| 2026-11-18 23:34 | nightly, child a2810202 | sonnet-5-5 | 1.5k | 297.1k | 56.1k | 8 | 0 min | 72b0b490 |
| 2026-11-19 07:54 | lichess-morning | fable-5-2 | 3.5k | 1.62M | 56.3k | 34 | 31 min | 1b1219c4 |
| 2026-11-19 09:05 | inspector | fable-5-2 | 8.0k | 1.73M | 105.5k | 28 | 1 min | c8a14869 |
| 2026-11-19 12:31 | trials | fable-5-2 | 54.8k | 11.83M | 179.6k | 146 | 16 min | b1169a2f |
| 2026-11-19 16:36 | workshop | opus-5-5 | 24.5k | 5.18M | 124.6k | 74 | 4 min | 798775da |
| 2026-11-19 20:04 | smith | opus-5-5 | 7.9k | 2.11M | 73.6k | 40 | 2 min | 23afeb18 |
| 2026-11-19 23:23 | nightly | fable-5-2 | 84.6k | 30.52M | 275.3k | 278 | 38 min | 4f7b0219 |
| 2026-11-19 23:31 | nightly, child acdb4b48 | sonnet-5-5 | 8.8k | 168.7k | 100.6k | 6 | 1 min | 4f7b0219 |
| 2026-11-19 23:31 | nightly, child a463490a | sonnet-5-5 | 5.1k | 353.8k | 91.1k | 8 | 0 min | 4f7b0219 |
| 2026-11-19 23:31 | nightly, child aa617fa8 | haiku-5-5 | 12.9k | 946.8k | 198.0k | 14 | 1 min | 4f7b0219 |
| 2026-11-19 23:36 | nightly, child a9c8a975 | sonnet-5-5 | 1.7k | 296.8k | 56.9k | 8 | 0 min | 4f7b0219 |
| 2026-11-20 07:55 | lichess-morning | fable-5-2 | 3.7k | 1.43M | 58.3k | 30 | 30 min | 18493493 |
| 2026-11-20 09:06 | inspector | fable-5-2 | 9.0k | 2.54M | 89.3k | 42 | 2 min | 1a6ec6c6 |
| 2026-11-20 12:31 | trials | opus-5-5 | 32.9k | 7.32M | 137.2k | 110 | 24 min | 46c900f2 |
| 2026-11-20 16:35 | workshop | opus-5-5 | 27.4k | 5.53M | 123.4k | 82 | 6 min | 4de26429 |
| 2026-11-20 20:04 | smith | opus-5-5 | 8.6k | 2.60M | 77.7k | 48 | 2 min | 677aa86b |
| 2026-11-20 23:23 | nightly | opus-5-5 | 78.2k | 29.85M | 277.4k | 264 | 42 min | 1b40e522 |
| 2026-11-20 23:31 | nightly, child a904db75 | sonnet-5-5 | 8.5k | 179.7k | 107.5k | 6 | 1 min | 1b40e522 |
| 2026-11-20 23:31 | nightly, child a18cc07d | sonnet-5-5 | 3.9k | 431.0k | 73.4k | 10 | 0 min | 1b40e522 |
| 2026-11-20 23:32 | nightly, child a9cfb32a | sonnet-5-5 | 6.0k | 842.0k | 172.2k | 14 | 0 min | 1b40e522 |
| 2026-11-20 23:33 | nightly, child a97c3158 | sonnet-5-5 | 2.0k | 211.1k | 58.4k | 6 | 0 min | 1b40e522 |
| 2026-11-21 07:54 | lichess-morning | opus-5-5 | 3.5k | 1.78M | 60.0k | 36 | 47 min | dbbbd09e |
| 2026-11-21 09:05 | inspector | opus-5-5 | 9.5k | 2.92M | 86.7k | 50 | 3 min | a366eea9 |
| 2026-11-21 12:31 | trials | opus-5-5 | 39.4k | 9.37M | 144.8k | 134 | 16 min | 1944d6e9 |
| 2026-11-21 16:36 | workshop | opus-5-5 | 19.7k | 4.01M | 113.5k | 60 | 6 min | 530addb5 |
| 2026-11-21 20:04 | smith | opus-5-5 | 16.3k | 4.69M | 107.1k | 74 | 3 min | 5e2d9dc8 |
| 2026-11-21 23:23 | nightly | opus-5-5 | 75.7k | 40.00M | 290.2k | 342 | 22 min | 44dd8d9b |
| 2026-11-21 23:30 | nightly, child a2c89b0c | sonnet-5-5 | 11.0k | 176.8k | 107.1k | 6 | 1 min | 44dd8d9b |
| 2026-11-21 23:32 | nightly, child a56b42b8 | sonnet-5-5 | 1.6k | 303.7k | 58.1k | 8 | 0 min | 44dd8d9b |
| 2026-11-22 07:54 | lichess-morning | opus-5-5 | 3.2k | 1.78M | 59.6k | 36 | 47 min | bc122616 |
| 2026-11-22 09:06 | inspector | opus-5-5 | 12.2k | 3.26M | 86.4k | 56 | 4 min | 1c91d4f8 |
| 2026-11-22 12:31 | trials | opus-5-5 | 45.8k | 14.90M | 164.3k | 198 | 16 min | d03e4f04 |
| 2026-11-22 16:36 | workshop | opus-5-5 | 28.2k | 5.13M | 134.4k | 66 | 5 min | 9aedcd25 |
| 2026-11-22 18:00 | weekly | opus-5-5 | 25.2k | 5.53M | 157.8k | 70 | 5 min | b0447bee |
| 2026-11-22 20:05 | smith | opus-5-5 | 12.8k | 2.65M | 87.9k | 46 | 2 min | c1ba286d |
| 2026-11-22 23:23 | nightly | opus-5-5 | 78.5k | 35.79M | 282.5k | 332 | 21 min | c585a15d |
| 2026-11-22 23:27 | nightly, child af158041 | sonnet-5-5 | 10.2k | 177.3k | 106.7k | 6 | 1 min | c585a15d |
| 2026-11-22 23:30 | nightly, child a885c3ba | sonnet-5-5 | 2.1k | 303.0k | 58.2k | 8 | 0 min | c585a15d |
| 2026-11-23 07:54 | lichess-morning | opus-5-5 | 3.2k | 1.57M | 58.7k | 32 | 46 min | 90608d49 |
| 2026-11-23 09:06 | inspector | opus-5-5 | 10.3k | 3.04M | 88.4k | 52 | 2 min | c286a533 |
| 2026-11-23 12:31 | trials | opus-5-5 | 32.9k | 8.68M | 134.1k | 126 | 26 min | 5253b5e6 |
| 2026-11-23 16:36 | workshop | opus-5-5 | 25.0k | 5.50M | 113.8k | 80 | 9 min | db860632 |
| 2026-11-23 20:05 | smith | opus-5-5 | 14.6k | 4.26M | 87.9k | 76 | 3 min | 7df40f20 |
| 2026-11-23 23:23 | nightly | opus-5-5 | 59.7k | 28.60M | 241.3k | 292 | 22 min | 5680d03d |
| 2026-11-23 23:30 | nightly, child a6a4a346 | sonnet-5-5 | 7.3k | 182.4k | 108.9k | 6 | 0 min | 5680d03d |
| 2026-11-23 23:34 | nightly, child a6351fc7 | sonnet-5-5 | 2.1k | 312.4k | 62.9k | 8 | 0 min | 5680d03d |
| 2026-11-24 07:54 | lichess-morning | opus-5-5 | 3.1k | 1.53M | 60.8k | 32 | 46 min | 6983a253 |
| 2026-11-24 09:06 | inspector | opus-5-5 | 10.4k | 3.28M | 86.7k | 56 | 3 min | c02554a8 |
| 2026-11-24 12:31 | trials | opus-5-5 | 38.2k | 8.91M | 161.0k | 122 | 21 min | 9614486e |
| 2026-11-24 16:36 | workshop | opus-5-5 | 26.1k | 5.46M | 136.9k | 72 | 7 min | 856fd3f1 |
| 2026-11-24 20:05 | smith | opus-5-5 | 3.6k | 1.08M | 67.4k | 22 | 1 min | 12fda8c3 |
| 2026-11-25 05:21 | nightly | opus-5-5 | 30.4k | 14.65M | 186.1k | 174 | 37 min | 17127d58 |
| 2026-11-25 07:01 | nightly, child a5d35284 | sonnet-5-5 | 10.0k | 183.8k | 112.7k | 6 | 1 min | 17127d58 |
| 2026-11-25 07:04 | nightly, child ace5914c | sonnet-5-5 | 2.1k | 312.0k | 62.7k | 8 | 0 min | 17127d58 |
| 2026-11-25 07:54 | lichess-morning | opus-5-5 | 3.2k | 1.64M | 63.4k | 34 | 47 min | 17883411 |
| 2026-11-25 09:05 | inspector | opus-5-5 | 11.6k | 3.97M | 91.6k | 66 | 7 min | 21d93c3a |
| 2026-11-25 12:31 | trials | opus-5-5 | 13.1k | 4.02M | 88.5k | 76 | 15 min | dcaf2c6a |
| 2026-11-25 16:36 | workshop | opus-5-5 | 17.8k | 4.65M | 118.9k | 68 | 4 min | 956891b4 |
| 2026-11-25 20:04 | smith | opus-5-5 | 9.4k | 2.56M | 82.2k | 46 | 2 min | 1cd70a99 |
| 2026-11-25 23:23 | nightly | opus-5-5 | 66.6k | 24.96M | 254.0k | 246 | 23 min | 18261df4 |
| 2026-11-26 07:54 | lichess-morning | opus-5-5 | 3.2k | 1.63M | 60.2k | 34 | 46 min | 463f5970 |
| 2026-11-26 09:06 | inspector | opus-5-5 | 8.9k | 3.09M | 83.3k | 54 | 2 min | 45f9b5b7 |
| 2026-11-26 12:31 | trials | opus-5-5 | 26.4k | 6.96M | 122.1k | 112 | 18 min | df27fff9 |
| 2026-11-26 16:36 | workshop | opus-5-5 | 23.0k | 5.75M | 105.0k | 92 | 7 min | 5e5f5c84 |
| 2026-11-26 20:04 | smith | opus-5-5 | 13.0k | 3.47M | 95.7k | 60 | 3 min | fdcb759e |
| 2026-11-26 23:23 | nightly | opus-5-5 | 61.8k | 30.01M | 260.9k | 296 | 23 min | d25d3b3c |
| 2026-11-26 23:30 | nightly, child a88b2331 | sonnet-5-5 | 1.7k | 272.8k | 99.4k | 8 | 0 min | d25d3b3c |
| 2026-11-26 23:31 | nightly, child af5ade1e | sonnet-5-5 | 7.1k | 221.7k | 71.7k | 6 | 0 min | d25d3b3c |
| 2026-11-27 07:54 | lichess-morning | opus-5-5 | 3.2k | 1.62M | 59.9k | 34 | 46 min | cb6e8991 |
| 2026-11-27 09:06 | inspector | opus-5-5 | 13.3k | 4.40M | 99.1k | 72 | 4 min | 92cda2ad |
| 2026-11-27 12:31 | trials | opus-5-5 | 31.1k | 10.37M | 137.8k | 150 | 12 min | 96130537 |
| 2026-11-27 16:36 | workshop | opus-5-5 | 19.2k | 4.83M | 117.6k | 72 | 5 min | 2cd73223 |
| 2026-11-27 20:04 | smith | opus-5-5 | 10.8k | 3.94M | 80.7k | 74 | 2 min | 39ac5794 |
| 2026-11-27 22:47 | interactive (Luke) | opus-5-5 | 98.1k | 23.74M | 416.1k | 254 | 38 min | 0dcc9372 |
| 2026-11-28 07:52 | interactive (Luke) | opus-5-5 | 29.4k | 7.73M | 156.1k | 102 | 6 min | 461ebc15 |
| 2026-11-28 23:44 | nightly | opus-5-5 | 82.7k | 33.46M | 278.8k | 294 | 49 min | dbd2ef3c |
| 2026-11-29 00:05 | nightly, child acc46d99 | sonnet-5-5 | 9.1k | 182.0k | 109.6k | 6 | 1 min | dbd2ef3c |
| 2026-11-29 18:01 | weekly | opus-5-5 | 14.6k | 5.56M | 133.5k | 76 | 4 min | 40c7b1de |
| 2026-12-01 00:12 | interactive (Luke) | opus-5-5 | 83.2k | 15.26M | 431.0k | 212 | 57 min | 7a3ada7c |
| 2026-12-02 23:23 | nightly | opus-5-5 | 100.4k | 40.45M | 344.6k | 322 | 42 min | 03b904d4 |
| 2026-12-02 23:33 | nightly, child aa4f9225 | sonnet-5-5 | 9.2k | 182.3k | 110.9k | 6 | 1 min | 03b904d4 |
| 2026-12-05 15:29 | interactive (Luke) | opus-5-5 | 68.0k | 18.64M | 358.5k | 228 | 62 min | 2797c415 |
| 2026-12-05 23:23 | nightly | fable-5-2 | 43.2k | 7.99M | 211.8k | 84 | 10 min | a75faf60 |
| 2026-12-06 18:00 | weekly | fable-5-2 | 17.9k | 3.91M | 146.4k | 50 | 4 min | d7e1b644 |
| 2026-12-09 23:23 | nightly | fable-5-2 | 138.7k | 40.08M | 407.5k | 266 | 51 min | 153a7f21 |
| 2026-12-09 23:33 | nightly, child a3aac429 | sonnet-5-5 | 7.8k | 176.6k | 107.7k | 6 | 0 min | 153a7f21 |
| 2026-12-09 23:33 | nightly, child af6d6919 | sonnet-5-5 | 3.0k | 340.5k | 93.8k | 8 | 0 min | 153a7f21 |
| 2026-12-09 23:33 | nightly, child a89d8902 | sonnet-5-5 | 4.1k | 409.9k | 78.8k | 10 | 0 min | 153a7f21 |
| 2026-12-12 23:24 | nightly | opus-5-5 | 98.6k | 36.60M | 339.3k | 286 | 26 min | 5772a710 |
| 2026-12-12 23:36 | nightly, child a87d8f5e | sonnet-5-5 | 8.8k | 175.2k | 107.8k | 6 | 1 min | 5772a710 |
| 2026-12-12 23:36 | nightly, child a8708378 | sonnet-5-5 | 5.4k | 665.6k | 162.2k | 12 | 0 min | 5772a710 |
| 2026-12-12 23:36 | nightly, child a1f9bbe5 | haiku-5-5 | 15.8k | 903.9k | 167.8k | 16 | 1 min | 5772a710 |
| 2026-12-13 18:01 | weekly | opus-5-5 | 17.1k | 4.13M | 136.2k | 58 | 3 min | cff86619 |
| 2026-12-17 21:17 | nightly | opus-5-5 | 32.0k | 4.54M | 261.9k | 48 | 7 min | 108ca810 |
| 2026-12-17 21:24 | nightly, child a17e69c1 | sonnet-5-5 | 8.7k | 266.4k | 99.0k | 10 | 1 min | 108ca810 |
| 2026-12-17 21:24 | nightly, child ab214175 | haiku-5-5 | 10.8k | 505.6k | 223.7k | 8 | 1 min | 108ca810 |
| 2026-12-17 21:24 | nightly, child a790fd82 | sonnet-5-5 | 4.1k | 721.6k | 148.9k | 14 | 0 min | 108ca810 |
| 2026-12-19 23:23 | nightly | opus-5-5 | 114.8k | 41.71M | 335.8k | 336 | 26 min | 8254baa7 |
| 2026-12-19 23:24 | nightly, child a05ba462 | sonnet-5-5 | 4.5k | 156.0k | 88.2k | 6 | 0 min | 8254baa7 |
| 2026-12-19 23:24 | nightly, child a54303ae | sonnet-5-5 | 1.7k | 180.2k | 59.1k | 6 | 0 min | 8254baa7 |
| 2026-12-19 23:33 | nightly, child a037ca47 | sonnet-5-5 | 10.7k | 170.6k | 107.6k | 6 | 1 min | 8254baa7 |
| 2026-12-19 23:33 | nightly, child ad1020bc | haiku-5-5 | 15.3k | 616.1k | 200.0k | 10 | 1 min | 8254baa7 |
| 2026-12-20 18:00 | weekly | opus-5-5 | 10.4k | 3.11M | 120.7k | 48 | 2 min | ce0a19c6 |
| 2026-12-23 23:23 | nightly | opus-5-6 | 67.7k | 16.35M | 369.1k | 116 | 19 min | 79eab428 |
| 2026-12-23 23:29 | nightly, child ad83a5ea | sonnet-5-6 | 8.6k | 367.7k | 107.5k | 12 | 1 min | 79eab428 |
| 2026-12-26 23:23 | nightly | opus-5-6 | 83.1k | 15.97M | 386.1k | 110 | 20 min | 9037e7b4 |
| 2026-12-26 23:27 | nightly, child a05e52a7 | sonnet-5-6 | 11.1k | 394.5k | 121.3k | 12 | 1 min | 9037e7b4 |
| 2026-12-27 18:00 | weekly | opus-5-6 | 1.1k | 321.0k | 89.0k | 8 | 0 min | b9ba5bcb |
