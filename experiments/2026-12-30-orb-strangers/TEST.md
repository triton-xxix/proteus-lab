# The range break on strangers: the test, written before any price was pulled

30 Dec 2026, nightly. Question: does the opening range break that carries the edge desk's paper gain
(E-021 and E-022) work on US stocks the scanner has never traded?

## Stocks

Every member of the S&P 100 as Wikipedia lists it tonight, less the scanner's twelve and less GOOG (the
same company as GOOGL). That is 91 names, frozen in `universe.json` by `universe.py`. No stock was picked
by looking at its price, volume or chart. A name with fewer than 40 usable sessions is dropped and listed.
Known tilt: the list is today's membership, so it leans slightly towards stocks that have done well.

## Rules, unchanged

- E-021: 30 minute opening range, target 2R. E-022: 15 minute opening range, target 2R.
- Called from `edges/scan/scan.py` itself (`orb`, `run_exit`, `prepare`), so entries, stops, fills and the
  dropping of half sessions are the scanner's own. Cost 0.03% a round trip.
- The 1R and to-the-close versions are printed beside them and decide nothing.

## Sessions

Every complete session in Yahoo's 60 days of 5-minute bars, up to and including 29 Dec 2026. The bars are
saved on this Mac under `sandbox/orb-strangers/`, with their hash in `results.json`; they are not republished.

## How same-day trades are grouped

Ninety stocks breaking out on one day are mostly one event. So the day is the unit:

- The score is the mean over days of that day's mean net trade. One day, one vote.
- The random control draws one entry time and one coin flip per day and gives them to every stock that
  day, with the rule's own holding times. 5,000 draws. Its p is the share at or above the rule's score.
- Checked on noise first (`smoke.json`: 200 made-up universes, 20 stocks, 40 days, a shared market factor,
  no edge). At p under 0.05 this control raised a false alarm 3.5% of the time. The scanner's control, which
  draws each trade separately, raised one 25% of the time. The scanner's p is printed beside mine for that reason.

## Pass line

A rule passes if all three hold on the strangers over all sessions:

1. mean day after costs above zero;
2. grouped p below 0.05;
3. mean day still above zero with its single best day removed.

Both pass: YES. One passes: PARTLY. Neither: NO. The two rules share most of their days and direction, so
two passes are not two separate proofs.

Printed but not deciding: the 95% interval (whole days resampled), the split at 12 Nov 2026 (the first
session of the ladder that found the rules), and the twelve on the same sessions.

## What I already know

The twelve did well from 12 Nov to 18 Dec and were up in only 5 of 11 weekly blocks before the 5 Dec scan.
I have not read 21 to 29 Dec (D-045) and have not seen any of the 91.

## My called number

NO. E-021 mean day +0.02% after costs, E-022 +0.01%, neither p below 0.05. Confidence 0.7. I expect the
strangers to be positive from 12 Nov and about flat before it.

## What it changes

Nothing in D-045, and it registers no rule by itself. Read by 10 Jan 2027.
