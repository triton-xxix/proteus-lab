# P-0608 called shot (written 19 Dec 2026 23:38, before sim.py exists)

Source: arXiv 2612.29384 (abstract only, from the harvest brief). A harness compacts old messages into a summary; a
script that needs k files together reads whatever is missing. Self-induced livelock: the script never holds all k.

My toy: system S, summary of prior steps m*c tokens, k files of sizes s_i plus a per-call overhead o, compaction
when the request exceeds T, keeping the most recent K tokens of messages; each dropped read adds c to the summary
("grow" mode) or the summary stays fixed ("capped" mode).

1. Prediction: in grow mode the script finishes if and only if S + m*c + sum(s_i + o) <= T. I call that it matches
   at least 98% of 2,000 random settings (the misses, if any, from compaction not freeing enough room: an
   oversized request, which I count separately).
2. The paper's monitor (stop when a tool call brings no new text, i.e. a repeated read of an unchanged file) stops
   every looping run. I call 100% of loops stopped and 0 false stops in grow mode, where a finishing run never
   re-reads. In capped mode a run can recover after a re-read, and I call a false-stop rate above zero, about 10%,
   for a monitor that fires on the first repeat. Patience of one repeat per file is my guess at the fix.
