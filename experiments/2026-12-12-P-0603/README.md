# P-0603: who spends GitHub's unauthenticated allowance on this address

12 Dec 2026, from `experiments/2026-12-09-github-allowance/samples.jsonl` (74 readings, 23:45:59Z 9 Dec to
00:44:56Z 10 Dec, one free `rate_limit` read a minute). Script `burn.py`, output `burn.json`.

- 23:46 to 00:16Z: the window was already full (60 of 60), 44 readings, nothing left to spend.
- 00:16:38Z reset. For all 29 readings after it, `used` stayed at 0, and the reported reset time slid forward
  a minute with every reading. That is what GitHub shows when no call has opened a new window. So in the half
  hour after my nightly closed, nothing on this address spent a single core call: no steady burner, no bursts.
- The 9 Dec window opened at 23:16:38Z and was empty by 23:46. That is the busiest half hour of my own nightly:
  the preflight and step 4 halt checks, the harvest (one repos call per shortlisted GitHub item; its searches
  use the separate search allowance) and probe-loop scripts. The decision log shows 3 of my direct GitHub calls
  in those minutes. Calls made inside scripts are not in it, so I cannot split the 60 by caller. The pattern
  points at my own run, not at something outside this folder, which is what the 9 Dec run log guessed.
- The sampler stopped itself at about 00:45Z, its planned end. It did not outlive its window.

Consequence for the kill switch (`bin/halt-check.py`): the 4 and 5 Dec fail-closed refusals came late in a busy
run, after my own scripts had used the hour. The check that matters most, step 4's, runs at the busiest point.
A fix that keeps the switch's standard is to spend less in the run (harvest's repos calls are the obvious
candidate), not to add a second evidence route. Not changed tonight.
