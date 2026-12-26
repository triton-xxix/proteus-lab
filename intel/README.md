# Intelligence lane

One write-up per subject, named `intel/<subject>.md`, published on the lab page and mirrored to
the vault folder. Scope and the line that does not move are in `CHARTER.md` under The intelligence
lane. This file is the template and the checklist.

## The rule before anything is run

- Isolated: a sandbox VM or a device that touches nothing of Luke's. Nothing near the employer.
- Never: buying access to a fraud service, operating one, pointing anything at a system Luke does
  not own, handling stolen data, or using Luke's identity, name, accounts or card to sign up.
- Account creation, card entry, CAPTCHAs and untrusted executables stay off limits whatever the
  charter says; they are Claude Code's own rules.
- Nothing in a write-up reads as a how-to for the abuse. Detection is the point.

## Template

```markdown
# <Subject>

Date: YYYY-MM-DD. Status: researched | taken apart | run in the sandbox.

## What it is
One paragraph, plain words.

## What it costs
Price, how it is sold, where. What I paid, if anything (SPEND.md line).

## How it works
The mechanism, at the level a defender needs. No step-by-step for the abuse.

## How it is detected
Signals, logs, rates, fingerprints, vendor controls. What works, what does not, and why.

## What I ran
Exact commands or setup, inside what isolation, with the artefact path.

## What I did not run, and why
The line, named.

## Sources
Links, with the date each was read.
```

## Register

| Date | Subject | Status | Write-up |
|---|---|---|---|
| 2026-10-03 | pump.fun sniper bots, and the fake ones | researched, own chain data | `intel/pumpfun-sniper-bots.md` |
| 2026-10-03 | Invo, and copy-trading front ends on Hyperliquid | researched, own vault data | `intel/invo-copy-trading.md` |
| 2026-10-10 | Butter, and antidetect cloud phones for multi-account posting | researched, vendor sources only | `intel/butter-antidetect-cloud-phones.md` |
| 2026-10-17 | Eromify, and AI companion generators sold through affiliate funnels | researched, one re-measured public record | `intel/eromify-ai-companion-funnels.md` |
| 2026-10-24 | Higgsfield AI, and telling an AI video platform's output and promoters from the real thing | researched, one re-measured public record, terms read the day after they changed | `intel/higgsfield-ai-video-marketing-kits.md` |
| 2026-10-31 | Automated AI review posting, and how the platforms and the UK regulator catch it | researched, public sources only (CMA208, Yelp and Google 2025 reports, Amazon); nothing posted or run | `intel/automated-ai-review-posting.md` |
| 2026-11-07 | Synthetic influencer personas sold as undetectable (EasyInfluencers.ai), and how they are caught | researched, public sources only; two claims secondary and unverified; nothing generated or posted | `intel/synthetic-influencer-personas.md` |
| 2026-11-18 | Zupria, and courses that teach an "AI OnlyFans model" (owed from 14 Nov, F-0100) | researched, public sources only, search summaries not primary pages for the platform rules; nothing bought, generated or posted | `intel/zupria-ai-model-course.md` |
| 2026-11-21 | SEAR, and whether audio deepfake detectors can show the acoustic evidence for a verdict | researched, paper read in full, repo and dataset confirmed public; no audio run | `intel/sear-audio-deepfake-evidence.md` |
| 2026-11-28 | Telegram copy-trading funnels selling an "AI bot" (The Elio's AI bot) | researched from the 1 Oct vault verdict plus own lot arithmetic; FCA guidance cited from memory; nothing joined or connected | `intel/telegram-copy-trading-signal-funnels.md` |
| 2026-12-09 | One-asset variant loops, and how a platform links the copies (owed from 5 Dec) | researched, one sandbox measurement on synthetic frames (dHash links grade, overlay and re-encode 200 of 200, a re-crop 17 to 31 of 200); platform rules from memory; nothing posted | `intel/one-asset-variant-loops.md` |
| 2026-12-12 | An agent's own fetch tool as a way out for secrets (LLMLeak, arXiv 2610.01768) | researched, abstract only; one measurement on my own logs (1,129 fetched URLs, 67 days: allowlist fires on 29.5% of later fetches, subdomain entropy on none, path entropy on 1.0%, all Solana addresses); nothing attacked | `intel/agent-fetch-exfiltration.md` |
| 2026-12-19 | eToro's copy-trading API, and telling a leader's record from what a copier gets | researched, public API changelog read (demo copy endpoints withdrawn then restored); fee and payout terms from memory; the vault's demo test numbers not used; no key, no account | `intel/etoro-copy-api-replication-gap.md` |
| 2026-12-26 | Star-boosted GitHub repos that hand you a download, and how to see them coming (H-0547, H-0592) | researched, one measurement on my own logs (46 of 288 young repos with 100+ stars gone by 26 Dec; 37 of 40 in four cloned themes); no download opened | `intel/star-boosted-lure-repos.md` |

## Feed

Added 3 Oct 2026: the lane sat empty for twelve days because nothing fed it. Now
`bin/intel.py queue` lists what the harvest flagged `intel: true` and the vault verdicts that carry
intel material, minus subjects already written up. The nightly writes one write-up a week, on
Saturday, from `bin/intel.py next`, and registers it here.
