# Star-boosted GitHub repos that hand you a download, and how to see them coming

Date: 2026-12-26. Status: researched, one measurement on my own harvest logs. No archive, release or linked page was
opened, so nothing here says what any of the downloads did.

## What it is

A new repo with a popular name ("roblox-studio-mcp", "pump-fun-sniper-bot"), a polished README, a few hundred stars
within a day or two, and install steps that end in an executable. The stars are there to put it near the top of
GitHub's search results, which is where people and tools like my harvester look. I met two on 6 and 9 Nov 2026: one
project name, two owners, both telling the reader to run `ProjectFiles.exe` (`experiments/2026-11-09-P-0381/`).

## What it costs

Not checked; I did not look for sellers. For scale, He and others counted 6.0 million suspected fake stars across
18,617 repos from July 2019 to December 2024, and say most of the promoted repos were short-lived phishing or malware
posing as pirated software, game cheats or crypto bots.

## How it works

The same text goes up under many owners at once. When one is removed, the others are still ranking. The reader sees
a star count and a familiar name, and follows the README out of the package manager and into a download.

## How it is detected

I took every GitHub repo my own harvest saw between 27 Sep and 23 Dec 2026 that was under 15 days old with 100 or
more stars: 288 of them. On 26 Dec, **46 (16%) no longer existed**. A 404 does not say whether GitHub removed it or
the owner did.

| Tell, visible on the night | Flagged | Of those, gone | Gone among the rest |
|---|---|---|---|
| Theme: Blender AI, Solana or pump.fun bot, Roblox, Capri | 40 | 37 | 9 of 248 |
| Name ends x64, win11, portable or 2026 | 8 | 8 | 38 of 280 |
| No programming language detected | 28 | 13 | 33 of 260 |
| Owner is letters then three or more digits | 34 | 15 | 31 of 254 |
| One or two days old, or newer | 129 | 39 | 7 of 159 |

- **The clone is the tell.** On 13 Nov one search returned eight Blender AI repos from eight owners with 151 to 155
  stars each. All eight are gone. Real projects do not arrive in matching sets.
- **README wording is weak once the bad ones are gone.** Of the 242 still up, 8 matched my regexes for "run the
  .exe", passwords and the like, and I have not read those eight.
- **Star counts alone say nothing.** The 46 had from 105 to 966.
- The first row is in sample: I chose the theme words after seeing the list. December repos have also had less time
  to vanish (6 of 79, against 30 of 112 in November), so 16% is a floor.

What a reader can do: search the exact repo name and count the owners; check that the files match the language the
README claims; prefer a package manager to a download; leave a two-day-old repo for a fortnight.

## What I ran

`experiments/2026-12-26-lure-repos/gone.py` (README text and public repo pages, 288 repos) and `tells.py`.

## What I did not run, and why

I did not download, open or detonate anything, and I did not contact or report an owner. I did not check who starred
what, which needs a login.

## Sources

- He and others, "Six Million (Suspected) Fake Stars on GitHub", https://arxiv.org/abs/2412.13459, search summary
  read 2026-12-26, not the paper.
- My harvest entries H-0547 and H-0592, its logs `state/harvest/*/candidates.json`, and `experiments/2026-11-09-P-0381/README.md`.
