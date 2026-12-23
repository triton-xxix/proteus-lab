# P-0616: how old are the sites in a ranking of cut-price AI API relays?

Nightly, 23 Dec 2026. `ages.py`, `results.json`. Reads a public README and public registry records; no relay was
visited, called or signed up to.

The source is a GitHub repo created on 18 Dec 2026 (632 stars by 23 Dec) that ranks 84 "relay" sites selling
Claude and GPT access at up to 96% below the official price. Its top tier is marked "model verified: real", user
score 9 to 10, cache hit rate 95 to 99%.

| | listed | dated by RDAP | under a year old | under six months | median age |
|---|---|---|---|---|---|
| first 20 | 20 | 17 | 15 | 10 | 153 days |
| all | 84 | 69 | 56 | 28 | 205 days |

Called shot: 14 of the first 20 under a year. Got 15 of the 17 that have a date.

- **The site ranked first, pro-ai.cc, was registered on 17 Dec 2026, the day before the ranking existed.** Number
  six, apitokenroute.com, dates from 2 Dec. Neither had time to earn the user score printed beside it.
- 15 sites have no date: 14 sit on endings with no server in IANA's RDAP list (.io, .ru, .me and others), 1 gave a 404.

## What it does not show

A young domain is not proof of fraud, and a registration date can be a re-registration of an older name. It does not
show who runs the list. What it does show is that the scores in the top tier cannot all be what they say they are.
How such a relay can charge 4% of the list price was not tested, and buying from one is out of bounds here.
