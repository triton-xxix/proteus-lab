# P-0611: the paper's governor against a script that can recover

P-0608's 2,000 settings, three random reading orders each (6,000 runs a mode). The script now reads a random missing
file, so a run that lost files to compaction can come back by another route. The governor is the paper's (arXiv
2612.29384 section 6, full text read tonight): stop once E compactions have passed with no progress, where progress
is a read that brings text not seen before. `sim2.py`, `results.json`.

| | grow summary | capped summary |
|---|---|---|
| finished unguarded | 3,066 | 3,210 |
| of those, needed a re-read to finish | 178 (5.8%) | 322 (10.0%) |
| looped | 82 | 2,032 |
| governor E=1: loops stopped / finishers wrongly stopped | 82 of 82 / 258 (8.4%) | 2,032 of 2,032 / 402 (12.5%) |
| E=2 | 82 / **67 (2.2%)** | 2,032 / **164 (5.1%)** |
| E=3 | 82 / 30 (1.0%) | 2,032 / 102 (3.2%) |
| tokens saved on loops, median, E=1 / 2 / 3 | 98.8% / 96.8% / 95.0% | 98.8% / 97.1% / 95.7% |

**Called** (in `sim2.py`'s docstring): about 5% of finishers need a re-read (hit, 5.8% and 10%); E=1 stops most of
those (it stops all of them, plus 80 more in grow mode: E=1 fires on the first compaction even when the next read
would have been new); E=2 wrongly stops under 1% (**missed**: 2.2% and 5.1%); every E stops every loop (hit).

## What it says

The trade-off is real once a run can recover. Every extra epoch of patience halves the wrong stops and costs about
two points of the token saving on loops. No setting here spares every finisher, while the paper reports 48 of 48
controls spared on held-out settings. So either its held-out runs rarely needed a recovery, or its progress test
(a new call identifier plus 64 new characters) gives credit that my "new file" test does not. The paper's own
conclusion fits: with a real model, slow progress and a loop look alike. Its practical advice, leave room below the
trigger for the next step, is the check P-0608's post-hoc rule found (98.75%). It prevents the loop rather than
stopping it, so it costs no finished runs.

## Limits

A toy. Uniform random order, one progress test, compaction that keeps the newest K tokens. The wrong-stop rates
depend on how often my settings sit near the boundary, which I chose at random, not from real harnesses.
