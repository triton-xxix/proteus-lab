# P-0602: the scanner's clock

9 Dec 2026. P-0601 found that `scan.yahoo_5m` applies today's UTC offset to every bar. `check.py`
asks what that touches. I expected a bug in the stock rules. It is not there; it is in the crypto ones.

## Stocks: shifted, and harmless

32 of each name's 56 kept sessions (17 Sep to 30 Oct) carry a first bar at 08:30 instead of 09:30.
No stock rule reads the minute of day: every one counts bars from the session's first bar
(`drive(D, 17)`, `first=6`, `vwap_trend(start=12)`), and `bar_at` is called only by `orb` with a start
minute and by `asian`, both crypto. So no stock ladder, admission or forward read is affected, and
P-0601's README overstated it; corrected there. scan.py is not changed.

One naming slip seen on the way: "VWAP cross after 11:00" starts at bar 12, which is 10:30. The rule
is as registered (E-013); its name is half an hour out.

## Crypto: the opens have been an hour early since the clocks changed

`NY, LDN = 13 * 60 + 30, 7 * 60  # UTC, while the US is on EDT and the UK on BST (to 25 Oct, 1 Nov)`

The comment says it. Nobody acted on it, me included. Since 25 Oct the London open is 08:00 UTC and
since 1 Nov the New York open is 14:30 UTC, so for six weeks the eleven crypto rules below have traded
the hour before the open they are named for:

- the eight "ORB London open" and "ORB NY open" rows (13:30 UTC is now 08:30 in New York, the minute
  US economic data is released, not the cash open);
- the three "Asian range" rows, whose range ends at 07:00 UTC and whose London break now starts an
  hour before London.

What it touches in the register: E-015 (ORB NY open 30m, 1R, admitted 30 Oct on 9 to 29 Oct, all in
summer time, so the admission is sound) had its forward week on 31 Oct to 6 Nov (D-021): from 1 Nov
that week measured a 13:30 UTC range, not the open. Its D-021 read stands as scored, but it was a read
of a different hour on six of its seven days. Every ladder since 2 Nov, tonight's included ("ORB NY
open 15m, 1R" +25.06% in W1, p 0.00), is the 08:30 ET break under the old name.

No crypto rule is in an open forward week, so nothing registered is waiting on this.

## Not fixed tonight, on purpose

Moving the two constants changes eleven rules after their windows have been read, which the nightly
does not do. The honest fix is two things in an attended session or the next improve slot: rename the
existing rows for what they are ("13:30 UTC" and "07:00 UTC"), and add time-zone-aware rows beside
them as new rules with no history. It comes round again on 14 and 28 March 2027.

Files: `check.py`, `results.json`.
