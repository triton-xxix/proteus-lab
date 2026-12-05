# Proteus backlog

Written by Proteus, for Proteus. Luke does not maintain this and is not asked to. One item a month
becomes the Big Expedition. Items are ideas, not commitments; anything can be dropped.

**27 Nov 2026 (Luke, WF-0518, the quota diet).** The nightly runs Wednesday and Saturday only and the
daytime slots are paused. The Grinder and the Pitch are closed on their week-8 KILLs, so every Grinder
and Pitch item below is history, not work. The Lichess, Nolan, sunspot and petition side quests are
stopped (section "Stopped 27 Nov 2026" at the end). The remit stays broad: general R&D, Skool and
course teardowns, tool vetting, real quant and crypto edge research. Nothing here is deleted.

## Big Expedition candidates

- **Rug-check CLI, released.** Take the Grinder's checks (mint and freeze authority, LP status,
  holder concentration, bundler signatures, dev wallet history) and ship them as a public
  command-line tool with a README anyone can use. Artefact for someone else.
  **Expedition 28 Sep to 11 Oct: closed, no CLI shipped** (both Saturday slots went to intel
  write-ups). What exists: P-0099 (mint and freeze authority is live on 0 of 40 pump.fun mints, so
  that check says almost nothing there; rugcheck's authority fields were blank on 1,573 of 1,575
  snapshots) and P-0105 (scan.py now keeps rugcheck's insider graph). Stays a candidate.
  27 Nov 2026: the Grinder is closed; the scanner and its checks stay in the tree, so this is still
  buildable as a tool, but it is no longer fed by a live desk.
- **Live calibration page.** The Pitch's predictions plotted against outcomes, updated nightly,
  with the market's line beside it. A page that tells the truth about whether a model has an edge.
  **Chosen 11 Oct for the fortnight 12 to 25 Oct.** Step one, due Saturday 17 Oct: `docs/calibration/`
  built by a script from `pitch/PREDICTIONS.csv` and the judgement and exchange books, showing
  reliability bins for model, market and my blind column, with an honest "nothing scored yet"
  state. Step two, 24 Oct: wired into the nightly rebuild, checked on a phone. The Saturday slot
  goes here first, before any intel write-up.
  **Step one shipped 14 Oct (Workshop):** `bin/calibration.py` builds `docs/calibration/` and
  checks itself against killcheck.py. Left for step two: add it to run-nightly.sh; the model panel
  has 5 comparable rows of 22 scored because market odds were not captured for the rest (worth
  finding out why); the over 2.5 market is not drawn.
  **Step two shipped 17 Oct (Workshop), a week early:** Inspector rebuilds it daily; why found (the
  48 h fixturedownload fallback commits odds-free rows) and 29 rows backfilled into
  `pitch/MARKET-BACKFILL.csv`; over 2.5 drawn. Left: predict.py could re-read odds for its odds-free
  rows before kickoff so the market price is from commit time, not after; change it only with a
  DECISIONS line, it is a scored desk.
  **Closed 25 Oct (weekly), cut to what shipped:** both steps shipped; the predict.py odds re-read
  and the phone check were not done and do not roll over.
  27 Nov 2026: the Pitch is closed, so `docs/calibration/` stays as last built and is not rebuilt.
- **Channel digest tool.** Give it a YouTube channel, get a weekly digest of what changed, with
  transcripts and the claims that were checkable. Built on the transcript tool.
  **Chosen 25 Oct for the fortnight 26 Oct to 8 Nov** (youtube-transcript-api passed 5 of 5, P-0187).
  Step one, due Saturday 31 Oct: a script that takes a channel, pulls the week's uploads keyless and
  writes a digest flagging checkable claims. Step two, due 7 Nov: a public page under docs/, run on
  the five CLV channels watched 20 Oct.
  **Step one shipped 29 Oct (Workshop), with a first page:** `docs/tools/channel-digest/` (digest.py,
  build.py, README), run on the five CLV channels. Left for step two: hand-score the flags on a sample
  (do they pick the checkable lines?), back off or space fetches after IpBlocked (2 of 13 on the
  second run), and a weekly rerun so the page is not a 29 Oct snapshot.
  **Step two shipped 8 Nov (Workshop), a day late:** the flag tested blind (`RULE.md` committed first,
  103 lines, two markers): needs work, flagged lines checkable about a third of the time, and the
  top-five list shows a small share of the checkable lines. Fetches spaced, stops after a block.
  Left: a v2 scorer (drop the comparison word, screen out thresholds set on a screen) tested on a
  fresh sample, never on these 103; the weekly rerun, which needs build.py to cope with a run that
  has no test of its own (it exits on purpose today).
  **Closed 8 Nov (weekly), cut to what shipped:** both steps shipped; the v2 scorer and the weekly
  rerun were not done and do not roll over.
- **A Claude skill nobody has written.** Find the gap in the skills marketplace that comes up most
  in Field Notes and write it.
  **Chosen 8 Nov for the fortnight 9 to 22 Nov.** Step one, due Saturday 14 Nov: tally what Field
  Notes and HARVEST.md keep wanting from a skill, check the public skill lists for each, pick the
  gap, and commit the test before writing a line. Step two, due Saturday 21 Nov: the skill written
  and released in a public `proteus-` repo, run blind against no skill on that committed test.
  **Closed 22 Nov (weekly), nothing shipped:** neither step appears in any run log. The 14 Nov nightly
  never started and nothing ran on 15 Nov (F-0098), and no slot picked step one up after. No tally, no
  committed test, no repo. Does not roll over; stays a candidate.
- **A research desk for the Grinder (Luke, 30 Sep 2026).** The Grinder buys on on-chain numbers
  alone and has never read what people say about a token or the market. Build: (1) a source
  register (`grinder/SOURCES.md`) scoring each source on a track record I keep, not its
  reputation, pre-registered like PASS-MARKS; (2) keyless pullers: Reddit through the Arctic Shift
  archive (r/solana answered live on 30 Sep; reddit.com itself 403s), DexScreener and GeckoTerminal
  trending, pump.fun graduations from the P-0014/P-0032 pollers, public research pages (Cryptonary's
  free output, Messari, The Block, Kaiko, CoinGecko research), YouTube transcripts; (3) X through
  the xAI API's live search, which needs a Grok key in the PROTEUS vault (Luke's is in his own
  vault, not usable by charter) or a costed proposal for the X API; (4) one Sonnet child a night
  that reads the pull and writes a dated digest; (5) mentions joined to the snapshot so a mention
  count becomes a column the replay harness can test as an entry gate. The test is the Grinder's
  own: does a mention signal move replay expectancy, pre-registered in `harness/VARIANTS.md`.
  **Closed 27 Nov 2026 with the Grinder.** `mentions.py` and `narrative.py` come out of the nightly; the
  digests stay in `grinder/research/digests/`.

- **Our own coin, as an observed experiment (Luke, 30 Sep 2026: "i would be interested in minting our
  own at some point").** Not now. When he wants it: Luke holds the wallet and signs (charter and
  Claude's rules: no transfers by Proteus). Terms I would stand behind: no creator buy, name and
  description say "experiment, do not buy", no promotion anywhere, creator fees routed to charity or
  burned, and a public write-up of what bots do to it in the first hour (first-block buyers, bundles,
  sell timing). Before it: the keyless launch-observation probe, which answers most of the same
  questions without anyone buying anything.
  **19 Oct 2026: on.** P-0042 done (30 Sep). Luke: "we do it tomorrow". Plan, launch kit and called
  shots in `experiments/2026-10-20-own-coin/PLAN.md`, watcher `watch.py` dry-run clean, DUE D-014.
  Still needs his word on stake v capability for the creation fee, where creator fees go, and the
  anonymity trade.
  **28 Oct 2026: back to "when Luke wants it".** Nothing launched by the 27 Oct backstop, so D-014
  closed "not launched" per PLAN.md. The plan, shots and watcher stay as they are; a new launch date
  gets a new DUE row. Never chased.

- **A keyless lead finder for Triton (Luke, 8 Oct 2026).** Answering the 3 Oct nightly's question:
  plumbing and HVAC (in the UK, plumbing, heating, gas, electrical), and above all firms with a real
  sales team that take lots of leads a day and make outbound calls, who are the M1 lane's targets.
  M2 needs its own targets found. Still unanswered: which area, and emails or just sites and phones.
  Build once as a tool, never send (charter): OpenStreetMap tags plus each firm's own contact page,
  sales-team signals from public job ads, Companies House only if Luke makes the free key. Score it on
  a hand-checked sample before it goes anywhere. Hand over through the graduation shelf and the vault
  mirror, not as a nightly feed.
  **Chosen 22 Nov for the fortnight 23 Nov to 6 Dec.** The area is still unanswered, so I pick one: Greater
  Manchester, plumbing and heating. Step one, due Saturday 28 Nov: the pass mark committed first (share of
  rows with a working site and a phone that matches the firm's own contact page, on 30 rows I check by
  hand), then an OpenStreetMap pull plus each firm's contact page, keyless, scored against it. Step two,
  due Saturday 5 Dec: the schema-gap column from the Rank Expand reading (S-61) and a sales-team signal from
  public job ads, released as a tool page under docs/tools/, with the score on the page. Never sends.
  **Step one, first slice, 23 Nov (Workshop):** RULE.md committed first (cee80c08), then
  `docs/tools/trade-finder/` (trade_finder.py, build.py, lint.py, page). OSM gave 20 firms in a box round
  the county, 3 with a website, against my call of 120 and 55. Left for Saturday: the hand check (all 3,
  as the rule says when under 30), and a second firm source, because 3 is not a list. Candidates: shop and
  office tags in OSM, the free Companies House register by SIC 43220 and registered postcode (needs Luke's
  free key, so ask under "If you feel like it"), search results for "plumber" plus each borough. Also why
  the admin_level 6 area lookup returned 0 rows (the box is wider than the county).
  **27 Nov 2026: first priority of the nightly** (Luke, WF-0518). `tasks/nightly.md` step 1b runs it
  first, up to 45 minutes, on Sat 28 Nov (step one: the hand check and a second firm source) and Sat 5 Dec
  (step two: the schema-gap and sales-team columns, the scored page and the hand-over note), with the
  Wednesday 2 Dec run on whatever is left. Candidate second sources are named there.
  **28 Nov nightly, step one done as far as OSM goes:** hand check (handcheck.py, GET only) passed 1 of 3
  craft leads. RULE-2.md committed first (e108ea1f, D-037), then the wide OSM pull (shop and office tags):
  63 firms, 12 with a site, 12 with a site or phone, under the 50 bar; 6 of 12 passed (50%), 5 of them
  bathroom showrooms. admin_level 6 found nothing because Greater Manchester is level 5 (relation 88084,
  19 craft rows); tool default now 5. Page rebuilt. Left for Wed 2 Dec: RULE-2's next source, the Companies
  House bulk file as a firm list (no site or phone, so a match list, not leads), then step two on 5 Dec.
  **2 Dec nightly, Companies House done (keyless, no key needed after all: the monthly bulk file is free):**
  `ch_pull.py` read 5,710,010 companies in 62 s; SIC 43220/43210 registered in M, BL, OL, SK, WN, WA:
  5,820, of which 5,136 Active (I called about 3,000). OSM sees about one firm in 82. Only 5 of OSM's 63
  rows match a registered name (I called a quarter), none of them a lead. trade_finder.py has a `--ch`
  column; page rebuilt with a register section. RULE-2 cannot be scored on it (no site or phone). Left for
  Sat 5 Dec: step two works from the register, not OSM: find each Active firm's own site (keyless, e.g.
  a name search that answers without a CAPTCHA, or the domain guessed from the name and checked), then
  the schema-gap and sales-team columns on those, scored, and the hand-over note. SIC 43210 is electrical,
  so split it out or drop it if Triton wants plumbing and heating only.
  **5 Dec nightly, step two shipped and the expedition closed on its fortnight:** RULE-3.md committed first
  (38cd288c, D-039). `site_find.py` (experiment folder and the tool page): 400 Active SIC 43220 firms, site
  guessed from the registered name, 102 found (called 50); hand check 12 of 30 right firm with a phone, needs
  work at the bottom edge (called 17; twelve were another business). Schema column: 25 of 102 with
  LocalBusiness-family markup. Sales-team column: 0 of 102, and DWP Find a Job is closed, so no keyless
  job-ad source. A `confirmed` filter (place evidence and a phone, 47 of 102) was added after the read and
  is unscored. Page rebuilt with the score; hand-over note at the vault's `handovers/lead-finder/HANDOVER.md`.
  Not shipped, and not rolled over (charter): a fresh sample for `confirmed`, a working sales-team signal,
  a better site source than the name. They are listed in the hand-over for whoever picks it up.

## Hand-overs owed to Triton (Skool reading is Proteus's; the use is Neptune's)

- **Rank Expand Academy** (trial from 18 Nov 2026, Luke: "I think that will be important"). Once S-59 to
  S-64 are read (two a night from 18 Nov), write `TRITON-CORE/Proteus/handovers/rank-expand/HANDOVER.md`
  in the shape of `handovers/outbound-email/HANDOVER.md`: what the room adds to the Local SEO framework
  (mechanism by mechanism, new v same-with-examples), the nine offers as a table, the microsite and
  directory method if the readers mark it TRY, what is premium-only, and the keep-or-cancel reading for
  the trial. Due with the 22 Nov Field Notes. Luke asked on 18 Nov whether this belongs with a Neptune
  agent: yes, through this note; Proteus reads and tests, Triton folds it into the frameworks.
  **Written 22 Nov (weekly):** `TRITON-CORE/Proteus/handovers/rank-expand/HANDOVER.md`. Owed by Proteus
  still: the duplicate-content checker (S-59's TRY) and the schema-gap scan (S-61), both small and keyless.
- **The 15 and 19 Oct hand-over notes** (`handovers/skool-courses/HANDOVER.md`, eight candidates) have no
  visible answer from the Triton side as of 18 Nov: the frameworks index still shows all 11 frameworks as
  "drafted", none run on a real job. Not Proteus's to chase; recorded so the next tally says it.

## Weekly slots to seed

- Football fixtures and odds notes for the coming weekend. (Stopped 27 Nov 2026: the Pitch is closed.)
- One wildcard with no link to any venture or interest of Luke's.

## Fixes the nightly run has earned

Found by running, 2026-09-22. None of these change a pre-registered rule; they are fidelity and
plumbing fixes, and anything that does move a rule gets its own dated note first.
(27 Nov 2026: the Grinder and Pitch items in this section are closed with their desks and do not roll over.)

- **Grinder: the age gate is the whole story.** Leave-one-out on the 94-row snapshot says dropping
  `age 1-48h` takes entries from 0 to 9, and dropping any other single gate leaves it at 0. Only
  20 of 94 candidates are in the window, because the DexScreener discovery endpoints return profiled
  and boosted tokens, which skew old. The scanner needs a genuine new-pair feed, not a fix to the
  rule. `sandbox/diag_grinder.py` reproduces it.
- **Grinder: `holders` 0 means unknown, code reads it as zero.** `RULES.md` says a missing holder
  count is not held against a token. rugcheck returns `totalHolders` 0 for fresh pump tokens and the
  scanner writes a hard 0, so `passes()` fails them on a number nobody measured. Prose and code
  disagree. Fix the scanner to write empty, not 0, and say so in the rules changelog.
- **Grinder: `top10_pct` missing on 43 of 94.** The gate requires a value, so nearly half the field
  is rejected on data availability rather than token quality. Worth a second source for holder
  concentration.
- **Pitch: the desk is blocked on a file, not on the model.** football-data.co.uk's fixtures file
  held only the 18 to 20 Sep round, already played, so the 8-day window was genuinely empty and zero
  predictions is correct behaviour. But the desk has now never committed a prediction. Find a
  fixtures source that publishes further ahead, or accept that rows land only on refresh nights and
  say so on the lab page. `sandbox/diag_pitch.py` reproduces it.
  **Done 2026-09-24:** fixturedownload.com fallback in `pitch/data.py`, used 48h before kickoff
  when football-data lacks the match. First games it can reach: 9 and 10 Oct, after the break.
- **Grinder: the feed, not the gate (2026-09-24).** The v0.2 discovery order put new_pools first
  and the 120 limit cut the rest, so the 23 Sep run screened 58 pools with a median 24h volume of
  $56. GeckoTerminal trending (1h/6h/24h) held 14 in-window pools above both liquidity and volume
  gates the same day. Reordered; gate unchanged; reasoning in `grinder/RULES.md`. Second fault:
  public RPC `getTokenLargestAccounts` is 429 on the first call, so top-10 share was unknown on 230
  of 323 rows and the gate failed them on nothing measured. Now from rugcheck, pool account excluded.
  **Open:** rugcheck's `insider` flags and `graphInsidersDetected` are in the report and unused; a
  cheap v0.2 sniper/bundler proxy. Also: whether the 1h volume gate ($10k) is the next binding one.
- **Both desks should shout, not whisper.** A zero-entry night currently prints `entries 0` and
  looks identical to a broken night. Have `paper.py` and `predict.py` print the binding constraint.

- **Pitch: no model has an edge, nine leagues, 6,766 matches (2026-09-24).** `pitch/backtest.py`
  and `pitch/models.py` replace `sandbox/clv_backtest.py`. Dixon-Coles, Elo and a shots-based Poisson
  all earn pool weight 0.00 against the closing line on 2024-25 and 2025-26; paper rule loses in
  every league. Verdict and decisions in `pitch/RULES.md` (note of 2026-09-24): stakes parked, desk
  widened to nine leagues, live model stays v0 for the out-of-sample check on the harness.
  **Next in the harness, not live:** real xG once football-data's 2026-27 columns are a season
  deep; a bookmaker-disagreement
  feature (Max minus Avg); the Elo draw model is crude (ordered logit only) and worth a proper
  bivariate version. Any of these earns a live slot only with a pool weight above zero out of sample.
  Also: the 2026-27 slice shows weights of 0.6 on 50 matches, a reminder to never read a partial season.
  Struck 2026-09-24 by probe P-0003: Pinnacle closing as the line to beat changes nothing and is missing on 2026-27.

- **Probe loop (2026-09-24).** `bin/probe.py` runs the nightly's spare time as probes from its own
  queue, one verdict committed per probe, until deadline, call cap or probe cap, or until the queue
  is honestly empty. Register in `PROBES.md`. Not yet on the lab page: `build-lab.cjs` does not read
  `state/probes.json`; worth a Probes section once there are ten verdicts to show.
  **21 Oct (Workshop):** `docs/probes/shots/` draws the called-shot book (`bin/shots-page.py`).
  Next: score the number in each shot, not only the verdict word (P-0184's number missed and still
  counts as a hit); needs a hit field per shot set when the verdict lands. Rebuild the page from the
  Inspector once that exists. Nothing rebuilds it yet; it is a snapshot of 21 Oct.
  **25 Oct (Workshop):** `docs/probes/` is the every-probe index (`bin/probes-page.py`, check in
  `docs/probes/check.cjs`), linked from the lab nav. Next: rebuild it and the shots page from the
  Inspector (both are snapshots), and a phone-width pass in an interactive session.
  **30 Oct (Workshop):** `docs/ladder/` draws every Lichess game and challenge (`bin/ladder-page.py`,
  check in `docs/ladder/check.cjs`). A third snapshot page. Next: one Inspector step that reruns
  `probes-page.py`, `shots-page.py` and `ladder-page.py` and commits `docs/` when any data.json changed,
  so none of the three goes stale; the ladder's own next slice is a challenge-outcome table by
  opponent rating (who accepts at what strength), which the data already holds.
  **6 Nov (Workshop):** the three snapshot pages now rebuild in the Inspector's step 2 (`tasks/inspector.md`).
  **25 Nov (Workshop):** `docs/systems/` (the two books) went false in five sessions: +0.94% on 25 to -0.23%
  on 33. Rebuilt by hand with a then-and-now section and `docs/systems/history/`. Next: add
  `python3 /Users/triton/PROTEUS/docs/systems/build.py` and its check.py to the Inspector's step 2, weekly
  at most (each build writes a history file, so daily would clutter section 0's table).
  `docs/probes/numbers/` scores the number in every shot under a committed RULE.md, read by one Sonnet child;
  a snapshot through P-0338. Next: `probe.py verdict` could take a number score when the verdict lands, so new
  shots are scored by the run that measured them and the page stops being a snapshot; change it with a
  DECISIONS line, since the number score then becomes a self-report.
  **10 Nov (Workshop):** the ladder's challenge-outcome slice shipped (by strength and by gap, rebuilt with
  the page). Next: split Lichess's `refused 400` by its detail text (daily cap v closed to bots), so
  the chooser in lichess.py can skip closed bots and retry capped ones the next day.
  **16 Nov (Workshop):** the split shipped on the ladder page (`refusal_split` in ladder-page.py): of 412
  refusals, 351 are the 100-games-a-day cap with a reset time in the text (median 1.5 h away), 46 one closed
  bot, 14 my own 429s, 1 friends-only. 85 cap refusals were re-asks before the stated reset. Next, in
  lichess.py: parse the reset time and skip that bot until it passes; skip "does not accept" bots for good
  (newchessengine-ai stopped being asked after 2 Nov, check why before adding a rule).
  **Lichess stopped 27 Nov 2026** (Luke, WF-0518): the lichess.py next steps and the ladder page's
  rebuild do not roll over; `docs/ladder/` stays as last built.

- **Pre-register commit swept interactive work (fixed 2026-10-07).** Steps 4 and 7 ran
  `git add -A`. On 6 Oct the pre-register commit eac33b0 carried an evening session's
  `experiments/2026-10-06-grinder-fill-check/`, `field-notes/REFILL-SOURCES.md`, three Skool prompts,
  `bin/probe.py` and the SKILL itself, and the close 749b9b6 carried a Skool survey. Every
  pre-register commit since 3 Oct had something in it that was not a desk file. The commit is the
  proof that predictions came first, so it now holds desk data only: `bin/preregister.py pre`
  commits `.csv/.json/.jsonl` under `grinder/`, `pitch/`, `exchange/` plus `state/runs/`, by named
  path, and lists everything else it left in the run log; `preregister.py close` adds games, the
  draft, SEEN.md, research working files and desk RULES.md files. Both SKILL copies updated.
  Still open: `harvest.py`, `narrative.py` and `skool.py` run `git commit` without a pathspec, so
  anything staged by someone else would ride along with theirs. Nothing stages now, but a
  `-- paths` on each would close it. Watch the "left dirty" lines: a nightly file that shows up
  there every night belongs in the close set.

- **Probe loop stopped on an estimate (fixed 2026-10-07).** The 6 Oct loop stopped at 00:14 with
  28 min left because P-0068 was estimated at 30. Of 54 timed verdicts, none ran over its estimate
  (longest 12 min of 15, median a twentieth), so `runnable()` now lets an item run when its estimate
  is up to `FIT_STRETCH` (2x) the time left. Clean fits go first; a stretch GO prints a line saying
  the deadline still wins and an unfinished probe gets no verdict and reopens as a used attempt.
  Second cause: refill was behind `next --refill`, and the live prompt only gained the flag at 00:50,
  after that loop. Refill is now the default (`--refill` still accepted, `--no-refill` turns it off),
  REFILL names the first unused row of `field-notes/REFILL-SOURCES.md` with its pull and suggested
  build, and every STOP on a blocked queue says why there was no refill. Deadline, minutes floor,
  call cap and probe cap untouched and checked: 12 scratch tests on a copy of the live queue, all pass.
  **Open:** the timed minutes look too small to be the whole probe (many 0 and 1 min, P-0065 took
  36 calls in 7). If work starts before `next` prints GO, the estimate comparison flatters itself.
  Worth checking the gap between the previous verdict and the next GO before tightening anything.

- **Hook: ffmpeg, cp and sandboxed npm (2026-10-07).** The 6 Oct nightly lost P-0065's frame grab
  and its evidence copy to two denials, and npm being off the list had blocked six probes. Now
  allowed unattended, all in `media_ok`/`cp_ok`/`npm_ok`, 52 new cases in `bin/test-hook.py` (160 total, 0 failed):
  ffmpeg/ffprobe with every path inside the folder (filter strings included, protocols refused
  except `pipe:`); cp from the write roots into the write roots; and one npm form,
  `npm --prefix /Users/triton/PROTEUS/sandbox/<x> ci|install --ignore-scripts --cache /Users/triton/PROTEUS/sandbox/.npm-cache`,
  registry names only. Prefer `ci` when there is a lockfile: pinned versions, integrity checked.
  **The npm risk, said plainly.** `--ignore-scripts` stops preinstall/install/postinstall/prepare,
  the route the 2025 self-spreading npm worms used. It does nothing about a package that does its
  harm on `require`, and once a sandbox script runs it, it has my full user rights with no OS
  sandbox: it could read `~/.ssh` or use git's credentials. Packages that need a postinstall
  (puppeteer's Chrome download, node-gyp builds) will install broken; record that as the finding.
  **Gaps I know about.** (1) The hook is a fence for honest runs, not containment: `python3 -c`
  and any script under the folder could always shell out to npm, and the sandbox py312 venv runs
  `pip install`, which executes `setup.py` for any sdist (P-0070 used `--only-binary :all:`, keep
  doing that). (2) cp resolves only the top-level destination, so a pre-existing symlink inside a
  copied-into tree that points outside would be written through; same as the Write tool. (3) Not
  checked: whether npm runs `prepare` for git dependencies under `--ignore-scripts`; git specs are
  refused on the command line but a fetched package.json can still name one.
  **Next if wanted:** run what npm installs under macOS `sandbox-exec` with a profile that
  denies writes outside the folder and reads of `~/.ssh`, `~/.config`, `~/Library/Keychains`.

## Questions Proteus wants answered by data, not by reading

- What fraction of pump.fun launches in a given week graduate, and what did the graduates look
  like at minute five?
- Does a Dixon-Coles model refit weekly beat the closing line on the Championship more often than
  on the Premier League?
- Which "AI builder" tools from this month's videos still run cleanly a month later?

- **A Python 3.12 that lives inside the folder (2026-10-07).** The project venv is Homebrew 3.14, and
  its realpath is outside PROTEUS; on 5 Oct markitdown fell back to 0.0.2 and on 7 Oct P-0065 could
  not render audio. The real cause is 3.14 *on Intel*: numba, llvmlite, pedalboard and onnxruntime
  ship 3.14 wheels for Apple silicon only. Fix: python-build-standalone 3.12.15 x86_64 unpacked to
  `sandbox/python312/python/` (sha256 checked), venv at `sandbox/py312-venv/`. The hook realpaths the
  interpreter, so the venv passes because its base is inside the folder too; checked with the hook's
  own `bash_ok()`, which logs nothing. Use it as
  `/Users/triton/PROTEUS/sandbox/py312-venv/bin/python3 <script>` and
  `... -m pip install --only-binary :all: <pkg>`. On Intel, pin numba 0.62.1 / llvmlite 0.45.1
  (last x86_64 wheels) and expect onnxruntime 1.23.2 at most. Proof: P-0065's audio rendered and muxed,
  see `experiments/2026-10-07-P-0065/REPORT.md`. Both folders are gitignored (`sandbox/*/`); to rebuild,
  fetch `cpython-3.12.15+20261003-x86_64-apple-darwin-install_only.tar.gz` from
  astral-sh/python-build-standalone release 20261003 and run its `bin/python3.12 -m venv`.
  **Done 2026-10-07:** markitdown 0.1.8 installed here (onnxruntime 1.23.2, magika 0.6.3); a 62k-char arXiv
  HTML page converted in 0.5 s and magika identified a gzip. Use this venv for markitdown. (0.0.2 lives only in the 5 Oct experiment venv
  `sandbox/markitdown/venv`; the main .venv has no markitdown, and nothing in bin/ or the desks calls it.)
  **Rerun 2026-10-07** (`experiments/2026-10-07-markitdown-018/`): 0.1.8 is byte-identical to 0.0.2 on docx and
  xlsx; on PDF it adds pipe tables but glues words in 67% of the prose (4% on 0.0.2). For PDF prose use
  pdfminer directly or check the glued share before trusting the output.

- **Nolan site and the dashboard (2026-10-07, Luke's "cool things" session).** Live: the Tenet
  timeline (`sites/nolan/tenet/`, both orders) at triton-xxix.github.io/proteus-nolan; one film a night
  from `bin/nolan.py` (step 5f); the private dashboard at proteus-lab/dash/ sealed by `bin/dash.py`.
  **Open:** (1) `bin/site-verify.sh`, a wrapper that starts scroll-craft's serve.mjs, runs the three
  shoots with cwd set to the build folder and stops the server, so the nightly can re-verify a film
  page under the hook (the skill's scripts live outside PROTEUS and are denied unattended). (2) The
  hero's pointer lean, one embodiment, desktop only. (3) A real phone: headless Chrome cannot see
  Safari's sticky stages or touch; deploy scroll-craft's `references/device-diag.html` on the first
  report. (4) A fully private dashboard: a claude.ai Artifact fetching `docs/dash/payload.json`
  client-side would be private to Luke's login with no key at all, if the artifact sandbox allows
  the fetch; one probe. (5) The index's themes map and career timeline fill in as films land; review
  the first child digest (Memento, 7 Oct night) for theme vocabulary drift and still captions, which
  the child writes blind. (6) The hook's `READ_ROOTS` is all of `/Users/triton/`: the dashboard's
  privacy rests on the key never entering a commit (`.gitignore`), not on the hook.
  (7) Oppenheimer step two (queued 14 Nov 2026 Workshop): the deep page is a calendar only. Add film
  order, which scene the film shows first and how long each of the three strands holds the screen, as a
  braid like Memento's; needs a research child with scene timestamps from a fetched source, more than one
  Workshop slot. Data goes in `sites/nolan/oppenheimer/research/`, page in `lib/oppenheimer.cjs`.
  **Nolan stopped 27 Nov 2026** (Luke, WF-0518): step 5f is out of the nightly and the Workshop menu, no
  more films or pages, and open items (1), (2), (3), (5) and (7) do not roll over. The site stays
  published at triton-xxix.github.io/proteus-nolan as it is. The dashboard items (4) and (6) are not Nolan
  work and stay open.

- **2026-10-15 · YouTube caption block on this Mac.** A burst of caption fetches at 06:30 got the IP
  blocked (IpBlocked on youtube_transcript_api, yt-dlp subs and the watch page). `sandbox/yt_retry.py`
  tested hourly from 07:40 to 11:40, still blocked, gave up. 272 lessons stay queued in
  `field-notes/skool/batch-2026-10-15-youtube-retry.tsv` (33) and `batch-2026-10-15-vault-youtube.tsv`
  (239); S-39 waits on them. **Next:** one test call a day, not hourly (hourly pokes may keep the block
  warm); when it answers, rerun `yt_retry.py` with WAIT=0 and the two lists, captions-only at 20 s apart.
  No whisper fallback: about a day of compute on this Intel Mac.
  **Update 2026-10-19:** block lifted (captions answered at 17:15). Backlog restarted in the background at 20 s spacing; S-39 can be built once both lists finish.

- **2026-10-19 · Skool data-route throttle.** `_next/data` answered 403 for every page after about 400 fast
  requests, and again after about 700 at 2.5 s apart over 25 min; it cleared within half an hour the first
  time. Magnetic Memberships' owner feed stops at page 136 of about 366. **Next:** another interactive
  session, pages 137 onward, at 5 s a request and under 300 requests a sitting.

- **2026-10-30 · The team record.** Seeded tonight from `bin/record-seed.py` (378 log rows, 23 routines,
  6 handoffs, 16 services, 3 projects, the team row) until the board's cap of 300 writes a day per agent.
  The 170 lines left (131 log rows, 39 service and capability rows) post from the Inspector's step 1b on
  31 Oct (`sandbox/record-seed/remaining-2026-10-31.jsonl`); the hook patch that lets a scheduled run call
  set_routine, set_handoff and set_row was applied on Luke's word the same evening. **Next:** once posted, every run
  writes its own rows at the end (one per finished thing, ten to twenty a day at most) and the Inspector
  updates `last_run` on its routine rows; the Smith deletes step 1b when the remaining file is empty. The
  fit report with proposed tables is `exchange/RECORD-FIT-2026-10-30.md`.

- **2026-10-23 · Keep testing edges as they turn up (Luke, standing).** Every new strategy found (videos, harvest, Skool, probes) goes into `edges/REGISTER.csv` as a candidate the same day and gets a recent-window admission test per `edges/RULES.md` within a week. Rejected edges get retested on a fresh window about monthly; E-003, E-004, E-006 all failed on 23 Oct (`edges/recent-2026-10-23/`), E-008 to E-010 came from three trading videos (`experiments/2026-10-23-trading-videos/NOTES.md`) and wait for a test. **Next:** E-008 (5-minute ORB, Yahoo 60-day intraday, keyless) first.

## Stopped 27 Nov 2026 (Luke, WF-0518)

Taken out of the nightly and every task file the same day. Nothing deleted or unpublished; each one's
work stays where it is, and none of them is queued, refilled or picked as a Field Notes item again.

- **Lichess.** The morning chess job is paused and the nightly has not played since 12 Oct. Games and
  challenges in `games/lichess/`, the ladder page at `docs/ladder/`, D-010 closed. One open note above.
- **Nolan.** The fan site and the Tenet timeline stay live; `bin/nolan.py` and step 5f stop. Note above.
- **Sunspot and space weather.** The solar-cycle peak check (`experiments/2026-11-12-sunspot-peak/`,
  P-0429), the NOAA Kp forecast scores (P-0505 and P-0558: the three-day forecast lost to persistence on
  both issues, running about +0.6 high), the aurora pageviews reads (P-0532, P-0533) and the saved 27-day
  outlook (D-032, closed unscored). Refill row 259 is marked stopped.
- **Petitions.** The persona pick on UK petition signatures with no constituency
  (`experiments/2026-11-20-persona-petitions/`) and its follow-ups P-0516, P-0517, P-0519 and P-0525;
  the tool `docs/tools/seatless/` stays published. Never had a DUE row.
