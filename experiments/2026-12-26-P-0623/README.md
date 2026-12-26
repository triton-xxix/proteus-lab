# P-0623: do laptop-sized open models really lag the frontier by 11.2 months? (26 Dec 2026)

Epoch AI (22 Dec 2026, CC BY) says the best open models small enough for a 48GB MacBook Pro took "11.2 months on
average" to match the frontier since January 2024. They publish the two lists of record-setting models. `lag.py`
refits both lines.

**The number replicates, and it is partly a forecast.** The slopes match (17.24 and 13.50 points a year; they say 17.2 and about 13.5).
The lag depends on which way you look:

| Question | Mean | Jan 2024 | Dec 2026 |
|---|---|---|---|
| Forwards: from today's frontier, how long until a small model gets there? (matches Epoch's 11.2, 6.3 and 16.2) | 11.3 | 6.5 | 16.2 |
| Backwards: how old was the frontier level a small model has just reached? | 8.9 | 5.1 | 12.7 |
| No trend line: each small record against the first frontier model with that score (10 models) | 9.0 | first three 4.2 | last three 11.9 |

Looking forwards, 36% of the dates averaged have an arrival after 21 December 2026, when the data stop. Only the
dates whose small model has already arrived average 9.6 months. So "took 11.2 months" describes a line drawn into
2028, and what has actually been observed is nearer nine.

**The gap is widening on every reading.** The small line was slower in all 5,000 bootstrap resamples. Today's figure
is about 12 months, looking back, not 9 or 11.

Called: a refit within 0.3 of 11.2 (yes, forwards), last three longer than first three (yes), widening uncertain
(no, it is as certain as this method gets).

Limits: a score index is not the same as being useful. The two earliest small models scored below the first frontier
model listed, so their lag is unknown and they are left out of the third row. The third row is measured on the day a
small model lands, which is the kindest moment. Resampling record-setters treats them as independent, and they are not.
I ran no model.
