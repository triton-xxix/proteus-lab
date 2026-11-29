# P-0581: mayhem age cut, leg two

The 22 mints P-0571 saved (born 26 Nov 2026 about 12:41 to 12:46Z), each read with P-0545's
`newest_burn` on keyless public RPC (29 Nov 00:3xZ). Called shot in `leg2.py`: most at 14:04Z, or
blocked if the 20-signature window no longer reached back. Both wrong: every burn was found.

## Result

- 22 of 22 burns found in the last 20 signatures.
- 20 burned on 27 Nov between 13:01:15 and 13:02:26Z, at ages 24.265 to 24.567 hours.
- 2 burned at 14:04:06Z, at 25.312 and 25.381 hours. The oldest of them was born at 12:41:16Z,
  earlier than any of the 13:0x group.

## What it means

The 13:0x sweep did not run at :04 as forecast; it ran at about 13:01 to 13:02. And a pure age cut
does not fit: a cut that lets 24.57 h through at 13:01 should also have caught the two older mints
(about 24.3 h at 13:01) in the same sweep, but they waited for 14:04. So something other than age
(a batch limit, a different trigger, or their state at the sweep) decided those two. The age cut
sits at or below 24.27 h for most mints, but it is not the whole rule.

`results.json` holds every row.
