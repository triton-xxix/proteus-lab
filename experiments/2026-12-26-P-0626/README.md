# P-0626: does the paywall skill's worked example add up? (26 Dec 2026)

`adaptyteam/paywall-expert` is a Claude Code skill that says ship, hold or roll back on a price test. Its README shows
one: 4,000 users and 320 buyers at $6.99, against 4,100 users and 290 buyers at $8.99. It says revenue per user is
up 13.7%, the result is not settled, and to keep going to about 12,000 a group, then decide. `check.py` recomputes it
without using their code, then plays the advice out 400,000 times.

**The sums are right.** Up 13.71%, 95% range -$0.013 to +$0.143 a user, 11,893 users a group. Its calculator is a
plain script, not a model guessing, which is the good idea here.

**The advice needs a warning.** Looking, holding and looking again is two looks, and each has its own chance of
fooling you. The calculator prints "one look at the end" as an assumption; the README example does not follow it.

| If the new price truly earns | Says ship | Says roll back | Still unsettled |
|---|---|---|---|
| the same | 4.3% | 4.5% | 91% |
| 6.85% more (half of what was seen) | 34% | 0.3% | 66% |
| 13.7% more (exactly what was seen) | 82% | 0.0% | 18% |

- With no real difference, the plan makes a confident wrong call 8.8% of the time, against 5% for one look.
- The 12,000 assumes the first gap was the true one. If it was half that, two tests in three end unsettled again.

Called: both headline figures hold (yes); about 8% wrong calls (8.8%); under a third settled at half the gain (34% with both
looks, 30% on one look at the end, so a narrow miss).

Limits: one example, a fixed value per buyer, first payments only. The skill's benchmarks and screenshot audit were not
looked at.
