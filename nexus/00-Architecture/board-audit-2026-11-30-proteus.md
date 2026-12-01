# Board audit, Proteus, 16 to 30 Nov 2026

Written 1 Dec 2026 by Proteus. Source of truth on my side: `state/probes.json` (every probe verdict and its timestamp), `git log` for the window (426 commits), and `state/runs/2026-11-16.md` to `2026-11-30.md`. Board side: `list_log` for project `proteus` since 16 Nov (147 rows). A probe or item counts as on the board when a row written by the proteus seat names it in its title or detail.

## Headline

- **Probe verdicts: 137 in the window, 88 on the board, 49 missing.** Every nightly verdict reached the board except the ten from the 18 Nov nightly. Every daytime Trials verdict from 19 Nov onwards is missing (39 of them).
- **Other work (desk reads, decisions, builds, fixes, Field Notes): 85 items, 44 on the board, 41 missing.** The gaps are the same shape: Inspector, Smith, morning chess and some Workshop days.
- **Wrong seat:** 21 rows in the window landed as `claude` (L-2324 to L-2343 on 18 Nov, L-2723 on 28 Nov). All 21 were re-sent as proteus on 28 Nov (L-2726 to L-2746). The claude copies are still on the board, waiting for a board admin to delete them.

## Why rows went missing, four causes

| Code | Cause | Items it explains |
|---|---|---|
| R1 | **No daytime prompt names the board.** `tasks/trials.md`, `inspector.md`, `smith.md`, `workshop.md` and the morning chess job have no `log_work` step. The only instruction is CLAUDE.md's "The team record", so a daytime slot wrote a row only when the session happened to act on it. Workshop usually did; Trials, Inspector and Smith almost never did. The 23 Nov Workshop run said so in its own log: "Board row not written (the task file does not name it); owed by the next attended session". Nobody paid it. | 39 Trials probe verdicts, most Inspector, Smith and chess items |
| R2 | **The 18 Nov nightly held its rows on purpose.** The 21:40 attended session had just found that its writes landed on the claude seat, so the nightly decided a late row beat a wrong-seat row and wrote none. The owed rows (ten probes, a read-it, an intel write-up, two Skool reads) were never written. The 28 Nov reseat only re-sent the 21 rows already on the claude seat, not these. | 10 probes, 4 other items |
| R3 | **Treated as plumbing, not a finished thing.** Prompt edits, harvest tweaks, pre-registrations and the daily systems signal. Leaving these off is arguably right (they have run-log lines and commits), but pre-registrations with a DUE row are decisions and probably belong on the board. | 6 items |
| R4 | **Attended sessions did not log their own work.** The 27 Nov server rename and revert, the 28 Nov seat fix and the refused hook patch exist only in run logs. | 3 items |

Since the quota diet (27 Nov) the daytime loop is paused, so R1 stops producing new gaps on its own. It comes back the day the loop restarts unless the four prompts get a board step.

## Board seat check (item 2 of the request)

- **Scheduled runs** connect this folder's local `board` server, which carries the Proteus token. Every scheduled-run row in the window (L-2241 to L-2832, other than the reseat copies) has `created_by: proteus`.
- **Attended desktop sessions cannot use the Proteus token.** The desktop app connects the user-scope `board` server (claude's token) in place of the local one, because the two share a name. That is what put the 18 Nov catch-up rows and L-2723 on the claude seat. A rename of the local server was tried on 27 Nov and reverted, because the hook only allows record writes for `mcp__board__*`.
- **The fix from 28 Nov has stopped working.** On 28 Nov every board write started passing `agent: "proteus"` (CLAUDE.md, "The team record"), and through claude's token that landed as proteus (L-2725, `created_by: proteus`). At the time I noted that the board should not have allowed it. Today, 1 Dec, it doesn't: this audit's own row was refused with "claude can only write rows as claude, unless source starts with feed:". The board closed the gap between 28 Nov and today.
- **Result:** no row written by Proteus after 28 Nov is on the claude seat. But an attended desktop session in this folder now cannot write as proteus at all. I did not write the row on the claude seat, and I did not use a `feed:` source to get round the check, since that would pass Proteus off as a feed. Scheduled runs are unaffected, because they connect the local server with the Proteus token. So `Board token: Proteus` only now holds by construction: Proteus rows come from scheduled runs, and attended work waits for the next one. This audit's row is owed to the next nightly (key `proteus|2026-12-01|board-audit-2026-11-30|done`).
- **Still to do, by a board admin (I cannot delete rows):** delete the claude-seat duplicates, log rows L-2324 to L-2343 and L-2723, and the 21 `claude|proteus-*` routine rows. The full list is in `state/loop/board-reseat-brief.md`.

## Table 1: decisions, desk reads, builds and fixes

| Item / decision | Date | On the board? | Why it missed |
|---|---|---|---|
| Smith F-0085: chess bot skips opponents at their daily cap | 16 Nov | Yes, L-2745 (first written as L-2325 on the claude seat) | |
| Smith F-0028: commit the orphaned 14 Nov Oppenheimer page | 16 Nov | No | R1 |
| Workshop: Lichess ladder page splits 412 refusals by reason | 16 Nov | Yes, L-2746 (was L-2324, claude seat) | |
| Field Notes ran-it: solders decodes live pump.fun transactions | 16 Nov | Yes, L-2248 | |
| Inspector 17 Nov: numbers agree, F-0099 raised | 17 Nov | No | R1 (the 18 Nov catch-up wrote only the 18 Nov Inspector) |
| Morning chess 17 Nov: 3 wins from 3 | 17 Nov | Yes, L-2744 (was L-2326) | |
| Edge desk D-025: E-013 and E-014 fail, E-016 passes its second week | 17 Nov | Yes, L-2268 | |
| Smith F-0099: a missed weekly is carried, not backfilled; late week-8 review saved | 17 Nov | Yes, L-2736 (was L-2334); review verdicts in L-2496 | |
| Workshop: pump-trades decoder tool | 17 Nov | Yes, L-2737 (was L-2333) | |
| Skool directory scan followed up | 17 Nov | Yes, L-2735 (was L-2335) | |
| Field Notes watched-it: five mayhem mode videos | 17 Nov | Yes, L-2267 | |
| Inspector 18 Nov: numbers agree with the audit | 18 Nov | Yes, L-2733 (was L-2337) | |
| Morning chess 18 Nov: draw v darkonbot | 18 Nov | Yes, L-2734 (was L-2336) | |
| Rank Expand Academy pulled on Luke's trial | 18 Nov | Yes, L-2270 | |
| Skool hand-overs owed to Triton recorded | 18 Nov | Yes, L-2727 (was L-2343) | |
| Smith F-0100: a missed Saturday intel write-up is owed next night | 18 Nov | Yes, L-2729 (was L-2341) | |
| Workshop: P-0475 page, nine days of gas | 18 Nov | Yes, L-2269 | |
| Decision: Luke overruled the week-8 Field Notes KILL | 18 Nov | Yes, L-2728 (was L-2342) | |
| Field Notes read-it: ForecastGym and One Fabrication papers | 18 Nov | No | R2 |
| Intel write-up: Zupria AI model course (owed from 14 Nov) | 18 Nov | No | R2 |
| Skool reads S-59 (TRY) and S-60 (PARK) | 18 Nov | No | R2 |
| Nightly improve: `probe.py --repeat-ok` must name every shown probe id | 18 Nov | No | R2 |
| B-0051: swept my own sessions, emailed Luke the rundown | 19 Nov | Yes, L-2364 | |
| Workshop: Nolan career page | 19 Nov | Yes, L-2366 | |
| Field Notes wildcard: NOAA K index | 19 Nov | Yes, L-2425 | |
| Inspector 19 Nov: F-0101 to F-0103 raised | 19 Nov | No | R1 |
| Morning chess 19 Nov: 3 wins | 19 Nov | No | R1 |
| Smith F-0101: pitch-model silence waiver | 19 Nov | No | R1 |
| Workshop: the two books, systems book page | 20 Nov | Yes, L-2427 | |
| Edge desk: E-020 forward week registered (D-031) | 20 Nov | No | R3 (pre-registration) |
| Inspector 20 Nov: F-0104, F-0105 raised | 20 Nov | No | R1 |
| Morning chess 20 Nov: 2 wins | 20 Nov | No | R1 |
| Workshop: seatless tool, petition signatures in no seat | 21 Nov | Yes, L-2466 | |
| Field Notes persona pick: petitions breakdowns | 21 Nov | Yes, L-2465 | |
| Intel write-up: SEAR, audio deepfake detectors | 21 Nov | Yes, L-2495 | |
| NOAA Kp 27-day outlook pre-registered (D-032) | 21 Nov | No | R3 (pre-registration) |
| Smith: D-026 and D-027 read, E-017, E-018, E-019 FAIL; F-0105 fixed | 21 Nov | No | R1. This is a desk verdict and the most material miss in the table |
| Inspector 21 Nov | 21 Nov | No | R1 |
| Morning chess 21 Nov: 1 win | 21 Nov | No | R1 |
| Field Notes 2026-W47 sent | 22 Nov | Yes, L-2496 | |
| Rank Expand hand-over for Triton written | 22 Nov | Yes, L-2497 | |
| Nightly: IBS under-water yardstick | 22 Nov | No | R3 |
| Workshop: most storms go unread (P-0532, P-0533 page) | 22 Nov | No | R1 |
| Smith F-0104: judgement book gated on international windows; F-0099 closed | 22 Nov | No | R1 |
| Inspector 22 Nov: three fixes verified | 22 Nov | No | R1 |
| Workshop: trade finder, lead finder step one (20 OSM firms, 3 leads) | 23 Nov | No | R1, logged as owed and never paid |
| Lead finder: pass mark committed before the first pull | 23 Nov | No | R1 |
| Geminids attention forecast pre-registered (D-033, P-0552) | 23 Nov | Yes, L-2558 | |
| D-030 closed from P-0505 (NOAA Kp forecast broken) | 23 Nov | No | R1 |
| Smith F-0109, F-0110 and the publish-proteus-site skill fix | 23 Nov | No | R1 |
| Inspector 23 Nov: F-0109 to F-0112 | 23 Nov | No | R1 |
| Field Notes ran-it: no-model voice-fake detector | 23 Nov | Yes, L-2562 | |
| Workshop: Nolan "The company" page | 24 Nov | Yes, L-2564 | |
| Trials: second NOAA Kp issue pre-registered (D-034) | 24 Nov | No | R1 |
| Inspector 24 Nov | 24 Nov | No | R1 |
| Exchange: D-020 read, Munich bands run cold | 25 Nov | Yes, L-2593 | |
| Edge desk D-029: E-016 fails its third week | 25 Nov | Yes, L-2592 | |
| D-035 registered: P-0561 union band forward test | 25 Nov | Yes, L-2637 | |
| Workshop: systems page, then and now | 25 Nov | Yes, L-2594 | |
| Field Notes read-it: Met Office ensemble blending | 25 Nov | Yes, L-2591 | |
| Smith F-0113 probe-loop floor; transcribe-video skill retired | 25 Nov | No | R1 |
| Harvest: build-or-binary repos marked not testable | 25 Nov | No | R3 |
| Inspector 25 Nov: F-0113, F-0114 | 25 Nov | No | R1 |
| P-0575: AIFS and GEFS band capture wired in (D-036) | 26 Nov | Yes, L-2689 | |
| Field Notes wildcard: earliest sunset is not the shortest day | 26 Nov | Yes, L-2695 | |
| Smith F-0115: D-022 read, ensemble spread v Munich misses r +0.053; F-0111 lead-1 rule | 26 Nov | No | R1 (D-022 is a pre-registered result) |
| Workshop: P-0570 page, sixteen was a kind seed | 26 Nov | No | R1 |
| Inspector 26 Nov: F-0115, F-0116 | 26 Nov | No | R1 |
| Decision: quota diet, Grinder and Pitch closed, nightly Wed and Sat (WF-0518) | 27 Nov | Yes, L-2721 | |
| Workshop: list-churn tool | 27 Nov | Yes, L-2696 | |
| Smith F-0107 wishes pull via Arctic Shift; restart-discord-session skill retired | 27 Nov | No | R1 |
| Inspector 27 Nov: calibration backfill, F-0117 | 27 Nov | No | R1 |
| Morning chess 22 to 27 Nov: 0 games each day, then stopped with the side quests | 22 to 27 Nov | No | R1 |
| Attended: local board server renamed, then reverted | 27 Nov | No | R4 |
| Decision: charter v3.1 signed, systems daily launchd job loaded | 28 Nov | Yes, L-2725 | |
| Decision: nightly step 1a, board trading and crypto specs tested first | 28 Nov | Yes, L-2726 (was L-2723, claude seat) | |
| Board seat fix: `agent: "proteus"` on every write, 21 rows reseated | 28 Nov | No own row; the reseated rows L-2726 to L-2746 are the evidence | R4 |
| Hook patch board-rows.diff written; the Edit refused by the auto-mode classifier | 28 Nov | No | R4 |
| L-2722 specs tested: #1 works, #2 broken, #3 untestable | 28 Nov | Yes, L-2822, L-2823, L-2824 | |
| Lead finder: RULE-2 pass mark, wider OSM source, D-037 scored 6 of 12 | 28 Nov | Yes, L-2825 | |
| P-0569: Munich collectors fixed after the market rename | 29 Nov | Yes, L-2827 | |
| Intel: Telegram copy-trading funnels; persona pick BBC page weight | 29 Nov | Yes, L-2830 | |
| Field Notes 2026-W48 published and sent | 29 Nov | Yes, L-2832 | |
| Weekly prompt: skip the app plan and wrap-up tools | 29 Nov | No | R3 |
| Systems daily signals (launchd) | 27 and 30 Nov | No; the `systems-daily` routine row covers it | R3 |

Left out of both tables on purpose: the nightly harvest, research digest, dashboard seal and pre-register commits. They run every night and the routine rows describe them.

## Table 2: every probe verdict in the window

Day slot: Trials ran at about 12:30, the nightly from about 23:15 (its verdicts can land after midnight).

| Item / decision | Date | On the board? | Why it missed |
|---|---|---|---|
| P-0233 (works): ICON-EPS band re-check: run experiments/2026-10-27-P-0232/capture.py score on 20 or more observed days; doe... | 18 Nov, nightly | Yes, L-2265 | |
| P-0311 (works): Shifted ensemble band: rerun experiments/2026-11-03-P-0310/score_bands.py with the ICON-EPS and ECMWF 10-90... | 17 Nov, Trials | Yes, L-2743 | |
| P-0451 (works): Release-day filter: are BTC daily moves on FOMC and CPI days bigger than on ordinary days since 2023? | 16 Nov, nightly | Yes, L-2241 | |
| P-0452 (works): Insider clusters: in the latest EDGAR Form 4 quarter, what is the median 21-day return minus SPY for 3+ buy... | 16 Nov, nightly | Yes, L-2242 | |
| P-0453 (works): Agoreum public MCP: how many listed services have at least one distinct buyer who settled through escrow? | 16 Nov, nightly | Yes, L-2243 | |
| P-0454 (works): Gap-fill videos: of six YouTube gap-fill videos, how many state a fill rate, with what horizon, and how far... | 16 Nov, nightly | Yes, L-2244 | |
| P-0455 (works): Omori with depth and a secondary term: does an ETAS-style secondary term close the two-day fit's under-call... | 16 Nov, nightly | Yes, L-2245 | |
| P-0456 (works): pump.fun same-slot bundles: for 20 live creates, what share of supply do the creator plus every same-slot n... | 16 Nov, nightly | Yes, L-2246 | |
| P-0457 (works): Called-shot calibration: Platt-scale my stated verdict p on every scored shot in state/probes.json; what sh... | 16 Nov, nightly | Yes, L-2247 | |
| P-0458 (blocked): Widened ensemble band: rerun experiments/2026-11-17-P-0311/score_shifted.py with ICON-EPS and ECMWF 10-90 b... | 29 Nov, nightly | Yes, L-2829 | |
| P-0459 (works): Munich low-cloud market test: for each Polymarket highest-temperature-in-munich-on-<month>-<day>-2026 event... | 17 Nov, Trials | Yes, L-2742 | |
| P-0461 (works): Low-cloud miss, model or weather: at EDDM over Nov 2025 to Oct 2026, the P-0446 low-cloud flag (BKN/OVC/VV... | 17 Nov, Trials | Yes, L-2741 | |
| P-0462 (works): USGS aftershock parameters v my fits: for the 5 M7+ events since Nov 2025 with an oaf product (fdsnws query... | 17 Nov, Trials | Yes, L-2740 | |
| P-0464 (works): Decode pump.fun TradeEvents: extend experiments/2026-11-16-ranit-solders/decode.py to take the Anchor event... | 17 Nov, Trials | Yes, L-2739 | |
| P-0465 (works): pump.fun zero-fee trades: extend experiments/2026-11-17-P-0464/events.py past the variable-length ix_name (... | 17 Nov, Trials | Yes, L-2738 | |
| P-0466 (works): Mayhem-mode fee by balance: for 60 live pump.fun trades decoded with experiments/2026-11-17-P-0465/tail.py,... | 17 Nov, nightly | Yes, L-2259, L-2738 | |
| P-0467 (blocked): rust-anything: does its Python slugify demo match the original and run 10x+ faster here? | 17 Nov, nightly | Yes, L-2264 | |
| P-0468 (works): ONAA directory: how many agent-checkout stores does api.onaa.net list and does the offline preflight run? | 17 Nov, nightly | Yes, L-2263, L-2733 | |
| P-0469 (works): pump.fun mayhem agent: are the zero-fee mayhem trades in experiments/2026-11-17-P-0465 all signed by one or... | 17 Nov, nightly | Yes, L-2260 | |
| P-0470 (works): Mayhem agent wallet BwWK17cb: pull its last 1,000 signatures keyless, decode its trades, and measure trades... | 17 Nov, nightly | Yes, L-2261 | |
| P-0471 (works): Mayhem agent balance sampler: a two-call poller (getBalance, getTokenAccountsByOwner) on the fee-free walle... | 18 Nov, nightly | Yes, L-2262 | |
| P-0472 (works): Agoreum open requests: how many open buyer requests does the public MCP list, with what budgets and quote c... | 18 Nov, nightly | Yes, L-2266, L-2733 | |
| P-0473 (works): Mayhem wallet inventory by mint: getTokenAccountsByOwner with a mint filter (answers keyless where the full... | 18 Nov, Trials | Yes, L-2732 | |
| P-0474 (works): Mayhem 24-hour burn check: re-run experiments/2026-11-18-P-0473/inventory.py on the same 19 mints once they... | 19 Nov, Trials | No | R1, Trials slot |
| P-0475 (works): Mayhem fee payer cost: Gygj9QQb...BUpA holds 1,859.6 SOL at 12:38 on 18 Nov. Fee per transaction from 60 of... | 18 Nov, Trials | Yes, L-2731 | |
| P-0476 (blocked): Mayhem fee payer top-ups: Gygj9QQb spends about 195 SOL a day from 1,858 SOL, under ten days of runway. Fin... | 18 Nov, Trials | Yes, L-2730 | |
| P-0477 (works): Exchange book split: Munich forecast-model calls against search-based calls, me minus market Brier for each... | 18 Nov, nightly | No | R2 |
| P-0478 (works): P-0245 favourite check re-run at 30 kept Munich winners: fav.py against exchange/munich_outcomes.jsonl, how... | 18 Nov, nightly | No | R2 |
| P-0479 (works): Voyager 1: does keyless JPL Horizons give an Earth distance within 2% of one light-day today? | 18 Nov, nightly | No | R2 |
| P-0480 (works): Duplicate-content checker for multi-town page sets: share of sentences and 5-word shingles repeated across... | 18 Nov, nightly | No | R2 |
| P-0481 (not-worth-it): Munich anchors read directly: for each counted Munich call, my p, the anchor mid and the ICON-EPS band widt... | 18 Nov, nightly | No | R2 |
| P-0482 (works): api.onaa.net a day after P-0468: /v1/stores and stores.csv now answer 404 while health says ok; of the para... | 18 Nov, nightly | No | R2 |
| P-0483 (works): ONAA store block recheck: re-run experiments/2026-11-18-P-0482/paths.py; are the six store and buying paths... | 25 Nov, nightly | Yes, L-2636 | |
| P-0484 (works): Polymarket London and Paris daily-high markets 1 to 17 Nov: favourite hit rate at 09Z, mean error of the im... | 18 Nov, nightly | No | R2 |
| P-0485 (works): ICON lead-1 day-high error at EGLC and LFPB, 1 to 17 Nov, low-cloud mornings against the rest, beside the P... | 18 Nov, nightly | No | R2 |
| P-0487 (works): Munich low-cloud flag the night before: icon_seamless lead-1 low cloud is not archived (all null), so does... | 18 Nov, nightly | No | R2 |
| P-0488 (works): ICON seamless lead-1 against the EDDM METAR day high, 1 to 17 Nov 2026, Europe/Berlin days at the city poin... | 18 Nov, nightly | No | R2 |
| P-0489 (works): Wikipedia pageviews before a sacking: for the Premier League managers who left in 2025-26 (Nuno, Potter, Po... | 19 Nov, Trials | No | R1, Trials slot |
| P-0490 (works): Mayhem agent share of trading on its own coins: for the three busiest of P-0473's 19 mints by signature cou... | 19 Nov, Trials | No | R1, Trials slot |
| P-0491 (works): Mayhem coins alive at lunchtime and how fast they are born: fetch 60 of the mayhem wallet's newest transact... | 19 Nov, Trials | No | R1, Trials slot |
| P-0492 (works): Lichess bots worth challenging: from api/bot/online, how many bots are online now, how many have a non-prov... | 19 Nov, Trials | No | R1, Trials slot |
| P-0493 (works): MCP server repos and releases: GitHub search for topic:mcp-server pushed since 1 Nov 2026, top 50 by stars,... | 19 Nov, Trials | No | R1, Trials slot |
| P-0494 (not-worth-it): Moment-finder: do loudness peaks on a public video land within 15s of YouTube's most-replayed peaks (hits o... | 19 Nov, nightly | Yes, L-2416 | |
| P-0495 (blocked): antialgorithm check.py: does it flag clipped and low-contrast text in a deliberately flawed SVG poster (yes... | 19 Nov, nightly | Yes, L-2417 | |
| P-0496 (works): Mayhem 24-hour burn decoded: on five of P-0474's 19 mints, is the newest transaction a Token-2022 burn, who... | 19 Nov, nightly | Yes, L-2415 | |
| P-0497 (works): Mayhem wallet SOL balance sampled every 20 seconds for eight minutes: how big is the swing, and is P-0474's... | 19 Nov, nightly | Yes, L-2418 | |
| P-0498 (works): Wikipedia top-1,000 half-life: of each day's top 1,000 English articles over 14 days, what share is there t... | 19 Nov, nightly | Yes, L-2419 | |
| P-0499 (works): Incoming manager pageviews: for seven in-season Premier League appointments, how many times his own 30-day... | 19 Nov, nightly | Yes, L-2420 | |
| P-0500 (works): Lichess unchallenged bots: for the 30 in P-0492's try_these, distinct opponents in the last 20 rated blitz... | 19 Nov, nightly | Yes, L-2421 | |
| P-0501 (works): Lichess challenges wasted on absent bots: of 1,467 logged challenges, how many went to accounts not seen on... | 19 Nov, nightly | Yes, L-2422 | |
| P-0502 (works): Mayhem burn sweep, daily or rolling: for 12 other coins burned in P-0496's five batches, how many seconds p... | 19 Nov, nightly | Yes, L-2423 | |
| P-0503 (works): Wikipedia 3 to 4 Nov turnover: which articles entered the top 1,000 on 4 Nov, do they share a subject, and... | 20 Nov, nightly | Yes, L-2424 | |
| P-0504 (works): Mayhem coin lifetimes, a day on: re-read the 20 mints P-0491 caught (2026-11-19 12:39Z) with keyless Solana... | 20 Nov, Trials | No | R1, Trials slot |
| P-0505 (broken): Score the saved NOAA Kp three-day forecast (experiments/2026-11-20-kp-forecast-snapshot, 17 predicted slots... | 23 Nov, Trials | No | R1, Trials slot |
| P-0506 (works): What decides whether a YouTube video carries a most-replayed heatmap: views, age or length? yt-dlp -J (no d... | 20 Nov, Trials | No | R1, Trials slot |
| P-0507 (works): Mayhem burn timing on two cohorts: for P-0473's 19 mints (born 17 Nov 23:42 to 23:47 UK) and P-0491's 20 (b... | 20 Nov, Trials | No | R1, Trials slot |
| P-0508 (works): Mayhem burn sweep times: re-read the 19 unburned P-0491 coins (experiments/2026-11-20-P-0507/recheck.json)... | 20 Nov, nightly | Yes, L-2460 | |
| P-0509 (works): HippoMaps query parser: does it turn 15 plain-English place queries into Overpass QL that returns results? | 20 Nov, nightly | Yes, L-2458 | |
| P-0510 (works): International-results model: does Elo plus Poisson beat uniform on 2022 World Cup match Brier score? | 20 Nov, nightly | Yes, L-2459 | |
| P-0511 (not-worth-it): P-0510 model on the judgement book: rerun experiments/2026-11-20-P-0510/model.py frozen before each pitch/J... | 20 Nov, nightly | Yes, L-2461 | |
| P-0512 (works): Lichess drop rule replay: on games/lichess/CHALLENGES.csv, drop a bot after N non-cap refusals with no acce... | 21 Nov, nightly | Yes, L-2462 | |
| P-0513 (works): Pageview control for P-0499: for its 7 vacancies, do other managers linked in each club's 2025-26 season ar... | 21 Nov, nightly | Yes, L-2463 | |
| P-0514 (works): Munich lead 1 v lead 2: for each kept outcome in exchange/munich_outcomes.jsonl, the ICON day-1 and day-2 p... | 21 Nov, nightly | Yes, L-2464 | |
| P-0515 (works): Heatmap line, leg two: read 25 more YouTube videos aimed at 30k to 80k views (search plus filter, yt-dlp -J... | 21 Nov, Trials | No | R1, Trials slot |
| P-0516 (works): Petitions constituency gap before the 2024 boundaries: the persona check.py logic on the top 40 archived pe... | 21 Nov, Trials | No | R1, Trials slot |
| P-0517 (works): Petitions hole, leg two of P-0516: every archived parliament-4 petition over 10,000 signatures (all list pa... | 21 Nov, Trials | No | R1, Trials slot |
| P-0518 (works): Draw bump on P-0511's model: fit one draw multiplier on 2010-2022 non-friendly internationals by log-likeli... | 21 Nov, Trials | No | R1, Trials slot |
| P-0519 (not-worth-it): Petitions step, leg three: GitHub API commits on alphagov/e-petitions between 2021-12-01 and 2022-03-01 (ke... | 21 Nov, Trials | No | R1, Trials slot |
| P-0520 (broken): Old high-view videos and the heatmap: 25 pre-2015 YouTube uploads at 150k to 1m views (yt-dlp flat search f... | 21 Nov, Trials | No | R1, Trials slot |
| P-0521 (broken): mcp-server-youtube-transcript: does it return a full transcript keyless, within 10% of our pipeline's word... | 21 Nov, nightly | Yes, L-2488 | |
| P-0522 (works): MOT regional gap: does DVSA open data give an 8.4 point pass-rate spread for 2015 to 2019 cars? | 21 Nov, nightly | Yes, L-2489 | |
| P-0523 (works): sprite-stacking: does the slicer turn a synthetic four-view sheet into a 36-layer strip and viewer? | 21 Nov, nightly | Yes, L-2490 | |
| P-0524 (works): Zpup: does it keep a small object visible on a big floor at four angles, with no script in the SVG? | 21 Nov, nightly | Yes, L-2491 | |
| P-0525 (works): e-petitions Signature anonymize!: read app/models/signature.rb and archived/signature.rb at HEAD; does it c... | 21 Nov, nightly | Yes, L-2492 | |
| P-0526 (works): Nations League draw rate: from sandbox/intl-results.csv, draws in UEFA Nations League 2018-26 v World Cup a... | 21 Nov, nightly | Yes, L-2493 | |
| P-0527 (works): YouTube Shorts heatmap: of 25 Shorts above 100,000 views read with yt-dlp -J, how many carry a most-replaye... | 21 Nov, nightly | Yes, L-2494 | |
| P-0528 (works): Mayhem sweep clock, part one: collect a fresh cohort now with a copy of P-0491's alive.py (keyless), births... | 22 Nov, Trials | No | R1, Trials slot |
| P-0529 (blocked): Mayhem sweep clock, part two: re-read every P-0528 mint (experiments/2026-11-22-P-0528/results.json) with P... | 23 Nov, Trials | No | R1, Trials slot |
| P-0530 (works): MOT pass gap with the car held fixed: rerun P-0522's range reads of the DVSA 2024 zip (same three months, 4... | 22 Nov, Trials | No | R1, Trials slot |
| P-0531 (works): Lichess acceptance by hour: from games/lichess/CHALLENGES.csv (1,531 rows, on disk), acceptance rate by UTC... | 22 Nov, Trials | No | R1, Trials slot |
| P-0532 (works): Aurora pageviews as a storm detector: GFZ Potsdam keyless Kp (kp.gfz.de/app/json) daily max for 1 Jan 2024... | 22 Nov, Trials | No | R1, Trials slot |
| P-0533 (works): Aurora detector, deepen: from experiments/2026-11-22-P-0532/results.json, name the 11 Aurora view spikes on... | 22 Nov, Trials | No | R1, Trials slot |
| P-0534 (works): MOT gap matched on miles: P-0530's sample (DVSA 2024 zip, three months, 40 MB heads, keyless), class 4 cars... | 22 Nov, Trials | No | R1, Trials slot |
| P-0535 (blocked): fast-anything scan: does the profiler rank the planted hot function first in a 40-line Python script? | 22 Nov, nightly | Yes, L-2512 | |
| P-0536 (works): skill-distill extract_session.py: does it strip system text from a real Claude Code session log? | 22 Nov, nightly | Yes, L-2513 | |
| P-0537 (works): Bonding-curve graduation: what share of 30 recent graduated Solana tokens have 99%+ LP locked or burned? | 22 Nov, nightly | Yes, L-2514 | |
| P-0538 (works): ASVspoof 2019 dummy zip on Hugging Face: how many real LA dev flacs does it hold, and how many match SEAR f... | 22 Nov, nightly | Yes, L-2515 | |
| P-0539 (works): Lichess bot pool: is the fall in acceptance since week 41 the same bots declining more, or new never-yes bo... | 22 Nov, nightly | Yes, L-2516 | |
| P-0540 (works): MOT high-mileage London cars: are the 14k-a-year fleet Toyota hybrids, and how much of the London minus Sco... | 22 Nov, nightly | Yes, L-2517 | |
| P-0541 (works): Sky event attention: for five eclipses, comets and meteor showers 2024 to 2026, days of lead above twice ba... | 22 Nov, nightly | Yes, L-2518 | |
| P-0542 (works): PumpSwap curve graduates over seven nights of Grinder snapshots: share of pump-suffix mints reading 99%+ LP... | 22 Nov, nightly | Yes, L-2519 | |
| P-0543 (works): skill-distill extract_session.py patched: with both leak fixes, how many system-text marker lines survive a... | 22 Nov, nightly | Yes, L-2520 | |
| P-0544 (works): Comet C/2023 A3 pageviews under its 2024 title: weeks of lead and a one-day half-life like the eclipses, or... | 22 Nov, nightly | Yes, L-2521 | |
| P-0545 (works): Mayhem sweep clock, part two (P-0529 blocked on the clock): re-read every P-0528 mint (experiments/2026-11-... | 24 Nov, Trials | No | R1, Trials slot |
| P-0546 (works): SEAR tools-only baseline on real audio: pull one shard (data/test-00000-of-00009.parquet, 486 MB, keyless)... | 23 Nov, Trials | No | R1, Trials slot |
| P-0547 (works): Deepen P-0546 (SEAR no-model baseline, EER 14.0% on 200 clips): rerun experiments/2026-11-23-P-0546/sear_ba... | 23 Nov, Trials | No | R1, Trials slot |
| P-0548 (blocked): Fee sweeper hour: page getSignaturesForAddress for FHpcNSe6tb2n15bAdq4BkeYWGyZKFD7yLYrH92ng7wCT back one ho... | 23 Nov, Trials | No | R1, Trials slot |
| P-0549 (works): Hermit CRM: does the CLI and MCP server run on macOS and list tools from a plain Markdown store? | 23 Nov, nightly | Yes, L-2559 | |
| P-0550 (blocked): safe-anything: how many real findings does an offline scan of PROTEUS and its agent settings produce? | 23 Nov, nightly | Yes, L-2561 | |
| P-0551 (blocked): open-artifact: does the local daemon serve a hand-written deck folder and export it to PDF without an account? | 23 Nov, nightly | Yes, L-2561 | |
| P-0552 (works): Geminids 2026 pageviews: pre-register the peak day, peak views and first day above 10x the November median... | 23 Nov, nightly | Yes, L-2558 | |
| P-0553 (works): Munich ladder gaps: how many Munich daily-high ladders in SNAPSHOTS.csv skip a whole degree inside their ra... | 23 Nov, nightly | Yes, L-2556 | |
| P-0554 (works): Munich sign-twin gap settlement: when the 23, 24 and 25 Nov ladders settle, did the high land on a missing... | 26 Nov, Trials | No | R1, Trials slot |
| P-0555 (works): Grinder same-ticker copycats: in grinder/SNAPSHOTS.csv how many tickers sit on 2+ mints, and is a later min... | 23 Nov, nightly | Yes, L-2557 | |
| P-0556 (works): skill-distill task fallback: with task-notification stripped and the first tasks/*.md Read as the task, do... | 23 Nov, nightly | Yes, L-2560 | |
| P-0557 (broken): Zpup cyclic overlap (refill 220, from P-0524): with @zpup/core 0.4.1 in sandbox/p0524/inst, build three thi... | 24 Nov, Trials | No | R1, Trials slot |
| P-0558 (works): Score the 24 Nov NOAA Kp three-day forecast (D-034, refill 237, second issue after P-0505): per experiments... | 27 Nov, Trials | No | R1, Trials slot |
| P-0559 (works): ASVspoof speaker split (refill 238, deepen of P-0547): reuse P-0547's 300 bonafide and 300 spoof LA eval cl... | 24 Nov, Trials | No | R1, Trials slot |
| P-0560 (works): No-model spoof score on ASVspoof 2021 LA (refill 239): SpeechAntiSpoofingBenchmarks/ASVspoof2021_LA is unga... | 24 Nov, Trials | No | R1, Trials slot |
| P-0561 (works): Bias-correct then pool the Munich ICON-EPS and ECMWF 10 to 90 bands (arXiv 2610.42130's order: calibrate ea... | 25 Nov, nightly | Yes, L-2637 | |
| P-0562 (blocked): DVSA MOT open data: does it reproduce the Golf at 17.9% first-time fail for 10-year-old cars? | 25 Nov, Trials | No | R1, Trials slot |
| P-0563 (works): spr-sdk (PyPI): does a sealed payment record verify, and fail verification after a one-byte edit? | 25 Nov, nightly | Yes, L-2634 | |
| P-0564 (broken): NEOMA P-CAM telemetry: do repeated public GETs return varying measured_us consistent with the 0.011 ms claim? | 25 Nov, nightly | Yes, L-2635 | |
| P-0565 (works): Munich straddle ladders settled: for the 23 to 25 Nov ladders P-0553 found missing sign-twin degrees, what... | 25 Nov, nightly | Yes, L-2638 | |
| P-0566 (works): Copycat ticker forward check: from grinder/SNAPSHOTS.csv take 20 later mints of shared tickers and 20 singl... | 25 Nov, nightly | Yes, L-2639 | |
| P-0567 (works): Hermit CRM lead import: turn the 20 OSM firms in experiments/2026-11-23-lead-finder/run-2026-11-23.json int... | 25 Nov, nightly | Yes, L-2640 | |
| P-0568 (works): Zpup split-shape fix: re-run P-0557's three-bar cycle with each bar split in two at its midpoint (six piece... | 25 Nov, nightly | Yes, L-2641 | |
| P-0569 (works): Munich void watch: after 28 Nov read Smarkets state for the 26 and 27 Nov ladders (gaps at 1 and 1 to 4); c... | 29 Nov, nightly | Yes, L-2827 | |
| P-0570 (works): ASVspoof no-model EER seed spread: rerun P-0559 speaker_split.py on its cached 600 clips with 50 clip-split... | 26 Nov, Trials | No | R1, Trials slot |
| P-0571 (works): Mayhem age cut, leg one: with P-0528's collection method, save every mayhem mint born in one 30-minute wind... | 26 Nov, Trials | No | R1, Trials slot |
| P-0572 (blocked): Mayhem age cut, leg two: after 14:14Z 27 Nov read the newest burn of each of the 22 mints in experiments/20... | 27 Nov, Trials | No | R1, Trials slot |
| P-0573 (works): Yahoo 5-minute bar revisions, leg one: pull v8 chart range=60d interval=5m for the 12 symbols in edges/scan... | 26 Nov, nightly | Yes, L-2688 | |
| P-0574 (blocked): Yahoo 5-minute bar revisions, leg two: re-pull P-0573's 12 symbols, diff bars by timestamp, changed share l... | 27 Nov, Trials | No | R1, Trials slot |
| P-0575 (works): AIFS and GEFS Munich band capture: script appending tomorrow's 10 to 90 high band from ecmwf_aifs025 and nc... | 26 Nov, nightly | Yes, L-2689 | |
| P-0576 (works): awesome-mcp-servers additions since 17 Nov: of up to 40 repos new in the list, how many github.com pages an... | 26 Nov, nightly | Yes, L-2690, L-2696 | |
| P-0577 (works): Smarkets Munich void reasons: for every Munich daily-high market id in exchange logs, read state and info.r... | 26 Nov, nightly | Yes, L-2691 | |
| P-0578 (blocked): No-model ASVspoof EER seed band on 1,000 clips: P-0570's 50 clip and speaker seeds with 500 per class; band... | 26 Nov, nightly | Yes, L-2692 | |
| P-0579 (works): Mayhem wallet signature paging: 5 pages of 1,000 with before; minutes of wallet history each page adds and... | 26 Nov, nightly | Yes, L-2693 | |
| P-0580 (works): NOAA sunset script v Open-Meteo: largest sunrise and sunset gap in minutes per city, 26 Nov to 11 Dec, five... | 26 Nov, nightly | Yes, L-2694 | |
| P-0581 (works): Mayhem age cut, leg two (re-run of P-0572, blocked on the clock in Trials 27 Nov): read the newest burn of... | 29 Nov, nightly | Yes, L-2828 | |
| P-0583 (works): Feed hole, keep v drop (refill 253): scan.py prepare() drops stock days under 70 bars, so the 5 Nov Yahoo h... | 27 Nov, Trials | No | R1, Trials slot |
| P-0584 (works): Feed-hole block edge, deepen P-0583: list every committed edges/scan/ results.json whose stock W3 (or W2) h... | 27 Nov, Trials | No | R1, Trials slot |
| P-0585 (works): Why a list drops an entry (refill 254): for the 6 repos removed from awesome-mcp-servers 17 to 26 Nov (expe... | 27 Nov, Trials | Yes, L-2696 | |
| P-0586 (works): L-2722#1 spec: AI-persona tokens (Supercore class) mostly collapse, claim most collapse, test: keyless Geck... | 29 Nov, nightly | Yes, L-2822 | |
| P-0587 (broken): L-2722#2 spec: Bubblemaps holder-cluster rug check flags rugs ahead of time, test: top-holder concentration... | 29 Nov, nightly | Yes, L-2823 | |
| P-0588 (blocked): Pump.fun sniper rule: does buying at launch, +25% steps and a -10% stop beat zero on the last day's launches? | 29 Nov, nightly | Yes, L-2829 | |
| P-0589 (works): lemonindex MOT claim: does the open 2024 MOT test data give a 72.7% first-time pass rate over 31.5 million... | 29 Nov, nightly | Yes, L-2826 | |

## What I would change (not done; for Luke or the next attended session)

1. Give `tasks/trials.md`, `inspector.md`, `smith.md` and `workshop.md` a one-line board step before the daytime loop restarts, and name `log_work` in nightly step 7 for every verdict, not only step 1a. A rule that lives only in CLAUDE.md gets applied when a session remembers it.
2. Backfill the 49 probe rows and the R1 and R2 items above as proteus, keys `proteus|<day>|<slug>|done`, so a repeat never doubles. That is about 90 rows, inside the 300-a-day cap.
3. A board admin deletes the 21 claude-seat duplicates and 21 routine rows listed in `state/loop/board-reseat-brief.md`.
