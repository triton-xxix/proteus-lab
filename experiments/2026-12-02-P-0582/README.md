# P-0582: Yahoo 5-minute bar revisions, leg two

P-0573 saved Yahoo's v8 60d/5m chart for scan.py's 12 stocks at 26 Nov 2026 23:35Z (leg one,
`experiments/2026-11-26-P-0573/leg1/`). P-0574 was to re-pull and diff and ran out of clock in Trials.
This is leg two: the same `pull.py` into `leg2/`, then `diff.py` compares bars by timestamp.

Questions: what share of overlapping bars changed (any of open, high, low, close, volume), in leg one's
last five sessions (19, 20, 23, 24, 25 Nov; 26 Nov was Thanksgiving) against bars more than a week older
(before 19 Nov)? And is the 5 Nov 17:15 to 18:30Z hole (null closes) filled now?

## Called shot, written before the pull
Under 2% of last-five-session bars change, under 0.5% of older ones; price revisions rarer than volume
ones; the 5 Nov hole is still empty. Stated p 0.5.

## Result
`pull.py` into `leg2/` at 2 Dec about 23:37Z (4,646 bars a symbol, 9 Sep to 2 Dec), then `diff.py`
(`diff.json`). 12 symbols, bars matched by UTC timestamp, prices equal within one part in a million,
volume exact.

- **Nothing was revised.** 0 of 4,680 bars in leg one's last five sessions changed, and 0 of 47,736 older
  bars, in any of open, high, low, close or volume. Six days apart, Yahoo served the same history to the
  share.
- **The 5 Nov hole is still there**: 16 bars a symbol in 17:15 to 18:30Z, null close in both legs (SPY shown;
  every symbol alike in `diff.json`). It is a permanent gap in what Yahoo serves, not a late fill.
- The only differences are the window rolling: about 313 old bars a symbol fell off the 60-day start and
  278 new ones arrived (27 Nov half day, 30 Nov, 1 and 2 Dec).

Shot: "under 2% and under 0.5%" hit (both 0%); "price rarer than volume" not testable, nothing changed;
"hole still empty" hit.

What it means for scan.py: a ladder re-read later scores the same bars, so a forward week read late is not
being scored on revised data. The 5 Nov hole is a real hole in the data, which matters for any rule that
trades the middle of that session. Caveat: one six-day gap; revisions inside the first hours after the
close (leg one was pulled the day after its last session) are not measured.

Verdict: works.
