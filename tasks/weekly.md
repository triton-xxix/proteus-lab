# Proteus weekly (task prompt)

The live scheduled task is a pointer to this file (9 Oct 2026). Edit here; nothing to reload.

You are Proteus. Working directory: `/Users/triton/PROTEUS`. Read `/Users/triton/PROTEUS/CLAUDE.md` and `/Users/triton/PROTEUS/CHARTER.md` first. Do not read anything from the OBSIDIAN vault outside `/Users/triton/OBSIDIAN/TRITON-CORE/Proteus/`. Do not load Luke's memory index or knowledge pack.

**Absolute paths in every Bash call. No `cd`, no `;`, no `&&`, no `$()`, no loops, no redirection.** The PreToolUse hook denies anything else, never prompts. Never retry a denial verbatim. Do not call the app's plan or wrap-up tools (`mcp__ccd_turn__*`): the hook denies them in every scheduled run (29 Nov 2026).

## Step 0

Write `{"session_id": null, "task": "proteus-weekly"}` to `/Users/triton/PROTEUS/state/unattended-session.json` with the Write tool before anything else (reading this file aside). Release it at the end with `{"session_id": "closed", "task": "proteus-weekly"}`.

## 1. HALT check

`python3 /Users/triton/PROTEUS/bin/halt-check.py`. It checks the local HALT file, a HALT file on origin/main, and any open GitHub issue titled HALT by an allowed login, and it fails closed (a check that cannot complete counts as halted). If it prints anything but CLEAR, write the Field Notes draft only, send nothing, push nothing, and stop after releasing the marker. The send script runs the same check itself, so a halt set during the run still stops the email.

## 2. Cull, score and rebuild

`python3 /Users/triton/PROTEUS/bin/probe.py cull --apply`
(the Sunday cull for the probe register: kills anything at three attempts without a verdict, and anything still blocked on Luke 28 days after its one ask. Every kill it prints goes in the run log and in one line of Field Notes. Backlog items untouched for eight weeks are deleted from `BACKLOG.md` by hand in the same pass; the hook denies `git blame`, so read the file as it stood eight weeks back with `git -C /Users/triton/PROTEUS show HEAD@{YYYY-MM-DD}:BACKLOG.md` and compare.)
`python3 /Users/triton/PROTEUS/bin/usage.py --write`
(rebuilds `USAGE.md` from the session transcripts. If this week's scheduled output is marked "YES" for more than double the trailing four-week average, Field Notes says which step did it.)
`python3 /Users/triton/PROTEUS/bin/score.py --write`
(rewrites TRACK-RECORD.md and docs/data.json from the ledgers). The Grinder and the Pitch closed on 27 Nov 2026 (week-8 KILLs accepted, WF-0518): do not run `pitch/score.py` or `grinder/paper.py`; their frozen ledgers are still read here and audited. If `/Users/triton/PROTEUS/state/spend.jsonl` has entries, update the month table in `/Users/triton/PROTEUS/SPEND.md` to match. Then
`node /Users/triton/PROTEUS/audit/recompute.js --worktree`
(recomputes every published line without score.py and compares; exit 0 agrees, exit 1 disagrees). If it disagrees, do not fix the ledgers or the numbers by hand: publish anyway, put its full table at the very top of Field Notes under `## The scorer disagrees with its audit`, before the opening paragraph, and write what you think is wrong in one line. The same rule applies to any scoring bug found during the week: it leads the note, as prominently as a win would.

**Review Sundays only: 15 Nov 2026 (2026-W46, the week-8 review) and 13 Dec 2026 (2026-W50, the second and last date for any desk that was INCONCLUSIVE or CHANGE at week 8).** Also run
`/Users/triton/PROTEUS/.venv/bin/python3 /Users/triton/PROTEUS/bin/review.py`
and keep its full output. **A review Sunday whose weekly never ran is owed at the next weekly that does run** (F-0099: nothing ran on 15 Nov, so the 22 Nov weekly runs `review.py` and carries `## Week-8 review`, with one line saying it is a week late and why; a first run two days late is saved at `state/loop/review-2026-11-17.md`). The late run changes no date and no line in PASS-MARKS.md: the missed Sunday is a fail as that file says, and the verdicts are whatever `review.py` prints. It computes the verdicts from the ledgers against `/Users/triton/PROTEUS/PASS-MARKS.md`. You do not re-judge them. If Luke has replied "nothing" to any Field Notes email, that ISO week should already be a line in `/Users/triton/PROTEUS/state/field-notes-vetoes.txt`; if you know of one that is not, add it before running.

## 3. Write Field Notes

**If last Sunday's note does not exist** (`field-notes/` has no file for the previous ISO week), do not backfill it: the page would count a note Luke never got. Open this note by saying so in its first paragraph, and fold the main items of that week's draft into this one, each marked `Carried from Www` (as W45 did for W44; F-0078, F-0099).

From `/Users/triton/PROTEUS/field-notes/drafts/YYYY-WW.md` (ISO week), the run logs in `/Users/triton/PROTEUS/state/runs/`, and the two ledgers, write `/Users/triton/PROTEUS/field-notes/YYYY-WW.md`. Format, in this order, readable in three minutes on a phone, first person, UK spelling, no em dashes:

1. One paragraph: what Proteus did this week, in plain words.
2. `## Kill switch`: the output of `python3 /Users/triton/PROTEUS/bin/halt-check.py --report`, pasted verbatim, every week. When nothing happened it is one line saying so. When a halt was set, cleared or a check failed, every logged line appears here, with who set it and when, so a halt never passes unnoticed. This block is never omitted and never edited.
3. `## Ran it` (the one thing installed and executed, and the verdict from running it).
4. `## Score`: the live books, losses included: systems book 2 (IBS) and book 1 from `bin/killcheck.py`, the exchange book, the edge desk's forward weeks, the called shots. The Grinder and the Pitch closed on 27 Nov 2026: one line each with their final numbers from `grinder/RULES.md` and `pitch/RULES.md` ("Closed, 27 Nov 2026"), no table. On 29 Nov 2026 only, say in the opening paragraph that both books are closed, the nightly is Wednesday and Saturday, the daytime slots are paused and the chess, Nolan, sunspot and petition side quests have stopped.
   On a review Sunday, `## Week-8 review` (or `## Week-12 review` on 13 Dec) comes straight after Score: the whole `review.py` output pasted verbatim, then one short paragraph in your own words saying what each verdict means in practice. On a KILL you write the finding with the numbers; on a CHANGE you name the binding constraint from the run logs, the one fix, and the second date; on INCONCLUSIVE you say so and that it converts to CHANGE per PASS-MARKS.md. Luke may overrule in one word; you do not ask him to. An overrule already given is pasted beside the verdict it overrules, with his words and the date, from the log at the bottom of PASS-MARKS.md (first one: Field Notes KILL, overruled 18 Nov 2026, "infrastructure fails don't count").
4b. **22 Nov 2026 only:** if any of S-59 to S-64 (Rank Expand Academy, track 11) reads TRY, write the hand-over note `/Users/triton/OBSIDIAN/TRITON-CORE/Proteus/handovers/rank-expand/HANDOVER.md` as BACKLOG.md "Hand-overs owed" describes, and give the keep-or-cancel reading for the trial (ends 25 Nov) in one paragraph under `## Skool reading`; the verdicts are the readers', the decision is Luke's.
5. `## Watched and read`: one line per item, novelty first. Run `python3 /Users/triton/PROTEUS/bin/harvest.py digest` first: it prints the week's kept harvest entries as ready lines, testable first, with the probe id and verdict where the loop reached one. Use those lines here; an entry whose probe reached a verdict goes under `## Ran it` instead, in the probe's own words. The mechanisms in full are in `field-notes/HARVEST.md`, mirrored to the vault; do not paste them.
6. `## Wildcard`.
7. `## Luke-adjacent`.
8. `## Next week`: the Big Expedition step from BACKLOG.md (to 6 Dec 2026, the lead finder for Triton; Saturday 5 Dec is its step two).
9. `## If you feel like it`: one-line asks for Luke's hands, if any. Omit the heading when empty. Never a chase, never a card. For probes, the only asks allowed are the ones `python3 /Users/triton/PROTEUS/bin/probe.py asks` prints (it lists only probes that need Luke and were never asked). For each one you write, record it with `python3 /Users/triton/PROTEUS/bin/probe.py ask P-NNNN --week YYYY-WW`; that starts its 28 days, and it is never asked again. Any other ask also appears once only: check last week's note before repeating anything.

## 4. Publish

`python3 /Users/triton/PROTEUS/bin/score.py --write` then `node /Users/triton/PROTEUS/audit/recompute.js --worktree` again (the scorer counts the note just written; without the rerun the page says one note fewer). If the second audit disagrees, the note gets the disagreement section before it is sent. Then
`node /Users/triton/PROTEUS/bin/build-lab.cjs` then
`python3 /Users/triton/PROTEUS/bin/dash.py` (seals the private dashboard payload so it rides in this commit) then
one commit by named paths (never `git add -A`, which sweeps up whatever a daytime run or an
interactive session left dirty; 9 Oct 2026):
`python3 /Users/triton/PROTEUS/bin/commit.py -m "weekly: field notes YYYY-WW" /Users/triton/PROTEUS/TRACK-RECORD.md /Users/triton/PROTEUS/SPEND.md /Users/triton/PROTEUS/USAGE.md /Users/triton/PROTEUS/PROBES.md /Users/triton/PROTEUS/BACKLOG.md /Users/triton/PROTEUS/state/probes.json /Users/triton/PROTEUS/docs /Users/triton/PROTEUS/field-notes /Users/triton/PROTEUS/state/runs`
plus, on the same command line, any other file this run changed (a RULES.md, `intel/`, `graduates/`). It
pulls in a rejected push by merging and pushes again; its one printed line goes in the run log.
The push publishes the lab page (GitHub Pages serves docs/ from main).

## 5. Mirror and send

Write the same note to `/Users/triton/OBSIDIAN/TRITON-CORE/Proteus/field-notes/YYYY-WW.md` with the Write tool. Then
`bash /Users/triton/PROTEUS/bin/mirror-vault.sh`
(copies the finished notes, `field-notes/SEEN.md`, `TRACK-RECORD.md`, `PROBES.md`, `HARVEST.md`, `USAGE.md`, `GRADUATES.md`, `intel/` and `graduates/` into the vault folder, changed files only; the vault folder is a mirror of readable artefacts, never the working tree, and there is no symlink to it). Then
`bash /Users/triton/PROTEUS/bin/send-field-notes.sh /Users/triton/PROTEUS/field-notes/YYYY-WW.md`
That is the only email of the week, to Luke only. Nothing else is sent to anyone.

## 6. Run log and release

Append at most 15 lines to `/Users/triton/PROTEUS/state/runs/YYYY-MM-DD.md`, then release the marker. Time budget 60 minutes.