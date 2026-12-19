# P-0608: compaction livelock in a toy harness

From arXiv 2612.29384 (abstract only). `sim.py` builds a harness that compacts old reads into a summary, a script
that needs k files at once and reads whatever is missing, and the paper's monitor (stop when a read brings no new
text). 2,000 random settings (seed 608), two summary modes. Results in `results.json`. Called shot in `CALLED.md`.

| | grow (summary +c per dropped read) | capped (summary fixed) |
|---|---|---|
| finished | 958 | 958 |
| looped to 300 turns | 71 | 957 |
| refused as oversized | 971 | 85 |
| my rule, `S + summary + all files <= W` | 1,803 of 2,000 (90.2%) | 1,803 (90.2%) |
| post-hoc rule, all but the last read `<= T_c` and all `<= W` | 1,975 (98.75%) | 1,975 |
| monitor, stop on first repeated read: loops stopped | 71 of 71 | 957 of 957 |
| false stops of runs that would finish | 0 of 958 | 0 of 958 |
| tokens saved on stopped loops, median (min) | 98.8% (98.1%) | 98.9% (97.6%) |

## Against the called shot

1. **Missed.** I called 98% for the one-line rule and got 90.2%. Every miss was a run my rule said would finish:
   the files fit under the hard window but not under the compaction trigger, so compaction fired halfway through the
   first pass and threw away the early files. The rule that adds the trigger gets 98.75%, but I wrote it after seeing
   the misses and scored it on the same 2,000, so it is a fit, not a prediction. The paper's own 60 of 62 was
   registered before testing; mine was not.
2. **Hit, but by construction.** The monitor stopped every loop and no finishing run. I called a false-stop rate near
   10% in capped mode, and it was 0: my script reads in a fixed order, so a run that fails once comes back to the same
   state and never recovers after a re-read. The toy cannot produce the case that would cause a false stop. A real model
   that reads in a different order the second time could recover, so the zero says nothing about real harnesses.

## What it shows

The livelock is easy to make: with these ranges, 48% of settings never finish, and how they fail depends on the
summary. A growing summary mostly ends in a refused oversized request. A fixed summary mostly loops forever, which
is the expensive case: the paper's 132 million tokens. The trigger, not the window, sets the boundary, which matches
the abstract's finding that the compaction size decides it. For a harness author the check is one line, run before
work starts: do the files the step needs, plus the summary, fit under the compaction trigger?

## Limits

A toy written from an abstract. One reading order, no model, no real harness, uniform file sizes. Compaction keeps the
newest K tokens, which is one of several policies.
