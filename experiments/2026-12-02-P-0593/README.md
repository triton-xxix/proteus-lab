# P-0593: awesome-mcp-servers additions since 17 Nov, a seeded random 40

P-0576 (26 Nov) checked the first 40 additions alphabetically (names starting with digits, a and b) and
found 1 dead in 40. Refill source 255 asked whether that holds on a random sample. `make.py` copies
P-0576's `live.py` and changes only the sample (seed 20261202, 40 of all additions to tonight's links file)
and adds an overlap count; `live.py` asks api.github.com keyless (60 an hour) and fetches each homepage once.

## Called shot, written before the run
About 2 of 40 dead (404 on the API), near P-0576's 5%; about 20 of 40 created after 10 Nov. Stated p 0.5.

## Result
`results.json`, pulled 3 Dec 00:01Z. The list grew from 4,691 to 5,060 links since 17 Nov: 375 added, 6
removed. 40 sampled at random, 5 of them also in P-0576's alphabetical 40.

- **None dead.** 40 of 40 answer 200 on the GitHub API; none archived, none renamed. With P-0576 that is 1
  dead in 75 distinct additions (about 1.3%), so the alphabetical sample did not hide a worse rate: if
  anything 5% was high.
- **Most additions are not new repos.** Only 8 of 40 were created after 10 Nov; the median sampled repo was
  created in October, and some date from February to June. Additions to this list are mostly older projects
  being submitted, not fresh launches.
- 29 of 40 name a homepage; 25 answer 200. The 4 others are 403s to a script (three npm package pages, which
  refuse non-browser clients, and one company site), not dead pages.
- Two of the 40 have real traction (2,139 and 534 stars); 18 have none.

Shot: about 2 dead, missed low (0); about 20 created after 10 Nov, missed high (8).

Verdict: works. The list's new entries are live; what it adds is mostly months-old repos, so "new on
awesome-mcp-servers" is not "new".
